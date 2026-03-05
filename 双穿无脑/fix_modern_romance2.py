# -*- coding: utf-8 -*-
import io

with io.open('章节规划.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix 119: insert 119.1 and 119.2 between 119 and 120
old = u'虫洞猜想浮出水面\n第120章  摊牌与合作【现】'
new = (u'虫洞猜想浮出水面\n'
       u'第119.1章 苏妍来了【现】        ——⚡深夜手机震·苏妍：我在楼下·吴凡停了三秒·回了两个字：上来\n'
       u'第119.2章 天亮她走了【现】      ——天刚亮·苏妍穿好制服·背对着整理领口·"不要你负责"·吴凡:"我知道"·她走到门口停了一秒·没回头·关上了门·两人都清楚这是开始·也是结束\n'
       u'第120章  摊牌与合作【现】')
if old in content:
    content = content.replace(old, new)
    print('OK 119')
else:
    print('FAIL 119')

# Fix character index
old2 = (u'陈薇            第054章     现代·女警·红河商会会长之女\n'
        u'  陈薇父亲（红河商会会长）第055章     现代·商界大佬·陈薇之父·后成吴凡商业盟友\n'
        u'  苏定方          第034章     现代·军区司令·苏妍之父·暗中庇护青囊医药')
new2 = (u'陈薇            第054章     现代·女警·红河商会会长之女\n'
        u'                  第109.1章   【那一夜】说不清楚的那种·她没再问·但也没离开\n'
        u'                  第626章     铜铜出生·无婚约·各自都懂\n'
        u'  陈薇父亲（红河商会会长）第055章     现代·商界大佬·陈薇之父·后成吴凡商业盟友\n'
        u'  苏定方          第034章     现代·军区司令·苏妍之父·暗中庇护青囊医药\n'
        u'  苏妍            第034章     现代·苏定方之女·军人出身·眼光犀利·说话不绕弯子\n'
        u'                  第075.1章   散场后私下堵人·"我想自己问"\n'
        u'                  第119.1章   【那一夜】深夜两个字：上来\n'
        u'                  第119.2章   天亮穿制服走·"不要你负责"·之后心照不宣·无婚约')
if old2 in content:
    content = content.replace(old2, new2)
    print('OK index')
else:
    print('FAIL index')

with io.open('章节规划.txt', 'w', encoding='utf-8') as f:
    f.write(content)
print('saved')
