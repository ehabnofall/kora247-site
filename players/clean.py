import cv2,numpy as np,glob,os
from scipy.ndimage import distance_transform_edt as D
BIG={'kabaka','mohamed-hany','mostafa-shobeir','adam-kaied','amr-nasser','mohamed-awad','ahmed-sherif','ahmed-abdelkader','ahmed-fawzi','mostafa-zico'}   # curls reach the ears
SKIP={'amr-el-gazzar','mohamed-el-gabbas','chico-banza','afsha'}   # shaved or no hair at the edge
def hair(P,A,n):
    if n in SKIP: return P
    lim=1.2 if n in ('kabaka','ahmed-fawzi') else .88 if n in ('mostafa-zico','kabaka','ahmed-fawzi','mohamed-hany') else .60 if n in BIG else .46 if n in ('emam-ashour','mohamed-abdallah','ahmed-tawfik') else .30
    '''white background that showed through the curls -> hair colour. Only neutral light pixels near the edge of the upper head.'''
    H=A.shape[0];Q=P.astype(np.float32);L=Q.mean(2);sat=Q.max(2)-Q.min(2)
    d=cv2.distanceTransform((A>128).astype(np.uint8),cv2.DIST_L2,5);yy=np.arange(H)[:,None]
    band=(d<=34)&(A>8)&(yy<H*lim)
    ref=(d>3)&(yy<H*max(.45,lim))&(A>200)
    dark=np.where(ref&(L<np.percentile(L[ref&(d<60)],35)),1,0).astype(np.float32)       # hair = the darker part; its local mean colour
    k=(61,61);w=cv2.GaussianBlur(dark,k,18)+1e-4
    loc=np.dstack([cv2.GaussianBlur(Q[...,i]*dark,k,18)/w for i in range(3)]);ll=loc.mean(2)
    t=np.clip((L-ll-20)/26,0,1)*np.clip((44-sat)/16,0,1)*np.clip((34-d)/10,0,1)*band*(w>.03)
    if lim>.8:   # below the ears only the outer curls, never the cheeks
        xx=np.arange(A.shape[1])[None];x=np.where(A.max(0)>8)[0];W=x[-1]-x[0];t*=((yy<H*.45)|(xx<x[0]+W*(.25 if n=='kabaka' else .13))|(xx>x[-1]-W*(.25 if n=='kabaka' else .13)))
    t*=np.clip((H*lim-yy)/(H*.10),0,1)
    t=cv2.GaussianBlur(t.astype(np.float32),(3,3),0)[...,None]
    tex=loc+(Q-loc)*.10
    return np.clip(Q*(1-t)+tex*t,0,255).astype(np.uint8)
for t in ("ahly","zamalek","pyramids"):
    for f in glob.glob(t+"/*.png"):
        p=cv2.imread(f,-1);a=p[...,3]
        A=cv2.copyMakeBorder(a,6,6,6,6,cv2.BORDER_CONSTANT);P=cv2.copyMakeBorder(p[...,:3],6,6,6,6,cv2.BORDER_REPLICATE)
        P=hair(P,A,os.path.basename(f)[:-4])
        inner=cv2.erode((A>245).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))>0
        i=D(~inner,return_distances=False,return_indices=True)
        c=P[i[0],i[1]]                                  # edge colours come from inside the head
        c=np.where(inner[...,None],P,cv2.GaussianBlur(c,(3,3),0))
        e=cv2.GaussianBlur(cv2.erode(A,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))),(3,3),0)
        cv2.imwrite(f"/home/claude/kora247-site/assets/players/{t}/{os.path.basename(f)[:-4]}.webp",np.dstack([c,e])[6:-6,6:-6],[cv2.IMWRITE_WEBP_QUALITY,92])
