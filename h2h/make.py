"""Head-to-head race: every official Ahly v Zamalek match on a time line (BOBOS 31 Dec 2026, layout approved «ممتاز نفذ»).
python3 make.py out.mp4 [sheet]   data in data.py (totals must pass python3 data.py). One match a beat at 110 bpm (first cut with two a beat was far too fast for BOBOS): the card slides in, then stands still; famous ones stand 5 beats."""
import sys,os,re,json,subprocess,wave,numpy as np
from playwright.sync_api import sync_playwright
from data import load,tally
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H);out=os.path.abspath(sys.argv[1]);BT=60/110;FPS=30
src=open('../weekly/short.py').read();exec(src[src.index('def music('):src.index('ST=[0]')])
F=''.join(re.findall(r'@font-face\{[^}]*\}',open('../weekly/week.html',encoding='utf-8').read()))
L='../../kora247-site/assets/logo-original.png';A='../club_logos/ahly.png';Z='../club_logos/zamalek.png';B='../../kora247-site/assets/btn/tag-long.png'
MN='يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر'.split()
SP={(1924,3,17):'أول قمة رسمية',(1942,1,2):'أكبر فوز في تاريخ القمة',(1944,6,2):'ستة مرة تانية.. في نهائي الكأس',(1948,12,10):'أول قمة في الدوري المصري',(1978,4,28):'نهائي كأس مصر',(1994,1,16):'السوبر الأفريقي للزمالك',(2002,5,16):'أكبر فوز للأهلي في الدوري',(2007,7,2):'7 أهداف في نهائي الكأس',(2020,11,27):'نهائي القرن في أفريقيا',(2021,11,5):'8 أهداف.. الأكثر في تاريخ القمة',(2024,9,27):'السوبر الأفريقي للزمالك بركلات الترجيح',(2026,10,11):'آخر قمة لحد النهارده'}
WO={(2024,6,25),(2025,3,11)}
M=load();assert tally(M)==(103,53,79) and len(M)==235 and all(k in [m['d'] for m in M] for k in SP)
# time table in beats
t=6;TT=[]
for i,m in enumerate(M):
    s=m['d'] in SP
    if s and t%1:TT[-1][1]+=.5;t+=.5
    n=5 if s else 1;TT.append([t,n]);t+=n
if t%1:TT[-1][1]+=.5;t+=.5
END=t;T=(END+12)*BT  # results table; then finish() adds the end card of our news reels (logo + site + voice, BOBOS 31 Dec)
D=[];a=z=d=0
for m,(s,n) in zip(M,TT):
    a+=m['a']>m['z'];z+=m['z']>m['a'];d+=m['a']==m['z']
    D.append(dict(s=s*BT,n=n*BT,sp=SP.get(m['d'],''),dt=f"{MN[m['d'][1]-1]} {m['d'][0]}",c=m['c'],a=m['a'],z=m['z'],p=('ركلات الترجيح '+str(m['p'][0])+' - '+str(m['p'][1])) if m['p'] else ('نتيجة اعتبارية' if m['d'] in WO else ''),A=a,Z=z,D=d))
card=lambda m:f'<div class="c"><em>{m["dt"]}</em><i class="dot"></i><div class="k {"w1" if m["a"]>m["z"] else "w2" if m["z"]>m["a"] else ""}"><div><img src="{A}"><p>{m["a"]}</p></div><div><img src="{Z}"><p>{m["z"]}</p></div></div></div>'
l10,l5=tally(M[-10:]),tally(M[-5:]);row=lambda n,x:f'<tr class="r"><td>{n}</td><td class="g">{x[0]}</td><td>{x[2]}</td><td>{x[1]}</td></tr>'
CSS=F+'''*{margin:0;box-sizing:border-box}html{overflow:hidden;width:1080px}body{width:1080px;height:1920px;overflow:hidden;font-family:C;font-weight:900;color:#fff;position:relative;background:radial-gradient(900px 700px at 50% 34%,#7d0d14 0,#3a0509 48%,#120103 100%)}
.st{position:absolute;inset:-300px;background:repeating-linear-gradient(112deg,#ffffff07 0 46px,transparent 46px 120px)}.wm{position:absolute;width:1300px;left:-110px;top:760px;opacity:.06;filter:grayscale(1) brightness(3)}
.lg{position:absolute;height:120px;left:50%;transform:translateX(-50%);top:150px}.t{position:absolute;left:0;right:0;top:285px;text-align:center;font-size:82px;line-height:1.3}.s{position:absolute;left:0;right:0;top:392px;text-align:center;font-size:42px;color:#ffc9cc}
.bd{position:absolute;top:490px;height:480px;width:430px;border-radius:44px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;outline:9px solid transparent}.bd img{height:200px}.bd b{font-size:185px;line-height:1.08}.bd span{font-size:40px;opacity:.9;line-height:1.2}
.a{right:60px;background:linear-gradient(#e0131f,#9b0a13);box-shadow:0 18px 50px #0008}.z{left:60px;background:linear-gradient(#fff,#dcdce0);color:#c8101a;box-shadow:0 18px 50px #0008}
.dr{position:absolute;left:465px;top:660px;width:150px;height:150px;border-radius:50%;background:#141416;border:6px solid #fff;display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:2}.dr b{font-size:62px;line-height:1}.dr span{font-size:27px;line-height:1.3}
.br{position:absolute;left:60px;right:60px;top:1000px;height:26px;border-radius:20px;overflow:hidden;background:#fff}.br i{position:absolute;right:0;top:0;bottom:0;background:#ff2a38}
.ln{position:absolute;left:0;right:0;top:1150px;height:8px;background:#ffffff59}.ln:after{content:"";position:absolute;top:0;bottom:0;right:0;width:50%;background:#ffd21f}
.c{position:absolute;top:1154px;left:0;width:0;height:0}.c em{position:absolute;width:600px;left:-300px;text-align:center;font-style:normal;font-size:56px;top:-126px;transform-origin:50% 100%;white-space:nowrap}.dot{position:absolute;width:44px;height:44px;left:-22px;top:-22px;border-radius:50%;background:#fff}
.k{position:absolute;top:56px;left:-215px;width:430px;border-radius:44px;padding:28px 24px 20px;border:7px solid #ffffff2e;background:#1c1c20;display:flex;direction:rtl;text-align:center;transform-origin:50% 0}.k div{flex:1}.k img{height:150px}.k p{font-size:128px;line-height:1.1}
.w1{background:linear-gradient(#c8101a,#7d0911)}.w2{background:linear-gradient(#fff,#d9d9de);color:#c8101a}
.tag{position:absolute;left:300px;width:480px;top:1590px;height:86px;background:url(BTN) center/100% 100%;display:flex;align-items:center;justify-content:center;font-size:36px;padding-bottom:8px}
.q{position:absolute;left:30px;right:30px;top:1692px;text-align:center;font-size:52px;line-height:1.3;color:#ffd21f}.u{position:absolute;left:0;right:0;top:1786px;text-align:center;font-size:36px;direction:ltr;color:#ffc9cc}
.tb{position:absolute;left:60px;top:1070px;border-collapse:separate;border-spacing:0 12px;width:960px;font-size:52px;text-align:center}.tb td{padding:18px 6px 24px;background:#ffffff1c}.tb tr td:first-child{border-radius:0 26px 26px 0;font-size:42px;width:300px}.tb tr td:last-child{border-radius:26px 0 0 26px}.tb th{font-size:38px;color:#ffc9cc}.tb img{height:74px;vertical-align:middle}.tb .g{color:#ffd21f}
#in{position:absolute;inset:0;background:radial-gradient(900px 900px at 50% 45%,#8d0f17 0,#3a0509 55%,#120103 100%);z-index:9;text-align:center}#in .x{position:absolute;left:0;right:0}#in img.cr{position:absolute;height:430px;top:640px}'''.replace('BTN',B)
HTML=f'''<!doctype html><html dir="rtl"><meta charset="utf-8"><style>{CSS}</style><div class="st"></div><img class="wm" src="{L}"><img class="lg" src="{L}"><div class="t">الأهلي × الزمالك</div><div class="s">كل المباريات الرسمية من 1924 إلى 2026</div>
<div class="bd a"><img src="{A}"><b>0</b><span>فوز للأهلي</span></div><div class="bd z"><img src="{Z}"><b>0</b><span>فوز للزمالك</span></div><div class="dr"><b>0</b><span>تعادل</span></div><div class="br"><i></i></div>
<div id="tl"><div class="ln"></div>{"".join(card(m) for m in D)}</div><table class="tb"><tr class="r"><th></th><th><img src="{A}"></th><th>تعادل</th><th><img src="{Z}"></th></tr>{row('كل المباريات',(103,53,79))}{row('آخر 10',l10)}{row('آخر 5',l5)}</table>
<div class="tag"><span></span></div><div class="q"></div><div class="u">kora247.online</div>
<div id="in"><img class="x" src="{L}" style="height:190px;left:50%;right:auto;top:260px;transform:translateX(-50%)"><img class="cr" src="{A}" style="right:90px"><img class="cr" src="{Z}" style="left:90px"><div class="x i1" style="top:1130px;font-size:150px;line-height:1.2">235 قمة</div><div class="x i2" style="top:1330px;font-size:104px;color:#ffd21f;line-height:1.3">مين كسب أكتر؟</div></div></html>'''
JS='const D='+json.dumps(D,ensure_ascii=False)+f',BT={BT},E={END*BT};'+'''const $=s=>document.querySelector(s),C=[...document.querySelectorAll('.c')],K=C.map(c=>[c.children[0],c.children[1],c.children[2]]),cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),eo=x=>1-Math.pow(1-cl(x),3),bk=x=>{x=cl(x);return 1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2)},R=[...document.querySelectorAll('.r')],hid=(e,v)=>e.style.visibility=v?'visible':'hidden';
const st=(e,o,g)=>{e.style.outlineColor=`rgba(255,210,31,${o})`;e.style.transform=`scale(${1+g})`};
function render(t){const s0=D[0].s;$('#in').style.display=t<s0?'block':'none';if(t<s0){const a=bk(t/.4),cr=document.querySelectorAll('.cr');cr[0].style.transform=`translateX(${(1-a)*600+0}px)`;cr[1].style.transform=`translateX(${-(1-a)*600}px)`;$('.i1').style.transform=`scale(${bk((t-.47)/.3)})`;$('.i2').style.transform=`scale(${bk((t-.94)/.3)})`;$('#in').style.opacity=1;}
$('.st').style.transform=`translateX(${(t*18)%129}px)`;
let i=D.findIndex(m=>t<m.s+m.n-1e-6);const end=i<0;if(end)i=D.length-1;const m=D[i],l=t-m.s;let pos;const mv=.38*BT;
if(end)pos=i;else if(t<s0)pos=-1;else{const x=cl(l/mv);pos=i-1+x*x*(3-2*x)}
const hit=t>=m.s+mv*.8-1e-6,q=end?D[i]:hit?m:(D[i-1]||{A:0,Z:0,D:0}),since=hit?t-(m.s+mv*.8):9,p=Math.max(0,1-since/.3);
$('.a b').textContent=q.A;$('.z b').textContent=q.Z;$('.dr b').textContent=q.D;const w=end?'e':m.a>m.z?'a':m.z>m.a?'z':'d';const o=1;
st($('.a'),end?1:hit&&w=='a'?o:0,hit&&w=='a'?.045*p:0);st($('.z'),hit&&w=='z'?o:0,hit&&w=='z'?.045*p:0);$('.dr').style.transform=`scale(${1+(hit&&w=='d'?.2*p:0)})`;$('.dr').style.borderColor=hit&&w=='d'?'#ffd21f':'#fff';$('.br i').style.width=(q.A+q.Z?100*q.A/(q.A+q.Z):50)+'%';
hid($('#tl'),!end);hid($('.tag'),!end&&t>=s0);
C.forEach((c,j)=>{const d=j-pos,ad=Math.abs(d),v=ad<3.2&&!end;c.style.display=v?'block':'none';if(!v)return;const f=1-cl(ad),e=f*f*(3-2*f),sc=.55+.45*e;c.style.transform=`translateX(${540-(d*250+100*cl(d,-1,1))}px)`;c.style.zIndex=Math.round(e*9);c.style.opacity=.6+.4*e;K[j][0].style.transform=`scale(${.58+.42*e})`;K[j][0].style.top=(-116-10*e)+'px';K[j][0].style.color=f>.5?'#ffd21f':'#fff';K[j][1].style.transform=`scale(${.62+.38*e})`;K[j][1].style.background=f>.5?'#ffd21f':'#fff';
const pu=j===i&&m.sp&&hit?1+.05*Math.max(0,1-since/.35):1;K[j][2].style.transform=`scale(${sc*pu})`;K[j][2].style.borderColor=f>.5?'#ffd21f':'#ffffff2e'});
if(!end){$('.tag span').textContent=m.c;const Q=$('.q');Q.textContent=m.sp||m.p||('المباراة رقم '+(i+1));Q.style.color=m.sp?'#ffd21f':'#ffffffcc';Q.style.fontSize=m.sp?(m.sp.length>32?'46px':'58px'):'42px';Q.style.transform=m.sp?`scale(${.7+.3*bk((l-mv)/.25)})`:'none'}
else{const x=t-E;R.forEach((r,j)=>{r.style.opacity=cl((x-.15-j*.23)/.15);r.style.transform=`translateY(${(1-eo((x-.15-j*.23)/.3))*70}px)`});const Q=$('.q');Q.textContent='أجمل قمة شفتها في حياتك؟ اكتبها لنا 👇';Q.style.color='#ffd21f';Q.style.fontSize='50px';Q.style.transform=`scale(${bk((x-1.4)/.3)})`}
if(!end)R.forEach(r=>r.style.opacity=0)}'''
def finish(race):
    """race pictures (first T seconds) + music + end card of the news reels, cut from a normal reel (endcard.mp4: last 2.9 s of reel-morning.mp4)"""
    cuts=[m['s'] for m in D if m['sp']]+[END*BT];music(T+.5,cuts,END*BT+4*BT,'_h.wav');X=.3;C=4.4
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',race,'-i','endcard.mp4','-i','_h.wav','-i','../../kora247-site/assets/sounds/outro-kora247.mp3','-filter_complex',
     f'[0:v]trim=0:{T},setpts=PTS-STARTPTS,settb=AVTB,fps=30,setsar=1,format=yuv420p[a];[1:v]settb=AVTB,fps=30,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=3,trim=0:{C},setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration={X}:offset={T-X}[v];'
     f'[2:a]aformat=channel_layouts=stereo:sample_rates=44100,atrim=0:{T},afade=t=out:st={T-.9}:d=0.9,loudnorm=I=-15:TP=-1.5,aresample=44100,apad=pad_dur=6[m];[3:a]aformat=channel_layouts=stereo:sample_rates=44100,adelay={int((T-X+.1)*1000)}|{int((T-X+.1)*1000)}[n];[m][n]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.9[s]',
     '-map','[v]','-map','[s]','-c:v','libx264','-preset','medium','-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','44100','-movflags','+faststart','-t',str(T-X+C),out],check=True);os.remove('_h.wav')
if sys.argv[2:3]==['finish']:finish(sys.argv[3]);sys.exit()
with sync_playwright() as p:
    open('_h.html','w',encoding='utf-8').write(HTML);b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e))
    g.goto('file://'+H+'/_h.html');g.wait_for_timeout(1500);g.add_script_tag(content=JS+';window.render=render');print('missing',g.evaluate('[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)'),round(T,1),'s')
    if len(sys.argv)>2:
        from PIL import Image
        sp=[m['s']+1.2 for m in D if m['sp']];TS=[1.6]+sp[:3]+[D[60]['s']+.1,D[100]['s']+.2]+sp[3:]+[END*BT-9*0+3];I=Image.new('RGB',(8*300,-(-len(TS)//8)*533))
        for i,x in enumerate(TS):g.evaluate(f'render({x})');g.screenshot(path='/tmp/s.png');I.paste(Image.open('/tmp/s.png').convert('RGB').resize((300,533)),(i%8*300,i//8*533))
        I.save('/tmp/h2h.jpg',quality=92)
    else:
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','_race.mp4'],stdin=subprocess.PIPE)
        for f in range(round(T*FPS)):g.evaluate(f'render({f/FPS})');ff.stdin.write(g.screenshot(type='jpeg',quality=90))
        ff.stdin.close();ff.wait();finish('_race.mp4')
os.remove('_h.html')
