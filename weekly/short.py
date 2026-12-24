"""Fast vertical Short of the weekly video, music only (BOBOS 24 Dec: focused, quick, never his cut-up voice, ends on «عاوز تشوف الفيديو كامل؟ اللينك في الكومنتات»).
python3 short.py short-YYYY-MM-DD.json out.mp4 [sheet]     every page lasts n beats at 128 bpm"""
import sys,os,re,json,subprocess,wave,numpy as np
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H);SL=json.load(open(sys.argv[1]));out=sys.argv[2];BT=60/128;FPS=30
F=''.join(re.findall(r'@font-face\{[^}]*\}',open('week.html',encoding='utf-8').read()));L='../../kora247-site/assets/logo-original.png';C=lambda s:f'../club_logos/{s}.png'
R=lambda s:re.sub(r'\*([^*]+)\*',r'<span class="hl">\1</span>',s)
def pg(i,s):
    b=[]
    if s.get('end'):
        b=[f'<img class="a" src="{L}" style="height:270px">',f'<div class="a t" style="font-size:138px;white-space:nowrap">{s.get("t") or "عاوز تشوف<br>الفيديو كامل؟"}</div>',f'<div class="a pill">{s.get("p") or "اللينك في الكومنتات"}</div>','<svg class="a arr" width="190" height="210" viewBox="0 0 190 210"><path d="M95 8V170M25 105L95 185L165 105" fill="none" stroke="#ffd21f" stroke-width="32" stroke-linecap="round" stroke-linejoin="round"/></svg>']
    else:
        if s.get('logo'):b.append(f'<img class="a" src="{L}" style="height:360px">')
        if s.get('score'):
            z=s['score'];b.append(f'<div class="a sc"><div><img src="{C(z[0])}"><p>{z[1]}</p></div><div><img src="{C(z[3])}"><p>{z[4]}</p></div></div><div class="a big">{z[5]}<i>–</i>{z[2]}</div>')
        if s.get('c'):
            m=[f'<img src="{C(c)}" style="height:{430 if len(s["c"])>1 else 560}px;max-width:{400 if len(s["c"])>1 else 700}px;object-fit:contain">' for c in s['c']];b.append('<div class="a cs">'+('<b>×</b>' if s.get('vs') else '').join(m)+'</div>')
        b.append(f'<div class="a t">{R(s["t"])}</div>')
        if s.get('y'):b.append(f'<div class="a t y">{s["y"]}</div>')
        if s.get('s'):b.append(f'<div class="a sub">{s["s"]}</div>')
    k=f'<div class="k">{s["k"]}</div><img class="lg" src="{L}">' if s.get('k') else ''
    return f'<div class="pg {s["bg"]}"><img class="wm" src="{L}">{k}<div class="box">{"".join(b)}</div></div>'
CSS='''*{margin:0;box-sizing:border-box}html{overflow:hidden}body{width:1080px;height:1920px;overflow:hidden;font-family:C;font-weight:900;color:#121212;background:#111}
.pg{position:absolute;inset:0;background:#f6f4ef;overflow:hidden}.pg:before{content:"";position:absolute;inset:0;background-image:radial-gradient(#0000001c 2.4px,transparent 2.8px);background-size:24px 24px}.red{background:#c8101a;color:#fff}.ink{background:#141416;color:#fff}.red:before,.ink:before{background-image:radial-gradient(#ffffff26 2.4px,transparent 2.8px)}
.wm{position:absolute;width:1500px;left:-210px;top:560px;opacity:.05;filter:grayscale(1)}.red .wm,.ink .wm{filter:grayscale(1) brightness(3);opacity:.09}
.box{position:absolute;left:50px;right:50px;top:330px;height:1130px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:38px;text-align:center}
.k{position:absolute;right:60px;top:170px;background:#c8101a;color:#fff;font-size:62px;line-height:1.3;padding:4px 44px 14px}.red .k{background:#fff;color:#c8101a}.lg{position:absolute;left:60px;top:160px;height:125px}
.box>*{flex:none}.t{font-size:148px;line-height:1.28}.y,.red .hl,.ink .hl{color:#ffd21f}.hl{color:#c8101a}.sc{display:flex;gap:130px}.sc img{height:330px;width:330px;object-fit:contain}.sc p{font-size:64px;line-height:1.5}
.big{font-size:330px;line-height:1;direction:ltr;color:#c8101a}.big i{font-style:normal;padding:0 26px;font-size:220px}.red .big{color:#ffd21f}.cs{display:flex;align-items:center;gap:30px;direction:rtl}.cs b{font-size:150px;color:#c8101a}
.sub{font-size:84px;background:#121212;color:#fff;padding:4px 50px 20px}.pill{background:#fff;color:#c8101a;font-size:84px;line-height:1.3;border-radius:90px;padding:12px 60px 28px;white-space:nowrap}'''
JS='''const P=[...document.querySelectorAll('.pg')],c=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-x,4),bk=x=>1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2);
P.forEach(e=>e.querySelectorAll('.t').forEach(t=>{let f=148;while(t.scrollWidth>980&&f>70)t.style.fontSize=(f-=4)+'px'}));
P.forEach(e=>{const b=e.querySelector('.box'),h=[...b.children].reduce((q,x)=>q+x.getBoundingClientRect().height,0)+38*(b.children.length-1);if(h>1130)b.style.zoom=1;if(h>1130){const z=1130/h;b.style.height='1130px';b.style.transform=`scale(${z})`;b.style.overflow='visible'}});
function render(i,l){P.forEach((e,j)=>e.style.visibility=j===i||(j===i-1&&l<.24)?'visible':'hidden');const e=P[i],q=eo(c(l/.22));e.style.transform=i?(i%2?`translateX(${(1-q)*100}%)`:`translateY(${(1-q)*100}%)`):'none';if(i)P[i-1].style.transform='none';
e.querySelectorAll('.a').forEach((x,j)=>{const b=i?bk(c((l-.1-j*.1)/.26)):1;x.style.opacity=i?c((l-.1-j*.1)*9):1;x.style.transform=`scale(${(1.35-.35*b)*(1+.012*l)}) `+(x.classList.contains('arr')?`translateY(${Math.abs(Math.sin((l*128/60)*Math.PI))*34}px)`:'')});}'''
def music(T,cuts,end,path):
    SR=44100;n=int(T*SR);o=np.zeros(n+SR*3);rng=np.random.default_rng(7);X=lambda s:np.arange(int(s*SR))/SR
    def add(s,t,g):
        i=int(t*SR)
        if 0<=i<n:o[i:i+len(s)]+=g*s[:len(o)-i]
    x=X(.28);kick=np.tanh(2*np.sin(2*np.pi*np.cumsum(46+130*np.exp(-x*38))/SR)*np.exp(-x*9))
    x=X(.18);w=rng.normal(0,1,len(x));clap=np.diff(w,prepend=0)*np.exp(-x*26);x=X(.05);w=rng.normal(0,1,len(x));hat=np.diff(np.diff(w,prepend=0),prepend=0)*np.exp(-x*80)
    def saw(f,s,d):x=X(s);y=sum(np.sin(2*np.pi*f*k*x)/k*np.exp(-x*k*1.5) for k in range(1,9));return y*np.exp(-x*d)*np.minimum(1,x/.004)
    ch=[(55,220,261.63,329.63),(43.65,174.61,220,261.63),(65.41,196,261.63,329.63),(49,196,246.94,293.66)]
    for b in range(int(T/BT)+1):
        t=b*BT;c=ch[(b//4)%4];last=t>end
        add(kick,t,.6)
        if b%2:add(clap,t,.13)
        for h in range(4):add(hat,t+h*BT/4,.035 if h==2 else .014)
        for h in (.5,.75):add(saw(c[0]*2,BT/2,7),t+h*BT,.24)
        for h,k in ((0,1),(.75,2),(1.5,3)) if b%2==0 else ((.25,2),):
            for m in (1,2):add(saw(c[k]*m,.35,8),t+h*BT,.10/m)
        if b%4==0:
            for f in c[1:]:add(saw(f,BT*2.2,2.2),t,.09)
    x=X(.34);w=rng.normal(0,1,len(x));sw=np.convolve(w,np.ones(9)/9,'same')*(x/.34)**2
    x=X(.9);im=np.tanh(3*np.sin(2*np.pi*np.cumsum(38+90*np.exp(-x*14))/SR)*np.exp(-x*4.5))
    for c in cuts:add(sw,c-.30,.3);add(im,c,.42)
    o=o[:n];o[-int(.7*SR):]*=np.linspace(1,0,int(.7*SR));o=np.tanh(o*1.25);o*=.86/abs(o).max()
    w=wave.open(path,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
ST=[0]
for s in SL:ST.append(ST[-1]+s['n']*BT)
T=ST[-1]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e))
    open('_short.html','w',encoding='utf-8').write(f'<!doctype html><html dir="rtl"><meta charset="utf-8"><style>{F}{CSS}</style>{"".join(pg(i,s) for i,s in enumerate(SL))}<script>document.fonts.ready.then(()=>0)</script></html>')
    g.goto('file://'+H+'/_short.html');g.wait_for_timeout(1500);g.add_script_tag(content=JS+';window.render=render');print('missing',g.evaluate('[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)'))
    if len(sys.argv)>3:
        from PIL import Image
        I=Image.new('RGB',(5*300,-(-len(SL)//5)*533))
        for i,s in enumerate(SL):g.evaluate(f'render({i},{s["n"]*BT-.1})');g.screenshot(path='/tmp/s.png');I.paste(Image.open('/tmp/s.png').convert('RGB').resize((300,533)),(i%5*300,i//5*533))
        I.save('/tmp/short.jpg',quality=92)
    else:
        music(T,ST[1:-1],ST[-2],'_short.wav');ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i','_short.wav','-map','0:v','-map','1:a','-af','loudnorm=I=-15:TP=-1.5','-ar','44100','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
        for f in range(round(T*FPS)):
            t=f/FPS;i=max(k for k in range(len(SL)) if ST[k]<=t+1e-6);g.evaluate(f'render({i},{t-ST[i]})');ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();ff.wait();os.remove('_short.wav')
os.remove('_short.html');print(round(T,2),'s')
