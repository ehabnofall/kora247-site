import sys, re, html
sys.path.insert(0, '/home/claude/gen')
from data import *
from articles import ARTICLES
from articles2 import *
from articles_new import NEW
SEC_OLD = {'pyramids-petrojet':'league','ghazl-ahly':'league','zamalek-masry':'league','zed-asyut':'league','abuqir-smouha':'league','results':'league','marmoush':'pros','africa-rank':'pros','mohtarfeen':'league'}
for _a in ARTICLES: _a.setdefault('section', SEC_OLD.get(_a['id'],'league'))
ALL = ARTICLES + ART2 + NEW
BYID = {a['id']: a for a in ALL}

SITE = '/home/claude/kora247-site'
D = '2026-12-10'
E = html.escape
KORABIA = "https://www.korabia.net/news/42149/%D9%86%D8%AA%D8%A7%D8%A6%D8%AC-%D9%85%D8%A8%D8%A7%D8%B1%D9%8A%D8%A7%D8%AA-%D8%A7%D9%84%D8%AC%D9%88%D9%84%D8%A9-10-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%88%D8%B1%D9%8A-%D8%A7%D9%84%D9%85%D8%B5%D8%B1%D9%8A-%D8%A8%D9%8A%D8%B1%D8%A7%D9%85%D9%8A%D8%AF%D8%B2-%D9%8A%D8%A8%D9%87%D8%B1-%D8%A7%D9%84%D8%A3%D9%87%D9%84%D9%8A-%D9%8A%D8%B9%D9%88%D8%AF-%D9%88%D8%A7%D9%84%D8%B2%D9%85%D8%A7%D9%84%D9%83-%D9%8A%D8%B4%D8%B9%D9%84-%D9%85%D8%B9%D8%B1%D9%83%D8%A9-%D8%A3%D9%85%D9%8A%D9%86-%D8%B9%D9%85%D8%B1-%D8%A8%D8%B9%D8%AF-%D8%AA%D8%B9%D8%A7%D8%AF%D9%84-%D9%85%D8%AB%D9%8A%D8%B1/%D9%83%D8%B1%D8%A9-%D9%85%D8%B5%D8%B1%D9%8A%D8%A9"
MASRAWY = "https://www.masrawy.com/sports/sports_news/details/2026/12/10/3092028/-%D8%AA%D8%B1%D8%AA%D9%8A%D8%A8-%D8%A7%D9%84%D8%AF%D9%88%D8%B1%D9%8A-%D8%A7%D9%84%D9%85%D8%B5%D8%B1%D9%8A-%D9%82%D8%A8%D9%84-%D9%85%D8%A8%D8%A7%D8%B1%D9%8A%D8%A7%D8%AA-%D8%A7%D9%84%D9%8A%D9%88%D9%85-%D8%A7%D9%84%D8%AE%D9%85%D9%8A%D8%B3-%D9%81%D9%8A-%D8%A7%D9%84%D8%AC%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%B4%D8%B1%D8%A9"
fix = lambda u: KORABIA if u.startswith("https://www.korabia.net/news/42149/") else (MASRAWY if u.startswith("https://www.masrawy.com/sports/sports_news/details/2026/12/10/3092028") else u)

src = open('/home/claude/gen/index_base.html', encoding='utf-8').read()
FONTCSS = ''.join(f"@font-face{{font-family:'Cairo';font-weight:{w};font-display:swap;src:url(assets/fonts/cairo-arabic-{w}-normal.woff2) format('woff2');unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200E}}"
                  f"@font-face{{font-family:'Cairo';font-weight:{w};font-display:swap;src:url(assets/fonts/cairo-latin-{w}-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F,U+20AC}}" for w in (400, 700, 900))
src = src.replace('<link rel="preconnect" href="https://fonts.googleapis.com">\n', '')
src = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>\n', '', src)
src = src.replace('<style>\nbody{margin:0', '<style>\n' + FONTCSS + '\nbody{margin:0', 1)
EXTRA = '''.card-a{transition:transform .15s}.card-a:hover{transform:translateY(-3px)}
.src a{color:#ff7a7a;text-decoration:underline}.src{font-size:13px;color:#9a9a9a}
article.news{background:#18181b;border-radius:16px;overflow:hidden;scroll-margin-top:20px}
article.news img{width:100%;height:auto;display:block}
.why{background:#221012;border-right:4px solid #d90f0f;padding:12px 14px;border-radius:8px}
'''
src = src.replace('header{overflow:hidden}', 'header{overflow:hidden}\n' + EXTRA, 1)

head_end = src.index('<section id="live"')
HEAD = src[:head_end]
foot_start = src.index('<footer')
FOOT = src[foot_start:].replace('كل حاجة عن الكورة المصرية – 24 ساعة، 7 أيام', 'أخبار الكرة المصرية على مدار الساعة')

def set_title(h, title, desc):
    h = re.sub(r'<title>.*?</title>', f'<title>{E(title)}</title>', h)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(desc)}">', h)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{E(title)}">', h)
    return h

def nav_active(h, label):
    # move the red (active) style to the given nav item
    h = h.replace('class="b3d" style="padding: 10px 18px; border-radius: 10px; font-weight: 800; font-size: 16px">الرئيسية</a>',
                  'class="n3d" style="padding: 10px 18px; border-radius: 10px; font-weight: 700; font-size: 16px">الرئيسية</a>')
    return h.replace(f'class="n3d" style="padding: 10px 18px; border-radius: 10px; font-weight: 700; font-size: 16px">{label}</a>',
                     f'class="b3d" style="padding: 10px 18px; border-radius: 10px; font-weight: 800; font-size: 16px">{label}</a>')

# nav links
for label, href in [('الرئيسية', 'index.html'), ('الدوري المصري', 'league.html'), ('كأس مصر', 'cup.html'), ('كأس الرابطة', 'league-cup.html'), ('المحترفين', 'pros.html'), ('المنتخبات', 'national.html'), ('أفريقيا والعالم', 'world.html'), ('البطولات الدولية', 'intl.html'), ('مقالات', 'maqalat.html'), ('فيديوهات', 'videos.html')]:
    HEAD = HEAD.replace(f'<a href="#" class="b3d" style="padding: 10px 18px; border-radius: 10px; font-weight: 800; font-size: 16px">{label}</a>',
                        f'<a href="{href}" class="b3d" style="padding: 10px 18px; border-radius: 10px; font-weight: 800; font-size: 16px">{label}</a>')
    HEAD = HEAD.replace(f'<a href="#" class="n3d" style="padding: 10px 18px; border-radius: 10px; font-weight: 700; font-size: 16px">{label}</a>',
                        f'<a href="{href}" class="n3d" style="padding: 10px 18px; border-radius: 10px; font-weight: 700; font-size: 16px">{label}</a>')
HEAD = HEAD.replace('<a href="#live" class="b3d"', '<a href="index.html#live" class="b3d"')
_intl_a = '<a href="intl.html" class="n3d" style="padding: 10px 18px; border-radius: 10px; font-weight: 700; font-size: 16px">البطولات الدولية</a>'
if _intl_a in HEAD and 'href="tables.html"' not in HEAD:
    HEAD = HEAD.replace(_intl_a, _intl_a + _intl_a.replace('intl.html', 'tables.html').replace('البطولات الدولية', 'جداول الدوريات الكبرى'), 1)

from clubs import tl, CLUB_AR, has as _club_has
import os as _os2
from PIL import Image as _CImg
_os2.makedirs(f'{SITE}/assets/clubs', exist_ok=True)
for _f in _os2.listdir('/home/claude/gen/club_logos'):
    if _f.endswith('.png'):
        _im = _CImg.open(f'/home/claude/gen/club_logos/{_f}').convert('RGBA'); _im.thumbnail((64, 64), _CImg.LANCZOS)  # shown at 18-22 px: 64 px is sharp on retina and ~2 KB instead of ~20 KB
        _im.quantize(colors=128, method=_CImg.FASTOCTREE, dither=_CImg.NONE).save(f'{SITE}/assets/clubs/{_f}', optimize=True)
def match_card(comp, when, a, ga, gb, b):
    return f'''<div style="flex: 0 0 250px; background: #222226; border-radius: 12px; padding: 12px 16px; display: flex; flex-direction: column; gap: 8px">
<div style="font-size: 12px; color: #b5b5b5; font-weight: 700">{E(comp)} • {E(when)}</div>
<div style="display: flex; justify-content: space-between; font-weight: 800; font-size: 16px"><span>{tl(a, 22, E)}</span><span>{ga}</span></div>
<div style="display: flex; justify-content: space-between; font-weight: 800; font-size: 16px"><span>{tl(b, 22, E)}</span><span>{gb}</span></div>
<div style="font-size: 12px; color: #ff5c5c; font-weight: 700">انتهت</div>
</div>'''

LIVE = ('<section id="live" style="background: #1a1a1d; border-bottom: 1px solid #2a2a2e">\n'
        '<div style="max-width: 1280px; margin: 0 auto; padding: 16px 24px; display: flex; gap: 12px; overflow-x: auto">\n'
        + '\n'.join(match_card('الدوري المصري • الجولة 11', 'الثلاثاء 15 ديسمبر', *m) for m in TODAY)
        + '\n'.join(match_card('الدوري المصري • الجولة 11', 'الاثنين 14 ديسمبر', *m) for m in YESTERDAY)
        + '\n</div>\n</section>\n')

def h2(t): return f'<h2 style="margin: 0; font-size: 24px; font-weight: 900; border-right: 6px solid #d90f0f; padding-right: 12px">{E(t)}</h2>'

def news_card(n):
    return f'''<a href="news/{n["id"]}.html" class="card-a" title="{E(n["title"])}" style="border-radius: 12px; overflow: hidden; display: block; box-shadow: 0 6px 16px rgba(0,0,0,.5)">
<img src="assets/news/{n["card"]}-{D}.jpg" alt="{E(n["title"])}" loading="lazy" style="width: 100%; aspect-ratio: 16 / 9; object-fit: cover; display: block"></a>'''

def pro_card(p):
    href = {'africa-rank':'news/africa-rank.html','marmoush':'news/marmoush.html'}.get(p.get('link'),'index.html')
    ext = ''
    return f'''<a href="{href}"{ext} class="card-a" style="background: linear-gradient(160deg,#2b2b30,#18181b); border: 1px solid #333; border-radius: 12px; padding: 16px; display: flex; flex-direction: column; gap: 8px; align-items: center; text-align: center">
<img src="assets/ball.png" alt="" style="width: 64px; height: 64px; filter: drop-shadow(0 0 10px rgba(255,40,40,.7))">
<span style="font-weight: 900; font-size: 17px">{E(p["name"])}</span>
<span style="color: #b5b5b5; font-size: 13px">{E(p["club"])}</span>
<span style="color: #ff5c5c; font-size: 13px; font-weight: 700">{E(p["note"])}</span>
</a>'''

_PLAYED = {r[0]: r[1]+r[2]+r[3] for r in TABLE_FULL}
_ROUND = max(_PLAYED.values())
def table_rows(rows, start=1):
    out = ''
    for i, (t, p) in enumerate(rows, start):
        top = ' background: rgba(217,15,15,.18);' if i <= 3 else ''
        out += f'<tr style="border-top: 1px solid #2a2a2e;{top}"><td style="padding: 10px 6px; color: #ff5c5c; font-weight: 900">{i}</td><td style="padding: 10px 6px; font-weight: 700">{tl(t, 22, E)}</td><td style="padding: 10px 6px">{_PLAYED.get(t, "")}</td><td style="padding: 10px 6px; font-weight: 900">{p}</td></tr>'
    return out

THEAD = '<thead><tr style="color: #b5b5b5; text-align: right"><th style="padding: 8px 6px">#</th><th style="padding: 8px 6px">الفريق</th><th style="padding: 8px 6px">لعب</th><th style="padding: 8px 6px">نقاط</th></tr></thead>'

hero = ARTICLES[0]
MAIN = f'''<main style="max-width: 1280px; margin: 0 auto; padding: 32px 24px; display: flex; flex-wrap: wrap; gap: 32px">
<div style="flex: 999 1 640px; min-width: 0; display: flex; flex-direction: column; gap: 32px">
<div id="k247m" style="display: none; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 16px"></div>
<script>fetch('/manual.json?t='+Date.now()).then(function(r){{return r.json()}}).then(function(L){{var b=document.getElementById('k247m');if(!L||!L.length)return;L=L.filter(function(n){{var s=String(n.date||'');if(s.length<12)return true;var t=Date.UTC(+s.slice(0,4),+s.slice(4,6)-1,+s.slice(6,8),+s.slice(8,10)-2,+s.slice(10,12));return Date.now()-t<864e5}});if(!L.length)return;var h='';L.slice(0,6).forEach(function(n){{var t=String(n.title).replace(/[&<>"]/g,function(c){{return{{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}});h+='<a href="news/'+n.id+'.html" class="card-a" style="border-radius: 12px; overflow: hidden; display: block; background: #18181b; box-shadow: 0 6px 16px rgba(0,0,0,.5)"><img src="assets/news/'+n.id+'.jpg" alt="" style="width: 100%; aspect-ratio: 16 / 9; object-fit: cover; display: block"><div style="padding: 10px 12px; font-weight: 800; line-height: 1.6">'+t+'</div></a>'}});b.innerHTML=h;b.style.display='grid'}}).catch(function(){{}});</script>
<a href="news/{hero["id"]}.html" class="card-a" title="{E(hero["title"])}" style="border-radius: 16px; overflow: hidden; display: block; box-shadow: 0 8px 22px rgba(0,0,0,.6)">
<img src="assets/news/{hero["card"]}-{D}.jpg" alt="{E(hero["title"])}" style="width: 100%; height: auto; display: block"></a>
<h1 style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">أخبار الكرة المصرية – {E(DATE_AR)}</h1>
<section style="display: flex; flex-direction: column; gap: 16px">
{h2('آخر الأخبار')}
<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 16px">
{''.join(news_card(n) for n in ARTICLES[1:])}

</div>
</section>
<section style="display: flex; flex-direction: column; gap: 16px">
{h2('المحترفين المصريين')}
<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); gap: 16px">
{''.join(pro_card(p) for p in PROS)}
</div>
</section>
</div>
<aside style="flex: 1 1 340px; min-width: 0; display: flex; flex-direction: column; gap: 32px">
<section style="background: #18181b; border-radius: 16px; padding: 20px; display: flex; flex-direction: column; gap: 12px">
<h2 style="margin: 0; font-size: 20px; font-weight: 900">ترتيب الدوري المصري</h2>
<div style="color: #9a9a9a; font-size: 13px">بعد الجولة {_ROUND} • أول 4 فرق</div>
<div style="overflow-x: auto"><table style="width: 100%; border-collapse: collapse; font-size: 15px">{THEAD}<tbody>{table_rows(TABLE[:4])}</tbody></table></div>
<a href="table.html" class="b3d" style="align-self: flex-start; padding: 8px 16px; border-radius: 10px; font-weight: 800; font-size: 14px">الجدول كامل ←</a>
</section>
<section style="background: #d90f0f; border-radius: 16px; padding: 20px; display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-size: 20px; font-weight: 900; color: #fff">المنتخبات المصرية</h2>
<p style="margin: 0; color: #fff; font-size: 14px; line-height: 1.7">{E(NATIONAL["text"])}</p>
</section>
<section style="background: #18181b; border-radius: 16px; padding: 20px; display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-size: 20px; font-weight: 900">نتائج الأمس</h2>
{''.join(f'<div style="display: flex; justify-content: space-between; padding: 8px 0; border-bottom: 1px solid #2a2a2e; font-weight: 700"><span>{E(a)}</span><span dir="ltr">{gb} - {ga}</span><span>{E(b)}</span></div>' for a, ga, gb, b in YESTERDAY)}
</section>
</aside>
</main>
'''
index = set_title(HEAD, 'Kora247 | أخبار الكرة المصرية', 'أخبار الكرة المصرية لحظة بلحظة: نتائج الدوري المصري، وجدول الترتيب، وأخبار اللاعبين المحترفين.') + LIVE + MAIN + FOOT
open(f'{SITE}/index.html', 'w', encoding='utf-8').write(index)


ICONS = {
 'share': '<path d="M12 3v12M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
 'fb': '<path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v6h4v-6H17l.6-4h-4.1V8.9c0-.6.3-.9 1-.9z" fill="#fff"/>',
 'wa': '<path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z" fill="none" stroke="#fff" stroke-width="1.8"/><path d="M8.6 7.8c.2-.4.5-.4.8-.4h.6c.2 0 .4.1.5.4l.8 1.9c.1.2 0 .5-.1.7l-.6.7c-.1.1-.1.3 0 .5.6 1 1.4 1.8 2.5 2.4.2.1.4.1.5-.1l.7-.8c.2-.2.4-.2.6-.1l1.8.9c.2.1.4.3.3.6-.1 1-.9 1.8-1.9 1.9-1 .1-2.4-.3-4.2-1.7-1.6-1.3-2.6-2.9-2.8-4-.2-1 .2-2.1.5-2.9z" fill="#fff"/>',
 'ms': '<path d="M12 3C7 3 3 6.7 3 11.3c0 2.6 1.3 4.9 3.3 6.4V21l3-1.7c.9.3 1.8.4 2.7.4 5 0 9-3.7 9-8.3S17 3 12 3z" fill="#fff"/><path d="M7 13.5l3.3-3.5 2 2 3.7-2-3.3 3.5-2-2z" fill="#7b4dff"/>',
 'x': '<path d="M4 4l7 9.2L4.4 20H6l5.8-6l4.6 6H20l-7.3-9.6L18.8 4h-1.6l-5.3 5.5L7.6 4z" fill="#fff"/>',
 'tg': '<path d="M3.5 11.2l16-6.2c.8-.3 1.5.2 1.2 1.4l-2.7 12.8c-.2.9-.8 1.1-1.5.7l-4.2-3.1-2 1.9c-.2.2-.4.4-.9.4l.3-4.3 7.8-7c.3-.3-.1-.5-.5-.2l-9.6 6-4.1-1.3c-.9-.3-.9-.9.2-1.1z" fill="#fff"/>',
 'link': '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/>',
}
def share_bar(url, title):
    from urllib.parse import quote
    u, t = quote(url, safe=''), quote(title, safe='')
    items = [
      ('share', 'مشاركة', 'linear-gradient(135deg,#ff4fa3,#7b6dff)', '#', 'data-native="1"'),
      ('fb', 'فيسبوك', '#1877f2', f'https://www.facebook.com/sharer/sharer.php?u={u}', ''),
      ('wa', 'واتساب', '#25d366', f'https://wa.me/?text={t}%20{u}', ''),
      ('ms', 'ماسنجر', 'linear-gradient(135deg,#0099ff,#a033ff)', f'fb-messenger://share/?link={u}', ''),
      ('x', 'إكس', '#000', f'https://x.com/intent/post?text={t}&url={u}', ''),
      ('tg', 'تيليجرام', '#2aa3df', f'https://t.me/share/url?url={u}&text={t}', ''),
      ('link', 'نسخ الرابط', 'transparent', '#', 'data-copy="1"'),
    ]
    btns = ''.join(f'<a href="{h}" {x} target="_blank" rel="noopener" aria-label="{E(lbl)}" title="{E(lbl)}" class="shr" style="width: 48px; height: 48px; border-radius: 50%; background: {bg}; display: flex; align-items: center; justify-content: center;{" border: 2px solid #555;" if bg=="transparent" else ""}"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">{ICONS[k]}</svg></a>' for k, lbl, bg, h, x in items)
    return f'''<div class="sharebar" data-url="{E(url)}" data-title="{E(title)}" style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px">
<strong style="font-size: 18px">شارك:</strong>{btns}<span class="copied" style="display: none; color: #4ade80; font-weight: 700">تم نسخ الرابط</span></div>'''
SHARE_JS = '''<script>
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.shr');if(!a)return;var bar=a.closest('.sharebar');var url=bar.dataset.url,title=bar.dataset.title;
if(a.dataset.native){e.preventDefault();if(navigator.share){navigator.share({title:title,url:url}).catch(function(){});}else{window.open('https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(url),'_blank');}}
else if(a.dataset.copy){e.preventDefault();var done=function(){var s=bar.querySelector('.copied');s.style.display='inline';setTimeout(function(){s.style.display='none';},2000);};
if(navigator.clipboard){navigator.clipboard.writeText(url).then(done,done);}else{var t=document.createElement('textarea');t.value=url;document.body.appendChild(t);t.select();try{document.execCommand('copy');}catch(x){}t.remove();done();}}
});
</script>
<style>.shr{transition:transform .15s,box-shadow .15s;box-shadow:0 4px 10px rgba(0,0,0,.45)}.shr:hover{transform:translateY(-3px) scale(1.06)}</style>
'''

# ---------- one page per article ----------
import json
import os
os.makedirs(f'{SITE}/news', exist_ok=True)
AHEAD = HEAD.replace('<head>', '<head>\n<base href="/">', 1)
def fact_rows(facts):
    return ''.join(f'<tr style="border-top: 1px solid #2a2a2e"><th style="padding: 10px 12px; text-align: right; color: #ff7a7a; font-weight: 800; white-space: nowrap; vertical-align: top">{E(k)}</th><td style="padding: 10px 12px; line-height: 1.8">{E(v)}</td></tr>' for k, v in facts)
for a in ALL:
    URL = f'https://kora247.online/news/{a["id"]}.html'
    paras = ''.join((f'<h2 style="margin: 10px 0 0; font-size: 21px; color: #fff; border-right: 4px solid #e30613; padding-right: 10px">{E(p[3:])}</h2>' if p.startswith('## ') else f'<p style="margin: 0; line-height: 2; font-size: 18px; color: #e6e6e6">{E(p)}</p>') for p in a['body'])
    lin = ''
    for t, v in a.get('lineups', []):
        lin += f'<div style="background: #18181b; border-radius: 12px; padding: 14px 16px; line-height: 1.9"><strong style="color: #ff7a7a">{E(t)}:</strong> {E(v)}</div>'
    for src, alt in a.get('images', []):
        lin += f'<img src="{src}" alt="{E(alt)}" loading="lazy" style="width: 100%; max-width: 640px; height: auto; align-self: center; border-radius: 16px; display: block; box-shadow: 0 8px 22px rgba(0,0,0,.6)">'
    if a.get('video'):  # a video kept in the archive (videos/videos.json), shown inside the story (BOBOS 21 Dec)
        try:
            _vv = next(v for v in json.load(open(f'{SITE}/videos/videos.json', encoding='utf-8')) if v['id'] == a['video'])
            lin += (f'<video controls playsinline preload="metadata" poster="{_vv["jpg"]}" src="{_vv["mp4"]}" style="width: 100%; max-width: 400px; aspect-ratio: 9/16; align-self: center; border-radius: 16px; background: #000; display: block; box-shadow: 0 8px 30px rgba(200,15,25,.3)"></video>'
                    f'<a href="videos/{_vv["id"]}.html" class="n3d" style="align-self: center; padding: 10px 18px; border-radius: 10px; font-weight: 700">▶ صفحة الفيديو</a>')
        except Exception as _e:
            print('story video missing', a['id'], _e)
    links = ''
    if a.get('links'):
        links = '<div style="display: flex; flex-direction: column; gap: 8px">' + ''.join(f'<a href="news/{i}.html" class="n3d" style="padding: 12px 16px; border-radius: 10px; font-weight: 700">{E(t)} ←</a>' for i, t in a['links']) + '</div>'
    page_html = f'''<main style="max-width: 860px; margin: 0 auto; padding: 28px 18px; display: flex; flex-direction: column; gap: 20px">
<span style="color: #ff5c5c; font-weight: 800; font-size: 14px">{E(a["tag"])} • {E(a.get("date_ar", DATE_AR))}</span>
<h1 style="margin: 0; font-size: 32px; line-height: 1.5; font-weight: 900">{E(a["title"])}</h1>
<img src="assets/news/{a["card"]}-{D}.jpg" alt="{E(a["title"])}" style="width: 100%; height: auto; border-radius: 16px; display: block; box-shadow: 0 8px 22px rgba(0,0,0,.6)">
{share_bar(URL, a["title"])}
<div style="background: #18181b; border-radius: 16px; overflow: hidden"><table style="width: 100%; border-collapse: collapse; font-size: 16px">{fact_rows(a["facts"])}</table></div>
{paras}
{lin}
{links}
{share_bar(URL, a["title"])}
<a href="index.html" class="b3d" style="align-self: flex-start; padding: 10px 18px; border-radius: 10px; font-weight: 800">العودة إلى الرئيسية</a>
</main>
'''
    desc = a['body'][0][:155]
    hd = set_title(AHEAD, a['title'] + ' | Kora247', desc).replace('<meta property="og:image" content="https://kora247.online/assets/logo.png">', f'<meta property="og:image" content="https://kora247.online/assets/news/{a["card"]}-{D}.jpg">\n<meta property="og:url" content="{URL}">\n<meta property="og:type" content="article">\n<meta property="og:description" content="{E(desc)}">\n<meta name="twitter:card" content="summary_large_image">')
    open(f'{SITE}/news/{a["id"]}.html', 'w', encoding='utf-8').write(hd + page_html + FOOT.replace('</body>', SHARE_JS + '</body>'))

# old links from Facebook (akhbar.html#id) -> new pages
OLD = {"pyramids": "pyramids-petrojet", "ahly": "ghazl-ahly", "zamalek": "zamalek-masry", "zed-abuqir": "zed-asyut", "results": "results", "marmoush": "marmoush", "africa-rank": "africa-rank", "mohtarfeen": "mohtarfeen"}
import json
open(f'{SITE}/akhbar.html', 'w', encoding='utf-8').write('''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>Kora247</title>
<script>var m=''' + json.dumps(OLD) + ''';var h=(location.hash||'').slice(1);location.replace(m[h]?'news/'+m[h]+'.html':'index.html');</script></head><body></body></html>''')

# ---------- full table page ----------
TABLEPAGE = f'''<main style="max-width: 800px; margin: 0 auto; padding: 32px 20px; display: flex; flex-direction: column; gap: 20px">
<h1 style="margin: 0; font-size: 30px; font-weight: 900; border-right: 6px solid #d90f0f; padding-right: 12px">ترتيب الدوري المصري الممتاز</h1>
<div style="color: #9a9a9a; font-size: 14px">موسم 2026 / 2027 • بعد نتائج الاثنين 14 ديسمبر (الجولة 11) • آخر تحديث {E(DATE_AR)}</div>
<img src="assets/news/table-{D}.jpg" alt="ترتيب الدوري المصري بعد الجولة {_ROUND}: {E("، ".join(f"{i}- {t} {p} نقطة" for i,(t,p) in enumerate(TABLE,1)))}" style="width: 100%; max-width: 720px; height: auto; border-radius: 16px; align-self: center; box-shadow: 0 8px 22px rgba(0,0,0,.6)">
</main>
'''
open(f'{SITE}/table.html', 'w', encoding='utf-8').write(set_title(nav_active(HEAD, 'الدوري المصري'), 'ترتيب الدوري المصري الممتاز | Kora247', 'جدول ترتيب الدوري المصري الممتاز كامل بعد الجولة العاشرة.') + TABLEPAGE + FOOT)
print('built')

exec(open('/home/claude/gen/videos.py', encoding='utf-8').read())
exec(open('/home/claude/gen/sections.py', encoding='utf-8').read())
exec(open('/home/claude/gen/opinion.py', encoding='utf-8').read())
exec(open('/home/claude/gen/intl.py', encoding='utf-8').read())
exec(open('/home/claude/gen/live.py', encoding='utf-8').read())
exec(open('/home/claude/gen/tables_big.py', encoding='utf-8').read())
exec(open('/home/claude/gen/app.py', encoding='utf-8').read())
exec(open('/home/claude/gen/legal.py', encoding='utf-8').read())
inject_app()

# ---------- manual-news portal template (owner posts from /k247-post.html when Claude is out of usage) ----------
_U = 'https://kora247.online/news/__ID__.html'
_tpl_main = f'''<main style="max-width: 860px; margin: 0 auto; padding: 28px 18px; display: flex; flex-direction: column; gap: 20px">
<span style="color: #ff5c5c; font-weight: 800; font-size: 14px">أخبار • __DATE__</span>
<h1 style="margin: 0; font-size: 32px; line-height: 1.5; font-weight: 900">__TITLE__</h1>
<img src="assets/news/__ID__.jpg" alt="__TITLE__" style="width: 100%; height: auto; border-radius: 16px; display: block; box-shadow: 0 8px 22px rgba(0,0,0,.6)">
{share_bar(_U, '__TITLE__')}
__BODY__
{share_bar(_U, '__TITLE__')}
<a href="index.html" class="b3d" style="align-self: flex-start; padding: 10px 18px; border-radius: 10px; font-weight: 800">العودة إلى الرئيسية</a>
</main>
'''.replace('text=__TITLE__', 'text=__TITLEQ__')
_tpl_hd = set_title(AHEAD, '__TITLE__ | Kora247', '__DESC__').replace('<meta property="og:image" content="https://kora247.online/assets/logo.png">', f'<meta property="og:image" content="https://kora247.online/assets/news/__ID__.jpg">\n<meta property="og:url" content="{_U}">\n<meta property="og:type" content="article">\n<meta property="og:description" content="__DESC__">\n<meta name="twitter:card" content="summary_large_image">')
open(f'{SITE}/assets/manual-tpl.html', 'w', encoding='utf-8').write(_tpl_hd + _tpl_main + FOOT.replace('</body>', SHARE_JS + '</body>'))
import shutil as _sh2; _sh2.copy('/home/claude/gen/k247-post.html', f'{SITE}/k247-post.html')
if not os.path.exists(f'{SITE}/manual.json'): open(f'{SITE}/manual.json', 'w').write('[]')
