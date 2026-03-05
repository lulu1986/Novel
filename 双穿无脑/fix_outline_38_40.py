import io

file_path = '章节规划.txt'

with io.open(file_path, 'r', encoding='utf-8-sig') as f:
    content = f.read()

old_str = """第037章  前老板登门【现】       ——⚡前老板找上门"借50万"·吴凡助理三句话送走他
第038章  ◆诸葛亮              ——诸葛亮抵达建业·吴凡第一眼就认出来了
第039章  舌战前夜              ——群儒摩拳擦掌·吴凡旁观·提前给吴普一瓶止泻药

第040章  舌战群儒              ——⚡群儒轮番发难时吴凡站起来接下所有质疑·"你们的史书写的是历史，我说的是规律"
         【本卷结束·余额约800-1200万·绿框1立方米】"""

new_str = """第037章  前老板登门【现】       ——⚡前老板找上门"借50万"·吴凡助理三句话送走他
第038章  ★虎骨神效【现】       ——⚡吴凡带回野生虎骨·为军区司令苏定方配制特效虎骨酒
第039章  ★麻沸散轰动【现】     ——⚡现代医学界震动·完美无副作用的麻醉剂·青囊公司崛起

第040章  跨界巨头【现】         ——吴凡商业版图扩张·准备再次返回三国进行大规模采购
         【本卷结束·余额约800-1200万·绿框1立方米】"""

if old_str in content:
    content = content.replace(old_str, new_str)
    
    # Also fix Zhuge Liang character index reference from 38 to 44
    content = content.replace("诸葛亮          第038章     建业·抵达", "诸葛亮          第044章     建业·抵达")
    
    with io.open(file_path, 'w', encoding='utf-8-sig') as f:
        f.write(content)
    print("Fixed Outline 38-40 to match actual written text.")
else:
    print("Could not find outline target string.")
