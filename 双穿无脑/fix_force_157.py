# -*- coding: utf-8 -*-
# 强制替换157.10章的关键段落

path = r'c:\Users\xiaol\Desktop\小说\双穿无脑\正文121-160章.txt'

with open(path, encoding='utf-8-sig') as f:
    lines = f.readlines()

print(f"总行数: {len(lines)}")
print(f"L2925内容: {repr(lines[2924][:80])}")
print(f"L2927内容: {repr(lines[2926][:80])}")
print(f"L2929内容: {repr(lines[2928])}")

# 不管匹配与否，直接按行号替换L2925-2933
new_section = [
    '    "是！"步子山猛地挺直了腰板，但双腿依然在打摆子，他用一种几乎是嘶吼，又像是见鬼般的音调念道："三年！自从上次资产突破百亿之后的这三年！交州通天商号全盘整合统计：包含军工钢铁厂利润、大南洋香料群岛倾销收入、对江东曹魏的独家药材垄断、以及新开辟的印度洋航线和中东战马贸易……"\r\n',
    '    \r\n',
    '    他深吸一口气，翻到总账最后一页："我方当前总资产结余……黄金！纯金！！稳定维持在八千万两规模！！！"\r\n',
    '    \r\n',
    '    整个办公室里的空气瞬间凝固。\r\n',
    '    \r\n',
    '    八千万两纯金——这个天文数字代表着交州三年来稳固的经济霸权地位。这不是一次性的爆发，而是四大经济支柱持续运转后的恐怖积累！\r\n',
    '    \r\n',
    '    稳定维持在八千万两规模！这意味着什么？\r\n',
]

# 强制替换 indices 2924-2932 (9行)
lines[2924:2933] = new_section
print("✓ 已强制替换L2925-2933")

# 替换吴凡的对话 - 在附近行搜索
for i in range(2900, 2920):
    if '把三年大账核准报表' in lines[i]:
        old_line = lines[i]
        lines[i] = lines[i].replace(
            '把三年大账核准报表拿来，念给我听听。这段时间光顾着搞基建，都没注意到底赚了多少。',
            '把三年总账盘点报表拿来，念给我听听。药物、军备、粮食、香料四大支柱，是时候系统梳理一下整体情况了。'
        )
        print(f"✓ L{i+1}吴凡对话已替换")
        print(f"  旧: {old_line[:60]}")
        print(f"  新: {lines[i][:60]}")
        break

with open(path, 'w', encoding='utf-8-sig') as f:
    f.writelines(lines)

print(f"\n✓ 完成！新总行数: {len(lines)}")
print("157.10章已从'百亿突破'改为'经济总盘点'")
