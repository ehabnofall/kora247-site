import cv2,numpy as np
a=cv2.imread('tpl.png',-1);al=a[...,3];b=a[...,:3].astype(np.int16);B,G,R=[b[...,i] for i in range(3)]
# ---- holes = transparent parts not outside
n,l,s,c=cv2.connectedComponentsWithStats((al<128).astype('uint8'),connectivity=4)
out=np.zeros(al.shape,bool)
for i in range(1,n):
    x,y,w,h,ar=s[i]
    if x==0 or y==0 or x+w>=1600 or y+h>=1600:out|=l==i
hole=(al<128)&~out
# ---- sprite from the left centre-back shirt group: LCM
x0,y0,x1,y1=378,602,684,930
H=hole[y0:y1,x0:x1].astype('uint8');body=cv2.morphologyEx(H,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8))
# solid silhouette: hole + 24px border, and the plate (blue/black rounded bar)
sil=cv2.dilate(H,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(39,39)))
g=a[y0:y1,x0:x1,:3].copy();gi=g.astype(np.int16)
green=(gi[...,1]>gi[...,2]+18)&(gi[...,1]>gi[...,0]+18)&(gi[...,1]>45)
solid=((sil>0)&~green)
pl=np.zeros_like(H);cv2.rectangle(pl,(17+29,256),(290-29,317),1,-1);cv2.ellipse(pl,(17+30,286),(30,31),0,0,360,1,-1);cv2.ellipse(pl,(290-31,286),(30,31),0,0,360,1,-1)
m=(solid|(pl>0)|(H>0)).astype('uint8');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
nn,ll,ss,_=cv2.connectedComponentsWithStats(m);k=1+np.argmax(ss[1:,4]);m=(ll==k).astype('uint8')
ff=m.copy();cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(ff,cs,-1,1,-1)
soft=cv2.GaussianBlur(ff.astype(np.float32),(0,0),1.0)
# purple fringe -> neutral dark
pu=(np.minimum(gi[...,0],gi[...,2])>gi[...,1]+12)&(pl==0);g[pu]=(g[pu].min(1)[:,None]*np.ones(3)).astype('uint8')
alpha=soft*(1-H.astype(np.float32)*0);ah=a[y0:y1,x0:x1,3].astype(np.float32)/255
fr=np.dstack([g,(np.minimum(soft,np.where(H>0,0,np.maximum(ah,.0)))*255).astype('uint8')]);cv2.imwrite('frame.png',fr)
mk=cv2.dilate(H,np.ones((7,7),np.uint8))*255;cv2.imwrite('mask.png',np.dstack([mk*0+255,mk*0+255,mk*0+255,mk]))
print('sprite',fr.shape)
# ---- clean pitch in flat space
src=np.float32([[325,180],[1277,180],[1714,1535],[-110,1535]]);W,HH=1000,1400;P=60;dst=np.float32([[P,P],[P+W,P],[P+W,P+HH],[P,P+HH]])
M=cv2.getPerspectiveTransform(src,dst);S=(W+2*P,HH+2*P)
white=(b.min(2)>120)&(abs(R-B)<70)
bad=(al<250)|cv2.dilate((white).astype('uint8'),np.ones((9,9),np.uint8)).astype(bool)|cv2.dilate((B>G+10).astype('uint8'),np.ones((15,15),np.uint8)).astype(bool)|cv2.dilate(hole.astype('uint8'),np.ones((55,55),np.uint8)).astype(bool)|(b.max(2)<38)
bad[1440:,600:1000]=True
v=(~bad).astype('uint8')*255
F=cv2.warpPerspective(a[...,:3],M,S,flags=cv2.INTER_AREA);V=cv2.warpPerspective(v,M,S,flags=cv2.INTER_NEAREST)>0
col=np.zeros((S[0],3),np.float32);ST=W/11
dk,lt=np.float32([6,82,10]),np.float32([12,142,52])
for x in range(S[0]):
    u=(x-P)/ST;k=int(np.floor(u));fr_=u-k;t=1. if k%2 else 0.
    e=np.clip(min(fr_,1-fr_)/.03,0,1)*.5+.5;t=t*e+(1-t)*(1-e);col[x]=dk*(1-t)+lt*t
# grass grain taken in screen space from a clean patch, tiled by mirrored random offsets
base=np.repeat(col[None],S[1],0)
Mi=np.linalg.inv(M);scr=cv2.warpPerspective(base,Mi,(1600,1600),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
low=cv2.GaussianBlur(a[...,:3].astype(np.float32)*(~bad)[...,None],(0,0),7)/np.maximum(cv2.GaussianBlur((~bad).astype(np.float32),(0,0),7),1e-3)[...,None]
det=(a[...,:3].astype(np.float32)-low)
good=~cv2.dilate(bad.astype('uint8'),np.ones((5,5),np.uint8)).astype(bool)
fill=np.zeros_like(det);done=good.copy();fill[good]=det[good];rng=np.random.default_rng(3)
for t in range(400):
    if done.all():break
    dx,dy=int(rng.integers(-700,700)),int(rng.integers(-160,160))
    sh=np.roll(det,(dy,dx),(0,1));sg=np.roll(good,(dy,dx),(0,1))
    if dy>0:sg[:dy]=False
    elif dy<0:sg[dy:]=False
    if dx>0:sg[:,:dx]=False
    elif dx<0:sg[:,dx:]=False
    t_=sg&~done;fill[t_]=sh[t_];done|=t_
print('grain left',(~done).mean())
# blend: real picture where good, model elsewhere
mix=cv2.GaussianBlur(cv2.erode(good.astype('uint8'),np.ones((9,9),np.uint8)).astype(np.float32),(0,0),6)[...,None]
yy=np.linspace(0,1,1600)[:,None,None];im=scr*(1.08-.2*yy)+fill
# outer edge of the turf
poly=np.int32([[312,160],[1288,160],[1306,176],[1760,1564],[-160,1564],[294,176]]);am=np.zeros((1600,1600),'uint8');cv2.fillPoly(am,[poly],255,cv2.LINE_AA)
ed=cv2.distanceTransform(am,cv2.DIST_L2,5);im*=np.clip(.45+ed/14,0,1)[...,None]
# lines, redrawn in flat units (68x105 m -> 1000x1400), drawn as thick polylines so far lines are thinner
ov=np.zeros((1600,1600),np.float32);U=W/68;Vv=HH/105
def pr(p):
    q=cv2.perspectiveTransform(np.float32([[[P+p[0]*U,P+p[1]*Vv]]]),Mi)[0,0];return q
def line(pts,wm=.42):
    pts=np.array(pts,float)
    for p,q in zip(pts,pts[1:]):
        d=q-p;L=np.hypot(*d);nrm=np.array([-d[1],d[0]])/L*wm/2;e=d/L*wm/2
        pol=np.array([pr(p+nrm-e),pr(q+nrm+e),pr(q-nrm+e),pr(p-nrm-e)]);t=np.zeros((1600,1600),'uint8');cv2.fillPoly(t,[np.int32(np.round(pol*16))],255,cv2.LINE_AA,4);np.maximum(ov,t/255.,out=ov)
arc=lambda cx,cy,r,a0,a1:[(cx+r*np.cos(t),cy+r*np.sin(t)) for t in np.linspace(np.radians(a0),np.radians(a1),60)]
line([(0,0),(68,0),(68,105),(0,105),(0,0)]);line([(0,52.5),(68,52.5)]);line(arc(34,52.5,9.15,0,360))
for y,sg in((0,1),(105,-1)):
    line([(13.84,y),(13.84,y+sg*16.5),(54.16,y+sg*16.5),(54.16,y)]);line([(24.84,y),(24.84,y+sg*5.5),(43.16,y+sg*5.5),(43.16,y)])
    line(arc(34,y+sg*11,9.15,37 if sg>0 else 217,143 if sg>0 else 323))
for t in range(6):line(arc(34,52.5,.1+t*.1,0,360),.2)
im=im*(1-ov[...,None]*.95)+np.array([250,252,250.])*ov[...,None]*.95
o=np.dstack([np.clip(im,0,255).astype('uint8'),am]);
# goal of the original, its net and frame
gx0,gy0,gx1,gy1=608,1464,992,1600
G0=a[gy0:gy1,gx0:gx1];ga=G0[...,3:].astype(np.float32)/255;reg=o[gy0:gy1,gx0:gx1].astype(np.float32);na=np.maximum(reg[...,3:],G0[...,3:].astype(np.float32))
o[gy0:gy1,gx0:gx1]=np.dstack([G0[...,:3]*ga+reg[...,:3]*(1-ga),na]).astype('uint8');cv2.imwrite('pitch.png',o)
