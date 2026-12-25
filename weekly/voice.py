"""Cut BOBOS's voice recordings into lines, one per slide.
Usage: python3 voice.py voice-YYYY-MM-DD.py outdir part1.m4a part2.m4a ...   (one file per part, same order as V; "-" = no recording)
A line that is None = a slide with no voice (keeps its normal time). Every part: silence between lines splits it. If the count differs from the script, prints the pieces so they can be mapped by hand (map.json {part:[[[from,to],..] per line]}, which also drops false starts)."""
import sys,os,json,subprocess,runpy,wave
import numpy as np
V=runpy.run_path(sys.argv[1])['V'];out=sys.argv[2];os.makedirs(out,exist_ok=True);SR=44100
MAP=json.load(open(out+'/map.json')) if os.path.exists(out+'/map.json') else {}
AF='highpass=f=80,afftdn=nf=-28,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3,loudnorm=I=-16:TP=-1.5:LRA=7'
def load(p):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-af',AF,'-ac','1','-ar',str(SR),'/tmp/vo.wav'],check=True);w=wave.open('/tmp/vo.wav');return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
def size(t):  # how long a line should take, in letters
    import re
    t=re.sub('[\u064b-\u0652]','',t);return len(re.findall('[\u0621-\u064a]',t))+9*len(re.findall(r'\d+',t))+2.5*len(re.findall('[.،:؟]',t))
def pieces(a,lines):
    """best split at pauses: long pauses win, and every piece should last as long as its text needs"""
    q=SR//50;e=np.sqrt((a[:len(a)//q*q].reshape(-1,q)**2).mean(1));th=max(.006,np.percentile(e,95)*.07);on=e>th;seg=[];st=None;last=0
    for i,v in enumerate(on):
        if v:
            if st is None:st=i
            elif i-last>12:
                if last-st>5:seg.append([st/50,(last+1)/50])
                st=i
            last=i
    if st is not None and last-st>5:seg.append([st/50,(last+1)/50])
    m,k=len(seg),len(lines);S=[size(x) for x in lines];talk=sum(y-x for x,y in seg);rate=talk/sum(S);INF=1e9
    B=[[INF]*(k+1) for _ in range(m+1)];P=[[0]*(k+1) for _ in range(m+1)];B[0][0]=0
    for j in range(1,k+1):
        for y in range(j,m+1):
            for x in range(j-1,y):
                if B[x][j-1]>=INF:continue
                d=sum(p1-p0 for p0,p1 in seg[x:y]);inner=max([seg[z+1][0]-seg[z][1] for z in range(x,y-1)],default=0)
                c=B[x][j-1]+(np.log(d/(S[j-1]*rate))*2)**2+max(0,inner-.55)*2.2-(min(1.3,seg[x][0]-seg[x-1][1])*2.2 if x else 0)
                if c<B[y][j]:B[y][j]=c;P[y][j]=x
    out=[];y=m
    for j in range(k,0,-1):x=P[y][j];out.append((seg[x][0],seg[y-1][1]));y=x
    out=out[::-1]
    for (x,y),t in zip(out,lines):
        inn=[(seg[z][1],round(seg[z+1][0]-seg[z][1],2)) for z in range(len(seg)-1) if seg[z][0]>=x and seg[z+1][1]<=y]
        r=(y-x)/(size(t)*rate);print(f'   {x:6.2f}-{y:6.2f} {y-x:5.1f}s x{r:.2f} longest inner pause {max([g for _,g in inn],default=0)} | {t[:60]}'+('   <<<' if r>1.6 or r<.6 else ''))
    return out
def join(a,spans):  # spans of one line one after the other; pauses inside a line are cut to 0.42 s so the reading flows
    q=SR//50;out=[]
    for x,y,*gain in spans:  # optional third number = louder/quieter (a word he said too softly)
        c=a[max(0,int((x-.08)*SR)):int((y+.18)*SR)].copy();c=np.clip(c*(gain[0] if gain else 1),-.95,.95);e=np.sqrt((c[:len(c)//q*q].reshape(-1,q)**2).mean(1));on=e>.012;i=0;r=[];last=0
        while i<len(on):
            if on[i]:i+=1;continue
            k=i
            while k<len(on) and not on[k]:k+=1
            if i and k<len(on) and k-i>24:r.append((last,(i+12)*q));last=(k-9)*q
            i=k
        r.append((last,len(c)))
        for p0,p1 in r:
            z=c[p0:p1].copy();m=min(len(z)//2,300);z[:m]*=np.linspace(0,1,m);z[-m:]*=np.linspace(1,0,m);out.append(z)
        out.append(np.zeros(int(.12*SR)))
    return np.concatenate(out[:-1])
L=[];n=0;ok=True
for i,((t,lines),f) in enumerate(zip(V,sys.argv[3:])):
    idx=[n+j for j,x in enumerate(lines) if x];n+=len(lines);lines=[x for x in lines if x]
    if f=='-':continue
    a=load(f);seg=MAP.get(str(i+1)) or pieces(a,lines);print(i+1,t,'lines',len(lines),'pieces',len(seg),'' if len(seg)==len(lines) else '<<<<')
    if len(seg)!=len(lines):ok=False;print([(round(x,2),round(y,2)) for x,y in seg])
    for j,sp in enumerate(seg[:len(lines)]):
        c=join(a,sp if isinstance(sp[0],(list,tuple)) else [sp]);k=min(len(c),400);c[:k]*=np.linspace(0,1,k);c[-k:]*=np.linspace(1,0,k)
        p=os.path.abspath(f'{out}/{idx[j]:03d}.wav');w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((c*32767).astype('<i2').tobytes());w.close();L.append(dict(slide=idx[j],wav=p,dur=len(c)/SR,part=i+1,text=lines[j]))
json.dump(L,open(out+'/lines.json','w'),ensure_ascii=False,indent=0);print('total',round(sum(x['dur'] for x in L),1),'s','OK' if ok else 'CHECK')
