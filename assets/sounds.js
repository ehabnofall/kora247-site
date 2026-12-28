/* The app's own sounds on the home-screen shortcut (BOBOS 28 Dec 2026: «شغل نفس الأصوات بتاعتنا على الشورتكت»): goal, cancelled goal, start, end, line-up, 30 minutes before, news.
   Only while the shortcut is open: a phone never lets a website choose the sound of an alert that comes while it is closed. On from the start; the sound button of live.html turns it off (k247_snd = 0). */
(function(){
var app=navigator.standalone||matchMedia('(display-mode: standalone)').matches;try{app=app||sessionStorage.getItem('k247_app');}catch(e){}
if(!app||/^\/m\//.test(location.pathname))return;
var K=['goal','cancelled','whistle_start','whistle_end','lineup','before','news'],A={},ok=false,wait=null,seen=0;
function get(k){try{return localStorage.getItem(k);}catch(e){return null;}}
function set(k,v){try{localStorage.setItem(k,v);}catch(e){}}
function on(){return get('k247_snd')!=='0';}
K.forEach(function(k){var a=A[k]=new Audio('/assets/sounds/app/'+k+'.mp3');a.preload='auto';});
function play(k){if(!on())return;var a=A[k];a.muted=false;try{a.currentTime=0;}catch(e){}var p=a.play();if(p&&p.catch)p.catch(function(){wait=[k,Date.now()];});}
/* a phone allows sound only after the first touch of a page: that touch wakes all of them silently */
function wake(){if(ok)return;ok=true;['touchend','click'].forEach(function(e){removeEventListener(e,wake,true);});
 var w=wait&&Date.now()-wait[1]<20000?wait[0]:'';K.forEach(function(k){if(k===w)return;var a=A[k];a.muted=true;var p=a.play();if(p&&p.then)p.then(function(){if(a.muted){a.pause();a.currentTime=0;a.muted=false;}}).catch(function(){a.muted=false;});});if(w)play(w);}
['touchend','click'].forEach(function(e){addEventListener(e,wake,true);});
var RANK=['goal','cancelled','whistle_end','whistle_start','lineup','before','news'],OUR={'Al Ahly':1,'Zamalek SC':1,'Pyramids FC':1,'Egypt':1},L={233:1,714:1,895:1},IN=/^(1H|HT|2H|ET|BT|P|LIVE|INT)$/,END=/^(FT|AET|PEN)$/;
function old(){try{var o=JSON.parse(get('k247_ev')||'null');return o&&Date.now()-o.t<240000?o:null;}catch(e){return null;}}
function best(l){for(var i=0;i<RANK.length;i++)if(l.indexOf(RANK[i])>=0)return play(RANK[i]);}
function look(d){seen=Date.now();var o=old(),n={t:seen,f:{},p:o&&o.p||null,n:o&&o.n||null},l=[];
 (d.fixtures||[]).forEach(function(f){if(!(L[f.league_id]||OUR[f.home]||OUR[f.away]))return;var g=(f.gh||0)+(f.ga||0),s=IN.test(f.status)?1:END.test(f.status)?2:0,b=o&&o.f[f.id];n.f[f.id]=[g,s];if(!b)return;
  if(g>b[0])l.push('goal');else if(g<b[0]&&s)l.push('cancelled');if(b[1]===0&&s===1)l.push('whistle_start');if(b[1]===1&&s===2)l.push('whistle_end');});
 set('k247_ev',JSON.stringify(n));if(l.length)best(l);}
function more(){Promise.all(['/live/app_push.json','/news.json'].map(function(u){return fetch(u+'?t='+Date.now(),{cache:'no-store'}).then(function(r){return r.json();}).catch(function(){return null;});})).then(function(a){
 var o=old()||{t:Date.now(),f:{}},p={},l=[],x;if(a[0]&&a[0].fx){for(x in a[0].fx){var v=a[0].fx[x];p[x]=(v.l?1:0)+(v.b?2:0);if(o.p){var q=o.p[x]||0;if(p[x]&1&&!(q&1))l.push('lineup');if(p[x]&2&&!(q&2))l.push('before');}}o.p=p;}
 if(a[1]&&a[1].ids){var top=a[1].ids.slice(0,12);if(o.n&&top.slice(0,4).some(function(i){return o.n.indexOf(i)<0;}))l.push('news');o.n=top;}
 set('k247_ev',JSON.stringify(o));if(l.length)best(l);});}
window.K247SND={play:play,look:look};
function start(){if(!window.K247L)return;var g=K247L.get;K247L.get=function(){return g().then(function(d){try{look(d);}catch(e){}return d;});};
 setInterval(function(){if(!document.hidden&&Date.now()-seen>25000)K247L.get().catch(function(){});},30000);K247L.get().catch(function(){});more();setInterval(function(){if(!document.hidden)more();},60000);}
if(document.readyState==='loading')addEventListener('DOMContentLoaded',start);else start();
})();
