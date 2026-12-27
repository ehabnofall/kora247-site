"""Egyptian league blocks that follow live/data.json (BOBOS 22 Dec: the league page stood still for a week).

- eg-round : every match of the current round, grouped by day: time before, live minute + score + green light during, «انتهت» after.
- eg-table : the full table (official, from the API), updated after every match.
- eg-top4  : first 4 rows (home sidebar).
- eg-next  : short list of the round (home sidebar).
The page gets a first picture built here from live/data.json, then assets/egypt-live.js redraws it every minute.
"""
import json, os
from html import escape as E

import ar_names
from clubs import slug_of

SITE = os.environ.get('SITE', '/home/claude/kora247-site')
try:
    LD = json.load(open(f'{SITE}/live/data.json', encoding='utf-8'))
except Exception:
    LD = {}
NAMES = dict(LD.get('names') or {}); NAMES.update(ar_names.ALL)
DAYS = ['الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد']
MONTHS = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
CRESTS = {}
for _n in set(NAMES.values()):
    _s = slug_of(_n)
    if _s: CRESTS[_n] = _s

CSS = '''<style>
.egr{background:#18181b;border-radius:14px;padding:6px 12px}
.egd{color:#ff7a7a;font-weight:900;font-size:14px;padding:12px 2px 6px;border-bottom:1px solid #2a2a2e}
.egm{display:grid;grid-template-columns:1fr 92px 1fr;align-items:center;gap:14px;padding:10px 0;border-bottom:1px solid #26262b}
.egm:last-child{border-bottom:0}
.egt{display:flex;align-items:center;gap:6px;font-weight:800;font-size:15px;line-height:1.3;min-width:0}
.egt.h{justify-content:flex-end;text-align:end}.egt.a{justify-content:flex-start;text-align:start}
.egt img{width:24px;height:24px;object-fit:contain;flex:0 0 24px}
.egc{text-align:center;display:flex;flex-direction:column;gap:2px;align-items:center}
.egs{font-size:20px;font-weight:900;unicode-bidi:isolate;letter-spacing:1px}
.egk{font-size:15px;font-weight:800;color:#e6e6e6}
.egst{font-size:12px;font-weight:800}
.egdot{display:inline-block;width:9px;height:9px;border-radius:50%;background:#22e55c;margin-left:5px;vertical-align:middle;animation:egp 1.4s infinite}
@keyframes egp{0%{box-shadow:0 0 0 0 rgba(34,229,92,.7)}70%{box-shadow:0 0 0 8px rgba(34,229,92,0)}100%{box-shadow:0 0 0 0 rgba(34,229,92,0)}}
.egtb{width:auto;min-width:min(100%,520px);max-width:100%;border-collapse:collapse;font-size:15px}
#eg-table{width:fit-content;max-width:100%}
.egtb tbody tr:nth-child(even){background:rgba(255,255,255,.045)}.egtb tbody tr:hover{background:rgba(217,15,15,.18)}
.egtb th{color:#b5b5b5;font-weight:700;padding:8px 10px;white-space:nowrap}.egtb th:nth-child(2){text-align:start!important}
.egtb td{padding:8px 10px;border-top:1px solid #26262b;text-align:center;white-space:nowrap}
.egtb td.n{text-align:start;font-weight:800;padding-inline-end:22px}
.egtb td.n img{width:20px;height:20px;object-fit:contain;vertical-align:middle;margin-inline-end:8px}
#eg-top4 .egtb th:nth-child(n+5):nth-child(-n+8),#eg-top4 .egtb td:nth-child(n+5):nth-child(-n+8){display:none}
#eg-top4 .egtb{font-size:14px}#eg-top4 .egtb th,#eg-top4 .egtb td{padding:7px 3px}#eg-top4 .egtb td.n{white-space:nowrap}
@media(max-width:600px){.egtb{width:100%;min-width:0}.egtb td.n{white-space:normal;padding-inline-end:6px}.egt{font-size:13.5px}.egm{grid-template-columns:1fr 78px 1fr}.egtb{font-size:12.5px}.egtb th,.egtb td{padding:7px 2px}.egtb .xs-h{display:none}}
</style>'''


def ar(t): return NAMES.get(t, t)


def crest(n):
    s = CRESTS.get(n)
    return f'<img src="/assets/clubs/{s}.png" alt="">' if s else ''


def day_label(iso):
    import datetime as dt
    d = dt.date.fromisoformat(iso)
    return f'{DAYS[d.weekday()]} {d.day} {MONTHS[d.month - 1]}'


def t12(hm):
    h, m = map(int, hm.split(':'))
    return f'{(h % 12) or 12}:{m:02d} {"م" if h >= 12 else "ص"}'


LIVE = ('1H', '2H', 'HT', 'ET', 'BT', 'P', 'LIVE', 'INT')
DONE = ('FT', 'AET', 'PEN', 'AWD', 'WO')


def match_row(f):
    a, b = ar(f['home']), ar(f['away'])
    st = f.get('status', 'NS')
    if st in LIVE:
        mid = f'<span class="egs">{f.get("gh") or 0} - {f.get("ga") or 0}</span><span class="egst" style="color:#22e55c"><span class="egdot"></span>{"استراحة" if st == "HT" else str(f.get("elapsed") or "") + "′"}</span>'
    elif st in DONE:
        mid = f'<span class="egs">{f.get("gh")} - {f.get("ga")}</span><span class="egst" style="color:#ff5c5c">انتهت</span>'
    elif st in ('PST', 'CANC', 'ABD', 'SUSP'):
        mid = '<span class="egst" style="color:#b5b5b5">مؤجلة</span>'
    else:
        mid = f'<span class="egk">{t12(f["time"])}</span>'
    return (f'<div class="egm"><span class="egt h"><span>{E(a)}</span>{crest(a)}</span><span class="egc">{mid}</span>'
            f'<span class="egt a">{crest(b)}<span>{E(b)}</span></span></div>')


def round_html(rnd=None):
    rnd = rnd or LD.get('egypt_round') or {}
    ms = rnd.get('matches') or []
    if not ms:
        return '<div class="egr" style="color:#b5b5b5;padding:16px">المواعيد تظهر هنا فور إعلانها</div>'
    out, last = [], None
    for f in ms:
        if f['date'] != last:
            out.append(f'<div class="egd">{day_label(f["date"])}</div>'); last = f['date']
        out.append(match_row(f))
    return '<div class="egr">' + ''.join(out) + '</div>'


def round_title(rnd=None):
    rnd = rnd or LD.get('egypt_round') or {}
    return f'مباريات الجولة {rnd["num"]}' if rnd.get('num') else 'مباريات الجولة'


def table_html(rows=None, limit=None):
    rows = (rows if rows is not None else LD.get('egypt_table') or [])[:limit]
    if not rows:
        return '<div style="color:#b5b5b5">الجدول يظهر هنا</div>'
    h = ('<tr><th>#</th><th>الفريق</th><th>لعب</th><th>فاز</th><th>تعادل</th><th>خسر</th>'
         '<th class="xs-h">له</th><th class="xs-h">عليه</th><th>الفارق</th><th>نقاط</th></tr>')
    r = ''.join(f'<tr><td>{x["rank"]}</td><td class="n{f" k247-on k247-{x['live']}" if x.get("live") else ""}">{crest(ar(x["team"]))}{E(ar(x["team"]))}</td><td>{x["p"]}</td><td>{x["w"]}</td>'
                f'<td>{x["d"]}</td><td>{x["l"]}</td><td class="xs-h">{x["gf"]}</td><td class="xs-h">{x["ga"]}</td>'
                f'<td><bdi dir="ltr">{"+" if x["gd"] > 0 else ""}{x["gd"]}</bdi></td><td style="font-weight:900;color:#ff7a7a">{x["pts"]}</td></tr>' for x in rows)
    return f'<table class="egtb"><thead>{h}</thead><tbody>{r}</tbody></table>'


def table_round():
    rows = LD.get('egypt_table') or []
    if not rows: return 0
    from collections import Counter
    c = Counter(x['p'] for x in rows)  # the round most teams have finished (not one early match of the next round)
    return max(c.items(), key=lambda kv: (kv[1], kv[0]))[0]


def next_html(rnd=None):
    rnd = rnd or LD.get('egypt_round') or {}
    out = []
    for f in rnd.get('matches') or []:
        a, b = ar(f['home']), ar(f['away']); st = f.get('status')
        right = (f'<span style="color:#22e55c;font-weight:800;unicode-bidi:isolate"><span class="egdot"></span>{f.get("gh") or 0} - {f.get("ga") or 0}</span>' if st in LIVE
                 else f'<span style="font-weight:800;unicode-bidi:isolate">{f.get("gh")} - {f.get("ga")}</span>' if st in DONE
                 else f'<span style="color:#b5b5b5;white-space:nowrap">{day_label(f["date"]).split()[0]} {t12(f["time"])}</span>')
        out.append(f'<div style="display:flex;justify-content:space-between;gap:8px;padding:8px 0;border-bottom:1px solid #2a2a2e;font-size:14px">'
                   f'<span style="font-weight:700">{E(a)} × {E(b)}</span>{right}</div>')
    return ''.join(out) or '<div style="color:#b5b5b5;font-size:14px">المواعيد تظهر هنا فور إعلانها</div>'


JS = r'''(function(){var AN=__AN__,CR=__CR__;
var D=['الأحد','الاثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت'],M=['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'];
var LV=['1H','2H','HT','ET','BT','P','LIVE','INT'],DN=['FT','AET','PEN','AWD','WO'],PS=['PST','CANC','ABD','SUSP'];
function e(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
var EN=false;try{EN=localStorage.getItem('k247lang')==='en'||/[?&]lang=en/.test(location.search);}catch(e){}
var NM={};var EX={'Masr':'ZED FC','Future FC':'Modern Sport FC','El Geish':'Talaea El Gaish','AL Masry':'Al Masry'};function ar(t){return EN?(EX[t]||t):(AN[t]||NM[t]||t);}
var DE=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],ME=['January','February','March','April','May','June','July','August','September','October','November','December'];
function cr(n){var s=CR[n]||CR[AN[n]]||CR[NM[n]];return s?'<img src="/assets/clubs/'+s+'.png" alt="">':'';}
function day(iso){var p=iso.split('-'),d=new Date(Date.UTC(+p[0],+p[1]-1,+p[2]));return EN?DE[d.getUTCDay()]+' '+d.getUTCDate()+' '+ME[d.getUTCMonth()]:D[d.getUTCDay()]+' '+d.getUTCDate()+' '+M[d.getUTCMonth()];}
function t12(hm){var p=hm.split(':'),h=+p[0];return ((h%12)||12)+':'+p[1]+' '+(EN?(h>=12?'PM':'AM'):(h>=12?'م':'ص'));}
function row(f){var a=ar(f.home),b=ar(f.away),st=f.status,mid;
 if(LV.indexOf(st)>=0)mid='<span class="egs">'+(f.gh||0)+' - '+(f.ga||0)+'</span><span class="egst" style="color:#22e55c"><span class="egdot"></span>'+(st==='HT'?(EN?'HT':'استراحة'):(f.elapsed||'')+'′')+'</span>';
 else if(DN.indexOf(st)>=0)mid='<span class="egs">'+f.gh+' - '+f.ga+'</span><span class="egst" style="color:#ff5c5c">'+(EN?'FT':'انتهت')+'</span>';
 else if(PS.indexOf(st)>=0)mid='<span class="egst" style="color:#b5b5b5">'+(EN?'Postponed':'مؤجلة')+'</span>';
 else mid='<span class="egk">'+t12(f.time)+'</span>';
 return '<div class="egm"><span class="egt h"><span>'+e(a)+'</span>'+cr(a)+'</span><span class="egc">'+mid+'</span><span class="egt a">'+cr(b)+'<span>'+e(b)+'</span></span></div>';}
function live(f,d){var x=(d.fixtures||[]).filter(function(g){return g.id===f.id;})[0];if(x){f.status=x.status;f.elapsed=x.elapsed;f.gh=x.gh;f.ga=x.ga;}return f;}
function tbl(rows){var h=EN?'<tr><th>#</th><th>Team</th><th>P</th><th>W</th><th>D</th><th>L</th><th class="xs-h">GF</th><th class="xs-h">GA</th><th>GD</th><th>Pts</th></tr>':'<tr><th>#</th><th>الفريق</th><th>لعب</th><th>فاز</th><th>تعادل</th><th>خسر</th><th class="xs-h">له</th><th class="xs-h">عليه</th><th>الفارق</th><th>نقاط</th></tr>';
 return '<table class="egtb"><thead>'+h+'</thead><tbody>'+rows.map(function(x){var n=ar(x.team);return '<tr><td>'+x.rank+'</td><td class="n'+(x.live?' k247-on k247-'+x.live+'" title="'+(EN?'Playing now':'تلعب الآن'):'')+'">'+cr(n)+e(n)+'</td><td>'+x.p+'</td><td>'+x.w+'</td><td>'+x.d+'</td><td>'+x.l+'</td><td class="xs-h">'+x.gf+'</td><td class="xs-h">'+x.ga+'</td><td><bdi dir="ltr">'+(x.gd>0?'+':'')+x.gd+'</bdi></td><td style="font-weight:900;color:#ff7a7a">'+x.pts+'</td></tr>';}).join('')+'</tbody></table>';}
var st=document.createElement('style');st.textContent='.k247-on{--c:#22e55c;overflow:visible!important}.k247-l{--c:#ff2d2d}.k247-d{--c:#c3c8d0}.k247-on img{animation:k247c 1.3s ease-in-out infinite;border-radius:50%;padding:3px;box-sizing:border-box}@keyframes k247c{0%,100%{box-shadow:0 0 0 1px var(--c);transform:scale(var(--z1,1.15))}50%{box-shadow:0 0 0 var(--r,3px) var(--c),0 0 var(--g,12px) var(--g2,5px) var(--c);transform:scale(var(--z,1.3))}}@media(max-width:600px){.k247-on{--z1:1;--z:1.08;--r:2px;--g:7px;--g2:2px}}@media(prefers-reduced-motion:reduce){.k247-on img{animation:none;box-shadow:0 0 0 3px var(--c)}}';document.head.appendChild(st);
function draw(d){NM=d.names||{};var r=d.egypt_round||{},ms=(r.matches||[]).map(function(f){return live(f,d);}),el;
 if(ms.length){var o=[],last=null;ms.forEach(function(f){if(f.date!==last){o.push('<div class="egd">'+day(f.date)+'</div>');last=f.date;}o.push(row(f));});
  if(el=document.getElementById('eg-round'))el.innerHTML='<div class="egr">'+o.join('')+'</div>';
  if(el=document.getElementById('eg-next'))el.innerHTML=ms.map(function(f){var st=f.status,rt=LV.indexOf(st)>=0?'<span style="color:#22e55c;font-weight:800;unicode-bidi:isolate"><span class="egdot"></span>'+(f.gh||0)+' - '+(f.ga||0)+'</span>':(DN.indexOf(st)>=0?'<span style="font-weight:800;unicode-bidi:isolate">'+f.gh+' - '+f.ga+'</span>':'<span style="color:#b5b5b5;white-space:nowrap">'+day(f.date).split(' ')[0]+' '+t12(f.time)+'</span>');
   return '<div style="display:flex;justify-content:space-between;gap:8px;padding:8px 0;border-bottom:1px solid #2a2a2e;font-size:14px"><span style="font-weight:700">'+e(ar(f.home))+' × '+e(ar(f.away))+'</span>'+rt+'</div>';}).join('');
  if(r.num)[].forEach.call(document.querySelectorAll('.eg-rtitle'),function(h){h.textContent=EN?'Round '+r.num+' Fixtures':'مباريات الجولة '+r.num;});}
 var t=d.egypt_table||[];if(t.length){if(el=document.getElementById('eg-table'))el.innerHTML=tbl(t);if(el=document.getElementById('eg-top4'))el.innerHTML=tbl(t.slice(0,4));
  var C={},p=0,b=0;t.forEach(function(x){C[x.p]=(C[x.p]||0)+1;});for(var k in C){if(C[k]>b||(C[k]===b&&+k>p)){b=C[k];p=+k;}}[].forEach.call(document.querySelectorAll('.eg-ttitle'),function(h){h.textContent=EN?((/جدول/.test(h.getAttribute('data-pre'))?'Table after round ':'After round ')+p):h.getAttribute('data-pre')+p;});}}
function load(){(window.K247L?K247L.get():fetch('/live/data.json?t='+Date.now(),{cache:'no-store'}).then(function(r){return r.json();})).then(draw).catch(function(){});}
load();setInterval(load,30000);})();'''


def write_js():
    js = JS.replace('__AN__', json.dumps(ar_names.ALL, ensure_ascii=False)).replace('__CR__', json.dumps(CRESTS, ensure_ascii=False))
    open(f'{SITE}/assets/egypt-live.js', 'w', encoding='utf-8').write(js)


SCRIPT = '<script src="/assets/live-core.js?v=1" defer></script><script src="/assets/egypt-live.js?v=5" defer></script><script src="/assets/share-img.js?v=1" defer></script>'
