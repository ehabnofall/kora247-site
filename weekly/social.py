"""Vertical pieces of the weekly video: python3 social.py weekly.mp4 "الخميس 24 ديسمبر 2026" outdir  [teaser seconds]
 -> <out>/weekly-tall.mp4 (whole video in a branded 9:16 frame, Instagram + site), weekly-teaser.mp4 (stories/Short, under 60 s), covers"""
import sys,os,re,subprocess
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H);src,day,out=os.path.abspath(sys.argv[1]),sys.argv[2],os.path.abspath(sys.argv[3]);TS=float(sys.argv[4]) if len(sys.argv)>4 else 22
os.makedirs(out,exist_ok=True);F=''.join(re.findall(r'@font-face\{[^}]*\}',open('week.html',encoding='utf-8').read()));L='../../kora247-site/assets/logo-original.png'
WH=os.environ.get('WH','كل خميس 10:30 مساءً');C=os.environ.get('WC','بتوقيت القاهرة')
def pg(w,h,body,bg='#c8101a'):return f'''<!doctype html><html dir="rtl"><meta charset="utf-8"><style>{F}*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;overflow:hidden;font-family:C;font-weight:900;color:#fff;text-align:center;position:relative}}
.b{{position:absolute;left:0;right:0;background:{bg};overflow:hidden}}.b:before{{content:"";position:absolute;inset:0;background-image:radial-gradient(#ffffff26 2.2px,transparent 2.6px);background-size:22px 22px}}.x{{position:absolute;left:0;right:0;line-height:1.25;white-space:nowrap}}.p{{display:inline-block;background:#fff;color:#c8101a;border-radius:70px;padding:4px 50px 14px}}.y{{color:#ffd21f}}</style>{body}</html>'''
A=dict(
 frame=(1080,1920,pg(1080,1920,f'''<div class="b" style="top:0;height:656px;border-bottom:10px solid #121212"></div><div class="b" style="top:1264px;bottom:0;border-top:10px solid #121212"></div>
 <img src="{L}" style="position:absolute;height:250px;left:50%;transform:translateX(-50%);top:150px"><div class="x" style="top:410px;font-size:130px">حصيلة الأسبوع</div>
 <div class="x" style="top:1320px"><span class="p" style="font-size:66px">{WH}</span></div><div class="x y" style="top:1452px;font-size:54px">{C}</div><div class="x" style="top:1556px;font-size:52px;direction:ltr">kora247.online</div>''')),
 endcard=(1080,1920,pg(1080,1920,f'''<div class="b" style="top:0;bottom:0"></div><img src="{L}" style="position:absolute;height:400px;left:50%;transform:translateX(-50%);top:230px"><div class="x" style="top:690px;font-size:120px">التقرير كامل الآن</div>
 <div class="x y" style="top:860px;font-size:82px">على صفحتنا وعلى يوتيوب</div><div class="x" style="top:1060px"><span class="p" style="font-size:76px">{WH}</span></div><div class="x" style="top:1210px;font-size:60px">{C}</div><div class="x" style="top:1400px;font-size:64px;direction:ltr">kora247.online</div>''')),
 tall=(1080,1920,pg(1080,1920,f'''<div class="b" style="top:0;bottom:0"></div><img src="{L}" style="position:absolute;height:430px;left:50%;transform:translateX(-50%);top:270px"><div class="x" style="top:760px;font-size:250px;line-height:1.1">حصيلة</div><div class="x y" style="top:1030px;font-size:230px;line-height:1.1">الأسبوع</div>
 <div class="x" style="top:1370px"><span class="p" style="font-size:66px">{day}</span></div>''')),
 wide=(1280,720,pg(1280,720,f'''<div class="b" style="top:0;bottom:0"></div><img src="{L}" style="position:absolute;height:230px;left:50%;transform:translateX(-50%);top:44px"><div class="x" style="top:286px;font-size:170px;line-height:1.2">حصيلة <span class="y">الأسبوع</span></div>
 <div class="x" style="top:548px"><span class="p" style="font-size:62px">{day}</span></div><div id="cr" style="position:absolute;left:0;right:0;top:54px"><img src="../club_logos/ahly.png" style="position:absolute;height:190px;left:90px;top:20px"><img src="../club_logos/zamalek.png" style="position:absolute;height:190px;right:90px;top:20px"></div>''')))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files'])
    for n,(w,h,t) in A.items():
        open('_s.html','w',encoding='utf-8').write(t);g=b.new_page(viewport={'width':w,'height':h});g.goto('file://'+H+'/_s.html');g.wait_for_timeout(900)
        if n=='frame':g.screenshot(path=out+'/frame.png',omit_background=True)
        else:g.screenshot(path=f'{out}/{n}.jpg',type='jpeg',quality=93)
os.remove('_s.html')
for a,b in (('tall.jpg','weekly-cover.jpg'),('wide.jpg','weekly-wide.jpg')):os.replace(f'{out}/{a}',f'{out}/{b}')
if src.endswith('none'):sys.exit()
enc=['-c:v','libx264','-preset','veryfast','-r','30','-c:a','aac','-ar','44100','-movflags','+faststart']
if '--teaser' not in sys.argv:subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-i',out+'/frame.png','-filter_complex','[0:v]scale=1080:608,pad=1080:1920:0:656[v];[v][1:v]overlay,format=yuv420p[o]','-map','[o]','-map','0:a',*enc,'-crf','21','-b:a','128k',out+'/weekly-tall.mp4'],check=True)
E=6
subprocess.run(['ffmpeg','-y','-loglevel','error','-t',str(TS),'-i',out+'/weekly-tall.mp4','-loop','1','-framerate','30','-t',str(E),'-i',out+'/endcard.jpg','-i','../../kora247-site/assets/sounds/outro-kora247.mp3','-filter_complex',
 f'[0:v]setsar=1,fps=30,format=yuv420p[a];[1:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v];[0:a]aformat=channel_layouts=stereo:sample_rates=44100,afade=t=out:st={TS-.5}:d=0.5,apad=pad_dur={E}[m];[2:a]aformat=channel_layouts=stereo:sample_rates=44100,adelay={int((TS+.3)*1000)}|{int((TS+.3)*1000)}[n];[m][n]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[s]','-map','[v]','-map','[s]','-t',str(TS+E),*enc,'-crf','22','-b:a','128k',out+'/weekly-teaser.mp4'],check=True)
