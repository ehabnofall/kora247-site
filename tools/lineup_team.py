"""Line-up picture of ONE team (1080x1350) on BOBOS's own template (24 Dec 2026: his pitch, shirts and blue name plates).
side = push_live side dict {team, ar, formation, xi:[[name, number, pos, "row:col"]], kit, gk}; col 1 = LEFT side of the team."""
import html, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from banner import chrome_bin, ROOT
from lineup_banner import _crest, _short
SPREAD = {1: [0], 2: [-.36, .36], 3: [-.70, 0, .70], 4: [-.80, -.27, .27, .80], 5: [-.86, -.43, 0, .43, .86]}
YS = {2: [1070, 640], 3: [1078, 800, 515], 4: [1085, 880, 675, 470], 5: [1090, 935, 780, 625, 468]}   # middle of the name plate, defence first
PW = 206                    # plate width
half = lambda y: 334 + (y - 300) * .208      # half width of the pitch at height y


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
    st = ''.join(f'<i class="st" style="top:{t}%;background:{k["stripe"]}"></i>' for t in (27, 36)) if k.get('stripe') else ''
    n = label(name); fs = 31 if len(n) <= 8 else 28 if len(n) <= 10 else 25 if len(n) <= 12 else 22
    return (f'<div class="s" style="left:{x-PW/2:.0f}px;top:{y-179}px;transform:scale({sc});transform-origin:50% 179px"><div class="k"><div class="b" style="background-color:{k["body"]}">{st}<i class="sh"></i></div>'
            f'<img src="file://{ROOT}/assets/lineup/shirt.webp"><b class="n" style="color:{ink}">{num}</b></div><div class="pl"><b style="font-size:{fs}px">{html.escape(n)}</b></div></div>')


def page(side, title, info):
    rows = {}
    for n, num, _, g in side['xi']:
        r, c = map(int, g.split(':')); rows.setdefault(r, []).append((c, n, num))
    rr = sorted(rows); ys = YS.get(len(rr) - 1) or [1090 - i * 622 / (len(rr) - 2) for i in range(len(rr) - 1)]; out = []
    for i, r in enumerate(rr):
        row = sorted(rows[r]); y = 1284 if i == 0 else ys[i - 1]; m = len(row); sp = SPREAD.get(m) or [-.9 + 1.8 * j / (m - 1) for j in range(m)]
        sc = .84 if len(rr) > 5 else .97 if m > 4 else 1.; w = half(y); gap = min(b - a for a, b in zip(sp, sp[1:])) * w if m > 1 else 999
        w *= max(1, (PW * sc + 6) / gap)
        for q, (_, n, num) in zip(sp, row): out.append((y, shirt(540 + q * w, y, side['gk'] if i == 0 else side['kit'], num, n, sc)))
    f = lambda n: f'file://{ROOT}/assets/fonts/{n}'
    return f'''<!doctype html><html dir="rtl"><meta charset="utf-8"><style>
@font-face{{font-family:Cairo;font-weight:900;src:url({f("cairo-arabic-900-normal.woff2")})}}@font-face{{font-family:CairoL;font-weight:900;src:url({f("cairo-latin-900-normal.woff2")})}}
*{{box-sizing:border-box;margin:0}}html{{width:1080px;height:1350px;overflow:hidden;background:#141416}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Cairo,CairoL;font-weight:900;color:#fff;background:radial-gradient(900px 520px at 80% 0,#b10d14,transparent 65%),linear-gradient(160deg,#0b0b0d,#1b1b1f 60%,#3a0709)}}
.logo{{position:absolute;left:30px;top:24px;width:225px}}.cr{{position:absolute;right:34px;top:26px;height:172px;filter:drop-shadow(0 6px 12px #000a)}}
.t{{position:absolute;right:232px;top:20px;font-size:64px;line-height:1.3;white-space:nowrap}}.o{{position:absolute;right:232px;top:106px;font-size:34px;color:#ffd21f;white-space:nowrap}}.i{{position:absolute;right:232px;top:158px;font-size:28px;color:#e8e8ea;white-space:nowrap}}
.f{{position:absolute;left:40px;top:182px;width:205px;text-align:center;font-family:CairoL;font-size:44px;line-height:1.35;background:#fff;color:#111;border-radius:14px;direction:ltr}}
.w{{position:absolute;inset:0;direction:ltr}}.pitch{{position:absolute;left:0;top:292px;width:1080px}}
.s{{position:absolute;width:{PW}px;height:206px}}.k{{position:absolute;left:16px;top:0;width:174px;height:155px;filter:drop-shadow(0 8px 7px #0008)}}.k>img{{position:absolute;inset:0;width:100%;height:100%}}
.b{{position:absolute;inset:0;-webkit-mask:url(file://{ROOT}/assets/lineup/mask.webp) 0 0/100% 100%}}.sh{{position:absolute;inset:0;background:linear-gradient(90deg,#0004 18%,#fff2 38%,#fff0 52%,#0002 66%,#0005 82%),linear-gradient(180deg,#fff2,#0000 45%,#0003 90%)}}
.st{{position:absolute;left:0;right:0;height:6%}}.n{{position:absolute;left:0;right:0;top:56px;text-align:center;font-family:CairoL;font-size:68px;line-height:1.2;text-shadow:0 2px 4px #0006}}
.pl{{position:absolute;left:0;top:153px;width:{PW}px;height:51px;background:url(file://{ROOT}/assets/lineup/plate.webp) 0 0/100% 100%;filter:drop-shadow(0 4px 4px #0007);display:flex;align-items:center;justify-content:center;direction:rtl;white-space:nowrap}}.pl b{{padding-bottom:5px;line-height:1;text-shadow:0 2px 3px #000}}
</style><img class="logo" src="file://{ROOT}/assets/logo-clear.png"><div class="f">{side["formation"]}</div><img class="cr" src="{_crest(side["ar"])}"><div class="t">{html.escape(side["ar"])}</div><div class="o">{html.escape(title)}</div><div class="i">{html.escape(info)}</div>
<div class="w"><img class="pitch" src="file://{ROOT}/assets/lineup/pitch.webp">{"".join(h for _, h in sorted(out, key=lambda q: q[0]))}</div></html>'''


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
