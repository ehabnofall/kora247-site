var CLUBS=[{"e": "Al Ahly", "s": "ahly", "a": "الأهلي"}, {"e": "Zamalek SC", "s": "zamalek", "a": "الزمالك"}, {"e": "Pyramids FC", "s": "pyramids", "a": "بيراميدز"}, {"e": "Egypt", "s": "egypt", "a": "منتخب مصر"}, {"e": "AL Masry", "s": "masry", "a": "المصري"}, {"e": "Al Ittihad", "s": "ittihad", "a": "الاتحاد السكندري"}, {"e": "Ceramica Cleopatra", "s": "ceramica", "a": "سيراميكا"}, {"e": "Future FC", "s": "modern-sport", "a": "مودرن سبورت"}, {"e": "Enppi", "s": "enppi", "a": "إنبي"}, {"e": "Masr", "s": "zed", "a": "زد"}, {"e": "El Mokawloon", "s": "mokawloon", "a": "المقاولون العرب"}, {"e": "National Bank of Egypt", "s": "nbe", "a": "البنك الأهلي"}, {"e": "Smouha SC", "s": "smouha", "a": "سموحة"}, {"e": "Ghazl El Mehalla", "s": "ghazl-mahalla", "a": "غزل المحلة"}, {"e": "Wadi Degla", "s": "wadi-degla", "a": "وادي دجلة"}, {"e": "Olympic El Qanah", "s": "canal", "a": "القناة"}, {"e": "El Geish", "s": "talaea-elgaish", "a": "طلائع الجيش"}, {"e": "Abu Qair Semad", "s": "abuqir", "a": "أبو قير للأسمدة"}, {"e": "Petrojet", "s": "montakhab-suez", "a": "منتخب السويس"}, {"e": "Asyut Petrol", "s": "petrol-asyut", "a": "بترول أسيوط"}, {"e": "El Gouna FC", "s": "gouna", "a": "الجونة"}];
/* Kora247 phone app (28 Dec 2026). One page: my club, matches, news, table, more. All data = the site's own files. No predictions, ever. */
(function(){
var A={ahly:1},K='k247app',D=null,L=null,N=null,X={},R=null,timer=0,q=location.search;
try{var av=q.match(/[?&]a=(\d)/);if(av)sessionStorage.setItem('k247_android',av[1]);sessionStorage.setItem('k247_app','1');}catch(e){}
var DROID=0;try{DROID=+sessionStorage.getItem('k247_android')||0;}catch(e){}
var NATIVE=DROID>1;   /* the Android app gets its alerts itself (Firebase); nothing from the browser */
var P;try{P=JSON.parse(localStorage.getItem(K)||'null');}catch(e){}
P=P&&P.f?P:null;
var KIND=[['g','⚽ الأهداف'],['l','👕 التشكيل'],['b','⏰ قبل الماتش'],['s','🏁 البداية والنهاية'],['n','📰 الأخبار']];
var LG={233:'الدوري المصري',714:'كأس مصر',895:'كأس الرابطة',12:'دوري أبطال أفريقيا',20:'الكونفدرالية الأفريقية',2:'دوري أبطال أوروبا',3:'الدوري الأوروبي',39:'الدوري الإنجليزي',48:'كأس الرابطة الإنجليزية',45:'كأس الاتحاد الإنجليزي',143:'كأس ملك إسبانيا',137:'كأس إيطاليا',81:'كأس ألمانيا',66:'كأس فرنسا',140:'الدوري الإسباني',135:'الدوري الإيطالي',78:'الدوري الألماني',61:'الدوري الفرنسي',307:'الدوري السعودي',203:'الدوري التركي',6:'كأس أمم أفريقيا',1:'كأس العالم',29:'تصفيات كأس العالم',10:'مباراة ودية'};
var ON=['1H','HT','2H','ET','BT','P','LIVE','INT','SUSP'],DONE=['FT','AET','PEN','AWD','WO'];
var v=document.getElementById('v'),nav=document.getElementById('nav');
function has(a,x){return a.indexOf(x)>=0;}
function e(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function ar(n){return String(n).replace(/\d/g,function(c){return '٠١٢٣٤٥٦٧٨٩'[c];});}
function j(u){return fetch(u+(u.indexOf('?')<0?'?':'&')+'t='+Math.floor(Date.now()/20000),{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json();});}
function save(){try{localStorage.setItem(K,JSON.stringify(P));}catch(x){}if(NATIVE)tellSoon();else sync();}
/* clubs */
var C={};CLUBS.forEach(function(c){C[c.s]=c;C[c.e]=c;});
function nm(t){return C[t]?C[t].a:(D&&D.names&&D.names[t])||(L&&L.names&&L.names[t])||t;}
function im(t,z){var c=C[t],s=c?'/m/c/'+c.s+'.webp':null;if(!s){var x=(D&&D.crests&&D.crests[t])||(L&&L.crest&&L.crest[t]);s=x?'/assets/clubs/'+x+'.png':null;}return s?'<img src="'+s+'" alt="" loading="lazy">':'<img alt="" src="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 24 24%27%3E%3Cpath d=%27M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z%27 fill=%27%23b9bec9%27/%3E%3C/svg%3E">';}
/* one shape for every match: {id,ts,h,a,st,gh,ga,l,min,v} */
function all(){var o={};
 ((L&&L.m)||[]).forEach(function(r){o[r[0]]={id:r[0],ts:r[1],h:r[2],a:r[3],st:r[4],gh:r[5],ga:r[6],l:r[7],v:r[8]};});
 if(D){((D.egypt_round||{}).matches||[]).forEach(function(r){var x=o[r.id]||(o[r.id]={id:r.id,l:233});x.ts=r.ts;x.h=r.home;x.a=r.away;x.st=r.status;x.gh=r.gh;x.ga=r.ga;x.min=r.elapsed;});
  var d=String(D.updated).slice(0,10).split('-');(D.fixtures||[]).forEach(function(r){if(!LG[r.league_id]||(r.league_id===10&&/U\d\d/.test(r.home+r.away)))return;var x=o[r.id]||(o[r.id]={id:r.id}),t=r.time.split(':');if(!x.ts)x.ts=Date.UTC(+d[0],d[1]-1,+d[2],+t[0]-2,+t[1])/1000;x.h=r.home;x.a=r.away;x.st=r.status;x.gh=r.gh;x.ga=r.ga;x.min=r.elapsed;x.l=r.league_id;});}
 return Object.keys(o).map(function(k){return o[k];}).filter(function(m){return m.st!=='CANC'&&m.st!=='PST';}).sort(function(a,b){return a.ts-b.ts||a.id-b.id;});}
function egy(m){return has([233,714,895,12,20,6,29,1,10],m.l);}
function side(m){return egy(m)?[C[m.h]&&C[m.h].s,C[m.a]&&C[m.a].s].filter(Boolean):[];}
function mine(m,s){return has(side(m),s);}
function clock(ts){var d=new Date(ts*1000),h=d.getHours();return [ar((h%12||12)+':'+('0'+d.getMinutes()).slice(-2)),h<12?'صباحًا':'مساءً'];}
function dayKey(ts){var d=new Date(ts*1000);return d.getFullYear()+'-'+d.getMonth()+'-'+d.getDate();}
function dayName(ts){var n=new Date(),k=dayKey(ts),t=n.getTime()/1000;if(k===dayKey(t))return 'اليوم';if(k===dayKey(t+86400))return 'غدًا';if(k===dayKey(t-86400))return 'أمس';return new Date(ts*1000).toLocaleDateString('ar-EG',{weekday:'long',day:'numeric',month:'long'});}
function state(m){return has(ON,m.st)?1:has(DONE,m.st)?2:0;}
function phase(m){return m.st==='HT'?'استراحة':m.st==='P'?'ركلات الترجيح':m.min?'الدقيقة '+ar(m.min):'مباشر';}
function left(ts){var s=Math.max(0,Math.floor(ts-Date.now()/1000)),d=Math.floor(s/86400),h=Math.floor(s/3600)%24,m=Math.floor(s/60)%60;return d>1?'باقي '+ar(d)+(d<11?' أيام':' يومًا'):d===1?'باقي يوم و'+ar(h)+' ساعة':'باقي '+ar(h+':'+('0'+m).slice(-2)+':'+('0'+s%60).slice(-2));}
function hero(m,cap){var s=state(m),c=clock(m.ts);
 return '<button class="hero" data-go="match/'+m.id+'"><small'+(s===1?' class="lv"':'')+'>'+(s===1?'<i class="dot"></i>'+phase(m):cap||dayName(m.ts))+'</small><div class="vs"><span>'+im(m.h)+e(nm(m.h))+'</span><span class="mid">'+(s?'<b>'+(m.gh||0)+' - '+(m.ga||0)+'</b><i>'+(s===2?'انتهت':'')+'</i>':'<b>'+c[0]+'</b><i>'+c[1]+'</i><em data-left="'+m.ts+'">'+left(m.ts)+'</em>')+'</span><span>'+im(m.a)+e(nm(m.a))+'</span></div><div class="hf">'+e(LG[m.l]||'')+' • '+dayName(m.ts)+'</div></button>';}
function row(m){var s=state(m),c=clock(m.ts);return '<button class="m" data-go="match/'+m.id+'"><span>'+im(m.h)+e(nm(m.h))+'</span><b class="'+(s===1?'on':'')+'">'+(s?(m.gh||0)+' - '+(m.ga||0)+'<i>'+(s===2?'انتهت':m.st==='HT'?'استراحة':m.min?ar(m.min)+'′':'مباشر')+'</i>':c[0]+'<i>'+c[1]+'</i>')+'</b><span>'+im(m.a)+e(nm(m.a))+'</span></button>';}
function list(ms){return '<div class="card">'+ms.map(row).join('')+'</div>';}
function newsRow(n){return '<a class="card nw" href="/news/'+n.i+'.html">'+(n.p?'<img src="/'+e(n.p)+'" alt="" loading="lazy">':'')+'<span>'+e(n.t)+'<small>'+e(n.d)+'</small></span></a>';}
function no(t){return '<div class="card no">'+t+'</div>';}
/* screens */
var S={};
S.team=function(){var c=C[P.main],ms=all().filter(function(m){return mine(m,P.main);}),now=Date.now()/1000,live=ms.filter(function(m){return state(m)===1;})[0],next=ms.filter(function(m){return !state(m)&&m.ts>now-7200;})[0],last=ms.filter(function(m){return state(m)===2;}).pop();
 var h=live?hero(live):next?hero(next,'مباراة '+c.a+' القادمة'):no('لم يُعلن موعد المباراة القادمة بعد');
 var t=((D&&D.egypt_table)||[]).filter(function(r){return r.team===c.e;})[0];
 if(t)h+='<div class="stats"><span><b>'+ar(t.rank)+'</b>المركز</span><span><b>'+ar(t.pts)+'</b>نقطة</span><span><b>'+ar(t.p)+'</b>لعب</span><span><b>'+ar(t.gf)+'</b>هدف</span></div>';
 if(last)h+='<h2>آخر نتيجة</h2>'+list([last]);
 var o=Object.keys(P.f).filter(function(s){return s!==P.main;}),om=all().filter(function(m){return !mine(m,P.main)&&o.some(function(s){return mine(m,s);})&&m.ts>now-36*3600&&m.ts<now+6*86400;}).slice(0,6);
 if(om.length)h+='<h2>فرقك الأخرى</h2>'+list(om);
 var ns=(N||[]).filter(function(n){return has(n.c||[],P.main);}).slice(0,12);
 h+='<h2>أخبار '+e(c.a)+'</h2>'+(ns.length?ns.map(newsRow).join(''):no(N?'لا توجد أخبار جديدة الآن':'لحظة واحدة…'));return h;};
var MD='today';
S.matches=function(){var ms=all(),now=Date.now()/1000,h='<div class="chips">'+[['past','أمس'],['today','اليوم'],['next','غدًا'],['my','مباريات فرقي'],['egy','الدوري المصري']].map(function(x){return '<button data-md="'+x[0]+'" class="'+(MD===x[0]?'on':'')+'">'+x[1]+'</button>';}).join('')+'</div>';
 var f=MD==='my'?ms.filter(function(m){return side(m).some(function(s){return s in P.f;})&&m.ts>now-9*86400;}):MD==='egy'?ms.filter(function(m){return m.l===233&&m.ts>now-4*86400;}):ms.filter(function(m){return dayKey(m.ts)===dayKey(now+(MD==='past'?-86400:MD==='next'?86400:0));});
 if(!f.length)return h+no(D?'لا توجد مباريات هنا الآن':'لحظة واحدة…');
 var g={},o=[];f.forEach(function(m){var k=MD==='my'||MD==='egy'?dayName(m.ts):(LG[m.l]||'');if(!g[k]){g[k]=[];o.push(k);}g[k].push(m);});
 if(MD!=='my'&&MD!=='egy'){var ord=Object.keys(LG);o.sort(function(a,b){var x=g[a][0].l,y=g[b][0].l,z=[233,714,895,12,20,6,29,1];x=has(z,x)?z.indexOf(x):20+ord.indexOf(''+x);y=has(z,y)?z.indexOf(y):20+ord.indexOf(''+y);return x-y;});}
 return h+o.map(function(k){return '<div class="day">'+e(k)+'</div>'+list(g[k]);}).join('');};
var NF='my',NC=20;
S.news=function(){var h='<div class="chips"><button data-nf="my" class="'+(NF==='my'?'on':'')+'">فرقي</button><button data-nf="all" class="'+(NF==='all'?'on':'')+'">كل الأخبار</button>'+Object.keys(P.f).map(function(s){return '<button data-nf="'+s+'" class="'+(NF===s?'on':'')+'">'+e(C[s].a)+'</button>';}).join('')+'</div>';
 if(!N)return h+no('لحظة واحدة…');
 var f=N.filter(function(n){return NF==='all'||(n.c||[]).some(function(s){return NF==='my'?s in P.f:s===NF;});});
 return h+(f.slice(0,NC).map(newsRow).join('')||no('لا توجد أخبار هنا الآن'))+(f.length>NC?'<button class="btn" data-more="1">المزيد من الأخبار</button>':'');};
S.table=function(){var t=(D&&D.egypt_table)||[];if(!t.length)return no('لحظة واحدة…');
 return '<h1>الدوري المصري</h1><p class="g">الترتيب يتحدّث مع كل هدف</p><div class="card"><table><tr><th></th><th></th><th>لعب</th><th>الفارق</th><th>نقاط</th></tr>'+t.map(function(r){var c=C[r.team],gd=r.gd>0?'+'+r.gd:r.gd;return '<tr class="'+(c&&c.s in P.f?'me':'')+'"><td>'+ar(r.rank)+'</td><td class="t"><span>'+im(r.team)+e(nm(r.team))+(r.live?'<i class="dot"></i>':'')+'</span></td><td>'+ar(r.p)+'</td><td dir="ltr">'+ar(gd)+'</td><td>'+ar(r.pts)+'</td></tr>';}).join('')+'</table></div><a class="btn" href="/tables.html">جداول الدوريات الكبرى</a>';};
S.match=function(id){var m=all().filter(function(x){return ''+x.id===id;})[0],x=X[id]||{};
 if(!m&&x.d)m={id:x.d.id,ts:x.d.ts,h:x.d.h,a:x.d.a,st:x.d.st,gh:x.d.gh,ga:x.d.ga,l:x.d.lid,min:x.d.el};
 if(!m)return no(D?'هذه المباراة غير متاحة الآن':'لحظة واحدة…');
 var tab=x.tab||'ev',h=hero(m).replace('data-go="match/'+id+'"','')+'<div class="card tabs">'+[['ev','الأحداث'],['xi','التشكيل'],['st','الأرقام']].map(function(t){return '<button data-tab="'+t[0]+'" class="'+(tab===t[0]?'on':'')+'">'+t[1]+'</button>';}).join('')+'</div>';
 var d=x.d,early=!state(m);
 if(tab==='ev'){var IC={goal:'⚽',pen:'⚽',own:'⚽',yel:'🟨',red:'🟥',sub:'🔁',miss:'❌','var':'📺'},TX={goal:'هدف',pen:'هدف من ركلة جزاء',own:'هدف عكسي',yel:'إنذار',red:'طرد',miss:'ركلة جزاء ضائعة','var':'قرار من غرفة الفيديو'};
  var ev=(d&&d.ev||[]).slice().reverse();h+='<div style="height:10px"></div>'+(ev.length?'<div class="card">'+ev.map(function(q){return '<div class="ev"><b>'+ar(q.m)+(q.x?'+'+ar(q.x):'')+'</b><u>'+(IC[q.k]||'•')+'</u><span>'+(q.k==='sub'?'دخول '+e(q.q||q.p)+'<small>خروج '+e(q.q?q.p:'')+'</small>':e(q.p||TX[q.k])+(q.p?'<small>'+TX[q.k]+(q.q&&q.k==='goal'?' • صناعة '+e(q.q):'')+'</small>':''))+'</span>'+im(q.s?m.a:m.h)+'</div>';}).join('')+'</div>':no(early?'الأحداث تظهر هنا مع بداية المباراة':'لا توجد أحداث مسجلة لهذه المباراة'));}
 if(tab==='xi'){h+=x.x?x.x.map(function(t,i){return '<div class="card xi"><h3>'+im(i?m.a:m.h)+e(nm(i?m.a:m.h))+'<em>'+ar(e(t.f))+'</em></h3><ol>'+t.x.map(function(p){return '<li><b>'+ar(p[0]||'')+'</b>'+e(p[1])+'</li>';}).join('')+'</ol>'+(t.b.length?'<p>الاحتياط: '+t.b.map(function(p){return e(p[1]);}).join('، ')+'</p>':'')+'</div>';}).join(''):'<div style="height:10px"></div>'+no(early?'التشكيل الرسمي يظهر هنا قبل المباراة بحوالي ساعة':'التشكيل غير متاح لهذه المباراة');}
 if(tab==='st'){var ST=[['pos','الاستحواذ','٪'],['xg','الأهداف المتوقعة'],['sh','التسديدات'],['on','على المرمى'],['co','الركنيات'],['sv','تصديات الحارس'],['pa','التمريرات الصحيحة'],['fo','الأخطاء'],['of','التسلل'],['yc','الإنذارات']],s=d&&d.s||{},k=d&&d.kit||['#c8102e','#33363f'];
  var r=ST.filter(function(q){return s[q[0]];});h+='<div style="height:10px"></div>'+(r.length?'<div class="card">'+r.map(function(q){var a=s[q[0]],t=(a[0]+a[1])||1;return '<div class="st"><div>'+ar(a[0])+(q[2]||'')+'<span>'+q[1]+'</span>'+ar(a[1])+(q[2]||'')+'</div><p><i style="flex:'+Math.max(.02,a[0]/t)+';background:'+e(k[0])+';box-shadow:inset 0 0 0 1px rgba(128,128,128,.45)"></i><i style="flex:'+Math.max(.02,a[1]/t)+';background:'+e(k[1])+';box-shadow:inset 0 0 0 1px rgba(128,128,128,.45)"></i></p></div>';}).join('')+'</div>':no(early?'الأرقام تظهر هنا مع بداية المباراة':'الأرقام غير متاحة لهذه المباراة'));}
 return h;};
var pick=null;
S.pick=function(){if(!pick)pick=P?[P.main].concat(Object.keys(P.f).filter(function(s){return s!==P.main;})):[];
 return '<div class="pk"><img src="/assets/logo-clear.png" alt="Kora247"><h1>بتشجع مين؟</h1><p class="g">اختار فريق أو أكتر، وأول واحد هو فريقك الأساسي</p><div class="cl">'+CLUBS.map(function(c){var i=pick.indexOf(c.s);return '<button data-pk="'+c.s+'" aria-pressed="'+(i>=0)+'" class="'+(i>=0?'on':'')+'">'+(i===0?'<s>⭐</s>':i>0?'<s class="k">✓</s>':'')+im(c.s)+e(c.a)+'</button>';}).join('')+'</div><div class="foot"><button class="btn" data-done="1"'+(pick.length?'':' disabled')+'>'+(P?'حفظ':'يلا بينا')+'</button></div></div>';};
S.alerts=function(){var o=[P.main].concat(Object.keys(P.f).filter(function(s){return s!==P.main;}));
 return '<h1>إشعاراتي</h1><p class="g">لكل فريق اختار اللي يوصلك</p>'+(NATIVE?'<button class="card row" data-set="1" style="border:0;margin-bottom:10px"><i>🔧</i><span>الإشعارات مش بتوصل؟<small>افتح إعدادات الإشعارات في الموبايل</small></span></button>':asked()===true?'':'<div class="warn">'+(asked()==='denied'?'الإشعارات مقفولة لتطبيق Kora247 من إعدادات موبايلك. افتحها من هناك الأول.':'الإشعارات لسه مش مفتوحة على موبايلك.<button data-perm="1">افتح الإشعارات</button>')+'</div>')+o.map(function(s){var c=C[s];return '<div class="card tc"><div class="th">'+im(s)+'<b>'+e(c.a)+'</b>'+(s===P.main?'<em>⭐ الأساسي</em>':'<button data-main="'+s+'">اجعله الأساسي</button>')+'</div><div class="ch">'+KIND.map(function(k){var on=has(P.f[s],k[0]);return '<button aria-pressed="'+on+'" class="'+(on?'on':'')+'" data-al="'+s+'" data-k="'+k[0]+'">'+k[1]+'</button>';}).join('')+'</div></div>';}).join('')+'<button class="add" data-go="pick">+ ضيف فريق أو شيل فريق</button>'+(DROID?'<div class="card" style="margin-top:12px"><button class="row" data-ls="1"><i>🔒</i><span>النتيجة على شاشة القفل<small>طول ما فريقك بيلعب</small></span><u class="tg '+(P.ls!==0?'on':'')+'"></u></button></div>':'');};
S.more=function(){var dk=document.documentElement.classList.contains('dark');function a(i,t,u){return '<a class="row" href="'+u+'"><i>'+i+'</i><span>'+t+'</span></a>';}
 return '<div class="card"><button class="row" data-go="alerts"><i>🔔</i><span>إشعاراتي</span></button><button class="row" data-go="pick"><i>⭐</i><span>فرقي</span></button><button class="row" data-dark="1"><i>🌙</i><span>الوضع الداكن</span><u class="tg '+(dk?'on':'')+'"></u></button></div><h2>من الموقع</h2><div class="card">'+a('🎬','فيديوهات','/videos.html')+a('✍️','مقالات','/maqalat.html')+a('📊','أرقام المباريات','/matches.html')+a('🌍','البطولات الدولية','/intl.html')+a('✈️','المحترفون','/pros.html')+a('🏠','الموقع الكامل','/')+'</div><div class="card" style="margin-top:12px">'+a('💬','Kora247 على واتساب','https://wa.me/447348548385?text=%D8%A7%D8%A8%D8%AF%D8%A3')+a('🔐','الخصوصية','/privacy.html')+'</div>';};
/* paint */
function route(){return location.hash.slice(1).split('/');}
function paint(keep){var r=route(),n=r[0]||'team';if(!P&&n!=='pick'){n='pick';}if(!S[n])n='team';if(n!=='pick')pick=null;
 var y=keep?scrollY:0,cx=keep&&v.querySelector('.chips')?v.querySelector('.chips').scrollLeft:0;R=n;v.innerHTML=S[n](r[1]);try{sessionStorage.setItem('k247_m','#'+(location.hash.slice(1)||'team'));}catch(z){}if(keep&&v.querySelector('.chips'))v.querySelector('.chips').scrollLeft=cx;scrollTo(0,y);
 nav.style.display=P?'':'none';document.getElementById('top').style.display=P?'':'none';
 var on={match:'matches',alerts:'more',pick:'more'}[n]||n;[].forEach.call(nav.children,function(b){b.className=b.dataset.go===on?'on':'';});
 if(n==='match')detail(r[1],!keep);}
function show(){var c=v.querySelector('.chips .on');if(c)c.scrollIntoView({inline:'center',block:'nearest'});}
function detail(id,force){var x=X[id]||(X[id]={});if(!force&&Date.now()-(x.t||0)<25000)return;x.t=Date.now();
 j('/live/matches/'+id+'.json').then(function(d){var c=JSON.stringify(d)!==JSON.stringify(x.d);x.d=d;if(c&&R==='match')paint(1);}).catch(function(){});
 if(!x.x)j('/live/xi/'+id+'.json').then(function(d){x.x=d;if(R==='match')paint(1);}).catch(function(){});}
var last='';
function load(){return Promise.all([K247L.get().then(function(d){D=d;}).catch(function(){}),(!L||Date.now()-(L.at||0)>9e5)?j('/live/app.json').then(function(d){L=d;L.at=Date.now();}).catch(function(){}):0,j('/m/news.json').then(function(d){N=d;}).catch(function(){N=N||[];})]).then(function(){if(document.hidden)return;var s=JSON.stringify([D&&D.fixtures&&D.fixtures.filter(function(f){return LG[f.league_id];}),D&&D.egypt_table,L&&L.t,N&&N[0]]);if(s!==last&&!(R==='pick')){last=s;paint(1);}else if(R==='match')detail(route()[1]);});}
function loop(){clearTimeout(timer);load().then(function(){var on=all().some(function(m){return state(m)===1;});timer=setTimeout(loop,on?30000:120000);});}
document.addEventListener('visibilitychange',function(){if(!document.hidden){last='';loop();}});
setInterval(function(){[].forEach.call(document.querySelectorAll('[data-left]'),function(x){x.textContent=left(+x.dataset.left);});},1000);
/* alerts: OneSignal gives this phone its id, our own table keeps what it wants */
var OS=null,tt=0;
function tellSoon(){clearTimeout(tt);tt=setTimeout(tellPhone,1300);}
window.OneSignalDeferred=window.OneSignalDeferred||[];
OneSignalDeferred.push(function(o){return o.init({appId:'5d0fc148-c4e9-4061-ae34-ab470f7bdf69',serviceWorkerPath:'sw.js',serviceWorkerParam:{scope:'/'},notifyButton:{enable:false}}).then(function(){OS=o;try{o.User.PushSubscription.addEventListener('change',function(){sync();if(R==='alerts')paint(1);});}catch(x){}sync();if(R==='alerts')paint(1);});});
function asked(){if(typeof Notification==='undefined')return false;return Notification.permission==='denied'?'denied':Notification.permission==='granted'&&(!OS||OS.User.PushSubscription.optedIn!==false);}
var sent='',st=0;
function sync(){clearTimeout(st);st=setTimeout(function(){if(!P||!OS)return;var id;try{id=OS.User.PushSubscription.id;}catch(x){}if(!id)return;try{OS.User.addTag('app','1');}catch(x){}
 var b=JSON.stringify({sub:id,follow:P.f});if(b===sent)return;fetch('https://jhgowslwawyoiqevhivz.supabase.co/functions/v1/kora-follow',{method:'POST',headers:{'Content-Type':'application/json'},body:b}).then(function(r){if(r.ok)sent=b;}).catch(function(){});},900);}
function perm(){OneSignalDeferred.push(function(o){var p=o.Notifications.permission?o.User.PushSubscription.optIn():o.Notifications.requestPermission();return Promise.resolve(p).catch(function(){}).then(function(){sync();if(R==='alerts')paint(1);});});}
/* Android: its own permission question comes first; ask the browser's when this page is in front again */
function later(){if(NATIVE)return;var n=0;(function w(){if(asked()!==false)return;if(DROID&&(n<2||!document.hasFocus())&&n<60){n++;setTimeout(w,700);return;}perm();})();}
/* the Android part (widget + lock screen) learns the clubs through its own private link */
function tellPhone(x){clearTimeout(tt);if(!DROID||!P)return;location.href='intent://follow?t='+[P.main].concat(Object.keys(P.f).filter(function(s){return s!==P.main;})).map(function(s){return NATIVE?s+':'+P.f[s]:s;}).join(',')+'&ls='+(P.ls===0?0:1)+(x===1?'&set=1':'')+'#Intent;scheme=kora247;package=online.kora247.app;end';}
document.addEventListener('click',function(ev){var b=ev.target.closest('button,a');if(!b)return;var d=b.dataset;
 if(d.go){if(d.go==='pick')pick=null;location.hash=d.go;}
 else if(d.md){MD=d.md;paint();show();}else if(d.nf){NF=d.nf;NC=20;paint();show();}else if(d.more){NC+=20;paint(1);}
 else if(d.tab){X[route()[1]].tab=d.tab;paint(1);}
 else if(d.pk){var i=pick.indexOf(d.pk);if(i<0)pick.push(d.pk);else pick.splice(i,1);paint(1);}
 else if(d.done){if(!pick.length)return;var o=P||{},f={};pick.forEach(function(s,i){f[s]=o.f&&o.f[s]!=null?o.f[s]:i?'g':'glbn';});var was=!!P;P={main:pick[0],f:f,ls:o.ls===0?0:1};pick=null;save();tellPhone();later();if(was)history.back();else{location.hash='team';paint();loop();}}
 else if(d.al){var x=P.f[d.al];P.f[d.al]=has(x,d.k)?x.replace(d.k,''):x+d.k;save();paint(1);}
 else if(d.main){P.main=d.main;save();paint();tellPhone();}
 else if(d.ls){P.ls=P.ls===0?1:0;save();paint(1);tellPhone();}
 else if(d.perm)perm();else if(d.set)tellPhone(1);
 else if(d.dark){var k=document.documentElement.classList.toggle('dark');try{localStorage.setItem('k247app-dark',k?'1':'0');}catch(x){}paint(1);}
});
addEventListener('hashchange',function(){paint();});
paint();loop();
if('serviceWorker' in navigator)navigator.serviceWorker.register('/sw.js').catch(function(){});
if(!NATIVE)setTimeout(function(){var s=document.createElement('script');s.src='https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js';s.defer=true;document.head.appendChild(s);},1200);
})();
