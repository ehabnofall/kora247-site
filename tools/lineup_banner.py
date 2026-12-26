"""Official line-up banner (1080x1350): both teams on one pitch, home at the bottom, away at the top."""
import html, os, subprocess, tempfile, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from banner import chrome_bin, CREST, ROOT
from players_ar import ar as par

W, H = 1080, 1350
PT, PB = 256, 1232          # pitch top / bottom
PL, PR = 40, 1040


def _crest(name):
    s = CREST.get(name)
    p = os.path.join(ROOT, "assets", "clubs", "%s.png" % s) if s else ""
    return "file://" + p if s and os.path.exists(p) else ""


def _short(n):
    a = par(n)
    if a != n:
        return a[2:] if len(a) > 3 and a[1] == " " else a   # drop a one-letter initial ("م أجبكبورنو")
    try:  # not in the squad lists: Arabic by transliteration of the surname (keeps the shirt label short)
        from translit_ar import translit
        words = [w for w in n.split() if len(w.rstrip(".")) > 1] or n.split()   # no initials ("M.")
        nn = " ".join(words)
        t = translit(words[-1] if len(nn) > 13 else nn)
        if t:
            return t
    except Exception:
        pass
    parts = n.split()
    return n if len(n) <= 13 or len(parts) < 2 else " ".join(parts[-2:]) if len(" ".join(parts[-2:])) <= 13 else parts[-1]


SHIRT = "M30 8 L19 12 L3 27 L14 43 L24 37 L24 95 L76 95 L76 37 L86 43 L97 27 L81 12 L70 8 Q62 19 50 19 Q38 19 30 8 Z"


def _shirt(num, c):
    """A team shirt (SVG) with the player's number. c = {body, trim, num, stripe?}."""
    stripe = ('<path d="M10 34 L90 34 L90 40 L10 40 Z M10 44 L90 44 L90 49 L10 49 Z" fill="%s" clip-path="url(#c)"/>' % c["stripe"]) if c.get("stripe") else ""
    return ('<svg class="sh" viewBox="0 0 100 100"><defs><clipPath id="c"><path d="%s"/></clipPath></defs>'
            '<path d="%s" fill="%s" stroke="rgba(0,0,0,.55)" stroke-width="2.5" stroke-linejoin="round"/>%s'
            '<path d="M30 8 Q38 19 50 19 Q62 19 70 8" fill="none" stroke="%s" stroke-width="5"/>'
            '<path d="M5 29 L15 41 M95 29 L85 41" stroke="%s" stroke-width="5"/>'
            '<text x="50" y="86" text-anchor="middle" font-family="CairoL" font-weight="900" font-size="33" fill="%s" '
            'stroke="rgba(0,0,0,.25)" stroke-width="1">%s</text></svg>') % (SHIRT, SHIRT, c["body"], stripe, c["trim"], c["trim"], c["num"], num)


def _side(team, home):
    """Dots for one team. API grid 'row:col': row 1 = goalkeeper, col 1 = the team's left."""
    xi = team["xi"]
    rows = {}
    for name, num, pos, grid in xi:
        r, c = (int(x) for x in grid.split(":"))
        rows.setdefault(r, []).append((c, name, num))
    nr = max(rows)
    mid = (PT + PB) / 2
    out = []
    for r, ps in rows.items():
        # goalkeeper near own goal line, last row near the halfway line
        frac = (0.125 if home else 0.085) + (0.72 if home else 0.74) * (r - 1) / max(nr - 1, 1)
        y = PB - frac * (PB - mid) if home else PT + frac * (PB - mid) - 0  # away mirrored
        if not home:
            y = PT + frac * (mid - PT)
        ps.sort()
        n = len(ps)
        for i, (c, name, num) in enumerate(ps):
            fx = (i + 1) / (n + 1)
            x = PL + fx * (PR - PL) if home else PR - fx * (PR - PL)
            gk = r == 1
            col = team.get("gk" if gk else "kit") or ({"body": "#222", "trim": "#fff", "num": "#fff"} if gk else {"body": "#d90f0f", "trim": "#fff", "num": "#fff"})
            out.append('<div class="p" style="left:%dpx;top:%dpx">%s<div class="pn">%s</div></div>'
                       % (x, y, _shirt(num, col), html.escape(_short(name))))
    return "".join(out)


def page(spec):
    h, a = spec["home"], spec["away"]
    f = lambda n: "file://%s/assets/fonts/%s" % (ROOT, n)
    logo = "file://%s/assets/logo-clear.png" % ROOT
    return """<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>
@font-face{font-family:Cairo;font-weight:700;src:url(%(f7)s)}@font-face{font-family:Cairo;font-weight:900;src:url(%(f9)s)}
@font-face{font-family:CairoL;font-weight:900;src:url(%(fl)s)}
*{box-sizing:border-box;margin:0}html,body{width:%(W)dpx;height:%(H)dpx;overflow:hidden}
.card{position:relative;width:%(W)dpx;height:%(H)dpx;overflow:hidden;font-family:Cairo,CairoL,sans-serif;color:#fff;
background:radial-gradient(800px 420px at 85%% 0%%,rgba(217,15,15,.55),transparent 60%%),linear-gradient(160deg,#0b0b0d,#18181b 60%%,#2a0606)}
.logo{position:absolute;left:34px;top:26px;width:220px;filter:drop-shadow(0 6px 14px rgba(0,0,0,.6))}
.tag{position:absolute;right:40px;top:30px;font-weight:900;font-size:42px;border:solid transparent;border-image:url(%(btn)s) 0 76 fill/0 1.05em/0 stretch;border-width:0 1.05em;padding:.3em .45em;line-height:1.4;text-shadow:0 2px 3px rgba(0,0,0,.45);white-space:nowrap}
.info{position:absolute;right:40px;top:120px;font-size:30px;font-weight:700;color:#ddd}
.pitch{position:absolute;left:%(PL)dpx;top:%(PT)dpx;width:%(PW)dpx;height:%(PH)dpx;border-radius:18px;overflow:hidden;
background:repeating-linear-gradient(0deg,#1d7a3a 0 68px,#1a6f35 68px 136px);box-shadow:0 10px 40px rgba(0,0,0,.6);border:4px solid rgba(255,255,255,.55)}
.pitch i{position:absolute;border:3px solid rgba(255,255,255,.5)}
.half{left:0;right:0;top:50%%;height:0;border-width:3px 0 0 0!important}
.circ{left:50%%;top:50%%;width:200px;height:200px;border-radius:50%%;transform:translate(-50%%,-50%%)}
.boxt{left:50%%;top:-3px;width:440px;height:150px;transform:translateX(-50%%)}.boxb{left:50%%;bottom:-3px;width:440px;height:150px;transform:translateX(-50%%)}
.p{position:absolute;transform:translate(-50%%,-33px);width:180px;text-align:center}.sh{display:block;margin:0 auto;width:66px;height:66px;filter:drop-shadow(0 4px 6px rgba(0,0,0,.55))}
.dot{margin:0 auto;width:58px;height:58px;border-radius:50%%;display:flex;align-items:center;justify-content:center;font-family:CairoL,Cairo;font-weight:900;font-size:27px;border:3px solid #fff;box-shadow:0 4px 12px rgba(0,0,0,.5)}
.h .dot{background:%(hc)s;color:%(htc)s}.a .dot{background:%(ac)s;color:%(atc)s}
.pn{margin-top:0;font-size:23px;font-weight:900;line-height:1.15;text-shadow:0 2px 4px #000,0 0 8px #000;white-space:nowrap}
.tb{position:absolute;left:%(PL)dpx;right:%(PL)dpx;display:flex;align-items:center;gap:14px;direction:rtl;padding:0 22px}
.tb img{width:60px;height:60px;object-fit:contain}.tb b{font-size:34px;font-weight:900}.tb span{margin-right:auto;font-family:CairoL,Cairo;font-weight:900;font-size:32px;background:rgba(0,0,0,.45);padding:2px 16px;border-radius:10px}
.wm{position:absolute;left:48px;top:118px;font-family:CairoL,Cairo;font-weight:900;font-size:26px;text-shadow:0 2px 6px #000}
</style></head><body><div class="card"><img class="logo" src="%(logo)s"><div class="tag">التشكيل الرسمي</div>
<div class="info">%(info)s</div>
<div class="tb" style="top:192px"><img src="%(acr)s"><b>%(an)s</b><span>%(af)s</span></div>
<div class="pitch"><i class="half"></i><i class="circ"></i><i class="boxt"></i><i class="boxb"></i></div>
%(adots)s%(hdots)s
<div class="tb" style="top:%(hbtop)dpx;z-index:2"><img src="%(hcr)s"><b>%(hn)s</b><span>%(hf)s</span></div>
<div class="wm">kora247.online</div></div></body></html>""" % dict(
        f7=f("cairo-arabic-700-normal.woff2"), f9=f("cairo-arabic-900-normal.woff2"), fl=f("cairo-latin-900-normal.woff2"),
        W=W, H=H, PL=PL, PT=PT, PW=PR - PL, PH=PB - PT, logo=logo, btn="file://%s/assets/btn/tag-long.png" % ROOT, info=html.escape(spec.get("info", "")),
        hc=h.get("color", "#d90f0f"), htc=h.get("text", "#fff"), ac=a.get("color", "#111"), atc=a.get("text", "#fff"),
        acr=_crest(a["ar"]), an=html.escape(a["ar"]), af=a["formation"], hcr=_crest(h["ar"]), hn=html.escape(h["ar"]), hf=h["formation"],
        hbtop=PB + 10, adots=_side(a, False), hdots=_side(h, True))


def make(spec, out=None):
    b = chrome_bin()
    if not b:
        return None
    d = tempfile.mkdtemp(prefix="lineup")
    src, out = os.path.join(d, "l.html"), out or os.path.join(d, "l.png")
    open(src, "w", encoding="utf-8").write(page(spec))
    subprocess.run([b, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--force-device-scale-factor=1", "--virtual-time-budget=4000", "--window-size=%d,%d" % (W, H),
                    "--screenshot=" + out, "file://" + src], timeout=60, capture_output=True)
    return out if os.path.exists(out) and os.path.getsize(out) > 5000 else None
