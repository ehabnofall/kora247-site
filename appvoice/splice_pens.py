"""«بدء ركلات الترجيح» with the Egyptian G (BOBOS 1 Jan 17:18 UK: «ده بيقول ترچيح دي مش مصري»): the G of «طلائع الجيش» in place of the soft J"""
import numpy as np
S="/home/claude/kora247-site/m/v/";L=lambda p:np.frombuffer(open(p,'rb').read(),'<i2').astype(float)/32768
import os
src="src/basel-pens-j.pcm"
if not os.path.exists(src):open(src,'wb').write(open(S+"basel/pens.pcm",'rb').read())
p=L(src);g=L("/home/claude/app/src/main/assets/voice/basel/talaea-elgaish.pcm");R=24000
def join(a,b,ms):
    n=int(ms*R/1000);k=np.linspace(0,1,n);return np.concatenate([a[:-n],a[-n:]*np.sqrt(1-k)+b[:n]*np.sqrt(k),b[n:]])
G=g[int(.487*R):int(.556*R)].copy();t=np.arange(len(G))/R;G*=np.interp(t,[0,.035,.045,.069],[1.0,1.3,2.0,2.4])
o=join(join(p[:int(1.285*R)],G,8),p[int(1.362*R):],10)
for v in("basel","raneem"):open(S+v+"/pens.pcm","wb").write((np.clip(o,-.98,.98)*32767).astype("<i2").tobytes())
