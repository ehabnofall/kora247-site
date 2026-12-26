/* "Share as picture" for the round's matches and the league table (BOBOS, 26 Dec 2026): draws a branded, watermarked picture in the browser
   from what is on the page (so scores are the live ones) and opens the phone's own share sheet; on a computer it saves the picture. */
(function(){
var EN=false;try{EN=localStorage.getItem('k247lang')==='en'||/[?&]lang=en/.test(location.search);}catch(e){}
var W=1080,cache={},base='/assets/';
function img(u,cors){return new Promise(function(ok){var i=new Image();if(cors)i.crossOrigin='anonymous';i.onload=function(){ok(i);};i.onerror=function(){ok(null);};i.src=u;});}
function T(el){return el?el.textContent.trim():'';}
function read(){var r=[];document.querySelectorAll('#eg-round .egd,#eg-round .egm').forEach(function(n){
  if(n.classList.contains('egd')){r.push({d:T(n)});return;}
  var h=n.querySelector('.egt.h'),a=n.querySelector('.egt.a'),st=n.querySelector('.egst');
  r.push({h:T(h.querySelector('span')),hi:(h.querySelector('img')||{}).src,a:T(a.querySelector('span')),ai:(a.querySelector('img')||{}).src,k:T(n.querySelector('.egk')),s:T(n.querySelector('.egs')),t:T(st),c:st?st.style.color:''});});return r;}
function rr(c,x,y,w,h,r){c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();}
function fit(c,t,w,max,wt){for(var s=max;s>18;s--){c.font=wt+' '+s+'px Cairo,sans-serif';if(c.measureText(t).width<=w)break;}}
function crest(c,i,x,y,s){if(!i)return;var k=Math.min(s/i.width,s/i.height),w=i.width*k,h=i.height*k;c.drawImage(i,x-w/2,y-h/2,w,h);}
function button(c,b,t,cx,cy,h){c.font='900 '+Math.round(h*.42)+'px Cairo,sans-serif';var tw=c.measureText(t).width,cap=92*h/b.height,w=tw+cap*2+h*.2,x=cx-w/2,y=cy-h/2;
  c.drawImage(b,0,0,92,b.height,x,y,cap,h);c.drawImage(b,92,0,b.width-184,b.height,x+cap-1,y,w-cap*2+2,h);c.drawImage(b,b.width-92,0,92,b.height,x+w-cap,y,cap,h);
  c.fillStyle='#fff';c.textAlign='center';c.fillText(t,cx,cy+h*.02);}
function toBlob(cv){return new Promise(function(ok){cv.toBlob(ok,'image/png');});}
function fonts(){return document.fonts?Promise.all(['900 40px Cairo','700 30px Cairo'].map(function(f){return document.fonts.load(f,'الدوري 5:00 Round');})).catch(function(){}):Promise.resolve();}
async function round(){
  var r=read(),key=EN+JSON.stringify(r);if(!r.length)return null;if(cache.rk===key)return cache.rb;
  await fonts();
  var us={};r.forEach(function(x){if(x.hi)us[x.hi]=1;if(x.ai)us[x.ai]=1;});var im={},A=await Promise.all([img(base+'logo-clear.png'),img(base+'btn/tag-long.png')].concat(Object.keys(us).map(function(u){return img(u).then(function(i){im[u]=i;});})));
  var logo=A[0],tag=A[1],dh=70,mh=92,top=372,H=top+r.reduce(function(s,x){return s+(x.d?dh:mh);},0)+130;
  var cv=document.createElement('canvas');cv.width=W;cv.height=H;var c=cv.getContext('2d');c.textBaseline='middle';c.direction=EN?'ltr':'rtl';
  var g=c.createLinearGradient(0,0,W,H);g.addColorStop(0,'#0c0c0e');g.addColorStop(.6,'#141416');g.addColorStop(1,'#240406');c.fillStyle=g;c.fillRect(0,0,W,H);
  g=c.createRadialGradient(W/2,0,0,W/2,0,760);g.addColorStop(0,'rgba(217,15,15,.5)');g.addColorStop(1,'rgba(217,15,15,0)');c.fillStyle=g;c.fillRect(0,0,W,H);
  if(logo){var lw=430,lh=lw*logo.height/logo.width;c.drawImage(logo,W/2-lw/2,96-lh/2,lw,lh);}
  c.fillStyle='#fff';c.textAlign='center';c.font='900 58px Cairo,sans-serif';c.fillText(T(document.querySelector('.eg-rtitle')),W/2,232);
  if(tag)button(c,tag,EN?'Egyptian League':'الدوري المصري',W/2,316,66);
  var y=top;r.forEach(function(x,n){
    if(x.d){c.fillStyle='#ff7a7a';c.font='900 32px Cairo,sans-serif';c.textAlign=EN?'left':'right';c.fillText(x.d,EN?52:W-52,y+dh/2+6);y+=dh;return;}
    c.fillStyle='rgba(255,255,255,.075)';rr(c,40,y+5,W-80,mh-10,16);c.fill();
    var m=y+mh/2,q=EN?-1:1;                       /* q: the home team stands on the right in Arabic, on the left in English */
    crest(c,im[x.hi],W/2+q*134,m,58);crest(c,im[x.ai],W/2-q*134,m,58);
    c.fillStyle='#fff';c.textAlign=EN?'right':'left';fit(c,x.h,300,34,900);c.fillText(x.h,W/2+q*178,m+2);
    c.textAlign=EN?'left':'right';fit(c,x.a,300,34,900);c.fillText(x.a,W/2-q*178,m+2);
    c.textAlign='center';
    if(x.s){c.font='900 38px Cairo,sans-serif';c.fillText(x.s,W/2,m-(x.t?12:0));if(x.t){c.fillStyle=x.c||'#b5b5b5';c.font='700 21px Cairo,sans-serif';c.fillText(x.t,W/2,m+24);}}
    else{c.fillStyle=x.k?'#ffd9d9':'#b5b5b5';c.font='900 '+(x.k?32:26)+'px Cairo,sans-serif';c.fillText(x.k||x.t,W/2,m+2);}
    y+=mh;});
  if(logo){c.save();c.globalAlpha=.1;c.translate(W/2,(top+y)/2);c.rotate(-.35);var ww=980,wh=ww*logo.height/logo.width;if(y-top>900){c.drawImage(logo,-ww/2,-wh/2-300,ww,wh);c.drawImage(logo,-ww/2,-wh/2+300,ww,wh);}else c.drawImage(logo,-ww/2,-wh/2,ww,wh);c.restore();}
  c.fillStyle='#d90f0f';c.fillRect(0,H-14,W,14);
  c.fillStyle='#fff';c.textAlign='center';c.direction='ltr';c.font='900 38px Cairo,sans-serif';c.fillText('kora247.online',W/2,H-74);
  var b=await toBlob(cv);cache.rk=key;cache.rb=b;return b;}
async function table(){ /* the same picture the WhatsApp bot sends: drawn again by the server whenever the table changes */
  var j=await (await fetch('/live/wa.json?t='+Date.now(),{cache:'no-store'})).json(),u=j.tables.egypt.img;if(cache.tk===u)return cache.tb;
  var b=await (await fetch(u)).blob();cache.tk=u;cache.tb=new Blob([b],{type:'image/jpeg'});return cache.tb;}
function save(b,n){var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=n;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},4000);}
function add(h,make,name){if(!h||h.dataset.sh)return;h.dataset.sh=1;
  var ic='<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3M7.5 7.5 12 3l4.5 4.5M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/></svg>';
  var b=document.createElement('button');b.type='button';b.className='b3d k247-shimg';b.innerHTML=ic+'<span>'+(EN?'Share picture':'شارك الصورة')+'</span>';
  b.style.cssText='font:800 15px Cairo,sans-serif;display:inline-flex;align-items:center;gap:8px;padding:8px 16px;border-radius:10px;cursor:pointer;white-space:nowrap;flex:0 0 auto';
  var w=document.createElement('div');w.style.cssText='display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap';h.parentNode.insertBefore(w,h);w.appendChild(h);w.appendChild(b);
  var ready=null;function prep(){return make().then(function(x){if(x)ready=x;return ready;}).catch(function(){return ready;});}
  setTimeout(prep,2500);setInterval(function(){if(!document.hidden)prep();},31000);   /* ready before the tap: iPhone and iPad open the share sheet only straight after it */
  b.addEventListener('click',async function(){var x=ready||await prep();if(!x)return;var n=name+(x.type==='image/png'?'.png':'.jpg'),f=null;try{f=new File([x],n,{type:x.type});}catch(e){}
    if(f&&navigator.canShare&&navigator.canShare({files:[f]})&&/iPhone|iPad|Android|Mobile/.test(navigator.userAgent)||(f&&navigator.maxTouchPoints>1&&navigator.canShare&&navigator.canShare({files:[f]}))){try{await navigator.share({files:[f]});return;}catch(e){if(e&&e.name==='AbortError')return;}}
    save(x,n);});}
window.K247S={round:round,table:table};
function go(){if(document.getElementById('eg-round'))add(document.querySelector('h2.eg-rtitle'),round,'kora247-round');
  if(document.getElementById('eg-table')){add(document.querySelector('h2.eg-ttitle')||document.querySelector('main h1'),table,'kora247-table');}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
