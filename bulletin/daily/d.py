"""Spoken bulletin in the new look (BOBOS 1 Jan 2027), reusable. Working folder /home/claude/dv.
  d.py voice SPEC VOICE.wav   -> finds the items in the recording (one long pause between items) + phrase times -> at.json
  d.py build SPEC [N]         -> v.html + mix for the first N items (default all)
  d.py sheet T1 T2 ..         -> sheet.jpg ;  d.py render OUT.mp4 -> video with sound (then h2h/sign.py for our ending)
SPEC.py: ITEMS=[dict(p=palette, g=ghost word, w=[phrase,...], s=[(phrase index, kind, options),...])]; 'c' crests from club_logos, 'f' faces 'club/slug'."""
import sys,json,re,subprocess,wave,io,os,runpy,numpy as np
D='/home/claude/dv/';G='/home/claude/gen/';SITE='/home/claude/kora247-site/';SR=44100;os.chdir(D)
def load(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','aresample=44100','-ac','1','-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').astype(float)
def quiet(x,mn):
    n=441;e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1));q=e<.03*np.percentile(e,97);r=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]==q[i]:j+=1
        if q[i] and j-i>=mn*100:r.append((i/100,j/100))
        i=j
    return r,len(q)/100
def voice(spec,f):
    I=spec['ITEMS'];x=load(f);r,T=quiet(x,.07);head=r[0][1] if r and r[0][0]<.05 else 0;tail=r[-1][0] if r and r[-1][1]>T-.05 else T
    ins=[a for a in r if a[0]>head+.05 and a[1]<tail-.05];cut=sorted(sorted(ins,key=lambda a:a[0]-a[1])[:len(I)-1]);print('item pauses',[(round(a,2),round(b-a,2)) for a,b in cut],'next longest',round(max([b-a for a,b in ins if (a,b) not in cut] or [0]),2))
    st=[head]+[b for a,b in cut];en=[a for a,b in cut]+[tail];out=[]
    for it,a,b in zip(I,st,en):
        L=[len(re.sub(r'[^\w ]','',w))+2 for w in it.get('say',it['w'])];c=np.cumsum(L)/sum(L);inn=[q for q in ins if q[0]>a+.1 and q[1]<b-.1];P=[];s=a
        for k in range(len(L)):
            g=a+(b-a)*c[k]
            if k==len(L)-1:P.append((s,b));break
            near=sorted(inn,key=lambda q:abs((q[0]+q[1])/2-g)-(q[1]-q[0])*1.5)
            if near and abs(sum(near[0])/2-g)<.8 and near[0][0]>s+.2:P.append((s,near[0][0]));s=near[0][1];inn=[q for q in inn if q[0]>s]
            else:P.append((s,g));s=g
        out.append(dict(a=a,b=b,p=[[round(u-a,3),round(v-a,3)] for u,v in P]));print(round(a,2),round(b,2),out[-1]['p'])
    json.dump(out,open('seg.json','w'));y=(x*32767).clip(-32767,32767).astype('<i2');w=wave.open('vo.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes(y.tobytes());w.close()
def art(I):
    from PIL import Image,ImageFilter
    for it in I:
        for _,k,o in it['s']:
            for c in[o.get(z) for z in('c','a','b','r','l','m')]:
                if isinstance(c,str) and re.fullmatch(r'[a-z0-9-]+',c):
                    q=G+f'club_logos/{c}.png'
                    if not os.path.exists(q):sys.exit('no crest '+c)
                    Image.open(q).convert('RGBA').save(f'c/{c}.png')
            f=o.get('f')
            if f:
                i=Image.open(SITE+f'assets/players/{f}.webp').convert('RGBA');i=i.resize((i.width*3,i.height*3),Image.LANCZOS);z=Image.new('RGBA',(i.width+50,i.height+50));z.paste(i,(25,25));a=z.getchannel('A').filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(2));w=Image.new('RGBA',z.size,(255,)*4);w.putalpha(a);Image.alpha_composite(w,z).save('p/'+f.replace('/','_')+'.png')
B=r'''
 verdict:o=>(o.f?im(`p/${o.f}.png`,540,760,720,820,'m'):o.c?im(`c/${o.c}.png`,540,760,620,680,'m'):'')+`<div id="stp" class="st" style="top:${o.y||820}px;font-size:${o.fs||170}px;${o.ok?'border-color:#39d070;color:#39d070;background:#02240fe6':''}">${o.st}</div>`+tx('h1',1230,112,o.h||'','y'),
 move:o=>tx('h1',300,118,o.h,'y')+im(`c/${o.a}.png`,810,780,400,460,'ca')+im(`c/${o.b}.png`,270,780,400,460,'cb')+`<div id="ar" class="a y" style="left:440px;width:200px;text-align:center;top:690px;font-size:150px;line-height:1">◀</div>`+(o.b2?`<div id="pb" class="pl w" style="top:1180px">${o.b2}</div>`:''),
'''
U=r'''
 verdict:(u,o)=>{op('m',1);tf('m',`scale(${1.02+.03*u})`);const e=$('m');if(e&&o.f)e.style.filter=u>.5?'grayscale(.75) brightness(.62)':'';slam('stp',u-.45,.16,'translateX(-50%) rotate(-9deg)',3.4);pop('h1',u-.75)},
 move:(u,o)=>{pop('h1',u-.05);pop('ca',u-.05);pop('cb',u-.45);op('ar',cl((u-.25)/.1));tf('ar',`translateX(${-26*Math.abs(Math.sin(u*6))}px)`);op('pb',cl((u-.8)/.05));tf('pb',`translateX(-50%) scale(${.3+.7*bk((u-.8)/.3)})`)},
'''
def build(spec,n=None):
    sys.path[:0]=[G+'weekly'];import his_music
    I=spec['ITEMS'][:n];seg=json.load(open('seg.json'))[:len(I)];x=load('vo.wav');art(I);t=.25;at=[];V=[];cuts=[]
    for it,s in zip(I,seg):
        at.append(round(t,3));V.append((t,x[int(max(0,s['a']-.03)*SR):int((s['b']+.06)*SR)].copy()))
        for j,(k,_,o) in enumerate(it['s']):cuts.append(t+(s['p'][int(k)][0]+(k-int(k))*(s['p'][int(k)][1]-s['p'][int(k)][0]) if j else -.12))
        t+=s['b']-s['a']+.32
    at.append(round(t,3));json.dump(at,open('at.json','w'));end=t;N=int(end*SR);v=np.zeros(N);fx=np.zeros(N)
    for a,y in V:
        q=y[abs(y)>.02];y=y*.17/np.sqrt((q**2).mean());k=int(.02*SR);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);i=int((a-.03)*SR);v[i:i+len(y)]+=y[:N-i]
    for c in cuts:
        m=int(.5*SR);u=np.arange(m)/SR;b=np.sin(2*np.pi*(46*u+38*(1-np.exp(-u*22))/22))*np.exp(-u*9)*.42;i=max(0,int(c*SR));e=min(N,i+m);fx[i:e]+=b[:e-i]
    his_music.bed(end,[c for c in cuts if c>.4],'bed.wav',kind='news',fade=.3);m=load('bed.wav')[:N];m=np.pad(m,(0,N-len(m)));k=int(.3*SR);env=np.clip(np.convolve((abs(v)>.012).astype(float),np.ones(k)/k,'same')*1.6,0,1);m*=.62-.42*env
    z=np.tanh(1.15*(v*1.25+m*.55+fx*.5));z*=.9/abs(z).max();w=wave.open('mix.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((z*32767).astype('<i2').tobytes());w.close()
    subprocess.run('ffmpeg -v error -y -i mix.wav -af loudnorm=I=-15:TP=-1.5,aresample=44100 mixn.wav',shell=True,check=True)
    J=[]
    for it,s in zip(I,seg):
        P=s['p'];sc=[[round(P[int(k)][0]+(k-int(k))*(P[int(k)][1]-P[int(k)][0]),3) if j else 0,kk,dict(o,**({'f':o['f'].replace('/','_')} if o.get('f') else {}))] for j,(k,kk,o) in enumerate(it['s'])]
        J.append(dict(p=it['p'],g=it['g'],s=sc,w=[[a,b-.04,t] for (a,b),t in zip(P,it['w'])],d=round(s['b']-s['a'],3)))
    s=open(G+'bulletin/v2/v.html').read();i=s.index('const IT=[');j=s.index('const im=(src');s=s[:i]+'const IT='+json.dumps(J,ensure_ascii=False)+';\n'+s[j:]
    s=s.replace('const B={','const B={'+B,1).replace('const U={','const U={'+U,1).replace('total=at[6]','total=at[IT.length]').replace('1000-5*10','1000-(IT.length-1)*10').replace('for(let i=1;i<6;i++){const v=t-(K[i]-.42)','for(let i=1;i<IT.length;i++){const v=t-(K[i]-.42)')
    import glob;k=s.index('const src=[...new Set(');e=s.index('window.KEEP=');s=s[:k]+'const src='+json.dumps(glob.glob('c/*.png')+glob.glob('p/*.png')+['ball.png','logo.png'])+';'+s[e:];open('v.html','w').write(s);print('length',round(end,2),'items at',at)
def page(p):
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+D+'v.html');g.evaluate('a=>init(a)',json.load(open('at.json')));return b,g
def sheet(ts):
    from playwright.sync_api import sync_playwright;from PIL import Image
    with sync_playwright() as p:
        b,g=page(p);I=Image.new('RGB',(8*270,-(-len(ts)//8)*480))
        for i,t in enumerate(ts):g.evaluate(f'R({t})');g.wait_for_timeout(40);I.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))).resize((270,480)),(i%8*270,i//8*480))
        I.save('sheet.jpg',quality=86)
def part(a):
    from playwright.sync_api import sync_playwright
    a,z,o=a
    with sync_playwright() as p:
        b,g=page(p);ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p {o}'.split(),stdin=subprocess.PIPE)
        for k in range(a,z):g.evaluate(f'R({k/30})');ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();assert ff.wait()==0;b.close()
def render(out):
    from multiprocessing import Pool
    n=int(json.load(open('at.json'))[-1]*30);c=max(2,min(6,os.cpu_count()));e=[n*i//c for i in range(c+1)]
    with Pool(c) as P:P.map(part,[(e[i],e[i+1],f'x{i}.mp4') for i in range(c)])
    open('l.txt','w').write(''.join(f"file 'x{i}.mp4'\n" for i in range(c)));subprocess.run(f'ffmpeg -y -v error -f concat -i l.txt -i mixn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {out}',shell=True,check=True);print('rendered',out,n/30)
if __name__=='__main__':
    c=sys.argv[1]
    if c in('voice','build'):
        S=runpy.run_path(sys.argv[2])
        voice(S,sys.argv[3]) if c=='voice' else build(S,int(sys.argv[3]) if len(sys.argv)>3 else None)
    elif c=='sheet':sheet([float(x) for x in sys.argv[2:]])
    else:render(sys.argv[2])
