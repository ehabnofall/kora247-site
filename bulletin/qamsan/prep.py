from PIL import Image,ImageFilter,ImageChops
import numpy as np
S='/home/claude/kora247-site/assets/players/ahly/'
for n in ['ahmed-nabil-koka','zizo','hussein-el-shahat','omar-el-saey','soufiane-benjdida','ali-mahmoud','marwan-attia','tawfik-mohamed']:
    i=Image.open(S+n+'.webp').convert('RGBA');i=i.resize((i.width*3,i.height*3),Image.LANCZOS);p=Image.new('RGBA',(i.width+50,i.height+50));p.paste(i,(25,25))
    a=p.getchannel('A').filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(2));w=Image.new('RGBA',p.size,(255,255,255,255));w.putalpha(a);Image.alpha_composite(w,p).save(f'p/{n}.png')
i=Image.open('/home/claude/gen/figures/qams/sami-qamsan.png');a=np.asarray(i.getchannel('A')).astype(float);h=len(a);f=np.clip((h-np.arange(h))/170,0,1)[:,None];i.putalpha(Image.fromarray((a*f).astype('uint8')));i.save('p/qamsan.png')
for k in(1,2):Image.open(f'/home/claude/gen/figures/qams/line-{k}.png').convert('RGB').save(f'p/line-{k}.jpg',quality=94)
