import os
from playwright.sync_api import sync_playwright
from PIL import Image
s=open('/tmp/ps/mk.py').read();CSSF=s[s.index("CSS='''<style>'''"):s.index("'''\n*{box-sizing")]
F='/home/claude/kora247-site/assets/fonts/'
exec(CSSF.replace("CSS=","FF=",1).rstrip('+')+("" if CSSF.rstrip().endswith(")") else "''"),globals()) if False else None
FF='<style>'+''.join("@font-face{font-family:C;font-weight:%s;src:url(file://%scairo-%s-%s-normal.woff2);unicode-range:%s}"%(w,F,k,w,r) for w in(700,900) for k,r in(('arabic','U+0600-06FF,U+FE70-FEFF'),('latin','U+0000-00FF')))
CSS=FF+'''
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;overflow:hidden;font-family:C;color:#fff;direction:rtl;text-align:center;position:relative;background:radial-gradient(900px 560px at 50% 0,#c4101c,rgba(150,10,20,.55) 45%,transparent),linear-gradient(#26060a,#0b0b0e 62%)}
.v{position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.028) 0 calc(100%/9),transparent calc(100%/9) calc(200%/9))}
h1{position:relative;font-weight:900;font-size:82px;line-height:1.2;padding:44px 30px 0;text-shadow:0 5px 22px rgba(0,0,0,.5)}p{position:relative;font-weight:700;font-size:42px;line-height:1.35;padding:8px 40px 0;color:#ffe3e4}
.ph{position:absolute;background:#0a0a0c;border-radius:70px;padding:16px;box-shadow:0 0 0 3px #55575f,0 0 0 8px #17181c,0 34px 80px rgba(0,0,0,.65)}.ph>div{width:100%;height:100%;overflow:hidden;border-radius:55px;position:relative;background:#000}.ph img{width:100%;display:block}
.ft{position:absolute;left:0;right:0;bottom:0;height:96px;background:rgba(8,8,10,.94);font:900 38px/92px C;border-top:4px solid #d0121b;z-index:9}
.sk{position:absolute;left:70px;width:940px;height:308px;overflow:hidden;border-radius:44px;box-shadow:0 0 0 4px rgba(255,255,255,.85),0 20px 50px rgba(0,0,0,.6)}.sk img{width:940px;display:block}
</style>'''
R=lambda n:'file:///tmp/fb/r/%s.png'%n
P=lambda n,l,t,w,h,z=1:f'<div class="ph" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;z-index:{z}"><div><img src="{R(n)}"></div></div>'
W=lambda h,p,b,f='أندرويد • مجاني':CSS+f'<body><div class="v"></div><h1>{h}</h1><p>{p}</p>{b}<div class="ft">{f}</div></body>'
lock='<div class="ph" style="left:200px;top:300px;width:680px;height:1200px"><div style="background:radial-gradient(520px 520px at 50% 105%,#a30d18,transparent),radial-gradient(520px 520px at 50% -10%,#1f3f8f,transparent),#0a0b12"><div style="padding-top:70px;font:900 150px/1 C;direction:ltr">9:23</div><div style="font:700 34px C;opacity:.85;padding-top:6px">الاثنين 28 ديسمبر</div><img src="file:///tmp/ps/card_org.png" style="width:620px;margin:40px auto 0"><div style="margin:34px 14px 0;background:rgba(255,255,255,.1);border-radius:36px;padding:22px;font:900 38px/1.5 C">🔊 رنيم أو باسل<div style="font:700 32px/1.5 C;color:#ffe3e4">يقروا الهدف بصوت واضح</div></div></div></div>'
S={'1-try-the-app':W('جرّب كورة 247<br>قبل الناس كلها','لازم يكون موبايلك أندرويد',P('look_blue',60,470,430,900)+P('look_green',590,470,430,900)+P('team',310,400,460,980,2),'ابعتلي إيميل حساب جوجل بلاي بتاعك'),
'2-live-weather':W('الجو الحقيقي لايف','سما مدينتك بتتحرك فوق التطبيق',''.join(f'<div class="sk" style="top:{t}px"><img src="{R(n)}"></div>' for t,n in((248,'look_green'),(584,'look_red'),(920,'look_blue')))),
'3-ask-the-bot':W('اسأل بوت كورة 247','ترتيب، مواعيد، نتايج، وأخبار فريقك',P('bot',200,250,680,1300)),
'4-whatsapp-share':W('واتساب وشير','كل الكورة في الشات، وأي جدول بدوسة واحدة',P('more',45,270,480,1000)+P('share',555,270,480,1000)),
'5-voice-alerts':W('الهدف يوصلك بصوت','والنتيجة على شاشة القفل',lock),
'6-match-details':W('كل تفاصيل الماتش','أحداث وتشكيل وأرقام والأعلى تقييمًا',P('ev',45,270,480,1000)+P('st',555,270,480,1000)),
'7-five-colours':W('اختار لونك','خمسة أشكال، والتطبيق كله بيتغيّر',P('look_white',50,270,340,690)+P('look_dark',690,270,340,690)+P('look_blue',50,860,340,690,2)+P('look_green',690,860,340,690,2)+P('look_red',310,330,460,960,3)),
'8-how-to-join':W('إزاي تجرّب؟','أربع خطوات بس',''.join(f'<div style="position:absolute;left:80px;width:920px;top:{250+i*250}px;height:226px;background:rgba(255,255,255,.09);border:3px solid rgba(255,255,255,.22);border-radius:44px;padding-top:22px"><div style="font:900 54px/1.35 C">{a}</div><div style="font:700 38px/1.45 C;color:#ffe3e4;padding:4px 24px 0">{b}</div></div>' for i,(a,b) in enumerate([('1. ابعت إيميلك','إيميل حساب جوجل بلاي، على الماسنجر'),('2. استنى اللينك','هبعتهولك على الماسنجر لما التجربة تفتح'),('3. افتح ووافق','من موبايلك، وبنفس الإيميل'),('4. نزّل التطبيق','من جوجل بلاي، وسيبه 14 يوم')])))}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for k,h in S.items():
        open('x.html','w').write('<!doctype html><meta charset=utf-8>'+h);g.goto('file:///tmp/fb/x.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300)
        print(k,g.evaluate("[...document.images].filter(i=>!i.naturalWidth).length"));g.screenshot(path=f'o/{k}.png');Image.open(f'o/{k}.png').convert('RGB').save(f'o/{k}.jpg',quality=93);os.remove(f'o/{k}.png')
T=Image.new('RGB',(4*550,2*690),'#fff')
for i,k in enumerate(S):T.paste(Image.open(f'o/{k}.jpg').resize((540,675)),((i%4)*550+5,(i//4)*690+5))
T.save('sheet.jpg',quality=90)
