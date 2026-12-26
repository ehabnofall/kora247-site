import numpy as np
from PIL import Image
a=np.load('a.npy',mmap_mode='r')
gen=[i for i in range(35,331) if a[i][0,20].sum()<60]; print('generated',gen[0],gen[-1],len(gen))
# box of the robot, to see if he jumps at the joins
def key(f,g):
    f=f.astype(np.float32); bg=np.median(f[12:40,2:40].reshape(-1,3),0)
    k=f[...,2]-np.maximum(f[...,0],f[...,1]); K=bg[2]-max(bg[0],bg[1])
    al=1-np.clip((k-.22*K)/(.62*K),0,1)
    c=(f-(1-al[...,None])*bg)/np.maximum(al[...,None],.05)
    c[...,2]=np.minimum(c[...,2],np.maximum(c[...,0],c[...,1])+25)
    if g:
        d=np.clip((c[...,0]-np.maximum(c[...,1],c[...,2]))/185,0,1); c[...,0]-=10*d; c[...,1]-=12*d; c[...,2]+=1*d
        al[:5]=0; al[-4:]=np.where(True,al[-5],0)
    al[al<.06]=0
    return np.dstack([np.clip(c,0,255),al*255]).astype(np.uint8)
def box(i):
    q=key(a[i],i in G)[...,3]>128; y=np.where(q.sum(1)>8)[0]; x=np.where(q.sum(0)>8)[0]; return x[0],x[-1],y[0],y[-1]
G=set(gen)
for i in [gen[0]-6,gen[0]-3,gen[0]-1,gen[0],gen[0]+3,gen[0]+6,gen[-1]-6,gen[-1]-3,gen[-1],gen[-1]+1,gen[-1]+4,35,330]: print(i,box(i))
for step,q in ((2,55),(3,60)):
    F=[Image.fromarray(key(a[i],i in G),'RGBA').convert('RGBa').resize((196,200),Image.LANCZOS).convert('RGBA') for i in range(35,331,step)]
    import os
    F[0].save(f'bot-loop{step}.webp',save_all=True,append_images=F[1:],duration=round(1000*step/30),loop=0,quality=q,method=4,alpha_quality=75); print(step,len(F),os.path.getsize(f'bot-loop{step}.webp'))
    if step==2: K=F
idx=[(i-35)//2 for i in (gen[0]-4,gen[0]-2,gen[0],gen[0]+4,gen[0]+16,gen[0]+26,gen[0]+36,gen[0]+44,gen[-1]-4,gen[-1],gen[-1]+2,329)]
s=Image.new('RGB',(196*6,400))
for n,i in enumerate(idx):
    b=Image.new('RGB',(196,200),(70,18,20) if n%2 else (245,245,245)); b.paste(K[i],(0,0),K[i]); s.paste(b,(n%6*196,n//6*200))
s.save('sheet.png')
