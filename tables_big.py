# Executed at the end of build.py (shares its globals): tab «جداول الدوريات الكبرى» -> tables.html
# Data: live/tables.json (written by tools/fetch_tables.py via .github/workflows/tables.yml) + live/data.json for live dots.
import json as _tj, sys as _tsys
_tsys.path.insert(0, '/home/claude/gen')
import ar_names as _tan
from clubs import CLUB_AR as _TCA, has as _tch

_EXTRA = {
 "Liverpool": "ليفربول", "Racing Santander": "راسينج سانتاندير", "Deportivo La Coruna": "ديبورتيفو لاكورونيا", "Malaga": "مالقة", "Frosinone": "فروزينوني", "Bayern München": "بايرن ميونخ",
 "SV Elversberg": "إلفرسبرج", "SC Paderborn 07": "بادربورن", "Borussia Mönchengladbach": "بوروسيا مونشنجلادباخ", "Stade Brestois 29": "بريست", "Le Mans": "لو مان", "Estac Troyes": "تروا",
 "Al Shabab": "الشباب", "Al Diriyah": "الدرعية", "Al Khaleej Saihat": "الخليج", "Al-Faisaly FC": "الفيصلي", "Al Riyadh": "الرياض", "Al Taawon": "التعاون", "Abha": "أبها", "Amed": "آمد",
 "Kasımpaşa": "قاسم باشا", "Başakşehir": "باشاك شهير", "Çorum FK": "تشوروم", "Gençlerbirliği S.K.": "جنجلربيرليجي", "Erzurumspor FK": "أرضروم سبور", "Eyüpspor": "أيوب سبور", "Al-Hilal Saudi FC": "الهلال",
 "Brighton": "برايتون", "Brighton & Hove Albion": "برايتون", "Tottenham": "توتنهام", "Tottenham Hotspur": "توتنهام", "Newcastle": "نيوكاسل", "Newcastle United": "نيوكاسل",
 "Wolves": "وولفرهامبتون", "Wolverhampton Wanderers": "وولفرهامبتون", "Nottingham Forest": "نوتنجهام فورست", "Burnley": "بيرنلي", "Sunderland": "سندرلاند", "Leeds": "ليدز", "Leeds United": "ليدز",
 "Ipswich": "إبسويتش", "Ipswich Town": "إبسويتش", "Hull City": "هال سيتي", "Coventry": "كوفنتري", "Coventry City": "كوفنتري", "West Ham": "وست هام", "Southampton": "ساوثهامبتون", "Leicester": "ليستر",
 "Real Madrid": "ريال مدريد", "Barcelona": "برشلونة", "Atletico Madrid": "أتلتيكو مدريد", "Athletic Club": "أتلتيك بلباو", "Real Sociedad": "ريال سوسيداد", "Villarreal": "فياريال", "Real Betis": "ريال بيتيس",
 "Sevilla": "إشبيلية", "Valencia": "فالنسيا", "Girona": "جيرونا", "Celta Vigo": "سيلتا فيجو", "Osasuna": "أوساسونا", "Getafe": "خيتافي", "Rayo Vallecano": "رايو فاليكانو", "Mallorca": "ريال مايوركا",
 "Alaves": "ألافيس", "Espanyol": "إسبانيول", "Levante": "ليفانتي", "Elche": "إلتشي", "Real Oviedo": "ريال أوفييدو", "Oviedo": "ريال أوفييدو", "Las Palmas": "لاس بالماس", "Leganes": "ليجانيس", "Real Valladolid": "بلد الوليد",
 "Inter": "إنتر ميلان", "AC Milan": "ميلان", "Juventus": "يوفنتوس", "Napoli": "نابولي", "AS Roma": "روما", "Roma": "روما", "Lazio": "لاتسيو", "Atalanta": "أتالانتا", "Fiorentina": "فيورنتينا", "Bologna": "بولونيا",
 "Torino": "تورينو", "Udinese": "أودينيزي", "Genoa": "جنوى", "Cagliari": "كالياري", "Lecce": "ليتشي", "Parma": "بارما", "Como": "كومو", "Sassuolo": "ساسولو", "Cremonese": "كريمونيزي", "Pisa": "بيزا", "Verona": "هيلاس فيرونا", "Hellas Verona": "هيلاس فيرونا", "Empoli": "إمبولي", "Monza": "مونزا", "Venezia": "فينيزيا",
 "Bayern Munich": "بايرن ميونخ", "Borussia Dortmund": "بوروسيا دورتموند", "Bayer Leverkusen": "باير ليفركوزن", "RB Leipzig": "لايبزيج", "Eintracht Frankfurt": "آينتراخت فرانكفورت", "VfB Stuttgart": "شتوتجارت",
 "SC Freiburg": "فرايبورج", "VfL Wolfsburg": "فولفسبورج", "Borussia Monchengladbach": "بوروسيا مونشنجلادباخ", "Werder Bremen": "فيردر بريمن", "Union Berlin": "يونيون برلين", "FC Augsburg": "أوجسبورج",
 "FSV Mainz 05": "ماينز", "Mainz": "ماينز", "1899 Hoffenheim": "هوفنهايم", "Hoffenheim": "هوفنهايم", "FC St. Pauli": "سانت باولي", "St. Pauli": "سانت باولي", "1. FC Heidenheim": "هايدنهايم", "Heidenheim": "هايدنهايم",
 "FC Koln": "كولن", "1. FC Köln": "كولن", "Hamburger SV": "هامبورج", "Hamburg": "هامبورج", "Holstein Kiel": "هولشتاين كيل", "VfL Bochum": "بوخوم",
 "Paris Saint Germain": "باريس سان جيرمان", "Paris Saint-Germain": "باريس سان جيرمان", "Marseille": "مارسيليا", "Olympique Marseille": "مارسيليا", "Monaco": "موناكو", "Lyon": "ليون", "Olympique Lyonnais": "ليون",
 "Lille": "ليل", "Nice": "نيس", "Lens": "لانس", "Rennes": "رين", "Strasbourg": "ستراسبورج", "Nantes": "نانت", "Toulouse": "تولوز", "Brest": "بريست", "Auxerre": "أوكسير", "Angers": "أنجيه", "Le Havre": "لو هافر",
 "Lorient": "لوريان", "Metz": "ميتز", "Paris FC": "باريس إف سي", "Reims": "ريمس", "Montpellier": "مونبلييه", "Saint Etienne": "سانت إتيان",
 "Al-Hilal": "الهلال", "Al-Nassr": "النصر", "Al-Ittihad": "الاتحاد", "Al-Shabab": "الشباب", "Al-Ettifaq": "الاتفاق", "Al-Taawoun": "التعاون", "Al-Fateh": "الفتح", "Al-Fayha": "الفيحاء",
 "Al-Khaleej": "الخليج", "Al-Raed": "الرائد", "Al-Okhdood": "الأخدود", "Al-Riyadh": "الرياض", "Damac": "ضمك", "Al-Qadsiah": "القادسية", "Al-Najma": "النجمة", "Neom SC": "نيوم", "Al-Kholood": "الخلود", "Al-Hazem": "الحزم",
 "Galatasaray": "جالاتا سراي", "Fenerbahce": "فنربخشة", "Fenerbahçe": "فنربخشة", "Besiktas": "بشيكتاش", "Beşiktaş": "بشيكتاش", "Trabzonspor": "طرابزون سبور", "Basaksehir": "باشاك شهير", "Istanbul Basaksehir": "باشاك شهير",
 "Samsunspor": "سامسون سبور", "Konyaspor": "قونيا سبور", "Kasimpasa": "قاسم باشا", "Rizespor": "ريزه سبور", "Caykur Rizespor": "ريزه سبور", "Antalyaspor": "أنطاليا سبور", "Alanyaspor": "ألانيا سبور",
 "Gaziantep FK": "غازي عنتاب", "Kocaelispor": "كوجالي سبور", "Eyupspor": "أيوب سبور", "Goztepe": "جوزتيبه", "Göztepe": "جوزتيبه", "Genclerbirligi": "جنجلربيرليجي", "Kayserispor": "قيصري سبور", "Fatih Karagumruk": "كاراجمروك", "Bodrum FK": "بودروم",
}
_ALLN = dict(_tan.ALL); _ALLN.update(_EXTRA)
# Saudi Al-Ahli must never get the Egyptian Ahly crest
_ALLN["Al-Ahli Jeddah"] = "الأهلي السعودي"; _ALLN["Al-Ahli Saudi FC"] = "الأهلي السعودي"
_CLS = {k: v for k, v in _TCA.items() if _tch(v)}
_own = [dict(rank=i+1, team=r[0], p=r[1]+r[2]+r[3], w=r[1], d=r[2], l=r[3], gf=r[4], ga=r[5], gd=r[4]-r[5], pts=r[1]*3+r[2]) for i, r in enumerate(TABLE_FULL)]
_LEAGUES = [("egypt", 233, "الدوري المصري"), ("pl", 39, "الدوري الإنجليزي"), ("laliga", 140, "الدوري الإسباني"), ("seriea", 135, "الدوري الإيطالي"),
            ("bundes", 78, "الدوري الألماني"), ("ligue1", 61, "الدوري الفرنسي"), ("saudi", 307, "الدوري السعودي"), ("turkey", 203, "الدوري التركي")]

_TJS = """<script>(function(){
var LG=__LG__,NM=__NM__,CL=__CL__,OWN=__OWN__,LIVE={'1H':1,'2H':1,ET:1,P:1,LIVE:1,HT:1,BT:1};
var cur=location.hash.replace('#','')||'egypt',DATA=null,TABS=null;
var st=document.createElement('style');st.textContent='.k247-on{--c:#22e55c;overflow:visible!important}.k247-l{--c:#ff2d2d}.k247-d{--c:#c3c8d0}.k247-on img{animation:k247c 1.3s ease-in-out infinite;border-radius:50%;padding:3px;box-sizing:border-box}@keyframes k247c{0%,100%{box-shadow:0 0 0 1px var(--c);transform:scale(var(--z1,1.15))}50%{box-shadow:0 0 0 var(--r,3px) var(--c),0 0 var(--g,12px) var(--g2,5px) var(--c);transform:scale(var(--z,1.3))}}@media(max-width:600px){.k247-on{--z1:1;--z:1.08;--r:2px;--g:7px;--g2:2px}}@media(prefers-reduced-motion:reduce){.k247-on img{animation:none;box-shadow:0 0 0 3px var(--c)}}@media(max-width:560px){.xs-h{display:none}}@keyframes k247p{0%{box-shadow:0 0 0 0 rgba(34,229,92,.7)}70%{box-shadow:0 0 0 9px rgba(34,229,92,0)}100%{box-shadow:0 0 0 0 rgba(34,229,92,0)}}';document.head.appendChild(st);
function esc(s){return String(s).replace(/[&<>]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c];});}
function ar(x){return NM[x]||x;}
var EN=false;try{EN=localStorage.getItem('k247lang')==='en'||/[?&]lang=en/.test(location.search);}catch(e){}
function crest(a){var s=CL[a];return s?'<img src="/assets/clubs/'+s+'.png" alt="" width="22" height="22" loading="lazy" decoding="async" style="width:22px;height:22px;object-fit:contain;vertical-align:middle;margin-left:6px">':'';}
function render(){
 var L=LG.filter(function(l){return l[0]===cur;})[0]||LG[0];cur=L[0];
 var tabs='<div class="lgbox" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:10px">'+LG.map(function(l){var on=l[0]===cur;return '<a href="#'+l[0]+'" data-k="'+l[0]+'" class="lgb'+(on?' lgb-on':'')+'" style="background-image:url(/assets/navbtn/lg-'+l[0]+'-'+(EN?'en':'ar')+'.webp?v=3)" aria-label="'+l[2]+'">'+l[2]+'</a>';}).join('')+'</div>';
 var rows=[];
 if(L[0]==='egypt'){rows=(DATA&&DATA.egypt_table&&DATA.egypt_table.length)?DATA.egypt_table:OWN;}
 else{rows=(TABS&&TABS[L[1]]&&TABS[L[1]].rows)||[];if(DATA&&window.K247L)rows=K247L.table(DATA,L[1],rows);}
 var pl={};((DATA&&DATA.fixtures)||[]).forEach(function(f){if(f.league_id===L[1]&&LIVE[f.status]){pl[f.home]=1;pl[f.away]=1;}});
 var upd=(L[0]==='egypt')?((DATA&&DATA.updated)||''):((TABS&&TABS[L[1]]&&TABS[L[1]].updated)||'');
 var h=tabs+'<h2 style="margin:6px 0 0;font-size:24px;font-weight:900;border-right:6px solid #d90f0f;padding-right:10px">جدول '+L[2]+'</h2>';
 if(!rows.length){h+='<p style="color:#bdbdbd;font-size:17px">جارٍ تجهيز الجدول… يتحدث تلقائيًا كل نصف ساعة.</p>';}
 else{h+='<div style="background:#18181b;border-radius:14px;padding:6px 10px;overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:15px;min-width:0"><thead><tr style="color:#b5b5b5"><th style="padding:8px">#</th><th style="padding:8px;text-align:start">الفريق</th><th>لعب</th><th>فاز</th><th>تعادل</th><th>خسر</th><th class="xs-h">له</th><th class="xs-h">عليه</th><th>الفارق</th><th>نقاط</th></tr></thead><tbody>'+
  rows.map(function(r){var on=r.live?' class="k247-on k247-'+r.live+'" title="'+(EN?'Playing now':'تلعب الآن')+'"':'';var a=ar(r.team);
   return '<tr style="border-top:1px solid #26262b;text-align:center"><td style="padding:8px">'+r.rank+'</td><td style="padding:8px;text-align:start;font-weight:800"'+on+'>'+crest(a)+esc(EN?r.team:a)+'</td><td>'+r.p+'</td><td>'+r.w+'</td><td>'+r.d+'</td><td>'+r.l+'</td><td class="xs-h">'+r.gf+'</td><td class="xs-h">'+r.ga+'</td><td dir="ltr">'+(r.gd>0?'+':'')+r.gd+'</td><td style="font-weight:900;color:#fff">'+r.pts+'</td></tr>';}).join('')+'</tbody></table></div>';
  h+='<div style="color:#8a8a8a;font-size:13px;font-weight:700">'+(upd?('آخر تحديث: '+esc(upd)+' بتوقيت القاهرة • '):'')+'الشعار النابض = الفريق يلعب الآن (أخضر: فائز، أحمر: خاسر، رمادي: متعادل)</div>';}
 document.getElementById('tb-box').innerHTML=h;if(window.__k247lastcur!==cur){window.__k247lastcur=cur;var sc=document.querySelector('#tb-box div[style*="overflow-x"]');if(sc)sc.scrollLeft=0;}
 Array.prototype.forEach.call(document.querySelectorAll('#tb-box a[data-k]'),function(a){a.onclick=function(e){e.preventDefault();cur=a.getAttribute('data-k');history.replaceState(null,'','#'+cur);render();};});
}
function load(){
 (window.K247L?K247L.get():fetch('/live/data.json?t='+Date.now()).then(function(r){return r.json();})).then(function(d){DATA=d;render();}).catch(function(){render();});
 fetch('/live/tables.json?t='+Date.now()).then(function(r){return r.json();}).then(function(d){TABS=d.leagues||{};render();}).catch(function(){});
}
load();setInterval(load,30000);
})();</script>"""
_TJS = (_TJS.replace('__LG__', _tj.dumps([[k, i, n] for k, i, n in _LEAGUES], ensure_ascii=False))
        .replace('__NM__', _tj.dumps(_ALLN, ensure_ascii=False)).replace('__CL__', _tj.dumps(_CLS, ensure_ascii=False))
        .replace('__OWN__', _tj.dumps(_own, ensure_ascii=False)))
_tin = '<div style="display: flex; flex-direction: column; gap: 18px"><div id="tb-box" style="display: flex; flex-direction: column; gap: 16px"><p style="color:#bdbdbd">جارٍ التحميل…</p></div></div><script src="/assets/live-core.js?v=1"></script>' + _TJS
_thtml = page_shell('جداول الدوريات الكبرى', 'جداول الدوريات الكبرى: المصري والإنجليزي والإسباني والإيطالي والألماني والفرنسي والسعودي والتركي | Kora247',
                    'ترتيب الدوريات الكبرى لحظة بلحظة مع شعار نابض لكل فريق يلعب الآن.', 'جداول الدوريات الكبرى', _tin)
_thtml = _thtml.replace('<link rel="canonical" href="https://kora247.online/">', '<link rel="canonical" href="https://kora247.online/tables.html">')
open(f'{SITE}/tables.html', 'w', encoding='utf-8').write(_thtml)
print('tables page built')
