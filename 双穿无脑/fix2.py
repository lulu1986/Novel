with open('正文41-60章.txt', 'r', encoding='utf-8') as f:
    content = f.read()

old = content[content.find('    他立刻坐到电脑前'):content.find('第044章 诸葛亮使吴')]

new = """    他换了衣服出门，开车直奔附近最大的超市。

    要带回去的东西其实不复杂。精盐、白糖、二锅头，这三样是最稳定的通货，三国那边需求大、换钱快。再加上几件用得上的日用品，一趟车能装多少就装多少。

    绿框才三立方分米，装不了太多，得精打细算。

    吴凡推着购物车在货架间慢慢走，把东西一件件放进去，心里默默盘算着分量和比价，跟挑菜的大爷大妈没什么两样。

    """

content = content[:content.find('    他立刻坐到电脑前')] + new + content[content.find('第044章 诸葛亮使吴'):]

with open('正文41-60章.txt', 'w', encoding='utf-8') as f:
    f.write(content)

print('Done. Removed', len(old), 'chars, added', len(new), 'chars.')
