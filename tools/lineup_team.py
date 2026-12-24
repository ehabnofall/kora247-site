"""Line-up picture of ONE team (1080x1350) on BOBOS's own template (24 Dec 2026: his pitch, shirts and blue name plates).
side = push_live side dict {team, ar, formation, xi:[[name, number, pos, "row:col"]], kit, gk}; col 1 = LEFT side of the team."""
import html, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from banner import chrome_bin, ROOT
from lineup_banner import _crest, _short
XS = {1: [800], 2: [531, 1067], 3: [329, 800, 1270], 4: [228, 624, 976, 1372], 5: [160, 480, 800, 1120, 1440]}
YS = {3: [1201, 790, 380], 4: [1201, 888, 590, 292], 5: [1230, 990, 750, 520, 292], 2: [1201, 600]}   # middle of the name plate


def label(n):
    """name for the plate (14 letters at most): Arabic names keep «عبد ...» together"""
    if not any('\u0600' <= c <= '\u06ff' for c in n): return _short(n)
    w = n.split()
    if len(n) <= 14 or len(w) < 2: return n
    return ' '.join(w[-2:]) if w[-2] in ('عبد', 'أبو', 'ابو', 'بن') else w[-1]


def lum(c):
    c = c.lstrip('#'); c = ''.join(x * 2 for x in c) if len(c) == 3 else c
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4)); return .3 * r + .59 * g + .11 * b


def shirt(x, y, k, num, name, sc=1.):
    ink = k['num'] if abs(lum(k['num']) - lum(k['body'])) > 60 else ('#ffffff' if lum(k['body']) < 140 else '#111111')
    st = ''.join(f'<i class="st" style="top:{t}px;background:{k["stripe"]}"></i>' for t in (82, 108)) if k.get('stripe') else ''
    n = label(name); fs = 41 if len(n) <= 9 else 37 if len(n) <= 10 else 32 if len(n) <= 13 else 28
    return (f'<div class="s" style="left:{x-153}px;top:{y-286}px;transform:scale({sc});transform-origin:153px 286px"><div class="b" style="background-color:{k["body"]}">{st}<i class="sh"></i></div>'
            f'<img src="file://{ROOT}/assets/lineup/frame.webp"><b class="n" style="color:{ink}">{num}</b><b class="nm" style="font-size:{fs}px">{html.escape(n)}</b></div>')


def page(side, title, info):
    rows = {}
    for n, num, _, g in side['xi']:
        r, c = map(int, g.split(':')); rows.setdefault(r, []).append((c, n, num))
    rr = sorted(rows); ys = YS.get(len(rr) - 1) or [1230 - i * 940 / (len(rr) - 2) for i in range(len(rr) - 1)]; out = []
    for i, r in enumerate(rr):
        row = sorted(rows[r]); y = 1515 if i == 0 else ys[i - 1]; m = len(row); xs = XS.get(m) or [150 + j * 1300 / (m - 1) for j in range(m)]
        sc = .78 if len(rr) > 5 else 1.
        for x, (_, n, num) in zip(xs, row): out.append((y, shirt(x, y, side['gk'] if i == 0 else side['kit'], num, n, min(sc, .97 if m > 4 else 1.))))
    f = lambda n: f'file://{ROOT}/assets/fonts/{n}'
    return f'''<!doctype html><html dir="rtl"><meta charset="utf-8"><style>
@font-face{{font-family:Cairo;font-weight:900;src:url({f("cairo-arabic-900-normal.woff2")})}}@font-face{{font-family:CairoL;font-weight:900;src:url({f("cairo-latin-900-normal.woff2")})}}
*{{box-sizing:border-box;margin:0}}html{{width:1080px;height:1350px;overflow:hidden;background:#141416}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Cairo,CairoL;font-weight:900;color:#fff;background:radial-gradient(900px 520px at 80% 0,#b10d14,transparent 65%),linear-gradient(160deg,#0b0b0d,#1b1b1f 60%,#3a0709)}}
.logo{{position:absolute;left:30px;top:24px;width:225px}}.cr{{position:absolute;right:34px;top:26px;height:172px;filter:drop-shadow(0 6px 12px #000a)}}
.t{{position:absolute;right:232px;top:20px;font-size:64px;line-height:1.3;white-space:nowrap}}.o{{position:absolute;right:232px;top:106px;font-size:34px;color:#ffd21f;white-space:nowrap}}.i{{position:absolute;right:232px;top:158px;font-size:28px;color:#e8e8ea;white-space:nowrap}}
.f{{position:absolute;left:40px;top:196px;width:205px;text-align:center;font-family:CairoL;font-size:44px;line-height:1.35;background:#fff;color:#111;border-radius:14px;direction:ltr}}
.w{{position:absolute;left:0;top:394px;width:1600px;height:1600px;zoom:.675;direction:ltr}}.w>img{{position:absolute;inset:0}}
.s{{position:absolute;width:306px;height:328px;filter:drop-shadow(0 10px 10px #0009)}}.s>img{{position:absolute;inset:0}}.b{{position:absolute;inset:0;-webkit-mask:url(file://{ROOT}/assets/lineup/mask.webp);mask:url(file://{ROOT}/assets/lineup/mask.webp)}}
.sh{{position:absolute;inset:0;background:linear-gradient(90deg,#0004 20%,#fff2 38%,#fff0 52%,#0002 66%,#0005 80%),linear-gradient(180deg,#fff2,#0000 45%,#0003 80%)}}.st{{position:absolute;left:0;right:0;height:17px}}
.n{{position:absolute;left:0;right:0;top:118px;text-align:center;font-family:CairoL;font-size:104px;line-height:1.2;text-shadow:0 3px 5px #0006}}.nm{{position:absolute;left:20px;right:20px;top:257px;height:58px;display:flex;align-items:center;justify-content:center;direction:rtl;white-space:nowrap;padding-bottom:6px;text-shadow:0 2px 3px #000}}
</style><img class="logo" src="file://{ROOT}/assets/logo-clear.png"><div class="f">{side["formation"]}</div><img class="cr" src="{_crest(side["ar"])}"><div class="t">{html.escape(side["ar"])}</div><div class="o">{html.escape(title)}</div><div class="i">{html.escape(info)}</div>
<div class="w"><img src="file://{ROOT}/assets/lineup/pitch.webp">{"".join(h for _, h in sorted(out, key=lambda q: q[0]))}</div></html>'''


def pair(home, away, info):
    """[picture of the Egyptian giant / home first, the other team], ready for one post with two photos; None if anything fails"""
    t = lambda o: 'التشكيل الرسمي أمام ' + o['ar']
    order = [(away, home), (home, away)] if away['team'] in ('Al Ahly', 'Zamalek SC', 'Egypt') and home['team'] not in ('Al Ahly', 'Zamalek SC', 'Egypt') else [(home, away), (away, home)]
    r = [make(a, t(b), info) for a, b in order]
    return r if all(r) else None


def make(side, title, info, out=None):
    b = chrome_bin()
    if not b: return None
    d = tempfile.mkdtemp(prefix='luteam'); src = d + '/l.html'; out = out or d + '/l.png'
    open(src, 'w', encoding='utf-8').write(page(side, title, info))
    seen = []
    for _ in range(5):   # Chrome now and then leaves a white block: the picture counts only when two renders are byte for byte the same
        t = f'{d}/{len(seen)}.png'
        subprocess.run([b, '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--force-device-scale-factor=1',
                        '--virtual-time-budget=6000', '--run-all-compositor-stages-before-draw', '--window-size=1080,1350', '--screenshot=' + t, 'file://' + src], timeout=60, capture_output=True)
        x = open(t, 'rb').read() if os.path.exists(t) else b''
        if len(x) > 50000 and x in seen:
            open(out, 'wb').write(x); return out
        seen.append(x)
    return None
