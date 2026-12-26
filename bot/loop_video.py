import numpy as np, os, subprocess
from PIL import Image
# wide crop (x 60-860 of 1072): his head leans to x=835 before he lies down, feet/hand start at x=106
b=np.load('full.npy',mmap_mode='r')[:,:,60:860]
G=set(i for i in range(35,331) if b[i][0,20].sum()<60)
exec("def key"+open('loop2.py').read().split("def key")[1].split("def box")[0].replace("al[:5]=0","al[:3]=0"))
_k=key
def key(f,g):
    o=_k(f,g).copy()
    if g: o[:,700:,3]=0
    return o
def im(i): return Image.fromarray(key(b[i],i in G),'RGBA').convert('RGBa').resize((227,200),Image.LANCZOS).convert('RGBA')
def save(n,ix,ms,q):
    F=[im(i) for i in ix]; F[0].save(n+'.webp',save_all=True,append_images=F[1:],duration=ms,loop=0,quality=q,method=4,alpha_quality=75); print(n,len(F),os.path.getsize(n+'.webp')); return F
pp=lambda a:a+a[-2:0:-1]
K=save('bot-loop',range(35,331,2),67,55)
save('bot-idle',list(range(6,71,3)),100,60); save('bot-talk',pp(list(range(74,130,3))),100,60); save('bot-wave',pp(list(range(134,163,3))),100,60)
im(35).save('bot.webp',quality=88)
e=0
for f in K:
    a=np.array(f)[...,3]; e=max(e,(a[:,0]>40).sum(),(a[:,-1]>40).sum())
print('pixels on the side edges:',e)
s=Image.new('RGB',(227*7,400))
for n,i in enumerate((143,155,163,167,169,171,173,175,180,215,290,307,318,328)):
    q=im(i); t=Image.new('RGB',(227,200),(70,18,20) if n%2 else (245,245,245)); t.paste(q,(0,0),q); s.paste(t,(n%7*227,n//7*200))
s.save('sheet.png')
