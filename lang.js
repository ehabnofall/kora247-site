/* Kora247 — EN / عربي switch. Arabic is the default; English only translates the interface (menus, tables, live scores, team names, dates). Story text stays Arabic. */
(function(){
var KEY='k247lang',en=false,D=null,obs=null,busy=false;
try{var q=location.search;if(/[?&]lang=en/.test(q))localStorage.setItem(KEY,'en');if(/[?&]lang=ar/.test(q))localStorage.removeItem(KEY);en=localStorage.getItem(KEY)==='en';}catch(e){}
/* phones: the bell button sits in the menu (home: right cell beside the language button; inner pages: its own full row). Computers: it stays beside the search box */
function placeBell(nb,nav,lb){if(!nb)return;var home=nb.parentNode,mq=matchMedia('(max-width:760px)');
 function go(){if(mq.matches){var inner=!/^\/(index\.html)?$/.test(location.pathname);if(inner)nav.appendChild(nb);else nav.insertBefore(nb,lb);nb.classList.toggle('k-row',inner);nb.style.gridColumn=inner?'1/-1':'';nb.style.aspectRatio=inner?'auto':'';nb.style.height=inner?'48px':'';}else home.appendChild(nb);}
 var s=document.createElement('style');home.classList.add('k247-bellhome');s.textContent='@media(min-width:1000px){.k247-bellhome{position:relative}.k247-bellhome #k247-notify{position:absolute;top:calc(100% + 3px);left:0;right:0;margin:0 auto!important;width:max-content}}nav #k247-notify:not(.k247-ready){display:inline-flex!important;visibility:hidden}@media(max-width:760px){nav>div{grid-template-columns:minmax(0,1fr) minmax(0,1fr)!important}nav #k247-notify{width:100%;min-width:0;height:auto;aspect-ratio:460/108;min-height:0!important;align-self:center;padding:0 4px!important;margin:0;font-size:17px!important}nav #k247-notify .k247-long{display:none}nav #k247-notify.k-row .k247-long{display:inline}}@media(min-width:390px) and (max-width:760px){nav #k247-notify{font-size:14px!important;padding:0!important;gap:4px}nav #k247-notify.k-row{font-size:17px!important}nav #k247-notify .k247-long{display:inline}}';document.head.appendChild(s);
 go();if(mq.addEventListener)mq.addEventListener('change',go);}
function addBtn(){
 if(document.getElementById('k247-lang'))return;var nb=document.getElementById('k247-notify');var nav=document.querySelector('nav > div')||document.querySelector('nav');if(!nav)return;
 var b=document.createElement('button');b.id='k247-lang';b.type='button';b.className='b3d'+(en?' k-en':'');b.setAttribute('aria-label','Language');b.textContent=en?'عربي':'EN';
 b.style.cssText='display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-family:inherit;font-weight:800;padding:10px 18px;border-radius:999px;font-size:15px;border:0;cursor:pointer;margin-inline-end:8px';
 b.onclick=function(){try{if(en)localStorage.removeItem(KEY);else localStorage.setItem(KEY,'en');}catch(e){}location.reload();};nav.appendChild(b);placeBell(nb,nav,b);var st0=document.createElement('style');st0.textContent='@media (max-width:560px){#q{max-width:calc(100vw - 255px)!important}#k247-lang{padding:10px 12px!important}}';document.head.appendChild(st0);}
function addBack(){
 var pn=location.pathname.replace(/\/+$/,'');if(pn===''||/\/index\.html$/.test(pn))return;if(document.getElementById('k247-back'))return;
 var lb=document.getElementById('k247-lang');var nb=document.getElementById('k247-notify');var ref=lb||nb;if(!ref)return;var nav=ref.parentNode;
 var b=document.createElement('button');b.id='k247-back';b.type='button';b.className='b3d'+(en?' k-en':'');b.setAttribute('aria-label','Back');b.textContent=en?'\u2190 Back':'رجوع \u2192';
 b.style.cssText='display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-family:inherit;font-weight:800;padding:10px 18px;border-radius:999px;font-size:15px;border:0;cursor:pointer;margin-inline-end:8px';
 b.onclick=function(){var same=false;try{same=document.referrer&&new URL(document.referrer).origin===location.origin;}catch(e){}if(same&&history.length>1)history.back();else location.href='/';};
 nav.insertBefore(b,lb||nb);var st=document.createElement('style');st.textContent='@media (max-width:560px){#k247-back{padding:10px 12px!important}}';document.head.appendChild(st);}
var AR=/[؀-ۿ]/;
function pad(n){return n}
function date(s){var m=s.match(/^(?:(\S+) )?(\d{1,2}) (\S+)(?: (\d{4}))?$/);if(!m)return null;var mo=D.m[m[3]];if(!mo)return null;var wd=m[1]?D.d[m[1]]:'';if(m[1]&&!wd)return null;
 return (wd?wd+', ':'')+m[2]+' '+mo+(m[4]?' '+m[4]:'');}
function time(s){var m=s.match(/^(\d{1,2}:\d{2}) ([مص])$/);return m?m[1]+(m[2]==='م'?' PM':' AM'):null;}
function team(s){return D.n[s]||null;}
function T(s){
 if(D.s[s]!==undefined)return D.s[s];var t=team(s);if(t)return t;var m,r;
 if((m=s.match(/^آخر تحديث: (.+) بتوقيت القاهرة$/)))return 'Last updated: '+m[1]+' Cairo time';
 if(/^[٠-٩٬]+$/.test(s))return s.replace(/[٠-٩]/g,function(c){return String.fromCharCode(c.charCodeAt(0)-1632);}).replace(/٬/g,',');
 if(s.indexOf('🕘')===0&&/[٠-٩]/.test(s))return s.replace(/[٠-٩]/g,function(c){return String.fromCharCode(c.charCodeAt(0)-1632);}).replace(/ م /,' PM ').replace(/ ص /,' AM ');
 if((r=date(s)))return r;if((r=time(s)))return r;
 if(s.indexOf('▶ ')===0){var v0=T(s.slice(2).trim());if(v0!==null)return '▶ '+v0;}
 if(s.indexOf(' | ')>0){var any0=false,o0=s.split(' | ').map(function(p){var x=T(p.trim());if(x!==null){any0=true;return x;}return p;});if(any0)return o0.join(' | ');}
 if((m=s.match(/^الأخضر: المراكز من 1 إلى (\d+) تتأهل مباشرة إلى دور الـ16\. الأصفر: المراكز من (\d+) إلى (\d+) تلعب الملحق المؤهل لدور الـ16\. الأحمر: يود\u0651?ع البطولة\.$/)))return 'Green: places 1 to '+m[1]+' go straight to the last 16. Yellow: places '+m[2]+' to '+m[3]+' play the play-off for the last 16. Red: knocked out.';
 if(s.indexOf(' • ')>0||s.indexOf(' – ')>0){var sep=s.indexOf(' • ')>0?' • ':' – ';var any=false,o=s.split(sep).map(function(p){var x=T(p.trim());if(x!==null){any=true;return x;}return p;});return any?o.join(sep):null;}
 if(s.indexOf(' × ')>0||/ ×$/.test(s)||/^× /.test(s)){var any2=false,o2=s.split(/ ?× ?/).map(function(p){if(!p)return p;var x=T(p.trim());if(x!==null){any2=true;return x;}return p;});return any2?o2.join(' × ').replace(/ × $/,' ×').replace(/^ × /,'× '):null;}
 if((m=s.match(/^(?:(\S+) )?(\d{1,2}:\d{2}) ([مص])$/))){var wd=D.d[m[1]];if(wd||!m[1])return (wd?wd+' ':'')+m[2]+(m[3]==='م'?' PM':' AM');}
 if((m=s.match(/^(\S+ \d{1,2} \S+(?: \d{4})?) • (.+)$/))){}
 if((m=s.match(/^(\d{1,2}:\d{2}) بتوقيت القاهرة$/)))return m[1]+' Cairo time';
 if((m=s.match(/^(.+?) • (\d{1,2}:\d{2}) بتوقيت القاهرة$/))){var d1=date(m[1]);if(d1)return d1+' • '+m[2]+' Cairo time';}
 if((m=s.match(/^الجولة (\d+)$/)))return 'Round '+m[1];
 if((m=s.match(/^المجموعة ([A-Z])$/)))return 'Group '+m[1];
 if((m=s.match(/^ر\.ت (\d+)$/)))return 'Pens '+m[1];
 if((m=s.match(/^جدول الترتيب بعد نتائج الجولة (\d+)$/)))return 'Standings after Round '+m[1]+' results';
 if((m=s.match(/^بعد نتائج الجولة (\d+) حتى الآن$/)))return 'After Round '+m[1]+' results so far';
 if((m=s.match(/^أول (\d+) فرق$/)))return 'Top '+m[1]+' teams';
 if((m=s.match(/^نتائج الجولة (\d+)$/)))return 'Round '+m[1]+' results';
 if((m=s.match(/^جدول الترتيب بعد الجولة (\d+)$/)))return 'Standings after Round '+m[1];
 if((m=s.match(/^المباريات القادمة • الجولة (\d+)$/)))return 'Upcoming matches • Round '+m[1];
 if((m=s.match(/^أخبار (.+)$/))){var d2=date(m[1]);if(d2)return 'News — '+d2;}
 if((m=s.match(/^آخر تحديث: (.+)$/))){var d3=date(m[1]);return 'Last updated: '+(d3||m[1].replace('بتوقيت القاهرة','Cairo time'));}
 if((m=s.match(/^أنت الزائر رقم (\S+)(.*)$/)))return 'You are visitor No. '+m[1]+m[2];
 if((m=s.match(/^(.+) ←$/))){var a1=T(m[1]);if(a1!==null)return a1+' →';}
 if((m=s.match(/^(.+):$/))){var a2=T(m[1]);if(a2!==null)return a2+':';}
 return null;}
function tx(n){var v=n.nodeValue;if(!v||!AR.test(v))return;var t=v.replace(/\s+/g,' ').trim();if(!t)return;var r=T(t);if(r!==null)n.nodeValue=v.replace(v.trim(),r);}
var ATTR=['placeholder','title','alt','aria-label'];
function img(e){if(e.tagName!=='IMG'||!D.i)return;var s=e.getAttribute('src')||'';var m=s.match(/assets\/news\/([^\/]+)-2026-12-10\.jpg/);if(m&&D.i.indexOf(m[1])>=0&&s.indexOf('-en-2026')<0)e.setAttribute('src',s.replace(m[1]+'-2026-12-10.jpg',m[1]+'-en-2026-12-10.jpg'));}
function el(e){img(e);ATTR.forEach(function(a){var v=e.getAttribute&&e.getAttribute(a);if(v&&AR.test(v)){var r=T(v.trim());if(r!==null)e.setAttribute(a,r);}});}
function walk(root){if(!root)return;if(root.nodeType===3){tx(root);return;}if(root.nodeType!==1)return;var tag=root.tagName;if(tag==='SCRIPT'||tag==='STYLE'||tag==='NOSCRIPT')return;
 el(root);var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT|NodeFilter.SHOW_ELEMENT,null),n;while((n=w.nextNode())){if(n.nodeType===3){var p=n.parentNode;if(p&&(p.tagName==='SCRIPT'||p.tagName==='STYLE'))continue;tx(n);}else el(n);}}
function title(){if(!AR.test(document.title))return;var p=document.title.split(' | ').map(function(x){var r=T(x.trim());return r!==null?r:x;});document.title=p.join(' | ');}
function reveal(){document.documentElement.classList.remove('k247-pre');}
function start(){
 var h=document.documentElement;h.setAttribute('lang','en');h.setAttribute('dir','ltr');document.body.setAttribute('dir','ltr');[].forEach.call(document.querySelectorAll('[dir="rtl"]'),function(e){e.setAttribute('dir','ltr');});
 var st=document.createElement('style');st.textContent='.k247-en p,.k247-en h1,.k247-en h2,.k247-en h3,.k247-en li{unicode-bidi:plaintext;text-align:start}.k247-en #q{direction:ltr}.k247-en #k247-visitor{direction:ltr}.k247-en #k247-social{direction:ltr}.k247-en nav{direction:ltr}.k247-en nav a{direction:ltr}.k247-en table{direction:ltr}.k247-en th{text-align:center!important}.k247-en th:nth-child(2){text-align:left!important}.k247-en td[style*="text-align:right"]{text-align:left!important}.k247-en td img{margin-left:0!important;margin-right:6px}.k247-en #k247-notify{direction:ltr}';document.head.appendChild(st);document.body.classList.add('k247-en');
 walk(document.body);title();
 obs=new MutationObserver(function(ms){if(busy)return;busy=true;requestAnimationFrame(function(){busy=false;ms.forEach(function(m){m.addedNodes.forEach(function(n){walk(n);});if(m.type==='characterData')tx(m.target);if(m.type==='attributes')el(m.target);});});});
 obs.observe(document.body,{childList:true,subtree:true,characterData:true});setTimeout(reveal,60);}
function init(n){if(n===undefined){addBtn();addBack();n=0;}if(!en){reveal();return;}fetch('/lang-en.json?v='+(window.__k247v||''),{cache:n?'reload':'force-cache'}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(d){D=d;
 var m=location.pathname.match(/\/news\/([^\/]+)\.html$/);
 if(!m){start();return;}
 fetch('/en-news/'+m[1]+'.json?v='+(window.__k247v||''),{cache:'force-cache'}).then(function(r){return r.ok?r.json():{s:{}};}).then(function(x){for(var k in x.s)D.s[k]=x.s[k];start();}).catch(function(){start();});
 }).catch(function(){if(n<6)setTimeout(function(){init(n+1);},2500*(n+1));});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){init();});else init();
})();
