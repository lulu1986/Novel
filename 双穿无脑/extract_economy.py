# -*- coding: utf-8 -*-
"""
遍历全文1-180章，提取干净的经济数据：
- 现代余额/收入
- 三国收入（黄金、财物）
- 商品价格
- 现代→三国物品
- 三国→现代物品及变现
"""
import re, os

BASE = r'c:\Users\xiaol\Desktop\小说\双穿无脑'
FILES = [
    '正文1-20章.txt',
    '正文21-40章.txt',
    '正文41-60章.txt',
    '正文61-80章.txt',
    '正文81-100章.txt',
    '正文101-120章.txt',
    '正文121-160章.txt',
    '正文161-180章.txt',
]

# ── 现代→三国 商品关键词 ──
MODERN_TO_3K = [
    ('打火机', '打火机'),
    ('玻璃弹珠|玻璃球', '玻璃弹珠/球'),
    ('玻璃杯', '玻璃杯'),
    ('玻璃镜|穿衣镜', '玻璃镜'),
    ('玻璃', '玻璃制品'),
    ('白砂糖|白糖|糖', '白糖'),
    ('精制盐|精盐|食盐', '精盐'),
    ('二锅头|白酒|高纯度.*酒', '白酒/二锅头'),
    ('老干妈', '老干妈'),
    ('味精', '味精'),
    ('抗生素|青霉素|消炎药', '抗生素/消炎药'),
    ('麻沸散', '麻沸散'),
    ('血玉灵液|神药', '血玉灵液'),
    ('手机', '手机'),
    ('打印机', '打印机'),
    ('望远镜|千里眼', '望远镜'),
    ('指南针|罗盘', '指南针'),
    ('钢铁|神钢|坩埚钢', '坩埚高碳钢'),
    ('越野车|SUV', '越野车/SUV'),
    ('挖掘机|工程车', '挖掘机/工程车'),
    ('联合收割机', '联合收割机'),
    ('发电机', '发电机'),
    ('水泥', '水泥'),
    ('化肥|复合肥', '化肥'),
    ('炸药|TNT|火药', '炸药'),
    ('金属钠', '金属钠武器'),
    ('弩机|连弩|钢弩', '现代改良弩机'),
    ('防弹衣|防弹', '防弹装备'),
    ('雪茄|烟', '雪茄/烟草'),
    ('威士忌|洋酒', '洋酒'),
]

# ── 三国→现代 物品关键词 ──
THREE_TO_MODERN = [
    ('五铢钱|铜钱', '五铢钱/铜钱'),
    ('玉佩|玉器|玉', '玉器'),
    ('黄金|金锭|金块|金子', '黄金'),
    ('白银|银锭|银两', '白银'),
    ('野参|人参|药材', '古代药材'),
    ('青囊书|华佗', '华佗青囊书'),
    ('古董|字画|古物', '古董字画'),
    ('蜀锦', '蜀锦'),
    ('蜀茶|茶叶', '古代茶叶'),
]

# ── 提取现代余额 ──
RE_BALANCE = [
    re.compile(r'余额[：:为]?\s*([\d,，.]+)\s*元'),
    re.compile(r'余额[：:为]?\s*([\d.]+)\s*万'),
    re.compile(r'余额[：:\s]*([\d,，]+\.?\d*)\s*元'),
    re.compile(r'当前余额[为：:]?\s*([\d,，.]+)\s*万?元?'),
    re.compile(r'银行卡余额[：:为]?\s*([\d,，.]+\.?\d*)\s*元'),
    re.compile(r'突破(百亿|千万|百万|亿元|十亿|百万)'),
]
RE_INCOME_M = [
    re.compile(r'收入\s*([\d,，.]+)\s*(万?元|亿元|亿)'),
    re.compile(r'人民币\s*([\d,，.]+)\s*(元|万|亿)'),
    re.compile(r'卖.*?(?:得|换|收|赚|到)\s*([\d,，.]+)\s*(万?元|亿元)'),
    re.compile(r'([\d,，.]+)\s*(万元|亿元|万人民币)'),
]

# ── 提取三国金钱 ──
RE_3K_GOLD = [
    re.compile(r'([\d百千万十两]+两)\s*(黄金|纯金|白银|金子|银两|金锭)'),
    re.compile(r'黄金\s*([\d百千万十]+万?两?)'),
    re.compile(r'([\d百千万]+万两)\s*黄金'),
    re.compile(r'八千万两|百亿.*黄金|数千万两'),
]

# ── 提取物品价格 ──
RE_PRICE_ITEMS = [
    # 物品 + 价格  (价格在后)
    (re.compile(r'(玻璃[杯球镜]|白糖|精盐|食盐|白酒|二锅头|抗生素|血玉灵液|蜀锦|蜀茶|茶叶).*?([一二三四五六七八九十百千万\d]+[两金贯钱文元][万两]?)'),
     lambda m: f'{m.group(1)} → {m.group(2)}'),
    # 价格 + 物品  (价格在前)
    (re.compile(r'([一二三四五六七八九十百千万\d]+[两金贯钱文]{1,2})\s*(?:一|一个|每个|一瓶|每瓶)?\s*(玻璃|白糖|精盐|白酒|盐|镜子|香料)'),
     lambda m: f'{m.group(2)} → {m.group(1)}'),
    # 现代金额 + 物品
    (re.compile(r'([\d,]+\.?\d*\s*万元|[\d.]+亿元|[\d.]+亿人民币).{0,15}(血玉灵液|药|蜀锦|订单|保证金|定金|入场费)'),
     lambda m: f'{m.group(2)} → {m.group(1)}'),
    # 单价/入场费
    (re.compile(r'(?:单价|单瓶|入场费|每瓶)[：:为约]?\s*([\d,，.]+\s*万?亿?元)'),
     lambda m: f'单价/入场费 → {m.group(1)}'),
    # 亿美元
    (re.compile(r'([\d.]+亿\s*美元|[\d.]+\s*亿美元)'),
     lambda m: f'{m.group(1)}'),
]


def clean(s):
    """去除多余空白"""
    return re.sub(r'\s+', ' ', s).strip()

def find_by_kw(text, keywords):
    """在文本中查找关键词，返回命中的标准名"""
    found = []
    for pattern, label in keywords:
        if re.search(pattern, text):
            if label not in found:
                found.append(label)
    return found

def extract_prices(text):
    """从文本中提取价格信息，返回简洁列表"""
    prices = []
    for rx, fmt in RE_PRICE_ITEMS:
        for m in rx.finditer(text):
            try:
                s = fmt(m)
            except Exception:
                s = m.group(0)
            s = clean(s)
            # 过滤掉过长或无意义的匹配
            if len(s) <= 25 and s not in prices and '下' not in s and '渠道' not in s:
                prices.append(s)
    return prices[:8]

def extract_modern_income(text):
    """提取现代收入/余额，返回简洁描述"""
    results = []
    # 余额里程碑
    for rx in RE_BALANCE:
        for m in rx.finditer(text):
            s = clean(m.group(0))
            if len(s) <= 30 and s not in results:
                results.append(s)
    # 大额收入
    for rx in RE_INCOME_M:
        for m in rx.finditer(text):
            s = clean(m.group(0))
            if len(s) <= 30 and s not in results:
                results.append(s)
    return results[:6]

def extract_3k_income(text):
    """提取三国收入（金银铜等）"""
    results = []
    for rx in RE_3K_GOLD:
        for m in rx.finditer(text):
            s = clean(m.group(0))
            if len(s) <= 30 and s not in results:
                results.append(s)
    return results[:5]


def split_chapters(text):
    """按章节分割文本，返回 [(章节标题, 内容), ...]"""
    # 匹配：第X章、第X.X章 等
    pattern = re.compile(
        r'^第\s*[\d一二三四五六七八九十百]+(?:\.\d+)?章[^\n]*$',
        re.MULTILINE
    )
    titles = [(m.start(), m.group(0).strip()) for m in pattern.finditer(text)]
    chapters = []
    for i, (start, title) in enumerate(titles):
        end = titles[i+1][0] if i+1 < len(titles) else len(text)
        content = text[start:end]
        chapters.append((title, content))
    return chapters


def process_all():
    all_chapters = []
    for fn in FILES:
        fpath = os.path.join(BASE, fn)
        if not os.path.exists(fpath):
            continue
        with open(fpath, encoding='utf-8-sig', errors='ignore') as f:
            text = f.read()
        chapters = split_chapters(text)
        all_chapters.extend(chapters)
        print(f'  {fn}: {len(chapters)} 章')
    return all_chapters


def format_list(items):
    if not items:
        return '无'
    return '、'.join(items)


def main():
    print('开始提取...')
    chapters = process_all()
    print(f'共 {len(chapters)} 章节')

    lines = [
        '# 双穿三国 经济数据手册',
        '',
        '> 覆盖范围：第1章～第180章  ',
        '> 格式：三国收入 / 现代收入 / 商品价格 / 现代→三国物品 / 三国→现代物品',
        '',
        '---',
        '',
    ]

    for title, content in chapters:
        # 去掉章节标题本身，取正文
        body = content[len(title):]

        modern_income = extract_modern_income(body)
        income_3k = extract_3k_income(body)
        prices = extract_prices(body)
        m_to_3k = find_by_kw(body, MODERN_TO_3K)
        t_to_m = find_by_kw(body, THREE_TO_MODERN)

        # 如果全部无数据，跳过
        if not any([modern_income, income_3k, prices, m_to_3k, t_to_m]):
            lines.append(f'## {title}')
            lines.append('无经济数据，跳过')
            lines.append('')
            continue

        lines.append(f'## {title}')
        lines.append(f'- **三国收入**：{format_list(income_3k)}')
        lines.append(f'- **现代收入/余额**：{format_list(modern_income)}')
        if prices:
            lines.append(f'- **价格**：{format_list(prices)}')
        else:
            lines.append(f'- **价格**：无')
        lines.append(f'- **现代→三国**：{format_list(m_to_3k)}')
        lines.append(f'- **三国→现代**：{format_list(t_to_m)}')
        lines.append('')

    out = os.path.join(BASE, '经济数据手册.md')
    with open(out, 'w', encoding='utf-8-sig') as f:
        f.write('\n'.join(lines))

    print(f'完成！已写入：{out}')
    print(f'总行数：{len(lines)}')


if __name__ == '__main__':
    main()
