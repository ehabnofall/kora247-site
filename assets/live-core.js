/*light*/// Live data for every page (24 Dec 2026): live/data.json + the 30-second scores of the kora-live function.
// Tables are worked out here with the same rules as tools/live_tables.py: +1 played from kick-off, points and rank follow the score, win/lose/level flag.
(function(){var URL='https://jhgowslwawyoiqevhivz.supabase.co/functions/v1/kora-live';
var ON=['1H','HT','2H','ET','BT','P','LIVE','INT','SUSP'],PLAY=ON.slice(0,8),DONE=['FT','AET','PEN'];
function has(a,x){return a.indexOf(x)>=0;}
function table(d,lid,raw){if(!raw||!raw.length)return raw||[];lid=+lid;
 var P={},k={},x;raw.forEach(function(r){P[r.team]=r.p;});
 for(x in d.kick||{}){var v=d.kick[x];if(+v.l===lid)k[x]={h:v.h,a:v.a,bh:v.bh,ba:v.ba,st:v.st,gh:v.gh,ga:v.ga};}
 (d.fixtures||[]).forEach(function(f){if(f.league_id!==lid||P[f.home]==null||P[f.away]==null)return;
  if(has(ON,f.status)&&!k[f.id])k[f.id]={h:f.home,a:f.away,bh:P[f.home],ba:P[f.away]};
  if(k[f.id]){if(has(ON,f.status)||has(DONE,f.status)){k[f.id].st=f.status;k[f.id].gh=f.gh||0;k[f.id].ga=f.ga||0;}else delete k[f.id];}});
 var R={},mv=0,rows=raw.map(function(r){var c={};for(var q in r)c[q]=r[q];delete c.live;R[c.team]=c;return c;});
 for(x in k){var m=k[x];[[m.h,m.bh,m.gh,m.ga],[m.a,m.ba,m.ga,m.gh]].forEach(function(t){var r=R[t[0]],f=t[2],g=t[3];if(!r)return;
  if(has(PLAY,m.st))r.live=f>g?'w':f<g?'l':'d';
  if(r.p>t[1])return;r.p++;mv=1;if(f>g)r.w++;else if(f===g)r.d++;else r.l++;r.gf+=f;r.ga+=g;r.gd+=f-g;r.pts+=f>g?3:f===g?1:0;});}
 if(mv){rows.sort(function(a,b){return b.pts-a.pts||b.gd-a.gd||b.gf-a.gf||a.rank-b.rank;});rows.forEach(function(r,i){r.rank=i+1;});}
 return rows;}
function j(u){return fetch(u,{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json();});}
function get(){return Promise.all([j('/live/data.json?t='+Date.now()),j(URL).catch(function(){return null;})]).then(function(a){var d=a[0],k=a[1];
 if(k&&k.source==='api'&&k.fixtures&&k.fixtures.length&&String(k.updated)>=String(d.updated)){
  if(String(k.updated).slice(0,10)!==String(d.updated).slice(0,10)&&!d.names)d.names={};
  d.fixtures=k.fixtures;d.updated=k.updated;
  if(d.egypt_raw&&d.egypt_raw.length)d.egypt_table=table(d,233,d.egypt_raw);
  d.tables_live={};}
 return d;});}
window.K247L={get:get,table:table};})();
