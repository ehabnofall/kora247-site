import numpy as np, os, subprocess
from PIL import Image
# wide crop (x 60-860 of 1072): his head leans to x=835 before he lies down, feet/hand start at x=106
b=np.load('full.npy',mmap_mode='r')[:,:,60:860]
G=set(i for i in range(35,331) if b[i][0,20].sum()<60)
exec("def key"+open('loop2.py').read().split("def key")[1].split("def box")[0].replace("al[:5]=0","al[:3]=0"))
_k=key
def key(f,g):
    o=_k(f,g).copy()
    if g: o[:,700:,3]=0; o[:,:14,3]=0
    return o
def im(i): return Image.fromarray(key(b[i],i in G),'RGBA').convert('RGBa').resize((227,200),Image.LANCZOS).convert('RGBA')
def save(n,ix,ms,q):
    F=[im(i) for i in ix]; F[0].save(n+'.webp',save_all=True,append_images=F[1:],duration=ms,loop=0,quality=q,method=4,alpha_quality=75); print(n,len(F),os.path.getsize(n+'.webp')); return F
pp=lambda a:a+a[-2:0:-1]

# the "Ask me" bubble is part of the picture, so it always follows the movement: there while he stands, gone while he lies down (BOBOS 26 Dec)
TOP=54
def show(i): return min(1,max(0,(163-i)/6)) if i<250 else min(1,max(0,(i-318)/8))
def withb(i,n):
    c=Image.new('RGBA',(227,200+TOP),(0,0,0,0)); c.alpha_composite(im(i),(0,TOP)); a=show(i)
    if a:
        q=Image.open(f'bub-{n}.png').convert('RGBA'); q.putalpha(q.getchannel('A').point(lambda v:int(v*a)))
        dy=round(3*np.sin((i-35)/296*2*np.pi*5)); c.alpha_composite(q,(122-q.width//2+(6 if 138<i<164 else 0),max(0,TOP-q.height+12+dy)))
    return c
for n in ('ar','en'):
    F=[withb(i,n) for i in range(35,331,2)]
    F[0].save(f'bot-{n}.webp',save_all=True,append_images=F[1:],duration=67,loop=0,quality=55,method=4,alpha_quality=75); F[0].save(f'bot-{n}-still.webp',quality=88)
    print(n,os.path.getsize(f'bot-{n}.webp'))
    if n=='ar': K=F
s=Image.new('RGB',(227*7,508))
for n,i in enumerate((35,95,137,145,157,161,165,175,215,307,319,323,327,329)):
    q=K[(i-35)//2]; t=Image.new('RGB',(227,254),(70,18,20)); t.paste(q,(0,0),q); s.paste(t,(n%7*227,n//7*254))
s.save('sheet.png')
