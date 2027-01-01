"""Match pages (BOBOS 27 Dec 2026): events + numbers of every match we cover, newest first.
live/matches/<fixture id>.json = one match; live/matches/index.json = the list (date, teams, score). The site page is /match.html?id=<id>, the list /matches.html.
save(raw) is used by the live job (push_live.py) while a watched match is on; CLI: --ids 1,2 (back-fill)  --dates 2026-12-12 (only prints the day's matches)."""
import json, os, sys, time, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
DIR = os.path.join(ROOT, "live", "matches")
KEEP = {"Ball Possession": "pos", "expected_goals": "xg", "Total Shots": "sh", "Shots on Goal": "on", "Shots insidebox": "in", "Corner Kicks": "co", "Passes accurate": "pa",
        "Fouls": "fo", "Offsides": "of", "Goalkeeper Saves": "sv", "Yellow Cards": "yc", "Red Cards": "rc"}


def get(path):
    r = urllib.request.Request("https://v3.football.api-sports.io/" + path, headers={"x-apisports-key": os.environ["API_FOOTBALL_KEY"].strip()})
    with urllib.request.urlopen(r, timeout=40) as f:
        return json.load(f)


def pname(name):
    """Arabic name: Egyptian squads list, then names_world.py, else the Latin name as it is (never a guessed spelling)"""
    if not name:
        return ""
    import players_ar, names_world
    a = names_world.EGY.get(name) or players_ar.ar(name)
    if a != name:
        return a
    return names_world.ar(name) or name.strip()


def _num(v):
    if v is None:
        return None
    v = str(v).strip("% ")
    try:
        return float(v) if "." in v else int(v)
    except ValueError:
        return None


def _stats(rows, home, key="statistics"):
    """{key: [home, away]} ; a missing number of one team = 0 when the other one has it"""
    s = {}
    for t in rows or []:
        i = 0 if (t.get("team") or {}).get("name") == home else 1
        for x in t.get(key) or []:
            k = KEEP.get(x.get("type"))
            if k and _num(x.get("value")) is not None:
                s.setdefault(k, [0, 0])[i] = _num(x["value"])
    if "pos" in s and not 98 <= sum(s["pos"]) <= 102:
        s.pop("pos")
    if "xg" in s and not any(s["xg"]):
        s.pop("xg")
    return s


def compact(r, half=None):
    """r = one item of /fixtures?id= ; half = /fixtures/statistics?half=true response"""
    from push_live import ar, _kit
    h, a = r["teams"]["home"], r["teams"]["away"]
    fx = r["fixture"]
    ev = []
    for e in r.get("events") or []:
        t, d = e.get("type"), e.get("detail") or ""
        if t == "Goal" and "shootout" in (e.get("comments") or "").lower():
            continue
        k = ("miss" if d == "Missed Penalty" else "own" if d == "Own Goal" else "pen" if d == "Penalty" else "goal") if t == "Goal" else \
            ("red" if "Red" in d or "Second" in d else "yel") if t == "Card" else "sub" if t == "subst" else "var" if t == "Var" else None
        if not k:
            continue
        p, q = (e.get("player") or {}).get("name"), (e.get("assist") or {}).get("name")
        x = {"m": e["time"]["elapsed"], "x": e["time"].get("extra") or 0, "s": 0 if e["team"]["name"] == h["name"] else 1, "k": k, "p": pname(p) or "", "pe": p or ""}
        if q and k in ("goal", "sub"):
            x["q"], x["qe"] = pname(q) or "", q
        if k == "var":
            x["d"] = d
        ev.append(x)
    kits = [_kit(h["name"], None, False)["body"], _kit(a["name"], None, False)["body"]]
    form = [None, None]
    for t in r.get("lineups") or []:
        i = 0 if t["team"]["name"] == h["name"] else 1
        form[i] = t.get("formation")
        c = ((t["team"].get("colors") or {}).get("player") or {}).get("primary")
        if c:
            kits[i] = "#" + c.lstrip("#")
    try:
        m = json.load(open(os.path.join(ROOT, "tools", "lineup_manual.json"), encoding="utf-8")).get(str(fx["id"]), {}).get("kits") or {}
        kits = [m.get(h["name"], kits[0]), m.get(a["name"], kits[1])]
    except Exception:
        pass
    top = []
    for t in r.get("players") or []:
        i = 0 if t["team"]["name"] == h["name"] else 1
        for p in t["players"]:
            g = p["statistics"][0]["games"]
            if g.get("rating") and (g.get("minutes") or 0) >= 20:
                top.append([float(g["rating"]), i, pname(p["player"]["name"]) or p["player"]["name"], p["player"]["name"]])
    top.sort(key=lambda x: -x[0])
    best = [next(({"n": x[2], "ne": x[3], "r": round(x[0], 1)} for x in top if x[1] == i), None) for i in (0, 1)]
    sc = r.get("score") or {}
    try:
        import et_clock; el = et_clock.minute(fx["id"], fx["status"]["short"], fx["status"].get("elapsed"))
    except Exception: el = fx["status"].get("elapsed")
    o = {"id": fx["id"], "ts": fx["timestamp"], "st": fx["status"]["short"], "el": el, "lid": r["league"]["id"], "lg": r["league"]["name"], "ct": r["league"].get("country"), "rd": r["league"].get("round"),
         "h": h["name"], "a": a["name"], "ha": ar(h["name"]), "aa": ar(a["name"]), "hi": h["id"], "ai": a["id"], "gh": r["goals"]["home"], "ga": r["goals"]["away"],
         "ht": [(sc.get("halftime") or {}).get("home"), (sc.get("halftime") or {}).get("away")], "ph": [(sc.get("penalty") or {}).get("home"), (sc.get("penalty") or {}).get("away")],
         "ref": fx.get("referee"), "ven": (fx.get("venue") or {}).get("name"), "f": form, "kit": kits, "ev": ev, "s": _stats(r.get("statistics"), h["name"]), "best": best}
    if half:
        o["s1"], o["s2"] = _stats(half, h["name"], "statistics_1h"), _stats(half, h["name"], "statistics_2h")
    return o


def card(o, force=False):
    """live/matches/<id>.jpg: a new picture only when the score or the state changed, or when the match is over (keeps the repo small)"""
    j, m = os.path.join(DIR, "%s.jpg" % o["id"]), os.path.join(DIR, "index.json")
    try:
        old = next((x for x in json.load(open(m, encoding="utf-8")) if x["id"] == o["id"]), None)
    except Exception:
        old = None
    if force or not os.path.exists(j) or not old or (old["st"], old["gh"], old["ga"]) != (o["st"], o["gh"], o["ga"]) or o["st"] in ("FT", "AET", "PEN"):
        try:
            import match_card
            match_card.make(o)
        except Exception as e:
            print("match card failed", o["id"], e)


def share_page(o):
    """live/matches/<id>.html: the address people share (BOBOS 27 Dec 2026): title with the teams and the score for WhatsApp / Facebook, then straight on to the match page"""
    import html
    t = html.escape("%s %s-%s %s: أرقام المباراة" % (o["ha"], o["gh"] or 0, o["ga"] or 0, o["aa"]))
    d = "الأحداث والاستحواذ والتسديدات وكل أرقام المباراة على Kora247"
    u = "https://kora247.online/match.html?id=%s" % o["id"]
    img = "https://kora247.online/" + ("live/matches/%s.jpg?v=%s%s-%s" % (o["id"], o["st"], o["gh"], o["ga"]) if os.path.exists(os.path.join(DIR, "%s.jpg" % o["id"])) else "assets/og-share.jpg?v=3")
    open(os.path.join(DIR, "%s.html" % o["id"]), "w", encoding="utf-8").write(
        '<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
        '<title>%s</title><meta property="og:type" content="article"><meta property="og:site_name" content="Kora247"><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
        '<meta property="og:image" content="%s"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><script>location.replace("%s")</script></head>'
        '<body style="font-family:sans-serif;text-align:center;padding:40px"><a href="%s">%s</a></body></html>' % (t, t, d, img, u, u, t))


def store(o):
    os.makedirs(DIR, exist_ok=True)
    o["up"] = int(time.time())
    p = os.path.join(DIR, "%s.json" % o["id"])
    json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    card(o)
    share_page(o)
    ip = os.path.join(DIR, "index.json")
    try:
        ix = json.load(open(ip, encoding="utf-8"))
    except Exception:
        ix = []
    row = {k: o[k] for k in ("id", "ts", "st", "el", "lid", "lg", "ct", "h", "a", "ha", "aa", "gh", "ga", "ph", "up")}
    ix = [x for x in ix if x["id"] != o["id"]] + [row]
    ix.sort(key=lambda x: -x["ts"])
    json.dump(ix, open(ip, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))


COVER = {"Al Ahly", "Zamalek SC", "Zamalek", "Pyramids FC", "Egypt", "Trabzonspor", "Tottenham"}


def live(fixtures, getter):
    """called by the live job: every covered match that is on (at most one refresh in 90 s), once at the final whistle, once more 3 hours after kick-off (final ratings)"""
    try:
        ix = {x["id"]: x for x in json.load(open(os.path.join(DIR, "index.json"), encoding="utf-8"))}
    except Exception:
        ix = {}
    n = []
    for f in fixtures:
        if not (f.get("league_id") in (233, 714, 895) or {f["home"], f["away"]} & COVER or f["id"] in ix):
            try:
                if light(f, getter): n.append(f["id"])
            except Exception as e:
                print("world match failed", f["id"], repr(e))
            continue
        r, now = ix.get(f["id"]), time.time()
        on, end = f["status"] in ("1H", "HT", "2H", "ET", "BT", "P", "LIVE", "INT"), f["status"] in ("FT", "AET", "PEN")
        changed = r and (r["st"], r["gh"], r["ga"]) != (f["status"], f["gh"], f["ga"])
        if (on and (not r or changed or now - r.get("up", 0) > 90)) or (end and (not r or changed or (r.get("up", 0) < r["ts"] + 10800 < now))):
            try:
                fetch(f["id"], getter); n.append(f["id"])
            except Exception as e:
                print("match page failed", f["id"], repr(e))
    return n


def light(f, getter):
    """matches of the clubs people follow in the seven big leagues (app, 1 Jan 2027): only the numbers file, no picture, no list; on a goal, and every 10 minutes"""
    import push_app
    if f.get("league_id") not in push_app.WLEAGUES or not push_app.ours(f):
        return False
    p, now = os.path.join(DIR, "%s.json" % f["id"]), time.time()
    try:
        r = json.load(open(p, encoding="utf-8"))
    except Exception:
        r = None
    on, end = f["status"] in ("1H", "HT", "2H", "ET", "BT", "P", "LIVE", "INT"), f["status"] in ("FT", "AET", "PEN")
    changed = r and (r["st"], r["gh"], r["ga"]) != (f["status"], f["gh"], f["ga"])
    if not ((on and (not r or changed or now - r.get("up", 0) > 600)) or (end and (not r or changed))):
        return False
    x = (getter("fixtures?id=%s" % f["id"]).get("response") or [None])[0]
    if not x:
        return False
    o = compact(x, None); o["up"] = int(now); o["w"] = 1
    os.makedirs(DIR, exist_ok=True)
    json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    return True


def fetch(fid, getter=None):
    g = getter or get
    r = (g("fixtures?id=%s" % fid).get("response") or [None])[0]
    if not r:
        print("no fixture", fid); return None
    half = None
    try:
        half = g("fixtures/statistics?fixture=%s&half=true" % fid).get("response")
    except Exception as e:
        print("half stats failed", fid, e)
    o = compact(r, half); store(o); return o


def rename():
    """write the Arabic names again in every stored match (after adding names)"""
    import glob
    for p in glob.glob(os.path.join(DIR, "[0-9]*.json")):
        o = json.load(open(p, encoding="utf-8"))
        for e in o["ev"]:
            e["p"] = pname(e["pe"])
            if e.get("qe"):
                e["q"] = pname(e["qe"])
        for b in o["best"]:
            if b:
                b["n"] = pname(b["ne"])
        json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        card(o, True)
        share_page(o)


if __name__ == "__main__":
    if "rename" in sys.argv:
        rename(); sys.exit()
    a = dict(zip(sys.argv[1::2], sys.argv[2::2]))
    TOP = {233, 714, 895, 12, 20, 39, 140, 135, 78, 61, 307, 203, 2, 3, 848, 6, 1, 29, 10, 45, 48, 81, 143, 137, 66, 206, 504, 542, 15, 17}
    for d in filter(None, a.get("--dates", "").split(",")):
        for f in get("fixtures?date=%s&timezone=Africa/Cairo" % d).get("response", []):
            if f["league"]["id"] in TOP or f["league"]["country"] == "Egypt" or "Egypt" in (f["teams"]["home"]["name"], f["teams"]["away"]["name"]) or {f["teams"]["home"]["name"], f["teams"]["away"]["name"]} & {"Al Ahly", "Zamalek SC", "Trabzonspor", "Tottenham", "Pyramids FC", "Barcelona"}:
                print("DAY", json.dumps({"id": f["fixture"]["id"], "date": d, "time": f["fixture"]["date"][11:16], "status": f["fixture"]["status"]["short"], "league_id": f["league"]["id"], "league": f["league"]["name"], "home": f["teams"]["home"]["name"], "away": f["teams"]["away"]["name"], "gh": f["goals"]["home"], "ga": f["goals"]["away"]}))
    for i in filter(None, a.get("--ids", "").replace(" ", "").split(",")):
        try:
            o = fetch(i); print("MATCH", i, o and (o["h"], o["gh"], o["ga"], o["a"], o["st"], len(o["ev"]), sorted(o["s"])))
        except Exception as e:
            print("FAILED", i, repr(e))
        time.sleep(.4)
