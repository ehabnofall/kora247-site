# BOBOS 27 Dec 21:37 (Cairo): "match numbers" menu button (matches.html). Written on HIS empty buttons (blankbtn).
import base64
from playwright.sync_api import sync_playwright
from PIL import Image
S='/home/claude/kora247-site/assets/fonts/'
b=lambda p:'data:;base64,'+base64.b64encode(open(p,'rb').read()).decode()
F=''.join(f'@font-face{{font-family:{n};src:url({b(S+f)})}}' for n,f in [('CA','cairo-arabic-900-normal.woff2'),('CL','cairo-latin-900-normal.woff2')])
ICON='''<svg id=g viewBox="0 0 84 84"><defs><radialGradient id="d" cx=".35" cy=".28" r=".9"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#e9ecf3"/><stop offset="1" stop-color="#9aa2b3"/></radialGradient><linearGradient id="r" x2="1"><stop offset="0" stop-color="#ff4a4a"/><stop offset="1" stop-color="#b30b0f"/></linearGradient><linearGradient id="k" x2="1"><stop offset="0" stop-color="#4a5163"/><stop offset="1" stop-color="#14161c"/></linearGradient><linearGradient id="gg" x2="1"><stop offset="0" stop-color="#ffd76a"/><stop offset="1" stop-color="#d99a0b"/></linearGradient></defs>
<circle cx="42" cy="42" r="41" fill="url(#d)" stroke="#fff" stroke-width="2"/><rect x="19" y="42" width="12" height="20" rx="3" fill="url(#k)"/><rect x="36" y="30" width="12" height="32" rx="3" fill="url(#gg)"/><rect x="53" y="19" width="12" height="43" rx="3" fill="url(#r)"/><rect x="15" y="64" width="54" height="4" rx="2" fill="#23262f"/></svg>'''
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':460,'height':108},device_scale_factor=3)
    for lang,t,size in [('','أرقام المباريات',36),('-en','Match Stats',42)]:
        for c in ['red','black']:
            side='right' if not lang else 'left'
            g.set_content(f'''<style>{F}*{{margin:0}}body{{background:transparent;width:460px;height:108px;position:relative;overflow:hidden}}
#b{{position:absolute;inset:0;width:460px;height:108px}}#g{{position:absolute;top:11px;{side}:20px;width:84px;height:84px;border-radius:50%;box-shadow:0 4px 8px rgba(0,0,0,.5)}}
#t{{position:absolute;top:0;height:104px;{side}:112px;{'left' if not lang else 'right'}:22px;display:flex;align-items:center;justify-content:center;white-space:nowrap;font:900 {size}px CA,CL;color:#fff;text-shadow:0 3px 4px rgba(0,0,0,.45)}}</style>
<img id=b src="{b(f'blankbtn/{c}.png')}">{ICON}<div id=t dir={'rtl' if not lang else 'ltr'}><span>{t}</span></div>''')
            g.evaluate('document.fonts.ready');g.wait_for_timeout(300)
            print(lang,c,g.evaluate("[document.querySelector('span').offsetWidth,document.querySelector('#t').clientWidth]"))
            g.screenshot(path='/tmp/i.png',omit_background=True)
            Image.open('/tmp/i.png').resize((460,108),Image.LANCZOS).save(f'navbtn/stats-{c}{lang}.webp',quality=92,method=6)
    br.close()
