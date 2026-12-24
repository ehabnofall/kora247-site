"""BOBOS's HD pieces (24 Dec 2026) -> assets/lineup/{pitch,shirt,mask,plate}.webp"""
import cv2,numpy as np
from PIL import Image
O='/home/claude/kora247-site/assets/lineup/'
def neutral(a):   # purple cut-out fringe -> neutral
    b=a[...,:3].astype(np.int16);p=np.minimum(b[...,0],b[...,2])>b[...,1]+10
    b[p]=b[p].min(1)[:,None];a[...,:3]=b.astype('uint8');return a
def save(a,n,q=92):Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA)).save(O+n+'.webp',quality=q,alpha_quality=100,method=6);print(n,a.shape)
p=cv2.imread('pitch_hd.png',-1);print(p.shape);p=neutral(p);ys,xs=np.where(p[...,3]>60);print(xs.min(),xs.max(),ys.min(),ys.max())
save(cv2.resize(p[185:1445,140:1460],None,fx=1.0,fy=1.0),'pitch',88)
s=cv2.imread('shirt_hd.png',-1);print(s.shape,(s[...,3]<20).mean());al=s[...,3]
n,l,st,c=cv2.connectedComponentsWithStats((al<128).astype('uint8'),connectivity=4)
H=np.zeros(al.shape,'uint8')
for i in range(1,n):
    x,y,w,h,ar=st[i]
    if not(x==0 or y==0 or x+w>=al.shape[1] or y+h>=al.shape[0]) and y<1000:H[l==i]=1;print('hole',st[i])
sh=neutral(s[0:1000,240:1360].copy());pl=s[1000:1355,85:1515].copy()
sh=cv2.resize(sh,None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA);m=cv2.resize(cv2.dilate(H[0:1000,240:1360],np.ones((15,15),np.uint8))*255,(sh.shape[1],sh.shape[0]),interpolation=cv2.INTER_AREA)
save(sh,'shirt');save(np.dstack([m*0+255]*3+[m]),'mask');save(cv2.resize(pl,None,fx=.32,fy=.32,interpolation=cv2.INTER_AREA),'plate')
