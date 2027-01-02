"""番茄小说批量定时发布，通过现有 Colab 和发布工具运行。"""
from dataclasses import dataclass
from datetime import datetime, timedelta
import hashlib
import importlib.util
import inspect
import json
from pathlib import Path
import re
import tempfile
from urllib.parse import urljoin, urlsplit
from zoneinfo import ZoneInfo
import fcntl

BEIJING = ZoneInfo("Asia/Shanghai")
PROJECT = Path("/content/fanqie-publisher")
HEADING = re.compile(r"^第([0-9一二三四五六七八九十百千零〇两]+)章[ \t　 ]+([^\r\n]+)$", re.M)


@dataclass(frozen=True)
class Book:
    account: str
    title: str
    book_id: str
    manuscript: Path
    receipts: Path
    times: tuple[str, ...] = ("07:00", "11:00")

    def __post_init__(self):
        if not re.fullmatch(r"[a-z0-9-]+", self.account):
            raise ValueError("账号配置需使用独立的英文标识。")
        if not self.title.strip() or (self.book_id and not re.fullmatch(r"[0-9]+", self.book_id)):
            raise ValueError("请核对番茄作品名称和数字 ID。")
        if not self.times or tuple(sorted(set(self.times))) != self.times:
            raise ValueError("每天的排期时刻必须唯一并按时间排序。")
        for value in self.times:
            if datetime.strptime(value, "%H:%M").strftime("%H:%M") != value:
                raise ValueError("排期时刻格式为 HH:MM。")


def chapter_number(label):
    if label.isascii():
        return int(label)
    if any(character.isascii() for character in label):
        raise ValueError(f"章号格式混用：{label}")
    digits = dict(zip("零一二三四五六七八九", range(10)))
    digits.update({"〇": 0, "两": 2})
    units = {"十": 10, "百": 100, "千": 1000}
    total = digit = 0
    for character in label:
        if character in units:
            total += (digit or 1) * units[character]
            digit = 0
        else:
            digit = digits[character]
    return total + digit


def manuscript_chapters(raw):
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    if "\r" in text:
        raise ValueError("正文存在无法识别的换行。")
    headings = list(HEADING.finditer(text))
    numbers = [chapter_number(mark[1]) for mark in headings]
    if not numbers or numbers != list(range(1, len(numbers) + 1)):
        raise ValueError("正式正文必须从第 1 章开始，章号连续且唯一。")
    result = []
    for index, mark in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        body = text[mark.end():end].strip("\n")
        if not body.strip():
            raise ValueError(f"第 {index + 1} 章正文为空。")
        result.append((str(index + 1), mark[2], body))
    return result


def chapter_slots(start, end, first_slot, times):
    if first_slot.utcoffset() is None or first_slot.second or first_slot.microsecond:
        raise ValueError("起始排期必须包含时区，并精确到分钟。")
    first = first_slot.astimezone(BEIJING)
    if first.strftime("%H:%M") not in times:
        raise ValueError(f"起始时刻必须是北京时间 {', '.join(times)} 之一。")
    first_index = times.index(first.strftime("%H:%M"))
    slots = {}
    for number in range(start, end + 1):
        day, index = divmod(first_index + number - start, len(times))
        clock = datetime.strptime(times[index], "%H:%M").time()
        slots[number] = datetime.combine(first.date() + timedelta(days=day), clock, BEIJING)
    return slots


def preview(book, start, end, first_slot, *, use_ai):
    if type(use_ai) is not bool:
        raise ValueError("请按本批实际情况明确填写是否使用 AI。")
    raw = book.manuscript.read_bytes()
    chapters = manuscript_chapters(raw)
    if not 1 <= start <= end <= len(chapters):
        raise ValueError(f"可选范围为 1 至 {len(chapters)} 章。")
    slots = chapter_slots(start, end, first_slot, book.times)
    approved = {
        "account": book.account, "book": book.title, "book_id": book.book_id,
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "use_ai": use_ai, "chapters": [
            {"number": number, "title": chapters[number - 1][1],
             "scheduled_beijing": slots[number].isoformat()}
            for number in slots
        ],
    }
    encoded = json.dumps(approved, ensure_ascii=False, sort_keys=True).encode()
    return {**approved, "approval_sha256": hashlib.sha256(encoded).hexdigest()}


class Publisher:
    def __init__(self, book):
        self.book = book
        spec = importlib.util.spec_from_file_location("fanqie_release_upstream", PROJECT / "fanqie_upload.py")
        self.publisher = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.publisher)
        # One account per storage state, outside the mounted Drive.
        auth_dir = Path("/content/fanqie-runtime") / book.account
        auth_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.publisher.AUTH_FILE = auth_dir / "auth.json"
        self.popup_fix_installed = False

    async def read_editor_body(self, editor):
        return await editor.evaluate("""node => {
            const clean = node.cloneNode(true);
            clean.querySelectorAll(".ProseMirror-widget, img.ProseMirror-separator, br.ProseMirror-trailingBreak")
                .forEach(el => el.remove());
            return Array.from(clean.children).map(block => {
                const breaks = Array.from(block.querySelectorAll("br"));
                for (const br of breaks) {
                    if (br.parentNode === block && block.childNodes.length === 1) br.remove();
                    else br.replaceWith(clean.ownerDocument.createTextNode('\\n'));
                }
                return block.textContent;
            }).join('\\n');
        }""")


    def same_body(self, actual, expected):
        # The editor can expose a final empty block after prose. Body boundaries
        # are already stripped in load_chapters, so permit only its one newline.
        return actual == expected or (
            not expected.endswith("\n") and actual == expected + "\n"
        )


    def same_words(self, actual, expected):
        return actual.replace("\n", "") == expected.replace("\n", "")


    async def type_paragraphs(self, page, editor, body, expected_existing):
        current = await self.read_editor_body(editor)
        if current != expected_existing:
            raise RuntimeError("编辑器内容在填写过程中发生了变化，已停止。")
        if current:
            selected = await editor.evaluate("""node => {
                node.focus();
                const selection = node.ownerDocument.getSelection();
                if (!selection) return false;
                const range = node.ownerDocument.createRange();
                range.selectNodeContents(node);
                selection.removeAllRanges();
                selection.addRange(range);
                return selection.anchorNode === node && selection.focusNode === node;
            }""")
            if not selected:
                raise RuntimeError("无法安全选中已有正文，已停止。")
            await page.keyboard.press("Backspace")
            await page.wait_for_timeout(250)
            if (await self.read_editor_body(editor)).strip():
                raise RuntimeError("编辑器中仍有旧正文，已停止。")
        else:
            await editor.focus()

        for index, line in enumerate(body.split("\n")):
            if index:
                await page.keyboard.press("Enter")
            if line:
                await page.keyboard.insert_text(line)


    async def wait_for_body_count(self, page):
        for _ in range(10):
            count = await self.publisher._get_word_count(page)
            if count >= 1000:
                return count
            await page.wait_for_timeout(500)
        return await self.publisher._get_word_count(page)


    async def commit_chapter_fields(self, page, editor, title_input, number, title):
        number_input = page.locator(
            'input[type="text"]:not([placeholder="请输入标题"]):visible'
        ).first
        await number_input.press("Control+a")
        await page.keyboard.press("Backspace")
        await page.keyboard.type(str(number))
        await title_input.press("Control+a")
        await page.keyboard.press("Backspace")
        await page.keyboard.insert_text(title)
        # Commit the controlled fields after the body editor's updates settle and
        # give the page a moment to clear the validation shown for empty fields.
        await editor.focus()
        await page.wait_for_timeout(500)


    async def fill_exact(self, page, number, title, body, *, verified_partial=None):
        title_input = page.locator('input[placeholder="请输入标题"]')
        editor = page.locator(".ProseMirror").first
        existing_body = await self.read_editor_body(editor)
        if verified_partial is not None and existing_body != verified_partial:
            raise RuntimeError(f"第 {number} 章草稿在核对后发生变化，已停在提交前。")
        if (verified_partial is None and existing_body.strip()
                and not self.same_words(existing_body, body)):
            raise RuntimeError(f"第 {number} 章编辑器里有不同正文，已停在提交前。")
        count = await self.wait_for_body_count(page) if self.same_body(existing_body, body) else 0
        if count < 1000:
            print(f"第 {number} 章正在用编辑器键盘事件逐段写入。", flush=True)
            await self.type_paragraphs(page, editor, body, existing_body)
            # Blur the body so the site can commit its form state. A matching
            # editor DOM alone does not establish that the site counted the text.
            await title_input.focus()
            count = await self.wait_for_body_count(page)

        await self.commit_chapter_fields(page, editor, title_input, number, title)
        rendered = await self.read_editor_body(editor)
        actual_title = await title_input.input_value()
        actual_number = await page.evaluate(self.publisher._READ_CHAPTER_NUM_JS)
        if not self.same_body(rendered, body) or actual_title != title or actual_number != str(number):
            raise RuntimeError(
                f"第 {number} 章编辑器回读不同，已停在提交前。"
                f"章号={'一致' if actual_number == str(number) else '不同'}，"
                f"标题={'一致' if actual_title == title else '不同'}，"
                f"正文字符={len(rendered)}/{len(body)}，"
                f"行数={len(rendered.splitlines())}/{len(body.splitlines())}，"
                f"忽略换行后文字={'一致' if self.same_words(rendered, body) else '不同'}。"
            )
        if count < 1000:
            source_count = sum(character.isalnum() for character in body)
            raise RuntimeError(
                f"第 {number} 章回读一致，但番茄编辑器计数为 {count}，"
                f"原稿有 {source_count} 个文字或数字字符。已在提交前暂停。"
            )
        print(f"第 {number} 章标题、正文和换行已逐字回读核对，番茄计数 {count}。", flush=True)


    async def click_continue_editing(self, button, dialog):
        try:
            await button.click(timeout=2000)
        except self.publisher.PWTimeout:
            if await dialog.is_visible():
                return
            print("草稿提示已关闭，继续检查当前发布页面。", flush=True)


    def install_popup_fix(self):
        if self.popup_fix_installed:
            return
        # Apply only to the pinned upstream publish flow. Keep its confirmation and
        # scheduling behavior while allowing the state machine to recheck the dialog.
        original = self.publisher._navigate_to_publish_settings
        source = inspect.getsource(original)
        old = '                await draft_btn.first.click()\n'
        new = (
            '                await _drive_click_continue_editing(\n'
            '                    draft_btn.first, page.locator("text=是否继续编辑").first)\n'
        )
        if source.count(old) != 1:
            raise RuntimeError("发布脚本版本有变，无法安全应用草稿弹窗修正。")
        self.publisher._drive_click_continue_editing = self.click_continue_editing
        exec(compile(source.replace(old, new), str(PROJECT / "fanqie_upload.py"), "exec"),
             vars(self.publisher))
        self.popup_fix_installed = True


    def is_empty_draft(self, draft, chapter, actual_number, actual_title, actual_body):
        number, title, _ = chapter
        placeholders = {"", "第章", "第0章", f"第{number}章", "未命名", "无标题", "请输入标题"}
        listed_title = str(draft.get("title") or "").strip()
        listed_title_matches = (
            listed_title == title
            or (self.publisher.chapter_title_num(listed_title) == int(number)
                and self.publisher._strip_chapter_prefix(listed_title) == title)
        )
        # Autosave can persist the chapter number and title before the body.
        # Reuse that draft only when both the list and the editor agree it is empty.
        return (
            str(draft.get("word_number")) == "0"
            and not actual_body.strip()
            and actual_number in (None, "", "0", number)
            and (actual_title == title or re.sub(r"\s+", "", actual_title) in placeholders)
            and (listed_title_matches or re.sub(r"\s+", "", listed_title) in placeholders)
        )


    def is_incomplete_draft(self, draft, actual, expected):
        prefix = actual.rstrip("\n")
        # Autosave can capture a long run of complete paragraphs before the last
        # edits arrive. Reuse an untitled draft only when its saved text is an
        # exact prefix of the source and the draft-list count independently agrees.
        prefix_count = len(prefix.replace("\n", ""))
        return (
            str(draft.get("title") or "").strip() in {"", "未命名", "无标题", "未命名草稿"}
            and prefix_count >= 1000
            and str(draft.get("word_number")) == str(prefix_count)
            and expected.startswith(prefix + "\n")
            and len(expected.rstrip("\n")) > len(prefix)
        )


    async def submit_verified_draft(self, page, draft, chapter, schedule, use_ai):
        number, title, body = chapter
        draft_id = str(draft.get("item_id") or "")
        if not draft_id.isascii() or not draft_id.isdigit():
            raise RuntimeError("无法确认草稿 ID，请查看番茄草稿箱。")
        route = f"/main/writer/{self.book.book_id}/publish/{draft_id}"
        link = page.locator(f'a[href*="{route}"]:visible')
        if await link.count() != 1:
            raise RuntimeError("草稿箱未显示唯一的草稿编辑入口，现有草稿已保留。")
        url = urljoin(page.url, await link.get_attribute("href"))
        parsed = urlsplit(url)
        if f"{parsed.scheme}://{parsed.netloc}" != self.publisher.BASE_URL or parsed.path.rstrip("/") != route:
            raise RuntimeError("草稿编辑链接与目标作品或草稿 ID 不一致。")
        await page.goto(url)
        await self.publisher.wait_for_editor_ready(page, draft_action="继续编辑")
        if urlsplit(page.url).path.rstrip("/") != route:
            raise RuntimeError("打开的编辑器与草稿 ID 不一致。")

        title_input = page.locator('input[placeholder="请输入标题"]')
        editor = page.locator(".ProseMirror").first
        actual_title = await title_input.input_value()
        actual_number = await page.evaluate(self.publisher._READ_CHAPTER_NUM_JS)
        actual_body = await self.read_editor_body(editor)
        extras = await editor.evaluate("""node => {
            const media = "img, video, iframe, audio, [data-type=attachment]";
            const defaultHints = new Set([
                "作者有话说",
                "请输入作者有话说",
                "请输入作者有话说内容",
                "在这里可以设置作者有话说，支持添加图文及添加作品，实现作品之间跳转，帮助其他作品引流。",
                "开新书没思路？试试AI开书灵感，帮你生成大纲"
            ]);
            const cleanText = el => {
                if (el.tagName === "TEXTAREA") return el.value.trim();
                const copy = el.cloneNode(true);
                copy.querySelectorAll(".ProseMirror-widget").forEach(child => child.remove());
                return Array.from(copy.querySelectorAll("p"))
                    .map(p => p.textContent.trim()).filter(Boolean).join(" ");
            };
            const labels = el => [el, el.parentElement, el.parentElement?.parentElement]
                .filter(Boolean).map(part => part.tagName + "." + Array.from(part.classList).join("."));
            const images = el => Array.from(el.querySelectorAll(media))
                .filter(item => !item.closest(".ProseMirror-widget")
                    && !item.matches("img.ProseMirror-separator"))
                .map(item => ({ tag: item.tagName, context: labels(item) }));
            const found = images(node).map(item => ({ section: "正文媒体", ...item }));
            for (const el of document.querySelectorAll("[contenteditable=true], textarea")) {
                if (el === node || node.contains(el) || el.contains(node) ||
                    el.closest(".outline-editor") || !el.getClientRects().length ||
                    getComputedStyle(el).visibility === "hidden") continue;
                const raw = cleanText(el);
                const placeholder = el.getAttribute("data-placeholder") ||
                    el.getAttribute("aria-placeholder");
                const isHint = el.tagName !== "TEXTAREA" && (
                    defaultHints.has(raw) || (placeholder && raw === placeholder.trim()));
                const attachments = images(el);
                if ((raw && !isHint) || attachments.length) {
                    found.push({ section: "其他编辑区", context: labels(el),
                                 characters: raw.length,
                                 text_sample: raw.slice(0, 70), media: attachments });
                }
            }
            return found;
        }""")
        has_extra = bool(extras)
        if has_extra:
            print("检测到附加编辑区或媒体，现有草稿已保留。", flush=True)
        placeholder_titles = {"", "第章", "第0章", f"第{number}章", "未命名", "无标题", "请输入标题"}
        editor_title = re.sub(r"\s+", "", actual_title)
        empty = self.is_empty_draft(draft, chapter, actual_number, actual_title, actual_body)
        matches = actual_number == number and actual_title == title and self.same_body(actual_body, body)
        fields_match = (actual_number in (None, "", "0", number)
                        and (actual_title == title or editor_title in placeholder_titles))
        recoverable = fields_match and bool(actual_body.strip()) and self.same_words(actual_body, body)
        partial = fields_match and self.is_incomplete_draft(draft, actual_body, body)
        print(f"草稿回读：章号={actual_number or '空'}，正文字符={len(actual_body.strip())}，"
              f"草稿箱字数={draft.get('word_number')}，附加内容={'有' if has_extra else '无'}。", flush=True)
        if has_extra or not (empty or matches or recoverable or partial):
            raise RuntimeError(
                f"草稿未通过第 {number} 章校验，已保留。"
                f"草稿箱标题={draft.get('title')!r}，编辑器标题={actual_title!r}。")
        if empty:
            print(f"已核对草稿没有正文，正在填写第 {number} 章。", flush=True)
        elif partial:
            print(f"已核对草稿逐字匹配第 {number} 章开头，正在补全缺失的结尾。", flush=True)
        elif not matches:
            print(f"已核对草稿文字，正在恢复第 {number} 章原稿的标题与换行。", flush=True)
        else:
            print(f"草稿与第 {number} 章原稿一致，正在核对编辑器计数。", flush=True)
        await self.fill_exact(page, number, title, body,
                         verified_partial=actual_body if partial else None)

        if schedule:
            await self.publisher.publish_scheduled(page, *schedule, use_ai=use_ai)
        else:
            await self.publisher._navigate_to_publish_settings(page, use_ai=use_ai, draft_action="继续编辑")
            await self.publisher._submit_confirm_publish(page)


    async def submit_new_chapter(self, page, chapter, schedule, use_ai):
        editor_url = self.publisher.NEW_CHAPTER_URL_TPL.format(book_id=self.book.book_id)
        await page.goto(editor_url)
        if urlsplit(page.url).path.rstrip("/") != urlsplit(editor_url).path.rstrip("/"):
            raise RuntimeError("新章编辑页与目标作品不一致。")
        await self.publisher.wait_for_editor_ready(page, draft_action="继续编辑")
        done, description = await self.publisher.publish_one_chapter(
            page, editor_url, *chapter, schedule=schedule, use_ai=use_ai,
            max_retries=0, skip_first_goto=True, err_tag=chapter[0],
        )
        if not done:
            raise RuntimeError(f"第 {chapter[0]} 章上传已停止。{description}")


    async def read_chapter_items(self, page):
        address = self.publisher.CHAPTER_MANAGE_URL_TPL.format(book_id=self.book.book_id)
        async with page.expect_response(matches_response("chapter/chapter_list")) as first_page:
            async with page.expect_response(matches_response("volume/volume_list")) as volumes:
                await page.goto(address, wait_until="domcontentloaded")
        volume_data = await response_data(await volumes.value)
        volume_list = volume_data.get("volume_list")
        if not isinstance(volume_list, list) or len(volume_list) > 1:
            raise RuntimeError("本入口需要单卷作品。请先核对后台分卷。")
        data = await response_data(await first_page.value)
        rows, total = list_items(data, "item_list")
        while len(rows) < total:
            next_page = page.locator("li.arco-pagination-item-next:not(.arco-pagination-item-disabled)")
            async with page.expect_response(matches_response("chapter/chapter_list")) as later_page:
                await next_page.click()
            extra, observed_total = list_items(await response_data(await later_page.value), "item_list")
            if not extra or observed_total != total:
                raise RuntimeError("后台列表在分页时变化，请重新核对。")
            rows.extend(extra)
        if len(rows) != total:
            raise RuntimeError("后台章数与列表长度不一致。")
        for row in rows:
            row["pos"] = int(row["index"])
        return rows

    async def read_draft_items(self, page):
        tab = page.get_by_text("草稿箱", exact=True).first
        async with page.expect_response(matches_response("chapter/draft_list")) as drafts:
            await tab.click()
        return list_items(await response_data(await drafts.value), "draft_list", "item_list")

    def chapter_route(self, hrefs):
        target = f"/main/writer/chapter-manage/{self.book.book_id}"
        routes = set()
        for address in hrefs:
            url = urlsplit(address)
            if f"{url.scheme}://{url.netloc}" != self.publisher.BASE_URL:
                continue
            if url.path.rstrip("/") == target or url.path.startswith(target + "&"):
                routes.add(address)
        titled = {address for address in routes if urlsplit(address).path.startswith(target + "&")}
        routes = titled or routes
        if len(routes) != 1:
            raise RuntimeError("作品卡片没有提供唯一可用的章节管理链接，已停在提交前。")
        return routes.pop().replace(target, "/main/writer/chapter-manage/{book_id}", 1)


    async def verify_target_book(self, page):
        if not await self.publisher.goto_with_login_retry(page, self.publisher.BOOK_MANAGE_URL,
                                                    wait_until="domcontentloaded"):
            if "/login" in urlsplit(page.url).path:
                raise RuntimeError("番茄已跳回登录页，请重新运行登录格。")
            raise RuntimeError("本次未能打开番茄作品列表。")
        try:
            await page.wait_for_function(r"""id => {
                if (!document.body) return false;
                return Array.from(document.querySelectorAll('a[href*="chapter-manage/"]'))
                    .some(link => (link.getAttribute("href") || "")
                        .match(/chapter-manage\/(\d+)/)?.[1] === id);
            }""", arg=self.book.book_id, timeout=25000)
        except self.publisher.PWTimeout:
            if "/login" in urlsplit(page.url).path:
                raise RuntimeError("番茄已跳回登录页，请重新运行登录格。") from None
            has_shell = await page.evaluate("""() =>
                /我的小说|作品管理/.test(document.body?.innerText || '')
            """)
            if has_shell:
                raise RuntimeError("番茄后台已打开，但 25 秒内没有出现目标作品卡片。") from None
            raise RuntimeError("等待番茄作品列表渲染超时，后台页面仍未就绪。") from None
        books = await page.evaluate(self.publisher.BOOKS_JS)
        if not any(str(book.get("bookId")) == self.book.book_id and book.get("name") == self.book.title for book in books):
            raise RuntimeError("找到了目标作品 ID，但作品名未通过核对。")
        hrefs = await page.locator('a[href*="chapter-manage/"]').evaluate_all(
            "(links) => links.map(link => link.href)"
        )
        return self.chapter_route(hrefs)


    async def login(self):
        from io import BytesIO
        from PIL import Image as PILImage, ImageOps
        from IPython.display import Image, clear_output, display
        from playwright.async_api import TimeoutError as PlaywrightTimeout, async_playwright
        from pyvirtualdisplay import Display

        if not self.book.book_id:
            raise ValueError("请先在这本书的专用入口配置番茄作品 ID。")
        with Display(visible=False, size=(1280, 900)):
            async with async_playwright() as playwright:
                browser, context = await self.publisher.create_context(playwright, headless=False)
                try:
                    page = await context.new_page()
                    await page.set_viewport_size({"width": 1280, "height": 900})
                    if self.publisher.AUTH_FILE.is_file():
                        await self.verify_target_book(page)
                        return await self.publisher.save_auth(context)
                    await page.goto(self.publisher.ZONE_URL, wait_until="domcontentloaded", timeout=45_000)
                    await page.get_by_role("button", name="立即登录", exact=True).click(timeout=20_000)
                    await page.get_by_text("扫码登录", exact=True).click(timeout=20_000)
                    label = page.get_by_text("番茄作家助手扫码登录", exact=False).first
                    await label.wait_for(timeout=20_000)
                    books = page.get_by_text("作品管理", exact=True).first
                    print(f"请用 {self.book.account} 对应的番茄账号扫码。")
                    display_handle = display("正在加载番茄二维码……", display_id=True)
                    for _ in range(6):
                        await page.wait_for_timeout(2000)
                        if await books.is_visible():
                            break
                        box = await label.bounding_box()
                        qr_box = await page.evaluate("""label => {
                        const x = label.x + label.width / 2;
                        const y = label.y + label.height / 2;
                        return Array.from(document.querySelectorAll('canvas, img, svg'))
                            .map(el => ({el, r: el.getBoundingClientRect()}))
                            .filter(({el,r}) => r.width >= 85 && r.width <= 300 &&
                                Math.abs(r.width-r.height) < 20 && Math.abs(r.x+r.width/2-x) < 200 &&
                                Math.abs(r.y+r.height/2-y) < 260 && getComputedStyle(el).visibility === 'visible')
                            .sort((a,b) => Math.abs(a.r.x+a.r.width/2-x)+Math.abs(a.r.y+a.r.height/2-y) -
                                Math.abs(b.r.x+b.r.width/2-x)-Math.abs(b.r.y+b.r.height/2-y))
                            .map(({r}) => ({x:r.x,y:r.y,width:r.width,height:r.height}))[0] || null;
                    }""", box) if box else None
                        if qr_box:
                            screenshot = await page.screenshot(clip=qr_box, timeout=10000)
                            img = PILImage.open(BytesIO(screenshot)).convert("RGB")
                            img = img.resize((460, 460), PILImage.Resampling.NEAREST)
                            img = ImageOps.expand(img, border=28, fill="white")
                            output = BytesIO()
                            img.save(output, format="PNG")
                            display_handle.update(Image(data=output.getvalue()))
                    try:
                        await books.wait_for(timeout=100_000)
                    except PlaywrightTimeout:
                        return False
                    await self.verify_target_book(page)
                    return await self.publisher.save_auth(context)
                finally:
                    clear_output(wait=False)
                    await self.publisher.close_browser_safely(browser)

    async def publish(self, start, end, first_slot, *, use_ai, approval_sha256):
        from playwright.async_api import async_playwright

        if not self.book.book_id or not self.publisher.AUTH_FILE.is_file():
            raise RuntimeError("请先用本书入口完成扫码及作品核对。")
        plan = preview(self.book, start, end, first_slot, use_ai=use_ai)
        if approval_sha256 != plan["approval_sha256"]:
            raise ValueError("本批审批指纹不匹配，请重新预览并确认。")
        raw = self.book.manuscript.read_bytes()
        if hashlib.sha256(raw).hexdigest() != plan["source_sha256"]:
            raise RuntimeError("正式稿已变化，请重新预览。")
        chapters = manuscript_chapters(raw)
        self.book.receipts.mkdir(parents=True, exist_ok=True)
        guard_path = self.publisher.AUTH_FILE.with_name("publish.lock")
        with guard_path.open("a") as guard:
            fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.publisher.fill_chapter = self.fill_exact
            self.install_popup_fix()
            async with async_playwright() as playwright:
                browser = await playwright.chromium.launch(headless=True)
                try:
                    context = await browser.new_context(
                        storage_state=str(self.publisher.AUTH_FILE), timezone_id="Asia/Shanghai"
                    )
                    await context.grant_permissions(
                        ["clipboard-read", "clipboard-write"], origin=self.publisher.BASE_URL
                    )
                    page = await context.new_page()
                    self.publisher.CHAPTER_MANAGE_URL_TPL = await self.verify_target_book(page)
                    return await self.publish_batch(page, chapters, plan)
                finally:
                    await self.publisher.close_browser_safely(browser)

    async def publish_batch(self, page, chapters, plan):
        entries = plan["chapters"]
        start, end = entries[0]["number"], entries[-1]["number"]
        path = self.book.receipts / f"batch-{start}-{end}-{plan['approval_sha256']}.json"
        pending_path = self.book.receipts / "pending.json"
        saved = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        pending = json.loads(pending_path.read_text(encoding="utf-8")) if pending_path.is_file() else None
        if saved and saved.get("plan") != plan:
            raise RuntimeError("已保存回执与本批计划不一致。")
        if pending and pending.get("approval_sha256") != plan["approval_sha256"]:
            raise RuntimeError("本书另有待对账的提交，请先核对后台及 pending.json。")

        async def read_verified():
            rows = await self.read_chapter_items(page)
            rows.sort(key=lambda row: int(row["pos"]))
            ids = [str(row.get("item_id") or "") for row in rows]
            if (not start - 1 <= len(rows) <= end or len(ids) != len(set(ids)) or "" in ids
                    or [int(row["pos"]) for row in rows] != list(range(1, len(rows) + 1))):
                raise RuntimeError("后台已有章数、章号或章节 ID 与本批范围不符。")
            for row, (number, title, _) in zip(rows, chapters):
                remote = row.get("title") or ""
                if (self.publisher.chapter_title_num(remote) != int(number)
                        or self.publisher._strip_chapter_prefix(remote) != title):
                    raise RuntimeError(f"后台第 {number} 章标题与正式稿不一致。")
            return rows

        def receipt_row(row, entry):
            slot = datetime.fromisoformat(entry["scheduled_beijing"])
            if int(row.get("timer_time") or 0) != int(slot.timestamp()):
                raise RuntimeError(f"后台第 {entry['number']} 章排期与计划不符。")
            return {**entry, "item_id": str(row["item_id"]), "status": row.get("display_status")}

        rows = await read_verified()
        base = rows[:start - 1]
        base_ids = [str(row["item_id"]) for row in base]
        first_timestamp = datetime.fromisoformat(entries[0]["scheduled_beijing"]).timestamp()
        if any(int(row.get("timer_time") or 0) >= first_timestamp for row in base):
            raise RuntimeError("本批开始时间早于或等于已有章节的排期。")
        records = saved.get("confirmed", [])
        if saved and saved.get("base_ids") != base_ids:
            raise RuntimeError("后台已有章节 ID 与本批回执不同。")
        remote = rows[start - 1:]
        if len(records) > len(remote):
            raise RuntimeError("后台缺少已确认的章节，请先对账。")
        for record, row, entry in zip(records, remote, entries):
            if receipt_row(row, entry)["item_id"] != record["item_id"]:
                raise RuntimeError("已确认章节的后台 ID 已变化。")

        def save_confirmed():
            atomic_json(path, {"plan": plan, "base_ids": base_ids, "confirmed": records})

        if pending:
            number = pending["number"]
            if pending.get("base_ids") != base_ids:
                raise RuntimeError("后台旧章节 ID 已变化，待对账提交未确认。")
            if number == start + len(records) - 1 and len(remote) == len(records):
                pending_path.unlink()
            elif number == start + len(records) and len(remote) == len(records) + 1:
                records.append(receipt_row(remote[-1], entries[len(records)]))
                save_confirmed()
                pending_path.unlink()
            else:
                raise RuntimeError(f"第 {number} 章提交结果未确认，请核对后台和草稿。")
        if len(remote) != len(records):
            raise RuntimeError("后台存在本批回执未覆盖的章节，请先对账。")

        for entry in entries[len(records):]:
            number = entry["number"]
            slot = datetime.fromisoformat(entry["scheduled_beijing"])
            if slot < datetime.now(BEIJING) + timedelta(hours=1):
                raise RuntimeError(f"第 {number} 章离计划发布时间不足一小时。")
            if hashlib.sha256(self.book.manuscript.read_bytes()).hexdigest() != plan["source_sha256"]:
                raise RuntimeError("正式稿在发布过程中发生变化。")
            drafts, count = await self.read_draft_items(page)
            if int(count) != len(drafts) or len(drafts) > 1:
                raise RuntimeError("草稿箱没有唯一可核对的草稿。")
            schedule = (slot.strftime("%Y-%m-%d"), slot.strftime("%H:%M"))
            chapter = chapters[number - 1]
            atomic_json(pending_path, {"approval_sha256": plan["approval_sha256"],
                                       "base_ids": base_ids, "number": number})
            if drafts:
                await self.submit_verified_draft(page, drafts[0], chapter, schedule, plan["use_ai"])
            else:
                await self.submit_new_chapter(page, chapter, schedule, plan["use_ai"])
            rows = await read_verified()
            previous_ids = base_ids + [record["item_id"] for record in records]
            if len(rows) != number or [str(row["item_id"]) for row in rows[:-1]] != previous_ids:
                raise RuntimeError("提交后章节列表与预期不符，已保留待对账记录。")
            records.append(receipt_row(rows[-1], entry))
            save_confirmed()
            pending_path.unlink()
            print(f"第 {number} 章已回读确认，排期北京时间 {slot:%m-%d %H:%M}。")
        return records


def atomic_json(path, item):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as file:
        temporary = Path(file.name)
        try:
            json.dump(item, file, ensure_ascii=False, indent=2)
            file.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)

def matches_response(route):
    return lambda response: (
        response.request.method == "GET"
        and f"/{route}/" in urlsplit(response.url).path + "/"
    )


async def response_data(response):
    payload = await response.json()
    if not response.ok or payload.get("code", 0) not in (0, "0"):
        raise RuntimeError("番茄后台拒绝了读取请求。")
    if not isinstance(payload.get("data"), dict):
        raise RuntimeError("番茄后台没有返回列表数据。")
    return payload["data"]


def list_items(data, *keys):
    total = data.get("total_count", data.get("total"))
    items = next((data[key] for key in keys if isinstance(data.get(key), list)), None)
    if type(total) is not int or items is None or total < len(items):
        raise RuntimeError("番茄后台缺少可靠的列表和总数。")
    return items, total
