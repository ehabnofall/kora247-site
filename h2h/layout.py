"""Head-to-head race video (all derbies on a time line): layout pages. python3 layout.py outdir"""
import re,sys,os
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));out=os.path.abspath(sys.argv[1]);os.makedirs(out,exist_ok=True)
F=''.join(re.findall(r'@font-face\{[^}]*\}',open(H+'/../weekly/week.html',encoding='utf-8').read())).replace("url(","url(").replace('../../','../../')
L='../../kora247-site/assets/logo-original.png';A='../club_logos/ahly.png';Z='../club_logos/zamalek.png'
CSS=F+'''*{margin:0;box-sizing:border-box}html{overflow:hidden;width:1080px}body{width:1080px;height:1920px;overflow:hidden;font-family:C;font-weight:900;color:#fff;position:relative;background:radial-gradient(900px 700px at 50% 34%,#7d0d14 0,#3a0509 48%,#120103 100%)}
.st{position:absolute;inset:-200px;background:repeating-linear-gradient(112deg,#ffffff07 0 46px,transparent 46px 120px)}.wm{position:absolute;width:1300px;left:-110px;top:760px;opacity:.06;filter:grayscale(1) brightness(3)}
.lg{position:absolute;height:120px;left:50%;transform:translateX(-50%);top:150px}.t{position:absolute;left:0;right:0;top:285px;text-align:center;font-size:82px;line-height:1.3}.s{position:absolute;left:0;right:0;top:392px;text-align:center;font-size:42px;color:#ffc9cc}
.bd{position:absolute;top:490px;height:480px;width:430px;border-radius:44px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px}  .bd img{height:200px}.bd b{font-size:185px;line-height:1.08}.bd span{font-size:40px;opacity:.9;line-height:1.2}
.a{right:60px;background:linear-gradient(#e0131f,#9b0a13);box-shadow:0 18px 50px #0008}.z{left:60px;background:linear-gradient(#fff,#dcdce0);color:#c8101a;box-shadow:0 18px 50px #0008}.on{outline:9px solid #ffd21f}
.dr{position:absolute;left:50%;transform:translateX(-50%);top:660px;width:150px;height:150px;border-radius:50%;background:#141416;border:6px solid #fff;display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:2}.dr b{font-size:62px;line-height:1}.dr span{font-size:27px;line-height:1.3}
.br{position:absolute;left:60px;right:60px;top:1000px;height:26px;border-radius:20px;overflow:hidden;display:flex;direction:rtl;background:#ffffff30}.br i{background:#ff2a38}.br u{background:#fff}
.ln{position:absolute;left:0;right:0;top:1150px;height:8px;background:#ffffff59}.ln:after{content:"";position:absolute;top:0;bottom:0;right:0;width:50%;background:#ffd21f}
.c{position:absolute;top:1154px;transform:translateX(-50%);text-align:center;opacity:.62}.c:before{content:"";position:absolute;left:50%;top:-14px;width:28px;height:28px;margin-left:-14px;border-radius:50%;background:#fff}.c em{position:absolute;left:50%;transform:translateX(-50%);top:-80px;font-style:normal;font-size:33px;white-space:nowrap}
.c .k{margin-top:62px;border-radius:30px;padding:20px 14px 16px;width:236px;border:4px solid #ffffff2e;background:#1c1c20;display:flex;justify-content:space-between;direction:rtl}.k div{flex:1}.k img{height:78px}.k p{font-size:62px;line-height:1.15}
.c.f{opacity:1;z-index:3}.c.f:before{background:#ffd21f;width:44px;height:44px;margin-left:-22px;top:-22px;box-shadow:0 0 0 10px #ffd21f44}.c.f em{font-size:56px;color:#ffd21f;top:-126px}.c.f .k{width:430px;padding:28px 24px 20px;border:7px solid #ffd21f;margin-top:56px}.c.f .k img{height:150px}.c.f .k p{font-size:128px;line-height:1.1}
.w1{background:linear-gradient(#c8101a,#7d0911)!important}.w2{background:linear-gradient(#fff,#d9d9de)!important;color:#c8101a}
.tb{position:absolute;left:60px;right:60px;top:1090px;border-collapse:separate;border-spacing:0 12px;width:960px;font-size:52px;text-align:center}.tb td{padding:18px 6px 24px;background:#ffffff1c}.tb tr td:first-child{border-radius:0 26px 26px 0;font-size:42px;width:300px}.tb tr td:last-child{border-radius:26px 0 0 26px}.tb th{font-size:38px;color:#ffc9cc}.tb img{height:74px;vertical-align:middle}.tb .g{color:#ffd21f}
.q{position:absolute;left:0;right:0;top:1660px;text-align:center;font-size:46px}.u{position:absolute;left:0;right:0;top:1738px;text-align:center;font-size:38px;direction:ltr;color:#ffc9cc}'''
T=f'''<table class="tb"><tr><th></th><th><img src="{A}"></th><th>تعادل</th><th><img src="{Z}"></th></tr><tr><td>كل المباريات</td><td class="g">111</td><td>82</td><td>61</td></tr><tr><td>آخر 10</td><td class="g">5</td><td>3</td><td>2</td></tr><tr><td>آخر 5</td><td class="g">4</td><td>0</td><td>1</td></tr></table>'''
def page(tot,cards,foc,q):
    a,z,d=tot;x0=540;r=cards[foc];w=lambda c:'w1' if c[1]>c[2] else 'w2' if c[2]>c[1] else ''
    h=''
    for i,c in enumerate(cards):
        o=i-foc;x=x0-(o*250+(100 if o>0 else -100 if o<0 else 0))
        h+=f'<div class="c {"f" if o==0 else ""}" style="left:{x}px"><em>{c[0]}</em><div class="k {w(c)}"><div><img src="{A}"><p>{c[1]}</p></div><div><img src="{Z}"><p>{c[2]}</p></div></div></div>'
    return f'''<!doctype html><html dir="rtl"><meta charset="utf-8"><style>{CSS}</style><div class="st"></div><img class="wm" src="{L}"><img class="lg" src="{L}"><div class="t">الأهلي × الزمالك</div><div class="s">كل مباريات القمة من 1917 إلى 2026</div>
<div class="bd a {'on' if r[1]>r[2] else ''}"><img src="{A}"><b>{a}</b><span>فوز للأهلي</span></div><div class="bd z {'on' if r[2]>r[1] else ''}"><img src="{Z}"><b>{z}</b><span>فوز للزمالك</span></div><div class="dr"><b>{d}</b><span>تعادل</span></div>
<div class="br"><i style="flex:{a}"></i><u style="flex:{z}"></u></div>{T if q.startswith('اكتب') else '<div class="ln"></div>'+h}<div class="q">{q}</div><div class="u">kora247.online</div>'''
P=[((1,3,'–'),[('مارس 1924',1,1),('مارس 1924',0,2),('نوفمبر 1926',2,0),('أكتوبر 1927',2,1)],1,'أهلاوي ولا زملكاوي؟ تابع للآخر 👇'),
((76,53,'–'),[('أبريل 2004',2,2),('نوفمبر 2004',4,2),('فبراير 2005',3,0),('سبتمبر 2005',2,1),('أكتوبر 2005',2,0)],2,'أهلاوي ولا زملكاوي؟ تابع للآخر 👇'),
((111,61,82),[('',0,0),('مايو 2026',3,0),('أكتوبر 2026',2,0)],2,'اكتب لنا: أجمل قمة شفتها في حياتك؟')]
P[1][1].pop(0);P[2][1].pop(0);P[1]=(P[1][0],P[1][1],1,P[1][3]);P[2]=(P[2][0],P[2][1],1,P[2][3])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920})
    for i,x in enumerate(P):
        open(H+'/_l.html','w',encoding='utf-8').write(page(*x));g.goto('file://'+H+'/_l.html');g.wait_for_timeout(700);g.screenshot(path=f'{out}/l{i+1}.png')
os.remove(H+'/_l.html')
