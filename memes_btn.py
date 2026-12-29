# BOBOS 29 Dec: "Football memes" menu button (memes.html). Written on HIS empty buttons (blankbtn). memes-* = 460x108, memesw-* = 900x126 for phones (a full row, like Today's matches).
import base64
from playwright.sync_api import sync_playwright
from PIL import Image
S='/home/claude/kora247-site/assets/fonts/'
b=lambda p:'data:;base64,'+base64.b64encode(open(p,'rb').read()).decode()
F=''.join(f'@font-face{{font-family:{n};src:url({b(S+f)})}}' for n,f in [('CA','cairo-arabic-900-normal.woff2'),('CL','cairo-latin-900-normal.woff2')])
# our own laughing face: closed laughing eyes, open mouth, two tears
ICON='''<svg id=g viewBox="0 0 84 84"><defs><radialGradient id="d" cx=".35" cy=".28" r=".9"><stop offset="0" stop-color="#fff2a8"/><stop offset=".55" stop-color="#ffd21f"/><stop offset="1" stop-color="#e79a00"/></radialGradient><linearGradient id="w" x2="0" y2="1"><stop offset="0" stop-color="#9fe3ff"/><stop offset="1" stop-color="#1e9be6"/></linearGradient></defs>
<circle cx="42" cy="42" r="41" fill="url(#d)" stroke="#fff" stroke-width="2"/><path d="M19 35q8-11 16 0M49 35q8-11 16 0" fill="none" stroke="#3a2305" stroke-width="5" stroke-linecap="round"/><path d="M20 45h44q-2 24-22 24T20 45z" fill="#5a1206"/><path d="M22.500 45h39l-1.500 7H24z" fill="#fff"/><path d="M31 64q11-10 22 0-5 5-11 5t-11-5z" fill="#ff5b5b"/><path d="M14 40q-9 9-7 14a6 6 0 0 0 11-1q1-5-4-13zM70 40q9 9 7 14a6 6 0 0 1-11-1q-1-5 4-13z" fill="url(#w)"/></svg>'''
def wide(c):                      # his button made longer: the two ends stay as they are, only the middle is stretched
    i=Image.open(f'blankbtn/{c}.png').convert('RGBA'); h=378; i=i.resize((int(i.width*h/i.height),h),Image.LANCZOS); e=330; o=Image.new('RGBA',(2700,h))
    o.paste(i.crop((0,0,e,h)),(0,0)); o.paste(i.crop((e,0,i.width-e,h)).resize((2700-2*e,h),Image.LANCZOS),(e,0)); o.paste(i.crop((i.width-e,0,i.width,h)),(2700-e,0)); p=f'/tmp/w_{c}.png'; o.save(p); return p
with sync_playwright() as p:
    br=p.chromium.launch()
    for W,H,name in [(460,108,'memes'),(900,126,'memesw'),(460,108,'live1')]:     # live1 = Today's matches in one cell on wide screens, so the five columns stay full
        g=br.new_page(viewport={'width':W,'height':H},device_scale_factor=3)
        for lang,t,size in ([('','مباريات اليوم',42),('-en',"Today's Matches",35)] if name=='live1' else [('','ميمز الكورة',44),('-en','Football Memes',36)]):
            for c in ['red','black']:
                side='right' if not lang else 'left'; ic=84 if H==108 else 92
                txt=(f'{side}:112px;{"left" if not lang else "right"}:22px' if H==108 else 'left:0;right:0;gap:18px;flex-direction:row')
                sz=size if H==108 else 54
                ico=(f'<img id=g src="{b("/home/claude/kora247-site/assets/ball.png")}">' if name=='live1' else ICON) if H==108 else ''
                inner=f'<span>{t}</span>' if H==108 else ICON.replace('id=g','id=h')+f'<span>{t}</span>'
                g.set_content(f'''<style>{F}*{{margin:0}}body{{background:transparent;width:{W}px;height:{H}px;position:relative;overflow:hidden}}
#b{{position:absolute;inset:0;width:{W}px;height:{H}px}}#g{{position:absolute;top:11px;{side}:20px;width:{ic}px;height:{ic}px}}#h{{width:{ic}px;height:{ic}px}}#g,#h{{border-radius:50%;box-shadow:0 4px 8px rgba(0,0,0,.5)}}
#t{{position:absolute;top:0;height:{H-4}px;{txt};display:flex;align-items:center;justify-content:center;white-space:nowrap;font:900 {sz}px CA,CL;color:#fff;text-shadow:0 3px 4px rgba(0,0,0,.45)}}</style>
<img id=b src="{b(f'blankbtn/{c}.png' if H==108 else wide(c))}">{ico}<div id=t dir={'rtl' if not lang else 'ltr'}>{inner}</div>''')
                g.evaluate('document.fonts.ready');g.wait_for_timeout(300)
                print(name,lang,c,g.evaluate("[document.querySelector('span').offsetWidth,document.querySelector('#t').clientWidth]"))
                g.screenshot(path='/tmp/i.png',omit_background=True)
                Image.open('/tmp/i.png').resize((W,H),Image.LANCZOS).save(f'navbtn/{name}-{c}{lang}.webp',quality=92,method=6)
    br.close()
