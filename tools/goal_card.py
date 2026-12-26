"""Goal banner with the scorer's photo (1200x630 PNG). Photos: assets/players/<club>/<slug>.webp, map in assets/players/players.json
(cut from the sheets BOBOS supplied). make() returns None on any problem: the caller then uses the ordinary banner."""
import html, json, os, subprocess, tempfile
import banner as B

ROOT = B.ROOT
CLUB = {"Al Ahly": "ahly", "Zamalek SC": "zamalek", "Zamalek": "zamalek", "Pyramids FC": "pyramids", "Trabzonspor": "trabzonspor", "Tottenham": "tottenham"}
COLOR = {"ahly": "#c1121f", "zamalek": "#c8102e", "pyramids": "#2f74c0", "trabzonspor": "#8a1538", "tottenham": "#22305f"}


def find(team, pid=None, name=None):
    """(arabic name, photo path, bust) of the player in this club only, or None. Never guesses: the id decides, the two stars by surname."""
    try:
        m = json.load(open(os.path.join(ROOT, "assets", "players", "players.json"), encoding="utf-8"))[CLUB[team]]
    except Exception:
        return None
    for s, p in m.items():
        if (pid and p.get("id") == pid) or (p.get("en") and p["en"].lower() in (name or "").lower()):
            f = os.path.join(ROOT, "assets", "players", CLUB[team], s + ".webp")
            return (p["ar"], f, bool(p.get("bust"))) if os.path.exists(f) else None
    return None


def page(home, away, gh, ga, minute, scorer, team, photo=None, bust=False, detail=""):
    """home/away/team = Arabic names for the text; team = the club the goal counts for. detail: '' | 'Penalty' | 'Own Goal'."""
    f = lambda n: "file://%s/assets/fonts/%s" % (ROOT, n)
    logo = "file://%s/assets/logo-clear.png" % ROOT
    own = detail == "Own Goal"
    slug = next((v for k, v in CLUB.items() if photo and "/players/%s/" % v in photo), "")
    col = COLOR.get(slug, "#d90f0f")
    if photo and not own:
        pic = '<img class="%s" src="file://%s">' % ("bust" if bust else "face", photo)
    else:
        pic = B._crest(team).replace('class="cr"', 'class="big"')
        col = "#5a5f69" if own else "#d90f0f"
    label = "هدف عكسي" if own else "جووول!"
    note = "ركلة جزاء" if detail == "Penalty" else ""
    e = html.escape
    row = lambda n, g, hit: '<div class="r%s"><span class="c">%s</span><span class="n">%s</span><b>%s</b></div>' % (" hit" if hit else "", B._crest(n).replace('class="cr"', 'class="cr" style="filter:brightness(0) invert(1)"' if n == "توتنهام" else 'class="cr"'), e(n), g)
    return """<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>
@font-face{font-family:Cairo;font-weight:700;src:url(%s)}@font-face{font-family:Cairo;font-weight:900;src:url(%s)}@font-face{font-family:CairoL;font-weight:900;src:url(%s)}
*{box-sizing:border-box;margin:0}html,body{width:1200px;height:630px;overflow:hidden}
.card{position:relative;width:1200px;height:630px;overflow:hidden;font-family:Cairo,CairoL,sans-serif;color:#fff;background:radial-gradient(900px 500px at 85%% 10%%,rgba(217,15,15,.5),transparent 60%%),linear-gradient(135deg,#0b0b0d 0%%,#18181b 55%%,#2a0606 100%%)}
.stripe{position:absolute;left:-120px;bottom:-60px;width:700px;height:110px;background:#d90f0f;transform:rotate(-12deg);opacity:.9;box-shadow:0 0 40px rgba(255,30,30,.7)}
.mark{position:absolute;left:34%%;top:54%%;width:760px;transform:translate(-50%%,-50%%) rotate(-12deg);opacity:.08}
.logo{position:absolute;left:36px;top:26px;width:240px;filter:drop-shadow(0 6px 14px rgba(0,0,0,.6))}
.frame{position:absolute;right:60px;top:60px;width:400px;height:510px;border-radius:34px;overflow:hidden;border:6px solid #fff;background:radial-gradient(circle at 50%% 38%%,%s 0%%,#101014 115%%);box-shadow:0 14px 50px rgba(0,0,0,.65)}
.face{position:absolute;left:50%%;top:34px;height:385px;transform:translateX(-50%%);filter:drop-shadow(0 8px 18px rgba(0,0,0,.55))}
.bust{position:absolute;left:50%%;top:24px;height:470px;transform:translateX(-50%%);filter:drop-shadow(0 8px 18px rgba(0,0,0,.55))}
.big{position:absolute;left:50%%;top:75px;width:250px;height:250px;object-fit:contain;transform:translateX(-50%%);filter:drop-shadow(0 8px 18px rgba(0,0,0,.6))%s}
.plate{position:absolute;left:0;right:0;bottom:0;padding:10px 14px 14px;background:rgba(10,10,12,.93);border-top:5px solid %s;text-align:center;font-weight:900;font-size:%dpx;line-height:1.35;white-space:nowrap}
.left{position:absolute;left:60px;top:150px;width:620px}
.tag{font-weight:900;font-size:84px;line-height:1.15;color:%s;text-shadow:0 4px 18px rgba(0,0,0,.7)}
.min{font-size:36px;font-weight:700;color:#eee;margin:2px 0 20px}
.r{display:flex;align-items:center;gap:22px;height:92px;padding:0 24px 0 28px;border-radius:18px;background:rgba(255,255,255,.07);margin-top:14px;font-weight:900;font-size:38px}
.r.hit{background:rgba(255,255,255,.17);border:3px solid rgba(255,255,255,.85)}
.r .c{width:70px;text-align:center}.cr{width:66px;height:66px;object-fit:contain;display:block;margin:auto}.r .n{flex:1}.r b{font-family:CairoL,Cairo;font-size:62px;line-height:1}
.wm{position:absolute;left:44px;bottom:20px;font-family:CairoL,Cairo;font-weight:900;font-size:28px;text-shadow:0 2px 6px #000}
</style></head><body><div class="card"><img class="mark" src="%s"><div class="stripe"></div><img class="logo" src="%s">
<div class="frame">%s<div class="plate">%s</div></div>
<div class="left"><div class="tag">%s</div><div class="min">%s</div>%s%s</div><div class="wm">kora247.online</div></div></body></html>""" % (
        f("cairo-arabic-700-normal.woff2"), f("cairo-arabic-900-normal.woff2"), f("cairo-latin-900-normal.woff2"),
        col, " grayscale(.35)" if own else "", col, 42 if len(scorer or team) < 15 else 34 if len(scorer or team) < 21 else 28,
        "#cfd3da" if own else "#fff", logo, logo, pic, e(scorer or team), label,
        " • ".join(x for x in ("الدقيقة %s" % minute if minute else "", note) if x), row(home, gh, team == home), row(away, ga, team == away))


def make(*a, **k):
    b = B.chrome_bin()
    if not b:
        return None
    d = tempfile.mkdtemp(prefix="goal")
    src, out = os.path.join(d, "b.html"), os.path.join(d, "b.png")
    open(src, "w", encoding="utf-8").write(page(*a, **k))
    try:
        subprocess.run([b, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        "--force-device-scale-factor=1", "--virtual-time-budget=4000", "--window-size=1200,630", "--screenshot=" + out, "file://" + src],
                       timeout=60, capture_output=True)
    except Exception as ex:
        print("goal card failed:", ex)
        return None
    return out if os.path.exists(out) and os.path.getsize(out) > 5000 else None
