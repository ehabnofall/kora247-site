# Executed at the end of build.py (shares its globals): home strip + section pages.

import re
def strip_item(a):
    return f'''<a href="news/{a["id"]}.html" class="card-a" style="display: flex; gap: 14px; align-items: center; background: #18181b; border-radius: 12px; overflow: hidden; padding: 8px; border: 1px solid #26262b">
<img src="assets/news/{a["card"]}-{D}.jpg" alt="" loading="lazy" style="width: 168px; max-width: 38%; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 8px; flex: 0 0 auto; display: block">
<div style="display: flex; flex-direction: column; gap: 6px; min-width: 0">
<span style="color: #ff5c5c; font-size: 13px; font-weight: 800">{E(a["tag"])}</span>
<span style="font-size: 17px; font-weight: 800; line-height: 1.6">{E(a["title"])}</span>
</div></a>'''

DEF_ISO, DEF_AR = "2026-12-10", "الخميس 10 ديسمبر 2026"
DAYJS = ('<script>(function(){function d(o){var t=new Date(Date.now()+2*3600e3-o*864e5);return t.toISOString().slice(0,10);}'
         'var a=d(0),b=d(1);document.querySelectorAll("[data-day]").forEach(function(h){var v=h.getAttribute("data-day");'
         'if(v===a)h.firstChild.textContent="أخبار اليوم";else if(v===b)h.firstChild.textContent="أخبار أمس";});})();</script>')
def strip(ids):
    arts = [BYID[i] for i in ids]
    order = sorted(range(len(arts)), key=lambda k: (arts[k].get('date_iso') or DEF_ISO), reverse=True)
    out, cur = [], None
    for k in order:
        a = arts[k]; iso = a.get('date_iso') or DEF_ISO
        if iso != cur:
            if cur is not None: out.append('</div>')
            cur = iso
            out.append(f'<div data-day="{iso}" style="display: flex; align-items: center; gap: 10px; margin-top: 6px; color: #ff7a7a; font-weight: 900; font-size: 18px"><span>أخبار {E(a.get("date_ar") or DEF_AR)}</span><span style="flex: 1; height: 1px; background: #2a2a2e"></span><span style="color: #8a8a8a; font-size: 13px; font-weight: 700">{E(a.get("date_ar") or DEF_AR)}</span></div>')
            out.append('<div style="display: flex; flex-direction: column; gap: 10px">')
        out.append(strip_item(a))
    if cur is not None: out.append('</div>')
    return '<div style="display: flex; flex-direction: column; gap: 10px">' + ''.join(out) + '</div>' + DAYJS

def box(title, inner):
    return f'<section style="display: flex; flex-direction: column; gap: 14px">{h2(title)}{inner}</section>'

# ---- news archive by date (BOBOS, 26 Dec 2026): every news tab shows the last 10 stories, then "المزيد من الأخبار" opens a page of DATE buttons,
#      and a date opens only that day's stories. One page for all news (akhbar.html) and one for each tab (akhbar-<tab>.html).
LAST = 10
MORE = lambda page: f'<a href="{page}" class="b3d kx kx-more" style="align-self: center; padding: 12px 32px; border-radius: 999px; font-weight: 900; font-size: 17px; margin-top: 6px">المزيد من الأخبار ←</a>'
DAYS_CSS = """<style>.dgr{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px}
.dgr a{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:14px 18px;border-radius:14px;font-weight:900;font-size:17px;line-height:1.4}
.dgr a b{background:rgba(0,0,0,.35);border-radius:999px;padding:1px 10px;font-size:14px}
.dgr a[data-today]{filter:brightness(1.18) saturate(1.1);font-size:1.08em!important}
.dday{display:flex;flex-direction:column;gap:10px}.dday[hidden],.dgr[hidden],.dbk[hidden]{display:none}
.dday h2{margin:0;color:#ff7a7a;font-weight:900;font-size:22px}
.di{display:flex;gap:14px;align-items:center;background:#18181b;border-radius:12px;overflow:hidden;padding:8px;border:1px solid #26262b}
.di img{width:168px;max-width:38%;aspect-ratio:16/9;object-fit:cover;border-radius:8px;flex:0 0 auto;display:block}
.di div{display:flex;flex-direction:column;gap:6px;min-width:0}.di i{font-style:normal;color:#ff5c5c;font-size:13px;font-weight:800}.di span{font-size:17px;font-weight:800;line-height:1.6}
.dbk{align-self:flex-start;padding:10px 18px;border-radius:12px;font-weight:900;font-size:16px}
@media(max-width:520px){.dgr{grid-template-columns:1fr 1fr;gap:10px}.dgr a{padding:12px;font-size:15px}.di span{font-size:15px}}</style>"""
DAYS_JS = """<script>(function(){var g=document.querySelector('.dgr'),bs=document.querySelectorAll('.dbk'),L=document.querySelectorAll('.dday');
var t=new Date(Date.now()+2*36e5).toISOString().slice(0,10),a=document.querySelector('.dgr a[href="#'+t+'"]');if(a)a.setAttribute('data-today','');
function go(first){var h=(location.hash||'').slice(1),d=/^\\d{4}-\\d\\d-\\d\\d$/.test(h)&&document.getElementById('d'+h);g.hidden=!!d;bs.forEach(function(b){b.hidden=!d;});L.forEach(function(x){x.hidden=x!==d;});
if(!first||d){var m=document.querySelector('main');window.scrollTo(0,m.getBoundingClientRect().top+window.pageYOffset-8);}}
bs.forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();location.hash='';go();});});
window.addEventListener('hashchange',function(){go();});go(true);})();</script>"""
def days_page(ids, pre=''):
    days = {}
    for i in ids:
        a = BYID[i]; iso = a.get('date_iso') or DEF_ISO
        days.setdefault(iso, (a.get('date_ar') or DEF_AR, []))[1].append(a)
    ks = sorted(days, reverse=True)
    short = lambda ar: re.sub(r'\s*20\d\d$', '', ar)
    grid = ''.join(f'<a class="b3d" href="#{k}"><span>{E(short(days[k][0]))}</span><b>{len(days[k][1])}</b></a>' for k in ks)
    back = '<a href="#" class="b3d dbk" hidden>كل التواريخ</a>'
    one = lambda a: (f'<a href="news/{a["id"]}.html" class="card-a di"><img src="assets/news/{a["card"]}-{D}.jpg" alt="" loading="lazy"><div><i>{E(a["tag"])}</i><span>{E(a["title"])}</span></div></a>')
    blocks = ''.join(f'<section class="dday" id="d{k}" hidden><h2>أخبار {E(days[k][0])}</h2>{"".join(one(a) for a in days[k][1])}</section>' for k in ks)
    return pre + DAYS_CSS + f'<div class="dgr">{grid}</div>' + back + blocks + back + DAYS_JS
def news_box(title, tab, ids, name, active):
    """the last 10 stories + the button; writes akhbar-<tab>.html"""
    more = len(ids) > LAST
    if more:
        open(f'{SITE}/akhbar-{tab}.html', 'w', encoding='utf-8').write(page_shell(active, f'{name} | Kora247', f'{name} على Kora247 مرتبة حسب التاريخ: اختر اليوم لقراءة أخباره.', name, days_page(ids)))
    return box(title, strip(ids[:LAST]) + (MORE(f'akhbar-{tab}.html') if more else ''))

TH = 'padding: 10px 8px; text-align: right; color: #b5b5b5; font-weight: 700; white-space: nowrap'
TD = 'padding: 10px 8px; border-top: 1px solid #2a2a2e'
def vs(h, a):
    # BOBOS 22 Dec: × in the exact centre, the same empty space on both sides, then each team's name
    return (f'<span class="vsx" style="display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; column-gap: 12px; width: 100%">'
            f'<strong style="justify-self: end; white-space: nowrap; display: inline-flex; flex-direction: row-reverse; align-items: center; gap: 6px">{tl(h, 20, E)}</strong>'
            f'<span style="color: #ff7a7a; font-weight: 900">×</span>'
            f'<strong style="justify-self: start; white-space: nowrap; display: inline-flex; align-items: center; gap: 6px">{tl(a, 20, E)}</strong></span>')

def table(head, rows, wide=False):
    h = ''.join(f'<th style="{TH}{"; text-align: center" if x == "المباراة" else ""}">{E(x)}</th>' for x in head)
    r = ''.join('<tr>' + ''.join(f'<td style="{TD}">{x}</td>' for x in row) + '</tr>' for row in rows)
    return f'<div style="background: #18181b; border-radius: 14px; padding: 6px 10px; overflow-x: auto"><table style="width: 100%; border-collapse: collapse; font-size: 15px"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'

def page_shell(active, title, desc, h1, inner):
    body = f'''<main style="max-width: 1000px; margin: 0 auto; padding: 28px 18px; display: flex; flex-direction: column; gap: 30px">
<h1 style="margin: 0; font-size: 30px; font-weight: 900; border-right: 6px solid #d90f0f; padding-right: 12px">{E(h1)}</h1>
{inner}
</main>
'''
    return set_title(nav_active(HEAD, active), title, desc) + body + FOOT

# ---------------- home ----------------
HOME_IDS = ["salah-trabzon", "zamalek-masry", "pyramids-petrojet", "zed-asyut", "abuqir-smouha", "results", "real-arsenal", "barca-city",
            "marmoush", "africa-rank", "egypt-cup-status", "league-cup-status", "egypt-afcon-qual", "mohtarfeen"]
NEWEST = list(reversed(NEW))
# Owner rule: the big top story on the home page is ALWAYS about Al Ahly or Zamalek.
def big_club(a):
    t = a.get('title', '')
    return a.get('club') in ('ahly', 'zamalek') or 'الأهلي' in t or 'الزمالك' in t
# Exception (owner 15 Dec 2026): a story flagged major=True (hero=True too) may lead even if it is not Ahly/Zamalek, but ONLY when it is
# extremely important to Egyptian fans (national team, Salah, a national tragedy/decision...). Normal stories never qualify.
def hero_ok(a):
    return big_club(a) or bool(a.get('major'))
hero = (next((a for a in NEWEST if a.get('hero') and hero_ok(a)), None)
        or next((a for a in NEWEST if big_club(a)), None)
        or BYID["ghazl-ahly"])
HOME_IDS = [a['id'] for a in NEWEST if a['id'] != hero['id']] + [i for i in HOME_IDS if i != hero['id']] + (['ghazl-ahly'] if hero['id'] != 'ghazl-ahly' else [])
def sec_ids(sec, old):
    return [a['id'] for a in NEWEST if a.get('section') == sec] + old
pros_cards = [("محمد صلاح", "طرابزون سبور – تركيا", "صناعة هدف في الفوز على يابلونيتس", "salah-trabzon"),
              ("عمر مرموش", "توتنهام – إنجلترا", "هدفان في التدريبات قبل مواجهة هال سيتي", "marmoush")]
def pro_card2(n, club, note, link):
    return f'''<a href="news/{link}.html" class="card-a" style="background: linear-gradient(160deg,#2b2b30,#18181b); border: 1px solid #333; border-radius: 12px; padding: 16px; display: flex; flex-direction: column; gap: 8px; align-items: center; text-align: center">
<img src="assets/ball.png" alt="" style="width: 60px; height: 60px; filter: drop-shadow(0 0 10px rgba(255,40,40,.7))">
<span style="font-weight: 900; font-size: 17px">{E(n)}</span><span style="color: #b5b5b5; font-size: 13px">{E(club)}</span>
<span style="color: #ff5c5c; font-size: 13px; font-weight: 700">{E(note)}</span></a>'''

HOME_MAIN = f'''<main style="max-width: 1280px; margin: 0 auto; padding: 32px 24px; display: flex; flex-wrap: wrap; gap: 32px">
<div style="flex: 999 1 640px; min-width: 0; display: flex; flex-direction: column; gap: 28px">
<div id="k247m" style="display: none; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 16px"></div>
<script>fetch('/manual.json?t='+Date.now()).then(function(r){{return r.json()}}).then(function(L){{var b=document.getElementById('k247m');if(!L||!L.length)return;L=L.filter(function(n){{var s=String(n.date||'');if(s.length<12)return true;var t=Date.UTC(+s.slice(0,4),+s.slice(4,6)-1,+s.slice(6,8),+s.slice(8,10)-2,+s.slice(10,12));return Date.now()-t<864e5}});if(!L.length)return;var h='';L.slice(0,6).forEach(function(n){{var t=String(n.title).replace(/[&<>"]/g,function(c){{return{{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}});h+='<a href="news/'+n.id+'.html" class="card-a" style="border-radius: 12px; overflow: hidden; display: block; background: #18181b; box-shadow: 0 6px 16px rgba(0,0,0,.5)"><img src="assets/news/'+n.id+'.jpg" alt="" style="width: 100%; aspect-ratio: 16 / 9; object-fit: cover; display: block"><div style="padding: 10px 12px; font-weight: 800; line-height: 1.6">'+t+'</div></a>'}});b.innerHTML=h;b.style.display='grid'}}).catch(function(){{}});</script>
<h1 style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">أخبار الكرة المصرية</h1>
<a href="news/{hero["id"]}.html" class="card-a" title="{E(hero["title"])}" style="border-radius: 16px; overflow: hidden; display: block; box-shadow: 0 8px 22px rgba(0,0,0,.6)">
<img src="assets/news/{hero["card"]}-{D}.jpg" alt="{E(hero["title"])}" style="width: 100%; height: auto; display: block"></a>
{box('آخر الأخبار', strip(HOME_IDS[:9]) + '<a href="akhbar.html" class="b3d kx kx-more" style="align-self: center; padding: 12px 32px; border-radius: 999px; font-weight: 900; font-size: 17px; margin-top: 6px">المزيد من الأخبار ←</a>')}
{box('المحترفون المصريون', '<div style="display: grid; grid-template-columns: repeat(auto-fit, 190px); justify-content: center; gap: 16px">' + ''.join(pro_card2(*p) for p in pros_cards) + '</div>')}
</div>
<aside style="flex: 1 1 340px; min-width: 0; display: flex; flex-direction: column; gap: 28px">
<section style="background: #18181b; border-radius: 16px; padding: 20px; display: flex; flex-direction: column; gap: 12px">
<h2 style="margin: 0; font-size: 20px; font-weight: 900">ترتيب الدوري المصري</h2>
<div class="eg-ttitle" data-pre="بعد الجولة " style="color: #9a9a9a; font-size: 13px">بعد الجولة __EGP__</div>
<div id="eg-top4">__EGTOP4__</div>
<a href="table.html" class="b3d kx kx-table" style="align-self: flex-start; padding: 8px 16px; border-radius: 10px; font-weight: 800; font-size: 14px">الجدول كاملًا ←</a>
</section>
<section style="background: #d90f0f; border-radius: 16px; padding: 20px; display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-size: 20px; font-weight: 900; color: #fff">منتخب مصر</h2>
<p style="margin: 0; color: #fff; font-size: 14px; line-height: 1.8">{E(NATIONAL["text"])}</p>
<a href="national.html" class="s3d kx kx-national" style="align-self: flex-start; padding: 8px 16px; border-radius: 10px; font-weight: 800; font-size: 14px">صفحة المنتخبات ←</a>
</section>
<section style="background: #18181b; border-radius: 16px; padding: 20px; display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-size: 20px; font-weight: 900">مباريات الجولة المقبلة</h2>
{''.join(f'<div style="display: flex; justify-content: space-between; gap: 8px; padding: 8px 0; border-bottom: 1px solid #2a2a2e; font-size: 14px"><span style="font-weight: 700">{tl(h, 20, E)} × {tl(a, 20, E)}</span><span style="color: #b5b5b5; white-space: nowrap">{E(d.split()[0])} {E(t)}</span></div>' for d, t, h, a, s in [] )}
</section>
</aside>
</main>
'''

# round 11 fixtures
R11 = [("الثلاثاء 22 ديسمبر","5:00 م","بترول أسيوط","الشرقية إنبي","يُعلن لاحقًا"),("الثلاثاء 22 ديسمبر","5:00 م","أبو قير للأسمدة","وادي دجلة","يُعلن لاحقًا"),
       ("الثلاثاء 22 ديسمبر","8:00 م","غزل المحلة","المقاولون العرب","يُعلن لاحقًا"),("الثلاثاء 22 ديسمبر","8:00 م","البنك الأهلي","القناة","يُعلن لاحقًا"),
       ("الأربعاء 23 ديسمبر","5:00 م","المصري","الجونة","يُعلن لاحقًا"),("الأربعاء 23 ديسمبر","8:00 م","سموحة","بيراميدز","يُعلن لاحقًا"),
       ("الأربعاء 23 ديسمبر","8:00 م","الزمالك","طلائع الجيش","يُعلن لاحقًا"),("الخميس 24 ديسمبر","5:00 م","الاتحاد السكندري","زد","يُعلن لاحقًا"),
       ("الخميس 24 ديسمبر","8:00 م","منتخب السويس","مودرن سبورت","يُعلن لاحقًا"),("الخميس 24 ديسمبر","8:00 م","سيراميكا كليوباترا","الأهلي","يُعلن لاحقًا")]
HOME_MAIN = HOME_MAIN.replace("for d, t, h, a, s in [] )", "for d, t, h, a, s in R11 )")
HOME_MAIN = HOME_MAIN.replace('<h2 style="margin: 0; font-size: 20px; font-weight: 900">مباريات الجولة المقبلة</h2>',
    '<h2 style="margin: 0; font-size: 20px; font-weight: 900">مباريات الجولة المقبلة</h2>')
home_html = set_title(HEAD, 'Kora247 | أخبار الكرة المصرية', 'أخبار الكرة المصرية لحظة بلحظة: نتائج الدوري المصري، وجدول الترتيب، وأخبار اللاعبين المحترفين.') + LIVE + HOME_MAIN.replace('{', '{').replace(
    "{''.join(f'", "") + FOOT
# (the R11 block above was built with an empty list at f-string time; rebuild it here)
import egypt_live as EL
r11_side = '<div id="eg-next">' + EL.next_html() + '</div>'
home_html = home_html.replace('__EGP__', str(EL.table_round())).replace('__EGTOP4__', EL.table_html(limit=4))
home_html = home_html.replace('<h2 style="margin: 0; font-size: 20px; font-weight: 900">مباريات الجولة المقبلة</h2>', '<h2 class="eg-rtitle" style="margin: 0; font-size: 20px; font-weight: 900">' + EL.round_title() + '</h2>', 1)
home_html = home_html.replace('</body>', EL.CSS + EL.SCRIPT + '</body>', 1)
home_html = home_html.replace('<h2 class="eg-rtitle" style="margin: 0; font-size: 20px; font-weight: 900">' + EL.round_title() + '</h2>\n',
    '<h2 class="eg-rtitle" style="margin: 0; font-size: 20px; font-weight: 900">' + EL.round_title() + '</h2>\n' + r11_side + '\n<a href="league.html#fixtures" class="b3d kx kx-fixtures" style="align-self: flex-start; padding: 8px 16px; border-radius: 10px; font-weight: 800; font-size: 14px">كل المواعيد والنتائج ←</a>\n', 1)
open(f'{SITE}/index.html', 'w', encoding='utf-8').write(home_html)

# ---- full news archive (button "المزيد من الأخبار"): date buttons, then that day's stories (days_page); old akhbar.html#id links still redirect ----
_all_ids = [a['id'] for a in NEWEST] + [i for i in BYID if i not in {a['id'] for a in NEWEST}]
_old_js = '<script>var m=' + json.dumps(OLD) + ';var h=(location.hash||"").slice(1);if(m[h])location.replace("news/"+m[h]+".html");</script>'
open(f'{SITE}/akhbar.html', 'w', encoding='utf-8').write(page_shell('الرئيسية', 'كل الأخبار | Kora247', 'أرشيف كامل لأخبار الكرة المصرية على Kora247، الأحدث أولًا.', 'كل الأخبار', days_page(_all_ids, _old_js)))

# ---------------- league ----------------
import egypt_live as EL
EL.write_js()
_tp = EL.table_round()
league_inner = (EL.CSS + news_box('أخبار الدوري', 'league', sec_ids("league", ["pyramids-petrojet", "ghazl-ahly", "zamalek-masry", "zed-asyut", "abuqir-smouha", "results"]), 'أخبار الدوري المصري', 'الدوري المصري')
    + f'<div id="fixtures" style="scroll-margin-top: 16px"><section style="display: flex; flex-direction: column; gap: 14px">'
    + f'<h2 class="eg-rtitle" style="margin: 0; font-size: 24px; font-weight: 900; border-right: 6px solid #d90f0f; padding-right: 12px">{EL.round_title()}</h2>'
    + f'<div id="eg-round">{EL.round_html()}</div></section></div>'
    + f'<section style="display: flex; flex-direction: column; gap: 14px"><h2 class="eg-ttitle" data-pre="جدول الترتيب بعد الجولة " style="margin: 0; font-size: 24px; font-weight: 900; border-right: 6px solid #d90f0f; padding-right: 12px">جدول الترتيب بعد الجولة {_tp}</h2>'
    + f'<div id="eg-table" style="background: #18181b; border-radius: 14px; padding: 6px 10px">{EL.table_html()}</div>'
    + '<a href="table.html" class="b3d kx kx-table" style="align-self: flex-start; padding: 8px 16px; border-radius: 10px; font-weight: 800; font-size: 14px">الجدول كاملًا ←</a></section>'
    + EL.SCRIPT)
open(f'{SITE}/league.html', 'w', encoding='utf-8').write(page_shell('الدوري المصري', 'الدوري المصري الممتاز | Kora247', 'أخبار الدوري المصري الممتاز ومواعيد مباريات الجولة المقبلة وجدول الترتيب.', 'الدوري المصري الممتاز', league_inner))

# ---------------- Egypt Cup ----------------
def sc(x):
    if '–' not in x: return E(x)
    hs, as_ = [p.strip() for p in x.split('–')]
    return f'<span style="direction: ltr; unicode-bidi: isolate; display: inline-block">{E(as_)} – {E(hs)}</span>'
def tie(h, s, a, note):
    pend = s == 'مؤجلة'
    hs = as_ = ''
    if '–' in s and s.strip() != '—':
        hs, as_ = [p.strip() for p in s.split('–')]
    line = lambda t, g: f'<div style="display: flex; justify-content: space-between; gap: 8px; font-weight: 800"><span>{E(t)}</span><span style="color: #ff5c5c; font-size: 16px">{E(g)}</span></div>'
    tag = '<div style="color: #b5b5b5; font-size: 12px; font-weight: 700">مؤجلة</div>' if pend else ''
    return f'''<div style="background: #18181b; border: 1px solid #2e2e33; border-radius: 10px; padding: 10px 12px; display: flex; flex-direction: column; gap: 4px; font-size: 14px">
{tag}{line(h, hs)}{line(a, as_)}{f'<div style="color: #9a9a9a; font-size: 12px">{E(note)}</div>' if note else ''}</div>'''
col = lambda title, items: f'<div style="flex: 1 1 220px; display: flex; flex-direction: column; gap: 10px"><div style="text-align: center; font-weight: 900; color: #fff; background: #d90f0f; border-radius: 8px; padding: 6px">{E(title)}</div>{items}</div>'
r16 = ''.join(tie(*t) for t in CUP_R16)
qf = ''.join(tie(a, '—', b, '') for a, b in CUP_QF)
sf = tie('الفائز من المواجهة الأولى', '—', 'الفائز من المواجهة الثانية', 'مواجهة محتملة بين الأهلي والزمالك') + tie('الفائز من المواجهة الثالثة', '—', 'الفائز من المواجهة الرابعة', 'يتحدد لاحقًا')
final = tie('يتحدد لاحقًا', '—', 'يتحدد لاحقًا', '')
bracket = f'<div style="display: flex; flex-wrap: wrap; gap: 14px; align-items: stretch">{col("دور الـ16", r16)}{col("ربع النهائي", qf)}{col("نصف النهائي", sf)}{col("النهائي", final)}</div>'
r32 = table(["المباراة", "النتيجة", "ملاحظة"], [[vs(h, a), sc(s), E(n)] for h, s, a, n in CUP_R32])
cup_inner = (news_box('أخبار الكأس', 'cup', sec_ids("cup", ["egypt-cup-status"]), 'أخبار كأس مصر', 'كأس مصر') + box('خريطة الأدوار الإقصائية', bracket)
             + box('من نتائج دور الـ32', r32))
open(f'{SITE}/cup.html', 'w', encoding='utf-8').write(page_shell('كأس مصر', 'كأس مصر 2026-2027 | Kora247', 'أخبار كأس مصر ونتائج دور الـ16 وخريطة الأدوار الإقصائية.', 'كأس مصر', cup_inner))

# ---------------- League Cup ----------------
groups = '<div class="grid2" style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px">' + ''.join(
    f'<div style="display: flex; flex-direction: column; gap: 8px"><div style="font-weight: 900; font-size: 18px">{E(g)}</div>' + table(["#", "الفريق", "النقاط"], [[str(i), f'<strong>{E(t)}</strong>', f'<strong>{p}</strong>'] for i, (t, p) in enumerate(rows, 1)]) + '</div>'
    for g, rows in LC_GROUPS) + '</div>'
lc_inner = news_box('أخبار البطولة', 'league-cup', sec_ids("leaguecup", ["league-cup-status"]), 'أخبار كأس الرابطة', 'كأس الرابطة') + box('ترتيب المجموعات بعد الجولة الثالثة', groups + '<div style="color: #9a9a9a; font-size: 14px">يتأهل صاحبا المركزين الأول والثاني من كل مجموعة إلى ربع النهائي.</div>')
open(f'{SITE}/league-cup.html', 'w', encoding='utf-8').write(page_shell('كأس الرابطة', 'كأس عاصمة مصر 2026-2027 | Kora247', 'أخبار كأس عاصمة مصر وترتيب المجموعات.', 'كأس الرابطة – كأس عاصمة مصر', lc_inner))

# ---------------- Pros ----------------
open(f'{SITE}/pros.html', 'w', encoding='utf-8').write(page_shell('المحترفين', 'المحترفون المصريون | Kora247', 'أخبار اللاعبين المصريين المحترفين في الخارج.', 'المحترفون المصريون', news_box('آخر الأخبار', 'pros', sec_ids("pros", ["salah-trabzon", "marmoush", "africa-rank"]), 'أخبار المحترفين المصريين', 'المحترفين')))

# ---------------- National teams ----------------
ntt = table(["#", "المنتخب", "لعب", "النقاط"], [[str(i), f'<strong>{E(t)}</strong>', str(p), f'<strong>{pt}</strong>'] for i, (t, p, pt) in enumerate(NT_TABLE, 1)])
ntr = table(["الجولة", "المباراة", "النتيجة", "المكان"], [[E(r), vs(h, a), sc(s), E(pl)] for r, h, s, a, pl in NT_RESULTS], wide=True)
ntn = table(["الجولة", "المباراة", "الموعد"], [[E(r), vs(h, a), E(d)] for r, h, a, d in NT_NEXT])
nt_inner = (box('المنتخب الأول – تصفيات كأس الأمم الأفريقية 2027', '<div style="color: #b5b5b5">المجموعة الثانية • المدير الفني: علي ماهر • يتأهل أول منتخبين</div>' + ntt)
            + box('المباريات المقبلة', ntn) + box('نتائج المنتخب في التصفيات', ntr) + news_box('أخبار المنتخب', 'national', sec_ids("national", ["egypt-afcon-qual"]), 'أخبار منتخب مصر', 'المنتخبات'))
open(f'{SITE}/national.html', 'w', encoding='utf-8').write(page_shell('المنتخبات', 'منتخبات مصر | Kora247', 'منتخب مصر في تصفيات كأس الأمم الأفريقية 2027: الترتيب والنتائج والمباريات المقبلة.', 'منتخبات مصر', nt_inner))

# ---------------- Africa & World ----------------
open(f'{SITE}/world.html', 'w', encoding='utf-8').write(page_shell('أفريقيا والعالم', 'أفريقيا والعالم | Kora247', 'أخبار الأندية والمنتخبات العالمية الأكثر شعبية في مصر.', 'أفريقيا والعالم', news_box('آخر الأخبار', 'world', sec_ids("world", ["real-arsenal", "barca-city"]), 'أخبار أفريقيا والعالم', 'أفريقيا والعالم')))
print('sections built')
