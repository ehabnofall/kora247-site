import sys,subprocess,json,io
from playwright.sync_api import sync_playwright
ts=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/bull/b.html');at=json.load(open('at.json'));g.evaluate('([a,v])=>init(a,v)',[at,json.load(open('env.json'))])
    if ts:
        from PIL import Image
        I=Image.new('RGB',(4*486,-(-len(ts)//4)*864))
        for i,t in enumerate(ts):g.evaluate(f'R({t})');g.wait_for_timeout(50);I.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=92))).resize((486,864)),(i%4*486,i//4*864))
        I.save('sheet.jpg',quality=86)
    else:
        N=int(at['end']*30);ff=subprocess.Popen('ffmpeg -y -loglevel error -f image2pipe -framerate 30 -c:v mjpeg -i - -i mixn.wav -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for k in range(N):g.evaluate(f'R({k/30})');ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();assert ff.wait()==0
    b.close()
