import glob, os

root = r'D:\Ai\website'
updated = 0

for f in glob.glob(os.path.join(root, '**', '*'), recursive=True):
    if not os.path.isfile(f):
        continue
    ext = os.path.splitext(f)[1]
    if ext not in ('.html', '.js', '.css'):
        continue

    # Read as binary to handle any encoding
    with open(f, 'rb') as fh:
        raw = fh.read()

    # Try UTF-8 first
    try:
        content = raw.decode('utf-8')
    except UnicodeDecodeError:
        # Try to strip BOM and decode
        if raw[:3] == b'\xef\xbb\xbf':
            content = raw[3:].decode('utf-8')
        else:
            print(f'SKIP {os.path.basename(f)}: unknown encoding')
            continue

    if '立凯' not in content:
        continue

    content = content.replace('立凯', '柠檬')

    # Write clean UTF-8 without BOM
    with open(f, 'wb') as fh:
        fh.write(content.encode('utf-8'))

    print(f'OK {os.path.basename(f)}')
    updated += 1

print(f'\nUpdated {updated} files')
