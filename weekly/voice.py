"""Cut BOBOS's voice recordings into lines, one per slide.
Usage: python3 voice.py voice-YYYY-MM-DD.py outdir part1.m4a part2.m4a ...   (one file per part, same order as V; "-" = no recording)
A line that is None = a slide with no voice (keeps its normal time). Every part: silence between lines splits it. If the count differs from the script, prints the pieces so they can be mapped by hand (map.json {part:[[from,to],..]})."""
import sys,os,json,subprocess,runpy,wave
import numpy as np
V=runpy.run_path(sys.argv[1])['V'];out=sys.argv[2];os.makedirs(out,exist_ok=True);SR=44100
MAP=json.load(open(out+'/map.json')) if os.path.exists(out+'/map.json') else {}
AF='highpass=f=80,afftdn=nf=-28,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3,loudnorm=I=-16:TP=-1.5:LRA=7'
def load(p):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-af',AF,'-ac','1','-ar',str(SR),'/tmp/vo.wav'],check=True);w=wave.open('/tmp/vo.wav');return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
def pieces(a,want):
    q=SR//50;e=np.sqrt((a[:len(a)//q*q].reshape(-1,q)**2).mean(1));th=max(.006,np.percentile(e,95)*.07);on=e>th;best=None
    for gap in np.arange(1.2,.24,-.05):  # shorter and shorter pause until the count fits
        g=int(gap*50);seg=[];s=None;last=-9999
        for i,v in enumerate(on):
            if v:
                if s is None:s=i
                elif i-last>g:seg.append((s,last));s=i
                last=i
        if s is not None:seg.append((s,last))
        seg=[(x/50,(y+1)/50) for x,y in seg if y-x>12]
        if best is None or abs(len(seg)-want)<abs(len(best)-want):best=seg
        if len(seg)==want:break
    return best
L=[];n=0;ok=True
for i,((t,lines),f) in enumerate(zip(V,sys.argv[3:])):
    idx=[n+j for j,x in enumerate(lines) if x];n+=len(lines);lines=[x for x in lines if x]
    if f=='-':continue
    a=load(f);seg=MAP.get(str(i+1)) or pieces(a,len(lines));print(i+1,t,'lines',len(lines),'pieces',len(seg),'' if len(seg)==len(lines) else '<<<<')
    if len(seg)!=len(lines):ok=False;print([(round(x,2),round(y,2)) for x,y in seg])
    for j,(x,y) in enumerate(seg[:len(lines)]):
        c=a[max(0,int((x-.08)*SR)):int((y+.18)*SR)].copy();k=min(len(c),400);c[:k]*=np.linspace(0,1,k);c[-k:]*=np.linspace(1,0,k)
        p=os.path.abspath(f'{out}/{idx[j]:03d}.wav');w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((c*32767).astype('<i2').tobytes());w.close();L.append(dict(slide=idx[j],wav=p,dur=len(c)/SR,part=i+1,text=lines[j]))
json.dump(L,open(out+'/lines.json','w'),ensure_ascii=False,indent=0);print('total',round(sum(x['dur'] for x in L),1),'s','OK' if ok else 'CHECK')
