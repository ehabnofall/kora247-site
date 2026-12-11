# Executed by build.py after sections.py: the articles section (مقالات) and one page per article.
import os as _os, sys as _sys
_sys.path.insert(0, '/home/claude/gen')
FONT = ''.join(f"@font-face{{font-family:Cairo;font-weight:{w};src:url(file://{SITE}/assets/fonts/cairo-arabic-{w}-normal.woff2)}}" for w in (400, 700, 900)) + f"@font-face{{font-family:CairoL;font-weight:900;src:url(file://{SITE}/assets/fonts/cairo-latin-900-normal.woff2)}}"
from opinions import OPINIONS

def _op_card(o):
    """Branded 1200x675 card with the owner-provided photo."""
    out = f'{SITE}/assets/maqalat/{o["id"]}.jpg'
    src_photo = f'{SITE}/assets/maqalat/{o["photo"]}'
    if _os.path.exists(out) and _os.path.getmtime(out) > max(_os.path.getmtime(src_photo), _os.path.getmtime('/home/claude/gen/opinions.py')):
        return
    from playwright.sync_api import sync_playwright
    html = f'''<!DOCTYPE html><html dir="rtl"><head><meta charset="utf-8"><style>{FONT}
body{{margin:0;width:1200px;height:675px;overflow:hidden;background:#0d0d0f;font-family:Cairo}}
.ph{{position:absolute;left:0;top:0;width:620px;height:675px;background:url(file://{src_photo}) center 18%/cover}}
.fade{{position:absolute;left:0;top:0;width:640px;height:675px;background:linear-gradient(90deg,rgba(13,13,15,0) 55%,#0d0d0f 98%)}}
.glow{{position:absolute;right:-200px;top:-200px;width:800px;height:800px;background:radial-gradient(circle,rgba(217,15,15,.45),transparent 60%)}}
.logo{{position:absolute;right:56px;top:40px;width:230px}}
.tag{{position:absolute;right:56px;top:170px;background:linear-gradient(#ff2a2a,#b00);color:#fff;font-weight:900;font-size:28px;padding:6px 22px;border-radius:12px}}
h1{{position:absolute;right:56px;top:250px;width:520px;margin:0;color:#fff;font-size:62px;line-height:1.35;font-weight:900;text-shadow:0 4px 14px #000}}
.sub{{position:absolute;right:56px;bottom:90px;color:#ff8a8a;font-weight:900;font-size:30px}}
.mark{{position:absolute;left:50%;top:50%;width:900px;transform:translate(-50%,-50%) rotate(-12deg);opacity:.14;pointer-events:none}}
.cornermark{{position:absolute;left:28px;bottom:36px;width:170px;opacity:.6}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:14px;background:#d90f0f}}
.site{{position:absolute;right:56px;bottom:34px;color:#cfcfcf;font-family:CairoL;font-weight:900;font-size:24px}}
</style></head><body><div class="ph"></div><div class="fade"></div><div class="glow"></div>
<img class="mark" src="file://{SITE}/assets/logo-clear.png"><img class="cornermark" src="file://{SITE}/assets/logo-clear.png"><img class="logo" src="file://{SITE}/assets/logo-clear.png"><div class="tag">مقالات</div>
<h1>{o["card_h1"]}</h1><div class="sub">{E(o["card_sub"]).replace("BOBOS", "<span style=\"font-family:CairoL\">BOBOS</span>")}</div><div class="site">kora247.online</div><div class="bar"></div></body></html>'''
    open('/home/claude/gen/cards/op.html', 'w', encoding='utf-8').write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 675})
        pg.goto('file:///home/claude/gen/cards/op.html'); pg.wait_for_timeout(600)
        pg.screenshot(path='/home/claude/gen/cards/op.png'); b.close()
    from PIL import Image as _I
    _I.open('/home/claude/gen/cards/op.png').convert('RGB').save(out, quality=88)

_os.makedirs(f'{SITE}/maqalat', exist_ok=True)
for o in OPINIONS:
    _op_card(o)
    URL = f'https://kora247.online/maqalat/{o["id"]}.html'
    secs = ''
    for head, text in o['body']:
        if head:
            secs += f'<h2 style="margin: 10px 0 0; font-size: 24px; font-weight: 900; color: #ff7a7a">{E(head)}</h2>'
        secs += f'<p style="margin: 0; line-height: 2.1; font-size: 19px; color: #e8e8e8">{E(text)}</p>'
    page_html = f'''<main style="max-width: 820px; margin: 0 auto; padding: 28px 18px; display: flex; flex-direction: column; gap: 18px">
<span style="color: #ff5c5c; font-weight: 800; font-size: 14px">مقالات • {E(o["date_ar"])}</span>
<h1 style="margin: 0; font-size: 34px; line-height: 1.5; font-weight: 900">{E(o["title"])}</h1>
<div style="color: #bdbdbd; font-size: 18px; font-weight: 700">{E(o["kicker"])}</div>
<div style="display: flex; align-items: center; gap: 10px; color: #fff; font-weight: 800"><span style="width: 6px; height: 26px; background: #d90f0f; border-radius: 3px"></span>بقلم: {E(o["author"])}</div>
<img src="assets/maqalat/{o["id"]}.jpg" alt="{E(o["title"])}" style="width: 100%; height: auto; border-radius: 16px; display: block; box-shadow: 0 8px 22px rgba(0,0,0,.6)">
{share_bar(URL, o["title"])}
{secs}
{share_bar(URL, o["title"])}
<a href="maqalat.html" class="b3d" style="align-self: flex-start; padding: 10px 18px; border-radius: 10px; font-weight: 800">كل المقالات</a>
</main>
'''
    desc = o['body'][0][1][:155]
    hd = set_title(nav_active(AHEAD, 'مقالات'), o['title'] + ' | Kora247', desc).replace('<meta property="og:image" content="https://kora247.online/assets/logo.png">', f'<meta property="og:image" content="https://kora247.online/assets/maqalat/{o["id"]}.jpg">\n<meta property="og:url" content="{URL}">\n<meta property="og:type" content="article">\n<meta property="og:description" content="{E(desc)}">\n<meta name="twitter:card" content="summary_large_image">')
    open(f'{SITE}/maqalat/{o["id"]}.html', 'w', encoding='utf-8').write(hd + page_html + FOOT.replace('</body>', SHARE_JS + '</body>'))

def _op_item(o):
    return f'''<a href="maqalat/{o["id"]}.html" class="card-a" style="display: flex; flex-direction: column; background: #18181b; border-radius: 14px; overflow: hidden; border: 1px solid #26262b">
<img src="assets/maqalat/{o["id"]}.jpg" alt="" loading="lazy" style="width: 100%; aspect-ratio: 16 / 9; object-fit: cover; display: block">
<div style="padding: 14px 16px; display: flex; flex-direction: column; gap: 6px"><span style="color: #ff5c5c; font-size: 13px; font-weight: 800">بقلم {E(o["author"])} • {E(o["date_ar"])}</span>
<span style="font-size: 20px; font-weight: 900; line-height: 1.6">{E(o["title"])}</span><span style="color: #bdbdbd">{E(o["kicker"])}</span></div></a>'''
_ops = '<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 18px">' + ''.join(_op_item(o) for o in reversed(OPINIONS)) + '</div>'
open(f'{SITE}/maqalat.html', 'w', encoding='utf-8').write(page_shell('مقالات', 'مقالات | Kora247', 'مقالات رأي وبورتريهات عن نجوم الكرة المصرية ومدربيها.', 'مقالات', _ops))
print('opinion pages built')
