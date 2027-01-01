"""«انتهى الشوط الإضافي الأول/الثاني» for باسل: «انتها» out of «انتهت المباراة» (end.pcm) + «الشوط الإضافي ...» out of et1/et2 (BOBOS's idea, 1 Jan 2027)"""
import numpy as np
S="/home/claude/kora247-site/m/v/";L=lambda p:np.frombuffer(open(p,'rb').read(),'<i2').astype(float)/32768
e=L("/home/claude/app/src/main/assets/voice/basel/end.pcm")[:int(.348*24000)];n=int(.014*24000)
for i,t in(("et1",.552),("et2",.512)):
    b=L(S+"basel/%s.pcm"%i)[int(t*24000):].copy();a=e.copy();k=np.linspace(0,1,n)
    o=np.concatenate([a[:-n],a[-n:]*np.sqrt(1-k)+b[:n]*np.sqrt(k),b[n:]])
    for v in("basel","raneem"):open(S+"%s/%s-end.pcm"%(v,i),"wb").write((np.clip(o,-.98,.98)*32767).astype("<i2").tobytes())
