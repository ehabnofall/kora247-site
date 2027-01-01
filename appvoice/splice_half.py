"""«انتهى الشوط الأول» (h1-end) and «بداية الشوط الثاني» (h2) for باسل, out of et1-end and et2 without «الإضافي» (1 Jan 2027)"""
import numpy as np,sys
S="/home/claude/kora247-site/m/v/";R=24000;L=lambda i:np.frombuffer(open(S+"basel/%s.pcm"%i,'rb').read(),'<i2').astype(float)/32768
def join(a,b,ms):
    n=int(ms*R/1000);k=np.linspace(0,1,n);return np.concatenate([a[:-n],a[-n:]*np.sqrt(1-k)+b[:n]*np.sqrt(k),b[n:]])
def near(x,t,y,u,w=.006):      # the best meeting point of the two waves
    n=int(.012*R);i=int(t*R);A=x[i-n:i];best=max(range(int((u-w)*R),int((u+w)*R)),key=lambda j:(A*y[j-n:j]).sum()/((y[j-n:j]**2).sum()**.5+1e-6));return i,best-n
e1,e2,b1=L("et1-end"),L("et2"),L("et1")
d=len(b1)/R-len(e1)/R      # how much earlier everything stands in et1-end
t1,u1,t2,u2=(float(x) for x in (sys.argv[1:5] or (.955,1.50,.905,1.60)))
i,j=near(e1,t1-d,e1,u1-d);h1=join(e1[:i],e1[j:],12)
i,j=near(e2,t2,e2,u2);h2=join(e2[:i],e2[j:],12)
for v in("basel","raneem"):
    for n,o in(("h1-end",h1),("h2",h2)):open(S+"%s/%s.pcm"%(v,n),"wb").write((np.clip(o,-.98,.98)*32767).astype("<i2").tobytes())
