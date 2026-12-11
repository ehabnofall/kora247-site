(function(){
var K='k247_read', read;
try{read=JSON.parse(localStorage.getItem(K)||'null');}catch(x){read=null;}
var m=location.pathname.match(/\/news\/([a-z0-9-]+)\.html$/);
function save(){try{localStorage.setItem(K,JSON.stringify(read));}catch(x){}
 if(navigator.serviceWorker&&navigator.serviceWorker.controller)navigator.serviceWorker.controller.postMessage({read:read});}
fetch('/news.json',{cache:'no-store'}).then(function(r){return r.json();}).then(function(d){
 if(!read){read=d.ids.slice();}            /* first visit: start from zero */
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
var os=document.createElement('script');os.src='https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js';os.defer=true;document.head.appendChild(os);
function showBtn(on){var b=document.getElementById('k247-notify');if(b)b.style.display=on?'inline-flex':'none';}
OneSignalDeferred.push(async function(OneSignal){
 await OneSignal.init({appId:'5d0fc148-c4e9-4061-ae34-ab470f7bdf69',safari_web_id:'web.onesignal.auto.4dbe0dd2-36c1-4474-980b-740086f7dd0e',
  serviceWorkerPath:'sw.js',serviceWorkerParam:{scope:'/'},notifyButton:{enable:false}});
 showBtn(!OneSignal.Notifications.permission);
 OneSignal.Notifications.addEventListener('permissionChange',function(p){showBtn(!p);});
});
window.k247Notify=function(){
 if(ios&&!standalone){location.href='/app.html#notify';return;}
 OneSignalDeferred.push(function(OneSignal){OneSignal.Notifications.requestPermission();});
};
/* visitor counter */
(function(){var el=document.getElementById('k247-visitor');if(!el)return;var B='https://abacus.jasoncameron.dev/',NS='kora247.online/visitors',mine=null;
try{mine=localStorage.getItem('k247_vn');}catch(x){}
function show(t){el.textContent=t;el.style.display='block';}
if(!mine){fetch(B+'hit/'+NS).then(function(r){return r.json();}).then(function(d){if(d.value){try{localStorage.setItem('k247_vn',d.value);}catch(x){}show('👋 أنت الزائر رقم '+Number(d.value).toLocaleString('ar-EG'));}}).catch(function(){});}
else{fetch(B+'get/'+NS).then(function(r){return r.json();}).then(function(d){if(d.value)show('👥 عدد زوار الموقع: '+Number(d.value).toLocaleString('ar-EG')+' – وأنت الزائر رقم '+Number(mine).toLocaleString('ar-EG'));}).catch(function(){});}
})();
var dp; window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();dp=e;var b=document.getElementById('k247-install');if(b)b.style.display='inline-block';});
window.k247Install=function(){if(dp){dp.prompt();dp=null;}};
})();
