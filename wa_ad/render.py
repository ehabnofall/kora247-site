import sys,subprocess,os,wave,numpy as np
sys.path.insert(0,'/home/claude/kora247-site/tools/reel');os.environ['PYTHONDONTWRITEBYTECODE']='1'
sys.dont_write_bytecode=True
import make_reel as M
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920})
 g.goto('file:///home/claude/wa_ad/ad.html');g.wait_for_timeout(1500);g.evaluate("document.fonts.ready.then(()=>1)");g.evaluate('fit()')
 T=g.evaluate('TOTAL');S=g.evaluate('SEG')
 ff=subprocess.Popen('ffmpeg -y -loglevel error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p v.tmp.mp4'.split(),stdin=subprocess.PIPE)
 for i in range(int(T*30)):
  g.evaluate(f'render({i/30})');ff.stdin.write(g.screenshot(type='jpeg',quality=92))
 ff.stdin.close();assert ff.wait()==0;b.close()
M.audio(T,S,'m.wav')
w=wave.open('m.wav');a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)[:,0]/32768*.72
def x(L):return np.arange(int(L*44100))/44100
def put(s,at,v):
 i=int(at*44100);a[i:i+len(s)]+=v*s
t=x(.09);click=np.sin(2*np.pi*1500*t)*np.exp(-t*90)+.6*np.sin(2*np.pi*420*t)*np.exp(-t*60)
t=x(.22);send=np.sin(2*np.pi*(500*t+1900*t*t))*np.exp(-t*16)
t=x(.4);recv=np.sin(2*np.pi*880*t)*np.exp(-t*12);d=int(.09*44100);t2=t[:-d];recv[d:]+=np.sin(2*np.pi*1318.5*t2)*np.exp(-t2*11)
for k in (6.35,8.45,11.25,12.75,21.6):put(click,k,.5)
for k in (8.55,13.15):put(send,k,.3)
for k in (9.55,13.95):put(recv,k,.32)
a=np.tanh(a*1.05);o=wave.open('m2.wav','wb');o.setnchannels(2);o.setsampwidth(2);o.setframerate(44100);o.writeframes((np.stack([a,a],1)*32000).astype('<i2').tobytes());o.close()
st=T-4.05
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','v.tmp.mp4','-i','m2.wav','-i','/home/claude/kora247-site/assets/sounds/outro-kora247.mp3','-filter_complex',f'[1:a]afade=t=out:st={st}:d=0.4[b];[2:a]aformat=sample_rates=44100:channel_layouts=stereo,adelay={int(st*1000)}|{int(st*1000)}[o];[b][o]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','Kora247 WhatsApp Ad.mp4'],check=True)
