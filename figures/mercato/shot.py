import subprocess,time,sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,'/home/claude/mercato');sys.path.insert(0,'/home/claude/gen/figures/mercato');import draft
ID=draft.I
srv=subprocess.Popen(['python3','-m','http.server','8123','--bind','127.0.0.1'],cwd='/home/claude/kora247-site',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    def go(w,h,url,out,wait=3500,mob=True):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if mob else 1.3,is_mobile=mob,has_touch=mob,locale='ar-EG');g=c.new_page();g.goto('http://127.0.0.1:8123'+url);g.wait_for_timeout(wait)
        H=g.evaluate('document.documentElement.scrollHeight')
        for y in range(0,H,600): g.evaluate(f'scrollTo(0,{y})');g.wait_for_timeout(120)
        g.evaluate('scrollTo(0,0)');g.wait_for_timeout(500);g.screenshot(path=out,full_page=True);print(out,H,g.evaluate("[...document.querySelectorAll('main img')].filter(i=>!i.naturalWidth).map(i=>i.src).join(' ')"));return g
    go(390,844,f'/news/{ID}.html','/home/claude/mercato/web.png')
    go(1280,900,f'/news/{ID}.html','/home/claude/mercato/desk.png',mob=False)
    c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,locale='ar-EG');g=c.new_page();g.goto('http://127.0.0.1:8123/m/');g.wait_for_timeout(2500)
    g.get_by_text('الأهلي',exact=True).first.click();g.wait_for_timeout(400);g.get_by_text('يلا بينا').click();g.wait_for_timeout(2500)
    g.evaluate(f"location.hash='read/news/{ID}'");g.wait_for_timeout(3500);g.screenshot(path='/home/claude/mercato/app_top.png')
    print(g.evaluate("[document.documentElement.scrollHeight,document.getElementById('v').scrollHeight,location.hash.slice(0,20)]"))
    H=g.evaluate('document.documentElement.scrollHeight')
    for y in range(0,H,600): g.evaluate(f'scrollTo(0,{y})');g.wait_for_timeout(150)
    g.evaluate("scrollTo(0,0);document.getElementById('nav').style.visibility='hidden'");g.wait_for_timeout(400);g.screenshot(path='/home/claude/mercato/app.png',full_page=True)
finally: srv.terminate()
