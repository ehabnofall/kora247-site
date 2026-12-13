import sys, numpy as np
from PIL import Image
def slice_grid(path, names):
    im=Image.open(path).convert('RGBA'); W,H=im.size; a=np.array(im)[...,3]
    rows,cols=len(names),len(names[0]); cw,ch=W/cols,H/rows
    for r in range(rows):
        for c in range(cols):
            x0,y0,x1,y1=int(c*cw),int(r*ch),int((c+1)*cw),int((r+1)*ch)
            ys,xs=np.where(a[y0:y1,x0:x1]>20)
            cell=im.crop((x0+xs.min(),y0+ys.min(),x0+xs.max()+1,y0+ys.max()+1)); cell.thumbnail((600,600)); cell.save(f'/home/claude/gen/club_logos/{names[r][c]}.png')
def add_map(block):
    p='/home/claude/gen/clubs.py'; s=open(p,encoding='utf-8').read(); s=s.replace("\n}", "\n"+block+"\n}", 1); open(p,'w',encoding='utf-8').write(s)
