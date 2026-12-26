import cv2,numpy as np,glob,os
from scipy.ndimage import distance_transform_edt as D
for t in ("ahly","zamalek","pyramids"):
    for f in glob.glob(t+"/*.png"):
        p=cv2.imread(f,-1);a=p[...,3]
        A=cv2.copyMakeBorder(a,6,6,6,6,cv2.BORDER_CONSTANT);P=cv2.copyMakeBorder(p[...,:3],6,6,6,6,cv2.BORDER_REPLICATE)
        inner=cv2.erode((A>245).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))>0
        i=D(~inner,return_distances=False,return_indices=True)
        c=P[i[0],i[1]]                                  # edge colours come from inside the head
        c=np.where(inner[...,None],P,cv2.GaussianBlur(c,(3,3),0))
        e=cv2.GaussianBlur(cv2.erode(A,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))),(3,3),0)
        cv2.imwrite(f"/home/claude/kora247-site/assets/players/{t}/{os.path.basename(f)[:-4]}.webp",np.dstack([c,e])[6:-6,6:-6],[cv2.IMWRITE_WEBP_QUALITY,92])
