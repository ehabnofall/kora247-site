from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files'])
    for k,w,h in(('tall',1080,1920),('post',1080,1350),('wide',1280,720)):
        g=b.new_page(viewport={'width':w,'height':h});g.goto('file:///home/claude/ad30/poster.html');g.evaluate(f"go('{k}')");g.wait_for_timeout(700);g.screenshot(path=f'p-{k}.jpg',type='jpeg',quality=92)
I=Image.new('RGB',(1750,760));x=0
for k in('tall','post','wide'):a=Image.open(f'p-{k}.jpg');a.thumbnail((720,750));I.paste(a,(x,0));x+=a.width+10
I.save('pp.jpg')
