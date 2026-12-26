import sys,subprocess
from playwright.sync_api import sync_playwright
ks=[int(float(x)*30) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file:///home/claude/adv/ad2.html');g.evaluate('init()')
    if ks:
        for k in ks: g.evaluate(f'R({k})');g.screenshot(path=f'st_{k:04d}.jpg',type='jpeg',quality=85)
    else:
        ff=subprocess.Popen('ffmpeg -y -loglevel error -f image2pipe -framerate 30 -c:v mjpeg -i - -an -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart out2.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for k in range(1000): g.evaluate(f'R({k})');ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();assert ff.wait()==0
    b.close()
