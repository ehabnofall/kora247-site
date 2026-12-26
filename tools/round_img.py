"""The next Egyptian League round as a picture for the WhatsApp bot and the site bot (1080 wide), same look as the «شارك الصورة» button
(assets/share-img.js). make(num, days, out); days=[(day label, [dict(h,a,hc,ac,mid,sub,col)])]"""
import os, subprocess, tempfile, html
from banner import chrome_bin, ROOT

def make(num, days, out):
    n = sum(len(m) for _, m in days); H = 372 + 70 * len(days) + 92 * n + 130; f = lambda x: f'file://{ROOT}/assets/fonts/{x}'; E = html.escape
    im = lambda c: f'<img src="file://{ROOT}/assets/clubs/{c}.png">' if c else ''
    big = lambda t: ' style="font-size:29px"' if len(t) > 15 else ''
    row = lambda m: (f'<div class="r"><b class="t"{big(m["h"])}>{E(m["h"])}</b><i>{im(m["hc"])}</i><div class="m"><b{"" if m.get("sub") or ":" in m["mid"] else " class=x"}>{E(m["mid"])}</b>'
                     + (f'<small style="color:{m["col"]}">{E(m["sub"])}</small>' if m.get('sub') else '') + f'</div><i>{im(m["ac"])}</i><b class="t a"{big(m["a"])}>{E(m["a"])}</b></div>')
    body = ''.join(f'<h2>{E(d)}</h2>' + ''.join(map(row, ms)) for d, ms in days); logo = f'file://{ROOT}/assets/logo-clear.png'
    wm = ''.join(f'<img class="w" src="{logo}" style="top:{y}px">' for y in ([H // 2 - 170, H // 2 + 430] if n > 7 else [H // 2 + 120]))
    p = f'''<!doctype html><html dir="rtl"><meta charset="utf-8"><style>
@font-face{{font-family:C;font-weight:900;src:url({f("cairo-arabic-900-normal.woff2")})}}@font-face{{font-family:L;font-weight:900;src:url({f("cairo-latin-900-normal.woff2")})}}
*{{box-sizing:border-box;margin:0}}html,body{{width:1080px;height:{H}px;overflow:hidden}}body{{position:relative;font:900 34px C,L;color:#fff;background:radial-gradient(760px 760px at 50% 0,rgba(217,15,15,.5),transparent),linear-gradient(150deg,#0c0c0e,#141416 60%,#240406)}}
.l{{position:absolute;left:325px;top:14px;width:430px}}h1{{position:absolute;top:186px;width:100%;text-align:center;font-size:58px;line-height:92px}}
.g{{position:absolute;top:283px;left:0;width:100%;text-align:center}}.g span{{display:inline-block;height:66px;line-height:62px;font-size:28px;padding:0 6px;border:solid transparent;border-width:0 40px;border-image:url(file://{ROOT}/assets/btn/tag-long.png) 0 92 fill/0 40px/0 stretch}}
main{{position:absolute;top:372px;left:40px;right:40px}}h2{{height:70px;line-height:82px;font-size:32px;color:#ff7a7a;padding:0 12px}}
.r{{display:flex;align-items:center;height:82px;margin:5px 0;border-radius:16px;background:rgba(255,255,255,.075)}}.t{{flex:1;text-align:left;white-space:nowrap}}.a{{text-align:right}}
i{{width:88px;display:flex;justify-content:center;flex:none}}i img{{width:58px;height:58px;object-fit:contain}}.m{{width:180px;text-align:center;color:#ffd9d9;font-size:32px;line-height:38px}}.m small{{display:block;font-size:21px;line-height:26px}}.x{{font-size:26px;color:#b5b5b5}}
.w{{position:absolute;left:50%;width:980px;transform:translate(-50%,-50%) rotate(-20deg);opacity:.1}}footer{{position:absolute;bottom:0;left:0;right:0;height:120px;line-height:92px;text-align:center;font:900 38px/92px L;direction:ltr;border-bottom:14px solid #d90f0f}}</style>
<img class="l" src="{logo}"><h1>مباريات الجولة {num}</h1><div class="g"><span>الدوري المصري</span></div><main>{body}</main>{wm}<footer>kora247.online</footer>'''
    d = tempfile.mkdtemp(); src = d + '/t.html'; open(src, 'w', encoding='utf-8').write(p); seen = []
    for i in range(5):   # two equal renders = a clean picture (see table_img.py)
        o = f'{d}/{i}.png'
        subprocess.run([chrome_bin(), '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--force-device-scale-factor=1', '--virtual-time-budget=5000', f'--window-size=1080,{H}', '--screenshot=' + o, 'file://' + src], capture_output=True, timeout=90)
        x = open(o, 'rb').read() if os.path.exists(o) else b''
        if len(x) > 30000 and x in seen: open(out, 'wb').write(x); return out
        seen.append(x)
    return None
