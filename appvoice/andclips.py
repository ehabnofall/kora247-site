"""«وِالجونة»: the second club of a news alert with its joining letter (BOBOS 2 Jan 2027). src/<voice>-and.wav -> m/v/<voice>/and-<club>.pcm, and.pcm = the letter alone (before a big club of the world, and before أبو قير whose real ق is in the old clip)"""
import split,numpy as np
I="pyramids ahly zamalek ittihad ceramica modern-sport enppi zed masry mokawloon nbe smouha ghazl-mahalla wadi-degla canal talaea-elgaish _ montakhab-suez petrol-asyut gouna egypt _ and".split()
for v in ("basel","raneem"):
    a,sr=split.load(f"src/{v}-and.wav");p=split.parts(a,sr,.3);assert len(p)==len(I),(v,len(p))
    for (s,e),i in zip(p,I):
        if i=="_":continue
        x=a[max(0,s-int(.02*sr)):min(len(a),e+int((.02 if i=="and" else .06)*sr))].copy();loud=np.abs(x)>.02;x*=(.13 if i=="and" else .16)/np.sqrt((x[loud]**2).mean());m=np.abs(x).max()
        if m>.97:x=np.tanh(x/m*1.2)/np.tanh(1.2)*.97 if m>1.15 else x*.97/m
        q=int(.01*sr);x[:q]*=np.linspace(0,1,q);q=int(.03*sr);x[-q:]*=np.linspace(1,0,q)
        n="and" if i=="and" else "and-"+i;open(f"/home/claude/kora247-site/m/v/{v}/{n}.pcm","wb").write((x*32767).astype("<i2").tobytes())
