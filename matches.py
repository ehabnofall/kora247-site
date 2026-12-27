# MATCH PAGES (BOBOS 27 Dec 2026): /matches.html = every match we covered, newest first, grouped by date; /match.html?id=<fixture> = its events + numbers.
# Data: kora247-site/live/matches/*.json, written by tools/match_data.py (live job + matches.yml back-fill). Exec'd by build.py after live.py. Dark colours here, theme.py makes the white look.
import json as _json, re as _re, os as _os
from clubs import CLUB_AR as _CA, NAT as _NAT, has as _ch
_CL = {k: v for k, v in {**_CA, **_NAT}.items() if _ch(v)}


def _kits():
    """{club slug: colour} from the crest itself (its strongest colour), for clubs whose shirt colour the API does not give"""
    from PIL import Image
    import colorsys, collections
    fix = {'zamalek': '#e9ebf0', 'ahly': '#d90f0f', 'pyramids': '#6cc5f0', 'man-city': '#6cabdd', 'newcastle': '#241f20', 'tottenham': '#132257', 'ittihad': '#0a8a3c', 'real-madrid': '#e9ebf0', 'chelsea': '#034694', 'liverpool': '#c8102e', 'man-united': '#da291c'}
    out = {}
    for sl in set(_CL.values()):
        if sl in fix:
            out[sl] = fix[sl]; continue
        try:
            im = Image.open(f'{SITE}/assets/clubs/{sl}.png').convert('RGBA').resize((48, 48))
        except Exception:
            continue
        c = collections.Counter()
        for r, g, b, a in im.getdata():
            if a < 200: continue
            h, l, s_ = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
            if s_ > .35 and .15 < l < .75: c[(r // 40, g // 40, b // 40)] += 1
        out[sl] = '#%02x%02x%02x' % tuple(min(255, v * 40 + 20) for v in c.most_common(1)[0][0]) if c else '#5a606d'
    return out


def _story_links():
    """{fixture id: story id}: the report of that match on our site (both clubs on the card + the score in the title or the facts)"""
    try:
        ix = _json.load(open(f'{SITE}/live/matches/index.json', encoding='utf-8'))
    except Exception:
        return {}
    import datetime as dt
    st = []
    for a in sorted(ALL, key=lambda x: (0 if any(str(f[0]) == 'النتيجة' for f in x.get('facts') or []) else 1) + (0 if _re.search(r'\d-\d', str((x.get('cardspec') or {}).get('h1', '')) + str((x.get('cardspec') or {}).get('big', ''))) else 1)):   # the report itself (it has a «النتيجة» fact) before any other story of the match
        c = set((a.get('cardspec') or {}).get('clubs') or [])
        if c and a.get('date_iso'):
            st.append((a['id'], a['date_iso'], c, a.get('title', '') + ' ' + ' '.join(' '.join(map(str, f)) for f in a.get('facts') or [])))
    out = {}
    _n = lambda x: x.split()[0]
    for m in ix:
        if m['st'] not in ('FT', 'AET', 'PEN'):
            continue
        d = dt.datetime.fromtimestamp(m['ts'], dt.timezone(dt.timedelta(hours=2))).date()
        t = {_CL.get(m['ha']), _CL.get(m['aa'])}
        sc = _re.compile(r'(?<!\d)(%s-%s|%s-%s)(?!\d)' % (m['gh'], m['ga'], m['ga'], m['gh']))
        for i, iso, c, txt in st:
            if ((t == c) or (c < t and all(_n(x) in txt for x in (m['ha'], m['aa'])))) and 0 <= (dt.date.fromisoformat(iso) - d).days <= 1 and sc.search(txt) and not _re.search('expected(?!-goals)', i):
                out[m['id']] = i
                break
    return out


CSS_M = '''<style>
.km{--mc:#17171a}
.km .k{background:#17171a;border:1px solid #2a2a2e;border-radius:18px;padding:16px;margin-bottom:14px}
.km h2{margin:0 0 12px;font-size:20px;font-weight:900;border-right:6px solid #d90f0f;padding-right:10px;color:#f2f2f2}
.k247-en .km h2{border-right:0;padding-right:0;border-left:6px solid #d90f0f;padding-left:10px}
.km .mu{color:#b5b5b5}
.km .hd{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;text-align:center;gap:8px;color:#f2f2f2}
.km .hd img{width:74px;height:74px;object-fit:contain}.km .hd b{display:block;font-weight:900;font-size:18px;line-height:1.35}
.km .sc{font-weight:900;font-size:46px;line-height:1.1;white-space:nowrap}.km .tg{display:inline-block;background:#d90f0f;color:#ffffff;border-radius:99px;padding:3px 16px;font-size:14px;font-weight:900}
.km .inf{text-align:center;margin-top:12px;font-size:14px;font-weight:700;color:#b5b5b5;line-height:1.7}
.km .tl{position:relative}.km .tl:before{content:"";position:absolute;top:0;bottom:0;left:50%;width:2px;margin-left:-1px;background:#2a2a2e}
.km .e{display:grid;grid-template-columns:minmax(0,1fr) 58px minmax(0,1fr);align-items:center;padding:8px 0}
.km .m{position:relative;justify-self:center;background:#d90f0f;color:#ffffff;border-radius:99px;font-size:13px;font-weight:900;min-width:44px;padding:0 6px;text-align:center;line-height:25px;direction:ltr}
.km .c{display:flex;align-items:center;gap:8px;min-width:0;color:#f2f2f2}.km .c b{display:block;font-weight:900;font-size:16px;line-height:1.35}.km .c small{font-size:13px;line-height:1.35;display:block;color:#b5b5b5}.km .ic{font-size:20px;width:26px;text-align:center;flex:none}
.km .cd{display:inline-block;width:15px;height:20px;border-radius:3px;vertical-align:middle}.km .mp{display:inline-block;width:22px;height:22px;border-radius:50%;background:#d90f0f;color:#ffffff;font-size:13px;line-height:22px;font-weight:900}.km .su{display:inline-block;width:22px;height:22px;border-radius:50%;background:#13823e;color:#ffffff;font-size:14px;line-height:21px;font-weight:900}
.km .sep{position:relative;text-align:center;margin:6px 0}.km .sep span{display:inline-block;background:#17171a;color:#b5b5b5;font-size:14px;font-weight:800;padding:2px 12px}
.km .s{margin-bottom:13px}.km .l{display:grid;grid-template-columns:70px 1fr 70px;align-items:center;text-align:center;font-size:15px;font-weight:700;margin-bottom:3px}
.km .l span{color:#b5b5b5}.km .l b{color:#f2f2f2;font-size:17px;font-weight:700}.km .l b.w{font-weight:900;font-size:19px}.km .l b:first-child{text-align:start}.km .l b:last-child{text-align:end}
.km .pb{display:flex;height:22px;border-radius:11px;overflow:hidden;border:2px solid #55555c}.km .pb u,.km .b2 u{display:block}
.km .b2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.km .b2 i{display:flex;height:10px;border-radius:5px;background:#2a2a2e}.km .b2 i:last-child{justify-content:flex-end}.km .b2 u{border-radius:5px;border:1px solid #55555c;box-sizing:border-box}
.km .big b{font-size:23px!important;font-weight:900!important}.km .big{margin-bottom:18px}
.km .kt{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}.km .kt button{font:800 14px Cairo,sans-serif;border-radius:99px;padding:6px 16px;cursor:pointer;border:1px solid #55555c;background:#1d1d21;color:#f2f2f2}.km .kt button.on{background:#d90f0f;color:#ffffff;border-color:#d90f0f}
.km .t{display:grid;grid-template-columns:1fr 1fr;gap:10px}.km .t div{background:#1d1d21;border-radius:14px;padding:10px 12px;display:flex;align-items:center;justify-content:space-between;gap:8px;font-weight:900;font-size:16px;color:#f2f2f2}.km .t em{font-style:normal;background:#13823e;color:#ffffff;border-radius:8px;padding:1px 10px}
.km a.r{display:grid;grid-template-columns:minmax(0,1fr) 92px minmax(0,1fr);align-items:center;gap:6px;padding:12px 4px;border-top:1px solid #2a2a2e;text-decoration:none;color:#f2f2f2;font-weight:800;font-size:16px}
.km .r:first-of-type{border-top:0}.km .r .x{display:flex;align-items:center;gap:8px;min-width:0;line-height:1.3}.km .r .x:last-of-type{justify-content:flex-end;text-align:end}.km .r img{width:34px;height:34px;object-fit:contain;flex:none}
.km .r .q{text-align:center}.km .r .q b{display:block;font-weight:900;font-size:22px;line-height:1.2;white-space:nowrap}.km .r .q small{font-size:12px;font-weight:700;color:#b5b5b5;line-height:1.3;display:block}.km .r .on{color:#22e55c!important}
@media(max-width:760px){.km .hd img{width:62px;height:62px}.km .sc{font-size:40px}.km .k{padding:14px 12px}.km .c b{font-size:15px}}
</style>'''
JS_M = r'''<script>
(function(){var EN=false;try{EN=localStorage.getItem('k247lang')==='en'||/[?&]lang=en/.test(location.search);}catch(e){}
var CL=__CLUBS__,KC=__KITS__,SL=__LINKS__,ON=['1H','HT','2H','ET','BT','P','LIVE','INT'];
var LG={'233':['الدوري المصري','Egyptian League'],'714':['كأس مصر','Egypt Cup'],'895':['كأس الرابطة','League Cup'],'12':['دوري أبطال أفريقيا','CAF Champions League'],'20':['الكونفدرالية الأفريقية','CAF Confederation Cup'],'39':['الدوري الإنجليزي','Premier League'],'140':['الدوري الإسباني','La Liga'],'135':['الدوري الإيطالي','Serie A'],'78':['الدوري الألماني','Bundesliga'],'61':['الدوري الفرنسي','Ligue 1'],'307':['الدوري السعودي','Saudi Pro League'],'203':['الدوري التركي','Süper Lig'],'2':['دوري أبطال أوروبا','Champions League'],'3':['الدوري الأوروبي','Europa League'],'848':['دوري المؤتمر الأوروبي','Conference League'],'206':['كأس تركيا','Turkish Cup'],'504':['كأس الملك','King\'s Cup'],'547':['السوبر الإيطالي','Italian Super Cup'],'826':['السوبر السعودي','Saudi Super Cup']};
function L(a,b){return EN?b:a;}
function lg(m){var x=LG[m.lid];if(x)return L(x[0],x[1]);if(!EN&&/Super Cup/.test(m.lg))return m.ct==='Italy'?'كأس السوبر الإيطالي':m.ct==='Saudi-Arabia'?'كأس السوبر السعودي':'كأس السوبر';return m.lg;}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function cr(ar){var s=CL[ar];return s?'<img src="/assets/clubs/'+s+'.png" alt="" loading="lazy">':'';}
function nm(m,i){return esc(EN?(i?m.a:m.h):(i?m.aa:m.ha));}
function day(ts){return new Date(ts*1000).toLocaleDateString(EN?'en-GB':'ar-EG-u-nu-latn',{timeZone:'Africa/Cairo',weekday:'long',day:'numeric',month:'long',year:'numeric'}).replace('،','');}
function hm(ts){return new Date(ts*1000).toLocaleTimeString(EN?'en-GB':'ar-EG-u-nu-latn',{timeZone:'Africa/Cairo',hour:'numeric',minute:'2-digit',hour12:true});}
function stt(m){var s=m.st;if(s==='HT')return L('نهاية الشوط الأول','Half-time');if(s==='FT')return L('انتهت','Full time');if(s==='AET')return L('بعد وقت إضافي','After extra time');if(s==='PEN')return L('ركلات الترجيح ','Penalties ')+(m.ph&&m.ph[0]!=null?m.ph[0]+' - '+m.ph[1]:'');if(ON.indexOf(s)>=0)return L('الدقيقة ','Minute ')+(m.el||'');return hm(m.ts);}
function sc(m){return m.gh==null?'–':'<bdi>'+m.gh+'</bdi> - <bdi>'+m.ga+'</bdi>';}
function j(u){return fetch(u+'?t='+Date.now(),{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json();});}
function title(t){var h=document.querySelector('h1');if(h)h.textContent=t;document.title=t+' | Kora247';}
var list=document.getElementById('km-list'),one=document.getElementById('km-one');
if(list){if(EN)title('All the matches we covered');
 var draw=function(){j('/live/matches/index.json').then(function(a){var h='',d='';a.forEach(function(m){var x=day(m.ts);if(x!==d){h+=(d?'</div>':'')+'<div class="k"><h2>'+x+'</h2>';d=x;}
  h+='<a class="r" href="/match.html?id='+m.id+(/[?&]lang=en/.test(location.search)?'&lang=en':'')+'"><span class="x">'+cr(m.ha)+'<span>'+nm(m,0)+'</span></span><span class="q"><b>'+sc(m)+'</b><small'+(ON.indexOf(m.st)>=0?' class="on"':'')+'>'+stt(m)+'</small><small>'+esc(lg(m))+'</small></span><span class="x"><span>'+nm(m,1)+'</span>'+cr(m.aa)+'</span></a>';});
  list.innerHTML=h?h+'</div>':'<p class="mu">'+L('لا توجد مباريات بعد.','No matches yet.')+'</p>';}).catch(function(){if(!list.innerHTML)list.innerHTML='<p class="mu">'+L('تعذر تحميل المباريات، حدّث الصفحة.','Could not load the matches, please refresh.')+'</p>';});};draw();setInterval(draw,60000);}
if(one){var id=(location.search.match(/[?&]id=(\d+)/)||[])[1],part='s',last='';
 var ST=[['pos','الاستحواذ','Possession'],['xg','الأهداف المتوقعة','Expected goals'],['sh','التسديدات','Shots'],['on','على المرمى','On target'],['in','من داخل المنطقة','Inside the box'],['co','الركنيات','Corners'],['pa','التمريرات الصحيحة','Accurate passes'],['fo','الأخطاء','Fouls'],['of','التسلل','Offsides'],['sv','تصديات الحارس','Saves']];
 var rgb=function(c){c=c.replace('#','');if(c.length===3)c=c.replace(/./g,'$&$&');return [0,2,4].map(function(i){return parseInt(c.substr(i,2),16);});},far=function(a,b){a=rgb(a);b=rgb(b);return Math.abs(a[0]-b[0])+Math.abs(a[1]-b[1])+Math.abs(a[2]-b[2]);};
 var kits=function(m){var k=(m.kit||['#444','#444']).slice();[m.ha,m.aa].forEach(function(n,i){if(k[i]==='#444')k[i]=KC[CL[n]]||'#5a606d';});if(far(k[0],k[1])<110)k[1]=far(k[0],'#e9ebf0')>200?'#e9ebf0':'#241f20';return k;};
 var bars=function(m){var s=m[part]||{},k=kits(m),h='';ST.forEach(function(x){var v=s[x[0]];if(!v)return;var a=v[0],b=v[1],mx=Math.max(a,b)||1,f=function(n){return x[0]==='xg'?n.toFixed(2):n;};
  if(x[0]==='pos')h+='<div class="s big"><div class="l"><b>'+a+'%</b><span>'+L(x[1],x[2])+'</span><b>'+b+'%</b></div><div class="pb"><u style="width:'+a+'%;background:'+k[0]+'"></u><u style="flex:1;border-inline-start:2px solid #888;background:'+k[1]+'"></u></div></div>';
  else h+='<div class="s"><div class="l"><b'+(a>b?' class="w"':'')+'>'+f(a)+'</b><span>'+L(x[1],x[2])+'</span><b'+(b>a?' class="w"':'')+'>'+f(b)+'</b></div><div class="b2" ><i>'+(a?'<u style="width:'+100*a/mx+'%;background:'+k[0]+'"></u>':'')+'</i><i>'+(b?'<u style="width:'+100*b/mx+'%;background:'+k[1]+'"></u>':'')+'</i></div></div>';});return h;};
 /* BOBOS 27 Dec 21:58 (Cairo): every match's numbers can be shared: buttons + a picture with our watermark (drawn here on a canvas, 1080x1350) */
 var PIC=null,im=function(u){return new Promise(function(ok){var i=new Image();i.onload=function(){ok(i);};i.onerror=function(){ok(null);};i.src=u;});};
 var picture=function(m){var W=1080,H=1350,c=document.createElement('canvas');c.width=W;c.height=H;var g=c.getContext('2d'),X=function(x){return EN?x:W-x;},k=kits(m);
  var ic=function(a){return CL[a]?im('/assets/clubs/'+CL[a]+'.png'):Promise.resolve(null);};
  return Promise.all([im('/assets/logo-original.png'),im('/assets/btn/tag-long.png'),ic(m.ha),ic(m.aa),document.fonts.load('900 40px Cairo','أ1A'),document.fonts.load('700 40px Cairo','أ1A')]).then(function(r){
   var T=function(t,x,y,z,w,al,col,mx){g.direction=EN?'ltr':'rtl';g.textAlign=al||'center';g.fillStyle=col||'#fff';g.textBaseline='middle';do{g.font=w+' '+z+'px Cairo, sans-serif';z-=2;}while(mx&&g.measureText(t).width>mx&&z>18);g.fillText(t,x,y);};
   var b=g.createRadialGradient(W*.5,H*.3,60,W*.5,H*.42,H*.8);b.addColorStop(0,'#5a0c10');b.addColorStop(.5,'#2a0507');b.addColorStop(1,'#070102');g.fillStyle=b;g.fillRect(0,0,W,H);
   var lo=r[0];if(lo){var lh=1000*lo.height/lo.width;g.save();g.globalAlpha=.2;g.translate(W/2,H*.62);g.rotate(-.2);g.drawImage(lo,-500,-lh/2,1000,lh);g.restore();var h2=290*lo.height/lo.width;g.drawImage(lo,X(145)-145+(EN?30:-30),24,290,h2);}
   var lab=L('أرقام المباراة','Match numbers')+(part==='s1'?L(' - الشوط الأول',' - First half'):part==='s2'?L(' - الشوط الثاني',' - Second half'):'');
   if(r[1]){g.drawImage(r[1],X(740)-280,46,560,96);}T(lab,X(740),98,38,900,'center','#fff',430);
   T(day(m.ts),W/2,196,30,700,'center','#ffd0d0');T(lg(m),W/2,238,28,700,'center','#ffd0d0');
   [[r[2],250,EN?m.h:m.ha],[r[3],830,EN?m.a:m.aa]].forEach(function(q){var i=q[0];if(i){var z=Math.min(200/i.width,200/i.height);g.save();g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=24;g.drawImage(i,X(q[1])-i.width*z/2,376-i.height*z/2,i.width*z,i.height*z);g.restore();}T(q[2],X(q[1]),514,46,900,'center','#fff',430);});
   g.direction='ltr';T('',0,0,20,700);g.direction='ltr';g.textAlign='center';g.fillStyle='#fff';g.font='900 120px Cairo, sans-serif';g.fillText(EN?m.gh+' - '+m.ga:m.ga+' - '+m.gh,W/2,372);T(stt(m),W/2,458,30,900,'center','#ff6b6b');
   var gl=[[],[]];m.ev.forEach(function(e){if(['goal','pen','own'].indexOf(e.k)>=0)gl[e.s].push(e);});var most=0;gl.forEach(function(a,i){a.slice(0,3).forEach(function(e,n){most=Math.max(most,n+1);T((EN?e.pe:e.p)+(e.k==='pen'?L(' (ر.ج)',' (pen)'):e.k==='own'?L(' (عكسي)',' (og)'):'')+'  '+(e.m+(e.x||0)),X(i?830:250),566+n*36,27,700,'center','#ffd0d0',440);});});
   var s=m[part]||{},R=ST.filter(function(x){return s[x[0]];}).slice(0,8),y=Math.max(600,570+most*36+12),st=Math.min(86,(1276-y)/R.length);
   R.forEach(function(x){var v=s[x[0]],f=function(n){return x[0]==='xg'?n.toFixed(2):x[0]==='pos'?n+'%':String(n);},tot=(v[0]+v[1])||1,w=(W-140-6)*(v[0]+v[1]?v[0]/tot:.5),q=st*.36;
    T(f(v[0]),X(70),y+q,40,900,EN?'left':'right');T(L(x[1],x[2]),W/2,y+q,31,700,'center','#ffd0d0');T(f(v[1]),X(W-70),y+q,40,900,EN?'right':'left');
    var by=y+st*.66,bh=20;g.save();g.beginPath();var rr=function(a,b,w,h,r){g.moveTo(a+r,b);g.arcTo(a+w,b,a+w,b+h,r);g.arcTo(a+w,b+h,a,b+h,r);g.arcTo(a,b+h,a,b,r);g.arcTo(a,b,a+w,b,r);g.closePath();};rr(70,by,W-140,bh,10);g.clip();g.fillStyle=k[1];g.fillRect(70,by,W-140,bh);g.fillStyle=k[0];g.fillRect(EN?70:W-70-w,by,w,bh);g.fillStyle='#fff';g.fillRect((EN?70+w:W-70-w)-2,by,4,bh);g.restore();g.beginPath();rr(70,by,W-140,bh,10);g.strokeStyle='#fff';g.lineWidth=3;g.stroke();y+=st;});
   T('kora247.online',W/2,1314,34,900,'center','#fff');
   return new Promise(function(ok){c.toBlob(function(bl){ok(bl);},'image/jpeg',.92);});});};
 var ready=function(m){PIC=null;var p=part;picture(m).then(function(b){if(p!==part)return;PIC=b;var i=document.getElementById('km-pic');if(i&&b){if(i.src)URL.revokeObjectURL(i.src);i.src=URL.createObjectURL(b);i.style.display='block';}}).catch(function(){});};
 var fname=function(m){return 'kora247-'+m.id+(part==='s'?'':'-'+part)+'.jpg';};
 var save=function(m){if(!PIC)return;var a=document.createElement('a');a.href=URL.createObjectURL(PIC);a.download=fname(m);document.body.appendChild(a);a.click();a.remove();};
 var share=function(m){if(!PIC)return;var f=null;try{f=new File([PIC],fname(m),{type:'image/jpeg'});}catch(e){}var u='https://kora247.online/live/matches/'+m.id+'.html';if(f&&navigator.canShare&&navigator.canShare({files:[f]}))navigator.share({files:[f],text:document.title.split(' | ')[0]+'\n'+u}).catch(function(){});else save(m);};
 var shareCard=function(m){var u='https://kora247.online/live/matches/'+m.id+'.html',b='font-family:inherit;border:0;cursor:pointer;font-weight:900;font-size:16px;padding:12px 22px',num=Object.keys(m.s||{}).length>2;
  return '<div class="k"><h2>'+L('شارك أرقام المباراة','Share the match numbers')+'</h2>'+(num?'<img id="km-pic" alt="'+L('صورة أرقام المباراة','Match numbers picture')+'" style="display:none;width:100%;max-width:420px;height:auto;margin:0 auto 14px;border-radius:14px"><div style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center;margin-bottom:16px"><button class="b3d" id="km-sh" style="'+b+'">'+L('شارك الصورة','Share the picture')+'</button><button class="b3d" id="km-sv" style="'+b+'">'+L('حمّل الصورة','Save the picture')+'</button></div>':'')+__BAR__+'</div>';};
 var ev=function(m){if(!m.ev.length)return '';var h='',sep=false,HTs='<div class="sep"><span>'+L('نهاية الشوط الأول','Half-time')+(m.ht&&m.ht[0]!=null?' <bdi>'+m.ht[0]+'</bdi> - <bdi>'+m.ht[1]+'</bdi>':'')+'</span></div>';
  m.ev.forEach(function(e){if(!sep&&e.m>45){h+=HTs;sep=true;}
   var p=esc(EN?e.pe:e.p),q=e.q?esc(EN?e.qe:e.q):'',ic='',t='';
   if(e.k==='goal'){ic='⚽';t=q?L('صناعة ','Assist: ')+q:L('هدف','Goal');}if(e.k==='pen'){ic='⚽';t=L('هدف من ركلة جزاء','Penalty goal');}if(e.k==='own'){ic='⚽';t=L('هدف عكسي','Own goal');}
   if(e.k==='miss'){ic='<span class="mp">✕</span>';t=L('ركلة جزاء ضائعة','Missed penalty');}if(e.k==='yel'){ic='<span class="cd" style="background:#ffc800"></span>';t=L('بطاقة صفراء','Yellow card');}if(e.k==='red'){ic='<span class="cd" style="background:#e01010"></span>';t=L('بطاقة حمراء','Red card');}
   if(e.k==='sub'){ic='<span class="su">⇄</span>';t=L('تبديل','Substitution')+(q?': '+p+' / '+q:'');if(q)t=L('دخل ','On: ')+q+'<br>'+L('خرج ','Off: ')+p;}if(e.k==='var'){ic='📺';t='VAR';}
   var c='<div class="c"><span class="ic">'+ic+'</span><div>'+(e.k==='sub'?'<b>'+L('تبديل','Substitution')+'</b><small>'+t+'</small>':'<b>'+p+'</b><small>'+t+'</small>')+'</div></div>';
   h+='<div class="e">'+(e.s?'<div></div>':c)+'<span class="m">'+e.m+(e.x?'+'+e.x:'')+"'"+'</span>'+(e.s?c:'<div></div>')+'</div>';});
  if(!sep&&['1H'].indexOf(m.st)<0)h+=HTs;
  return '<div class="k"><h2>'+L('أحداث المباراة','Match events')+'</h2><div class="tl">'+h+'</div></div>';};
 var draw1=function(m){var t=nm(m,0)+' '+m.gh+'-'+m.ga+' '+nm(m,1);title(t.replace(/&amp;/g,'&'));
  var h='<div class="k"><div class="hd"><div>'+cr(m.ha)+'<b>'+nm(m,0)+'</b></div><div><div class="sc">'+sc(m)+'</div><span class="tg">'+stt(m)+'</span></div><div>'+cr(m.aa)+'<b>'+nm(m,1)+'</b></div></div><div class="inf">'+esc(lg(m))+' • '+day(m.ts)+' • '+hm(m.ts)+(m.f&&m.f[0]&&m.f[1]?'<br>'+L('الخطة','Formation')+' <bdi dir="ltr">'+m.f[0]+'</bdi> × <bdi dir="ltr">'+m.f[1]+'</bdi>':'')+'</div></div>';
  h+=ev(m);
  if(Object.keys(m.s||{}).length>2){var T=[['s',L('المباراة كلها','Full match')],['s1',L('الشوط الأول','First half')],['s2',L('الشوط الثاني','Second half')]].filter(function(x){return Object.keys(m[x[0]]||{}).length>2;});
   h+='<div class="k"><h2>'+L('أرقام المباراة','Match numbers')+'</h2>'+(T.length>1?'<div class="kt">'+T.map(function(x){return '<button data-p="'+x[0]+'"'+(x[0]===part?' class="on"':'')+'>'+x[1]+'</button>';}).join('')+'</div>':'')+'<div id="km-b">'+bars(m)+'</div></div>';}
  h+=shareCard(m);
  if(m.best&&(m.best[0]||m.best[1]))h+='<div class="k"><h2>'+L('الأعلى تقييمًا','Best rated')+'</h2><div class="t">'+m.best.map(function(b){return b?'<div>'+esc(EN?b.ne:b.n)+'<em>'+b.r.toFixed(1)+'</em></div>':'<span></span>';}).join('')+'</div></div>';
  h+='<div style="display:flex;gap:12px;flex-wrap:wrap">'+(SL[m.id]?'<a class="b3d" style="text-decoration:none;font-weight:900;font-size:16px;padding:12px 22px" href="/news/'+SL[m.id]+'.html">'+L('اقرأ خبر المباراة','Read the match story')+'</a>':'')+'<a class="b3d" style="text-decoration:none;font-weight:900;font-size:16px;padding:12px 22px" href="/matches.html">'+L('كل المباريات','All matches')+'</a></div>';
  one.innerHTML=h;one.querySelectorAll('.kt button').forEach(function(b){b.onclick=function(){part=b.dataset.p;one.querySelectorAll('.kt button').forEach(function(x){x.className=x===b?'on':'';});document.getElementById('km-b').innerHTML=bars(m);ready(m);};});
  if(document.getElementById('km-sh')){document.getElementById('km-sh').onclick=function(){share(m);};document.getElementById('km-sv').onclick=function(){save(m);};ready(m);}};
 var load=function(){j('/live/matches/'+id+'.json').then(function(m){var s=JSON.stringify(m);if(s!==last){last=s;draw1(m);}if(ON.indexOf(m.st)>=0)setTimeout(load,45000);}).catch(function(){if(!last)one.innerHTML='<p class="mu">'+L('المباراة غير موجودة.','Match not found.')+'</p><a href="/matches.html">'+L('كل المباريات','All matches')+'</a>';else setTimeout(load,60000);});};
 if(id)load();else location.replace('/matches.html');}
})();
</script>'''
_bar = share_bar('https://kora247.online/live/matches/IDID.html', 'TTTT').replace('\n', '')
JS_M = JS_M.replace('__BAR__', _json.dumps(_bar, ensure_ascii=False).replace('</', '<\\/') + ".split('IDID').join(m.id).split('data-title=\"TTTT\"').join('data-title=\"'+esc(document.title.split(' | ')[0])+'\"').split('TTTT').join(encodeURIComponent(document.title.split(' | ')[0]))", 1)
JS_M = JS_M.replace('__CLUBS__', _json.dumps(_CL, ensure_ascii=False), 1).replace('__KITS__', _json.dumps(_kits()), 1).replace('__LINKS__', _json.dumps(_story_links()), 1)
open(f'{SITE}/matches.html', 'w', encoding='utf-8').write(nav_href(page_shell('__none__', 'نتائج وأرقام كل المباريات | Kora247', 'كل المباريات التي غطاها Kora247 مرتبة من الأحدث إلى الأقدم: النتيجة والأهداف والبطاقات والاستحواذ والتسديدات لكل مباراة.', 'كل المباريات', CSS_M + '<div class="km" id="km-list"></div>' + JS_M), 'matches.html'))
open(f'{SITE}/match.html', 'w', encoding='utf-8').write(nav_href(page_shell('__none__', 'أحداث وأرقام المباراة | Kora247', 'أحداث المباراة بالدقيقة والاستحواذ والتسديدات والركنيات وأعلى اللاعبين تقييمًا.', 'أحداث وأرقام المباراة', CSS_M + '<div class="km" id="km-one" style="max-width:720px;margin:0 auto"></div>' + JS_M + SHARE_JS), 'matches.html'))
print('match pages built', len(_story_links()), 'stories linked')
