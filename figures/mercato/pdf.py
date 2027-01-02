from PIL import Image
import numpy as np
for n,o in(('web','مسودة مين هيروح فين وبكام - الموقع'),('app','مسودة مين هيروح فين وبكام - التطبيق')):
    i=Image.open(f'/home/claude/mercato/{n}.png').convert('RGB');a=np.asarray(i.convert('L')).astype(int);q=(a[:,40:-40].max(1)-a[:,40:-40].min(1))<6;y=0;P=[]
    while y<i.height:
        e=min(i.height,y+2300)
        if e<i.height:
            k=e
            while k>y+1500 and not q[max(0,k-14):k+14].all():k-=1
            e=k if k>y+1500 else e
        P.append(i.crop((0,y,i.width,e)));y=e
    P[0].save(f'/home/claude/{o}.pdf',save_all=True,append_images=P[1:],resolution=144,quality=90);print(n,i.size,len(P))
