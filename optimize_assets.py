"""Shrink heavy JPGs once (progressive, q80). Skips files that are already progressive (= already optimized)."""
import glob, io, os, sys
from PIL import Image
SITE = '/home/claude/kora247-site'
saved = n = 0
for f in glob.glob(f'{SITE}/assets/news/*.jpg') + glob.glob(f'{SITE}/assets/maqalat/*.jpg'):
    b = os.path.getsize(f)
    if b < 60_000:
        continue
    im = Image.open(f)
    if im.info.get('progressive') or im.info.get('progression'):
        continue
    o = io.BytesIO(); im.convert('RGB').save(o, 'JPEG', quality=80, optimize=True, progressive=True)
    if len(o.getvalue()) < b * 0.85:
        open(f, 'wb').write(o.getvalue()); saved += b - len(o.getvalue()); n += 1
print(f'optimized {n} images, saved {saved // 1024} KB')
