/* Kora247 phone app (28 Dec 2026). Every screen is here: the website never shows inside the app (BOBOS). Data = the site's own files. No predictions, ever.
   Inside the Android app window.K247App is the phone (follow, settings, widget, share, open, ready, bars, start, saved). */
(function(){
var EN=0;window.K247APPEN=!!EN;   /* build_m.py makes app-en.js from this file (en_app.py): same code, EN=1, English words */
var A={ahly:1},K='k247app',D=null,L=null,N=null,X={},R=null,timer=0,q=location.search;
try{var av=q.match(/[?&]a=(\d)/);if(av)sessionStorage.setItem('k247_android',av[1]);sessionStorage.setItem('k247_app','1');}catch(e){}
var APP=window.K247App||null,DROID=0;try{DROID=+sessionStorage.getItem('k247_android')||0;}catch(e){}if(APP)DROID=4;
var NATIVE=DROID>1;   /* the Android app gets its alerts itself (Firebase); nothing from the browser */
var P;try{P=JSON.parse(localStorage.getItem(K)||'null');}catch(e){}
P=P&&P.f?P:null;
/* first start of the new app: the clubs chosen in the version before (the phone kept them) */
if(!P&&APP)try{var o0=APP.saved(),f0={},l0=[];if(o0){o0.split('|')[0].split(',').forEach(function(x){var a=x.split(':');if(a[0]){f0[a[0]]=a[1]||'';l0.push(a[0]);}});if(l0.length)P={main:l0[0],f:f0,ls:+o0.split('|')[1]};}}catch(e){}
if(P&&!P.f.hasOwnProperty(P.main))P=null;
var KIND=[['g','⚽ الأهداف'],['l','👕 التشكيل'],['b','⏰ قبل الماتش'],['s','🏁 البداية والنهاية'],['n','📰 الأخبار']];
var LG={233:'الدوري المصري',714:'كأس مصر',895:'كأس الرابطة',12:'دوري أبطال أفريقيا',20:'الكونفدرالية الأفريقية',2:'دوري أبطال أوروبا',3:'الدوري الأوروبي',39:'الدوري الإنجليزي',48:'كأس الرابطة الإنجليزية',45:'كأس الاتحاد الإنجليزي',143:'كأس ملك إسبانيا',137:'كأس إيطاليا',81:'كأس ألمانيا',66:'كأس فرنسا',140:'الدوري الإسباني',135:'الدوري الإيطالي',78:'الدوري الألماني',61:'الدوري الفرنسي',307:'الدوري السعودي',203:'الدوري التركي',6:'كأس أمم أفريقيا',1:'كأس العالم',29:'تصفيات كأس العالم',10:'مباراة ودية'};
/* more competitions, shown only when one of our clubs plays in them */
var LX={848:'دوري المؤتمر الأوروبي',206:'كأس تركيا',551:'السوبر التركي',504:'كأس الملك السعودي',528:'الدرع الخيرية',531:'السوبر الأوروبي',556:'السوبر الإسباني',547:'السوبر الإيطالي',529:'السوبر الألماني',526:'السوبر الفرنسي',17:'دوري أبطال آسيا للنخبة'};
function ln(l){return LG[l]||LX[l]||'';}
var ON=['1H','HT','2H','ET','BT','P','LIVE','INT','SUSP'],DONE=['FT','AET','PEN','AWD','WO'];
var v=document.getElementById('v'),nav=document.getElementById('nav');
function has(a,x){return a.indexOf(x)>=0;}
function e(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function ar(n){return String(n);}   /* 1 2 3, never ١ ٢ ٣: «١٠:٠٠» reads like a thousand (BOBOS 28 Dec) */
function j(u){return fetch(u+(u.indexOf('?')<0?'?':'&')+'t='+Math.floor(Date.now()/20000),{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json();});}
function save(){try{localStorage.setItem(K,JSON.stringify(P));}catch(x){}if(NATIVE)tellSoon();else sync();keep();}
/* clubs */
var C={};CLUBS.forEach(function(c){C[c.s]=c;C[c.e]=c;});
/* a club that is no longer in the list must not break the screens */
if(P){Object.keys(P.f).forEach(function(s){if(!C[s])delete P.f[s];});if(!C[P.main]){var k0=Object.keys(P.f)[0];if(k0)P.main=k0;else P=null;}}
var W=null;   /* matches of the clubs of the big leagues (live/world.json), only for those who follow one */
function big1(){return !!P&&Object.keys(P.f).some(function(s){return C[s]&&C[s].l;});}
function nm(t){if(EN)return C[t]?C[t].a:t;return C[t]?C[t].a:(D&&D.names&&D.names[t])||(L&&L.names&&L.names[t])||(W&&W.names&&W.names[t])||(G&&G.n[t])||HN[t]||t;}
var HN={};   /* Arabic club names that come with the match files */
var G=null;
/* DISC (set by build_m.py from appweb/CRESTS): null = the clubs' real crests; else {slug:[colour,colour]} and every club is a plain disc in its colours. Flags stay. */
function dsc(k){if(!DISC||/^flag-|^egypt$/.test(k))return '';var a=DISC[k]||['#6a7180','#ffffff'];return 'data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="200" height="200"><clipPath id="c"><circle cx="50" cy="50" r="43"/></clipPath><g clip-path="url(#c)"><rect width="100" height="100" fill="'+a[0]+'"/><rect x="38" width="24" height="100" fill="'+a[1]+'"/></g><circle cx="50" cy="50" r="43" fill="none" stroke="#fff" stroke-width="5"/><circle cx="50" cy="50" r="46.5" fill="none" stroke="#1b1d24" stroke-opacity=".55" stroke-width="2.5"/></svg>');}
function im(t,z){var c=C[t],s=c?dsc(c.s)||(c.l?'/m/w/':'/m/c/')+c.s+'.webp':null;if(!s){var x=(D&&D.crests&&D.crests[t])||(L&&L.crest&&L.crest[t])||(W&&W.crest&&W.crest[t])||(G&&G.c[t]);s=x?dsc(x)||'/assets/clubs/'+x+'.png':null;}return s?'<img src="'+s+'" alt="" loading="lazy">':'<img alt="" src="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 24 24%27%3E%3Cpath d=%27M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z%27 fill=%27%23b9bec9%27/%3E%3C/svg%3E">';}
/* one shape for every match: {id,ts,h,a,st,gh,ga,l,min,v} */
function all(){var o={};
 ((W&&big1()&&W.m)||[]).concat((L&&L.m)||[]).forEach(function(r){o[r[0]]={id:r[0],ts:r[1],h:r[2],a:r[3],st:r[4],gh:r[5],ga:r[6],l:r[7],v:r[8]};});
 if(D){((D.egypt_round||{}).matches||[]).forEach(function(r){var x=o[r.id]||(o[r.id]={id:r.id,l:233});x.ts=r.ts;x.h=r.home;x.a=r.away;x.st=r.status;x.gh=r.gh;x.ga=r.ga;x.min=r.elapsed;});
  var d=String(D.updated).slice(0,10).split('-');(D.fixtures||[]).forEach(function(r){if(!(LG[r.league_id]||LX[r.league_id]&&(C[r.home]||C[r.away]))||(r.league_id===10&&/U\d\d/.test(r.home+r.away)))return;var x=o[r.id]||(o[r.id]={id:r.id}),t=r.time.split(':');if(!x.ts)x.ts=Date.UTC(+d[0],d[1]-1,+d[2],+t[0]-2,+t[1])/1000;x.h=r.home;x.a=r.away;x.st=r.status;x.gh=r.gh;x.ga=r.ga;x.min=r.elapsed;x.l=r.league_id;});}
 return Object.keys(o).map(function(k){return o[k];}).filter(function(m){return m.st!=='CANC'&&m.st!=='PST';}).sort(function(a,b){return a.ts-b.ts||a.id-b.id;});}
function egy(m){return has([233,714,895,12,20,6,29,1,10],m.l);}
function side(m){var g=egy(m);return [C[m.h],C[m.a]].filter(function(c){return c&&(g?!c.l:!!c.l);}).map(function(c){return c.s;});}
function mine(m,s){return has(side(m),s);}
function clock(ts){var d=new Date(ts*1000),h=d.getHours();return [ar((h%12||12)+':'+('0'+d.getMinutes()).slice(-2)),h<12?'صباحًا':'مساءً'];}
function dayKey(ts){var d=new Date(ts*1000);return d.getFullYear()+'-'+d.getMonth()+'-'+d.getDate();}
function dayName(ts){var n=new Date(),k=dayKey(ts),t=n.getTime()/1000;if(k===dayKey(t))return 'اليوم';if(k===dayKey(t+86400))return 'غدًا';if(k===dayKey(t-86400))return 'أمس';return new Date(ts*1000).toLocaleDateString(EN?'en-GB':'ar-EG-u-nu-latn',{weekday:'long',day:'numeric',month:'long'});}
function state(m){return has(ON,m.st)?1:has(DONE,m.st)?2:0;}
function phase(m){return m.st==='HT'?'استراحة':m.st==='P'?'ركلات الترجيح':m.st==='BT'?'وقت إضافي':m.st==='ET'&&m.min?'إضافي • الدقيقة '+ar(m.min):m.min?'الدقيقة '+ar(m.min):'مباشر';}
function left(ts){var s=Math.max(0,Math.floor(ts-Date.now()/1000)),d=Math.floor(s/86400),h=Math.floor(s/3600)%24,m=Math.floor(s/60)%60;return d>1?'باقي '+ar(d)+(d<11?' أيام':' يومًا'):d===1?'باقي يوم و'+ar(h)+' ساعة':'باقي '+ar(h+':'+('0'+m).slice(-2)+':'+('0'+s%60).slice(-2));}
/* stadiums in Arabic (30 Dec 2026); a name that is not here is not shown */
var VN={"arab contractors stadium":"ستاد المقاولون العرب","borg el arab stadium":"ستاد برج العرب","al salam stadium":"ستاد السلام","30 june stadium":"ستاد 30 يونيو","petrosport stadium":"ستاد بتروسبورت","petro sport stadium":"ستاد بتروسبورت","alexandria stadium":"ستاد الإسكندرية","asyut university stadium":"ستاد جامعة أسيوط","suez stadium":"ستاد السويس","suez canal stadium":"ستاد هيئة قناة السويس","new suez stadium":"ستاد السويس الجديد","gehaz el reyada el askari stadium":"ستاد جهاز الرياضة العسكري","ghazl el mahalla stadium":"ستاد غزل المحلة","el-gazel stadium":"ستاد غزل المحلة","el gouna stadium":"ستاد الجونة","cairo international stadium":"ستاد القاهرة الدولي","al-sekka al-hadid stadium":"ستاد السكة الحديد","cairo military academy stadium":"ستاد الكلية الحربية","al masry club stadium":"ستاد النادي المصري","etihad stadium":"ملعب الاتحاد","tottenham hotspur stadium":"ملعب توتنهام","jaber al ahmad international stadium":"ستاد جابر الأحمد الدولي","stade mohamed v":"ملعب محمد الخامس","al hilal stadium":"ستاد الهلال","stade olympique hammadi agrebi":"ملعب حمادي العقربي","selhurst park":"ملعب سيلهرست بارك","san siro/giuseppe meazza":"ملعب سان سيرو","estadio de riazor":"ملعب ريازور","king saud university stadium":"ملعب جامعة الملك سعود","anfield":"ملعب أنفيلد","prince faisal bin fahd stadium":"ملعب الأمير فيصل بن فهد","st james' park":"ملعب سانت جيمس بارك","old trafford":"ملعب أولد ترافورد","villa park":"ملعب فيلا بارك","emirates stadium":"ملعب الإمارات","craven cottage":"ملعب كرافن كوتيدج","leipzig red bull arena":"ملعب ريد بول أرينا"};
function ven(m){var x=X[m.id],v=VN[String(m.v||x&&x.d&&x.d.ven||'').toLowerCase()];return v?'<div class="hv">🏟️ '+v+'</div>':'';}
/* the top rated player of each side, by the numbers (not the official award) */
function best(d,m){var b=(d&&d.best||[]).map(function(x,i){return x&&x.r&&(EN||!/[A-Za-z]{2}/.test(x.n))?'<div class="ev"><b>'+ar(x.r)+'</b>'+'<span>'+e(EN&&x.ne||x.n)+'<small>'+e(nm(i?m.a:m.h))+'</small></span>'+im(i?m.a:m.h)+'</div>':'';}).join('');return b?'<h2>الأعلى تقييمًا بالأرقام</h2>'+'<div class="card">'+b+'</div>':'';}
function hero(m,cap){var s=state(m),c=clock(m.ts);
 return '<button class="hero" data-go="match/'+m.id+'"><small'+(s===1?' class="lv"':'')+'>'+(s===1?'<i class="dot"></i>'+phase(m):cap||dayName(m.ts))+'</small><div class="vs"><span>'+im(m.h)+e(nm(m.h))+'</span><span class="mid">'+(s?'<b>'+(m.gh||0)+' - '+(m.ga||0)+'</b><i>'+(s===2?'انتهت':'')+'</i>':'<b>'+c[0]+'</b><i>'+c[1]+'</i><em data-left="'+m.ts+'">'+left(m.ts)+'</em>')+'</span><span>'+im(m.a)+e(nm(m.a))+'</span></div><div class="hf">'+e(ln(m.l))+' • '+dayName(m.ts)+'</div>'+ven(m)+'</button>';}
function row(m,day){var s=state(m),c=clock(m.ts);return '<button class="m" data-go="match/'+m.id+'">'+(day?'<i class="dy">'+dayName(m.ts)+'</i>':'')+'<span>'+im(m.h)+e(nm(m.h))+'</span><b class="'+(s===1?'on':s===2?'fin':'')+'">'+(s?(m.gh||0)+' - '+(m.ga||0)+'<i>'+(s===2?'انتهت':m.st==='HT'?'استراحة':m.st==='BT'?'وقت إضافي':m.st==='P'?'ركلات الترجيح':m.min?ar(m.min)+'′':'مباشر')+'</i>':c[0]+'<i>'+c[1]+'</i>')+'</b><span>'+im(m.a)+e(nm(m.a))+'</span></button>';}
function list(ms,day){return '<div class="card ls">'+ms.map(function(m){return row(m,day);}).join('')+'</div>';}
function newsRow(n){return '<a class="card nw" href="#read/news/'+n.i+'">'+(n.p?'<img src="/'+e(n.q||n.p)+'"'+(n.q?' data-b="/'+e(n.p)+'"':'')+' alt="" loading="lazy">':'')+'<span>'+e(n.t)+'<small>'+e(n.d)+'</small></span></a>';}
function no(t){return '<div class="card no">'+t+'</div>';}
/* screens */
var S={};
S.team=function(){var c=C[P.main],ms=all().filter(function(m){return mine(m,P.main);}),now=Date.now()/1000,live=ms.filter(function(m){return state(m)===1;})[0],next=ms.filter(function(m){return !state(m)&&m.ts>now-7200;})[0],last=ms.filter(function(m){return state(m)===2;}).pop();
 var h=live?hero(live):next?hero(next,'مباراة '+c.a+' القادمة'):no('لم يُعلن موعد المباراة القادمة بعد');
 if(shut())h+='<div class="card wg off"><button data-set="1"><i>🔔</i><span>الإشعارات مقفولة على موبايلك<small>اضغط هنا وافتحها عشان يوصلك الهدف</small></span></button></div>';
 if(APP&&!wOff())h+='<div class="card wg"><button data-wg="1"><img src="/m/widget.webp" alt=""><span>ضيف المباريات على شاشة موبايلك<small>النتيجة قدامك من غير ما تفتح التطبيق</small></span></button><button data-wx="1" aria-label="إخفاء">✕</button></div>';
 var tr=c.l?(T&&T[c.l]&&T[c.l].rows)||[]:(D&&D.egypt_table)||[];if(c.l&&tr.length&&D)tr=K247L.table(D,c.l,tr);if(c.l&&!T)big();
 var t=tr.filter(function(r){return r.team===c.e;})[0];
 var sv=function(p){return '<svg viewBox="0 0 24 24">'+p+'</svg>';};
 if(t)h+='<div class="stats"><span>'+sv('<path d="M5 20v-5M12 20v-9M19 20V5"/>')+'<b>'+ar(t.rank)+'</b>المركز</span><span>'+sv('<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 5H4c0 4 2 5 4 5M16 5h4c0 4-2 5-4 5M12 13v4M8 20h8"/>')+'<b>'+ar(t.pts)+'</b>نقطة</span><span>'+sv('<circle cx="15" cy="14" r="6"/><path d="M15 8H3v4h6"/><circle cx="15" cy="14" r="1.5"/>')+'<b>'+ar(t.p)+'</b>لعب</span><span>'+sv('<circle cx="12" cy="12" r="9"/><path d="M12 8l4 3-1.5 4.5h-5L8 11zM12 8V3M16 11l4.6-1.5M14.500 15.500l3 4M9.500 15.500l-3 4M8 11L3.400 9.500"/>')+'<b>'+ar(t.gf)+'</b>هدف</span></div>';
 if(last)h+='<h2>آخر نتيجة</h2>'+list([last],1);
 var o=Object.keys(P.f).filter(function(s){return s!==P.main;}),om=all().filter(function(m){return !mine(m,P.main)&&o.some(function(s){return mine(m,s);})&&m.ts>now-36*3600&&m.ts<now+6*86400;}).slice(0,6);
 if(om.length)h+='<h2>فرقك الأخرى</h2>'+list(om,1);
 var ns=(N||[]).filter(function(n){return has(n.c||[],P.main);}).slice(0,12);
 h+='<h2>أخبار '+e(c.a)+'</h2>'+(ns.length?ns.map(newsRow).join(''):no(N?'لا توجد أخبار جديدة الآن':'لحظة واحدة…'));return h;};
var MD='today';
S.matches=function(){var ms=all(),now=Date.now()/1000,h='<div class="chips">'+[['past','أمس'],['today','اليوم'],['next','غدًا'],['my','مباريات فرقي'],['egy','الدوري المصري']].map(function(x){return '<button data-md="'+x[0]+'" class="'+(MD===x[0]?'on':'')+'">'+x[1]+'</button>';}).join('')+'</div>';
 var f=MD==='my'?ms.filter(function(m){return side(m).some(function(s){return s in P.f;})&&m.ts>now-9*86400;}):MD==='egy'?ms.filter(function(m){return m.l===233&&m.ts>now-4*86400;}):ms.filter(function(m){return dayKey(m.ts)===dayKey(now+(MD==='past'?-86400:MD==='next'?86400:0));});
 if(!f.length)return h+no(D?'لا توجد مباريات هنا الآن':'لحظة واحدة…');
 var g={},o=[];f.forEach(function(m){var k=MD==='my'||MD==='egy'?dayName(m.ts):ln(m.l);if(!g[k]){g[k]=[];o.push(k);}g[k].push(m);});
 if(MD!=='my'&&MD!=='egy'){var ord=Object.keys(LG);o.sort(function(a,b){var x=g[a][0].l,y=g[b][0].l,z=[233,714,895,12,20,6,29,1];x=has(z,x)?z.indexOf(x):20+ord.indexOf(''+x);y=has(z,y)?z.indexOf(y):20+ord.indexOf(''+y);return x-y;});}
 return h+o.map(function(k){return '<div class="day">'+e(k)+'</div>'+list(g[k]);}).join('');};
var NF='my',NC=20;
S.news=function(){var h='<div class="chips"><button data-nf="my" class="'+(NF==='my'?'on':'')+'">فرقي</button><button data-nf="all" class="'+(NF==='all'?'on':'')+'">كل الأخبار</button>'+Object.keys(P.f).map(function(s){return '<button data-nf="'+s+'" class="'+(NF===s?'on':'')+'">'+e(C[s].a)+'</button>';}).join('')+'</div>';
 if(!N)return h+no('لحظة واحدة…');
 var f=N.filter(function(n){return NF==='all'||(n.c||[]).some(function(s){return NF==='my'?s in P.f:s===NF;});});
 return h+(f.slice(0,NC).map(newsRow).join('')||no('لا توجد أخبار هنا الآن'))+(f.length>NC?'<button class="btn" data-more="1">المزيد من الأخبار</button>':'');};
var LT=233,T=null;
S.table=function(){var ls=G?G.l.map(function(x){return EN?[x[0],ln(x[0])]:x;}):[[233,'الدوري المصري']],n=(ls.filter(function(x){return x[0]===LT;})[0]||ls[0])[1],h='<div class="chips">'+ls.map(function(x){return '<button data-lt="'+x[0]+'" class="'+(LT===x[0]?'on':'')+'">'+x[1]+'</button>';}).join('')+'</div>';
 var t=LT===233?(D&&D.egypt_table)||[]:(T&&T[LT]&&T[LT].rows)||[];if(LT!==233&&t.length&&D)t=K247L.table(D,LT,t);if(!t.length)return h+no('لحظة واحدة…');
 return h+'<h1>'+n+'</h1><p class="g">الترتيب يتحدّث مع كل هدف</p><div class="card"><table><tr><th></th><th></th><th>لعب</th><th>الفارق</th><th>نقاط</th></tr>'+t.map(function(r){var c=C[r.team],gd=r.gd>0?'+'+r.gd:r.gd;return '<tr class="'+(c&&(c.l||233)===LT&&c.s in P.f?'me':'')+'"><td>'+ar(r.rank)+'</td><td class="t"><span>'+im(r.team)+e(nm(r.team))+(r.live?'<i class="dot '+(r.live==='l'?'lo':r.live==='d'?'dr':'wi')+'" aria-label="'+(r.live==='l'?'مهزوم الآن':r.live==='d'?'متعادل الآن':'فائز الآن')+'"></i>':'')+'</span></td><td>'+ar(r.p)+'</td><td dir="ltr">'+ar(gd)+'</td><td>'+ar(r.pts)+'</td></tr>';}).join('')+'</table></div>'+(SH=['ترتيب '+n,url(LT===233?'/league.html':'/table.html?id='+LT)],'<button class="btn" data-share="1">شارك الجدول</button>');};
/* the bars wear the two shirts; no shirt known = the club's own colour; two shirts too alike = the away one turns light or dark */
function rgb(c){c=c.replace('#','');if(c.length===3)c=c.replace(/./g,'$&$&');return [0,2,4].map(function(i){return parseInt(c.substr(i,2),16);});}
function far(a,b){a=rgb(a);b=rgb(b);return Math.abs(a[0]-b[0])+Math.abs(a[1]-b[1])+Math.abs(a[2]-b[2]);}
function kits(d){var k=(d.kit||['#444','#444']).slice();[d.ha||nm(d.h),d.aa||nm(d.a)].forEach(function(n,i){if(k[i]==='#444')k[i]=(G&&G.k&&G.k[n])||'#5a606d';});if(far(k[0],k[1])<110)k[1]=far(k[0],'#e9ebf0')>200?'#e9ebf0':'#241f20';return k;}
S.match=function(id){var m=all().filter(function(x){return ''+x.id===id;})[0],x=X[id]||{};
 if(!m&&x.d)m={id:x.d.id,ts:x.d.ts,h:x.d.h,a:x.d.a,st:x.d.st,gh:x.d.gh,ga:x.d.ga,l:x.d.lid,min:x.d.el};
 if(!m)return no(D?'هذه المباراة غير متاحة الآن':'لحظة واحدة…');
 var tab=x.tab||'ev',h=hero(m).replace('data-go="match/'+id+'"','')+'<div class="card tabs">'+[['ev','الأحداث'],['xi','التشكيل'],['st','الأرقام']].map(function(t){return '<button data-tab="'+t[0]+'" class="'+(tab===t[0]?'on':'')+'">'+t[1]+'</button>';}).join('')+'</div>';
 var d=x.d,early=!state(m);
 if(tab==='ev'){var IC={goal:'⚽',pen:'⚽',own:'⚽',yel:'🟨',red:'🟥',sub:'🔁',miss:'❌','var':'📺'},TX={goal:'هدف',pen:'هدف من ركلة جزاء',own:'هدف عكسي',yel:'إنذار',red:'طرد',miss:'ركلة جزاء ضائعة','var':'قرار من غرفة الفيديو'};
  var ev=(d&&d.ev||[]).slice().reverse();if(EN)ev=ev.map(function(q){var o={};for(var k in q)o[k]=q[k];o.p=q.pe||q.p;o.q=q.qe||q.q;return o;});h+='<div style="height:10px"></div>'+(ev.length?'<div class="card">'+ev.map(function(q){return '<div class="ev"><b>'+ar(q.m)+(q.x?'+'+ar(q.x):'')+'</b><u>'+(IC[q.k]||'•')+'</u><span>'+(q.k==='sub'?'دخول '+e(q.q||q.p)+'<small>خروج '+e(q.q?q.p:'')+'</small>':e(q.p||TX[q.k])+(q.p?'<small>'+TX[q.k]+(q.q&&q.k==='goal'?' • صناعة '+e(q.q):'')+'</small>':''))+'</span>'+im(q.s?m.a:m.h)+'</div>';}).join('')+'</div>':no(early?'الأحداث تظهر هنا مع بداية المباراة':'لا توجد أحداث مسجلة لهذه المباراة'));}
 if(tab==='xi'){h+=x.x?x.x.map(function(t,i){return '<div class="card xi"><h3>'+im(i?m.a:m.h)+e(nm(i?m.a:m.h))+'<em>'+ar(e(t.f))+'</em></h3><ol>'+t.x.map(function(p){return '<li><b>'+ar(p[0]||'')+'</b>'+e(EN&&p[3]||p[1])+'</li>';}).join('')+'</ol>'+(t.b.length?'<p>الاحتياط: '+t.b.map(function(p){return e(EN&&p[3]||p[1]);}).join('، ')+'</p>':'')+'</div>';}).join(''):'<div style="height:10px"></div>'+no(early?'التشكيل الرسمي يظهر هنا قبل المباراة بحوالي ساعة':'التشكيل غير متاح لهذه المباراة');}
 if(tab==='st'){var ST=[['pos','الاستحواذ','%'],['xg','الأهداف المتوقعة'],['sh','التسديدات'],['on','على المرمى'],['co','الركنيات'],['sv','تصديات الحارس'],['pa','التمريرات الصحيحة'],['fo','الأخطاء'],['of','التسلل'],['yc','الإنذارات']],s=d&&d.s||{},k=kits(d||{});
  var r=ST.filter(function(q){return s[q[0]];});h+='<div style="height:10px"></div>'+(r.length?'<div class="card">'+r.map(function(q){var a=s[q[0]],t=(a[0]+a[1])||1;return '<div class="st"><div>'+ar(a[0])+(q[2]||'')+'<span>'+q[1]+'</span>'+ar(a[1])+(q[2]||'')+'</div><p><i style="flex:'+Math.max(.02,a[0]/t)+';background:'+e(k[0])+';box-shadow:inset 0 0 0 1px rgba(128,128,128,.45)"></i><i style="flex:'+Math.max(.02,a[1]/t)+';background:'+e(k[1])+';box-shadow:inset 0 0 0 1px rgba(128,128,128,.45)"></i></p></div>';}).join('')+'</div>'+best(d,m):no(early?'الأرقام تظهر هنا مع بداية المباراة':'الأرقام غير متاحة لهذه المباراة'));}
 SH=[nm(m.h)+(state(m)?' '+(m.gh||0)+' - '+(m.ga||0)+' ':' × ')+nm(m.a),url('/match.html?id='+m.id)];return h+'<button class="btn" data-share="1">شارك المباراة</button>';};
var pick=null,PL=233,PLS=[[233,'المصري'],[39,'الإنجليزي'],[140,'الإسباني'],[135,'الإيطالي'],[78,'الألماني'],[61,'الفرنسي'],[307,'السعودي'],[203,'التركي']];
S.pick=function(){if(!pick)pick=P?[P.main].concat(Object.keys(P.f).filter(function(s){return s!==P.main;})):[];
 return '<div class="pk">'+(P?'':'<button class="lgb" data-lang="1" aria-label="'+(EN?ARW:'English')+'"><img src="/m/b-'+(EN?'ar':'en')+'.webp" alt=""></button>')+'<img src="/assets/logo-clear.png" alt="Kora247"><h1>بتشجع مين؟</h1><p class="g">اختار فريق أو أكتر، وأول واحد هو فريقك الأساسي</p><div class="lg">'+PLS.map(function(x){var n=pick.filter(function(s){return C[s]&&(C[s].l||233)===x[0];}).length;return '<button data-pl="'+x[0]+'" aria-pressed="'+(PL===x[0])+'" class="'+(PL===x[0]?'on':'')+'">'+x[1]+(n?'<s>'+n+'</s>':'')+'</button>';}).join('')+'</div>'+(pick.length?'<p class="pd">'+pick.map(function(s){return e(C[s].a);}).join(' • ')+'</p>':'')+'<div class="cl">'+CLUBS.filter(function(c){return (c.l||233)===PL;}).map(function(c){var i=pick.indexOf(c.s);return '<button data-pk="'+c.s+'" aria-pressed="'+(i>=0)+'" class="'+(i>=0?'on':'')+'">'+(i===0?'<s>⭐</s>':i>0?'<s class="k">✓</s>':'')+im(c.s)+e(c.a)+'</button>';}).join('')+'</div><div class="foot"><button class="btn" data-done="1"'+(pick.length?'':' disabled')+'>'+(P?'حفظ':'يلا بينا')+'</button>'+(P?'':'<button class="lnk" data-go="save">عندك إعدادات محفوظة؟ رجّعها بإيميلك</button>')+'</div></div>';};
S.alerts=function(){var o=[P.main].concat(Object.keys(P.f).filter(function(s){return s!==P.main;}));
 return '<h1>إشعاراتي</h1><p class="g">لكل فريق اختار اللي يوصلك'+(EN&&!(APP&&APP.lang)?'. Alerts arrive in Arabic for now':'')+'</p>'+(NATIVE?'<button class="card row" data-set="1" style="border:0;margin-bottom:10px"><i>🔧</i><span>الإشعارات مش بتوصل؟<small>افتح إعدادات الإشعارات في الموبايل</small></span></button>':asked()===true?'':'<div class="warn">'+(asked()==='denied'?'الإشعارات مقفولة لتطبيق Kora247 من إعدادات موبايلك. افتحها من هناك الأول.':'الإشعارات لسه مش مفتوحة على موبايلك.<button data-perm="1">افتح الإشعارات</button>')+'</div>')+o.map(function(s){var c=C[s];return '<div class="card tc"><div class="th">'+im(s)+'<b>'+e(c.a)+'</b>'+(s===P.main?'<em>⭐ الأساسي</em>':'<button data-main="'+s+'">اجعله الأساسي</button>')+'</div><div class="ch">'+KIND.map(function(k){var on=has(P.f[s],k[0]);return '<button aria-pressed="'+on+'" class="'+(on?'on':'')+'" data-al="'+s+'" data-k="'+k[0]+'">'+k[1]+'</button>';}).join('')+'</div></div>';}).join('')+'<button class="add" data-go="pick">+ ضيف فريق أو شيل فريق</button>'+(DROID?'<div class="card" style="margin-top:12px"><button class="row" data-ls="1"><i>🔒</i><span>النتيجة على شاشة القفل<small>طول ما فريقك بيلعب</small></span><u class="tg '+(P.ls!==0?'on':'')+'"></u></button></div>':'')+phoneRows();};
/* a text of ours (story, article, competition ...) as a screen of the app: only its content, never the page around it */
var PG={};
/* English: the site's own dictionary (lang-en.json) and the story's English text turn its Arabic page into English */
var DI=null;
function dict(u){if(!EN)return Promise.resolve();if(!DI)DI=fetch('/lang-en.json',{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(d){K247T.set(d);}).catch(function(){DI=null;throw 0;});
 return DI.then(function(){var q=/^\/(?:news|maqalat)\/([\w-]+)\.html$/.exec(u);return q&&fetch('/en-news/'+q[1]+'.json',{cache:'no-cache'}).then(function(r){return r.ok?r.json():{s:{}};}).then(function(x){K247T.add(x.s);});});}
function abs(u){return !u||/^(https?:|data:|mailto:|tel:|#)/.test(u)?u:(u.charAt(0)==='/'?u:'/'+u.replace(/^(\.\.?\/)+/,''));}
function page(u){var x=PG[u];if(x)return x.ok?x:x.bad?{bad:1}:null;x=PG[u]={};dict(u).then(function(){return fetch(u,{cache:'no-cache'});}).then(function(r){if(!r.ok)throw 0;return r.text();}).then(function(t){
  var d=new DOMParser().parseFromString(t,'text/html'),m=d.querySelector('main');if(!m)throw 0;
  [].forEach.call(m.querySelectorAll('.k247-like'),function(b){x.like=b.dataset.id;});
  [].forEach.call(m.querySelectorAll('script,style,.sharebar,.k247-like,iframe,form'),function(b){b.remove();});
  [].forEach.call(m.querySelectorAll('a.b3d'),function(a){if(/^\/?(index|maqalat|videos)\.html$/.test(a.getAttribute('href')||'')||(a.getAttribute('href')||'')==='/')a.remove();});
  [].forEach.call(m.querySelectorAll('[src]'),function(a){a.setAttribute('src',abs(a.getAttribute('src')));});
  if(DISC)[].forEach.call(m.querySelectorAll('img'),function(a){var k=/\/assets\/clubs\/([\w-]+)\.png/.exec(a.getAttribute('src')||''),q=k&&dsc(k[1]);if(q){a.setAttribute('src',q);a.removeAttribute('srcset');}});
  [].forEach.call(m.querySelectorAll('a[href]'),function(a){a.setAttribute('href',abs(a.getAttribute('href')));a.removeAttribute('target');});
  /* ten-column standings: the app shows place, team, played, difference, points, like its own league table */
  [].forEach.call(m.querySelectorAll('table'),function(t){var hd=[].map.call(t.querySelectorAll('th'),function(q){return q.textContent.trim();});if(hd.length<8||hd.indexOf('نقاط')<0)return;
   [].forEach.call(t.querySelectorAll('tr'),function(r){[].slice.call(r.children).forEach(function(c,i){if(has(['ف','ت','خ','له','عليه'],hd[i]))c.remove();});});});
  /* the site's wide match tables -> match rows like everywhere in the app (BOBOS: text ran off the screen) */
  [].forEach.call(m.querySelectorAll('table'),function(t){if(!t.querySelector('.vsx'))return;var hd=[].map.call(t.querySelectorAll('th'),function(q){return q.textContent.trim();}),o=[];
   [].forEach.call(t.querySelectorAll('tr'),function(r){var q=r.querySelector('.vsx');if(!q)return;var s=q.querySelectorAll('strong'),b='×',top='',low=[];if(s.length<2)return;
    [].forEach.call(r.children,function(c,i){var w=c.textContent.trim();if(!w||c.contains(q))return;if(hd[i]==='النتيجة')b=w;else if(hd[i]==='الجولة')top=w;else low.push(w);});
    o.push('<div class="mt">'+(top?'<small>'+e(top)+'</small>':'')+'<div class="m"><span>'+s[0].innerHTML+'</span><b class="'+(b==='×'?'':'fin')+'" dir="ltr">'+e(b)+'</b><span>'+s[1].innerHTML+'</span></div>'+(low.length?'<small>'+e(low.join(' • '))+'</small>':'')+'</div>');});
   var d=t.ownerDocument.createElement('div');d.className='mts';d.innerHTML=o.join('');var w=t.parentNode;(w!==m&&w.children.length===1&&w.tagName==='DIV'?w:t).replaceWith(d);});
  if(EN){K247T.walk(m);[].forEach.call(m.querySelectorAll('[dir=rtl]'),function(a){a.removeAttribute('dir');});[].forEach.call(m.querySelectorAll('[style]'),function(a){a.setAttribute('style',a.getAttribute('style').replace(/(border|margin|padding)-(left|right)|(text-align:\s*)(left|right)|(^|;\s*)(left|right)(?=\s*:)/g,function(t){return t.replace(/left|right/,function(w){return w==='left'?'right':'left';});}).replace(/border-radius:\s*([^;\s]+) ([^;\s]+) ([^;\s]+) ([^;\s]+)/,'border-radius:$2 $1 $4 $3'));});}
  var h=m.querySelector('h1'),k=m.querySelector('main>span'),v0=m.querySelector('video'),g=m.querySelector('main>img'),q=m.querySelector('.k-intl');
  x.t=h?h.textContent.trim():'';x.k=k&&h&&(k.compareDocumentPosition(h)&4)?k.textContent.trim():'';
  if(x.k)k.remove();if(h)h.remove();if(v0){x.v={s:v0.getAttribute('src')||(v0.querySelector('source')||{src:''}).src,p:v0.getAttribute('poster')||'',w:/aspect-ratio:\s*16/.test(v0.getAttribute('style')||'')};v0.remove();}
  if(g){x.p=g.getAttribute('src');g.remove();}
  if(q){x.tabs=[].map.call(q.querySelectorAll('a'),function(a){return [(a.getAttribute('href')||'').replace(/^\/|\.html$/g,''),a.textContent.trim()];});q.remove();}
  x.el=m;x.h=m.innerHTML;x.ok=1;}).catch(function(){x.bad=1;setTimeout(function(){delete PG[u];},4000);}).then(function(){if(USE===u)paint(1);});return null;}
var USE='';
function use(u){USE=u;return page(u);}
var WAIT='<div class="card no">لحظة واحدة…</div>',OFF='<div class="card no">تعذّر التحميل. تأكد من الإنترنت ثم اسحب الشاشة لأسفل.</div>';
function url(u){return 'https://kora247.online'+u+(EN?(u.indexOf('?')<0?'?':'&')+'lang=en':'');}
/* what people think of a story: the same count as everywhere */
var VU='https://jhgowslwawyoiqevhivz.supabase.co/functions/v1/kora-vote',VT={};
function ls(k,x){try{if(x===undefined)return localStorage.getItem(k);localStorage.setItem(k,x);}catch(z){}return x;}
function like(id,w){var n=VT[id],m=+(ls('k247v:'+id)||0);if(!n){n=VT[id]={up:0,down:0};fetch(VU+'?id='+encodeURIComponent(id)).then(function(r){return r.json();}).then(function(j){if(j&&!n.b){n.up=j.up||0;n.down=j.down||0;likes(id);}}).catch(function(){});}
 return '<div class="card lk" data-like="'+e(id)+'"><b>إيه رأيك في '+(w||(/^meme-/.test(id)?'الميم':'الخبر'))+'؟</b><div><button data-vt="1" class="'+(m===1?'on':'')+'">👍 عجبني <i>'+n.up+'</i></button><button data-vt="-1" class="'+(m===-1?'on':'')+'">👎 ماعجبنيش <i>'+n.down+'</i></button></div></div>';}
function likes(id){var b=v.querySelector('.lk[data-like="'+id+'"]');if(b)b.outerHTML=like(id);}
function vote(id,x){var n=VT[id];if(!n||n.b)return;n.b=1;var me=ls('k247voter');if(!me){me=crypto.randomUUID?crypto.randomUUID():'xxxxxxxx-xxxx-4xxx-8xxx-xxxxxxxxxxxx'.replace(/x/g,function(){return (Math.random()*16|0).toString(16);});ls('k247voter',me);}
 var o=+(ls('k247v:'+id)||0),w=o===x?0:x,u=n.up,d=n.down;if(o>0)n.up--;if(o<0)n.down--;if(w>0)n.up++;if(w<0)n.down++;n.up=Math.max(0,n.up);n.down=Math.max(0,n.down);ls('k247v:'+id,''+w);likes(id);
 fetch(VU,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({id:id,voter:me,v:w})}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(j){n.up=j.up;n.down=j.down;}).catch(function(){n.up=u;n.down=d;ls('k247v:'+id,''+o);}).then(function(){n.b=0;likes(id);});}
var SH=null;   /* what the share button at the top sends */
S.read=function(k,id){var u='/'+k+'/'+id+'.html',x=use(u),n=k==='news'?(N||[]).filter(function(q){return q.i===id;})[0]:null;
 var t=x&&x.t||n&&n.t||'',p=x&&x.p||(n&&n.p?'/'+n.p:'');SH=t?[t,url(u)]:null;
 var h='<article class="rd"><small>'+e(x&&x.k||n&&n.d||'')+'</small><h1>'+e(t)+'</h1>'+(p?'<img class="big" src="'+e(p)+'"'+(n&&n.q?' data-b="/'+e(n.q)+'"':'')+' alt="">':'')+(x&&x.ok?'<div class="tx">'+x.h+'</div>':x&&x.bad?OFF:WAIT)+'</article>';
 if(x&&x.ok){if(x.like)h+=like(x.like);h+='<button class="btn" data-share="1">شارك</button>';
  if(k==='news'){var c=n&&n.c||[],m=(N||[]).filter(function(q){return q.i!==id&&(!c.length||(q.c||[]).some(function(s){return has(c,s);}));}).slice(0,6);if(m.length)h+='<h2>أخبار أخرى</h2>'+m.map(newsRow).join('');}}
 return h;};
function cards(u,cls){var x=use(u);if(!x)return WAIT;if(x.bad)return OFF;var o=[];[].forEach.call(x.el.querySelectorAll('a[href]'),function(a){var i=a.querySelector('img'),r=way(a.getAttribute('href'));if(!i||!r)return;var t=(a.title||i.alt||a.textContent).trim();o.push('<a class="'+cls+'" href="#'+e(r)+'"><img src="'+e(i.getAttribute('src'))+'" alt="" loading="lazy"><span>'+e(t)+'</span></a>');});return '<div class="'+cls+'s">'+o.join('')+'</div>';}
S.videos=function(){return '<h1>الفيديوهات</h1><p class="g">حصيلة اليوم وأخبار المباريات في دقيقة</p>'+cards('/videos.html','vd');};
S.video=function(id){var u='/videos/'+id+'.html',x=use(u);if(!x)return WAIT;if(x.bad)return OFF;SH=[x.t,url(u)];return '<article class="rd"><small>'+e(x.k)+'</small><h1>'+e(x.t)+'</h1>'+(x.v?'<video class="pl'+(x.v.w?' w':'')+'" controls playsinline autoplay preload="metadata" controlslist="nodownload" poster="'+e(x.v.p)+'" src="'+e(x.v.s)+'"></video>':'')+'</article><button class="btn" data-share="1">شارك الفيديو</button><a class="btn b2" href="#videos">كل الفيديوهات</a>';};
/* «ميمز الكورة» (BOBOS 29 Dec): his pictures, newest first; every one with its own like and share */
var ME=null;
function tr(t){return EN&&K247T.t(String(t).replace(/\s+/g,' ').trim())||t;}
S.memes=function(id){dict('').catch(function(){}).then(function(){return j('/memes/memes.json');}).then(function(d){var a=JSON.stringify(ME);ME=d;if(R==='memes'&&JSON.stringify(d)!==a)paint(1);}).catch(function(){if(!ME){ME=0;if(R==='memes')paint(1);ME=null;}});
 var h='<h1>ميمز الكورة</h1><p class="g">اضحك وابعت لصاحبك</p>';if(ME===0)return h+OFF;if(!ME)return h+WAIT;
 var l=ME.slice().sort(function(a,b){return (b.id===id)-(a.id===id);});
 return h+l.map(function(m){return '<div class="card mm"><h3>'+e(tr(m.title))+'</h3><img src="/memes/'+e(m.id)+'.jpg" alt="'+e(m.alt)+'" width="'+(+m.w)+'" height="'+(+m.h)+'" loading="lazy"></div>'+like('meme-'+m.id,'الميم')+'<button class="btn" data-mm="'+e(m.id)+'">شارك</button>';}).join('');};
S.articles=function(){return '<h1>المقالات</h1><p class="g">حكايات وآراء من عالم الكرة</p>'+cards('/maqalat.html','aq');};
S.intl=function(k){k=k||'intl-caf-cl';var x=use('/'+k+'.html');if(!x)return WAIT;if(x.bad)return OFF;TB=x.tabs||TB;return '<div class="chips">'+(TB||[]).map(function(t){return '<button data-in="'+e(t[0])+'" class="'+(t[0]===k?'on':'')+'">'+e(t[1])+'</button>';}).join('')+'</div><h1>'+e(x.t)+'</h1><div class="tx in">'+x.h+'</div>';};
var TB=null;
S.page=function(k){var x=use('/'+k+'.html');if(!x)return WAIT;if(x.bad)return OFF;return '<h1>'+e(x.t)+'</h1><div class="tx in">'+x.h+'</div>';};
S.pros=function(){var f=(N||[]).filter(function(n){return n.s==='pros';});return '<h1>المحترفون المصريون</h1><p class="g">أخبار نجومنا في كل الدوريات</p>'+(f.map(newsRow).join('')||no(N?'لا توجد أخبار جديدة الآن':'لحظة واحدة…'));};
var MI=null;
S.stats=function(){if(!MI){j('/live/matches/index.json').then(function(d){MI=d;d.forEach(function(m){HN[m.h]=m.ha;HN[m.a]=m.aa;});if(R==='stats')paint(1);}).catch(function(){});return '<h1>أرقام المباريات</h1>'+WAIT;}
 var g={},o=[];MI.forEach(function(m){var k=dayName(m.ts);if(!g[k]){g[k]=[];o.push(k);}g[k].push({id:m.id,ts:m.ts,h:m.h,a:m.a,st:m.st,gh:m.gh,ga:m.ga,min:m.el});});
 return '<h1>أرقام المباريات</h1><p class="g">افتح أي مباراة لتشاهد أحداثها وتشكيلها وأرقامها</p>'+o.map(function(k){return '<div class="day">'+e(k)+'</div>'+list(g[k]);}).join('');};
/* my settings under my e-mail: no password (BOBOS 28 Dec 2026). The server keeps a fingerprint of the address, not the address */
var SV={m:'',t:''},SU='https://jhgowslwawyoiqevhivz.supabase.co/functions/v1/kora-save';
S.save=function(){var m=ls('k247app-mail')||'';return '<h1>احفظ إعداداتي</h1><p class="g">لو غيّرت موبايلك، اكتب نفس الإيميل وترجع فرقك وإشعاراتك زي ما كانت</p><div class="card sv"><label for="sm">إيميلك</label><input id="sm" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" dir="ltr" placeholder="name@example.com" value="'+e(SV.m||m)+'">'+(P?'<button class="btn" data-sv="save">'+(m?'احفظ من جديد':'احفظ')+'</button>':'')+'<button class="btn b2" data-sv="get">رجّع إعداداتي</button><p id="sr" role="status">'+e(SV.t||(m?'✅ إعداداتك محفوظة، وأي تغيير بيتحفظ لوحده':''))+'</p></div><p class="g" style="font-size:14px;margin-top:12px">من غير باسورد. الإيميل بيتحفظ كبصمة مشفّرة، ومش هنبعتلك عليه أي حاجة.</p>'+(m?'<button class="lnk" data-sv="del">امسح إعداداتي المحفوظة</button>':'');};
function post(b){return fetch(SU,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(function(r){return r.json().then(function(j){if(!r.ok)throw j.error;return j;});});}
function mine2(){return {main:P.main,f:P.f,ls:P.ls===0?0:1,look:lookNow()};}
var kt=0;function keep(){var m=ls('k247app-mail');if(!m||!P)return;clearTimeout(kt);kt=setTimeout(function(){post({do:'save',mail:m,p:mine2()}).catch(function(){});},4000);}
function saved(w){var i=document.getElementById('sm'),m=(i&&i.value||'').trim().toLowerCase();SV.m=m;function say(t){SV.t=t;if(R==='save')paint(1);SV.t='';}
 if(w!=='del'&&!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(m))return say('اكتب الإيميل صح، زي: name@example.com');
 if(i)i.blur();var bad=function(x){say(x==='slow'?'محاولات كتير. جرّب بكرة.':'ما قدرناش نوصل. تأكد من الإنترنت وجرّب تاني.');};
 if(w==='save')post({do:'save',mail:m,p:mine2()}).then(function(){ls('k247app-mail',m);say('✅ اتحفظت. أي تغيير بعد كده بيتحفظ لوحده');}).catch(bad);
 else if(w==='get')post({do:'get',mail:m}).then(function(r){if(!r.p)return say('مفيش إعدادات محفوظة على الإيميل ده');var f={};Object.keys(r.p.f).forEach(function(s){if(C[s])f[s]=r.p.f[s];});if(!f.hasOwnProperty(r.p.main))return say('مفيش إعدادات محفوظة على الإيميل ده');
   P={main:r.p.main,f:f,ls:r.p.ls};ls('k247app-mail',m);ls(K,JSON.stringify(P));look(r.p.look||(r.p.dark?'dark':'white'));tellPhone();later();SV.m='';home();paint();loop();}).catch(bad);
 else post({do:'del',mail:ls('k247app-mail')}).then(function(){try{localStorage.removeItem('k247app-mail');}catch(z){}SV.m='';say('اتمسحت. إعداداتك لسه على الموبايل ده بس');}).catch(bad);}
S.privacy=function(){return '<article class="rd"><h1>الخصوصية</h1><div class="tx">'+['لا يطلب تطبيق Kora247 تسجيل حساب ولا اسمك ولا رقمك، ولا يصل إلى صورك أو جهات اتصالك أو موقعك.','الفرق التي تختارها وأنواع الإشعارات محفوظة على موبايلك. ولكي تصلك الإشعارات، يُسجَّل الموبايل في خدمة إشعارات جوجل (Firebase) للفرق التي اخترتها فقط، بدون اسمك.','إذا اخترت «احفظ إعداداتي»، نحفظ بصمة مشفّرة من إيميلك مع فرقك وإعداداتك، ولا نحفظ الإيميل نفسه ولا نرسل إليه شيئًا. يمكنك مسحها في أي وقت من نفس الشاشة.','لعرض المدينة والجو في أعلى التطبيق، تُقدَّر المدينة من عنوان اتصالك بالإنترنت عن طريق خدمات خارجية (ipwho.is وBigDataCloud وOpen-Meteo)، وتبقى النتيجة على موبايلك فقط.','رأيك في الأخبار (عجبني أو ماعجبنيش) يُحسب كرقم فقط، بدون أي بيانات عنك.','نستخدم إحصاءات جوجل لمعرفة عدد مرات فتح التطبيق، وقد يحفظ أندرويد نسخة من إعداداتك في حسابك على جوجل إذا كان النسخ الاحتياطي مفعّلًا.','للتواصل معنا: «كل الكورة على واتساب» من صفحة «المزيد».'].map(function(t){return '<p>'+t+'</p>';}).join('')+'</div></article>';};
/* the other language: kept on the phone, the page starts again in it */
var DEAD=0,ARW='\u0627\u0644\u0639\u0631\u0628\u064a\u0629';
function lang(){ls('k247app-lang',EN?'ar':'en');if(!APP){location.reload();return;}
 /* inside the Android app a page may not load itself again (shouldOverrideUrlLoading stops it; BOBOS 2 Jan 2027: the button did nothing): everything running is stopped and the same page is written again in its place */
 fetch('/m/index.html').then(function(r){if(!r.ok)throw 0;return r.text();}).then(function(t){DEAD=1;var i=setTimeout(function(){},0);for(;i>0;i--){clearTimeout(i);clearInterval(i);}i=requestAnimationFrame(function(){});for(var k=i;k>0&&k>i-900;k--)cancelAnimationFrame(k);
  ['K247BOT','K247_SKY','K247_SKYON','K247S','K247APPBOT','K247APPEN'].forEach(function(x){try{delete window[x];}catch(z){window[x]=undefined;}});document.open();document.write(t);document.close();}).catch(function(){toast('اقفل التطبيق وافتحه تاني واللغة هتتغير');});}
/* the ten WhatsApp numbers, one at random, as on the site */
var WA=['447348548385','447348548384','447541303581','447522741504','447522741505','447522741506','447522741507','447522741508','447522741503','447541303580'];
S.more=function(){function a(i,t,g){return '<button class="row" data-go="'+g+'"><i>'+i+'</i><span>'+t+'</span></button>';}
 return '<div class="card">'+(APP?'<button class="row" data-wg="1"><i>📲</i><span>ضيف المباريات على شاشة موبايلك</span></button>':'')+a('🔔','إشعاراتي','alerts')+a('⭐','فرقي','pick')+a('💾','احفظ إعداداتي','save')+a('🎨','شكل التطبيق','look')+'</div><h2>اكتشف</h2><div class="card">'+'<button class="row" data-bot="1"><i>🤖</i><span>اسأل بوت كورة 247</span></button><a class="row" href="https://wa.me/'+WA[Math.random()*WA.length|0]+'?text=%D8%A7%D8%A8%D8%AF%D8%A3"><i>💬</i><span>كل الكورة على واتساب</span></a><button class="row" data-tell="1"><i>📤</i><span>شارك كورة 247 مع أصحابك</span></button>'+a('😂','ميمز الكورة','memes')+a('🎬','الفيديوهات','videos')+a('✍️','المقالات','articles')+a('📊','أرقام المباريات','stats')+a('🌍','البطولات الدولية','intl')+a('✈️','المحترفون','pros')+a('🇪🇬','منتخب مصر','page/national')+a('🏆','كأس مصر','page/cup')+a('🥇','كأس الرابطة','page/league-cup')+'</div><div class="card" style="margin-top:12px">'+a('🔐','الخصوصية','privacy')+'</div>';};
/* any address of ours -> the screen that shows it ('' = none) */
function way(u){var x;try{x=new URL(u,'https://kora247.online/');}catch(z){return '';}if(!/(^|\.)kora247\.online$/.test(x.hostname)&&x.origin!==location.origin)return '';
 var p=x.pathname.replace(/^\/|\.html$/g,''),m;if(p==='m/'||p==='m'||p==='m/index')return x.hash.slice(1)||'team';if(!p||p==='index'||p==='app')return 'team';
 if((m=p.match(/^(news|maqalat|en-news)\/([\w-]+)$/)))return 'read/'+m[1]+'/'+m[2];if((m=p.match(/^videos\/([\w-]+)$/)))return 'video/'+m[1];if((m=p.match(/^memes\/([\w-]+)$/)))return 'memes/'+m[1];if((m=p.match(/^live\/matches\/(\d+)$/)))return 'match/'+m[1];
 if(p==='match')return 'match/'+(x.searchParams.get('id')||'');if(/^intl-[\w-]+$/.test(p))return 'intl/'+p;if(/^akhbar/.test(p))return p==='akhbar-pros'?'pros':'news';
 return {memes:'memes',videos:'videos',maqalat:'articles',matches:'stats',live:'matches',league:'table',table:'table',tables:'table',intl:'intl',pros:'pros',privacy:'privacy',world:'news',national:'page/national',cup:'page/cup','league-cup':'page/league-cup',about:'page/about',contact:'page/contact',terms:'page/terms',copyright:'page/copyright'}[p]||'';}
/* paint */
function route(){return location.hash.slice(1).split('/');}
var TABS=['team','matches','news','table','more'],ST=[location.hash.slice(1)||'team'],YS=[0],PRE={team:'فريقي',matches:'المباريات',news:'الأخبار',table:'الجدول',more:'المزيد'};
function put(h){try{history.replaceState(null,'','#'+h);}catch(x){location.replace('#'+h);}}
/* one list of screens of our own, so that back always does what people expect */
function go(h){h=h||'team';if(!P&&/^(read|match|video)\//.test(h))PEND=h;var i=TABS.indexOf(h);YS[YS.length-1]=scrollY;if(i>=0){ST=i?['team',h]:['team'];YS=i?[0,0]:[0];}else if(ST[ST.length-1]!==h){ST.push(h);YS.push(0);if(ST.length>40){ST.splice(1,1);YS.splice(1,1);}}put(h);paint();}
function home(){ST=['team'];YS=[0];put('team');}
function back(){if(ST.length<2)return false;ST.pop();YS.pop();put(ST[ST.length-1]);paint();var y=YS[YS.length-1];scrollTo(0,y);if(USE&&y)setTimeout(function(){scrollTo(0,y);},60);return true;}
var PEND='';
window.k247Back=function(){return BOT.hide&&BOT.hide()||back()?1:0;};
/* the site's bot, the same one that answers from our own files (assets/bot.js; BOBOS 29 Dec 2026: «ازاي تنسى تحطه»): floats over every screen above the bottom buttons */
var BOT=window.K247APPBOT={disc:function(k){return dsc(k);},round:function(){SH=['مباريات الجولة القادمة',url('/league.html')];share();}};
/* moving news line under the header, like the one in the weekly video: black, white headlines, yellow dots; hold = stop, tap = the story */
function ticker(){if(DEAD)return;var t=document.getElementById('nt'),x=(N||[]).slice(0,12),k=x.map(function(q){return q.i;}).join();if(!t||!x.length||t.dataset.k===k)return;t.dataset.k=k;
 var h=x.map(function(q){return '<a href="#read/news/'+q.i+'">'+e(q.t)+'</a><i></i>';}).join('');t.innerHTML='<div><span>'+h+'</span><span aria-hidden="true">'+h+'</span></div>';
 var w=t.querySelector('span').offsetWidth;if(!w){t.dataset.k='';return;}   /* hidden now (the club screen of the first start): measured again when it shows, or it stood still for good */
 t.firstChild.style.setProperty('--w',w+'px');t.firstChild.style.animationDuration=(w/52).toFixed(1)+'s';}
window.k247Open=function(u){var h=way(u);if(h)go(h);};
window.k247Refresh=function(){PG={};MI=null;T=null;last='';X={};L=null;if(W)W.at=0;return load().then(function(){paint(1);});};
function paint(keep){if(DEAD)return;var r=route(),n=r[0]||'team';if(!P&&n!=='pick'&&n!=='save'&&n!=='privacy'&&n!=='look'){n='pick';}if(!S[n])n='team';if(n!=='pick')pick=null;USE='';SH=null;
 var had,y=keep?scrollY:0,cx=keep&&v.querySelector('.chips')?v.querySelector('.chips').scrollLeft:0;had=!!v.querySelector('.chips');R=n;v.innerHTML=S[n](r[1],r[2]);if(keep&&v.querySelector('.chips'))v.querySelector('.chips').scrollLeft=cx;scrollTo(0,y);
 var root=has(TABS,n)&&ST.length<3,top=document.getElementById('top');nav.style.display=P?'':'none';top.style.display=P||n!=='pick'?'':'none';document.body.classList.toggle('nobot',!P||n==='pick');document.getElementById('nt').style.display=P&&n!=='pick'?'':'none';if(BOT.hide&&!keep)BOT.hide();ticker();top.className=root?'':'sub';
 var on={match:'matches',stats:'matches',read:'news',pros:'news',intl:'table',team:'team'}[n]||(has(TABS,n)?n:'more');[].forEach.call(nav.children,function(b){b.className=b.dataset.go===on?'on':'';});
 if(!keep||!had)show();if(n==='match')detail(r[1],!keep);if(n==='table'&&LT!==233&&!T)big();}
function big(){j('/live/tables.json').then(function(d){T=d.leagues;if(R==='table'||R==='team')paint(1);}).catch(function(){});}
function show(){var c=v.querySelector('.chips .on');if(c)c.scrollIntoView({inline:'center',block:'nearest'});}
function detail(id,force){var x=X[id]||(X[id]={});if(!force&&Date.now()-(x.t||0)<25000)return;x.t=Date.now();
 j('/live/matches/'+id+'.json').then(function(d){var c=JSON.stringify(d)!==JSON.stringify(x.d);x.d=d;if(c&&R==='match')paint(1);}).catch(function(){});
 if(!x.x)j('/live/xi/'+id+'.json').then(function(d){x.x=d;if(R==='match')paint(1);}).catch(function(){});}
var last='';
function store(k,x){try{localStorage.setItem('k247c-'+k,JSON.stringify(x));}catch(z){}}
function old(k){try{return JSON.parse(localStorage.getItem('k247c-'+k)||'null');}catch(z){return null;}}
if(APP){D=old('d');N=old(EN?'ne':'n');L=old('l');if(L)L.at=0;if(big1()){W=old('w');if(W)W.at=0;}}
fetch('/m/names.json').then(function(r){return r.json();}).then(function(d){G=d;if(R==='table'||R==='stats')paint(1);}).catch(function(){});
var NONET=0;
function load(){return Promise.all([K247L.get().then(function(d){D=d;NONET=0;if(APP)store('d',d);}).catch(function(){NONET=1;}),(!L||Date.now()-(L.at||0)>9e5)?j('/live/app.json').then(function(d){L=d;L.at=Date.now();if(APP)store('l',d);}).catch(function(){}):0,big1()&&(!W||Date.now()-(W.at||0)>9e5)?j('/live/world.json').then(function(d){if(!d||!d.m)return;W=d;W.at=Date.now();if(APP)store('w',d);}).catch(function(){}):0,j(EN?'/m/news-en.json':'/m/news.json').then(function(d){N=d;if(APP)store(EN?'ne':'n',d);}).catch(function(){N=N||[];})]).then(function(){if(document.hidden)return;ticker();var s=JSON.stringify([D&&D.fixtures&&D.fixtures.filter(function(f){return LG[f.league_id]||LX[f.league_id];}),D&&D.egypt_table,L&&L.t,W&&W.t,N&&N[0]]);document.getElementById('net').hidden=!NONET;if(s!==last&&has(['team','matches','news','table','match'],R)){last=s;paint(1);}else if(R==='match')detail(route()[1]);});}
function loop(){if(DEAD)return;clearTimeout(timer);load().then(function(){var on=all().some(function(m){return state(m)===1;});timer=setTimeout(loop,on?30000:120000);});}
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
/* the phone keeps our alerts closed: say it, and open its settings (a card on «فريقي», and a sheet right after he chose his club) */
function shut(){try{return !!(APP&&APP.alerts&&APP.alerts()===0);}catch(x){return false;}}
/* while the phone's own question is open we wait for the answer (v2.0, Android 13+: the sheet stayed although he had pressed Allow) */
function sheet(n){n=n>0?n:0;if(!shut()){if(n&&route()[0]==='team')paint(1);return;}if(document.querySelector('.sht'))return;if(!document.hasFocus()&&n<90){setTimeout(function(){sheet(n+1);},700);return;}var e=document.createElement('div');e.className='sht';e.innerHTML='<div role="dialog" aria-modal="true" aria-label="الإشعارات مقفولة"><b>🔔</b><h2>الإشعارات مقفولة</h2><p>افتحها عشان يوصلك الهدف والتشكيل</p><button data-set="1" class="go">افتح الإشعارات</button><button data-nosht="1">مش دلوقتي</button></div>';document.body.appendChild(e);var t=setInterval(function(){if(!document.body.contains(e))clearInterval(t);else if(!shut()){clearInterval(t);noSheet();if(route()[0]==='team')paint(1);}},700);}
function noSheet(){var e=document.querySelector('.sht');if(e)e.remove();}
var SHUT=null;document.addEventListener('visibilitychange',function(){if(document.hidden||!APP)return;var s=shut();if(s!==SHUT){SHUT=s;if(!s)noSheet();if(route()[0]==='team')paint(1);}});
function wOff(){try{return localStorage.getItem('k247app-w');}catch(x){return 1;}}
/* the Android part (widget + lock screen) learns the clubs through its own private link */
/* the phone's own switches: light the screen, read aloud, try an alert, is this phone signed up (APP.opt: from v1.12) */
var TRY=0;
function phoneRows(){if(!APP||!APP.opt)return '';function t(k,i,a,b){return '<button class="row" data-op="'+k+'"><i>'+i+'</i><span>'+a+'<small>'+b+'</small></span><u class="tg '+(APP.opt(k)?'on':'')+'"></u></button>';}
 var s=String(APP.signed()).split('/'),ok=+s[1]>0&&+s[0]>=+s[1];
 return '<div class="card" style="margin-top:12px">'+t('wake','💡','نوّر الشاشة','لما ييجي تنبيه والموبايل مقفول')+t('say','🔊','اقرا التنبيه بصوت',EN&&APP.lang?'After our sound, in English':'بعد الصوت بتاعنا، بالعربي')+(APP.voice&&APP.opt('say')?'<div class="vo" role="group" aria-label="الصوت">'+[['raneem','👩','رنيم'],['basel','👨','باسل']].map(function(x){var on=APP.voice()===x[0];return '<button data-vo="'+x[0]+'" aria-pressed="'+on+'" class="'+(on?'on':'')+'">'+x[1]+' '+x[2]+'</button>';}).join('')+'</div>':'')+'</div><div class="card" style="margin-top:12px"><button class="row" data-try="1"><i>🧪</i><span>جرّب تنبيه<small>'+(TRY?'اقفل الشاشة دلوقتي، جاي بعد ثواني':'هيوصلك بعد 8 ثواني، اقفل الشاشة واستنى')+'</small></span></button><div class="row"><i>'+(ok?'✅':'⏳')+'</i><span>'+(ok?'جهازك متسجل لتنبيهات فرقك':'جهازك لسه بيتسجل')+'<small>'+(ok?'كل التنبيهات اللي اخترتها هتوصل هنا':'سيب التطبيق مفتوح والنت شغال دقيقة')+'</small></span></div></div>';}
function toast(t){var x=document.createElement('div');x.className='tst';x.setAttribute('role','status');x.textContent=t;document.body.appendChild(x);setTimeout(function(){x.remove();},5000);}
/* alerts, widget, lock screen and the phone's voice speak the language of the screens (build 58, En.java) */
if(APP&&APP.lang)APP.lang(EN?'en':'ar');
if(APP&&APP.english)APP.english('en-us-x-iog','en-gb-x-rjs');   /* BOBOS 2 Jan 2027: woman's voice number 8 of his ten */
if(APP&&APP.intro){APP.intro('raneem','أنا رنيم، وهقرا التنبيهات من كورا توينتي فور سِفِن.');APP.intro('basel','أنا باسل، وهقرا التنبيهات من كورا توينتي فور سِفِن.');}
window.k247Say=function(ok){if(!ok)toast(APP.opt('say')?'الصوت ده مش موجود على موبايلك، فهيقرا بالصوت العربي اللي عندك':'مفيش صوت عربي على موبايلك. نزّله من الصفحة اللي هتفتح وارجع شغّلها');if((route()[0])==='alerts')paint(1);};
/* clock, city, weather of the header (same sources as the site) */
var WX=[[[0],'☀️','🌙','صافي'],[[1,2],'🌤️','🌙','غيوم خفيفة'],[[3],'☁️','☁️','غيوم'],[[45,48],'🌫️','🌫️','شبورة'],[[51,53,55,56,57],'🌦️','🌦️','رذاذ'],[[61,63,65,66,67],'🌧️','🌧️','مطر'],[[71,73,75,77,85,86],'🌨️','🌨️','ثلج'],[[80,81,82],'🌦️','🌦️','زخات مطر'],[[95,96,99],'⛈️','⛈️','رعد']],WB=0,SKYK='',UPNOW=0;
function kept(k,ms){try{var o=JSON.parse(localStorage.getItem(k)||'null');return o&&Date.now()-o.t<ms?o.v:null;}catch(x){return null;}}
function hold(k,x){try{localStorage.setItem(k,JSON.stringify({t:Date.now(),v:x}));}catch(z){}}
function sky(){if(DEAD)return;var c=document.querySelectorAll('#wt>*');if(c.length<3)return;var k=clock(Date.now()/1000),g=kept(EN?'k247app-geoe':'k247app-geo',72*36e5),w=kept('k247app-wx',3*36e5),i=null;
 c[1].textContent=k[0]+' '+k[1];c[0].textContent=g&&g.c?'📍 '+g.c:'';
 if(w)WX.forEach(function(x){if(x[0].indexOf(w.k)>=0)i=x;});c[2].textContent=w?(i?(w.d?i[1]:i[2])+' ':'')+Math.round(w.t)+'°'+(i?' '+i[3]:''):'';
 /* the header is the visitor's real sky, moving, as on the site (assets/sky.js; BOBOS 29 Dec 2026 «بالظبط حركات»); no weather = the stadium picture stays */
 if(w&&w.t+'|'+w.k+'|'+w.d+'|'+w.ss!==SKYK&&UPNOW&&window.K247_SKY){SKYK=w.t+'|'+w.k+'|'+w.d+'|'+w.ss;window.K247_SKY({weather_code:w.k,wind_speed_10m:w.w,is_day:w.d,sr:w.sr,ss:w.ss});}}
function skyLoad(){if(DEAD)return;if(WB||document.hidden)return;WB=1;var js=function(r){return r.json();},g=kept(EN?'k247app-geoe':'k247app-geo',36e5);
 (g?Promise.resolve(g):fetch('https://ipwho.is/?fields=city,latitude,longitude,success').then(js).then(function(d){if(!d||!d.success)throw 0;var o={c:d.city,a:d.latitude,o:d.longitude};
  return fetch('https://api.bigdatacloud.net/data/reverse-geocode-client?latitude='+o.a+'&longitude='+o.o+'&localityLanguage='+(EN?'en':'ar')).then(js).then(function(a){var n=a&&(a.city||a.locality);if(n)o.c=n.replace(/^(مدينة|مركز|قسم)\s+/,'');}).catch(function(){}).then(function(){hold(EN?'k247app-geoe':'k247app-geo',o);return o;});}))
 .then(function(o){sky();if(kept('k247app-wx',18e5))return;return fetch('https://api.open-meteo.com/v1/forecast?latitude='+(+o.a).toFixed(2)+'&longitude='+(+o.o).toFixed(2)+'&current=temperature_2m,weather_code,is_day,wind_speed_10m&daily=sunrise,sunset&timeformat=unixtime&timezone=auto&forecast_days=1').then(js).then(function(r){if(r&&r.current)hold('k247app-wx',{t:r.current.temperature_2m,k:r.current.weather_code,d:r.current.is_day,w:r.current.wind_speed_10m,sr:r.daily&&r.daily.sunrise?r.daily.sunrise[0]:0,ss:r.daily&&r.daily.sunset?r.daily.sunset[0]:0});});})
 .catch(function(){}).then(function(){WB=0;sky();});}
sky();skyLoad();setInterval(sky,5000);setInterval(skyLoad,3e5);document.addEventListener('visibilitychange',function(){if(!document.hidden){sky();skyLoad();}});
function tellPhone(x){clearTimeout(tt);if(!DROID||!P)return;if(APP){APP.follow([P.main].concat(Object.keys(P.f).filter(function(s){return s!==P.main;})).map(function(s){return s+':'+P.f[s];}).join(','),P.ls!==0);if(x===1)APP.settings();return;}location.href='intent://follow?t='+[P.main].concat(Object.keys(P.f).filter(function(s){return s!==P.main;})).map(function(s){return NATIVE?s+':'+P.f[s]:s;}).join(',')+'&ls='+(P.ls===0?0:1)+(x===1?'&set=1':'')+'#Intent;scheme=kora247;package=online.kora247.app;end';}
/* the looks: white, dark and the three BOBOS sent */
var LK=[['white','الأبيض','wh'],['dark','الداكن','dk'],['red','الأحمر','red'],['blue','الأزرق','blue'],['green','الأخضر','green']],NAVC={white:'#f1f2f5',dark:'#101013',red:'#050506',blue:'#020a2a',green:'#01251a'};
function lookNow(){var l=ls('k247app-look');return NAVC[l]?l:ls('k247app-dark')==='1'?'dark':'white';}
function look(l){if(!NAVC[l])l='white';ls('k247app-look',l);var h=document.documentElement;h.className={white:'k wh',dark:'dark k dk'}[l]||'dark k '+l;if(APP)APP.bars(NAVC[l],l!=='white');}
S.look=function(){var n=lookNow();return '<h1>شكل التطبيق</h1><p class="g">اختار الشكل اللي يعجبك</p><div class="lks">'+LK.map(function(x){return '<button data-lk="'+x[0]+'" class="'+(n===x[0]?'on':'')+'" aria-pressed="'+(n===x[0])+'"><span class="pv '+x[2]+'"><s><img src="/assets/logo-clear.png" alt="" ><img src="/m/b-bell.webp" alt=""></s><i>'+im(P?P.main:'ahly')+'<b>'+ar('8:00')+'</b><img src="/m/c/egypt.webp" alt=""></i><u>'+[2,27,12,23].map(function(q){return '<b>'+ar(q)+'</b>';}).join('')+'</u><p></p></span>'+x[1]+(n===x[0]?' ✓':'')+'</button>';}).join('')+'</div>';};
function share(){if(!SH)return;if(APP)APP.share(SH[0],SH[1]);else if(navigator.share)navigator.share({title:SH[0],url:SH[1]}).catch(function(){});}
/* a picture that did not arrive (weak net, or the site was just being updated) is asked for again, three times, past any stored failure */
document.addEventListener('error',function(ev){var i=ev.target;if(!i||i.tagName!=='IMG')return;var n=+(i.dataset.re||0),u=i.getAttribute('src')||'';if(n>2||!u||/^data:/.test(u))return;i.classList.add('er');i.onload=function(){i.classList.remove('er');};i.dataset.re=n+1;if(i.dataset.b){i.src=i.dataset.b;delete i.dataset.b;return;}setTimeout(function(){if(i.isConnected)i.src=u.replace(/[?&]re=\d+$/,'')+(u.replace(/[?&]re=\d+$/,'').indexOf('?')<0?'?':'&')+'re='+Date.now();},[1200,5000,15000][n]);},true);
document.addEventListener('click',function(ev){var b=ev.target.closest('button,a');if(!b)return;var d=b.dataset;
 if(b.tagName==='A'&&b.getAttribute('href')){ev.preventDefault();var hr=b.getAttribute('href');if(hr.charAt(0)==='#')return go(hr.slice(1));var w=way(hr);if(w)return go(w);if(/^(https?|mailto|tel):/.test(hr)&&!/kora247\.online/.test(hr)){if(APP)APP.open(hr);else window.open(hr,'_blank');}return;}
 if(d.tell){SH=['كل الكورة في مكان واحد: نتائج وأخبار وجداول ⚽',url('/')];share();return;}
 if(d.lang){lang();return;}
 if(d.bot){if(BOT.show)BOT.show();return;}
 if(d.go){if(d.go==='pick')pick=null;go(d.go);}
 else if(d.back)back();else if(d.mm){var mq=(ME||[]).filter(function(m){return m.id===d.mm;})[0];if(mq){SH=[mq.title,url('/memes/'+mq.id+'.html')];share();}}else if(d.share)share();else if(d.sv)saved(d.sv);else if(d.vt)vote(b.closest('.lk').dataset.like,+d.vt);
 else if(d.lt){LT=+d.lt;paint();show();}else if(d.in){ST[ST.length-1]='intl/'+d.in;put('intl/'+d.in);paint();}
 else if(d.md){MD=d.md;paint();show();}else if(d.nf){NF=d.nf;NC=20;paint();show();}else if(d.more){NC+=20;paint(1);}
 else if(d.tab){X[route()[1]].tab=d.tab;paint(1);}
 else if(d.pl){PL=+d.pl;paint(1);}
 else if(d.pk){var i=pick.indexOf(d.pk);if(i<0&&pick.length>=30)return toast('ثلاثين فريق هو الحد الأقصى');if(i<0)pick.push(d.pk);else pick.splice(i,1);paint(1);}
 else if(d.done){if(!pick.length)return;var o=P||{},f={};pick.forEach(function(s,i){f[s]=o.f&&o.f[s]!=null?o.f[s]:i?'g':'glbn';});var was=!!P;P={main:pick[0],f:f,ls:o.ls===0?0:1};pick=null;save();tellPhone();later();if(was){back();loop();}else{home();paint();if(PEND){var g=PEND;PEND='';go(g);}loop();}setTimeout(function(){sheet(0);},900);}
 else if(d.al){var x=P.f[d.al];P.f[d.al]=has(x,d.k)?x.replace(d.k,''):x+d.k;save();paint(1);}
 else if(d.main){P.main=d.main;save();paint();tellPhone();}
 else if(d.vo){APP.voice(d.vo);paint(1);}else if(d.op){APP.set(d.op,!APP.opt(d.op));paint(1);}else if(d.try){try{APP.test('كورا توينتي فور سِفِن. هدف. الأهلي واحد، الاتحاد صفر.');}catch(x){APP.test();}TRY=1;paint(1);setTimeout(function(){TRY=0;if(route()[0]==='alerts')paint(1);},9000);}
 else if(d.ls){P.ls=P.ls===0?1:0;save();paint(1);tellPhone();}
 else if(d.wg||d.wx){try{localStorage.setItem('k247app-w','1');}catch(x){}paint(1);if(d.wg&&APP)APP.widget();}
 else if(d.perm)perm();else if(d.nosht)noSheet();else if(d.set){noSheet();tellPhone(1);}
 else if(d.lk){look(d.lk);paint(1);keep();}
});
addEventListener('hashchange',function(){var h=location.hash.slice(1)||'team';if(h!==ST[ST.length-1])go(h);});
(function(){var h='';if(APP){try{h=way(APP.start()||'');}catch(x){}}h=h||ST[0];ST=['team'];put('team');if(h!=='team')go(h);else paint();if(APP){look(lookNow());if(P)tellPhone();setTimeout(function(){APP.ready();},60);}})();
/* first the screen, then the extras: the moving sky and the bot start a second later, so the app opens as fast as before */
setTimeout(function(){UPNOW=1;sky();var b=document.createElement('script');b.src=window.K247BOTSRC||'/assets/bot.js';document.body.appendChild(b);},1000);
loop();
if(!APP&&'serviceWorker' in navigator)navigator.serviceWorker.register('/sw.js').catch(function(){});
if(!NATIVE)setTimeout(function(){var s=document.createElement('script');s.src='https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js';s.defer=true;document.head.appendChild(s);},1200);
})();
