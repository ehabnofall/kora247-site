import subprocess,numpy as np,sys
from PIL import Image
V=sys.argv[1]
W,H=690,704
p=subprocess.run(['ffmpeg','-v','error','-i',V,'-an','-vf','crop=690:704:80:0,fps=10','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
a=np.frombuffer(p,np.uint8).reshape(-1,H,W,3); print(len(a),a[0,5,5],a[90,5,5],a[80,300,640])
F=[]
for f in a:
    f=f.astype(np.float32); bg=np.median(f[2:12,2:60].reshape(-1,3),0)
    k=f[...,2]-np.maximum(f[...,0],f[...,1]); K=bg[2]-max(bg[0],bg[1])
    al=1-np.clip((k-.22*K)/(.62*K),0,1)
    c=(f-(1-al[...,None])*bg)/np.maximum(al[...,None],.05)
    c[...,2]=np.minimum(c[...,2],np.maximum(c[...,0],c[...,1])+25)
    al[al<.06]=0
    im=Image.fromarray(np.dstack([np.clip(c,0,255),al*255]).astype(np.uint8),'RGBA')
    # premultiplied resize
    F.append(im.convert('RGBa').resize((196,200),Image.LANCZOS).convert('RGBA'))
def save(n,s,e,pp=False,once=False,dur=100):
    fr=F[round(s*10):round(e*10)]
    if pp: fr=fr+fr[-2:0:-1]
    fr[0].save(n+'.webp',save_all=True,append_images=fr[1:],duration=dur,loop=1 if once else 0,quality=62,method=4,alpha_quality=80)
save('bot-idle',.2,2.35); save('bot-talk',2.45,4.3,True); save('bot-wave',4.45,5.45,True); save('bot-sleep',6.2,9.95)
F[3].save('bot.webp',quality=88)
s=Image.new('RGB',(196*6,400),(255,255,255))
for i,t in enumerate([.2,1.2,3,5,5.4,5.5,6.3,7,8,9,9.6,9.9]):
    q=F[min(int(t*10),len(F)-1)]; b=Image.new('RGB',q.size,(255,255,255) if i%2 else (20,20,22)); b.paste(q,(0,0),q); s.paste(b,((i%6)*196,i//6*200))
s.save('sheet.png')
