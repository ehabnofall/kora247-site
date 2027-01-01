import sys,subprocess,json,io
from playwright.sync_api import sync_playwright
at=json.load(open('at.json'))['at'];fps=30
def page(p):
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/qv/v.html');g.evaluate('a=>init(a)',at);return b,g
with sync_playwright() as p:
    b,g=page(p)
    if sys.argv[1]=='s':
        from PIL import Image
        ts=[float(x) for x in sys.argv[2:]];I=Image.new('RGB',(8*270,-(-len(ts)//8)*480))
        for i,t in enumerate(ts):g.evaluate(f'R({t})');g.wait_for_timeout(40);I.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))).resize((270,480)),(i%8*270,i//8*480))
        I.save('sheet.jpg',quality=86)
    else:
        a,z,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p {o}'.split(),stdin=subprocess.PIPE)
        for k in range(a,z):g.evaluate(f'R({k/fps})');ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();assert ff.wait()==0
    b.close()
