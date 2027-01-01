"""cuts one long recording into its lines by the silences: python3 split.py file.wav"""
import wave,numpy as np,sys
def load(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768,w.getframerate()
def parts(a,sr,gap,th=0.012):
    n=int(sr*.01);e=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a)-n,n)]);on=e>th;o=[];s=None;q=0
    for i,x in enumerate(on):
        if x:
            if s is None:s=i
            q=0;last=i
        elif s is not None:
            q+=1
            if q*.01>=gap:
                if last-s>=6:o.append((s*n,(last+1)*n))
                s=None;q=0
    if s is not None:o.append((s*n,(last+1)*n))
    return o
if __name__=='__main__':
    a,sr=load(sys.argv[1]);print(len(a)/sr,sr)
    for g in (.2,.3,.35,.4,.45,.5,.55,.6,.7,.8,1):print(g,len(parts(a,sr,g)))
