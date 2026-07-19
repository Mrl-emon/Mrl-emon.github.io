"""扫描 downloads/ 目录，生成 files.json 供下载页面动态加载"""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
CAT_MAP = {
    'templates': ['templates', '模板'],
    'materials': ['materials', '资料', '学习'],
    'images': ['images', '图片', 'img', 'image', 'photo'],
    'others': []
}

files = []
for root, dirs, filenames in os.walk(ROOT):
    for fn in filenames:
        if fn in ('files.json', 'index.html', 'scan.py'):
            continue
        fp = os.path.join(root, fn)
        rel = os.path.relpath(fp, ROOT).replace('\\', '/')
        size = os.path.getsize(fp)

        # Determine category from parent folder name
        parent = os.path.basename(os.path.dirname(fp)).lower()
        cat = 'others'
        for c, keywords in CAT_MAP.items():
            if parent in keywords or any(kw in parent for kw in keywords):
                cat = c
                break

        files.append({
            'name': fn,
            'path': rel,
            'size': size,
            'cat': cat,
            'desc': ''
        })

with open(os.path.join(ROOT, 'files.json'), 'w', encoding='utf-8') as f:
    json.dump(files, f, ensure_ascii=False, indent=2)

print(f'Scanned {len(files)} files -> files.json')
