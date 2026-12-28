/*light*/(function(){
var K='k247_read', read;
try{read=JSON.parse(localStorage.getItem(K)||'null');}catch(x){read=null;}
var m=location.pathname.match(/\/news\/([a-z0-9-]+)\.html$/);
function save(){try{localStorage.setItem(K,JSON.stringify(read));}catch(x){}
 if(navigator.serviceWorker&&navigator.serviceWorker.controller)navigator.serviceWorker.controller.postMessage({read:read});}
fetch('/news.json',{cache:'no-store'}).then(function(r){return r.json();}).then(function(d){
 read=d.ids.slice();                      /* opening the site/app marks EVERYTHING as read: the icon badge clears and counts only stories published after this visit */
 if(m&&read.indexOf(m[1])<0)read.push(m[1]);
 save();
 var n=d.ids.filter(function(i){return read.indexOf(i)<0;}).length;
 if(navigator.setAppBadge){n?navigator.setAppBadge(n).catch(function(){}):navigator.clearAppBadge().catch(function(){});}
 var b=document.getElementById('k247-unread'); if(b){b.textContent=n?n:'';b.style.display=n?'inline-block':'none';}
}).catch(function(){});
if('serviceWorker' in navigator){navigator.serviceWorker.register('/sw.js').then(function(reg){
 if(reg.periodicSync){navigator.permissions.query({name:'periodic-background-sync'}).then(function(p){if(p.state==='granted')reg.periodicSync.register('k247-news',{minInterval:3600000}).catch(function(){});}).catch(function(){});}
}).catch(function(){});}
/* push notifications (OneSignal) */
var ios=/iPhone|iPad|iPod/.test(navigator.userAgent), standalone=window.navigator.standalone||matchMedia('(display-mode: standalone)').matches;
window.OneSignalDeferred=window.OneSignalDeferred||[];
function loadOS(){var os=document.createElement('script');os.src='https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js';os.defer=true;document.head.appendChild(os);}
if(document.readyState==='complete')setTimeout(loadOS,2000);else addEventListener('load',function(){setTimeout(loadOS,2000);});
var K247EN=false;try{K247EN=localStorage.getItem('k247lang')==='en';}catch(e){}
function showBtn(state){var b=document.getElementById('k247-notify');if(!b)return;
 if(state==='on'){b.innerHTML=K247EN?'🔕 Turn off<span class="k247-long"> alerts</span>':'🔕 إلغاء<span class="k247-long"> الإشعارات</span>';b.setAttribute('data-on','1');}
 else{b.innerHTML=K247EN?'🔔 Subscribe<span class="k247-long"> to alerts</span>':'🔔 اشترك<span class="k247-long"> للإشعارات</span>';b.removeAttribute('data-on');}
 b.classList.add('k247-ready');}
setTimeout(function(){var b=document.getElementById('k247-notify');if(b&&!b.classList.contains('k247-ready'))showBtn('off');},9000);
function osState(OneSignal){try{return (OneSignal.Notifications.permission&&OneSignal.User.PushSubscription.optedIn)?'on':'off';}catch(e){return 'off';}}
OneSignalDeferred.push(async function(OneSignal){
 await OneSignal.init({appId:'5d0fc148-c4e9-4061-ae34-ab470f7bdf69',safari_web_id:'web.onesignal.auto.4dbe0dd2-36c1-4474-980b-740086f7dd0e',
  serviceWorkerPath:'sw.js',serviceWorkerParam:{scope:'/'},notifyButton:{enable:false}});
 showBtn(osState(OneSignal));
 OneSignal.Notifications.addEventListener('permissionChange',function(){showBtn(osState(OneSignal));});
 try{OneSignal.User.PushSubscription.addEventListener('change',function(){showBtn(osState(OneSignal));});}catch(e){}
});
window.k247Notify=function(){
 if(ios&&!standalone){location.href='/app.html#notify';return;}
 var b=document.getElementById('k247-notify'),on=b&&b.getAttribute('data-on')==='1';
 OneSignalDeferred.push(async function(OneSignal){
  try{
   if(on){await OneSignal.User.PushSubscription.optOut();}
   else if(OneSignal.Notifications.permission){await OneSignal.User.PushSubscription.optIn();}
   else{await OneSignal.Notifications.requestPermission();}
  }catch(e){}
  showBtn(osState(OneSignal));
 });
};
/* visitor's local time + city + weather (like the radio site): city from ipwho.is, weather from Open-Meteo, cached in the visitor's browser */
(function(){var geo=null,wx=null,busy=false,EN=false,LC='ar-EG',GK='k247-geo2';try{EN=localStorage.getItem('k247lang')==='en'||/[?&]lang=en/.test(location.search);}catch(e){}if(EN){LC='en-US';GK='k247-geo2en';}
function get(k,m){try{var o=JSON.parse(localStorage.getItem(k)||'null');if(o&&Date.now()-o.t<m)return o.v;}catch(e){}return null;}
function put(k,v){try{localStorage.setItem(k,JSON.stringify({t:Date.now(),v:v}));}catch(e){}}
var WX=[[[0],'☀️','🌙','صافي'],[[1,2],'🌤️','🌙','غيوم خفيفة'],[[3],'☁️','☁️','غيوم'],[[45,48],'🌫️','🌫️','شبورة'],[[51,53,55,56,57],'🌦️','🌦️','رذاذ'],[[61,63,65,66,67],'🌧️','🌧️','مطر'],[[71,73,75,77,85,86],'🌨️','🌨️','ثلج'],[[80,81,82],'🌦️','🌦️','زخات مطر'],[[95,96,99],'⛈️','⛈️','عاصفة رعدية']];
function info(c,d){for(var i=0;i<WX.length;i++)if(WX[i][0].indexOf(c)>=0)return{ic:d?WX[i][1]:WX[i][2],ar:WX[i][3]};return{ic:'🌡️',ar:''};}
function paint(){var tm=new Date().toLocaleTimeString(LC,{hour:'numeric',minute:'2-digit',hour12:true});var t='🕘 '+tm,tip='';
 if(geo&&geo.city)t+=' · '+geo.city;
 if(wx&&typeof wx.temperature_2m==='number'){var w=info(wx.weather_code,wx.is_day);t+=' '+w.ic+' '+Math.round(wx.temperature_2m).toLocaleString(LC)+'°';tip=w.ar;}
 document.querySelectorAll('[data-local]').forEach(function(el){el.textContent=t;el.title=tip;el.hidden=false;});}
function load(){if(busy||!window.fetch)return;busy=true;geo=get(GK,6*3600e3);wx=get('k247-wx',30*60e3);
 var g=geo?Promise.resolve(geo):fetch('https://ipwho.is/?fields=city,latitude,longitude,success').then(function(r){return r.json();}).then(function(d){if(d&&d.success){geo={city:d.city,lat:d.latitude,lon:d.longitude};return fetch('https://api.bigdatacloud.net/data/reverse-geocode-client?latitude='+d.latitude+'&longitude='+d.longitude+'&localityLanguage='+(EN?'en':'ar')).then(function(r){return r.json();}).then(function(a){var c=a&&(a.city||a.locality);if(c)geo.city=(EN?c:c.replace(/^(مدينة|مركز|قسم)\s+/,''));}).catch(function(){}).then(function(){put(GK,geo);return geo;});}return geo;});
 g.then(function(p){paint();if(wx||!p)return;return fetch('https://api.open-meteo.com/v1/forecast?latitude='+p.lat.toFixed(2)+'&longitude='+p.lon.toFixed(2)+'&current=temperature_2m,weather_code,is_day,wind_speed_10m&daily=sunrise,sunset&forecast_days=1&timeformat=unixtime').then(function(r){return r.json();}).then(function(j){if(j&&j.current){wx=j.current;try{wx.sr=j.daily.sunrise[0];wx.ss=j.daily.sunset[0];}catch(e){}put('k247-wx',wx);paint();if(window.K247_SKY)K247_SKY(wx);}});}).catch(function(){paint();}).then(function(){busy=false;});}
window.K247_LOCAL=function(){paint();load();};
if(document.querySelector('[data-local]'))window.K247_LOCAL();
setInterval(paint,30000);setInterval(function(){wx=null;try{localStorage.removeItem('k247-wx');}catch(e){}load();},30*60e3);
})();
/* visitor counter: every visit counts (once per browser session, so moving between pages is one visit) */
(function(){var el=document.getElementById('k247-visitor');if(!el)return;var B='https://abacus.jasoncameron.dev/',NS='kora247.online/visitors',n=null;
try{n=sessionStorage.getItem('k247_visit');}catch(x){}
function show(v){el.innerHTML='أنت الزائر رقم <b></b>';el.querySelector('b').textContent=Number(v).toLocaleString((function(){try{return localStorage.getItem('k247lang')==='en'?'en-US':'ar-EG';}catch(e){return 'ar-EG';}})());el.style.display='block';if(window.K247_LOCAL)window.K247_LOCAL();}
if(n){show(n);return;}
fetch(B+'hit/'+NS).then(function(r){return r.json();}).then(function(d){if(d.value){try{sessionStorage.setItem('k247_visit',d.value);}catch(x){}show(d.value);}}).catch(function(){});
})();
var dp; window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();dp=e;var b=document.getElementById('k247-install');if(b)b.style.display='inline-block';});
window.k247Install=function(){if(dp){dp.prompt();dp=null;}};
/* search box: works on every page, results drop down under the box */
(function(){var q=document.getElementById('q');if(!q)return;var idx=null,box=document.createElement('div');
box.id='k247-results';box.style.cssText='display:none;position:absolute;z-index:9999;background:var(--kb141416,#ffffff);border:1px solid var(--kl333,#e2e4e9);border-radius:14px;box-shadow: 0 3px 12px rgba(20,20,40,.16);max-height:70vh;overflow:auto;direction:rtl;text-align:right;font-family:Cairo,Tahoma,sans-serif';
document.body.appendChild(box);
function norm(s){return (s||'').replace(/[ً-ْـ]/g,'').replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/ؤ/g,'و').replace(/ئ/g,'ي').toLowerCase();}
function place(){var r=q.getBoundingClientRect();var w=Math.min(window.innerWidth-16,Math.max(r.width,340));box.style.width=w+'px';box.style.top=(r.bottom+window.scrollY+6)+'px';var l=r.right+window.scrollX-w;box.style.left=Math.max(8,l)+'px';}
function esc(s){return s.replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function run(){var v=norm(q.value.trim());if(v.length<2){box.style.display='none';return;}
 var go=function(){var w=v.split(/\s+/).map(function(t){return t.replace(/^ال(?=..)/,'');});
  var res=idx.map(function(a){var T=norm(a.t),X=norm(a.g+' '+a.x),sc=0;for(var i=0;i<w.length;i++){if(T.indexOf(w[i])>=0)sc+=3;else if(X.indexOf(w[i])>=0)sc+=1;else return null;}return {a:a,s:sc};}).filter(Boolean).sort(function(x,y){return y.s-x.s;}).slice(0,12);
  place();box.innerHTML=res.length?res.map(function(r){return '<a href="'+r.a.u+'" style="display:block;padding:12px 16px;border-bottom:1px solid var(--kl26262a,#e2e4e9);color:var(--ktf2f2f2,#17181c);text-decoration:none"><div style="color:var(--ktff6b6b,#c40d0d);font-size:12px;font-weight:800">'+esc(r.a.g)+(r.a.d?' • '+esc(r.a.d):'')+'</div><div style="font-weight:800;font-size:15px;line-height:1.5">'+esc(r.a.t)+'</div></a>';}).join(''):'<div style="padding:14px 16px;color:var(--ktaaa,#5a606d)">لا توجد نتائج لـ «'+esc(q.value.trim())+'»</div>';
  box.style.display='block';};
 if(idx)go();else fetch('/search.json',{cache:'no-store'}).then(function(r){return r.json();}).then(function(d){idx=d;go();}).catch(function(){});}
var tm;q.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(run,180);});
q.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();run();var a=box.querySelector('a');if(a&&box.querySelectorAll('a').length===1)location.href=a.href;}});
q.addEventListener('focus',function(){if(q.value.trim().length>1)run();});
document.addEventListener('click',function(e){if(e.target!==q&&!box.contains(e.target))box.style.display='none';});
window.addEventListener('resize',function(){if(box.style.display==='block')place();});
})();
/* a page of the site opened from the phone app (/m/): a bar at the top goes back to the app, to the screen he left (BOBOS 28 Dec 2026) */
(function(){var h;try{h=sessionStorage.getItem('k247_m');}catch(x){}if(!h||/^\/m\//.test(location.pathname))return;
var a=document.createElement('a');a.id='k247-toapp';a.href='/m/'+h;a.textContent=K247EN?'\u2190 Back to the app':'رجوع للتطبيق \u2190';
a.style.cssText='position:sticky;top:0;z-index:10000;display:flex;align-items:center;justify-content:center;height:50px;background:linear-gradient(#e02026,#a90a0e);color:#fff;font:900 18px Cairo,Tahoma,sans-serif;text-decoration:none;box-shadow: 0 3px 12px rgba(20,20,40,.16)';
document.body.insertBefore(a,document.body.firstChild);})();
/* refresh button inside the phone app (home-screen shortcut), on every page */
(function(){var app=standalone;try{if(/[?&]app=1/.test(location.search))sessionStorage.setItem('k247_app','1');if(sessionStorage.getItem('k247_app'))app=true;}catch(x){}
if(!app&&!matchMedia('(pointer:coarse)').matches)return;var b=document.createElement('button');b.id='k247-refresh';b.setAttribute('aria-label','تحديث');b.innerHTML='&#x21bb;';
b.style.cssText='position:fixed;left:12px;bottom:calc(16px + env(safe-area-inset-bottom));opacity:.92;z-index:9998;width:46px;height:46px;border-radius:50%;border:0;background:linear-gradient(#ff4a4a,#c40d0d);color:#fff;font-size:26px;font-weight:900;line-height:46px;box-shadow: 0 3px 12px rgba(20,20,40,.16),0 0 0 3px rgba(255,255,255,.12);cursor:pointer;padding:0';
b.onclick=function(){b.style.transition='transform .6s';b.style.transform='rotate(360deg)';setTimeout(function(){location.reload();},250);};
document.body.appendChild(b);var q=document.getElementById('q');})();
})();
