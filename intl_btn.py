# BOBOS 27 Dec: "international tournaments" menu button with a globe (no European-cup star ball). Written on HIS empty buttons (blankbtn).
import base64
from playwright.sync_api import sync_playwright
from PIL import Image
S='/home/claude/kora247-site/assets/fonts/'
b=lambda p:'data:;base64,'+base64.b64encode(open(p,'rb').read()).decode()
F=''.join(f'@font-face{{font-family:{n};src:url({b(S+f)})}}' for n,f in [('CA','cairo-arabic-900-normal.woff2'),('CL','cairo-latin-900-normal.woff2')])
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':460,'height':108},device_scale_factor=3)
    for lang,t,size in [('','البطولات الدولية',34),('-en','Intl Tournaments',37)]:
        for c in ['red','black']:
            side='right' if not lang else 'left'
            g.set_content(f'''<style>{F}*{{margin:0}}body{{background:transparent;width:460px;height:108px;position:relative;overflow:hidden}}
#b{{position:absolute;inset:0;width:460px;height:108px}}#g{{position:absolute;top:11px;{side}:20px;width:84px;height:84px;border-radius:50%;box-shadow:0 0 14px rgba(90,170,255,.55),0 4px 8px rgba(0,0,0,.5)}}
#t{{position:absolute;top:0;height:104px;{side}:112px;{'left' if not lang else 'right'}:22px;display:flex;align-items:center;justify-content:center;white-space:nowrap;font:900 {size}px CA,CL;color:#fff;text-shadow:0 3px 4px rgba(0,0,0,.45)}}</style>
<img id=b src="{b(f'blankbtn/{c}.png')}"><img id=g src="{b('blankbtn/globe.png')}"><div id=t dir={'rtl' if not lang else 'ltr'}><span>{t}</span></div>''')
            g.evaluate('document.fonts.ready');g.wait_for_timeout(300)
            print(lang,c,g.evaluate("[document.querySelector('span').offsetWidth,document.querySelector('#t').clientWidth]"))
            g.screenshot(path='/tmp/i.png',omit_background=True)
            Image.open('/tmp/i.png').resize((460,108),Image.LANCZOS).save(f'navbtn/intl-{c}{lang}.webp',quality=92,method=6)
    br.close()
