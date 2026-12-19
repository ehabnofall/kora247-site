import sys, html
sys.path.insert(0, '/home/claude/gen')
from data import *
from playwright.sync_api import sync_playwright
from clubs import clubs_in, slug_of, SRC as CLUB_SRC

SITE = '/home/claude/kora247-site'
FONT = f'''@font-face{{font-family:Cairo;font-weight:400;src:url(file://{SITE}/assets/fonts/cairo-arabic-400-normal.woff2)}}
@font-face{{font-family:Cairo;font-weight:700;src:url(file://{SITE}/assets/fonts/cairo-arabic-700-normal.woff2)}}
@font-face{{font-family:Cairo;font-weight:900;src:url(file://{SITE}/assets/fonts/cairo-arabic-900-normal.woff2)}}
@font-face{{font-family:CairoL;font-weight:900;src:url(file://{SITE}/assets/fonts/cairo-latin-900-normal.woff2)}}'''
BASE = '''*{box-sizing:border-box;margin:0}
html,body{overflow:hidden}
.card{position:relative;width:1200px;height:675px;overflow:hidden;font-family:Cairo,CairoL,sans-serif;color:#fff;direction:rtl;
background:radial-gradient(900px 500px at 85% 10%,rgba(217,15,15,.55),transparent 60%),linear-gradient(135deg,#0b0b0d 0%,#18181b 55%,#2a0606 100%)}
.stripe{position:absolute;left:-120px;bottom:-60px;width:700px;height:120px;background:#d90f0f;transform:rotate(-12deg);opacity:.9;box-shadow:0 0 40px rgba(255,30,30,.7)}
.stripe2{position:absolute;left:-120px;bottom:70px;width:560px;height:14px;background:#c9c9c9;transform:rotate(-12deg);opacity:.7}
.logo{position:absolute;left:36px;top:28px;width:250px;filter:drop-shadow(0 6px 14px rgba(0,0,0,.6))}
.tag{position:absolute;right:56px;top:46px;background:linear-gradient(#ff5a5a,#d90f0f 55%,#a30000);border-bottom:4px solid #650000;padding:6px 22px;border-radius:12px;font-weight:900;font-size:26px}
.date{position:absolute;right:56px;top:108px;color:#bdbdbd;font-size:22px;font-weight:700}
.mark{position:absolute;left:50%;top:50%;width:820px;transform:translate(-50%,-50%) rotate(-12deg);opacity:.09;pointer-events:none;filter:grayscale(.2)}
.wm{position:absolute;left:40px;bottom:26px;font-family:CairoL,Cairo;font-weight:900;font-size:24px;color:#fff;letter-spacing:1px;text-shadow:0 2px 6px #000}
.main{position:absolute;right:56px;left:56px;top:160px;bottom:120px;display:flex;flex-direction:column;justify-content:center;gap:18px}
h1{font-size:58px;font-weight:900;line-height:1.25;text-shadow:0 4px 18px rgba(0,0,0,.7)}
.big{font-family:CairoL,Cairo;font-weight:900;font-size:150px;line-height:1;color:#ff2b2b;text-shadow:0 0 30px rgba(255,40,40,.7)}
.row{display:flex;align-items:center;justify-content:space-between;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:14px;padding:10px 24px;font-size:30px;font-weight:700}
.row .s{font-family:CairoL,Cairo;font-weight:900;font-size:36px;color:#fff;background:#d90f0f;border-radius:10px;padding:0 18px;min-width:120px;text-align:center;direction:ltr}
.row .t{flex:1}.row .t.l{text-align:left}
.sub{font-size:30px;color:#e6e6e6;font-weight:700;line-height:1.5}
'''

def page(inner, tag, date=DATE_AR, extra_css=''):
    return f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{FONT}{BASE}{extra_css}</style></head><body><div class="card">
<img class="mark" src="file://{SITE}/assets/logo-clear.png"><div class="stripe"></div><div class="stripe2"></div>
<img class="logo" src="file://{SITE}/assets/logo-clear.png">
<div class="tag">{html.escape(tag)}</div><div class="date">{html.escape(date)}</div>
<div class="main">{inner}</div><div class="wm">kora247.online</div></div></body></html>'''

def score_rows(rows):
    _c = lambda n: (f'<img src="file://{CLUB_SRC}/{slug_of(n)}.png" style="width:40px;height:40px;object-fit:contain;vertical-align:middle;margin-left:10px">' if slug_of(n) else '')
    return ''.join(f'<div class="row"><span class="t">{_c(a)}{html.escape(a)}</span><span class="s">{ga} - {gb}</span><span class="t l">{html.escape(b)}{_c(b).replace("margin-left","margin-right")}</span></div>'.replace(f'{ga} - {gb}', f'{gb} - {ga}') for a, ga, gb, b in rows)

E = lambda s: html.escape(s)
cards = {
    'results': page('<h1 style="font-size:44px">نتائج اليوم – الجولة العاشرة</h1>' + score_rows([("منتخب السويس بتروجت",0,2,"بيراميدز"),("بترول أسيوط",0,2,"زد"),("غزل المحلة",1,2,"الأهلي"),("أبو قير للأسمدة",1,0,"سموحة")]), 'الدوري المصري', 'الخميس 10 ديسمبر 2026', extra_css='.main{justify-content:flex-start;top:150px;gap:12px}.row{padding:6px 24px}'),
    'pyramids': page('<div class="big">10/10</div><h1>بيراميدز يهزم بتروجت بثنائية<br>ويواصل العلامة الكاملة</h1><div class="sub">30 نقطة في الصدارة • بفارق 7 نقاط</div>', 'الدوري المصري', 'الخميس 10 ديسمبر 2026'),
    'ahly': page('<div class="big">2-1</div><h1>الأهلي يقلب تأخره<br>أمام غزل المحلة</h1><div class="sub">23 نقطة والمركز الثاني</div>', 'الدوري المصري', 'الخميس 10 ديسمبر 2026'),
    'zamalek': page('<div class="big">1-1</div><h1>المصري يفرض التعادل<br>على الزمالك</h1><div class="sub">بانزا (1) • القرموطي (7)</div>', 'الدوري المصري', 'الأربعاء 9 ديسمبر 2026'),
    'zed': page('<div class="big">2-0</div><h1>زد يتخطى بترول أسيوط</h1><div class="sub">حجيج (17) • الصغيري (49 ركلة جزاء)</div>', 'الدوري المصري', 'الخميس 10 ديسمبر 2026'),
    'abuqir': page('<div class="big">1-0</div><h1>أبو قير للأسمدة يفاجئ سموحة</h1><div class="sub">توينيبواه (50)</div>', 'الدوري المصري', 'الخميس 10 ديسمبر 2026'),
    'marmoush': page('<div class="big">2</div><h1>مرموش يسجل هدفين<br>في تدريبات توتنهام</h1><div class="sub">قبل مواجهة هال سيتي • الاثنين 14 ديسمبر</div>', 'المحترفون'),
    'africa': page('<h1>تصنيف أفضل لاعبي أفريقيا</h1><div class="row"><span class="t">محمد صلاح</span><span class="s">4</span></div><div class="row"><span class="t">عمر مرموش</span><span class="s">7</span></div><div class="sub">6 لاعبين مصريين في القائمة</div>', 'المحترفون', 'ديسمبر 2026'),
    'mohtarfeen': page('<h1 style="font-size:40px">دوري المحترفين – نتائج اليوم</h1>' + score_rows([("ميجا سبورت",1,3,"بروكسي"),("ديروط",1,1,"فاركو"),("حرس الحدود",1,0,"الترسانة"),("الإنتاج الحربي",1,0,"تيم إف سي")]), 'دوري المحترفين', extra_css='.row{padding:4px 24px;font-size:26px}.row .s{font-size:30px}.main{gap:10px;top:150px;justify-content:flex-start}'),
}
cards['salah'] = page('<div class="big">2-0</div><h1>صلاح يصنع وطرابزون سبور<br>يهزم يابلونيتس</h1><div class="sub">أونواتشو (34) بصناعة صلاح • فابينيو في الوقت بدل الضائع</div>', 'المحترفون')
cards['cup'] = page('<h1 style="font-size:46px">كأس مصر – طريق ربع النهائي</h1>' + score_rows([("الجونة",0,1,"الاتحاد السكندري"),("المصري",3,0,"بترول أسيوط"),("زد",1,0,"سموحة"),("كهرباء الإسماعيلية",2,3,"سيراميكا")]), 'كأس مصر', 'دور الـ16', '.main{justify-content:flex-start;top:150px;gap:10px}.row{padding:4px 24px;font-size:26px}.row .s{font-size:30px}')
cards['leaguecup'] = page('<h1 style="font-size:44px">كأس عاصمة مصر – بعد الجولة الثالثة</h1><div class="row"><span class="t">وادي دجلة</span><span class="s">7</span></div><div class="row"><span class="t">بيراميدز</span><span class="s">9</span></div><div class="row"><span class="t">الأهلي</span><span class="s">6</span></div><div class="row"><span class="t">سيراميكا كليوباترا</span><span class="s">6</span></div>', 'كأس الرابطة', 'متصدرو المجموعات', '.main{justify-content:flex-start;top:150px;gap:10px}.row{padding:4px 24px;font-size:26px}.row .s{font-size:30px;min-width:90px}')
cards['national'] = page('<h1 style="font-size:44px">تصفيات أمم أفريقيا 2027 – المجموعة الثانية</h1><div class="row"><span class="t">أنغولا</span><span class="s">10</span></div><div class="row"><span class="t">مصر</span><span class="s">8</span></div><div class="row"><span class="t">مالاوي</span><span class="s">4</span></div><div class="row"><span class="t">جنوب السودان</span><span class="s">0</span></div>', 'المنتخبات', 'بعد 4 جولات', '.main{justify-content:flex-start;top:150px;gap:10px}.row{padding:4px 24px;font-size:26px}.row .s{font-size:30px;min-width:90px}')
cards['real'] = page('<div class="big">4-2</div><h1>ريال مدريد يهزم أرسنال<br>في لندن</h1><div class="sub">مبابي (2 و19) • ديوماندي (4) • بيلينغهام (45+)</div>', 'دوري أبطال أوروبا', 'الأربعاء 9 ديسمبر 2026')
cards['barca'] = page('<div class="big">2-1</div><h1>برشلونة يقلب الطاولة<br>على مانشستر سيتي</h1><div class="sub">فيرمين لوبيز (34) • رافينيا (78)</div>', 'دوري أبطال أوروبا', 'الثلاثاء 8 ديسمبر 2026')
def crest_css(left):
    return ('.main{left:%dpx;top:150px;bottom:100px;gap:10px;justify-content:flex-start;padding-top:46px}.main .big{font-size:104px}.main h1{font-size:46px;line-height:1.3}.main .sub{font-size:26px;line-height:1.4}.date{top:104px}' % left)
from articles_new import NEW
for _a in NEW:
    cs = _a.get('cardspec') or {}
    inner = (f'<div class="big">{cs["big"]}</div>' if cs.get('big') else '') + f'<h1>{cs.get("h1", E(_a["title"]))}</h1>' + (f'<div class="sub">{E(cs["sub"])}</div>' if cs.get('sub') else '')
    if cs.get('photo'):
        _ph = f'{SITE}/assets/news/photos/{cs["photo"]}'
        cards[_a['card']] = f'''<!DOCTYPE html><html dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:Cairo;font-weight:900;src:url(file://{SITE}/assets/fonts/cairo-arabic-900-normal.woff2)}}@font-face{{font-family:CairoL;font-weight:900;src:url(file://{SITE}/assets/fonts/cairo-latin-900-normal.woff2)}}
body{{margin:0;width:1200px;height:675px;overflow:hidden;background:#0d0d0f;font-family:Cairo}}
.ph{{position:absolute;left:0;top:0;width:620px;height:675px;background:url(file://{_ph}) center {cs.get("pos","20%")}/cover}}
.fade{{position:absolute;left:0;top:0;width:640px;height:675px;background:linear-gradient(90deg,rgba(13,13,15,0) 55%,#0d0d0f 98%)}}
.glow{{position:absolute;right:-200px;top:-200px;width:800px;height:800px;background:radial-gradient(circle,rgba(217,15,15,.45),transparent 60%)}}
.logo{{position:absolute;right:56px;top:40px;width:230px}}
.tag{{position:absolute;right:56px;top:170px;background:linear-gradient(#ff2a2a,#b00);color:#fff;font-weight:900;font-size:26px;padding:6px 22px;border-radius:12px}}
.date{{position:absolute;right:56px;top:226px;color:#bbb;font-weight:900;font-size:20px}}
h1{{position:absolute;right:56px;top:270px;width:520px;margin:0;color:#fff;font-size:54px;line-height:1.35;font-weight:900;text-shadow:0 4px 14px #000}}
.sub{{position:absolute;right:56px;bottom:90px;width:520px;color:#ff8a8a;font-weight:900;font-size:26px}}
.mark{{position:absolute;left:50%;top:50%;width:900px;transform:translate(-50%,-50%) rotate(-12deg);opacity:.14}}
.cornermark{{position:absolute;left:28px;bottom:36px;width:170px;opacity:.6}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:14px;background:#d90f0f}}
.site{{position:absolute;right:56px;bottom:34px;color:#cfcfcf;font-family:CairoL;font-weight:900;font-size:24px}}
</style></head><body><div class="ph"></div><div class="fade"></div><div class="glow"></div>
<img class="mark" src="file://{SITE}/assets/logo-clear.png"><img class="cornermark" src="file://{SITE}/assets/logo-clear.png"><img class="logo" src="file://{SITE}/assets/logo-clear.png">
<div class="tag">{cs.get("tag", _a["tag"])}</div><div class="date">{cs.get("date", _a.get("date_ar", DATE_AR))}</div>
<h1>{cs.get("h1", E(_a["title"]))}</h1><div class="sub">{E(cs.get("sub",""))}</div><div class="site">kora247.online</div><div class="bar"></div></body></html>'''
    else:
        _cl = ([_a['club']] if _a.get('club') else []) + [c for c in clubs_in(_a['title']) if c != _a.get('club')]
        if 'clubs' in cs: _cl = list(cs['clubs'])
        import os as _os
        _cl = [c for c in _cl if _os.path.exists(f'{CLUB_SRC}/{c}.png')][:2]
        _extra = ''
        if _cl:
            _sz = 330 if len(_cl) == 1 else 250
            _imgs = ''.join(f'<img src="file://{CLUB_SRC}/{c}.png" style="width:{_sz}px;height:{_sz}px;object-fit:contain;filter:drop-shadow(0 10px 30px rgba(0,0,0,.8)) drop-shadow(0 0 22px rgba(255,255,255,.18))">' for c in _cl)
            _extra = (f'<div style="position:absolute;left:60px;top:140px;bottom:110px;width:{_sz*len(_cl)+30*(len(_cl)-1)}px;display:flex;gap:30px;align-items:center;justify-content:center">{_imgs}</div>')
        _pg = page(inner, cs.get('tag', _a['tag']), cs.get('date', _a.get('date_ar', DATE_AR)),
                   extra_css=crest_css(60 + (330 if len(_cl) == 1 else 530) + 30) if _cl else '')
        cards[_a['card']] = _pg.replace('<div class="wm">', _extra + '<div class="wm">', 1)
# table card (portrait), full columns
def gd(x): return f'<span dir="ltr">{"+" if x>0 else ""}{x}</span>'
rows = ''.join(f'<div class="tr{" top" if i < 4 else ""}"><span class="p">{i+1}</span><span class="n">{(f'<img src="file://{CLUB_SRC}/{slug_of(t)}.png" style="width:34px;height:34px;object-fit:contain;vertical-align:middle;margin-left:10px">' if slug_of(t) else '')}{E(t)}</span><span class="c">{w+d+l}</span><span class="c">{w}</span><span class="c">{d}</span><span class="c">{l}</span><span class="c">{gf}</span><span class="c">{ga}</span><span class="c">{gd(gf-ga)}</span><span class="pt">{w*3+d}</span></div>' for i, (t, w, d, l, gf, ga) in enumerate(TABLE_FULL))
table_css = '''.card{width:1080px;height:1350px}.main{top:150px;bottom:80px;gap:5px;justify-content:flex-start;right:36px;left:36px}
.tr{display:flex;align-items:center;gap:6px;background:rgba(255,255,255,.05);border-radius:10px;padding:0 16px;height:48px;line-height:48px;font-size:24px;font-weight:700}
.tr.top{background:rgba(217,15,15,.35)}.tr .p{width:40px;font-family:CairoL;font-weight:900;color:#ff5c5c}.tr.top .p{color:#fff}
.tr .n{flex:1;white-space:nowrap}.stripe{bottom:-100px}.stripe2{bottom:30px}.tr .c{direction:ltr;unicode-bidi:isolate;width:62px;text-align:center;color:#ddd;font-family:CairoL,Cairo}.tr .pt{width:72px;text-align:center;font-family:CairoL;font-weight:900;font-size:30px;background:#d90f0f;border-radius:8px;line-height:38px}
.hd{display:flex;gap:6px;padding:0 16px;color:#aaa;font-size:20px;font-weight:700}.hd .n{flex:1}.hd .c{width:62px;text-align:center}.hd .pt{width:72px;text-align:center}'''
cards['table'] = page('<div class="hd"><span style="width:40px">#</span><span class="n">الفريق</span><span class="c">لعب</span><span class="c">فاز</span><span class="c">تعادل</span><span class="c">خسر</span><span class="c">له</span><span class="c">عليه</span><span class="c">الفارق</span><span class="pt">نقاط</span></div>' + rows, 'ترتيب الدوري المصري', f'بعد الجولة {max(r[1]+r[2]+r[3] for r in TABLE_FULL)}', table_css)

def render_all():
  with sync_playwright() as pw:
      b = pw.chromium.launch()
      for name, src in cards.items():
          w, h = (1080, 1350) if name == 'table' else (1200, 675)
          pg = b.new_page(viewport={'width': w, 'height': h})
          open(f'/home/claude/gen/cards/{name}.html','w').write(src); pg.goto(f'file:///home/claude/gen/cards/{name}.html'); pg.wait_for_timeout(500)
          pg.screenshot(path=f'/home/claude/gen/cards/{name}.png')
          pg.close()
      b.close()
  print('ok')

if __name__ == '__main__':
    render_all()
