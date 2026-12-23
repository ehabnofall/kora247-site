from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np, subprocess,time,sys
from scipy import ndimage
im=Image.open('/mnt/user-data/uploads/e2cf774a-image.png');print(im.mode,im.size)
im=im.convert('RGBA');a=np.array(im);r=a[:,:,:3].astype(int);sat=r.max(2)-r.min(2)
print('alpha',a[...,3].min(),a[...,3].max())
m=(sat>60)&(a[...,3]>40);ys,xs=np.where(m);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();print(x0,x1,y0,y1)
c=im.crop((x0,y0,x1+1,y1+1));w,h=c.size
from PIL import ImageDraw,ImageChops
k=Image.new('L',(w*3,h*3),0);ImageDraw.Draw(k).rounded_rectangle((4,4,w*3-5,h*3-5),radius=h*3//2-4,fill=255);k=k.resize((w,h),Image.LANCZOS)
c.putalpha(ImageChops.darker(k,c.getchannel('A')));c.save('btn.png');print(c.size)
Image.open('/mnt/user-data/uploads/98803924-image.png').convert('RGB').resize((400,400),Image.LANCZOS).save('logo-round.png')
s=subprocess.Popen(['python3','-m','http.server','8124'],cwd='/home/claude/kora247-site',stdout=-3,stderr=-3);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':658},device_scale_factor=3,is_mobile=True,has_touch=True)
  g.goto('http://127.0.0.1:8124/index.html',wait_until='domcontentloaded');g.wait_for_timeout(4000)
  po=open('poster.jpg','rb').read();import base64
  print(g.evaluate("""u=>{for(const i of ['k247-wa','k247-refresh']){const e=document.getElementById(i);if(e)e.style.display='none'}
   const v=[...document.querySelectorAll('video')].map(v=>{v.poster=u;return v.outerHTML.slice(0,200)});return v}""",'data:image/jpeg;base64,'+base64.b64encode(po).decode()))
  g.wait_for_timeout(1000)
  g.screenshot(path='site.jpg',type='jpeg',quality=92,clip={'x':0,'y':0,'width':390,'height':2300},full_page=True)
finally: s.kill()
