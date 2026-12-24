"""League table as a picture for the WhatsApp bot (880 wide): make(title, date, rows, out); rows=[{rank,ar,crest,p,gd,pts}]"""
import os, subprocess, sys, tempfile, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from banner import chrome_bin, ROOT

LEG = '<span dir="rtl" style="font:900 27px C,L">يلعب الآن: <b style="color:#22e55c">● فائز</b>&nbsp; <b style="color:#ff5a5a">● خاسر</b>&nbsp; <b style="color:#c3c8d0">● متعادل</b></span>'
LC = {'w': '#22e55c', 'l': '#ff2d2d', 'd': '#c3c8d0'}   # winning / losing / level right now


def make(title, date, rows, out, zones=None):
    z = zones or {}; H = 250 + 74 * len(rows) + 96; f = lambda n: f'file://{ROOT}/assets/fonts/{n}'
    tr = ''.join(f'''<div class="r{' o' if i % 2 else ''}"><b class="k" style="{'background:' + z[r['rank']] if r['rank'] in z else ''}">{r['rank']}</b><i{f' class="on" style="--c:{LC[r["live"]]}"' if r.get('live') in LC else ''}>{f'<img src="file://{ROOT}/assets/clubs/{r["crest"]}.png">' if r.get('crest') else ''}</i><b class="t" style="font-size:{38 if len(r['ar']) <= 15 else 32 if len(r['ar']) <= 19 else 27}px">{html.escape(r['ar'])}</b><b class="s">{r['p']}</b><b class="s g">{r['gd'] and format(r['gd'], '+d')}</b><b class="p">{r['pts']}</b></div>''' for i, r in enumerate(rows))
    p = f'''<!doctype html><html dir="rtl"><meta charset="utf-8"><style>
@font-face{{font-family:C;font-weight:900;src:url({f("cairo-arabic-900-normal.woff2")})}}@font-face{{font-family:L;font-weight:900;src:url({f("cairo-latin-900-normal.woff2")})}}
*{{box-sizing:border-box;margin:0}}html,body{{position:relative;width:880px;height:{H}px;overflow:hidden;background:#141416}}body{{font:900 38px C,L;color:#fff;background:radial-gradient(900px 420px at 85% 0,#b10d14,transparent 65%),linear-gradient(160deg,#0b0b0d,#1b1b1f 60%,#3a0709)}}
header{{height:176px;padding:24px 36px;display:flex;align-items:center;justify-content:space-between}}header img{{height:92px}}h1{{font-size:50px;line-height:1.25}}header small{{font-size:28px;color:#ffd21f}}
.h,.r{{display:flex;align-items:center;margin:0 26px;padding:0 14px;height:74px}}.h{{font-size:27px;color:#ffd21f}}.r{{background:#ffffff14;border-radius:12px;height:68px;margin-bottom:6px}}.o{{background:#ffffff24}}
.k{{width:58px;height:52px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-family:L;font-size:33px;flex:none}}i{{width:76px;text-align:center;flex:none}}i img{{width:54px;height:54px;object-fit:contain;vertical-align:middle;filter:drop-shadow(0 0 2px #ffffffb0) drop-shadow(0 0 1px #ffffff90)}}
i.on{{position:relative}}i.on:before{{content:'';position:absolute;left:50%;top:50%;width:62px;height:62px;transform:translate(-50%,-50%);border-radius:50%;border:4px solid var(--c);box-shadow:0 0 18px 7px var(--c)}}i.on img{{position:relative;width:46px;height:46px}}
.w{{position:absolute;left:50%;width:760px;transform:translate(-50%,-50%) rotate(-24deg);opacity:.15;pointer-events:none}}
.t{{flex:1;white-space:nowrap}}.s{{width:88px;text-align:center;font-family:L;font-size:34px;color:#dcdce0;direction:ltr}}.p{{width:112px;height:54px;border-radius:10px;background:#fff;color:#c8101a;text-align:center;font-family:L;font-size:41px;line-height:54px}}
footer{{height:90px;display:flex;align-items:center;justify-content:center;font-family:L;font-size:36px;direction:ltr}}.h b{{text-align:center}}</style>
<header><div><h1>{html.escape(title)}</h1><small>{html.escape(date)}</small></div><img src="file://{ROOT}/assets/logo-clear.png"></header>
<div class="h"><b style="width:58px">#</b><b class="t" style="text-align:right;padding-right:76px">الفريق</b><b style="width:88px">لعب</b><b style="width:88px">الفارق</b><b style="width:112px">النقاط</b></div>{tr}{''.join(f'<img class="w" style="top:{t}px" src="file://{ROOT}/assets/logo-clear.png">' for t in (250 + 74 * len(rows) * .27, 250 + 74 * len(rows) * .76))}<footer>{LEG if any(r.get('live') for r in rows) else 'kora247.online'}</footer></html>'''
    d = tempfile.mkdtemp(); src = d + '/t.html'; open(src, 'w', encoding='utf-8').write(p); seen = []
    for i in range(5):   # two equal renders = a clean picture (see lineup_team.py)
        o = f'{d}/{i}.png'; subprocess.run([chrome_bin(), '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--force-device-scale-factor=1', '--virtual-time-budget=5000', f'--window-size=880,{H}', '--screenshot=' + o, 'file://' + src], timeout=60, capture_output=True)
        x = open(o, 'rb').read() if os.path.exists(o) else b''
        if len(x) > 30000 and x in seen: open(out, 'wb').write(x); return out
        seen.append(x)
