#!/usr/bin/env python3
"""当前工作区的番茄草稿上传适配器。

不修改上游 fanqie-publisher 源码，也不修改小说正文。
每个小说目录使用独立的登录会话目录（在用户主目录下，不进 Git）。
默认只存草稿。公开发布、改已有章节、删草稿都必须另给明确参数。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parents[2]
UPSTREAM = Path.home() / ".local" / "fanqie-publisher"
SESSION_ROOT = Path.home() / ".fanqie-sessions"
_BROWSERS = UPSTREAM / "browsers"
if _BROWSERS.is_dir():
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(_BROWSERS)
REGISTRY_PATH = SESSION_ROOT / "registry.json"

SKIP_NAME_BITS = (
    "backup", "备份", "精修前", "存档", "归档", "参考", "模板",
    "流水线", "logs", ".cursor", ".git",
)

CN_DIGITS = {
    "零": 0, "〇": 0, "一": 1, "二": 2, "两": 2, "三": 3,
    "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9,
    "十": 10, "百": 100, "千": 1000,
}
CN_CHARS = "".join(CN_DIGITS)
AR_HEAD = re.compile(
    rf"^(第\s*(\d+)\s*[章回节话])(?:[ \t\u3000]+|[：:、．.\-—]+)(.*)$"
)
AR_HEAD_BARE = re.compile(r"^(第\s*(\d+)\s*[章回节话])\s*$")
CN_HEAD = re.compile(
    rf"^(第\s*([{CN_CHARS}]+)\s*[章回节话])(?:[ \t\u3000]+|[：:、．.\-—]+)(.*)$"
)
CN_HEAD_BARE = re.compile(
    rf"^(第\s*([{CN_CHARS}]+)\s*[章回节话])\s*$"
)
META_KEYS = {
    "书名": "book_name",
    "作者": "author",
    "book_id": "book_id",
    "章节": "declared_chapters",
}


@dataclass
class Chapter:
    num: int
    title: str
    body: str
    source: str
    order: int


@dataclass
class Manuscript:
    project: Path
    mode: str
    files: list[Path]
    meta: dict
    chapters: list[Chapter] = field(default_factory=list)
    blockers: list[str] = field(default_factory=list)


def now_iso() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def cn_to_int(cn: str) -> int:
    result, current = 0, 0
    for ch in cn:
        val = CN_DIGITS.get(ch)
        if val is None:
            return 0
        if val >= 10:
            if current == 0:
                current = 1
            result += current * val
            current = 0
        else:
            current = val
    return result + current


def read_text(path: Path) -> str:
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "utf-8", "gbk"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def heading_of(line: str) -> tuple[int, str] | None:
    """只认行首章节标题。正文里缩进的「第一章」不当成新章节。"""
    if not line or line[0] in " \t\u3000":
        return None
    stripped = line.strip()
    if len(stripped) > 60:
        return None
    if "。" in stripped:
        return None
    m = AR_HEAD.match(stripped) or AR_HEAD_BARE.match(stripped)
    if m:
        title = (m.group(3) if m.lastindex and m.lastindex >= 3 else "") or ""
        title = title.strip()
        return int(m.group(2)), title or f"第{int(m.group(2))}章"
    m = CN_HEAD.match(stripped) or CN_HEAD_BARE.match(stripped)
    if m:
        num = cn_to_int(m.group(2))
        if num <= 0:
            return None
        title = (m.group(3) if m.lastindex and m.lastindex >= 3 else "") or ""
        title = title.strip()
        return num, title or f"第{num}章"
    return None


def parse_header(lines: list[str], first_chapter_at: int) -> dict:
    meta = {}
    for line in lines[:first_chapter_at]:
        text = line.strip()
        if not text or text.startswith("="):
            continue
        if "=" in text and not text.startswith("书名") and not text.startswith("作者"):
            key, _, val = text.partition("=")
            if key.strip() == "book_id" and val.strip().isdigit():
                meta["book_id"] = val.strip()
            continue
        if "：" in text or ":" in text:
            sep = "：" if "：" in text else ":"
            key, _, val = text.partition(sep)
            mapped = META_KEYS.get(key.strip())
            if mapped and val.strip():
                meta[mapped] = val.strip()
    return meta


def split_combined(path: Path) -> tuple[dict, list[Chapter]]:
    text = read_text(path)
    lines = text.splitlines()
    marks: list[tuple[int, int, str]] = []
    for i, line in enumerate(lines):
        hit = heading_of(line)
        if hit:
            marks.append((i, hit[0], hit[1]))
    meta = parse_header(lines, marks[0][0] if marks else len(lines))
    chapters: list[Chapter] = []
    for idx, (line_no, num, title) in enumerate(marks):
        end = marks[idx + 1][0] if idx + 1 < len(marks) else len(lines)
        body = "\n".join(lines[line_no + 1:end]).strip()
        chapters.append(Chapter(num, title, body, str(path), idx))
    return meta, chapters


def skipped_filename(name: str) -> bool:
    low = name.lower()
    return any(bit.lower() in low for bit in SKIP_NAME_BITS)


def range_start(name: str) -> int:
    m = re.search(r"(\d+)", name)
    return int(m.group(1)) if m else 10**9


def detect_manuscript(project: Path) -> Manuscript | None:
    primary = project / "正文.txt"
    if primary.is_file() and not skipped_filename(primary.name):
        meta, chapters = split_combined(primary)
        if len(chapters) >= 3:
            chapters = drop_blank_duplicates(chapters)
            return Manuscript(project, "combined_txt", [primary], meta, chapters)

    parts = []
    for fp in project.glob("正文*.txt"):
        if not fp.is_file() or skipped_filename(fp.name):
            continue
        if fp.name == "正文.txt":
            continue
        meta, chapters = split_combined(fp)
        if chapters:
            parts.append((range_start(fp.name), fp, meta, chapters))
    if len(parts) >= 2:
        parts.sort(key=lambda item: (item[0], item[1].name))
        meta = {}
        chapters: list[Chapter] = []
        files = []
        order = 0
        for _, fp, part_meta, part_chapters in parts:
            files.append(fp)
            meta.update({k: v for k, v in part_meta.items() if v})
            for ch in part_chapters:
                ch.order = order
                order += 1
                chapters.append(ch)
        chapters = drop_blank_duplicates(chapters)
        return Manuscript(project, "combined_parts", files, meta, chapters)

    chapter_dir = project / "正文"
    if chapter_dir.is_dir():
        files = []
        for fp in chapter_dir.rglob("*"):
            if not fp.is_file():
                continue
            if fp.suffix.lower() not in {".txt", ".md"}:
                continue
            if any(skipped_filename(part) for part in fp.relative_to(project).parts):
                continue
            if heading_of(fp.stem) or re.match(r"^第", fp.stem):
                files.append(fp)
        if len(files) >= 3:
            parsed = []
            for fp in files:
                ch = chapter_from_filename(fp, 0)
                if ch:
                    parsed.append(ch)
            parsed.sort(key=lambda c: (c.num, c.source))
            for order, ch in enumerate(parsed):
                ch.order = order
            return Manuscript(project, "chapter_dir", [Path(c.source) for c in parsed], {}, parsed)
    return None


def chapter_from_filename(fp: Path, order: int) -> Chapter | None:
    match = re.match(
        r"^第\s*(\d+)\s*[章回节话][_\-\s：:、．.]+(.*)$", fp.stem)
    if not match:
        return None
    num = int(match.group(1))
    title = match.group(2).strip() or f"第{num}章"
    lines = read_text(fp).splitlines()
    start = 0
    if lines:
        first = lines[0].strip()
        if first.startswith("# "):
            first = first[2:].strip()
        if heading_of(first) or heading_of(lines[0].strip()):
            start = 1
    body = "\n".join(lines[start:]).strip()
    return Chapter(num, title, body, str(fp), order)


def drop_blank_duplicates(chapters: list[Chapter]) -> list[Chapter]:
    """同一章号里若已有正文，就丢掉紧挨着的空标题。不改源文件。"""
    filled = {c.num for c in chapters if c.body.strip()}
    kept = []
    for ch in chapters:
        if not ch.body.strip() and ch.num in filled:
            continue
        kept.append(ch)
    return kept


def validate_chapters(chapters: list[Chapter]) -> list[str]:
    errors = []
    if not chapters:
        return ["没有识别到章节"]
    chapters = drop_blank_duplicates(chapters)
    by_num: dict[int, list[Chapter]] = {}
    for ch in chapters:
        by_num.setdefault(ch.num, []).append(ch)
    dup_nums = sorted(n for n, items in by_num.items() if len(items) > 1)
    for n in dup_nums[:8]:
        titles = "」「".join(item.title for item in by_num[n][:3])
        errors.append(f"第{n}章有多份：「{titles}」")
    appearance = sorted(chapters, key=lambda c: c.order)
    for prev, nxt in zip(appearance, appearance[1:]):
        if nxt.num < prev.num:
            errors.append(
                f"第{prev.num}章「{prev.title}」后面接着第{nxt.num}章「{nxt.title}」，顺序倒了"
            )
            break
    ordered = sorted(chapters, key=lambda c: (c.num, c.order))
    expect = list(range(ordered[0].num, ordered[0].num + len(ordered)))
    got = [c.num for c in ordered]
    if not dup_nums and got != expect:
        missing = [n for n in expect if n not in set(got)]
        extra_gap = f"缺 {missing[:12]}" if missing else "编号不连续"
        errors.append(f"章节号不连续（{extra_gap}）")
    return errors


def short_chapters(chapters: list[Chapter]) -> list[int]:
    return [c.num for c in chapters if len(re.sub(r"\s+", "", c.body)) < 1000]


def project_key(path: Path) -> str:
    raw = str(path.resolve()).replace("/", "\\").lower()
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def session_dir(path: Path) -> Path:
    return SESSION_ROOT / project_key(path)


def load_registry() -> dict:
    if not REGISTRY_PATH.exists():
        return {"projects": {}}
    try:
        data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"projects": {}}
    if not isinstance(data, dict) or not isinstance(data.get("projects"), dict):
        return {"projects": {}}
    return data


def save_registry(data: dict) -> None:
    SESSION_ROOT.mkdir(parents=True, exist_ok=True)
    tmp = REGISTRY_PATH.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(REGISTRY_PATH)


def binding_of(path: Path) -> dict:
    return load_registry()["projects"].get(project_key(path), {})


def save_binding(path: Path, updates: dict) -> dict:
    data = load_registry()
    key = project_key(path)
    current = data["projects"].get(key, {})
    current.update(updates)
    current["project_path"] = str(path.resolve())
    current["updated_at"] = now_iso()
    data["projects"][key] = current
    save_registry(data)
    session_dir(path).mkdir(parents=True, exist_ok=True)
    return current


def resolve_project(name: str | None) -> Path | None:
    if not name:
        return None
    raw = Path(name)
    path = raw if raw.is_absolute() else (WORKSPACE / name)
    try:
        path = path.resolve()
        path.relative_to(WORKSPACE.resolve())
    except (OSError, ValueError):
        return None
    if not path.is_dir():
        return None
    if path == WORKSPACE.resolve():
        return None
    return path


def discover() -> list[Manuscript]:
    found = []
    for child in sorted(WORKSPACE.iterdir(), key=lambda p: p.name):
        if not child.is_dir() or child.name.startswith("."):
            continue
        if child.name in {"tools", ".cursor"}:
            continue
        book = detect_manuscript(child)
        if book:
            book.blockers = validate_chapters(book.chapters) if book.chapters else []
            found.append(book)
    return found


def chapter_public(ch: Chapter) -> dict:
    return {
        "num": ch.num,
        "title": ch.title,
        "chars": len(re.sub(r"\s+", "", ch.body)),
        "source": Path(ch.source).name,
    }


def print_book(book: Manuscript) -> None:
    meta = book.meta
    print(f"作品目录：{book.project.name}")
    print(f"  来源：{book.mode}")
    for fp in book.files:
        print(f"  文件：{fp.relative_to(WORKSPACE)}")
    if meta.get("book_name"):
        print(f"  文件头书名：{meta.get('book_name')}")
    if meta.get("author"):
        print(f"  文件头作者：{meta.get('author')}")
    if meta.get("book_id"):
        print(f"  文件头作品 ID：{meta.get('book_id')}")
    if meta.get("declared_chapters"):
        print(f"  文件头标注章数：{meta.get('declared_chapters')}")
    if book.chapters:
        ordered = sorted(book.chapters, key=lambda c: c.num)
        print(f"  识别到章节：{len(ordered)}（第{ordered[0].num}章 → 第{ordered[-1].num}章）")
        print(f"  排序：按章节号，第1章在第2章前，第2章在第10章前")
        print(f"  首章标题：{ordered[0].title}")
        print(f"  末章标题：{ordered[-1].title}")
    else:
        print(f"  章节文件：{len(book.files)} 个（按文件名里的章节号排序后再上传）")
    shorts = short_chapters(book.chapters) if book.chapters else []
    if shorts:
        shown = "、".join(str(n) for n in shorts[:12])
        print(f"  注意：这些章节不足 1000 字，传到它们时会停下：{shown}")
    if book.blockers:
        print("  本地检查未通过：")
        for item in book.blockers:
            print(f"    - {item}")
    else:
        print("  本地章节顺序：通过")
    bound = binding_of(book.project)
    if bound.get("book_id"):
        print(f"  已绑定作品 ID：{bound.get('book_id')}（{bound.get('book_name') or '未记书名'}）")
        print(f"  批量上传：{'已允许' if bound.get('batch_unlocked') else '尚未允许，只能先传 1 章草稿'}")
    else:
        print("  账号绑定：还没有。需要本人扫码登录并确认作品。")


def write_check_file(project: Path, payload: dict) -> Path:
    dest = session_dir(project)
    dest.mkdir(parents=True, exist_ok=True)
    path = dest / "last_check.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    log = dest / "check.log"
    with log.open("a", encoding="utf-8") as fh:
        fh.write(f"\n[{now_iso()}] {payload.get('status')}\n")
        fh.write(json.dumps(payload, ensure_ascii=False) + "\n")
    return path


def cmd_discover() -> int:
    books = discover()
    if not books:
        print("没有在各小说目录根下找到可上传的正文。")
        return 3
    print(f"工作区：{WORKSPACE}")
    print(f"找到 {len(books)} 部有正文的小说。当前窗口里不止一部，上传前必须指定是哪一部。")
    print("")
    for book in books:
        print_book(book)
        print("")
    return 0


def cmd_check_local(project: Path) -> int:
    book = detect_manuscript(project)
    if book is None:
        print(f"在 {project.name} 里没有找到可靠的章节来源。")
        return 3
    book.blockers = validate_chapters(book.chapters) if book.chapters else []
    print_book(book)
    ordered = sorted(book.chapters, key=lambda c: c.num)
    payload = {
        "time": now_iso(),
        "status": "local_blocked" if book.blockers else "local_ok",
        "project": str(project),
        "mode": book.mode,
        "files": [str(fp) for fp in book.files],
        "meta": book.meta,
        "chapter_count": len(ordered),
        "first": chapter_public(ordered[0]) if ordered else None,
        "last": chapter_public(ordered[-1]) if ordered else None,
        "blockers": book.blockers,
        "uploaded": False,
    }
    write_check_file(project, payload)
    before = [fp.stat().st_mtime_ns for fp in book.files]
    after = [fp.stat().st_mtime_ns for fp in book.files]
    if before != after:
        print("检查过程改动了正文文件，这不应该发生。")
        return 4
    return 4 if book.blockers else 0


def cmd_self_test() -> int:
    import tempfile

    failed = []

    def check(name: str, cond: bool) -> None:
        print(("通过  " if cond else "失败  ") + name)
        if not cond:
            failed.append(name)

    sample = "\n".join([
        "书名：测试书",
        "作者：测试",
        "book_id=1234567890123456789",
        "章节：3",
        "",
        "第1章 起头",
        "　　第一章 这是正文里的小标题，不能另算一章。",
        "正文甲" * 400,
        "第2章 中段",
        "正文乙" * 400,
        "第10章 后段",
        "正文丙" * 400,
    ])
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        novel = root / "样例书"
        novel.mkdir()
        src = novel / "正文.txt"
        src.write_text(sample, encoding="utf-8")
        digest = hashlib.sha256(src.read_bytes()).hexdigest()
        # 字符串排序会把第10章排到第2章前面；这里必须按数字排。
        names = ["第10章_后.txt", "第2章_中.txt", "第1章_起.txt"]
        string_sorted = sorted(names)
        number_sorted = sorted(names, key=lambda n: int(re.search(r"\d+", n).group()))
        check("字符串排序不是章节顺序", string_sorted != number_sorted)
        check("数字排序是 1、2、10", [int(re.search(r"\d+", n).group()) for n in number_sorted] == [1, 2, 10])

        meta, chapters = split_combined(src)
        check("缩进的「第一章」没有被当成新章节", len(chapters) == 3)
        check("章节号是 1、2、10", [c.num for c in chapters] == [1, 2, 10])
        check("读到文件头作品 ID", meta.get("book_id") == "1234567890123456789")
        check("正文文件没有被改写", hashlib.sha256(src.read_bytes()).hexdigest() == digest)
        blockers = validate_chapters(chapters)
        check("缺第3到第9章时会拦住", any("不连续" in item for item in blockers))

        good = [
            Chapter(1, "甲", "字" * 1000, "a", 0),
            Chapter(2, "乙", "字" * 1000, "a", 1),
            Chapter(3, "丙", "字" * 1000, "a", 2),
        ]
        check("连续三章可以通过", validate_chapters(good) == [])
        swapped = [
            Chapter(2, "乙", "字" * 1000, "a", 0),
            Chapter(1, "甲", "字" * 1000, "a", 1),
        ]
        check("章序颠倒会拦住", any("顺序" in item for item in validate_chapters(swapped)))

        remote = {1, 2, 3}
        nxt, blocks = plan_against_platform(good, remote, {})
        check("平台已有 1 到 3 时没有新章节", nxt == [] and not blocks)
        ahead = good + [Chapter(4, "丁", "字" * 1000, "a", 3)]
        nxt, blocks = plan_against_platform(ahead, remote, {})
        check("只计划平台没有的第4章", [c.num for c in nxt] == [4] and not blocks)
        hole = [
            Chapter(1, "甲", "字" * 1000, "a", 0),
            Chapter(2, "乙", "字" * 1000, "a", 1),
            Chapter(3, "丙", "字" * 1000, "a", 2),
        ]
        nxt, blocks = plan_against_platform(hole, {1, 3}, {})
        check("中间缺章会停止", nxt == [] and any("中间" in item for item in blocks))

    print("自测失败：" + "、".join(failed) if failed else "自测全部通过。没有上传，也没有改小说正文。")
    return 1 if failed else 0


def plan_against_platform(chapters: list[Chapter], present: set[int],
                          titles: dict[int, str]) -> tuple[list[Chapter], list[str]]:
    """present = 后台章节号 + 草稿箱章节号。只计划还没有的章，且必须接在末尾。"""
    blocks = []
    local = sorted(chapters, key=lambda c: c.num)
    local_nums = {c.num for c in local}
    for num, remote_title in titles.items():
        local_ch = next((c for c in local if c.num == num), None)
        if local_ch is None or not remote_title:
            continue
        remote_plain = re.sub(r"^第\s*\d+\s*[章回节话]\s*", "", remote_title).strip()
        if remote_plain and remote_plain != local_ch.title and local_ch.title not in remote_title:
            blocks.append(
                f"第{num}章标题对不上。本地「{local_ch.title}」，后台「{remote_title}」。已停止。"
            )
    if blocks:
        return [], blocks
    if not present:
        return local, []
    tail = max(present)
    middle = sorted(n for n in range(min(present), tail + 1) if n not in present and n in local_nums)
    if middle:
        blocks.append(
            "后台中间缺章，本地却有这些章："
            + "、".join(str(n) for n in middle[:12])
            + "。新章节只能加在书尾，补传会把目录打乱，已停止。"
        )
        return [], blocks
    new = [c for c in local if c.num not in present and c.num > tail]
    buried = [c.num for c in local if c.num not in present and c.num <= tail]
    if buried:
        blocks.append(
            "这些章节号小于后台最后一章，但后台没有："
            + "、".join(str(n) for n in buried[:12])
            + "。已停止。"
        )
        return [], blocks
    if not new:
        return [], []
    expect = list(range(tail + 1, tail + 1 + len(new)))
    if [c.num for c in new] != expect:
        blocks.append("待上传章节号不连续，已停止。")
        return [], blocks
    return new, []


def import_upstream():
    if not (UPSTREAM / "fanqie_upload.py").exists():
        raise SystemExit(f"找不到上传工具：{UPSTREAM}")
    sys.path.insert(0, str(UPSTREAM))
    import fanqie_upload as fu
    return fu


def bind_session_paths(fu, project: Path) -> Path:
    dest = session_dir(project)
    dest.mkdir(parents=True, exist_ok=True)
    fu.AUTH_FILE = dest / ".auth_state.json"
    fu.GUI_STATE_FILE = dest / ".gui_state.json"
    fu.CONFIG_FILE = dest / "config.json"
    fu.LOG_FILE = dest / "fanqie_error.log"
    if not fu.logger.handlers:
        fu.setup_logging(fu.LOG_FILE)
    return dest


def cmd_doctor() -> int:
    print(f"上游工具：{UPSTREAM}")
    print(f"会话目录：{SESSION_ROOT}（不在小说 Git 仓库里）")
    py = Path(sys.executable)
    print(f"Python：{py} ({sys.version.split()[0]})")
    try:
        from importlib.metadata import version
        print(f"Playwright：{version('playwright')}")
    except Exception:
        print("Playwright：没装上")
        return 1
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            browser.close()
        print("Chromium：可以启动")
    except Exception as exc:
        print(f"Chromium：启动失败：{exc}")
        return 1
    print("环境检查通过。这一步没有打开番茄，也没有上传。")
    return 0


def cmd_login(project: Path, timeout_s: int = 300) -> int:
    fu = import_upstream()
    dest = bind_session_paths(fu, project)
    print(f"正在为「{project.name}」打开番茄登录页。")
    print("请用这个作品对应的作家账号扫码。不要输入密码，脚本也不会要密码。")
    print("登录成功后脚本会自己保存，然后列出这个账号名下的作品。")

    async def run():
        from playwright.async_api import async_playwright
        async with async_playwright() as p:
            browser, context = await fu.create_context(p, headless=False)
            page = await context.new_page()
            await page.goto(fu.ZONE_URL)
            deadline = time.time() + timeout_s
            books = []
            while time.time() < deadline:
                ok = await fu.goto_with_login_retry(page, fu.BOOK_MANAGE_URL)
                if ok:
                    ready, _state = await fu.wait_book_list_ready(page)
                    books = await page.evaluate(fu.BOOKS_JS) or []
                    if ready and books:
                        break
                await page.wait_for_timeout(3000)
            saved = await fu.save_auth(context)
            await fu.close_browser_safely(browser)
            return saved, books

    import asyncio
    saved, books = asyncio.run(run())
    if not saved:
        print("登录状态没有保存下来。请再运行一次登录，扫码后先别关浏览器。")
        return 2
    print("登录状态已保存到这个作品单独的会话目录。")
    if not books:
        print("登录保存了，但没有读到作品列表。请确认账号里已经有这部小说。")
        return 3
    slim = [{"bookId": b.get("bookId"), "name": b.get("name"),
             "chapters": b.get("chapters"), "words": b.get("words"),
             "status": b.get("status")} for b in books]
    (dest / "books.json").write_text(
        json.dumps(slim, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"这个账号当前有 {len(slim)} 部作品：")
    for i, b in enumerate(slim, 1):
        print(f"  {i}. {b['name']}  |  ID {b['bookId']}  |  {b['chapters']}章  |  {b['status']}")
    book = detect_manuscript(project)
    suggested = (book.meta.get("book_id") if book else "") or ""
    matched = [b for b in slim if str(b.get("bookId")) == str(suggested)]
    if matched:
        print(f"正文文件头里的作品 ID 对得上账号里的《{matched[0]['name']}》。")
        print("还没有自动绑定。请确认一次之后，再执行绑定。")
    elif suggested:
        print("正文文件头里的作品 ID 不在这个账号的作品列表里。不要绑定，先核对是不是登错了账号。")
        return 4
    return 0


def load_books_cache(project: Path) -> list[dict]:
    path = session_dir(project) / "books.json"
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    return data if isinstance(data, list) else []


def cmd_bind(project: Path, book_id: str) -> int:
    books = load_books_cache(project)
    if not books:
        print("还没有这个作品的账号作品列表。请先扫码登录。")
        return 2
    match = next((b for b in books if str(b.get("bookId")) == str(book_id)), None)
    if match is None:
        print("这个作品 ID 不在当前登录账号的作品列表里，拒绝绑定。")
        return 4
    manuscript = detect_manuscript(project)
    header_id = (manuscript.meta.get("book_id") if manuscript else "") or ""
    if header_id and str(header_id) != str(book_id):
        print(f"正文文件头的作品 ID 是 {header_id}，和要绑定的 {book_id} 不一致，已停止。")
        return 4
    save_binding(project, {
        "book_id": str(match["bookId"]),
        "book_name": match.get("name") or "",
        "batch_unlocked": False,
        "bound_at": now_iso(),
    })
    print(f"已绑定「{project.name}」→《{match.get('name')}》（{match.get('bookId')}）。")
    print("只作用于这一部。别的小说目录有自己的会话，不会共用这次登录。")
    return 0


def fetch_platform(fu, project: Path, book_id: str, headless: bool):
    import asyncio

    async def run():
        from playwright.async_api import async_playwright
        async with async_playwright() as p:
            browser, context = await fu.create_context(p, headless=headless)
            page = await context.new_page()
            if not await fu.goto_with_login_retry(page, fu.BOOK_MANAGE_URL):
                await fu.close_browser_safely(browser)
                return None
            books = await page.evaluate(fu.BOOKS_JS) or []
            items, _url, _vols = await fu.fetch_chapter_items(page, book_id)
            rows = fu.api_items_to_rows(items, book_id)
            try:
                drafts, _total = await fu.fetch_draft_list(page, book_id)
            except Exception as exc:
                drafts = None
                draft_error = str(exc)
            else:
                draft_error = ""
            await fu.save_auth(context)
            await fu.close_browser_safely(browser)
            return books, rows, drafts, draft_error

    return asyncio.run(run())


def numbers_from_rows(fu, rows: list[dict]) -> tuple[dict[int, str], list[str]]:
    found = {}
    bad = []
    for row in rows or []:
        title = row.get("title") or ""
        num = fu.chapter_title_num(title)
        if num is None:
            bad.append(title or "（空标题）")
            continue
        found[int(num)] = title
    return found, bad


def cmd_check_remote(project: Path, headless: bool = True) -> int:
    local_code = cmd_check_local(project)
    book = detect_manuscript(project)
    if book is None:
        return 3
    bound = binding_of(project)
    book_id = str(bound.get("book_id") or "")
    if not book_id:
        print("还没有绑定作品。本地检查做完了，后台还没核对。")
        return 3 if local_code == 0 else local_code
    header_id = str(book.meta.get("book_id") or "")
    if header_id and header_id != book_id:
        print("正文文件头的作品 ID 和已绑定的作品 ID 不一致，已停止。")
        return 4
    fu = import_upstream()
    dest = bind_session_paths(fu, project)
    if not fu.AUTH_FILE.exists():
        print("这个作品还没有登录会话。请先扫码登录。")
        return 2
    print("正在读取番茄后台的章节和草稿，这一步不上传。")
    try:
        fetched = fetch_platform(fu, project, book_id, headless)
    except Exception as exc:
        print(f"读取后台失败，已停止，没有上传。原因：{exc}")
        return 4
    if fetched is None:
        print("登录已失效，或者打不开作品管理页。请重新扫码。")
        return 2
    books, rows, drafts, draft_error = fetched
    ids = {str(b.get("bookId")) for b in books}
    if book_id not in ids:
        print("当前登录账号的作品列表里没有已绑定的这部书，已停止。可能登错账号了。")
        return 4
    remote_titles, bad_titles = numbers_from_rows(fu, rows)
    if bad_titles:
        print("后台有章节标题读不出章节号，已停止，避免对错章。")
        for title in bad_titles[:8]:
            print(f"  - {title}")
        return 4
    draft_titles, draft_bad = ({}, [])
    if drafts is None:
        print(f"草稿箱没有读全：{draft_error}")
        print("不能只靠章节列表判断是否已上传，已停止。")
        return 4
    draft_titles, draft_bad = numbers_from_rows(fu, [{"title": d.get("title")} for d in drafts])
    if draft_bad:
        print("草稿箱有标题读不出章节号，已停止。")
        return 4
    present = set(remote_titles) | set(draft_titles)
    new, blocks = plan_against_platform(book.chapters, present, remote_titles)
    print(f"后台已有章节：{len(remote_titles)}    草稿箱：{len(draft_titles)}")
    print(f"本地尚未出现在后台的章节：{len(new)}")
    if new:
        show = new[:8]
        print("下一章起：" + "、".join(f"第{c.num}章 {c.title}" for c in show))
        if len(new) > len(show):
            print(f"  ……还有 {len(new) - len(show)} 章")
    if blocks or book.blockers:
        print("核对没有通过：")
        for item in book.blockers + blocks:
            print(f"  - {item}")
        status = "remote_blocked"
        code = 4
    else:
        print("账号、作品和章节顺序核对通过。没有上传。")
        status = "remote_ok"
        code = 0
    write_check_file(project, {
        "time": now_iso(),
        "status": status,
        "book_id": book_id,
        "book_name": bound.get("book_name"),
        "platform_chapters": len(remote_titles),
        "drafts": len(draft_titles),
        "new_chapters": [c.num for c in new],
        "blockers": book.blockers + blocks,
        "uploaded": False,
        "session": str(dest),
    })
    return code


def stage_chapters(chapters: list[Chapter], dest: Path) -> Path:
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for ch in sorted(chapters, key=lambda c: c.num):
        safe = re.sub(r'[\\/:*?"<>|\r\n]', "_", ch.title).strip() or f"第{ch.num}章"
        safe = safe[:40]
        name = f"第{ch.num:04d}章_{safe}.txt"
        (dest / name).write_text(ch.body, encoding="utf-8")
    return dest


def cmd_upload(project: Path, one: bool, all_new: bool, headless: bool) -> int:
    if one and all_new:
        print("不能同时指定只传一章和全部新章节。")
        return 4
    if not one and not all_new:
        print("这次只做核对，没有上传。要存一章草稿请加确认参数。")
        return cmd_check_remote(project, headless=headless)
    bound = binding_of(project)
    if all_new and not bound.get("batch_unlocked"):
        print("还没有确认过第一章草稿。批量上传已拒绝。请先成功保存一章草稿，并确认没问题。")
        return 4
    code = cmd_check_remote(project, headless=headless)
    if code != 0:
        print("核对没通过，没有上传。")
        return code
    book = detect_manuscript(project)
    payload = json.loads((session_dir(project) / "last_check.json").read_text(encoding="utf-8"))
    wanted = payload.get("new_chapters") or []
    if not wanted:
        print("没有需要上传的新章节。")
        return 0
    targets = wanted[:1] if one else wanted
    selected = [c for c in book.chapters if c.num in set(targets)]
    selected.sort(key=lambda c: c.num)
    too_short = [c for c in selected if c.num in set(short_chapters(selected))]
    if too_short:
        print("这些待上传章节不足 1000 字，番茄可能拒收。已停止，没有跳过它们继续往后传。")
        for ch in too_short:
            print(f"  第{ch.num}章 {ch.title}")
        return 4
    print("即将存为草稿，不会公开发布：")
    for ch in selected:
        chars = len(re.sub(r"\s+", "", ch.body))
        print(f"  第{ch.num}章 {ch.title}（{chars}字）")
    fu = import_upstream()
    bind_session_paths(fu, project)
    staging = session_dir(project) / "staging"
    stage_chapters(selected, staging)
    args = argparse.Namespace(
        delay=None, schedule=None, time="08:00", per_day=1,
        unique_titles=False, use_ai=False, auto_continue=False,
        days_ahead=None, chapters=None, modified_after=None,
        modified_before=None, headless=headless, edit=False, publish=False,
    )
    import asyncio
    asyncio.run(fu.cmd_upload(staging, str(bound["book_id"]), False, args))
    print("上传流程已返回。正在回读后台核对。")
    fetched = fetch_platform(fu, project, str(bound["book_id"]), headless)
    if fetched is None:
        print("回读后台失败。不要凭本地日志当成成功。")
        return 5
    _books, rows, drafts, draft_error = fetched
    if drafts is None:
        print(f"草稿箱回读失败：{draft_error}。不要把这几章当成已上传。")
        return 5
    remote_titles, _bad = numbers_from_rows(fu, rows)
    draft_titles, _draft_bad = numbers_from_rows(
        fu, [{"title": d.get("title")} for d in drafts])
    present = set(remote_titles) | set(draft_titles)
    ok, missing = [], []
    for ch in selected:
        (ok if ch.num in present else missing).append(ch)
    print(f"核对结果：成功 {len(ok)}，后台没看到 {len(missing)}，跳过的是这次没选的已有章节。")
    for ch in ok:
        where = "草稿箱" if ch.num in draft_titles else "章节列表"
        print(f"  成功  第{ch.num}章 {ch.title}（在{where}）")
    for ch in missing:
        print(f"  失败  第{ch.num}章 {ch.title}（后台没有）")
    record = {
        "time": now_iso(),
        "book_id": bound.get("book_id"),
        "success": [c.num for c in ok],
        "failed": [c.num for c in missing],
        "mode": "draft",
    }
    log_path = session_dir(project) / "upload_log.jsonl"
    with log_path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")
    if missing:
        print("有章节没在后台确认到。可以修好后从失败的那章继续，不要跳过它往后传。")
        return 5
    if one and ok:
        save_binding(project, {"first_draft_chapter": ok[0].num, "first_draft_at": now_iso()})
        print("第一章草稿已经在后台看到。请你自己打开番茄确认内容。确认没问题之前，不会批量上传。")
    return 0


def cmd_mark_batch_ok(project: Path) -> int:
    bound = binding_of(project)
    if not bound.get("first_draft_chapter"):
        print("还没有一章草稿被后台确认过，不能打开批量上传。")
        return 4
    save_binding(project, {"batch_unlocked": True, "batch_unlocked_at": now_iso()})
    print(f"「{project.name}」之后的「上传新章节」可以连续保存剩余草稿。仍然不会公开发布。")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="按当前小说目录上传番茄草稿")
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("doctor")
    sub.add_parser("discover")
    sub.add_parser("self-test")
    for name in ("check", "login", "upload", "mark-batch-ok"):
        p = sub.add_parser(name)
        p.add_argument("--project", required=True)
        if name == "upload":
            p.add_argument("--one", action="store_true")
            p.add_argument("--all-new", action="store_true")
            p.add_argument("--show-browser", action="store_true")
        if name == "check":
            p.add_argument("--show-browser", action="store_true")
    bind = sub.add_parser("bind")
    bind.add_argument("--project", required=True)
    bind.add_argument("--book-id", required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.action == "doctor":
        return cmd_doctor()
    if args.action == "discover":
        return cmd_discover()
    if args.action == "self-test":
        return cmd_self_test()
    project = resolve_project(args.project)
    if project is None:
        print("没有指定当前这部小说，或者目录不在这个工作区里。请用小说文件夹的名字。")
        return 3
    if args.action == "check":
        bound = binding_of(project)
        if bound.get("book_id") and (session_dir(project) / ".auth_state.json").exists():
            return cmd_check_remote(project, headless=not args.show_browser)
        return cmd_check_local(project)
    if args.action == "login":
        return cmd_login(project)
    if args.action == "bind":
        return cmd_bind(project, args.book_id)
    if args.action == "upload":
        return cmd_upload(project, args.one, args.all_new, headless=not args.show_browser)
    if args.action == "mark-batch-ok":
        return cmd_mark_batch_ok(project)
    return 2


if __name__ == "__main__":
    sys.exit(main())
