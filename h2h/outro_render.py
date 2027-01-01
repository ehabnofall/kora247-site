"""Draws the new-look ending (1 Jan 2027, BOBOS: «خلي الاوتره تمشي معاه»): outro2.mp4 (the scene) and wipe/*.png (the coloured bars that bring it in). python3 outro_render.py [sheet]"""
import io,os,sys,subprocess
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));T=[1.0,1.35,2.3];D=4.6
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+H+'/outro.html');g.evaluate("async()=>{await document.fonts.load('900 90px C','أ1');await document.fonts.ready;await document.getElementById('lg').decode()}")
    if 'sheet' in sys.argv:
        from PIL import Image
        I=Image.new('RGB',(8*240,2*427))
        for i,t in enumerate([.05,.15,.25,.4,.7,1.05,1.2,1.4,1.6,1.9,2.35,2.6,3,3.5,4,4.5]):g.evaluate(f'R({t},{T})');I.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))).resize((240,427)),(i%8*240,i//8*427))
        I.save('/tmp/outro.jpg',quality=88)
    else:
        from PIL import Image
        os.makedirs(H+'/wipe',exist_ok=True)
        ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p {H}/outro2.mp4'.split(),stdin=subprocess.PIPE)
        for k in range(int(D*30)):g.evaluate(f'R({k/30},{T})');ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();assert ff.wait()==0
        for k in range(19):g.evaluate(f'P({k/30})');Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA').save(f'{H}/wipe/{k:02d}.png',optimize=True)  # always RGBA: one picture without alpha cuts the video short
    b.close()
