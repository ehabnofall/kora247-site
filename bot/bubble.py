from playwright.sync_api import sync_playwright
F='file:///home/claude/kora247-site/assets/fonts/'
import base64
f=lambda n:'data:font/woff2;base64,'+base64.b64encode(open('/home/claude/kora247-site/assets/fonts/'+n,'rb').read()).decode()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(device_scale_factor=2)
    for n,t,d in(('ar','اسألني!','rtl'),('en','Ask me!','ltr')):
        g.set_content(f'''<style>@font-face{{font-family:C;font-weight:900;src:url({f("cairo-arabic-900-normal.woff2")});unicode-range:U+0600-06FF}}@font-face{{font-family:C;font-weight:900;src:url({f("cairo-latin-900-normal.woff2")})}}body{{margin:0;background:transparent}}div{{display:inline-block;padding:6px}}span{{display:inline-block;direction:{d};background:#fff;color:#141416;font:900 14px/1.5 C;padding:1px 11px;border-radius:11px;position:relative}}span:after{{content:"";position:absolute;left:50%;top:99%;margin-left:-5px;border:5px solid transparent;border-top-color:#fff;border-bottom:0}}</style><div><span>{t}</span></div>''')
        g.wait_for_timeout(400);g.locator('div').screenshot(path=f'bub-{n}.png',omit_background=True)
