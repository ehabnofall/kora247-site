"""the recordings -> one WAV (24 kHz, mono) for every phrase: app/src/main/assets/voice/<raneem|basel>/<id>.pcm, and the same on the site (m/v/)"""
import split,wave,numpy as np,os,shutil,sys
A="intro brand goal cancel lineup half soon start end news vs n0 n1 n2 n3 n4 n5 n6 n7 n8 n9 n10".split()
B="pyramids ahly zamalek ittihad ceramica modern-sport enppi zed masry mokawloon nbe smouha ghazl-mahalla wadi-degla canal talaea-elgaish abuqir montakhab-suez petrol-asyut gouna egypt asc-kara raja fes club-africain hilal-sudan primeiro horoya mc-alger young-africans".split()
FIX="canal mokawloon abuqir".split()
SRC={"basel":[("basel-a",A),("basel-b",B),("basel-c",["_","_"]+FIX+["_","_"])],"raneem":[("raneem-b",B),("raneem-a",A+["_"]*3),("raneem-c",["canal","_","_","_","mokawloon","_","_"]),("raneem-d",["_"]*6+["abuqir","_","_"])]}
out="/home/claude/voice/out"
shutil.rmtree(out,ignore_errors=True)
for v,l in SRC.items():
    os.makedirs(out+"/"+v)
    for f,ids in l:
        a,sr=split.load("src/%s.wav"%f);p=split.parts(a,sr,.4);assert len(p)==len(ids),(f,len(p),len(ids))
        for (s,e),i in zip(p,ids):
            if i=="_":continue
            x=a[max(0,s-int(.02*sr)):min(len(a),e+int(.06*sr))].copy()
            loud=np.abs(x)>.02;r=np.sqrt((x[loud]**2).mean());x*=.16/r;m=np.abs(x).max()
            if m>.97:x=np.tanh(x/m*1.2)/np.tanh(1.2)*.97 if m>1.15 else x*.97/m
            k=int(.01*sr);x[:k]*=np.linspace(0,1,k);k=int(.04*sr);x[-k:]*=np.linspace(1,0,k)
            open("%s/%s/%s.pcm"%(out,v,i),"wb").write((x*32767).astype("<i2").tobytes())
    print(v,len(os.listdir(out+"/"+v)))
