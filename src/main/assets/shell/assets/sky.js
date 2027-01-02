/* Kora247 live sky (BOBOS 27 Dec 2026): the header background is the visitor's real weather.
   Drawn by formula from a clock that never restarts, so there is no loop and no cut. */
(function(){
var VS='attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
var FS=`#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
uniform vec2 R;uniform float T,W,cov,heavy,rain,snow,fog,storm,day,dusk,dim,SX,CX,calm;
float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
const mat2 M=mat2(1.6,1.2,-1.2,1.6);
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n(p);p=M*p+3.1;a*=.5;}return s;}
float fb3(vec2 p){float s=0.,a=.5;for(int i=0;i<3;i++){s+=a*n(p);p=M*p+3.1;a*=.5;}return s;}
float dens(vec2 q){vec2 w=vec2(fb3(q*.9+T*.028),fb3(q*.9+7.3-T*.023));return fbm(q+w*.75);}
float streak(vec2 p,float sc,float sp,float am){p.x+=p.y*(.10+W*.10);p*=vec2(sc,sc*.09);float c=floor(p.x);p.y+=T*sp*(.85+.3*h(vec2(c,3.)))+h(vec2(c,9.))*17.;
 float r=floor(p.y);vec2 f=fract(p);float k=h(vec2(c,r));if(k>am)return 0.;float x=abs(f.x-.2-.6*h(vec2(r,c)));float l=.35+.4*h(vec2(c+5.,r));
 return smoothstep(.07,.0,x)*smoothstep(0.,.08,f.y)*smoothstep(l,l*.35,f.y);}
float flakes(vec2 p,float sc,float sp,float am){p*=sc;p.y+=T*sp;p.x+=T*sp*.28+sin(T*.35+p.y*.8)*.25;vec2 c=floor(p),f=fract(p)-.5;float k=h(c);if(k>am)return 0.;
 vec2 o=(vec2(h(c+3.),h(c+8.))-.5)*.55+vec2(sin(T*(.4+k)+k*30.)*.1,0.);float r=.07+.10*h(c+1.);return smoothstep(r,r*.35,length(f-o))*(.55+.45*h(c+4.));}
void main(){
 vec2 p=gl_FragCoord.xy/R.y;float A=R.x/R.y,y=p.y;
 vec2 sp=vec2(A*mix(SX,.42,dusk),mix(.80,.20,dusk));float sd=length(p-sp);
 /* sky */
 vec3 dz=vec3(.10,.38,.80),dh=vec3(.60,.83,.98),nz=vec3(.012,.025,.085),nh=vec3(.075,.125,.27);
 vec3 c=mix(mix(nh,nz,pow(y,.75)),mix(dh,dz,pow(y,.85)),day);
 c=mix(c,mix(vec3(1.,.56,.27),mix(vec3(.80,.36,.45),vec3(.20,.22,.48),smoothstep(.35,1.,y)),smoothstep(0.,.6,y)),dusk*.85);
 float gr=clamp(heavy,0.,1.);
 vec3 gs=mix(vec3(.045,.055,.085),mix(vec3(.62,.69,.77),vec3(.40,.47,.56),y),max(day,.0));
 c=mix(c,gs,gr*.85);
 float clr=1.-clamp(cov*1.15-.1,0.,1.);
 /* stars + moon */
 float nt=(1.-day)*(1.-dusk);
 if(nt>.01){vec2 g=p*26.;vec2 ci=floor(g);float k=h(ci);vec2 o=vec2(h(ci+2.),h(ci+5.))*.7+.15;float s=length(fract(g)-o);
  float tw=.65+.35*sin(T*(.6+k*1.7)+k*60.);c+=step(.80,k)*smoothstep(.09,.0,s)*tw*nt*(.35+.65*h(ci+7.))*vec3(.85,.92,1.)*(1.-gr);
  float r=.105;float m=smoothstep(r,r-.012,sd);float sh=smoothstep(r*1.02,r*.72,length(p-sp-vec2(.055,.030)));
  float cr=fb3((p-sp)*17.+4.);vec3 mc=vec3(.98,.96,.88)*(.80+.28*cr);
  c+=vec3(.45,.55,.80)*exp(-sd*5.5)*.42*nt*(1.-gr*.8);c=mix(c,mc,m*(1.-sh*.94)*nt*(1.-gr));}
 /* sun */
 float sv=max(day,dusk)*(1.-gr);vec3 sc=mix(vec3(1.,.96,.80),vec3(1.,.66,.32),dusk);
 float an=atan(p.y-sp.y,p.x-sp.x);float ray=.5+.5*fb3(vec2(an*3.2,T*.05));
 c+=sc*(exp(-sd*3.2)*.50+exp(-sd*9.)*.55*ray)*sv;c=mix(c,vec3(1.,.985,.90),smoothstep(.098,.082,sd)*sv);
 /* clouds */
 float pr=1./(y*.75+.55);vec2 q=vec2((p.x-A*.5)*pr*1.25,pr*2.3);q.x-=CX;q.y+=T*.006;
 float d=dens(q);vec2 L=normalize(sp-p+1e-4)*.13;float d2=dens(q+vec2(L.x,-L.y));
 float th=mix(.80,.26,cov);float a=smoothstep(th,th+mix(.20,.34,cov),d);
 float lt=clamp(.62+(d-d2)*2.6,0.,1.);float th2=smoothstep(th,th+.55,d);
 vec3 cl=mix(vec3(.66,.73,.83),vec3(1.),lt);cl=mix(cl,cl*vec3(.86,.89,.94),th2*.55);
 vec3 cg=mix(vec3(.36,.41,.48),vec3(.74,.78,.83),lt)*(1.-.22*rain-.30*storm);cl=mix(cl,cg,gr);
 cl=mix(cl,mix(vec3(.62,.34,.42),vec3(1.,.74,.52),lt),dusk*.8*(1.-gr));
 vec3 cn=mix(vec3(.055,.075,.13),vec3(.20,.25,.38),lt)+vec3(.20,.24,.34)*exp(-sd*4.)*(1.-gr);cl=mix(cn,cl,max(day,dusk*.75));
 c=mix(c,cl,a*mix(.93,.97,gr));
 c+=sc*exp(-sd*4.)*.16*sv+sc*exp(-sd*8.)*.35*dusk*(1.-gr);
 /* fog */
 if(fog>.01){float f1=fbm(vec2(p.x*1.1-T*.06,y*2.4+T*.006)),f2=fbm(vec2(p.x*2.-T*.10+9.,y*3.6));float f=clamp(.38+f1*.75+f2*.25-y*.30,0.,1.);
  c=mix(c,mix(vec3(.13,.15,.20),vec3(.84,.87,.90),day),f*fog);}
 /* lightning */
 if(storm>.01){float w=floor(T/3.4),u=fract(T/3.4)*3.4,k=h(vec2(w,2.));if(k>.12){float s0=k*2.;float e=exp(-max(u-s0,0.)*7.)*step(s0,u)+.7*exp(-max(u-s0-.22,0.)*5.)*step(s0+.22,u);
  float bx=A*(.12+.76*h(vec2(w,5.)));float px=bx+(fb3(vec2(y*6.,w))-.45)*.38+(fb3(vec2(y*22.,w+3.))-.45)*.09;float bl=(smoothstep(.013,.004,abs(p.x-px))+.35*smoothstep(.06,.0,abs(p.x-px)))*smoothstep(.02,.1,y);
  c+=vec3(.62,.68,.95)*e*storm*mix(1.,.35,calm)*(.20+.45*exp(-abs(p.x-bx)*1.6));c+=vec3(.95,.96,1.)*bl*min(e*1.4,1.)*storm;}}
 /* rain / snow */
 if(rain>.01){float s=streak(p,46.,1.55,.20+.45*rain)*.60+streak(p+4.,30.,1.95,.14+.40*rain)*.80+streak(p+9.,74.,1.25,.25+.45*rain)*.38;
  c=mix(c,mix(vec3(.62,.70,.84),vec3(.93,.97,1.),day),clamp(s,0.,1.)*mix(.55,.72,day));c=mix(c,gs*1.12,.10*rain*(1.-y));}
 if(snow>.01){float s=flakes(p,6.,.42,.35*snow)+flakes(p+3.,10.,.50,.45*snow)*.85+flakes(p+7.,17.,.55,.55*snow)*.6;c=mix(c,vec3(1.),clamp(s,0.,1.)*.95);}
 c*=dim;c+=(h(gl_FragCoord.xy+fract(T))-.5)/255.;
 gl_FragColor=vec4(c,1.);}`;
/* WMO weather code -> [clouds, grey, rain, snow, fog, storm] */
function look(k){
 if(k===0)return[.10,0,0,0,0,0];if(k===1)return[.47,0,0,0,0,0];if(k===2)return[.68,.04,0,0,0,0];if(k===3)return[.92,.72,0,0,0,0];
 if(k===45||k===48)return[.80,.70,0,0,.92,0];if(k>=51&&k<=57)return[.86,.70,.32,0,.10,0];
 if(k===61||k===66||k===80)return[.88,.78,.55,0,0,0];if(k===63||k===81)return[.95,.88,.78,0,0,0];if(k===65||k===67||k===82)return[1,1,1,0,.12,0];
 if(k===71||k===77||k===85)return[.90,.62,0,.65,.05,0];if(k===73)return[.94,.66,0,.85,.10,0];if(k===75||k===86)return[1,.70,0,1,.22,0];
 if(k>=95)return[1,1,.95,0,0,1];return[.47,0,0,0,0,0];}
window.K247Sky=function(host,o){o=o||{};
 var c=document.createElement('canvas');c.id='k-sky';c.setAttribute('aria-hidden','true');
 c.style.cssText='position:absolute;left:0;top:0;width:100%;pointer-events:none;z-index:0;opacity:0;transition:opacity 1.2s';
 var g=c.getContext('webgl',{alpha:false,antialias:false,depth:false,powerPreference:'low-power'});if(!g)return null;
 function sh(t,s){var x=g.createShader(t);g.shaderSource(x,s);g.compileShader(x);if(!g.getShaderParameter(x,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(x));return x;}
 var P=g.createProgram();try{g.attachShader(P,sh(g.VERTEX_SHADER,VS));g.attachShader(P,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(P);g.useProgram(P);}catch(e){if(window.console)console.log('sky',e);return null;}
 g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(P,0,'a');g.linkProgram(P);g.useProgram(P);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);
 host.insertBefore(c,host.firstChild);
 var N=['cov','heavy','rain','snow','fog','storm','W','day','dusk','dim'],U={},cur=null,to={};['R','T','SX','CX','calm'].concat(N).forEach(function(k){U[k]=g.getUniformLocation(P,k);});
 var Q=1,W,H;function size(){W=host.clientWidth;H=o.height?o.height():host.clientHeight;c.style.height=H+'px';var d=Math.min(1.5,window.devicePixelRatio||1)*Q;c.width=Math.round(W*d);c.height=Math.round(H*d);g.viewport(0,0,c.width,c.height);}
 function set(s){var l=look(s.code);N.slice(0,6).forEach(function(k,i){to[k]=l[i];});to.W=Math.min(1,(s.wind==null?10:s.wind)/50);to.day=s.day;to.dusk=s.dusk||0;to.dim=s.dim==null?1:s.dim;
  if(!cur){cur={};N.forEach(function(k){cur[k]=to[k];});c.style.opacity=1;}}
 /* phones set to "reduce motion" still get the moving sky (BOBOS), only the flash of the lightning is softer */
 var calm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches?1:0,last=0,slow=0,drawn=0,cx=null,frames=0;
 function seen(){var b=c.getBoundingClientRect();return b.bottom>0&&b.top<(window.innerHeight||900);}
 function draw(){var now=(o.time?o.time():(Date.now()/1000)%7200);if(cx===null)cx=(now*.055)%600;
  g.uniform1f(U.SX,o.px?o.px/W:o.sx||(W<700?.215:.52));g.uniform1f(U.CX,cx);g.uniform1f(U.calm,calm);g.uniform2f(U.R,c.width,c.height);g.uniform1f(U.T,now);N.forEach(function(k){g.uniform1f(U[k],cur[k]);});g.drawArrays(g.TRIANGLES,0,3);}
 function step(t){if(document.hidden||!cur||!seen())return;var dt=t-last;if(dt<(cur.rain>.01||cur.snow>.01||cur.storm>.01?15:30))return;last=t;
  if(dt<400&&drawn++<240&&drawn>20){if(dt>48)slow++;if(slow>25&&Q>.5){Q*=.7;slow=0;drawn=0;size();}}
  var d=Math.min(dt,100),e=1-Math.exp(-d/900);N.forEach(function(k){cur[k]+=(to[k]-cur[k])*e;});if(cx!==null)cx+=d/1000*(.035+.065*cur.W);draw();}
 function tick(t){requestAnimationFrame(tick);frames++;step(t);}
 /* some in-app browsers starve requestAnimationFrame: a timer takes over */
 var f0=0;setInterval(function(){if(frames===f0)step(performance.now());f0=frames;},50);
 size();addEventListener('resize',size);setTimeout(size,800);requestAnimationFrame(tick);
 return{set:set,size:size,canvas:c};};
})();
/* the site: header background = the visitor's weather (app.js keeps it in localStorage k247-wx). No weather or no WebGL = the plain header stays. */
(function(){
var h=document.querySelector('header');if(!h||!window.K247Sky||document.getElementById('k-sky'))return;var H=document.documentElement,sky=null,wx=null;
function zone(){var n=document.getElementById('k-nt')||h.querySelector('nav'),t=h.getBoundingClientRect().top;return n?Math.max(120,n.getBoundingClientRect().top-t):h.clientHeight;}
function ss(a,b,x){x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x);}
/* minutes from sunrise and sunset -> how much day, how much sunset colour */
function light(w){var n=Date.now()/1000,d=w.is_day?1:0,k=0;if(w.sr&&w.ss){var D=86400,m=function(s){var x=((n-s)%D+D)%D;return(x>D/2?x-D:x)/60;},r=m(w.sr),s=m(w.ss);
  if(Math.abs(r)<70||Math.abs(s)<70){if(Math.abs(r)<Math.abs(s)){d=ss(-30,40,r);k=ss(-45,-5,r)*(1-ss(5,55,r));}else{d=1-ss(-40,30,s);k=ss(-55,-5,s)*(1-ss(5,45,s));}}}return[d,k];}
function go(){if(!wx||typeof wx.weather_code!=='number')return;
 if(!sky){if(getComputedStyle(h).position==='static')h.style.position='relative';
  [].forEach.call(h.children,function(e){if(getComputedStyle(e).position==='static'){e.style.position='relative';e.style.zIndex='2';}});
  /* the phone app: the sky is drawn at the site's full size and the header shows its top part, with the sun and the moon left of the bell (30 Dec 2026) */
  sky=K247Sky(h,window.K247APPBOT?{height:function(){return 250;},px:28.5}:{height:zone});if(!sky)return;H.classList.add('k-skyon');window.K247_SKYON=true;}
 var l=light(wx),dark=H.getAttribute('data-theme')==='dark';sky.set({code:wx.weather_code,wind:wx.wind_speed_10m,day:l[0],dusk:l[1],dim:dark?.72:1});}
window.K247_SKY=function(w){wx=w;go();};
try{var o=JSON.parse(localStorage.getItem('k247-wx')||'null');if(o&&Date.now()-o.t<18e5)wx=o.v;}catch(e){}
go();setInterval(go,60000);if(window.MutationObserver)new MutationObserver(go).observe(H,{attributes:true,attributeFilter:['data-theme']});
})();
