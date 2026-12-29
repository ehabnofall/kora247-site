# How a meme is written on one of his EMPTY templates (29 Dec): his Mac, Downloads / «150 تمبلتس من صفحة sarcasmoon» (.rar, node-unrar-js opens it) -> /tmp/tpl. Same look as his Really ? memes: white line on top, yellow answer below, crests over the heads, our logo top left, faded watermark.
import base64,sys
from playwright.sync_api import sync_playwright
from PIL import Image
S='/home/claude/kora247-site/assets/fonts/'; C='/home/claude/gen/club_logos/'
b=lambda p:'data:;base64,'+base64.b64encode(open(p,'rb').read()).decode()
F=''.join(f'@font-face{{font-family:{n};font-weight:900;src:url({b(S+f)})}}' for n,f in [('CA','cairo-arabic-900-normal.woff2'),('CL','cairo-latin-900-normal.woff2')])
# picture, W,H, scale of the published view, its origin, white lines, yellow lines (text, y in the view), width of the longest white/yellow line, crests (slug,x,y,h)
J=[('2026-12-27-super-ceramica','t134',1140,1200,1140/707,236,[('الأهلي اعتذر عن السوبر',328),('تيجي تلعب مكانه؟',383)],438,[('طالما السفرية لقطر عليكم',703),('يبقى أنا جاي أنا والعيال',757)],515,[('ceramica',409,106,68),('zamalek',714,95,72),('ceramica',457,463,68),('zamalek',711,465,72)]),
 ('2026-12-27-ahlawy-90','t163',948,1200,948/587,296,[('إنت أهلاوي.. هتشجع مين',350),('في ماتش الزمالك وبيراميدز؟',393)],423,[('الزمالك طبعًا يا فندم',717),('بس لحد الدقيقة 90!',763)],324,[]),
 ('2026-12-28-zamalek-two-goals','t217',960,1080,960/661,259,[('خسرتوا ليه يا زملكاوي؟',385)],466,[('خسرنا إيه؟ ده إحنا جبنا جونين',711),('بس اتلغوا الاتنين',761)],489,[('zamalek',715,90,66),('zamalek',682,460,66)])]
import glob
with sync_playwright() as p:
    br=p.chromium.launch()
    for n,t,W,H,k,ox,wl,ww,yl,yw,cr in J:
        im=Image.open(glob.glob(f'/tmp/tpl/{t}.*')[0]).convert('RGB').resize((W,H),Image.LANCZOS); im.save('/tmp/mm/base.png')
        g=br.new_page(viewport={'width':W,'height':H}); m=W/2-589.5*k+ox*k if 0 else 0
        line=lambda x,y,c:f'<div class="x {c}" style="top:{(y-52)*k:.0f}px"><span>{x}</span></div>'
        g.set_content(f'''<style>{F}*{{margin:0}}body{{width:{W}px;height:{H}px;position:relative;overflow:hidden}}.a{{position:absolute}}
.x{{position:absolute;left:0;right:0;transform:translateY(-50%);text-align:center;direction:rtl;font:900 80px/1 CA,CL;white-space:nowrap;color:#fff;-webkit-text-stroke:14px #0b0b0b;paint-order:stroke fill;filter:drop-shadow(0 3px 5px #0009)}}.y{{color:#ffd21f}}</style>
<img class=a style="inset:0" src="{b('/tmp/mm/base.png')}"><img class=a style="left:50%;top:50%;width:{W*.86:.0f}px;transform:translate(-50%,-50%) rotate(-14deg);opacity:.13" src="{b('/home/claude/kora247-site/assets/logo-clear.png')}">
<img class=a style="left:14px;top:12px;width:{W*.176:.0f}px;filter:drop-shadow(0 2px 5px #000a)" src="{b('/home/claude/kora247-site/assets/logo-clear.png')}">
{''.join(f'<img class=a style="left:{(x-ox)*k:.0f}px;top:{(y-52)*k:.0f}px;height:{h*k:.0f}px;transform:translate(-50%,-50%);filter:drop-shadow(0 2px 5px #0009)" src="{b(C+s+".png")}">' for s,x,y,h in cr)}
{''.join(line(x,y,'w') for x,y in wl)}{''.join(line(x,y,'y') for x,y in yl)}''')
        g.evaluate('document.fonts.ready'); g.wait_for_timeout(300)
        g.evaluate("([a,b])=>{for(const [c,w] of [['w',a],['y',b]]){const s=[...document.querySelectorAll('.x.'+c+' span')],m=Math.max(...s.map(x=>x.offsetWidth));s.forEach(x=>x.parentNode.style.fontSize=80*w/m+'px')}}",[ww*k,yw*k]); g.wait_for_timeout(200)
        g.screenshot(path=f'/tmp/mm/{n}.png'); Image.open(f'/tmp/mm/{n}.png').convert('RGB').save(f'/tmp/mm/{n}.jpg',quality=93)
o=Image.new('RGB',(1900,760))
for i,j in enumerate(J): x=Image.open(f'/tmp/mm/{j[0]}.jpg'); x.thumbnail((625,750)); o.paste(x,(i*632,5))
o.save('/tmp/s.png')
