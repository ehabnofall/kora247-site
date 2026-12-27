"""Match-event banner (1200x630 PNG) for Facebook posts, rendered with headless Chrome.
Uses the site's Cairo font, logo and club crests from this repo. Returns None if Chrome is missing
or fails: the caller then posts the text alone."""
import html, json, os, shutil, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    CREST = json.load(open(os.path.join(ROOT, "tools", "crest_map.json"), encoding="utf-8"))
except Exception:
    CREST = {}

WHISTLE = '<img src="file://%s/tools/whistle.png" style="height:64px;vertical-align:-16px;margin-left:14px">' % ROOT
KINDS = {
    "ko": ("صافرة البداية", WHISTLE, "#1fb84a"),
    "ht": ("نهاية الشوط الأول", WHISTLE, "#e0a100"),
    "h2": ("بداية الشوط الثاني", WHISTLE, "#1fb84a"),
    "goal": ("جووول!", "⚽", "#d90f0f"),
    "ft": ("صافرة النهاية", WHISTLE, "#d90f0f"),
    "motm": ("الأعلى تقييمًا", "⭐", "#e0a100"),
}


def _crest(name):
    s = CREST.get(name)
    p = os.path.join(ROOT, "assets", "clubs", "%s.png" % s) if s else ""
    if s and os.path.exists(p):
        return '<img class="cr" src="file://%s">' % p
    return ""


def _btn(label, icon=""):
    """BOBOS's own red buttons (gold rim), the same as on the news cards: long, or short for a small word. Never a flat box."""
    short = len(label) + (3 if icon else 0) <= 8
    return "file://%s/assets/btn/tag-%s.png" % (ROOT, "short" if short else "long"), 92 if short else 76


def page(kind, home, away, gh, ga, minute=None, scorer=None, poss=None, shirts=("#e9ebf0", "#5a5f69")):
    label, icon, color = KINDS[kind]
    f = lambda n: "file://%s/assets/fonts/%s" % (ROOT, n)
    logo = "file://%s/assets/logo-clear.png" % ROOT
    sub = ""
    if kind in ("goal", "motm"):
        sub = html.escape(((scorer + " • ") if scorer else "") + ("الدقيقة %s" % minute if minute else "")).strip(" •")
    if poss:   # possession bar: the home team stands on the left, like its crest
        sub = ('<div>%s</div>' % sub if sub else "") + '<div class="ps"><div class="pl">%s</div><b>%d%%</b><i style="background:%s"><u style="width:%d%%;background:%s"></u></i><b>%d%%</b></div>' % ("استحواذ الشوط الأول" if kind == "h2" else "الاستحواذ", poss[0], shirts[1], poss[0], shirts[0], poss[1])
    score = "%s - %s" % (ga if False else gh if gh is not None else 0, ga if ga is not None else 0)
    # the score is kept LTR: home goals on the right team's side is handled by visual order below
    sc_h, sc_a = (gh if gh is not None else 0), (ga if ga is not None else 0)
    return """<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>
@font-face{font-family:Cairo;font-weight:700;src:url(%s)}
@font-face{font-family:Cairo;font-weight:900;src:url(%s)}
@font-face{font-family:CairoL;font-weight:900;src:url(%s)}
*{box-sizing:border-box;margin:0}html,body{width:1200px;height:630px;overflow:hidden}
.card{position:relative;width:1200px;height:630px;overflow:hidden;font-family:Cairo,CairoL,sans-serif;color:#fff;direction:rtl;
background:radial-gradient(900px 500px at 85%% 10%%,rgba(217,15,15,.5),transparent 60%%),linear-gradient(135deg,#0b0b0d 0%%,#18181b 55%%,#2a0606 100%%)}
.stripe{position:absolute;left:-120px;bottom:-60px;width:700px;height:110px;background:#d90f0f;transform:rotate(-12deg);opacity:.9;box-shadow:0 0 40px rgba(255,30,30,.7)}
.mark{position:absolute;left:50%%;top:52%%;width:800px;transform:translate(-50%%,-50%%) rotate(-12deg);opacity:.08}
.logo{position:absolute;left:36px;top:26px;width:240px;filter:drop-shadow(0 6px 14px rgba(0,0,0,.6))}
.tag{position:absolute;right:44px;top:34px;font-weight:900;font-size:42px;border:solid transparent;border-image:url(%s) 0 %d fill/0 1.05em/0 stretch;border-width:0 1.05em;padding:.3em .45em;line-height:1.4;text-shadow:0 2px 3px rgba(0,0,0,.45);white-space:nowrap}
.teams{position:absolute;left:60px;right:60px;top:170px;height:260px;display:flex;align-items:center;justify-content:space-between;direction:ltr}
.tm{width:400px;text-align:center}
.cr{width:150px;height:150px;object-fit:contain;filter:drop-shadow(0 6px 16px rgba(0,0,0,.6))}
.nm{margin-top:14px;font-size:44px;font-weight:900;line-height:1.2;direction:rtl}
.sc{font-family:CairoL,Cairo;font-weight:900;font-size:130px;line-height:1;direction:ltr;text-shadow:0 0 30px rgba(255,40,40,.65);white-space:nowrap}
.sub{position:absolute;left:60px;right:60px;top:460px;text-align:center;font-size:40px;font-weight:700;color:#eee}
.ps{position:relative;display:flex;align-items:center;justify-content:center;gap:20px;direction:ltr;margin-top:26px}.sub>div:first-child:not(.ps){line-height:1.2}.sub>div+.ps{margin-top:44px}.sub>div+.ps i{width:400px}
.ps b{font-family:CairoL,Cairo;font-weight:900;font-size:44px;line-height:1;width:120px;color:#fff}.ps b:first-of-type{text-align:right}.ps b:last-of-type{text-align:left}
.ps i{width:520px;height:26px;border-radius:13px;overflow:hidden;box-shadow:0 0 0 3px #fff}.ps u{display:block;height:100%%;border-right:4px solid #fff}
.ps .pl{position:absolute;left:0;right:0;top:-34px;text-align:center;font-size:26px;font-weight:700;line-height:1;color:#cfd3da;direction:rtl}
.wm{position:absolute;left:44px;bottom:24px;font-family:CairoL,Cairo;font-weight:900;font-size:28px;text-shadow:0 2px 6px #000}
</style></head><body><div class="card"><img class="mark" src="%s"><div class="stripe"></div><img class="logo" src="%s">
<div class="tag">%s %s</div>
<div class="teams"><div class="tm">%s<div class="nm">%s</div></div><div class="sc">%s</div><div class="tm">%s<div class="nm">%s</div></div></div>
<div class="sub">%s</div><div class="wm">kora247.online</div></div></body></html>""" % (
        f("cairo-arabic-700-normal.woff2"), f("cairo-arabic-900-normal.woff2"), f("cairo-latin-900-normal.woff2"),
        *_btn(label, icon), logo, logo, icon, label,
        _crest(home), html.escape(home), "%s - %s" % (sc_h, sc_a), _crest(away), html.escape(away), sub)


def chrome_bin():
    for c in (os.environ.get("CHROME_BIN"), "google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        if c and shutil.which(c):
            return shutil.which(c)
    return None


def make(kind, home, away, gh, ga, minute=None, scorer=None, poss=None, shirts=("#e9ebf0", "#5a5f69")):
    """Returns the path of a PNG, or None."""
    b = chrome_bin()
    if not b or kind not in KINDS:
        return None
    d = tempfile.mkdtemp(prefix="banner")
    src, out = os.path.join(d, "b.html"), os.path.join(d, "b.png")
    open(src, "w", encoding="utf-8").write(page(kind, home, away, gh, ga, minute, scorer, poss, shirts))
    try:
        subprocess.run([b, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--allow-file-access-from-files", "--force-device-scale-factor=1",
                        "--virtual-time-budget=4000", "--window-size=1200,630", "--screenshot=" + out,
                        "file://" + src], timeout=60, capture_output=True)
    except Exception as e:
        print("banner failed:", e)
        return None
    return out if os.path.exists(out) and os.path.getsize(out) > 5000 else None
