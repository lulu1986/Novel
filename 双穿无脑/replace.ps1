$content = Get-Content -Path "c:\Users\xiaol\Desktop\小说\双穿无脑\正文21-40章.txt" -Raw -Encoding UTF8
$content = $content.Replace("“晚辈听闻，神医研制出了一种名为‘麻沸散’的神奇药方，服之可让人失去痛觉，便于开刀疗伤。”吴凡目光灼灼地看着董奉，“晚辈想用这些现代……咳，这些奇药的持续供应，换取神医的麻沸散秘方！”", "“晚辈听闻，昔日华佗神医曾研制出一种名为‘麻沸散’的神奇药方，可惜华神医已遭曹操毒手。听闻董神医得到了此方残卷并将其补全，服之可让人失去痛觉，便于开刀疗伤。”吴凡目光灼灼地看着董奉，“晚辈想用这些现代……咳，这些奇药的持续供应，换取神医手中的麻沸散秘方！”")
Set-Content -Path "c:\Users\xiaol\Desktop\小说\双穿无脑\正文21-40章.txt" -Value $content -Encoding UTF8
