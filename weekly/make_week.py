"""Weekly long video (16:9). Usage: python3 make_week.py week-YYYY-MM-DD.py out.mp4 | sheet  [voicedir]
voicedir (made by voice.py) holds lines.json [{slide,wav,dur}]: each slide then lasts as long as its spoken line, music goes down under the voice.
Drawn frames are kept in cache/ per slide, so a change after the match redraws only the changed slides."""
import sys,json,hashlib,subprocess,os,wave,runpy,math
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
from playwright.sync_api import sync_playwright
WK=runpy.run_path(sys.argv[1])['WEEK'];VO=json.load(open(sys.argv[3]+'/lines.json')) if len(sys.argv)>3 else []
for v in VO:
    s=WK['slides'][v['slide']];lo=6.5 if s['k']=='end' else 3.4 if s['k']=='chapter' else 3.2;s['vd']=max(lo,v['dur']+(1.1 if s['k']!='end' else 4.4))
open('week.js','w',encoding='utf-8').write('window.WEEK='+json.dumps(WK,ensure_ascii=False)+';')
FPS=30
def chap(i):return next((s['t'] for s in reversed(WK['slides'][:i+1]) if s['k']=='chapter'),'')
def page(pw):
    b=pw.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',e))
    g.goto('file://'+H+'/week.html');g.wait_for_timeout(2500);g.evaluate("document.fonts.ready.then(()=>1)");g.evaluate('fit()')
    bad=g.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)");print('missing images',set(bad));return b,g
def music(T,cuts,chaps,path):
    # calm original bed (92 bpm, A minor), not the reels' theme
    SR=44100;n=int(T*SR);o=np.zeros(n+SR*3);bt=60/92;rng=np.random.default_rng(3)
    def add(s,t,g):
        i=int(t*SR)
        if 0<=i<n:o[i:i+len(s)]+=g*s[:len(o)-i]
    X=lambda L:np.arange(int(L*SR))/SR
    def note(f,L,d):x=X(L);return (np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)+.12*np.sin(6*np.pi*f*x))*np.exp(-x*d)*np.minimum(1,x/.006)
    def pad(f,L):x=X(L);return np.sin(2*np.pi*f*x+.6*np.sin(2*np.pi*.4*x))*np.minimum(1,x/.5)*np.minimum(1,(L-x)/.6)
    x=X(.3);kick=np.sin(2*np.pi*np.cumsum(48+70*np.exp(-x*35))/SR)*np.exp(-x*11)
    x=X(.05);w=rng.normal(0,1,len(x));hat=np.diff(w,prepend=0)*np.exp(-x*90)
    x=X(.16);w=rng.normal(0,1,len(x));snap=np.diff(w,prepend=0)*np.exp(-x*32)
    ch=[(220,261.63,329.63,110),(174.61,220,261.63,87.31),(130.81*2,329.63,392,130.81),(196,246.94,293.66,98)]
    bars=int(T/(bt*4))+1;P={}
    for c in ch:
        for f in c:P[f]=note(f*2,.9,5);P[('b',f)]=note(f/1,bt*1.6,2.4);P[('p',f)]=pad(f,bt*4+.5)
    for b in range(bars):
        t0=b*bt*4;c=ch[b%4];sec=(b//8)%3
        for f in c[:3]:add(P[('p',f)],t0,.035)
        for k in (0,1.5,2,3.5):add(P[('b',c[3])],t0+k*bt,.17)
        for k in range(8):
            if sec==1 or k%2==0:add(P[c[[0,1,2,1,0,2,1,2][k]]],t0+k*bt/2,.06)
        if b>0:
            for k in (0,2):add(kick,t0+k*bt,.38)
            for k in (1,3):add(snap,t0+k*bt,.045)
            for k in range(8):add(hat,t0+k*bt/2,.016+.008*(k%2))
    x=X(.32);w=rng.normal(0,1,len(x));sw=np.convolve(w,np.ones(14)/14,'same')*np.sin(np.pi*x/.32)**2
    for c in cuts:add(sw,c+.02,.16)
    x=X(1.3);boom=np.sin(2*np.pi*np.cumsum(42+60*np.exp(-x*9))/SR)*np.exp(-x*3)
    for c in chaps:add(boom,c+.35,.5)
    o=o[:n];o*=np.minimum(1,np.arange(n)/SR/1.0);o=np.tanh(o*1.3);o/=abs(o).max()*1.25
    w=wave.open(path,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
if __name__=='__main__':
    with sync_playwright() as pw:
        b,g=page(pw);D=g.evaluate('D.map(d=>Math.round(d*30)/30)');AN=g.evaluate('AN');N=len(D);print(N,'slides',round(sum(D),1),'s')
        if sys.argv[2]=='sheet':
            from PIL import Image
            c=6;per=36
            for q in range(0,N,per):
                m=min(per,N-q);I=Image.new('RGB',(c*400,((m+c-1)//c)*225))
                for i in range(q,q+m):
                    g.evaluate(f'render({i},{D[i]})');g.screenshot(path='/tmp/w.jpg',type='jpeg',quality=85);I.paste(Image.open('/tmp/w.jpg').resize((400,225)),((i-q)%c*400,(i-q)//c*225))
                I.save(f'/tmp/week{q//per}.jpg',quality=90)
            sys.exit()
        # moving news line under every page: one long strip slid by ffmpeg
        tick=[s['x'].replace('*','') for s in WK['slides'] if s['k']=='say'][:14]
        from PIL import Image  # each headline is its own picture: very wide pages come out broken
        g2=b.new_page(viewport={'width':1920,'height':64});g2.goto('file://'+H+'/week.html');ims=[]
        for x in tick:
            g2.evaluate("x=>{document.body.innerHTML='<div id=q style=\"position:absolute;right:0;top:0;height:64px;background:#121212;color:#fff;font:700 32px/58px C;white-space:nowrap;padding:0 34px\">'+x+' <span style=\"color:#ffd21f;margin-right:60px\">●</span></div>'}",x)
            g2.wait_for_timeout(120);g2.locator('#q').screenshot(path='tk.png');ims.append(Image.open('tk.png').convert('RGB').copy())
        w=sum(i.width for i in ims);I=Image.new('RGB',(w,64));x0=w
        for i in ims:x0-=i.width;I.paste(i,(x0,0))
        I.save('tick.png');os.remove('tk.png');print('ticker',w)
        T=sum(D)
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-loop','1','-framerate','30','-i','tick.png','-filter_complex',
          f"[1:v]split[a][b];[a][b]hstack,fps=30[t];[0:v][t]overlay=x='-{w}+mod(t*110,{w})':y=1016:shortest=1:eval=frame,format=yuv420p[v]",'-map','[v]','-c:v','libx264','-preset','veryfast','-crf','20','-r','30','week.tmp.mp4'],stdin=subprocess.PIPE)
        eng=open('week.html',encoding='utf-8').read()
        for i in range(N):
            n=round(D[i]*FPS);m=min(n,math.ceil(AN[i]*FPS));im=None
            hs=hashlib.md5(json.dumps([eng,i>0 and i%2,[{k:v for k,v in q.items() if k!='vd'} for q in WK['slides'][max(0,i-1):i+1]],WK.get('when'),chap(i)],ensure_ascii=False).encode()).hexdigest()[:16];cd='cache/'+hs;os.makedirs(cd,exist_ok=True)
            for f in range(n):
                if f<=m or im is None:
                    fn=f'{cd}/{f}.jpg'
                    if os.path.exists(fn):im=open(fn,'rb').read()
                    else:
                        g.evaluate(f'render({i},{f/FPS})');im=g.screenshot(type='jpeg',quality=92);open(fn+'.t','wb').write(im);os.replace(fn+'.t',fn)
                ff.stdin.write(im)
        ff.stdin.close();assert ff.wait()==0;b.close()
    acc=np.cumsum([0]+D);music(T,acc[1:-1],[acc[i] for i,s in enumerate(WK['slides']) if s['k']=='chapter'],'week.wav')
    st=T-4.05
    if VO:
        SR=44100;rd=lambda p:(lambda w:np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768)(wave.open(p));bed=rd('week.wav');vt=np.zeros(len(bed)+SR*20)
        for v in VO:
            a=rd(v['wav']);k=int((acc[v['slide']]+.45)*SR);vt[k:k+len(a)]+=a
        vt=vt[:len(bed)];q=SR//50;env=np.abs(vt[:len(vt)//q*q]).reshape(-1,q).max(1)>.02
        on=np.convolve(env,np.ones(45),'same')>0;gn=np.convolve(np.where(on,.22,.75),np.ones(15)/15,'same');gn=np.interp(np.arange(len(bed)),np.arange(len(gn))*q,gn)
        o=np.clip(bed*gn+vt,-1,1);w=wave.open('week.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','week.tmp.mp4','-i','week.wav','-i','../../kora247-site/assets/sounds/outro-kora247.mp3','-filter_complex',f'[1:a]aformat=channel_layouts=stereo,afade=t=out:st={st}:d=0.5[b];[2:a]aformat=sample_rates=44100:channel_layouts=stereo,adelay={int(st*1000)}|{int(st*1000)}[o];[b][o]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',sys.argv[2]],check=True)
    os.remove('week.tmp.mp4');os.remove('week.wav')
    t=0
    for i,s in enumerate(WK['slides']):  # YouTube chapters
        if s['k']=='chapter':print(f'{int(acc[i])//60}:{int(acc[i])%60:02d} {s["t"]}')
