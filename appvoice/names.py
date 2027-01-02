"""python3 names.py : basel-p1 (2 Jan 2027) = 5 app lines + the Ahly players -> /home/claude/voice/names/basel/<id>.pcm; players' ids p-<slug>"""
import split,numpy as np,os
L="red miss stop post off mohamed-el-shenawy hamza-alaa mostafa-shobeir ibrahim-el-asyouti yassin-marei achraf-dari hady-riad yasser-ibrahim karim-el-debes youssef-belammari ahmed-eid tawfik-mohamed amr-el-gazzar karim-fouad mohamed-hany ahmed-nabil-koka taher-mohamed-taher ahmed-reda akram-tawfik marwan-attia omar-el-saey afsha ali-mahmoud emam-ashour kabaka reda-slim soufiane-benjdida mounsef-bakrar hussein-el-shahat achraf-bencharki zizo aktay-abdallah mohamed-raafat mohamed-abdallah omar-moawad mahmoud-salah".split()
o='/home/claude/voice/names/basel/';os.makedirs(o,exist_ok=True);a,sr=split.load('src/basel-p1.wav');p=split.parts(a,sr,.4);assert len(p)==len(L)
for n,((s,e),i) in enumerate(zip(p,L)):
    x=a[max(0,s-int(.02*sr)):min(len(a),e+int(.06*sr))].copy();r=np.sqrt((x[np.abs(x)>.02]**2).mean());x*=.16/r;m=np.abs(x).max()
    if m>.97:x=np.tanh(x/m*1.2)/np.tanh(1.2)*.97 if m>1.15 else x*.97/m
    k=int(.01*sr);x[:k]*=np.linspace(0,1,k);k=int(.04*sr);x[-k:]*=np.linspace(1,0,k)
    open(o+('' if n<5 else 'p-')+i+'.pcm','wb').write((x*32767).astype('<i2').tobytes())
