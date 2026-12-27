from playwright.sync_api import sync_playwright
S='file:///home/claude/kora247-site/assets/'
P,Z='#6cc5f0','#101012'
st=[('الاستحواذ',57,43,'%'),('الأهداف المتوقعة',1.06,1.13,''),('التسديدات',5,8,''),('على المرمى',2,2,''),('من داخل المنطقة',4,6,''),('الركنيات',3,5,''),('التمريرات الصحيحة',140,159,''),('الأخطاء',13,5,''),('تصديات الحارس',2,1,'')]
ev=[(6,'h','⚽','ناصر ماهر','هدف من ركلة جزاء'),(21,'a','<i class="yc"></i>','عمر جابر','بطاقة صفراء'),(41,'a','<i class="mp">✕</i>','عدي الدباغ','ركلة جزاء ضائعة')]
def bar(n,a,b,u):
    w=100*a/(a+b)
    if u=='%': return f'<div class="s big"><div class="l"><b>{a}%</b><span>{n}</span><b>{b}%</b></div><div class="pb"><u style="width:{w}%;background:{P}"></u><u style="flex:1;background:{Z}"></u></div></div>'
    m=max(a,b)
    f=lambda x:f'{x:.2f}' if isinstance(x,float) else x
    return f'<div class="s"><div class="l"><b class="{"w" if a>b else ""}">{f(a)}</b><span>{n}</span><b class="{"w" if b>a else ""}">{f(b)}</b></div><div class="b2"><i><u style="width:{100*a/m}%;background:{P}"></u></i><i class="r"><u style="width:{100*b/m}%;background:{Z}"></u></i></div></div>'
def E(m,s,ic,n,t):
    c=f'<div class="c"><span class="ic">{ic}</span><div><b>{n}</b><small>{t}</small></div></div>'
    return f'<div class="e">{c if s=="h" else "<div></div>"}<span class="m">{m}\'</span>{c if s=="a" else "<div></div>"}</div>'
html=f'''<!doctype html><html dir=rtl><meta charset=utf-8><style>
@font-face{{font-family:C;font-weight:700;src:url({S}fonts/cairo-arabic-700-normal.woff2)}}@font-face{{font-family:C;font-weight:900;src:url({S}fonts/cairo-arabic-900-normal.woff2)}}
@font-face{{font-family:L;font-weight:700;src:url({S}fonts/cairo-latin-700-normal.woff2)}}@font-face{{font-family:L;font-weight:900;src:url({S}fonts/cairo-latin-900-normal.woff2)}}
*{{box-sizing:border-box;margin:0}}body{{width:430px;padding:14px;font-family:C,L;font-weight:700;background:var(--bg);color:var(--tx)}}
:root{{--bg:#f3f4f6;--cd:#fff;--tx:#17181c;--mu:#666b76;--ln:#e2e4e9;--ol:#17181c22}}.d{{--bg:#0b0b0d;--cd:#17171a;--tx:#f2f2f2;--mu:#a9adb6;--ln:#2b2b31;--ol:#fff}}
.k{{background:var(--cd);border:1px solid var(--ln);border-radius:18px;padding:16px;margin-bottom:12px;box-shadow:0 3px 12px #1414280f}}
.hd{{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;text-align:center}}.hd img{{width:62px;height:62px;object-fit:contain}}.hd b{{display:block;font-weight:900;font-size:17px}}
.sc{{font-weight:900;font-size:42px;line-height:1.1;direction:ltr}}.ht{{display:inline-block;background:#d90f0f;color:#fff;border-radius:99px;padding:2px 14px;font-size:13px;font-weight:900}}
h3{{font-size:18px;font-weight:900;border-right:4px solid #d90f0f;padding-right:10px;margin-bottom:12px;line-height:1.3}}
.e{{display:grid;grid-template-columns:1fr 46px 1fr;align-items:center;position:relative;padding:8px 0}}.tl{{position:relative}}.tl:before{{content:"";position:absolute;top:0;bottom:0;left:50%;width:2px;margin-left:-1px;background:var(--ln)}}
.m{{position:relative;justify-self:center;background:var(--tx);color:var(--cd);border-radius:99px;font-size:13px;font-weight:900;width:42px;text-align:center;line-height:24px;direction:ltr}}
.c{{display:flex;align-items:center;gap:8px}}.c b{{display:block;font-weight:900;font-size:15px;line-height:1.3}}.c small{{color:var(--mu);font-size:12px;line-height:1.3;display:block}}.ic{{font-size:20px;width:24px;text-align:center;flex:none}}
.yc{{display:inline-block;width:14px;height:19px;border-radius:3px;background:#ffc800;vertical-align:middle}}.mp{{display:inline-block;width:21px;height:21px;border-radius:50%;background:#d90f0f;color:#fff;font-size:12px;line-height:21px;font-style:normal;font-weight:900}}
.end{{text-align:center;color:var(--mu);font-size:13px;position:relative}}.end span{{background:var(--cd);padding:0 12px}}
.s{{margin-bottom:11px}}.l{{display:grid;grid-template-columns:56px 1fr 56px;align-items:center;text-align:center;font-size:14px}}.l b{{font-size:16px;font-weight:700}}.l b:first-child{{text-align:right}}.l b:last-child{{text-align:left}}.l b.w{{font-weight:900;font-size:18px}}.l span{{color:var(--mu)}}
.pb{{display:flex;height:20px;border-radius:10px;overflow:hidden;border:2px solid var(--ol)}}.pb u{{display:block}}.b2{{display:grid;grid-template-columns:1fr 1fr;gap:6px}}.b2 i{{display:flex;height:9px;border-radius:5px;background:var(--ln)}}.b2 i u{{display:block;border-radius:5px;border:1px solid var(--ol)}}.b2 i:not(.r){{direction:ltr;justify-content:flex-end;transform:scaleX(1)}}.b2 i.r{{direction:rtl;justify-content:flex-start}}
.b2 i:not(.r) u{{margin-left:auto}}.big b{{font-size:22px!important;font-weight:900!important}}.big{{margin-bottom:16px}}
.t{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}.t div{{background:var(--bg);border-radius:14px;padding:10px 12px;display:flex;align-items:center;justify-content:space-between;font-weight:900;font-size:15px}}.t em{{font-style:normal;background:#13923e;color:#fff;border-radius:8px;padding:1px 9px;font-size:16px}}
</style><body class="CLS">
<div class="k hd"><div><img src="{S}clubs/pyramids.png"><b>بيراميدز</b></div><div><div class="sc">0 - 1</div><span class="ht">نهاية الشوط الأول</span></div><div><img src="{S}clubs/zamalek.png"><b>الزمالك</b></div></div>
<div class="k"><h3>أحداث الشوط الأول</h3><div class="tl">{"".join(E(*x) for x in ev)}</div><div class="end">صافرة نهاية الشوط الأول</div></div>
<div class="k"><h3>أرقام الشوط الأول</h3>{"".join(bar(*x) for x in st)}</div>
<div class="k"><h3>الأعلى تقييمًا حتى الآن</h3><div class="t"><div>أحمد الشناوي<em>7.7</em></div><div>عبد الله السعيد<em>7.2</em></div></div></div>
</body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for c in('','d'):
        open('/tmp/smp/i.html','w').write(html.replace('CLS',c));g=b.new_page(viewport={'width':430,'height':900},device_scale_factor=2);g.goto('file:///tmp/smp/i.html');g.wait_for_timeout(500);g.screenshot(path=f'/tmp/smp/{c or "w"}.png',full_page=True)
