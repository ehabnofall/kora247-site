import shutil,os
from playwright.sync_api import sync_playwright
from PIL import Image
F='/home/claude/kora247-site/assets/fonts/';G='/home/claude/gen/';A='/home/claude/app/src/main/res/'
bg=[os.path.join(d,f) for d,_,fs in os.walk(A) for f in fs if f in('ic_bg.png','ic_fg.png')]
print(bg)
CSS='''<style>'''+''.join("@font-face{font-family:C;font-weight:%s;src:url(file://%scairo-%s-%s-normal.woff2);unicode-range:%s}"%(w,F,k,w,r) for w in(700,900) for k,r in(('arabic','U+0600-06FF,U+FE70-FEFF'),('latin','U+0000-00FF')))+'''
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;font-family:C;color:#fff;direction:rtl;text-align:center;position:relative;
background:radial-gradient(900px 620px at 50% 0,#c4101c 0,rgba(150,10,20,.55) 45%,transparent 100%),linear-gradient(#26060a,#0b0b0e 60%)}
.v{position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.028) 0 calc(100%/9),transparent calc(100%/9) calc(200%/9))}
h1{position:relative;font-weight:900;font-size:86px;line-height:1.25;padding:66px 40px 0;text-shadow:0 5px 22px rgba(0,0,0,.5)}
p{position:relative;font-weight:700;font-size:44px;line-height:1.4;padding-top:10px;color:#ffe3e4}
.ph{position:absolute;left:50%;transform:translateX(-50%);top:352px;width:760px;height:1524px;background:#0a0a0c;border-radius:86px;padding:22px;box-shadow:0 0 0 3px #55575f,0 0 0 9px #17181c,0 40px 90px rgba(0,0,0,.65)}
.sc{width:716px;height:1480px;border-radius:66px;overflow:hidden;position:relative;background:#000}
.sc>img.f{width:716px;display:block;position:absolute;top:0;left:0}
.wall{position:absolute;inset:0;background:radial-gradient(520px 520px at 50% 105%,#a30d18,transparent),radial-gradient(520px 520px at 50% -10%,#1f3f8f,transparent),#0a0b12}
</style>'''
def P(h,p,b,x=''):return CSS+f'<body><div class="v"></div><h1>{h}</h1><p>{p}</p><div class="ph"><div class="sc">{b}</div></div>{x}</body>'
I=lambda n:f'<img class="f" src="file:///tmp/ps/r/{n}.png">'
lock='<div class="wall"></div><div style="position:absolute;top:330px;left:0;right:0;font:900 180px C;line-height:1;direction:ltr">9:23</div><div style="position:absolute;top:535px;left:0;right:0;font:700 40px C;opacity:.85">الاثنين 28 ديسمبر</div><img src="file:///tmp/ps/r/card.png" style="position:absolute;top:680px;left:18px;width:680px">'
wid='<div class="wall"></div><img src="file:///tmp/ps/r/widget.png" style="position:absolute;top:250px;left:18px;width:680px"><img src="file:///tmp/ps/o/icon.png" style="position:absolute;top:1060px;left:278px;width:160px;border-radius:38px;box-shadow:0 8px 30px rgba(0,0,0,.6)"><div style="position:absolute;top:1236px;left:0;right:0;font:700 34px C">كورة 247</div>'
looks=['white','blue','red','green','dark']
minis='<h1>خمسة أشكال</h1><p>كل واحد يختار اللي يعجبه</p>'+''.join('<div style="position:absolute;top:%dpx;left:%dpx;width:%dpx;height:%dpx;z-index:%d;background:#0a0a0c;border-radius:46px;padding:12px;box-shadow:0 0 0 3px #55575f,0 24px 60px rgba(0,0,0,.7)"><div style="width:100%%;height:100%%;overflow:hidden;border-radius:35px"><img src="file:///tmp/ps/r/look_%s.png" style="width:100%%"></div></div>'%(t,l,w,int(w*2.03),z,n) for n,w,l,t,z in[('dark',440,60,390,1),('white',440,580,390,1),('green',440,60,1010-40+20,2),('blue',440,580,990,2),('red',480,300,640,3)])
S={'1-team':P('فريقك في جيبك','الماتش الجاي وآخر نتيجة والترتيب',I('team')),'2-match':P('عيش الماتش بالدقيقة','الأهداف والتشكيل والأرقام',I('matchb')),
'3-lock':P('الجول يوصلك في لحظتها','حتى والموبايل مقفول',lock),'4-alerts':P('أكتر من فريق؟ عادي','واختار تنبيهات كل فريق لوحده',I('alerts')),
'5-widget':P('المباريات على شاشتك','من غير ما تفتح التطبيق',wid),'6-voice':P('تنبيه بصوت عربي','رنيم أو باسل، الاختيار ليك',I('alerts2')),
'7-looks':CSS+f'<body><div class="v"></div>{minis}</body>','8-table':P('جداول الدوريات','المصري والإنجليزي وغيرهم',I('table'))}
fg='''<body style="width:1024px;height:500px;background:radial-gradient(700px 420px at 50% 40%,#c4101c,rgba(120,8,16,.6) 55%,transparent),#12060a"><div class="v"></div><img src="file:///home/claude/gen/logo-tight.png" style="position:absolute;width:620px;left:202px;top:52px"><div style="position:absolute;left:0;right:0;top:322px;font:900 54px C">كورتك كلها في مكان واحد</div><div style="position:absolute;left:0;right:0;top:408px;font:700 30px C;color:#ffe3e4">نتائج مباشرة • أخبار • جداول • تنبيهات</div></body>'''
os.makedirs('o',exist_ok=True)
a=Image.open(G+'icon-ground.png').convert('RGB').resize((1024,1024));l=Image.open(G+'logo-tight.png').convert('RGBA');W=860;l=l.resize((W,round(W*l.height/l.width)),Image.LANCZOS);a.paste(l,((1024-W)//2,(1024-l.height)//2),l);a.resize((512,512),Image.LANCZOS).save('/tmp/ps/o/icon.png')
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    for k,h in list(S.items())+[('feature',CSS+fg)]:
        if k=='feature':g.set_viewport_size({'width':1024,'height':500})
        open('/tmp/ps/x.html','w').write('<!doctype html><meta charset=utf-8>'+h);g.goto('file:///tmp/ps/x.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300)
        print(k,g.evaluate("[...document.images].filter(i=>!i.naturalWidth).length"));g.screenshot(path=f'/tmp/ps/o/{k}.png');im=Image.open(f'/tmp/ps/o/{k}.png').convert('RGB');im.save(f'/tmp/ps/o/{k}.png')
f=sorted(x for x in os.listdir('o') if x[0].isdigit());T=Image.new('RGB',(4*560,2*987),'#fff')
for i,x in enumerate(f):T.paste(Image.open('o/'+x).resize((548,974),Image.LANCZOS),((i%4)*560+6,(i//4)*987+6))
T.save('/tmp/ps/s.jpg',quality=90);T=Image.new('RGB',(1560,512),'#888');T.paste(Image.open('o/feature.png'),(0,0));T.paste(Image.open('o/icon.png'),(1040,0));T.save('/tmp/ps/s2.jpg')
