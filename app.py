import re
# Executed after legal.py: phone app (PWA) files, install page, unread-news badge.
import json, glob, os
P = lambda t: f'<p style="margin: 0; line-height: 2; font-size: 17px; color: #e0e0e0">{t}</p>'
from PIL import Image

# icons = the app's icon, BOBOS's glass number 4 (red), 28 Dec 2026: shortcut, browser tab, manifest. Full square: the phone rounds it itself; the tab icon is rounded here.
logo = Image.open(f'{SITE}/assets/logo-clear.png').convert('RGBA')
_gr, _lt = Image.open('/home/claude/gen/icon-ground.png').convert('RGBA'), Image.open('/home/claude/gen/logo-tight.png').convert('RGBA')
def _icon(size, part):
    b = _gr.copy(); w = int(1024 * part); h = int(_lt.height * w / _lt.width)
    b.alpha_composite(_lt.resize((w, h), Image.LANCZOS), ((1024 - w) // 2, (1024 - h) // 2)); return b
for size, fn in ((192, 'icon-192.png'), (256, 'icon-256.png'), (512, 'icon-512.png'), (180, 'apple-touch-icon.png')):
    _icon(size, .86).convert('RGB').resize((size, size), Image.LANCZOS).save(f'{SITE}/assets/{fn}')
from PIL import ImageDraw as _ID
_m = Image.new('L', (1024, 1024), 0); _ID.Draw(_m).rounded_rectangle((0, 0, 1023, 1023), 230, fill=255)
for sz, fn in ((96, 'favicon.png'), (48, 'favicon-48.png')):
    _f = _icon(sz, .97); _f.putalpha(_m); _f.resize((sz, sz), Image.LANCZOS).save(f'{SITE}/assets/{fn}')

# 1200x630 share image for Facebook/WhatsApp previews of section pages
og = Image.new('RGBA', (1200, 630), (13, 13, 15, 255))
from PIL import ImageDraw
d = ImageDraw.Draw(og)
for r in range(520, 0, -8):
    a = int(70 * (1 - r / 520)); d.ellipse((260 - r, -200 - r, 260 + r, -200 + r), fill=(217, 15, 15, a))
og = Image.alpha_composite(Image.new('RGBA', og.size, (13, 13, 15, 255)), og)
wm = logo.resize((1000, int(logo.height * 1000 / logo.width)), Image.LANCZOS).rotate(12, expand=True, resample=Image.BICUBIC)
wa = wm.split()[3].point(lambda v: int(v * .10)); wm.putalpha(wa)
og.alpha_composite(wm, ((1200 - wm.width) // 2, (630 - wm.height) // 2))
w = 760; h = int(logo.height * w / logo.width)
og.alpha_composite(logo.resize((w, h), Image.LANCZOS), ((1200 - w) // 2, (630 - h) // 2 - 10))
ImageDraw.Draw(og).rectangle((0, 618, 1200, 630), fill=(217, 15, 15, 255))
og.convert('RGB').save(f'{SITE}/assets/og-share.jpg', quality=88)

manifest = {
  "name": "Kora247", "short_name": "Kora247", "id": "/", "start_url": "/?app=1", "scope": "/",
  "display": "standalone", "dir": "rtl", "lang": "ar", "background_color": "#0d0d0f", "theme_color": "#0d0d0f",
  "description": "أخبار الكرة المصرية لحظة بلحظة: الدوري، الكأس، المنتخبات، والمحترفون.",
  "icons": [{"src": "/assets/icon-192.png?v=4", "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
            {"src": "/assets/icon-512.png?v=4", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}]}
open(f'{SITE}/manifest.webmanifest', 'w', encoding='utf-8').write(json.dumps(manifest, ensure_ascii=False, indent=1))

# list of all stories (newest first) used to count the unread ones
ids = [a['id'] for a in reversed(NEW)] + [a['id'] for a in ARTICLES + ART2]
open(f'{SITE}/news.json', 'w').write(json.dumps({"ids": ids}))

# search index for the search box (every story + articles)
def _txt(a):
  b = a.get('body') or []
  b = ' '.join(x if isinstance(x, str) else '' for x in b)
  f = ' '.join(f'{k} {v}' for k, v in (a.get('facts') or []))
  return (f + ' ¦ ' + b)[:1000]   # ¦ = end of the fact box (the site bot quotes only the text after it)
_idx = []
for a in list(reversed(NEW)) + ARTICLES + ART2:
  if os.path.exists(f"{SITE}/news/{a['id']}.html"):
    _idx.append({"u": f"/news/{a['id']}.html", "t": a['title'], "g": a.get('tag', ''), "d": a.get('date_ar', ''), "x": _txt(a)})
try:
  from opinions import OPINIONS
  for a in OPINIONS:
    if os.path.exists(f"{SITE}/maqalat/{a['id']}.html"):
      _idx.append({"u": f"/maqalat/{a['id']}.html", "t": a['title'], "g": 'مقالات', "d": a.get('date_ar', ''), "x": ''})
except Exception as e:
  print('opinions not indexed', e)
open(f'{SITE}/search.json', 'w', encoding='utf-8').write(json.dumps(_idx, ensure_ascii=False))

SW = r"""// Kora247 service worker: OneSignal push + offline pages + unread badge
importScripts("https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.sw.js");
const C = 'k247-v2';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => c.addAll(['/', '/assets/logo-clear.png', '/assets/icon-192.png']))); });
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET' || new URL(r.url).origin !== location.origin) return;
  if (r.mode === 'navigate' || r.url.endsWith('news.json')) {
    e.respondWith(fetch(r, {cache: 'no-store'}).then(res => { const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); return res; }).catch(() => caches.match(r).then(m => m || caches.match('/'))));
  }
});
async function readList() { const c = await caches.open('k247-state'); const m = await c.match('/__read'); return m ? m.json() : null; }
self.addEventListener('message', async e => {
  if (e.data && e.data.read) { const c = await caches.open('k247-state'); await c.put('/__read', new Response(JSON.stringify(e.data.read))); }
});
async function updateBadge() {
  const read = await readList(); if (!read || !self.navigator.setAppBadge) return;
  const d = await (await fetch('/news.json', {cache: 'no-store'})).json();
  const n = d.ids.filter(i => !read.includes(i)).length;
  n ? self.navigator.setAppBadge(n) : self.navigator.clearAppBadge();
}
self.addEventListener('periodicsync', e => { if (e.tag === 'k247-news') e.waitUntil(updateBadge()); });
self.addEventListener('push', e => e.waitUntil(updateBadge()));
"""
open(f'{SITE}/sw.js', 'w').write(SW)

APPJS = r"""(function(){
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
box.id='k247-results';box.style.cssText='display:none;position:absolute;z-index:9999;background:#141416;border:1px solid #333;border-radius:14px;box-shadow:0 12px 30px rgba(0,0,0,.6);max-height:70vh;overflow:auto;direction:rtl;text-align:right;font-family:Cairo,Tahoma,sans-serif';
document.body.appendChild(box);
function norm(s){return (s||'').replace(/[ً-ْـ]/g,'').replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/ؤ/g,'و').replace(/ئ/g,'ي').toLowerCase();}
function place(){var r=q.getBoundingClientRect();var w=Math.min(window.innerWidth-16,Math.max(r.width,340));box.style.width=w+'px';box.style.top=(r.bottom+window.scrollY+6)+'px';var l=r.right+window.scrollX-w;box.style.left=Math.max(8,l)+'px';}
function esc(s){return s.replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function run(){var v=norm(q.value.trim());if(v.length<2){box.style.display='none';return;}
 var go=function(){var w=v.split(/\s+/).map(function(t){return t.replace(/^ال(?=..)/,'');});
  var res=idx.map(function(a){var T=norm(a.t),X=norm(a.g+' '+a.x),sc=0;for(var i=0;i<w.length;i++){if(T.indexOf(w[i])>=0)sc+=3;else if(X.indexOf(w[i])>=0)sc+=1;else return null;}return {a:a,s:sc};}).filter(Boolean).sort(function(x,y){return y.s-x.s;}).slice(0,12);
  place();box.innerHTML=res.length?res.map(function(r){return '<a href="'+r.a.u+'" style="display:block;padding:12px 16px;border-bottom:1px solid #26262a;color:#f2f2f2;text-decoration:none"><div style="color:#ff6b6b;font-size:12px;font-weight:800">'+esc(r.a.g)+(r.a.d?' • '+esc(r.a.d):'')+'</div><div style="font-weight:800;font-size:15px;line-height:1.5">'+esc(r.a.t)+'</div></a>';}).join(''):'<div style="padding:14px 16px;color:#aaa">لا توجد نتائج لـ «'+esc(q.value.trim())+'»</div>';
  box.style.display='block';};
 if(idx)go();else fetch('/search.json',{cache:'no-store'}).then(function(r){return r.json();}).then(function(d){idx=d;go();}).catch(function(){});}
var tm;q.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(run,180);});
q.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();run();var a=box.querySelector('a');if(a&&box.querySelectorAll('a').length===1)location.href=a.href;}});
q.addEventListener('focus',function(){if(q.value.trim().length>1)run();});
document.addEventListener('click',function(e){if(e.target!==q&&!box.contains(e.target))box.style.display='none';});
window.addEventListener('resize',function(){if(box.style.display==='block')place();});
})();
/* refresh button inside the phone app (home-screen shortcut), on every page */
(function(){var app=standalone;try{if(/[?&]app=1/.test(location.search))sessionStorage.setItem('k247_app','1');if(sessionStorage.getItem('k247_app'))app=true;}catch(x){}
if(!app&&!matchMedia('(pointer:coarse)').matches)return;var b=document.createElement('button');b.id='k247-refresh';b.setAttribute('aria-label','تحديث');b.innerHTML='&#x21bb;';
b.style.cssText='position:fixed;left:12px;bottom:calc(16px + env(safe-area-inset-bottom));opacity:.92;z-index:9998;width:46px;height:46px;border-radius:50%;border:0;background:linear-gradient(#ff4a4a,#c40d0d);color:#fff;font-size:26px;font-weight:900;line-height:46px;box-shadow:0 6px 18px rgba(0,0,0,.6),0 0 0 3px rgba(255,255,255,.12);cursor:pointer;padding:0';
b.onclick=function(){b.style.transition='transform .6s';b.style.transform='rotate(360deg)';setTimeout(function(){location.reload();},250);};
/* the shortcut stays in the phone's memory and shows the old page: back after 10 minutes = a fresh page (BOBOS 2 Jan 2027), never over a playing video or something being typed */
if(app){var gone=0;document.addEventListener('visibilitychange',function(){if(document.hidden){gone=Date.now();return;}var a=document.activeElement;if(gone&&Date.now()-gone>6e5&&navigator.onLine!==false&&!(a&&/INPUT|TEXTAREA/.test(a.tagName)&&a.value)&&![].some.call(document.querySelectorAll('video'),function(v){return !v.muted&&v.currentTime>0&&!v.ended;}))location.reload();});}
document.body.appendChild(b);var q=document.getElementById('q');})();
})();
"""
open(f'{SITE}/app.js', 'w').write(APPJS)

# install-instructions page
B = lambda t: f'<div style="background: #17171a; border: 1px solid #2a2a2e; border-radius: 14px; padding: 18px 20px; display: flex; flex-direction: column; gap: 10px">{t}</div>'
OL = lambda items: '<ol style="margin: 0; padding-right: 22px; line-height: 2.1; font-size: 17px; color: #e0e0e0">' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'
H3 = lambda t: f'<h2 style="margin: 0; font-size: 22px; font-weight: 900; color: #ff7a7a">{t}</h2>'
inner = '<div style="display: flex; flex-direction: column; gap: 18px">' + ''.join([
  P('يمكنك تثبيت موقع Kora247.online على شاشة هاتفك ليعمل كتطبيق مستقل بأيقونته الخاصة، يفتح بلمسة واحدة دون شريط المتصفح، ويظهر على أيقونته رقم بعدد الأخبار الجديدة التي لم تقرأها بعد.'),
  '<div><button id="k247-install" onclick="k247Install()" class="b3d" style="display: none; font-family: inherit; font-size: 17px; font-weight: 800; padding: 12px 26px; border-radius: 999px; border: 0; cursor: pointer">📲 ثبّت التطبيق الآن</button></div>',
  B(H3('على آيفون (Safari)') + OL(['افتح الموقع <b>kora247.online</b> من متصفح <b>Safari</b>.', 'اضغط زر القائمة بجوار العنوان أسفل الشاشة (ثلاثة خطوط أو ثلاث نقاط)، ثم <b>مشاركة</b> (Share). في الإصدارات الأقدم اضغط زر المشاركة مباشرة: المربع الذي يخرج منه سهم لأعلى.', 'اضغط <b>عرض المزيد</b> (View More) إن ظهر، ثم <b>إضافة إلى الشاشة الرئيسية</b> (Add to Home Screen).', 'اترك خيار <b>Open as Web App</b> مفتوحًا واضغط <b>إضافة</b> (Add)، وستظهر أيقونة Kora247 على شاشتك.', 'افتح التطبيق من الأيقونة الجديدة دائمًا، لا من المتصفح.'])),
  B(H3('على أندرويد (Chrome)') + OL(['افتح الموقع <b>kora247.online</b> من متصفح <b>Chrome</b>.', 'إذا ظهر زر <b>ثبّت التطبيق الآن</b> في هذه الصفحة فاضغطه، أو اضغط النقاط الثلاث أعلى الشاشة.', 'اختر <b>تثبيت التطبيق</b> (Install app) أو <b>إضافة إلى الشاشة الرئيسية</b>.', 'أكّد التثبيت، وستجد أيقونة Kora247 بين تطبيقاتك.'])),
  B(H3('على الكمبيوتر (Chrome أو Edge)') + OL(['افتح الموقع، ثم اضغط أيقونة التثبيت في نهاية شريط العنوان.', 'اختر <b>تثبيت</b>، وسيفتح الموقع في نافذة مستقلة كبرنامج.'])),
  B('<a id="notify"></a>' + H3('🔔 الإشعارات') + P('اضغط زر <b>اشترك للإشعارات</b> أعلى الصفحة ثم اختر <b>السماح</b>، ليصلك إشعار فور نشر أي خبر جديد. على آيفون تعمل الإشعارات من داخل التطبيق فقط: ثبّت التطبيق أولًا بالخطوات السابقة، ثم افتحه من أيقونته واضغط زر الاشتراك.')),
  B(H3('عدّاد الأخبار على الأيقونة') + P('يظهر على أيقونة التطبيق رقم بعدد الأخبار الجديدة التي لم تفتحها، ويقل الرقم كلما قرأت خبرًا. يعمل العداد على أندرويد والكمبيوتر، وعلى آيفون بنظام iOS 16.4 أو أحدث بعد تثبيت التطبيق على الشاشة الرئيسية.')),
]) + '</div>'
open(f'{SITE}/app.html', 'w', encoding='utf-8').write(page_shell('__none__', 'حمّل تطبيق Kora247 على هاتفك | Kora247', 'طريقة تثبيت موقع Kora247.online كتطبيق على آيفون وأندرويد والكمبيوتر.', 'حمّل تطبيق Kora247 على هاتفك', inner))

P = lambda t: f'<p style="margin: 0; line-height: 2; font-size: 17px; color: #e0e0e0">{t}</p>'
# inject into every page: manifest, theme colour, iOS app tags, app.js, footer link
import i18n_en
LANGV = i18n_en.build(SITE)
HEADTAGS = ('<script>addEventListener(\'load\',function(){setTimeout(function(){var s=document.createElement(\'script\');s.async=true;s.src=\'https://www.googletagmanager.com/gtag/js?id=G-GM6FDXBQYL\';document.head.appendChild(s);},1200);});</script>\n<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag(\'js\',new Date());gtag(\'config\',\'G-GM6FDXBQYL\');</script>\n'
            '<style>#k247-notify:not(.k247-ready){display:none!important}@media (max-width:560px){.k247-long{display:none}#q{max-width:calc(100vw - 190px)!important}}</style>\n<link rel="manifest" href="/manifest.webmanifest">\n<meta name="theme-color" content="#0d0d0f">\n'
            '<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n'
            '<meta name="apple-mobile-web-app-title" content="Kora247">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
            f'<script src="/app.js?v={__import__("hashlib").md5(APPJS.encode()).hexdigest()[:8]}" defer></script>\n'
            f'<style>html.k247-pre body{{opacity:0}}</style><script>try{{if(localStorage.getItem("k247lang")==="en"||/[?&]lang=en/.test(location.search)){{document.documentElement.classList.add("k247-pre");setTimeout(function(){{document.documentElement.classList.remove("k247-pre")}},2500)}}}}catch(e){{}}</script>\n'
            f'<script>window.__k247v="{LANGV}"</script>\n<script src="/lang.js?v={LANGV}" defer></script>\n')
SOCIALBAR = ('<div id="k247-social" style="display:flex;align-items:center;justify-content:center;gap:10px;flex-wrap:wrap;background:#141417;border-bottom:1px solid #222;padding:8px 10px">'
 '<span style="color:#fff;font-weight:800;font-size:clamp(13px,3.6vw,16px)">يمكنكم أيضًا متابعتنا على</span>'
 '<span style="display:inline-flex;gap:8px">'
 '<a href="https://www.facebook.com/kora247online" target="_blank" rel="noopener" aria-label="Facebook" style="width:34px;height:34px;border-radius:50%;background:#1877F2;display:inline-flex;align-items:center;justify-content:center"><svg width="18" height="18" viewBox="0 0 24 24"><path fill="#fff" d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg></a>'
 '<a href="https://www.youtube.com/@kora247online" target="_blank" rel="noopener" aria-label="YouTube" style="width:34px;height:34px;border-radius:50%;background:#FF0000;display:inline-flex;align-items:center;justify-content:center"><svg width="18" height="18" viewBox="0 0 24 24"><path fill="#fff" d="M9 7.5v9l7.5-4.5z"/></svg></a>'
 '<a href="https://www.instagram.com/kora247_online" target="_blank" rel="noopener" aria-label="Instagram" style="width:34px;height:34px;border-radius:50%;background:radial-gradient(circle at 30% 107%,#fdf497 0%,#fd5949 45%,#d6249f 60%,#285AEB 90%);display:inline-flex;align-items:center;justify-content:center"><svg width="18" height="18" viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="#fff" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="#fff" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.3" fill="#fff"/></svg></a>'
 '<a href="https://www.tiktok.com/@kora247.online" target="_blank" rel="noopener" aria-label="TikTok" style="width:34px;height:34px;border-radius:50%;background:#000;border:1px solid #333;display:inline-flex;align-items:center;justify-content:center"><svg width="18" height="18" viewBox="0 0 24 24"><path fill="#25F4EE" d="M15.5 3c.3 2.3 1.8 3.9 4 4.1v3a7 7 0 0 1-4-1.3V15a5.8 5.8 0 1 1-5.8-5.8c.3 0 .6 0 .9.1v3.1a2.8 2.8 0 1 0 2 2.7V3z" transform="translate(-0.8,-0.6)"/><path fill="#FE2C55" d="M15.5 3c.3 2.3 1.8 3.9 4 4.1v3a7 7 0 0 1-4-1.3V15a5.8 5.8 0 1 1-5.8-5.8c.3 0 .6 0 .9.1v3.1a2.8 2.8 0 1 0 2 2.7V3z" transform="translate(0.8,0.6)"/><path fill="#fff" d="M15.5 3c.3 2.3 1.8 3.9 4 4.1v3a7 7 0 0 1-4-1.3V15a5.8 5.8 0 1 1-5.8-5.8c.3 0 .6 0 .9.1v3.1a2.8 2.8 0 1 0 2 2.7V3z"/></svg></a>'
 '</span></div>')

NOTIFYBTN = ('<button id="k247-notify" onclick="k247Notify()" class="b3d" style="display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; font-family: inherit; font-weight: 800; padding: 10px 18px; border-radius: 999px; font-size: 15px; border: 0; cursor: pointer">🔔 اشترك<span class="k247-long"> للإشعارات</span></button>')
APPLINK = '<a href="app.html" style="color: #ff7a7a; font-weight: 800">📲 حمّل التطبيق</a>'
TABVID = ['index']  # BOBOS 27 Dec 2026: the logo videos are off on every page; the home page keeps the daily news reel
import shutil as _sh
os.makedirs(f'{SITE}/assets/tabs', exist_ok=True)
for _k in TABVID:
  for _e in ('mp4', 'jpg'):
    _src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tab_videos', f'{_k}.{_e}')
    if os.path.exists(_src): _sh.copyfile(_src, f'{SITE}/assets/tabs/{_k}.{_e}')
def _vv(k):
  import hashlib
  try: return hashlib.md5(open(f'{SITE}/assets/tabs/{k}.mp4','rb').read()).hexdigest()[:8]
  except Exception: return '1'
VID_JS = ("<script>(function(){var v=document.querySelector('#k247-tabvid video');if(!v||!v.getAttribute('data-src'))return;"
          "var c=navigator.connection||{};if(c.saveData||/2g|3g/.test(c.effectiveType||''))return;"
          "function go(){v.src=v.getAttribute('data-src');var p=v.play&&v.play();if(p&&p.catch)p.catch(function(){});}"
          "if(document.readyState==='complete')setTimeout(go,800);else addEventListener('load',function(){setTimeout(go,800)});})();</script>")
REEL_JS = ("<script>(function(){var b=document.getElementById('k247-reel');if(!b)return;var v=b.querySelector('video'),btn=b.querySelector('button');"
  "var en=false;try{en=localStorage.getItem('k247lang')==='en'}catch(e){}"
  "function lbl(){btn.classList.add('kx');btn.classList.toggle('kx-mute',!v.muted);btn.classList.toggle('kx-sound',v.muted);btn.textContent=v.muted?(en?'\\ud83d\\udd0a Play with sound':'\\ud83d\\udd0a شغّل بالصوت'):(en?'\\ud83d\\udd07 Mute':'\\ud83d\\udd07 كتم الصوت')}"
  "btn.onclick=function(){if(v.muted){v.muted=false;v.currentTime=0;}else{v.muted=true;}var p=v.play();if(p&&p.catch)p.catch(function(){});lbl();};"
  "function go(){fetch('/assets/reel.json?t='+Date.now()).then(function(r){return r.json()}).then(function(j){if(!j||!j.sha)return;"
  "var u='https://cdn.jsdelivr.net/gh/ehabnofall/kora247-site@'+j.sha+'/';v.poster=u+'reel-poster.jpg';v.src=u+'reel-web.mp4';b.style.display='block';lbl();"
  "if(j.page){var pu='/videos/'+j.page+'.html';fetch(pu,{method:'HEAD'}).then(function(r){if(!r.ok)return;var bar=b.querySelector('.sharebar'),full='https://kora247.online'+pu,e=encodeURIComponent(full);bar.dataset.url=full;"
  "[].forEach.call(bar.querySelectorAll('a.shr'),function(a){if(a.href.indexOf('kora247.online')>=0)a.href=a.href.replace(/https%3A%2F%2Fkora247\\.online%2F/g,e);});}).catch(function(){});}"
  "var p=v.play();if(p&&p.catch)p.catch(function(){});}).catch(function(){});}"
  "if(document.readyState==='complete')setTimeout(go,600);else addEventListener('load',function(){setTimeout(go,600)});})();</script>")
def _reelbox():
  # the newest Facebook reel (made by .github/workflows/reels.yml) replaces the logo video on the home page; starts muted (browsers forbid sound before a tap), button turns sound on
  # BOBOS 22 Dec: the share buttons stand OUTSIDE the video, never on its text: beside it on wide screens, in a row under it on phones
  css = ('<style>#k247-reel .sharebar{position:relative;display:flex;justify-content:center;gap:9px;margin:12px 0 6px}'
         '@media (min-width:480px){#k247-reel .sharebar{position:absolute;left:calc(100% + 14px);top:50%;transform:translateY(-50%);flex-direction:column;margin:0}}</style>')
  return (css + '<div id="k247-reel" style="display:none;background:radial-gradient(ellipse 60% 75% at 50% 50%,rgba(210,25,35,.55) 0%,rgba(150,15,25,.38) 30%,rgba(70,8,14,.22) 58%,#050506 100%);padding:14px 12px 6px;text-align:center">'
          '<div style="position:relative;max-width:340px;margin:0 auto">'
          '<div style="position:relative"><video autoplay muted loop playsinline preload="none" style="width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:16px;display:block;box-shadow:0 8px 30px rgba(200,15,25,.3)"></video>'
          '<button type="button" style="position:absolute;bottom:14px;left:50%;transform:translateX(-50%);border:0;border-radius:999px;padding:10px 22px;'
          'background:rgba(200,15,25,.92);color:#fff;font:900 16px Cairo,sans-serif;cursor:pointer;white-space:nowrap;box-shadow:0 4px 18px rgba(0,0,0,.5)"></button></div>' + _reelshare() + '</div></div>' + REEL_JS + SHARE_JS)
def _reelshare():
  # BOBOS 21 Dec: share buttons beside the home-page news video (vertical rail on the video's side, like Reels/TikTok)
  from urllib.parse import quote
  url, title = 'https://kora247.online/', 'أخبار الكرة المصرية في دقيقة | Kora247'
  u, t = quote(url, safe=''), quote(title, safe='')
  items = [
    ('share', 'مشاركة', 'linear-gradient(135deg,#ff4fa3,#7b6dff)', '#', 'data-native="1"'),
    ('fb', 'فيسبوك', '#1877f2', f'https://www.facebook.com/sharer/sharer.php?u={u}', ''),
    ('wa', 'واتساب', '#25d366', f'https://wa.me/?text={t}%20{u}', ''),
    ('ms', 'ماسنجر', 'linear-gradient(135deg,#0099ff,#a033ff)', f'fb-messenger://share/?link={u}', ''),
    ('x', 'إكس', '#000', f'https://x.com/intent/post?text={t}&url={u}', ''),
    ('tg', 'تيليجرام', '#2aa3df', f'https://t.me/share/url?url={u}&text={t}', ''),
    ('link', 'نسخ الرابط', 'rgba(0,0,0,.55)', '#', 'data-copy="1"'),
  ]
  btns = ''.join(f'<a href="{h}" {x} target="_blank" rel="noopener" aria-label="{E(l)}" title="{E(l)}" class="shr" style="width:40px;height:40px;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center;border:1.5px solid rgba(255,255,255,.35)"><svg viewBox="0 0 24 24" width="21" height="21" aria-hidden="true">{ICONS[k]}</svg></a>' for k, l, bg, h, x in items)
  return (f'<div class="sharebar" data-url="{E(url)}" data-title="{E(title)}" >'
          f'{btns}<span class="copied" style="display:none;position:absolute;left:50%;top:calc(100% + 6px);transform:translateX(-50%);z-index:3;white-space:nowrap;background:#0f7a37;color:#fff;font:700 13px Cairo,sans-serif;padding:4px 8px;border-radius:8px">تم نسخ الرابط</span></div>')
def _tabvid(k):
  if k == 'index' and os.path.exists(f'{SITE}/assets/reel.json'):
    return _reelbox()
  # the poster shows at once; the 0.7-1.2 MB video only loads after the page finished and only on a good connection
  return (f'<div id="k247-tabvid" style="background:radial-gradient(ellipse 60% 75% at 50% 50%,rgba(210,25,35,.55) 0%,rgba(150,15,25,.38) 30%,rgba(70,8,14,.22) 58%,#050506 100%);padding:14px 12px 4px;text-align:center">'
          f'<video data-src="/assets/tabs/{k}.mp4?v={_vv(k)}" poster="/assets/tabs/{k}.jpg?v={_vv(k)}" autoplay muted loop playsinline preload="none" '
          f'style="width:100%;max-width:640px;aspect-ratio:16/9;object-fit:cover;border-radius:14px;display:block;margin:0 auto;box-shadow:0 8px 30px rgba(200,15,25,.25)"></video></div>' + VID_JS)

def _defer_old_video(s):
  """pages that still carry the old eager <video src=...> block get the deferred one"""
  m = re.search(r'<video src="(/assets/tabs/[^"]+)" poster="([^"]+)" autoplay muted loop playsinline preload="auto"', s)
  if m:
    s = s.replace(m.group(0), f'<video data-src="{m.group(1)}" poster="{m.group(2)}" autoplay muted loop playsinline preload="none"')
    if 'k247-tabvid' in s and 'data-src' in s and VID_JS not in s:
      k = s.index('id="k247-tabvid"'); e = s.index('</video></div>', k) + len('</video></div>')
      s = s[:e] + VID_JS + s[e:]
  return s

ADSENSE_OLD = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4447262074377071" crossorigin="anonymous"></script>\n'
GTAG_OLD = '<script async src="https://www.googletagmanager.com/gtag/js?id=G-GM6FDXBQYL"></script>\n'
GTAG_NEW = '<script>addEventListener("load",function(){setTimeout(function(){var s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id=G-GM6FDXBQYL";document.head.appendChild(s);},1200);});</script>\n'
ADSENSE = '<script>addEventListener("load",function(){setTimeout(function(){var s=document.createElement("script");s.async=true;s.crossOrigin="anonymous";s.src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4447262074377071";document.head.appendChild(s);},1500);});</script>\n'
open(f'{SITE}/ads.txt', 'w').write('google.com, pub-4447262074377071, DIRECT, f08c47fec0942fa0\n')

import shutil as _sh
for _n in ('share-ar', 'share-en'):
    _sh.copy(f'{os.path.dirname(os.path.abspath(__file__))}/{_n}.webp', f'{SITE}/assets/{_n}.webp')
for _n in ('wa-ar', 'wa-en'):
    _sh.copy(f'{os.path.dirname(os.path.abspath(__file__))}/{_n}.png', f'{SITE}/assets/{_n}.png')
WABTN = ('<a id="k247-wa" href="https://wa.me/447348548385?text=%D8%A7%D8%A8%D8%AF%D8%A3" target="_blank" rel="noopener" '
  'style="position: fixed; right: 10px; bottom: calc(14px + env(safe-area-inset-bottom)); z-index: 9997; display: block; line-height: 0; filter: drop-shadow(0 5px 12px rgba(0,0,0,.55))">'
  '<img src="/assets/wa-ar.png?v=1" alt="Kora247 على واتس اب" width="200" height="43" style="width: clamp(165px, 44vw, 200px); height: auto; display: block"></a>\n'
  '<script>(function(){var n=["447348548385","447348548384","447541303581","447522741504","447522741505","447522741506","447522741507","447522741508","447522741503","447541303580"],a=document.getElementById("k247-wa");if(!a)return;'
  'a.href="https://wa.me/"+n[Math.floor(Math.random()*n.length)]+"?text=%D8%A7%D8%A8%D8%AF%D8%A3";'
  'var en=false;try{en=localStorage.getItem("k247lang")==="en"||/[?&]lang=en/.test(location.search);}catch(e){}'
  'if(en){var i=a.querySelector("img");i.src="/assets/wa-en.png?v=1";i.alt="Kora247 on WhatsApp";a.style.right="auto";a.style.left="10px";'
  'setTimeout(function(){if(document.getElementById("k247-refresh"))a.style.bottom="calc(74px + env(safe-area-inset-bottom))";},300);}})();</script>\n')

# site bot (bot/bot.src.js), approved by BOBOS 26 Dec: stands in the header, every page
import subprocess as _sp, hashlib as _hl
_sp.run(['python3', f'{os.path.dirname(os.path.abspath(__file__))}/bot/make_bot.py'], check=True)
BOTTAG = '<script src="/assets/bot.js?v=%s" defer></script>\n' % _hl.md5(open(f'{SITE}/assets/bot.js', 'rb').read()).hexdigest()[:8]
_sh.copyfile('/home/claude/gen/sky.js', f'{SITE}/assets/sky.js')
BOTTAG += '<script src="/assets/sky.js?v=%s" defer></script>\n' % _hl.md5(open('/home/claude/gen/sky.js', 'rb').read()).hexdigest()[:8]
_sh.copyfile('/home/claude/gen/sounds.js', f'{SITE}/assets/sounds.js')   # the app's sounds on the home-screen shortcut
BOTTAG += '<script src="/assets/sounds.js?v=%s" defer></script>\n' % _hl.md5(open('/home/claude/gen/sounds.js', 'rb').read()).hexdigest()[:8]

_sh.copyfile('/home/claude/gen/ticker.js', f'{SITE}/assets/ticker.js')   # moving news line under the header, as in the app (2 Jan 2027); its headlines: assets/ticker.json (appweb/build_m.py)
BOTTAG += '<script src="/assets/ticker.js?v=%s" defer></script>\n' % _hl.md5(open('/home/claude/gen/ticker.js', 'rb').read()).hexdigest()[:8]
NTBAR = '<div id="k-nt" role="region" aria-label="آخر الأخبار" style="position: relative; z-index: 1; height: 38px; overflow: hidden; background: black"></div>\n'

# BOBOS 24 Dec: the WhatsApp ad stands in a fixed card on the home page, right under the social icons (tap the picture = plays with sound)
for _n in ('wa-ad.mp4', 'wa-ad.jpg'):
    _sh.copy(f'{os.path.dirname(os.path.abspath(__file__))}/{_n}', f'{SITE}/assets/{_n}')
WACARD = """<!--wa-card--><section id="k247-wacard" style="background:#0d0d0f;padding:14px 12px">
<div style="max-width:720px;margin:0 auto;display:flex;align-items:center;gap:16px;background:linear-gradient(115deg,#0d3a20,#0b2416 55%,#1a0a0c);border:1.5px solid #2fae5a;border-radius:18px;padding:12px;box-shadow:0 8px 26px rgba(0,0,0,.45)">
<button type="button" id="k247-waplay" aria-label="شاهد الفيديو" style="position:relative;flex:0 0 auto;width:clamp(108px,30vw,150px);aspect-ratio:9/16;padding:0;border:0;border-radius:12px;overflow:hidden;background:#000;cursor:pointer;display:block">
<video src="/assets/wa-ad.mp4?v=1" poster="/assets/wa-ad.jpg?v=1" muted loop playsinline preload="none" style="width:100%;height:100%;object-fit:cover;display:block"></video>
<span aria-hidden="true" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:46px;height:46px;border-radius:50%;background:rgba(0,0,0,.6);border:2px solid #fff;display:flex;align-items:center;justify-content:center"><svg width="20" height="20" viewBox="0 0 24 24"><path fill="#fff" d="M8 5v14l11-7z"/></svg></span></button>
<div style="flex:1 1 0;min-width:0;display:flex;flex-direction:column;gap:8px">
<strong style="font-size:clamp(20px,6vw,30px);font-weight:900;line-height:1.3;color:#fff">كل الكورة على واتساب</strong>
<span style="font-size:clamp(14px,3.9vw,18px);font-weight:700;line-height:1.7;color:#cfeedd">مواعيد المباريات وجداول الدوريات وآخر الأخبار، مجانًا</span>
<a id="k247-wacta" href="https://wa.me/447348548385?text=%D8%A7%D8%A8%D8%AF%D8%A3" target="_blank" rel="noopener" style="display:block;line-height:0;margin-top:4px"><img src="/assets/wa-ar.png?v=1" alt="Kora247 على واتس اب" width="480" height="102" style="width:100%;max-width:300px;height:auto;display:block"></a>
<a href="/share.html" target="_blank" rel="noopener" style="display:block;line-height:0"><img id="k247-share" src="/assets/share-ar.webp?v=1" alt="ابعته لصاحبك" width="560" height="107" style="width:100%;max-width:300px;height:auto;display:block"></a></div></div></section>
<script>(function(){var n=["447348548385","447348548384","447541303581","447522741504","447522741505","447522741506","447522741507","447522741508","447522741503","447541303580"],a=document.getElementById("k247-wacta"),b=document.getElementById("k247-waplay"),v=b.querySelector("video");
a.href="https://wa.me/"+n[Math.floor(Math.random()*n.length)]+"?text=%D8%A7%D8%A8%D8%AF%D8%A3";
try{if(localStorage.getItem("k247lang")==="en"||/[?&]lang=en/.test(location.search)){var i=a.querySelector("img");i.src="/assets/wa-en.png?v=1";i.alt="Kora247 on WhatsApp";i=document.getElementById("k247-share");i.src="/assets/share-en.webp?v=1";i.alt="Share with a friend";}}catch(e){}
b.onclick=function(){var d=document.createElement("div");d.style.cssText="position:fixed;inset:0;z-index:99999;background:rgba(0,0,0,.93);display:flex;align-items:center;justify-content:center";
d.innerHTML='<video src="/assets/wa-ad.mp4?v=1" poster="/assets/wa-ad.jpg?v=1" controls autoplay playsinline style="max-width:96vw;max-height:88vh;border-radius:14px"></video><button type="button" aria-label="إغلاق" style="position:absolute;top:calc(14px + env(safe-area-inset-top));right:14px;width:46px;height:46px;border-radius:50%;border:2px solid #fff;background:#c40d12;color:#fff;font:900 22px/1 sans-serif;cursor:pointer">✕</button>';
function x(e){if(e.target===d||e.target.tagName==="BUTTON")d.remove();}d.onclick=x;document.body.appendChild(d);};})();</script><!--/wa-card-->
"""

def inject_app():
  for f in glob.glob(f'{SITE}/*.html') + glob.glob(f'{SITE}/news/*.html') + glob.glob(f'{SITE}/maqalat/*.html') + glob.glob(f'{SITE}/videos/*.html') + glob.glob(f'{SITE}/memes/*.html'):
    if 'google' in os.path.basename(f): continue
    s = open(f, encoding='utf-8').read()
    s = s.replace(ADSENSE_OLD, ADSENSE).replace(GTAG_OLD, GTAG_NEW)
    if 'manifest.webmanifest' not in s:
        s = s.replace('</head>', HEADTAGS + '</head>', 1)
    if 'adsbygoogle.js' not in s:  # (loader string contains it)
        s = s.replace('</head>', ADSENSE + '</head>', 1)
    import re as _re
    if 'og:site_name' not in s:
        t = _re.search(r'<title>([^<]*)</title>', s); t = t.group(1) if t else 'Kora247'
        ds = _re.search(r'<meta name="description" content="([^"]*)"', s); ds = ds.group(1) if ds else ''
        cu = _re.search(r'<link rel="canonical" href="([^"]*)"', s); cu = cu.group(1) if cu else 'https://kora247.online/'
        s = _re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">', s, 1)
        extra = '<meta property="og:site_name" content="Kora247">\n<meta property="og:locale" content="ar_AR">\n'
        if 'og:url' not in s: extra += f'<meta property="og:url" content="{cu}">\n'
        if 'og:type' not in s: extra += '<meta property="og:type" content="website">\n'
        if 'og:description' not in s: extra += f'<meta property="og:description" content="{ds}">\n'
        if 'twitter:card' not in s: extra += '<meta name="twitter:card" content="summary_large_image">\n'
        if 'assets/logo.png">' in s:
            s = s.replace('<meta property="og:image" content="https://kora247.online/assets/logo.png">', '<meta property="og:image" content="https://kora247.online/assets/og-share.jpg?v=3">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">', 1)
        else:
            im = _re.search(r'<meta property="og:image" content="https://kora247.online/([^"]+)"', s)
            try:
                iw, ih = Image.open(f'{SITE}/{im.group(1)}').size
                extra += f'<meta property="og:image:width" content="{iw}">\n<meta property="og:image:height" content="{ih}">\n'
            except Exception:
                pass
        extra += f'<meta property="og:image:alt" content="{t}">\n'
        s = s.replace('</head>', extra + '</head>', 1)
    if 'id="k247-notify"' not in s and 'placeholder="ابحث عن لاعب أو فريق…"' in s:
        i = s.index('placeholder="ابحث عن لاعب أو فريق…"'); j = s.index('>', i) + 1
        s = s[:j] + '\n' + NOTIFYBTN + s[j:]
    if 'id="k247-now"' not in s and '<input id="q"' in s:   # BOBOS 27 Dec: time, city and weather live in the header, no box
        i = s.index('</div>', s.index('<input id="q"')) + 6; s = s[:i] + '\n<div id="k247-now" data-local></div>' + s[i:]
    if 'k247-visitor' not in s:
        s = s.replace('</nav>', '</nav>\n<div id="k247-visitor" style="display: none; text-align: center; background: #0d0d0f; color: #ff7a7a; font-weight: 800; font-size: clamp(11px, 3.3vw, 15px); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; padding: 8px 10px; border-bottom: 1px solid #222"></div>', 1)
    if 'k247-social' not in s and 'id="k247-visitor"' in s:
        i = s.index('id="k247-visitor"'); j = s.index('</div>', i) + 6
        s = s[:j] + '\n' + SOCIALBAR + s[j:]
    _base = os.path.basename(f)[:-5]
    if os.path.dirname(f) == SITE and _base in TABVID and 'id="k247-tabvid"' not in s and 'id="k247-reel"' not in s and 'id="k247-visitor"' in s:
        i = s.index('id="k247-social"') if 'id="k247-social"' in s else s.index('id="k247-visitor"')
        j = s.index('</span></div>', i) + 13 if 'id="k247-social"' in s else s.index('</div>', i) + 6
        s = s[:j] + '\n' + _tabvid(_base) + s[j:]
    s = re.sub(r'<!--wa-card-->.*?<!--/wa-card-->\n', '', s, flags=re.S)
    if f == f'{SITE}/index.html' and 'id="k247-reel"' in s:
        k = s.rindex('<style>#k247-reel .sharebar', 0, s.index('id="k247-reel"'))
        s = s[:k] + WACARD + s[k:]
    if 'href="app.html"' not in s:
        s = s.replace('<a href="about.html" style="color: #cfcfcf">من نحن</a>', APPLINK + '<a href="about.html" style="color: #cfcfcf">من نحن</a>', 1)
    s = re.sub(r'<a id="k247-wa".*?</script>\n', '', s, flags=re.S)
    if '</body>' in s:
        s = re.sub(r'<script src="/assets/(?:bot|sky|sounds|ticker)\.js[^>]*></script>\n', '', s)
        if 'id="k-nt"' not in s and '<header' in s and '<nav' in s[s.index('<header'):]:
            _k = s.index('<nav', s.index('<header')); s = s[:_k] + NTBAR + s[_k:]
        s = s.replace('</body>', WABTN + (BOTTAG if '<header' in s else '') + '</body>', 1)
    s = _defer_old_video(s)
    open(f, 'w', encoding='utf-8').write(s)
  print('app tags added')
print('app files built')
