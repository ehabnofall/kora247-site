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
def slice_circles(path, grid):
    """flag-button sheets: crop each circle and mask it round (neighbours can touch)."""
    from PIL import ImageDraw
    im=Image.open(path).convert('RGBA'); a=np.array(im)[...,3]>20
    W,H=im.size; rows,cols=len(grid),len(grid[0]); cw,ch=W/cols,H/rows
    def run(idx):
        best=(idx[0],idx[0]); s=p=idx[0]
        for v in idx[1:]:
            if v!=p+1:
                if p-s>best[1]-best[0]: best=(s,p)
                s=v
            p=v
        return (s,p) if p-s>best[1]-best[0] else best
    for r in range(rows):
        for k in range(cols):
            if not grid[r][k] or grid[r][k].startswith('_'): continue
            x0,x1,y0,y1=int(k*cw),int((k+1)*cw),int(r*ch),int((r+1)*ch)
            sub=a[y0:y1,x0:x1]; cs,rs=sub.sum(0),sub.sum(1)
            bx=run(np.where(cs>cs.max()*0.08)[0]); by=run(np.where(rs>rs.max()*0.08)[0])
            R=min(bx[1]-bx[0],by[1]-by[0])/2+1; mx,my=x0+(bx[0]+bx[1])/2,y0+(by[0]+by[1])/2
            crop=im.crop((int(mx-R),int(my-R),int(mx+R),int(my+R))); m=Image.new('L',crop.size,0)
            ImageDraw.Draw(m).ellipse((0,0,crop.size[0]-1,crop.size[1]-1),fill=255)
            o=np.array(crop); o[...,3]=np.minimum(o[...,3],np.array(m)); Image.fromarray(o).save(f'/home/claude/gen/club_logos/{grid[r][k]}.png')
