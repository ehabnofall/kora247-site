import numpy as np
from PIL import Image
phi=(1+5**.5)/2
V=[]
for a in (-1,1):
    for b in (-phi,phi):
        V+= [(0,a,b),(a,b,0),(b,0,a)]
V=np.array(V,float); V/=np.linalg.norm(V,axis=1)[:,None]
# icosahedron faces = triples of mutually adjacent vertices
ang=np.arccos(np.clip(V@V.T,-1,1)); adj=np.abs(ang-ang[ang>1e-6].min())<1e-3
F=[]
for i in range(12):
    for j in range(i+1,12):
        for k in range(j+1,12):
            if adj[i,j] and adj[j,k] and adj[i,k]: F.append(V[i]+V[j]+V[k])
F=np.array(F); F/=np.linalg.norm(F,axis=1)[:,None]
N=np.vstack([V,F]); D=np.array([2.32744]*12+[2.26728]*20); ISP=np.array([1]*12+[0]*20)
# slight tilt so a pentagon faces the viewer nicely
def rx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
base=ry(0.32)
S=96*3  # supersample
yy,xx=np.mgrid[0:S,0:S]; x=(xx+.5)/S*2-1; y=1-(yy+.5)/S*2
r2=x*x+y*y; inside=r2<=1; z=np.sqrt(np.clip(1-r2,0,1))
P=np.stack([x,y,z],-1)
L=np.array([-.45,.6,.66]); L/=np.linalg.norm(L)
lam=np.clip(P@L,0,1); spec=np.clip(P@(L+np.array([0,0,1]))/np.linalg.norm(L+np.array([0,0,1])),0,1)**40
frames=[]; NF=24
for k in range(NF+1):
    a=-2*np.pi*(k%NF)/NF  # front surface moves up
    R=rx(a)@base
    Q=P@R  # inverse rotation: world -> ball coords (R orthonormal, P@R = R^T p)
    sc=(Q@N.T)/D
    srt=np.sort(sc,axis=-1); best=np.argmax(sc,-1); gap=srt[...,-1]-srt[...,-2]
    isp=ISP[best]==1
    col=np.where(isp[...,None],np.array([28,28,32.]),np.array([236,236,240.]))
    seam=gap<0.012
    col=np.where(seam[...,None],np.array([70,70,78.]),col)
    shade=0.35+0.75*lam
    col=col*shade[...,None]+255*0.55*spec[...,None]
    # red rim light to match brand
    rim=np.clip(1-z,0,1)**3
    col=col*(1-0.5*rim[...,None])+np.array([200,20,20.])*0.5*rim[...,None]
    col=np.clip(col,0,255)
    alpha=np.where(inside,255,0)
    img=np.dstack([col,alpha]).astype(np.uint8)
    im=Image.fromarray(img,'RGBA').resize((96,96),Image.LANCZOS)
    frames.append(im)
strip=Image.new('RGBA',(96*(NF+1),96))
for i,f in enumerate(frames): strip.paste(f,(96*i,0))
strip.save('/home/claude/kora247-site/assets/ball-roll.png',optimize=True)
frames[0].resize((200,200)).save('/tmp/f0.png'); frames[3].resize((200,200)).save('/tmp/f3.png')
print(strip.size)
