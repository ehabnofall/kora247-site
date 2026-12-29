exec(open('/tmp/ps/disc.py').read())
import base64
from playwright.sync_api import sync_playwright
def go(g,src,W,H,L,d,out):
    b=base64.b64encode(open(src,'rb').read()).decode()
    g.set_viewport_size({'width':W,'height':H});g.set_content('<style>*{margin:0}body{background:transparent}</style><img src="data:image/png;base64,%s" style="position:absolute">'%b+''.join(f'<div style="position:absolute;left:{x-d/2}px;top:{y-d/2}px;width:{d}px;height:{d}px"><style>svg{{width:100%;height:100%}}</style>{svg(k).replace("id=\"c\"",f"id=\"c{i}\"").replace("#c)",f"#c{i})")}</div>' for i,(k,x,y) in enumerate(L)));g.wait_for_timeout(200);g.screenshot(path=out,omit_background=True)
import shutil,os
for n in('card','widget'):
    if not os.path.exists(f'/tmp/ps/{n}_org.png'):shutil.copy(f'/tmp/ps/r/{n}.png',f'/tmp/ps/{n}_org.png')
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    go(g,'/tmp/ps/card_org.png',996,221,[('ahly',822,88),('ittihad',174,88)],112,'/tmp/ps/r/card.png')
    y=[179,305,432,560,687,813]
    R=['wadi-degla','talaea-elgaish','modern-sport','zed','hull-city','tottenham'];Q=['petrol-asyut','ceramica','masry','smouha','leeds','brighton']
    go(g,'/tmp/ps/widget_cl.png',962,897,[(k,872,v) for k,v in zip(R,y)]+[(k,90,v) for k,v in zip(Q,y)],104,'/tmp/ps/r/widget.png')
