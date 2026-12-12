import re
from pathlib import Path

p = Path('G:/0Dbackup/#xzy_archive/site/scripts/crawl_bilibili_dynamic.py')
s = p.read_text(encoding='utf-8')

# 替换 .back-home 的 z-index
old_z = '.back-home { position:fixed; top:14px; left:14px; z-index:99;'
new_z = '.back-home { position:fixed; top:14px; left:14px; z-index:9999;'
s = s.replace(old_z, new_z)

# 也在移动端适配中确保 z-index 生效
old_media = '@media (max-width:768px){{\n    .wrap { flex-direction:column; }}\n    .toc { width:auto; position:static; }}'
# 不需要改动移动端逻辑，只要 z-index 提高即可

p.write_text(s, encoding='utf-8')
print('z-index updated to 9999')
