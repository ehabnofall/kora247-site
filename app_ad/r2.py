import sys,subprocess,json
from playwright.sync_api import sync_playwright
ts=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/ad30/ad2.html');print('missing',g.evaluate('c=>init(c)',json.load(open('cr.json'))))
    if ts:
        from PIL import Image
        import io
        n=8;I=Image.new('RGB',(n*288,-(-len(ts)//n)*512))
        for i,t in enumerate(ts):g.evaluate(f'R({t})');g.wait_for_timeout(60);I.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))).resize((288,512)),(i%n*288,i//n*512))
        I.save('sheet2.jpg',quality=88)
    else:
        ff=subprocess.Popen('ffmpeg -y -loglevel error -f image2pipe -framerate 30 -c:v mjpeg -i - -i mixn2.wav -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out2.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for k in range(777):g.evaluate(f'R({k/30})');ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();assert ff.wait()==0
    b.close()
