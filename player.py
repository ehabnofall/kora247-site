from PIL import Image, ImageDraw, ImageFilter
import math, sys
S=2  # supersample
W,H=300,360
def cap(d,p,q,w1,w2,fill):
    (x1,y1),(x2,y2)=p,q
    ang=math.atan2(y2-y1,x2-x1); nx,ny=-math.sin(ang),math.cos(ang)
    pts=[(x1+nx*w1/2,y1+ny*w1/2),(x2+nx*w2/2,y2+ny*w2/2),(x2-nx*w2/2,y2-ny*w2/2),(x1-nx*w1/2,y1-ny*w1/2)]
    d.polygon([(x*S,y*S) for x,y in pts],fill=fill)
    for (x,y),w in (((x1,y1),w1),((x2,y2),w2)):
        d.ellipse(((x-w/2)*S,(y-w/2)*S,(x+w/2)*S,(y+w/2)*S),fill=fill)
def pose(P):
    m=Image.new('L',(W*S,H*S),0); d=ImageDraw.Draw(m)
    f=255
    # far arm & far leg first (same silhouette anyway)
    cap(d,P['sh'],P['fe'],15,12,f); cap(d,P['fe'],P['fh'],12,9,f)
    # legs
    for k in ('L','R'):
        cap(d,P['hip'],P['k'+k],30,21,f); cap(d,P['k'+k],P['a'+k],20,12,f); cap(d,P['a'+k],P['t'+k],13,9,f)
    # torso
    hx,hy=P['hip']; nx,ny=P['neck']
    cap(d,(hx,hy),(nx,ny+8),38,50,f)
    cap(d,P['neck'],P['head'],14,14,f)
    hx,hy=P['head']; r=21
    d.ellipse(((hx-r)*S,(hy-r)*S,(hx+r)*S,(hy+r)*S),fill=f)
    cap(d,P['sh2'],P['ne'],15,12,f); cap(d,P['ne'],P['nh'],12,9,f)
    m=m.resize((W,H),Image.LANCZOS)
    # build image: rim light red offset, body dark gradient
    body=Image.new('RGBA',(W,H))
    g=Image.linear_gradient('L').resize((W,H))
    dark=Image.merge('RGBA',[g.point(lambda v:18+v*0.05)]*3+[m])
    rim=Image.new('RGBA',(W,H),(255,40,40,0)); rim.putalpha(m)
    out=Image.new('RGBA',(W,H),(0,0,0,0))
    glow=Image.new('RGBA',(W,H),(255,30,30,0)); glow.putalpha(m.filter(ImageFilter.GaussianBlur(6)).point(lambda v:int(v*.55)))
    out=Image.alpha_composite(out,glow)
    rr=Image.new('RGBA',(W,H),(0,0,0,0)); rr.paste(rim,(-3,-2),rim); out=Image.alpha_composite(out,rr)
    out=Image.alpha_composite(out,dark)
    return out
base=dict(hip=(140,195),neck=(150,100),head=(158,70),sh=(152,108),sh2=(146,108),
 kL=(138,265),aL=(130,330),tL=(155,338))
frames={
'A':dict(kR=(108,252),aR=(62,228),tR=(48,210),fe=(186,140),fh=(212,168),ne=(112,136),nh=(88,165)),
'B':dict(kR=(160,258),aR=(150,322),tR=(172,330),fe=(184,128),fh=(208,140),ne=(110,128),nh=(84,138),neck=(145,100),head=(150,70)),
'C':dict(kR=(196,240),aR=(246,262),tR=(270,260),fe=(186,118),fh=(218,104),ne=(102,120),nh=(72,110),neck=(134,100),head=(126,70),hip=(140,198)),
'D':dict(kR=(198,206),aR=(248,166),tR=(266,148),fe=(184,114),fh=(214,96),ne=(100,118),nh=(70,102),neck=(128,102),head=(118,74),hip=(140,200),kL=(136,268),aL=(132,330),tL=(152,336)),
}
strip=Image.new('RGBA',(W*4,H),(255,255,255,255))
for i,(k,v) in enumerate(frames.items()):
    P=dict(base); P.update(v)
    if k in('C','D'): P['sh']=(P['neck'][0]+2,P['neck'][1]+8); P['sh2']=(P['neck'][0]-4,P['neck'][1]+8)
    im=pose(P); im.save(f'p{k}.png'); strip.alpha_composite(im,(i*W,0))
strip.save('strip.png')
