// Kora247 site bot (26 Dec 2026, BOBOS). Answers ONLY from our own site files: live/data.json (+ kora-live), live/tables.json, search.json. No outside AI, no key, no cost.
// Built by gen/bot/make_bot.py (it fills NAMES and LEAGUES). Animations: assets/bot/*.webp cut from BOBOS's own video.
(function(){'use strict';
var en=false;try{en=localStorage.getItem('k247lang')==='en'||/[?&]lang=en/.test(location.search);}catch(e){}
if(en||window.K247BOT)return;window.K247BOT=1;
var A='/assets/bot/',V='?v=1',NAMES=__NAMES__,COMP=__COMP__;
var LORD=[233,714,895,12,20,6,29,1,2,3,848,39,48,45,140,143,135,137,78,81,61,66,307,203,10];
var ON=['1H','2H','ET','BT','P','LIVE','INT','HT'],DONE=['FT','AET','PEN'];
var LG=[[233,'الدوري المصري','/table.html',['المصري','مصر','الممتاز']],[39,'الدوري الإنجليزي','/tables.html',['الانجليزي','انجلترا','البريميرليج','بريميرليج']],[140,'الدوري الإسباني','/tables.html',['الاسباني','اسبانيا','الليجا','ليجا']],[135,'الدوري الإيطالي','/tables.html',['الايطالي','ايطاليا','الكالتشيو']],[78,'الدوري الألماني','/tables.html',['الالماني','المانيا','البوندسليجا']],[61,'الدوري الفرنسي','/tables.html',['الفرنسي','فرنسا']],[307,'الدوري السعودي','/tables.html',['السعودي','السعوديه','روشن']],[203,'الدوري التركي','/tables.html',['التركي','تركيا']]];
// other ways people write a club
var ALIAS={'Al Ahly':['الاهلي','اهلي','الاحمر','المارد الاحمر','القلعه الحمراء'],'Zamalek SC':['الزمالك','زمالك','الابيض','القلعه البيضاء'],'Pyramids FC':['بيراميدز','بيراميذز','براميدز'],'Al Ittihad':['الاتحاد السكندري','الاتحاد','زعيم الثغر'],'Ceramica Cleopatra':['سيراميكا'],'Future FC':['مودرن','مودرن سبورت','فيوتشر'],'AL Masry':['المصري البورسعيدي','النادي المصري','المصري'],'Enppi':['انبي','الشرقيه انبي'],'National Bank of Egypt':['البنك الاهلي','البنك'],'Ghazl El Mehalla':['المحله','غزل المحله'],'El Geish':['طلائع الجيش','الطلائع'],'El Mokawloon':['المقاولون','المقاولين','المقاولون العرب'],'Petrojet':['منتخب السويس','بتروجت','بتروجيت'],'Abu Qair Semad':['ابو قير'],'Wadi Degla':['وادي دجله','دجله'],'Masr':['زد'],
'Manchester City':['السيتي','مان سيتي','مانشستر سيتي'],'Manchester United':['اليونايتد','مان يونايتد','مانشستر يونايتد'],'Liverpool':['ليفربول'],'Tottenham':['توتنهام','السبيرز'],'Arsenal':['ارسنال','الارسنال'],'Barcelona':['برشلونه','البرسا','برسا','بارسا'],'Real Madrid':['ريال مدريد','الريال','مدريد'],'Paris Saint Germain':['باريس','باريس سان جيرمان','سان جيرمان'],'Bayern München':['بايرن','البايرن','بايرن ميونخ'],'Al-Hilal Saudi FC':['الهلال'],'Al-Nassr':['النصر'],'Al-Ahli Jeddah':['الاهلي السعودي','اهلي جده'],'Al-Ittihad FC':['اتحاد جده','الاتحاد السعودي'],'Inter':['انتر','انتر ميلان'],'AC Milan':['ميلان'],'Juventus':['يوفنتوس','اليوفي','يوفي']};
function norm(s){return String(s||'').replace(/[\u064B-\u065F\u0670\u0640]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه').replace(/ؤ/g,'و').replace(/ئ/g,'ي').replace(/[٠-٩]/g,function(c){return c.charCodeAt(0)-1632;}).replace(/[^\u0621-\u064Aa-zA-Z0-9]+/g,' ').toLowerCase().trim().replace(/(^| )ابن (?=شرقي|شرق)/g,'$1بن ');}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function nm(d,t){return NAMES[t]||(d&&d.names&&d.names[t])||t;}
function inn(a,x){return a.indexOf(x)>=0;}
var cache={};
function j(u){return cache[u]&&Date.now()-cache[u].t<120000?cache[u].p:(cache[u]={t:Date.now(),p:fetch(u,{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json();}).catch(function(e){delete cache[u];throw e;})}).p;}
function data(){return window.K247L?window.K247L.get():j('/live/data.json');}
function cairo(add){return new Intl.DateTimeFormat('en-CA',{timeZone:'Africa/Cairo',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date(Date.now()+(add||0)*864e5));}
function dayAr(s){if(s===cairo())return'النهارده';if(s===cairo(1))return'بكره';return new Date(s+'T12:00:00Z').toLocaleDateString('ar-EG-u-nu-latn',{weekday:'long',day:'numeric',month:'long',timeZone:'UTC'});}
function t12(t){var a=String(t||'').split(':'),h=+a[0];if(a.length<2)return'';return(h%12||12)+':'+a[1]+(h<12?' صباحًا':' مساءً');}
// ---- which clubs / league does the question name
var DICT=[];Object.keys(NAMES).forEach(function(k){var w=(ALIAS[k]||[]).concat([norm(NAMES[k])]);w.forEach(function(x){if(x.length>1)DICT.push([norm(x),k]);});});
DICT.sort(function(a,b){return b[0].length-a[0].length;});
function clubs(q){var s=' '+q+' ',out=[];DICT.forEach(function(e){['','و','ل','ب','ف'].forEach(function(p){var w=e[0],pat=' '+p+w+' ';if(p==='ل'&&/^ال/.test(w))pat=' لل'+w.slice(2)+' ';var i=s.indexOf(pat);if(i<0)return;s=s.slice(0,i)+' '+Array(pat.length-1).join('~')+' '+s.slice(i+pat.length);if(!out.some(function(o){return o.k===e[1];}))out.push({k:e[1],i:i});});});var a=out.sort(function(a,b){return a.i-b.i;}).map(function(o){return o.k;});a.left=s.replace(/~+/g,' ').trim();return a;}
function league(q){var w=q.split(' '),r=null;if(!/(دوري|جدول|ترتيب|ليجا|بريمير|بوندس|كالتشيو|روشن|ماتشات|مباريات)/.test(q))return null;LG.forEach(function(l){if(!r&&l[3].some(function(x){return inn(w,x);}))r=l;});return r;}
function rowsOf(id,d){if(id===233)return Promise.resolve(d.egypt_table||[]);return j('/live/tables.json').then(function(t){var r=((t.leagues||{})[id]||{}).rows||[];return window.K247L?window.K247L.table(d,id,r):r;});}
function findRow(team,d){var r=(d.egypt_table||[]).filter(function(x){return x.team===team;})[0];if(r)return Promise.resolve({r:r,l:LG[0],n:d.egypt_table.length});return j('/live/tables.json').then(function(t){var o=null;LG.slice(1).forEach(function(l){var a=((t.leagues||{})[l[0]]||{}).rows||[];if(window.K247L)a=window.K247L.table(d,l[0],a);a.forEach(function(x){if(x.team===team)o={r:x,l:l,n:a.length};});});return o;});}
function isToday(d){return String(d.updated||'').slice(0,10)===cairo();}
function line(d,f){var h=esc(nm(d,f.home)),a=esc(nm(d,f.away)),s=f.status;
 if(inn(ON,s))return'<i class="g"></i><b>'+h+' '+(f.gh||0)+' - '+(f.ga||0)+' '+a+'</b><small>'+(s==='HT'?'استراحة':f.elapsed?'الدقيقة '+f.elapsed:'شغالة دلوقتي')+'</small>';
 if(inn(DONE,s))return'<b>'+h+' '+f.gh+' - '+f.ga+' '+a+'</b><small>انتهت</small>';
 if(inn(['PST','CANC','ABD'],s))return'<b>'+h+' × '+a+'</b><small>مؤجلة أو ملغية</small>';
 return'<b>'+h+' × '+a+'</b><small>'+(f.date?dayAr(f.date)+' ':'')+t12(f.time)+'</small>';}
function list(d,a){return'<ul>'+a.map(function(f){return'<li>'+line(d,f)+'</li>';}).join('')+'</ul>';}
function lk(u,t){return'<a class="go" href="'+esc(u)+'">'+esc(t)+'</a>';}
function today(d,lid){var a=isToday(d)?(d.fixtures||[]).filter(function(f){return lid?f.league_id===lid:inn(LORD,f.league_id);}):[];a.sort(function(x,y){return LORD.indexOf(x.league_id)-LORD.indexOf(y.league_id)||String(x.time).localeCompare(y.time);});return a;}
function group(d,a){var out='',c=null,b=[];function fl(){if(b.length)out+='<p class="h">'+esc(COMP[c]||'')+'</p>'+list(d,b);b=[];}a.forEach(function(f){if(f.league_id!==c){fl();c=f.league_id;}b.push(f);});fl();return out;}
// ---- search in our stories
var STOP={};'في من على الى عن مع هو هي ده دي دا ايه اي ما مين فين ليه ازاي كام هل كان كانت اللي الي هيكون امتي متي او ثم يا انا انت عايز عاوز اعرف قولي قول لي عندك حاجه اخر اخبار الاخبار خبر ماتشه ماتشها ماتشهم الماتش الماتشات المباراه المباريات جديد الجديد النهارده اليوم دلوقتي بكره امبارح لو سمحت ممكن عن لاعب نادي فريق ماتش مباراه مباريات ماتشات نتيجه نتايج النتيجه النتايج هيلعب يلعب بيلعب لعب هيلعبوا الجاي الجايه القادم القادمه المقبل المقبله معاد ميعاد موعد مواعيد الساعه ترتيب ترتيبه جدول مركز المركز الكام نقط نقطه نقاط رصيد دوري الدوري كسب كسبت فاز خسر خسرت اتعادل اتغلب عمل عملوا عملت قدام ضد امام مباشر لايف شغال شغاله الان متصدر المتصدر الصداره الاول الفرق بين صفحه بتوقيت القاهره فيه بقي طيب عايزه بدا بدات اه لا'.split(' ').forEach(function(w){STOP[w]=1;});
function stem(w){w=w.replace(/^(وال|بال|فال|كال|لل|ال)/,'');return w.length>4?w.replace(/(ات|ين|ون|ها|هم)$/,''):w;}
var IDX=null;
function index(){return IDX?Promise.resolve(IDX):j('/search.json').then(function(a){var df={};a.forEach(function(s){s._t=norm(s.t).split(' ').map(stem);s._x=norm(s.g+' '+s.x).split(' ').map(stem);var seen={};s._t.concat(s._x).forEach(function(w){seen[w]=1;});s._s=seen;for(var w in seen)df[w]=(df[w]||0)+1;});return IDX={a:a,df:df};});}
function search(q,score){return index().then(function(I){var w=norm(q).split(' ').filter(function(x){return x.length>1&&!STOP[x];}).map(stem).filter(function(x,i,a){return x.length>1&&a.indexOf(x)===i;});if(!w.length)return[];var N=I.a.length,tot=0,W=w.map(function(x){var v=I.df[x]?Math.log(1+N/(1+I.df[x])):1.2;tot+=v;return v;});
 return I.a.map(function(s,k){var c=0,b=0,th=0;w.forEach(function(x,i){if(inn(s._t,x)){c+=W[i];b+=W[i]*1.6;th++;}else if(s._s[x]){c+=W[i];b+=W[i]*.7;}});if(!th&&!(w.length===1&&I.df[w[0]]<12))b=0;if(score&&!(/\d+\s*[-–]\s*\d+/.test(s.t+' '+s.x)&&/(فوز|يفوز|فاز|تعادل|خسار|هزيم|يهزم|يسقط|يخطف|يعود من بعيد|يفلت|ينجو)/.test(norm(s.t))))b=0;return{s:s,c:c/tot,b:b*(1-.6*k/N)};}).filter(function(o){return o.c>=(w.length>2?.5:.62)&&o.b>0;}).sort(function(a,b){return b.b-a.b;}).map(function(o){o.w=w;return o;});});}
function best(o,score){var p=o.s.x.split(/(?<=[.؟!])\s+/).slice(0,-1),r='',m=0;p.forEach(function(x,i){if(!i&&p.length>1&&!score)return;var n=norm(x).split(' ').map(stem),c=o.w.filter(function(w){return inn(n,w);}).length+(i===1?.2:0)+(score&&/\d+\s*[-–]\s*\d+/.test(x)?5:0);if(c>m&&x.length<330){m=c;r=x;}});return r;}
function stories(r,n){return r.slice(0,n).map(function(o){var s=o.s||o;return'<a class="st" href="'+esc(s.u)+'">'+esc(s.t)+'<small>'+esc(s.d)+'</small></a>';}).join('');}
function found(q,head,score){return search(q,score).then(function(r){if(!r.length)return null;var b=best(r[0],score);return(head||'لقيتلك ده في موقعنا:')+(b?'<p>'+esc(b)+'</p>':'')+stories(r,3);});}
function latest(team){return index().then(function(I){var a=I.a;if(team){var t=stem(norm(team).split(' ').pop());a=a.filter(function(s){return s.g===team||inn(s._t,t);});}return a.slice(0,4);});}
var NO='سؤالك ده مش لاقي إجابته عندنا. أنا بجاوب عن الكورة من أخبار ونتايج موقعنا بس. جرب تكتب اسم لاعب أو نادي، أو اختار من هنا:';
var NOFB=/(ازاي اعمل|اعمل \S+ ازاي|طقس|الجو |دولار|ذهب|سياس|رييس الجمهور|طبخ|وصفه|اكله|فيلم|مسلسل|اغنيه|دواء|دكتور|علاج|نكته|برمج|رياضيات|عاصمه)/;
// ---- the answer
function answer(raw){var q=norm(raw),l=league(q),c=clubs(q.replace(/(^| )(ال|لل|بال)?(دوري|جدول|كاس|سوبر|منتخب) (ال)?(مصري|مصر|سعودي|ممتاز)( |$)/g,' ')),W1=q.split(' ')[0],left=c.left.split(' ').filter(function(w){return w.length>1&&!STOP[w]&&!(l&&inn(l[3],w));});
 if(/^(سلام|السلام|اهلا|هاي|هلا|صباح|مساء|ازيك|hello|hi|هالو|الو)$/.test(W1)&&q.split(' ').length<5&&!/ماتش|مباراه|ترتيب|اخبار|نتيجه/.test(q))return Promise.resolve('أهلاً بيك في كورة 247! اسألني عن أي ماتش أو نتيجة أو ترتيب أو خبر.');
 if(/(شكرا|تسلم|متشكر|حبيبي|الله ينور)/.test(q)&&q.split(' ').length<5)return Promise.resolve('العفو! أنا هنا في أي وقت.');
 if(/(انت مين|اسمك|بتعمل ايه|تعرف ايه|مين انت|ساعدني|مساعده)/.test(q))return Promise.resolve('أنا بوت كورة 247. بجاوب من موقعنا عن: ماتشات النهارده، النتايج المباشرة، معاد ماتش أي فريق، ترتيب الدوريات، وأخبار اللاعبين والأندية.');
 return data().then(function(d){
  var wantT=/(ترتيب|جدول|مركز|نقط|نقاط|رصيد|متصدر|الصداره|يتصدر|الاول في)/.test(q),wantD=/(الفرق|فرق النقاط|بين)/.test(q),
   wantN=/(امتي|متي|معاد|ميعاد|موعد|مواعيد|الجاي|القادم|القادمه|المقبل|هيلعب|يلعب|الساعه كام|بكره|الجايه)/.test(q),
   wantR=/(نتيجه|كسب|كسبنا|فاز|خسر|اتغلب|اتعادل|كام كام|انتهت|عمل ايه|عملوا ايه|عملت ايه|سكور|اخر ماتش|اخر مباراه|امبارح|النتيجه)/.test(q),
   wantL=/(مباشر|لايف|شغال|دلوقتي|الان|نتايج)/.test(q),wantM=/(ماتش|مباراه|مباريات|ماتشات|بيلعب|هيلعب|يلعب)/.test(q),wantW=/(اخبار|خبر|جديد)/.test(q);
  if(left.length&&!/^(الجوله|جوله)$/.test(left[0]))return(NOFB.test(q+' ')&&!c.length)?null:found(raw).then(function(x){return x||(c.length?go():null);});
  return go();
  function go(){
  // two clubs: a match between them or the gap in points
  if(c.length>1&&(wantD||wantT)&&!wantM)return Promise.all([findRow(c[0],d),findRow(c[1],d)]).then(function(a){if(!a[0]||!a[1]||a[0].l!==a[1].l)return found(raw)||NO;var x=a[0].r,y=a[1].r,g=Math.abs(x.pts-y.pts),up=x.rank<y.rank?x:y,dn=up===x?y:x;return'<b>'+esc(nm(d,up.team))+'</b> رصيده '+up.pts+' نقطة (المركز '+up.rank+') و<b>'+esc(nm(d,dn.team))+'</b> رصيده '+dn.pts+' نقطة (المركز '+dn.rank+').<p>'+(g?'الفرق '+g+(g>2&&g<11?' نقاط':g===2?' (نقطتين)':' نقطة')+' لصالح '+esc(nm(d,up.team))+'.':'الاتنين متساويين في النقاط.')+'</p>'+lk(a[0].l[2],'الجدول كامل');});
  if(c.length&&wantT)return findRow(c[0],d).then(function(o){if(!o)return found(raw);var r=o.r;return'<b>'+esc(nm(d,r.team))+'</b> في المركز '+r.rank+' من '+o.n+' في '+o.l[1]+'، ورصيده '+r.pts+' نقطة.<p>لعب '+r.p+': فاز '+r.w+' وتعادل '+r.d+' وخسر '+r.l+'. سجل '+r.gf+' واستقبل '+r.ga+'.</p>'+lk(o.l[2],'الجدول كامل');});
  if(!c.length&&wantT){var g=l||LG[0];return rowsOf(g[0],d).then(function(r){if(!r.length)return null;var n=/(متصدر|الاول|الصداره|يتصدر)/.test(q)?0:1;if(!n)return'متصدر '+g[1]+' هو <b>'+esc(nm(d,r[0].team))+'</b> برصيد '+r[0].pts+' نقطة من '+r[0].p+' مباراة، وبعده '+esc(nm(d,r[1].team))+' برصيد '+r[1].pts+'.'+lk(g[2],'الجدول كامل');return'<p class="h">'+g[1]+'</p><ol>'+r.slice(0,6).map(function(x){return'<li><b>'+esc(nm(d,x.team))+'</b><small>'+x.pts+' نقطة</small></li>';}).join('')+'</ol>'+lk(g[2],'الجدول كامل');});}
  if(c.length>1||(c.length&&(wantN||wantR||wantL||wantM))){
   var mine=function(f){return c.every(function(k){return f.home===k||f.away===k;});},t=isToday(d)?(d.fixtures||[]).filter(mine):[],rd=((d.egypt_round||{}).matches||[]).filter(mine),nx=d.next&&mine(d.next)?[d.next]:[];
   var up=t.filter(function(f){return!inn(DONE,f.status);}),fin=t.filter(function(f){return inn(DONE,f.status);}).concat(rd.filter(function(f){return inn(DONE,f.status)&&f.date!==cairo();}));
   var fut=rd.concat(nx).filter(function(f){return f.status==='NS'&&f.date>=cairo();}).sort(function(a,b){return(a.ts||0)-(b.ts||0);});
   if(wantR&&!wantN||(fin.length&&!up.length&&!wantN)){if(fin.length)return'النتيجة:'+list(d,fin.slice(0,1))+lk('/live.html','كل النتايج');var lv=up.filter(function(f){return inn(ON,f.status);});if(lv.length)return'الماتش شغال دلوقتي:'+list(d,lv)+lk('/live.html','تابع لحظة بلحظة');return found(c.map(function(k){return nm(d,k);}).join(' '),"آخر نتيجة كتبنا عنها:",true).then(function(x){return x||found(raw);});}
   if(up.length)return(inn(ON,up[0].status)?'الماتش شغال دلوقتي:':'الماتش النهارده بتوقيت القاهرة:')+list(d,up.slice(0,1))+lk('/live.html','صفحة المباريات');
   if(fut.length)return'الماتش الجاي بتوقيت القاهرة:'+list(d,fut.slice(0,1));
   return found(raw,'معاد الماتش الجاي مش عندي لسه، بس لقيتلك:').then(function(x){return x||'معاد الماتش الجاي لـ '+esc(nm(d,c[0]))+' مش عندي لسه.';});}
  if(/بكره/.test(q)&&(wantM||wantN)){var tm=((d.egypt_round||{}).matches||[]).filter(function(f){return f.date===cairo(1);});return tm.length?'ماتشات الدوري المصري بكره بتوقيت القاهرة:'+list(d,tm)+lk('/league.html','الدوري المصري'):'مفيش ماتشات في الدوري المصري بكره حسب الجدول اللي عندي.'+lk('/live.html','صفحة المباريات');}
  if(/(الجوله|جوله)/.test(q)&&d.egypt_round){return'<p class="h">الجولة '+d.egypt_round.num+' من الدوري المصري</p>'+list(d,d.egypt_round.matches||[]);}
  if(!c.length&&(wantL||wantM||(wantN&&!wantW))){var a=today(d,l&&l[0]);if(wantL&&!/اليوم|النهارده/.test(q)){var on=a.filter(function(f){return inn(ON,f.status);});if(on.length)return'شغال دلوقتي:'+group(d,on)+lk('/live.html','تابع لحظة بلحظة');}
   if(!a.length)return'مفيش مباريات '+(l?'في '+l[1]:'مهمة')+' النهارده.'+lk('/live.html','كل المباريات');return(wantL&&!/اليوم|النهارده/.test(q)?'مفيش ماتش كبير شغال دلوقتي. ':'')+'مباريات النهارده بتوقيت القاهرة:'+group(d,a.slice(0,10))+lk('/live.html','كل المباريات');}
  if(l&&!c.length)return rowsOf(l[0],d).then(function(r){return r.length?'<p class="h">'+l[1]+'</p><ol>'+r.slice(0,6).map(function(x){return'<li><b>'+esc(nm(d,x.team))+'</b><small>'+x.pts+' نقطة</small></li>';}).join('')+'</ol>'+lk(l[2],'الجدول كامل'):null;});
  if(!c.length&&wantR)return index().then(function(I){var a=I.a.filter(function(s){return/\d+\s*[-–]\s*\d+/.test(s.x)&&/(فوز|يفوز|فاز|تعادل|خسار|هزيم|يهزم|يسقط|يخطف)/.test(norm(s.t));});return'آخر النتايج اللي كتبنا عنها:'+stories(a,4)+lk('/live.html','مباريات النهارده');});
  var rest=q.split(' ').filter(function(w){return!STOP[w];});
  if((wantW&&rest.length===0)||/^(اخر الاخبار|الاخبار|اخبار)$/.test(q))return latest().then(function(a){return'آخر الأخبار عندنا:'+stories(a,4);});
  if(c.length===1&&(rest.length<=NAMES[c[0]].split(' ').length))return latest(NAMES[c[0]]).then(function(a){return a.length?'آخر أخبار '+esc(nm(d,c[0]))+':'+stories(a,4):null;});
  if(NOFB.test(q+' ')&&!c.length)return null;
  return found(raw);
  }
 }).then(function(x){return x||NO;});}
window.K247BOT_ANSWER=answer;
// ---- look
var css='#kb{position:relative;z-index:6;flex:0 0 auto;width:128px;height:130px;margin-inline-start:auto;padding:0;border:0;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent;filter:drop-shadow(0 4px 8px rgba(0,0,0,.5))}#kb img{width:100%;height:100%;object-fit:contain;display:block}#kb.off{visibility:hidden}'
+'#kbt{position:absolute;bottom:calc(100% - 6px);left:50%;transform:translateX(-50%);background:#fff;color:#141416;font:800 14px/1.5 Cairo,Tahoma,sans-serif;padding:3px 12px;border-radius:12px;box-shadow:0 4px 10px rgba(0,0,0,.45);white-space:nowrap}'
+'#kp{position:fixed;right:12px;bottom:12px;z-index:10001;width:370px;height:min(600px,calc(100vh - 24px));display:none;flex-direction:column;background:#141417;border:1px solid #3a3a40;border-radius:16px;overflow:hidden;box-shadow:0 14px 44px rgba(0,0,0,.7);direction:rtl;text-align:right;color:#fff;font-family:Cairo,Tahoma,sans-serif}#kp.on{display:flex}'
+'#kp *{box-sizing:border-box}#kp header{display:flex;align-items:center;gap:10px;background:#b30c0c;padding:6px 12px;flex:0 0 auto}#kp header img{width:62px;height:64px;object-fit:contain}#kp header b{font-size:18px;display:block;line-height:1.35}#kp header span{font-size:13px;line-height:1.4;display:block}#kx{margin-inline-start:auto;width:44px;height:44px;border:0;border-radius:50%;background:rgba(0,0,0,.28);color:#fff;font-size:26px;line-height:1;cursor:pointer;flex:0 0 auto}'
+'#kl{flex:1;overflow-y:auto;padding:12px;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}#kl .m{max-width:88%;width:fit-content;padding:10px 13px;border-radius:14px;margin:0 0 10px;font-size:16px;line-height:1.75;overflow-wrap:anywhere}#kl .b{background:#26262b;border-start-start-radius:3px}#kl .u{background:#d90f0f;margin-inline-start:auto;border-start-end-radius:3px;font-weight:700}#kl p{margin:6px 0 0}#kl .h{font-weight:900;color:#ff8f8f;margin:6px 0 2px}'
+'#kl ul,#kl ol{list-style:none;margin:6px 0 0;padding:0}#kl ol{counter-reset:n}#kl li{padding:7px 0;border-top:1px solid #3a3a40;line-height:1.5}#kl ol li{counter-increment:n}#kl ol li::before{content:counter(n) "- ";font-weight:900;color:#ff8f8f}#kl small{color:#c9c9cf;font-size:14px;margin-inline-start:8px;white-space:nowrap}#kl .g{display:inline-block;width:9px;height:9px;border-radius:50%;background:#2ecc55;margin-inline-end:6px}'
+'#kl .st{display:block;color:#fff;text-decoration:none;font-weight:800;padding:9px 0;border-top:1px solid #3a3a40;margin-top:6px;line-height:1.6}#kl .st small{display:block;margin:0;font-weight:400}#kl .go{display:inline-block;margin-top:9px;background:#fff;color:#b30c0c;font-weight:900;text-decoration:none;padding:6px 14px;border-radius:9px}'
+'#kq{display:flex;gap:7px;overflow-x:auto;padding:8px 12px;flex:0 0 auto;scrollbar-width:none}#kq::-webkit-scrollbar{display:none}#kq button{flex:0 0 auto;border:1px solid #d90f0f;background:#1d1d21;color:#fff;font:inherit;font-weight:800;font-size:14px;padding:8px 13px;border-radius:18px;cursor:pointer}'
+'#kf{display:flex;gap:8px;padding:8px 12px calc(10px + env(safe-area-inset-bottom));background:#0d0d0f;flex:0 0 auto}#ki{flex:1;min-width:0;height:46px;border:1px solid #4a4a52;border-radius:12px;background:#fff;color:#141416;font:inherit;font-size:16px;padding:0 13px}#kf button{height:46px;padding:0 17px;border:0;border-radius:12px;background:#d90f0f;color:#fff;font:inherit;font-weight:900;font-size:16px;cursor:pointer}'
+'@media(max-width:560px){#kp{right:0;left:0;bottom:0;width:auto;height:82vh;height:82dvh;border-radius:16px 16px 0 0}}@media(max-width:700px){#kb{position:absolute;inset-inline-end:14px;bottom:4px;width:100px;height:102px;margin:0}}@media print{#kb,#kbt{display:none}}';
function el(t,p,h){var e=document.createElement(t);for(var k in p)e[k]=p[k];if(h)e.innerHTML=h;return e;}
var still=false;try{still=matchMedia('(prefers-reduced-motion:reduce)').matches;}catch(e){}
function src(n){return A+(still?'bot':n)+'.webp'+V;}
function start(){
 document.head.appendChild(el('style',{textContent:css}));
 var b=el('button',{id:'kb',type:'button'},'<img alt="" src="'+A+'bot.webp'+V+'">');b.setAttribute('aria-label','اسأل بوت كورة 247');
 var p=el('div',{id:'kp'},'<header><img alt="" src="'+A+'bot.webp'+V+'"><div><b>بوت كورة 247</b><span>بجاوبك من أخبار ونتايج موقعنا</span></div><button id="kx" type="button" aria-label="قفل">×</button></header><div id="kl" aria-live="polite"></div><div id="kq"></div><form id="kf"><input id="ki" maxlength="140" autocomplete="off" placeholder="اكتب سؤالك عن الكورة" aria-label="سؤالك"><button>اسأل</button></form>');
 p.setAttribute('role','dialog');p.setAttribute('aria-label','بوت كورة 247');var lg=document.querySelector('header .stage'),hb=lg&&lg.parentNode;if(!hb)return;hb.style.position='relative';hb.insertBefore(b,lg.nextSibling);document.body.appendChild(p);
 var bi=b.firstChild,hi=p.querySelector('header img'),log=p.querySelector('#kl'),inp=p.querySelector('#ki'),tip,tm,open=false,busy=false;
 function set(i,n){var s=src(n);if(i.getAttribute('src')!==s)i.src=s;}
 function nap(){clearTimeout(tm);if(!open)tm=setTimeout(function(){set(bi,'bot-sleep');},25000);}
 setTimeout(function(){set(bi,'bot-wave');var seen;try{seen=sessionStorage.getItem('kbot');sessionStorage.setItem('kbot','1');}catch(e){}
  if(!seen){tip=el('span',{id:'kbt'},'اسألني!');b.appendChild(tip);setTimeout(function(){if(tip)tip.remove();tip=null;},7000);}
  setTimeout(function(){if(!open)set(bi,'bot-idle');nap();},4200);},1800);
 function say(h,me){var m=el('div',{className:'m '+(me?'u':'b')});if(me)m.textContent=h;else m.innerHTML=h;log.appendChild(m);if(me)log.scrollTop=log.scrollHeight;else log.scrollTop=Math.max(0,m.offsetTop-log.offsetTop-60);return m;}
 function ask(q){q=String(q).trim();if(!q||busy)return;busy=true;say(q,1);var w=say('...');set(hi,'bot-talk');
  answer(q).catch(function(){return'حصلت مشكلة في الاتصال. جرب تاني بعد شوية.';}).then(function(h){w.remove();say(h);busy=false;setTimeout(function(){if(!busy)set(hi,'bot-idle');},3500);});}
 function show(){open=true;clearTimeout(tm);if(tip){tip.remove();tip=null;}p.className='on';b.className='off';set(hi,'bot-wave');setTimeout(function(){if(!busy)set(hi,'bot-idle');},3000);if(!log.firstChild)say('أهلاً! أنا بوت كورة 247. اسألني عن ماتش أو نتيجة أو ترتيب أو لاعب، وأنا هدورلك في موقعنا.');if(matchMedia('(pointer:fine)').matches)inp.focus();}
 function hide(){open=false;p.className='';b.className='';set(bi,'bot-idle');nap();}
 b.onclick=show;p.querySelector('#kx').onclick=hide;document.addEventListener('keydown',function(e){if(open&&e.key==='Escape')hide();});
 ['مباريات النهارده','ترتيب الدوري المصري','ماتش الأهلي الجاي','ماتش الزمالك الجاي','آخر الأخبار'].forEach(function(t){var x=el('button',{type:'button',textContent:t});x.onclick=function(){ask(t);};p.querySelector('#kq').appendChild(x);});
 p.querySelector('#kf').onsubmit=function(e){e.preventDefault();var v=inp.value;inp.value='';ask(v);};
}
if(document.readyState==='complete')start();else addEventListener('load',start);
})();
