import cv2,numpy as np,json,sys,os
SRC,TEAM,NAMES=sys.argv[1],sys.argv[2],json.load(open(sys.argv[3]))
_I=cv2.imread(SRC,cv2.IMREAD_UNCHANGED);assert _I.shape[2]==4;AL=_I[...,3];im=_I[...,:3];h,w=im.shape[:2]
cols=(AL>200).astype(np.uint8)
_,_,s0,_=cv2.connectedComponentsWithStats(cols)
b=[tuple(int(v) for v in x[:4]) for x in s0[1:] if 440<x[2]<500 and 70<x[3]<110]
rows={}
for x in b: rows.setdefault(round(x[1]/200),[]).append(x)
R=[sorted(v,key=lambda x:-x[0]) for k,v in sorted(rows.items())]
print([len(x) for x in R],[len(x) for x in NAMES])
os.makedirs(TEAM,exist_ok=True)
prev=0
for row,nm in zip(R,NAMES):
    top=row[0][1]
    for (x,y,ww,hh),n in zip(row,nm):
        # full plate = 486 px; the red part ends at its left edge
        cx=x+241;x0,x1=max(0,cx-262),min(w,cx+262);y0=max(prev,y-560);c=im[y0:y-6,x0:x1].copy()
        al=cv2.imread(SRC,-1)[y0:y-6,x0:x1,3] if 0 else AL[y0:y-6,x0:x1]
        a=al/255.;k,l2,st,_=cv2.connectedComponentsWithStats((a>.1).astype(np.uint8));big=1+st[1:,4].argmax();a=np.where(l2==big,a,0)
        o=np.dstack([c,a*255]).astype(np.uint8);ys,xs=np.where(a>.1);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]
        cv2.imwrite(f'{TEAM}/{n}.png',o);print(n,o.shape[:2],end=' ')
    prev=top+100
