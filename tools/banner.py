"""Match-event banner (1200x630 PNG) for Facebook posts, rendered with headless Chrome.
Uses the site's Cairo font, logo and club crests from this repo. Returns None if Chrome is missing
or fails: the caller then posts the text alone."""
import html, json, os, shutil, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    CREST = json.load(open(os.path.join(ROOT, "tools", "crest_map.json"), encoding="utf-8"))
except Exception:
    CREST = {}

WHISTLE = ('<svg viewBox="0 0 64 40" width="84" height="52" style="vertical-align:-10px;margin-left:14px">'
           '<circle cx="22" cy="22" r="16" fill="#fff"/><circle cx="22" cy="22" r="6" fill="rgba(0,0,0,.35)"/>'
           '<rect x="22" y="6" width="38" height="13" rx="4" fill="#fff"/><rect x="44" y="6" width="8" height="5" rx="1.5" fill="rgba(0,0,0,.35)"/>'
           '<circle cx="9" cy="9" r="5" fill="none" stroke="#fff" stroke-width="3"/></svg>')
KINDS = {
    "ko": ("صافرة البداية", WHISTLE, "#1fb84a"),
    "ht": ("نهاية الشوط الأول", WHISTLE, "#e0a100"),
    "h2": ("بداية الشوط الثاني", WHISTLE, "#1fb84a"),
    "goal": ("جووول!", "⚽", "#d90f0f"),
    "ft": ("صافرة النهاية", WHISTLE, "#d90f0f"),
}


def _crest(name):
    s = CREST.get(name)
    p = os.path.join(ROOT, "assets", "clubs", "%s.png" % s) if s else ""
    if s and os.path.exists(p):
        return '<img class="cr" src="file://%s">' % p
    return ""


def page(kind, home, away, gh, ga, minute=None, scorer=None):
    label, icon, color = KINDS[kind]
    f = lambda n: "file://%s/assets/fonts/%s" % (ROOT, n)
    logo = "file://%s/assets/logo-clear.png" % ROOT
    sub = ""
    if kind == "goal":
        sub = html.escape(((scorer + " • ") if scorer else "") + ("الدقيقة %s" % minute if minute else "")).strip(" •")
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
.tag{position:absolute;right:50px;top:40px;background:%s;border-bottom:4px solid rgba(0,0,0,.45);padding:8px 30px;border-radius:14px;font-weight:900;font-size:42px;text-shadow:0 2px 6px rgba(0,0,0,.5)}
.teams{position:absolute;left:60px;right:60px;top:170px;height:260px;display:flex;align-items:center;justify-content:space-between;direction:ltr}
.tm{width:400px;text-align:center}
.cr{width:150px;height:150px;object-fit:contain;filter:drop-shadow(0 6px 16px rgba(0,0,0,.6))}
.nm{margin-top:14px;font-size:44px;font-weight:900;line-height:1.2;direction:rtl}
.sc{font-family:CairoL,Cairo;font-weight:900;font-size:130px;line-height:1;direction:ltr;text-shadow:0 0 30px rgba(255,40,40,.65);white-space:nowrap}
.sub{position:absolute;left:60px;right:60px;top:460px;text-align:center;font-size:40px;font-weight:700;color:#eee}
.wm{position:absolute;left:44px;bottom:24px;font-family:CairoL,Cairo;font-weight:900;font-size:28px;text-shadow:0 2px 6px #000}
</style></head><body><div class="card"><img class="mark" src="%s"><div class="stripe"></div><img class="logo" src="%s">
<div class="tag">%s %s</div>
<div class="teams"><div class="tm">%s<div class="nm">%s</div></div><div class="sc">%s</div><div class="tm">%s<div class="nm">%s</div></div></div>
<div class="sub">%s</div><div class="wm">kora247.online</div></div></body></html>""" % (
        f("cairo-arabic-700-normal.woff2"), f("cairo-arabic-900-normal.woff2"), f("cairo-latin-900-normal.woff2"),
        color, logo, logo, icon, label,
        _crest(home), html.escape(home), "%s - %s" % (sc_h, sc_a), _crest(away), html.escape(away), sub)


def chrome_bin():
    for c in (os.environ.get("CHROME_BIN"), "google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        if c and shutil.which(c):
            return shutil.which(c)
    return None


def make(kind, home, away, gh, ga, minute=None, scorer=None):
    """Returns the path of a PNG, or None."""
    b = chrome_bin()
    if not b or kind not in KINDS:
        return None
    d = tempfile.mkdtemp(prefix="banner")
    src, out = os.path.join(d, "b.html"), os.path.join(d, "b.png")
    open(src, "w", encoding="utf-8").write(page(kind, home, away, gh, ga, minute, scorer))
    try:
        subprocess.run([b, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--allow-file-access-from-files", "--force-device-scale-factor=1",
                        "--virtual-time-budget=4000", "--window-size=1200,630", "--screenshot=" + out,
                        "file://" + src], timeout=60, capture_output=True)
    except Exception as e:
        print("banner failed:", e)
        return None
    return out if os.path.exists(out) and os.path.getsize(out) > 5000 else None
