# Executed by build.py before legal.py: the live scores page (data in /live/data.json, refreshed by GitHub Actions).
LIVE_JS = r"""<script>
(function(){
var TOP={233:'الدوري المصري',714:'كأس مصر',895:'كأس الرابطة المصرية',12:'دوري أبطال أفريقيا',20:'الكونفدرالية الأفريقية',2:'دوري أبطال أوروبا',3:'الدوري الأوروبي',39:'الدوري الإنجليزي',48:'كأس الرابطة الإنجليزية',45:'كأس الاتحاد الإنجليزي',143:'كأس ملك إسبانيا',137:'كأس إيطاليا',81:'كأس ألمانيا',66:'كأس فرنسا',140:'الدوري الإسباني',135:'الدوري الإيطالي',78:'الدوري الألماني',61:'الدوري الفرنسي',307:'الدوري السعودي',203:'الدوري التركي',6:'كأس أمم أفريقيا',1:'كأس العالم',29:'تصفيات أفريقيا لكأس العالم',10:'مباريات ودية دولية'};
var ORDER=[233,714,895,12,20,6,29,1,2,3,39,48,45,140,143,135,137,78,81,61,66,307,203,10];
var AR={'Al Ahly':'الأهلي','Zamalek SC':'الزمالك','Zamalek':'الزمالك','Pyramids FC':'بيراميدز','Al Masry':'المصري','Ismaily SC':'الإسماعيلي','Smouha SC':'سموحة','Future FC':'مودرن سبورت','Modern Sport FC':'مودرن سبورت','ZED FC':'زد','Ceramica Cleopatra':'سيراميكا كليوباترا','ENPPI':'إنبي','Al Ittihad':'الاتحاد السكندري','El Gouna FC':'الجونة','Ghazl El Mehalla':'غزل المحلة','El Mokawloon':'المقاولون العرب','Arab Contractors':'المقاولون العرب','National Bank of Egypt':'البنك الأهلي','Petrojet':'بتروجت','Pharco':'فاركو','Tala\'ea El Gaish':'طلائع الجيش','Haras El Hodood':'حرس الحدود','Wadi Degla':'وادي دجلة','Kahrabaa Ismailia':'كهرباء الإسماعيلية','Petrol Asyut':'بترول أسيوط','Abo Qair Semads':'أبو قير للأسمدة','Egypt':'مصر','Liverpool':'ليفربول','Manchester City':'مانشستر سيتي','Real Madrid':'ريال مدريد','Barcelona':'برشلونة','Arsenal':'أرسنال','Chelsea':'تشيلسي','Manchester United':'مانشستر يونايتد','Bayern München':'بايرن ميونخ','Paris Saint Germain':'باريس سان جيرمان','Inter':'إنتر','AC Milan':'ميلان','Juventus':'يوفنتوس','Al-Hilal Saudi FC':'الهلال','Al-Nassr':'النصر','Al-Ittihad FC':'الاتحاد','Trabzonspor':'طرابزون سبور','Al-Fateh':'الفتح','Al-Qadisiyah FC':'القادسية','Al Kholood':'الخلود','Al-Ahli Jeddah':'الأهلي السعودي','Al-Ittihad FC':'الاتحاد','Al-Shabab':'الشباب','Al-Ettifaq':'الاتفاق','Al-Taawoun':'التعاون','Al Fayha':'الفيحاء','Al-Raed':'الرائد','Al-Khaleej':'الخليج','Al-Riyadh':'الرياض','Damac':'ضمك','Al-Okhdood':'الأخدود','Al Hazm':'الحزم','Al-Najma':'النجمة','NEOM':'نيوم','Fenerbahçe':'فنربخشة','Galatasaray':'غلطة سراي','Beşiktaş':'بشكتاش','Sevilla':'إشبيلية','Elche':'إلتشي','Atletico Madrid':'أتلتيكو مدريد','Valencia':'فالنسيا','Villarreal':'فياريال','Real Betis':'ريال بيتيس','Athletic Club':'أتلتيك بلباو','Real Sociedad':'ريال سوسيداد','Girona':'جيرونا','Napoli':'نابولي','AS Roma':'روما','Lazio':'لاتسيو','Atalanta':'أتالانتا','Fiorentina':'فيورنتينا','Udinese':'أودينيزي','Frosinone':'فروزينوني','Bologna':'بولونيا','Torino':'تورينو','Borussia Dortmund':'بوروسيا دورتموند','Bayer Leverkusen':'باير ليفركوزن','RB Leipzig':'لايبزيج','FC Schalke 04':'شالكه','Hamburger SV':'هامبورج','Eintracht Frankfurt':'آينتراخت فرانكفورت','VfB Stuttgart':'شتوتجارت','Marseille':'مارسيليا','Lyon':'ليون','Monaco':'موناكو','Lille':'ليل','Toulouse':'تولوز','Auxerre':'أوكسير','Nice':'نيس','Lens':'لانس','Tottenham':'توتنهام','Newcastle':'نيوكاسل','Aston Villa':'أستون فيلا','West Ham':'وست هام','Everton':'إيفرتون','Brighton':'برايتون','Nottingham Forest':'نوتنجهام فورست','Wolves':'وولفرهامبتون','Crystal Palace':'كريستال بالاس','Fulham':'فولهام','Brentford':'برينتفورد','Bournemouth':'بورنموث','Leeds':'ليدز','Sunderland':'سندرلاند','Burnley':'بيرنلي','Wydad AC':'الوداد','Raja Casablanca':'الرجاء','Esperance Tunis':'الترجي','Mamelodi Sundowns':'صن داونز','CR Belouizdad':'شباب بلوزداد','Al Hilal Omdurman':'الهلال السوداني'};
var ST={NS:'لم تبدأ',TBD:'لم يحدد',FT:'انتهت',AET:'انتهت بعد الأشواط الإضافية',PEN:'انتهت بركلات الترجيح',HT:'بين الشوطين',PST:'مؤجلة',CANC:'ملغاة',ABD:'متوقفة',SUSP:'متوقفة',INT:'متوقفة',BT:'استراحة',P:'ركلات الترجيح',LIVE:'مباشر'};
var LIVE={'1H':1,'2H':1,ET:1,P:1,LIVE:1,HT:1,BT:1};
(function(){var st=document.createElement('style');st.textContent='.k247-dot{display:inline-block;width:10px;height:10px;border-radius:50%;background:#22e55c;margin-left:8px;vertical-align:middle;animation:k247p 1.4s infinite}@keyframes k247p{0%{box-shadow:0 0 0 0 rgba(34,229,92,.75)}70%{box-shadow:0 0 0 9px rgba(34,229,92,0)}100%{box-shadow:0 0 0 0 rgba(34,229,92,0)}}';document.head.appendChild(st);})();
var PL={};var k0=document.createElement('style');k0.textContent='.k247-on{--c:#22e55c;overflow:visible!important}.k247-l{--c:#ff2d2d}.k247-d{--c:#c3c8d0}.k247-on img{animation:k247c 1.3s ease-in-out infinite;border-radius:50%;padding:3px;box-sizing:border-box}@keyframes k247c{0%,100%{box-shadow:0 0 0 1px var(--c);transform:scale(var(--z1,1.15))}50%{box-shadow:0 0 0 var(--r,3px) var(--c),0 0 var(--g,12px) var(--g2,5px) var(--c);transform:scale(var(--z,1.3))}}@media(max-width:600px){.k247-on{--z1:1;--z:1.08;--r:2px;--g:7px;--g2:2px}}@media(prefers-reduced-motion:reduce){.k247-on img{animation:none;box-shadow:0 0 0 3px var(--c)}}';document.head.appendChild(k0);
AR=Object.assign(AR,__EXTRA__);var SUF=__SUF__;
var NM={};function n(x){x=String(x==null?'':x);if(AR[x])return AR[x];for(var k in SUF){if(x.length>k.length&&x.slice(-k.length)===k){var b=x.slice(0,-k.length);if(AR[b])return AR[b]+SUF[k];}}if(NM[x]&&!EN)return NM[x];return x;}
var EN=false;try{EN=localStorage.getItem('k247lang')==='en'||/[?&]lang=en/.test(location.search);}catch(e){}
function tle(raw){var a=n(raw);return tl(a,EN?raw:null);}
var CL=__CLUBS__;function tl(x,lab){var s=CL[x];if(!s){for(var k in SUF){if(x.length>k.length&&x.slice(-k.length)===k){s=CL[x.slice(0,-k.length)];break;}}}if(!s){for(var k in SUF){var sx=SUF[k];if(x.length>sx.length&&x.slice(-sx.length)===sx){s=CL[x.slice(0,-sx.length)];if(s)break;}}}return (s?'<img src="/assets/clubs/'+s+'.png" alt="" width="22" height="22" loading="lazy" decoding="async" style="width:22px;height:22px;object-fit:contain;vertical-align:middle;margin-left:6px">':'')+esc(lab==null?x:lab);}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
var KMI={};fetch('/live/matches/index.json?t='+Date.now()).then(function(r){return r.json();}).then(function(a){a.forEach(function(m){KMI[m.id]=1;});load();}).catch(function(){});
function row(f){var live=LIVE[f.status],sc=(f.gh==null?'–':f.gh)+' : '+(f.ga==null?'–':f.ga);
 var st=live?(f.status==='HT'?'بين الشوطين':'⏱ '+(f.elapsed||'')+"'"):(ST[f.status]||f.status);
 if(f.status==='NS')st=f.time;
 return '<div style="display:grid;grid-template-columns:1fr auto 1fr auto;gap:10px;align-items:center;padding:12px 14px;border-top:1px solid #26262b">'+
 '<span style="font-weight:800;text-align:right">'+tle(f.home)+'</span>'+
 '<span dir="ltr" style="unicode-bidi:isolate;font-weight:900;font-size:18px;min-width:64px;text-align:center;'+(live?'color:#ff4d4d':'')+'">'+esc(f.ga==null?'–':f.ga)+' : '+esc(f.gh==null?'–':f.gh)+'</span>'+
 '<span style="font-weight:800;text-align:left">'+tle(f.away)+'</span>'+
 '<span style="font-size:13px;color:'+(live?'#ff4d4d':'#9a9a9a')+';font-weight:700;min-width:70px;text-align:left">'+esc(st)+(KMI[f.id]?'<a href="/match.html?id='+f.id+'" style="display:block;color:#ff7a7a;font-weight:900;text-decoration:underline;margin-top:3px">الأحداث والأرقام</a>':'')+'</span></div>';}
var prev=null,snd=false,SC=false;try{SC=!!(navigator.standalone||matchMedia('(display-mode: standalone)').matches||sessionStorage.getItem('k247_app'));}catch(x){}try{snd=localStorage.getItem('k247_snd')==='1'||(SC&&localStorage.getItem('k247_snd')!=='0');}catch(x){}
var A={goal:new Audio('/assets/sounds/app/goal.mp3'),ht:new Audio('/assets/sounds/app/whistle_start.mp3'),ft:new Audio('/assets/sounds/app/whistle_end.mp3')};
function play(k,t){if(snd&&(t||!SC)){try{A[k].muted=false;A[k].currentTime=0;A[k].play();}catch(x){}}}
function sbtn(){var b=document.getElementById('snd-btn');if(b)b.textContent=snd?'🔊 الأصوات مفعّلة (اضغط للإيقاف)':'🔈 فعّل صوت الأهداف وصافرة الحكم';}
window.k247Snd=function(){unlock();snd=!snd;try{localStorage.setItem('k247_snd',snd?'1':'0');}catch(x){}sbtn();if(snd)play('ft',1);};
function events(d){var now={};(d.fixtures||[]).forEach(function(f){if(!TOP[f.league_id])return;now[f.id]=f;
 var o=prev&&prev[f.id];if(!o)return;
 var g0=(o.gh||0)+(o.ga||0),g1=(f.gh||0)+(f.ga||0);
 if(g1>g0)play('goal');
 else if(f.status!==o.status){if(f.status==='HT')play('ht');else if(f.status==='FT'||f.status==='AET'||f.status==='PEN')play('ft');}
});prev=now;}
function load(){(window.K247L?K247L.get():fetch('/live/data.json?t='+Date.now()).then(function(r){return r.json();})).then(function(d){NM=d.names||{};events(d);
 var box=document.getElementById('live-box'),tb=document.getElementById('live-table'),up=document.getElementById('live-up');
 up.textContent=d.updated?('آخر تحديث: '+d.updated+' بتوقيت القاهرة'):'جارٍ تجهيز البيانات…';
 var g={};(d.fixtures||[]).forEach(function(f){if(TOP[f.league_id]){(g[f.league_id]=g[f.league_id]||[]).push(f);}});
 function ph(f){return LIVE[f.status]?0:/^(FT|AET|PEN|AWD|WO)$/.test(f.status)?3:/^(PST|CANC|ABD)$/.test(f.status)?2:1;}
 function mp(id){return Math.min.apply(null,g[id].map(ph));}
 var OD=ORDER.filter(function(id){return g[id];});OD.forEach(function(id){g[id].sort(function(a,b){return ph(a)-ph(b)||(ph(a)===3?-1:1)*String(a.time).localeCompare(String(b.time));});});
 OD=OD.map(function(id,i){return [mp(id),i,id];}).sort(function(a,b){return a[0]-b[0]||a[1]-b[1];}).map(function(x){return x[2];});
 var h='';OD.forEach(function(id){h+='<div style="background:#17171a;border:1px solid #2a2a2e;border-radius:14px;overflow:hidden"><div style="background:#d90f0f;color:#fff;font-weight:900;padding:10px 14px">'+TOP[id]+'</div>'+g[id].map(row).join('')+'</div>';});
 box.innerHTML=h||'<p style="color:#bdbdbd;font-size:17px">لا توجد مباريات للبطولات الكبرى اليوم.</p>';
 PL={};(d.fixtures||[]).forEach(function(f){if(f.league_id===233&&LIVE[f.status]){PL[n(f.home)]=1;PL[n(f.away)]=1;}});
 var t=(d.egypt_table&&d.egypt_table.length)?d.egypt_table:OWN;
 if(t.length){tb.innerHTML='<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:15px"><thead><tr style="color:#b5b5b5"><th style="padding:8px">#</th><th style="padding:8px;text-align:right">الفريق</th><th>لعب</th><th>فاز</th><th>تعادل</th><th>خسر</th><th class="xs-h">له</th><th class="xs-h">عليه</th><th>الفارق</th><th>نقاط</th></tr></thead><tbody>'+
  t.map(function(r){return '<tr style="border-top:1px solid #26262b;text-align:center"><td style="padding:8px">'+r.rank+'</td><td style="padding:8px;text-align:right;font-weight:800"'+(r.live?' class="k247-on k247-'+r.live+'" title="تلعب الآن"':'')+'>'+tle(r.team)+'</td><td>'+r.p+'</td><td>'+r.w+'</td><td>'+r.d+'</td><td>'+r.l+'</td><td class="xs-h">'+r.gf+'</td><td class="xs-h">'+r.ga+'</td><td dir="ltr">'+(r.gd>0?'+':'')+r.gd+'</td><td style="font-weight:900;color:#ff7a7a">'+r.pts+'</td></tr>';}).join('')+'</tbody></table></div>';}
 else{var hh=document.getElementById('live-th');if(hh)hh.style.display='none';}
}).catch(function(){});}
sbtn();load();setInterval(load,30000);
function toast(t){var d=document.createElement('div');d.textContent=t;d.style.cssText='position:fixed;left:50%;bottom:30px;transform:translateX(-50%);background:#d90f0f;color:#fff;font:900 20px Cairo,sans-serif;padding:14px 26px;border-radius:999px;z-index:9999;box-shadow:0 8px 22px rgba(0,0,0,.6)';document.body.appendChild(d);setTimeout(function(){d.remove();},2600);}
function unlock(){['goal','ht','ft'].forEach(function(k){try{var a=A[k];a.muted=true;var pr=a.play();if(pr&&pr.then)pr.then(function(){if(a.muted){a.pause();a.currentTime=0;a.muted=false;}}).catch(function(){a.muted=false;});}catch(x){}});}
window.k247Test=function(){unlock();snd=true;try{localStorage.setItem('k247_snd','1');}catch(x){}sbtn();
 setTimeout(function(){toast('⚽ جووول! (تجربة)');play('goal',1);},700);
 setTimeout(function(){toast('⏸ نهاية الشوط الأول (تجربة)');play('ht',1);},4000);
 setTimeout(function(){toast('🏁 نهاية المباراة (تجربة)');play('ft',1);},8000);};
if(/[?&]test/.test(location.search)){var tb=document.createElement('button');tb.textContent='🔔 جرّب أصوات الجون والصافرة';tb.className='b3d';tb.style.cssText='font-family:inherit;font-weight:800;font-size:16px;padding:12px 20px;border-radius:999px;border:0;cursor:pointer';tb.onclick=window.k247Test;var sb=document.getElementById('snd-btn');sb.parentNode.appendChild(tb);}
})();
</script>"""
import json as _json
_own = [dict(rank=i+1, team=r[0], p=r[1]+r[2]+r[3], w=r[1], d=r[2], l=r[3], gf=r[4], ga=r[5], gd=r[4]-r[5], pts=r[1]*3+r[2]) for i, r in enumerate(TABLE_FULL)]
from clubs import CLUB_AR as _CA, NAT as _NAT, has as _ch
import sys as _sys; _sys.path.insert(0, '/home/claude/gen')
import ar_names as _an
LIVE_JS = LIVE_JS.replace("__EXTRA__", _json.dumps(_an.ALL, ensure_ascii=False), 1).replace("__SUF__", _json.dumps(_an.SUFFIX, ensure_ascii=False), 1)
LIVE_JS = LIVE_JS.replace("__CLUBS__", _json.dumps({k: v for k, v in {**_CA, **_NAT}.items() if _ch(v)}, ensure_ascii=False), 1)
LIVE_JS = LIVE_JS.replace("var TOP=", "var OWN=" + _json.dumps(_own, ensure_ascii=False) + ";\nvar TOP=", 1)
_inner = ('<div style="display: flex; flex-direction: column; gap: 22px">'
          '<div><a href="matches.html" class="b3d" style="text-decoration:none;display:inline-block;font-weight:900;font-size:17px;padding:12px 24px">أحداث وأرقام كل المباريات</a></div>'
          '<div style="display: flex; flex-wrap: wrap; gap: 12px; align-items: center; justify-content: space-between"><div id="live-up" style="color: #9a9a9a; font-size: 14px"></div><button id="snd-btn" onclick="k247Snd()" class="n3d" style="font-family: inherit; font-weight: 800; font-size: 15px; padding: 10px 16px; border-radius: 999px; border: 0; cursor: pointer"></button></div>'
          '<div id="live-box" style="display: flex; flex-direction: column; gap: 16px"></div>'
          '<h2 id="live-th" style="margin: 10px 0 0; font-size: 24px; font-weight: 900; border-right: 6px solid #d90f0f; padding-right: 10px">جدول الدوري المصري الممتاز</h2>'
          '<div id="live-table"></div></div><script src="/assets/live-core.js?v=1"></script>' + LIVE_JS)
open(f'{SITE}/live.html', 'w', encoding='utf-8').write(nav_href(page_shell('__none__', 'مباريات اليوم والنتائج المباشرة | Kora247', 'نتائج مباريات اليوم لحظة بلحظة في الدوري المصري والبطولات العالمية، وجدول ترتيب الدوري المصري.', 'مباريات اليوم والنتائج المباشرة', _inner), 'live.html'))
print('live page built')

# (24 Dec 2026) the pulsing green dot is now the crest itself: rows with live:1 in data.json (tools/live_tables.py) get class k247-on in egypt-live.js, live.html and tables.html.
import os as _osp
if _osp.path.exists(f'{SITE}/assets/pulse.js'): _osp.remove(f'{SITE}/assets/pulse.js')
