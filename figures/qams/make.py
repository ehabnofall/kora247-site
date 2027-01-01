"""Three figures for the story on Qamsan's first elevens (data: API-Football, team_last.yml; counted by code 2 Jan 2027)."""
import sys
from playwright.sync_api import sync_playwright
S='file:///home/claude/kora247-site/assets/';L='file:///home/claude/gen/club_logos/'
CSS=f'''<meta charset=utf-8><style>
'''+''.join(f"@font-face{{font-family:C;font-weight:{w};src:url({S}fonts/cairo-{a}-{w}-normal.woff2);unicode-range:{r}}}" for w in(700,900) for a,r in(('arabic','U+600-6FF,U+200C-200F'),('latin','U+0-5FF,U+2000-200B,U+2010-206F')))+'''
*{margin:0;box-sizing:border-box}body{width:1080px;font-family:C;font-weight:700;color:#fff;direction:rtl;background:radial-gradient(circle at 50% 0,#5a0810,#1a0306 55%,#0b0102);padding:44px 40px 40px;text-align:center}
h1{font-size:60px;font-weight:900;line-height:1.35}h2{font-size:36px;color:#ffd21f;font-weight:900;margin:2px 0 26px}
.lg{display:block;margin:30px auto 0;width:230px}.y{color:#ffd21f}
.r{display:grid;grid-template-columns:150px 1fr 190px 190px;align-items:center;gap:14px;background:#ffffff12;border:2px solid #ffffff24;border-radius:24px;padding:14px 18px;margin-bottom:14px}
.r img{width:112px;height:112px;object-fit:contain;justify-self:center;filter:drop-shadow(0 0 2px #fff)}.r b{display:block;font-size:40px;font-weight:900;line-height:1.3}.r p{font-size:30px;line-height:1.45;color:#f3dcdc}
.s{direction:rtl;font-size:58px;font-weight:900;line-height:1.1}.s small{display:block;font-size:26px;color:#d9bcbc;font-weight:700;margin-bottom:4px}
.bad{border-color:#ff5a63;background:#ff2b3a22}.good{border-color:#39c46e88}
.g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px}.g .b{padding:24px 10px}.b{background:#ffffff12;border:2px solid #ffffff24;border-radius:28px;padding:24px 20px}
</style>'''
sc=lambda a,b:f'<span class=y>{a}</span> - {b}'
R=[('primeiro-agosto','أول أغسطس',(2,0),(4,0),'صلاح أصيب فدخل طاهر وسجل هدفين','good'),
('asko-kara','أسكو دي كارا',(0,0),(2,0),'تبديلان في 46، والحسم من الدقيقة 84','bad'),
('ghazl-mahalla','غزل المحلة',(1,1),(2,1),'كوكا صنع وزيزو سجل، والاثنان بديلان','bad'),
('petrol-asyut','بترول أسيوط',(1,0),(4,1),'الأهداف الأربعة بأقدام الأساسيين','good'),
('raja','الرجاء',(0,0),(3,1),'الشحات صنع والساعي سجل من الدكة','bad'),
('ceramica','سيراميكا',(0,2),(2,2),'تبديلان في الدقيقة 35 وثالث في 46','bad'),
('ittihad','الاتحاد السكندري',(1,0),(3,0),'لا تبديل قبل الدقيقة 67','good'),
('montakhab-suez','منتخب السويس',(0,0),(2,0),'بديلان سجلا في 115 و120','bad')]
f1='<h1>8 مباريات في صورة واحدة</h1><h2>رقم الأهلي بالأصفر</h2>'+''.join(f'<div class="r {c}"><img src="{L}{i}.png"><div><b>{n}</b><p>{t}</p></div><div class=s><small>الاستراحة</small>{sc(*h)}</div><div class=s><small>النهاية</small>{sc(*e)}</div></div>' for i,n,h,e,t,c in R)+f'<h2 style="margin:22px 0 0;color:#fff;font-size:34px">الإطار الأحمر: لم يكن الأهلي متقدمًا عند الاستراحة</h2><img class=lg src="{S}logo-clear.png">'
def bar(a,b,t):
    k=24;return f'<div class=b><b style="font-size:44px;font-weight:900">{t}</b><div style="height:560px;display:flex;align-items:flex-end;justify-content:center;gap:50px;margin-top:14px">'+''.join(f'<div style="width:150px"><div style="font-size:84px;font-weight:900;line-height:1.1;color:{c}">{v}</div><div style="height:{v*k}px;background:{g};border-radius:18px 18px 0 0;border:5px solid #fff;border-bottom:0"></div><div style="font-size:34px;padding-top:10px">{n}</div></div>' for v,n,c,g in((a,'سجل','#ffd21f','linear-gradient(#ffe680,#c98500)'),(b,'استقبل','#ff7f87','linear-gradient(#ff5a63,#9b0611)')))+'</div></div>'
f2='<h1>الأهلي مع قمصان.. شوطان مختلفان</h1><h2>أهداف 8 مباريات</h2><div class=g>'+bar(5,3,'الشوط الأول')+bar(17,2,'بعد الاستراحة')+f'</div><div class=b style="margin-top:24px;font-size:42px;font-weight:900">البدلاء سجلوا أو صنعوا <span class=y>9</span> من <span class=y>22</span> هدفًا</div><img class=lg src="{S}logo-clear.png">'
pl=lambda s,n,d,c:f'<div style="width:206px"><div style="height:250px;display:flex;align-items:flex-end;justify-content:center"><img src="{S}players/ahly/{s}.webp" style="height:240px;max-width:200px;object-fit:contain;filter:drop-shadow(0 8px 16px #000)"></div><div style="background:{c};border-radius:14px;font-size:31px;font-weight:900;padding:2px 2px 8px;white-space:nowrap">{n}</div><div style="font-size:30px;margin-top:6px">{d}</div></div>'
def col(t,c,P): return f'<div class=b style="border-color:{c}"><b style="font-size:44px;font-weight:900">{t}</b><div style="display:flex;justify-content:center;gap:10px;margin-top:10px">'+''.join(pl(*p,c) for p in P)+'</div></div>'
def st(n,a,b):return f'<div style="display:grid;grid-template-columns:200px 1fr 200px;align-items:center;border-top:2px solid #ffffff22;padding:12px 0"><span style="font-size:72px;font-weight:900;line-height:1.1">{a}</span><span style="font-size:36px">{n}</span><span style="font-size:72px;font-weight:900;line-height:1.1" class=y>{b}</span></div>'
f3='<h1>الدقيقة 35 أمام سيراميكا</h1><h2>النتيجة 2-0 لسيراميكا، والمدرب لم ينتظر الاستراحة</h2><div class=g>'+col('خرج','#b0101c',[('ali-mahmoud','علي محمود','35 دقيقة'),('ahmed-nabil-koka','كوكا','35 دقيقة')])+col('دخل','#137a3e',[('marwan-attia','مروان عطية','55 دقيقة'),('tawfik-mohamed','توفيق محمد','55 دقيقة')])+'</div><div class=b style="margin-top:24px;padding-bottom:10px"><div style="display:grid;grid-template-columns:200px 1fr 200px;font-size:32px;padding-bottom:10px"><span>الشوط الأول</span><span></span><span>الشوط الثاني</span></div>'+st('تسديدات سيراميكا','7','2')+st('تسديدات سيراميكا على المرمى','5','0')+st('تسديدات الأهلي','9','18')+st('أهداف الأهلي','0','2')+f'</div><img class=lg src="{S}logo-clear.png">'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':800})
    for n,h in(('matches',f1),('halves',f2),('ceramica-35',f3)):
        open(f'{n}.html','w').write('<!doctype html><html lang=ar>'+CSS+h);g.goto(f'file:///home/claude/gen/figures/qams/{n}.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.screenshot(path=n+'.png',full_page=True)
