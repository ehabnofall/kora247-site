"""Tables for «مين هيروح فين وبكام» (2 Jan 2027). Rows checked in two sources; no sources named."""
import re,runpy,os
from playwright.sync_api import sync_playwright
H='/home/claude/gen/figures/mercato/';SC='/home/claude/kora247-site/assets/clubs/';S='file:///home/claude/kora247-site/assets/'
q=open('/home/claude/gen/figures/qams/make.py',encoding='utf-8').read()
ns={};exec(q[q.index("S='file"):q.index("sc=lambda")],ns);CSS=ns['CSS']
CSS+='''<style>.t{display:grid;grid-template-columns:118px 62px 118px 1fr 300px;align-items:center;gap:12px;background:#ffffff12;border:2px solid #ffffff24;border-right-width:10px;border-radius:24px;padding:16px 18px;margin-bottom:14px}
.t img{width:104px;height:104px;object-fit:contain;justify-self:center;filter:drop-shadow(0 0 2px #fff)}.t .n{text-align:right;font-size:42px;font-weight:900;line-height:1.25}.t .n p{font-size:28px;font-weight:700;color:#f0d9d9;line-height:1.4}
.ar{font-size:54px;color:#ffd21f;line-height:1}.m{background:#0007;border-radius:18px;padding:8px 10px 14px;font-size:38px;font-weight:900;line-height:1.25;color:#ffd21f}.m small{display:block;font-size:25px;color:#fff;font-weight:700}
.ok{border-right-color:#39c46e}.nr{border-right-color:#ffd21f}.tk{border-right-color:#ff5a63}.k{display:flex;justify-content:center;gap:34px;font-size:30px;margin-top:20px}.k i{display:inline-block;width:26px;height:26px;border-radius:8px;margin-left:10px;vertical-align:-3px}</style>'''
def row(a,b,n,p,m,sm,c):
    im=lambda x:f'<img src="{S}clubs/{x}.png">' if os.path.exists(SC+x+'.png') else exit('no crest '+x)
    return f'<div class="t {c}">{im(a)}<span class=ar>◀</span>{im(b)}<div class=n>{n}<p>{p}</p></div><div class=m>{m}<small>{sm}</small></div></div>'
K='<div class=k><span><i style="background:#39c46e"></i>تمت</span><span><i style="background:#ffd21f"></i>قريبة جدًا</span><span><i style="background:#ff5a63"></i>عرض أو مفاوضات</span></div>'
F={'egypt':('سوق مصر','مين هيروح فين وبكام',[
('mokawloon','ahly','محمد عبد الناصر','المقاولون إلى الأهلي، 5 مواسم','25 مليون جنيه','أُعلنت رسميًا','ok'),
('nbe','ahly','محمود الجزار','البنك الأهلي إلى الأهلي، وقّع اللاعب','GZ','والبنك يطلب أفشة','nr'),
('ceramica','ahly','عمرو قلاوة','سيراميكا إلى الأهلي، الإعلان ينتظر','لاعب في المقابل','لم يُحدد اسمه','nr'),
('ahly','masry','أحمد رضا','الأهلي إلى المصري، اتفق على الشروط','لم يُعلن','كلمة الأهلي أخيرة','nr'),
('ceramica','pyramids','أحمد رمضان بيكهام','سيراميكا إلى بيراميدز، في الأمتار الأخيرة','لم يُعلن','عقده ينتهي صيفًا','nr'),
('ahly','fayha','أشرف بن شرقي','عرض من الفيحاء، والرحيل في الصيف','2.8 مليون دولار','راتب الموسم','tk')]),
'done':('صفقات تمت','إعلان رسمي من الناديين',[
('man-united','real-madrid','جي جي جابرييل','16 عامًا، ثلاث سنوات مع ريال مدريد','لم يُعلن','ونسبة من بيعه القادم','ok'),
('corinthians','napoli','أندريه','مواليد 2006، لاعب وسط','10 ملايين يورو','تزيد بالحوافز','ok'),
('tottenham','trabzonspor','ريتشارليسون','بجوار محمد صلاح حتى 2029','8 ملايين يورو','على 12 قسطًا','ok'),
('flag-france','liverpool','دجيليان نجيسان','من سانت إتيان، ويبقى معارًا في بريست','5 ملايين يورو','عمره 18 عامًا','ok'),
('sao-paulo','strasbourg','أنجيلو كانديدو','مدافع من ساو باولو','5 ملايين يورو','أول صفقات ستراسبورج','ok'),
('napoli','genoa','لورينزو لوكا','مهاجم نابولي','إعارة','والشراء بـ30 مليون يورو','ok')]),
'next':('على الباب','أسماء قد تتحرك في أي لحظة',[
('napoli','psv-eindhoven','كيفين دي بروين','ودّع زملاءه بحسب تقارير','5 ملايين يورو','ومليونان حوافز','nr'),
('ahli-saudi','abha','إبراهيما ديابي','الأهلي السعودي إلى أبها، 19 عامًا','إعارة','اتفاق قبل فتح السوق','nr'),
('roma','valencia','أرتيم دوفبيك','إعارة بعد نصف موسم في بولونيا','نحو 0.5 مليون','ثم 17 مليونًا للشراء','nr'),
('espanyol','everton','روبرتو فرنانديز','إيفرتون عرض قيمة الشرط، والقرار للاعب','35 مليون يورو','الشرط الجزائي','tk'),
('sporting-cp','forest','ماكسي أراوخو','اتفق اللاعب، والناديان يتفاوضان','نحو 46 مليون يورو','40 مليون إسترليني','tk'),
('fenerbahce','celta','روميلو لوكاكو','سيلتا يريده، ووكيله: لا اتفاق نهائي','لم يُعلن','القرار خلال أيام','tk'),
('juventus','psg','كينان يلدز','باريس يجهز عرضًا، ويوفنتوس يريد 100','70 إلى 80 مليونًا','يورو، بحسب تقارير','tk')])}
import sys
GZ=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':800})
    for n,(h,s,R) in F.items():
        t=f'<h1>{h}</h1><h2>{s}</h2>'+''.join(row(*[GZ if x=='GZ' else x for x in r]) for r in R)+K+f'<img class=lg src="{S}logo-clear.png">'
        open(H+n+'.html','w').write('<!doctype html><html lang=ar>'+CSS+t);g.goto('file://'+H+n+'.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.screenshot(path=H+n+'.png',full_page=True)
