from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch()
    for l in ['white','dark','red','blue','green']:
        c=b.new_context(viewport={'width':360,'height':780},device_scale_factor=2.5,locale='ar-EG',timezone_id='Africa/Cairo',is_mobile=True,has_touch=True);g=c.new_page()
        g.add_init_script("localStorage.setItem('k247app',JSON.stringify({main:'ahly',f:{ahly:{g:1},zamalek:{g:1},liverpool:{g:1}}}));localStorage.setItem('k247app-look','%s');"%l)
        g.goto('http://127.0.0.1:8123/m/',wait_until='domcontentloaded');g.wait_for_timeout(4500);g.screenshot(path=f'/home/claude/ad30/l-{l}.png')
        if l=='white':
            for h in ('matches','news','table','memes','stats'):
                g.evaluate("location.hash='%s'"%h);g.wait_for_timeout(2500);g.screenshot(path=f'/home/claude/ad30/s-{h}.png')
    b.close()
