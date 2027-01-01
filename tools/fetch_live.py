"""Fetch today's matches and the Egyptian league table from API-Football.
Runs in GitHub Actions; the key comes from the repository secret API_FOOTBALL_KEY (never stored in the repo)."""
import json, os, time, urllib.request, datetime

KEY = os.environ.get("API_FOOTBALL_KEY", "").strip()
BASE = "https://v3.football.api-sports.io/"
CAIRO = datetime.timezone(datetime.timedelta(hours=2))
now = datetime.datetime.now(CAIRO)

def get(path):
    req = urllib.request.Request(BASE + path, headers={"x-apisports-key": KEY})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

out = {"updated": now.strftime("%Y-%m-%d %H:%M"), "errors": {}}
# 1) all of today's matches worldwide (one call)
# while matches are on, the scores the function kora-live has just asked for are used (at most 20 s old): the calls are for the 5-second watcher
d, _kl = None, None
try:
    with urllib.request.urlopen(urllib.request.Request("https://jhgowslwawyoiqevhivz.supabase.co/functions/v1/kora-live", headers={"User-Agent": "kora247-live"}), timeout=8) as _r:
        _kl = json.load(_r)
    if not (_kl.get("source") == "api" and _kl.get("fixtures") and time.time() - (_kl.get("ts") or 0) / 1000 < 20 and str(_kl.get("updated"))[:10] == now.strftime("%Y-%m-%d")): _kl = None
except Exception as e:
    print("kora-live:", type(e).__name__); _kl = None
if not _kl: d = get(f"fixtures?date={now:%Y-%m-%d}&timezone=Africa/Cairo")
else: d = {"errors": [], "response": []}; print("scores from kora-live, calls left today:", _kl.get("left"))
out["errors"]["fixtures"] = d.get("errors")
out["fixtures"] = [{
    "id": f["fixture"]["id"], "time": f["fixture"]["date"][11:16], "status": f["fixture"]["status"]["short"],
    "elapsed": f["fixture"]["status"]["elapsed"], "league_id": f["league"]["id"], "league": f["league"]["name"],
    "country": f["league"]["country"], "round": f["league"].get("round"),
    "home": f["teams"]["home"]["name"], "away": f["teams"]["away"]["name"],
    "gh": f["goals"]["home"], "ga": f["goals"]["away"]} for f in d.get("response", [])]
if _kl: out["fixtures"] = [{k: f.get(k) for k in ("id", "time", "status", "elapsed", "league_id", "league", "country", "round", "home", "away", "gh", "ga")} for f in _kl["fixtures"]]
try:      # extra time: our own minute, the API's runs ahead by the length of the break
    import sys as _s0; _s0.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from et_clock import minute as _mn
    for f in out["fixtures"]: f["elapsed"] = _mn(f["id"], f["status"], f["elapsed"])
except Exception as e:
    print("extra time clock:", e)
# 1a) the app's alerts FIRST (BOBOS 1 Jan 2027: the goal came more than a minute late: they were sent after Facebook, the news and the tables)
try:
    if out["fixtures"]:
        import push_app as _pf
        print("app pushes (first):", _pf.push(out["fixtures"], get, os.environ.get("ONESIGNAL_API_KEY", "").strip() or None, now.strftime("%Y-%m-%d")))
except Exception as e:
    print("app pushes first failed:", e)
# 1b) Arabic name for every team (ar_names.py first, then automatic transliteration) so no Latin name ever shows
try:
    import sys as _sys; _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from ar_names import ALL as _AR, SUFFIX as _SUF
    from translit_ar import translit as _tr
    _names, _missing = {}, []
    _TOP = {233,714,895,12,20,2,3,39,48,45,143,137,81,66,140,135,78,61,307,203,6,1,29,10}  # leagues shown on the live page (live.py TOP)
    def _ar(x):
        if x in _AR: return _AR[x]
        for k, v in _SUF.items():
            if x.endswith(k) and x[:-len(k)] in _AR: return _AR[x[:-len(k)]] + v
        return None
    for f in out["fixtures"]:
        for t in (f["home"], f["away"]):
            if t in _names: continue
            a = _ar(t)
            if a is None:
                a = _tr(t)
                if f.get("league_id") in _TOP: _missing.append(t)
            _names[t] = a
    out["names"] = _names
    try: _old = json.load(open("live/missing_names.json"))
    except Exception: _old = []
    json.dump(sorted(set(_old) | set(_missing)), open("live/missing_names.json", "w"), ensure_ascii=False, indent=0)
except Exception as e:
    print("names failed:", e)
# 2) Egyptian Premier League table (league 233); try the current season
season = now.year if now.month >= 8 else now.year - 1
# every 10 minutes is enough: live_tables.py adds the running and just finished matches by itself
try: _pv = json.load(open("live/data.json"))
except Exception: _pv = {}
try: _ta = json.load(open("live/table_at.json"))["t"]
except Exception: _ta = 0
_tab = bool(_pv.get("egypt_raw")) and _pv.get("egypt_season") == season and time.time() - _ta < 600
t = {"errors": {"standings": "kept"}, "response": []} if _tab else get(f"standings?league=233&season={season}")
if not _tab and t.get("response"): json.dump({"t": int(time.time())}, open("live/table_at.json", "w"))
out["errors"]["standings"] = t.get("errors")
rows = []
for lg in t.get("response", []):
    for grp in lg["league"]["standings"]:
        for r in grp:
            a = r["all"]
            rows.append({"rank": r["rank"], "team": r["team"]["name"], "p": a["played"], "w": a["win"], "d": a["draw"],
                         "l": a["lose"], "gf": a["goals"]["for"], "ga": a["goals"]["against"], "gd": r["goalsDiff"], "pts": r["points"]})
out["egypt_table"] = rows
out["egypt_season"] = season
# Keep the last good data when the API answered with an error (rate limit etc.)
try:
    prev = json.load(open("live/data.json"))
except Exception:
    prev = {}
if not out["fixtures"] and out["errors"].get("fixtures"):
    out["fixtures"] = prev.get("fixtures", [])
if not rows and out["errors"].get("standings"):
    out["egypt_table"] = prev.get("egypt_raw") or prev.get("egypt_table", [])
    out["egypt_season"] = prev.get("egypt_season", season)
if _tab: out["errors"]["standings"] = []
# 2b) live tables: one more match played from the first whistle, green crest while playing, result added at the final whistle (live_tables.py)
out["egypt_raw"] = out["egypt_table"]
try:
    import sys as _s2; _s2.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import live_tables as _lt
    try: _big = {int(k): v["rows"] for k, v in json.load(open("live/tables.json"))["leagues"].items()}
    except Exception: _big = {}
    _k0 = _lt.load(); _kick = _lt.update(_k0, out["fixtures"], {**_big, 233: out["egypt_raw"]})
    if _kick != _k0: json.dump(_kick, open(_lt.FILE, "w"), ensure_ascii=False)
    out["kick"] = _kick
    out["egypt_table"] = _lt.apply(out["egypt_raw"], 233, _kick)
    out["tables_live"] = {str(l): _lt.apply(_big[l], l, _kick) for l in {v["l"] for v in _kick.values()} if l in _big}
except Exception as e:
    print("live tables failed:", type(e).__name__, e)
# 3) Al Ahly's next match, for the iPhone Lock Screen widget: {"next": {...}}. The match can be days away, so it is not in
#    "fixtures" (today only). Asked at most every 30 minutes, or once the stored kick-off has passed; the last good one is kept.
AHLY = next((r["team"]["id"] for lg in t.get("response", []) for grp in lg["league"]["standings"] for r in grp if r["team"]["name"] in ("Al Ahly", "Al Ahly SC", "Al Ahly Cairo")), 1577)
nxt = prev.get("next") or None
try:
    ts = int(now.timestamp())
    if not nxt or ts - nxt.get("checked", 0) >= 1800 or (ts >= nxt.get("ts", 0) and ts - nxt.get("checked", 0) >= 600):
        d = get(f"fixtures?team={AHLY}&next=1&timezone=Africa/Cairo")
        r = d.get("response") or []
        if not r:  # "next" is not in every API plan: the same by dates
            out["errors"]["next"] = d.get("errors")
            d = get(f"fixtures?team={AHLY}&season={season}&from={now:%Y-%m-%d}&to={now + datetime.timedelta(days=30):%Y-%m-%d}&timezone=Africa/Cairo")
            r = sorted((x for x in d.get("response") or [] if x["fixture"]["timestamp"] > ts), key=lambda x: x["fixture"]["timestamp"])
            if not r: out["errors"]["next_by_date"] = d.get("errors")
        if r:
            f = r[0]; home = f["teams"]["home"]["id"] == AHLY
            nxt = {"id": f["fixture"]["id"], "ts": f["fixture"]["timestamp"], "date": f["fixture"]["date"][:10], "time": f["fixture"]["date"][11:16],
                   "status": f["fixture"]["status"]["short"], "league": f["league"]["name"], "venue": {1649987: "Al Salam Stadium"}.get(f["fixture"]["id"]) or (f["fixture"].get("venue") or {}).get("name"),
                   "home": f["teams"]["home"]["name"], "away": f["teams"]["away"]["name"],
                   "opponent": f["teams"]["away" if home else "home"]["name"], "is_home": home, "checked": ts}
except Exception as e:
    print("next match failed:", type(e).__name__); out["errors"]["next"] = type(e).__name__
if nxt: out["next"] = nxt
# 3b) The Egyptian league's current round (league page + home sidebar): every match of the round with time, live score and state.
#     Asked every 30 minutes, or every 3 minutes while one of its matches is on; the last good one is kept.
rnd = prev.get("egypt_round") or None
try:
    ts = int(now.timestamp())
    live_now = any(f.get("league_id") == 233 and f.get("status") in ("1H", "2H", "HT", "ET", "BT", "P", "LIVE", "INT") for f in out["fixtures"])
    if not rnd or ts - rnd.get("checked", 0) >= (180 if live_now else 1800):
        d = get(f"fixtures?league=233&season={season}&from={now - datetime.timedelta(days=10):%Y-%m-%d}&to={now + datetime.timedelta(days=21):%Y-%m-%d}&timezone=Africa/Cairo")
        fx = [{"id": f["fixture"]["id"], "ts": f["fixture"]["timestamp"], "date": f["fixture"]["date"][:10], "time": f["fixture"]["date"][11:16],
               "status": f["fixture"]["status"]["short"], "elapsed": f["fixture"]["status"]["elapsed"], "round": f["league"].get("round") or "",
               "home": f["teams"]["home"]["name"], "away": f["teams"]["away"]["name"], "gh": f["goals"]["home"], "ga": f["goals"]["away"]}
              for f in d.get("response") or []]
        if fx:
            done = ("FT", "AET", "PEN", "CANC", "ABD", "AWD", "WO")
            # current round = the round of the earliest match not finished; when all are finished, the latest round
            todo = sorted((f for f in fx if f["status"] not in done), key=lambda f: f["ts"])
            cur = todo[0]["round"] if todo else max(fx, key=lambda f: f["ts"])["round"]
            rows = sorted((f for f in fx if f["round"] == cur), key=lambda f: (f["ts"], f["id"]))
            for f in rows:
                for t in (f["home"], f["away"]):
                    if t not in out.setdefault("names", {}):
                        a = _ar(t) if "_ar" in dir() else None
                        out["names"][t] = a or t
            num = "".join(ch for ch in cur if ch.isdigit())
            rnd = {"round": cur, "num": int(num) if num else None, "matches": rows, "checked": ts}
        else:
            out["errors"]["round"] = d.get("errors")
except Exception as e:
    print("round failed:", type(e).__name__); out["errors"]["round"] = type(e).__name__
if rnd: out["egypt_round"] = rnd
# when each match ended (first time we saw it over): the widget puts the last one to finish on top of the finished ones (BOBOS 28 Dec)
_over, _was = ("FT", "AET", "PEN"), {str(f["id"]): f["status"] for f in prev.get("fixtures", [])}
out["ended"] = {k: v for k, v in (prev.get("ended") or {}).items() if any(str(f["id"]) == k and f["status"] in _over for f in out["fixtures"])}
for f in out["fixtures"]:
    if f["status"] in _over and str(f["id"]) not in out["ended"] and _was.get(str(f["id"]), "FT") not in _over: out["ended"][str(f["id"])] = int(time.time())
out["widget"] = ["مباريات اليوم", "أول مباراة بعد"]      # the titles of the Android widget (BOBOS 28 Dec: no «تُلعب الآن», some matches are over)
try:      # short names for the widget and the lock screen (BOBOS 28 Dec); the app uses them from version 11 on
    from short_names import SHORT as _SH
    out["short"] = {t: _SH[a] for t, a in (out.get("names") or {}).items() if a in _SH}
except Exception as e:
    print("short names failed:", e)
# 4) Crest file (assets/clubs/<slug>.png) of each team in the big leagues today, for the iPhone widget. The map is the one of live.html.
try:      # which clubs of a match can be followed in the app: {match id: [home, away]}, "" = none (the widget and the lock screen read it, MatchesWidget.java)
    import push_app as _pa
    out["own"] = {str(f["id"]): _pa.sides(f) for f in out["fixtures"] if _pa.ours(f)}
except Exception as e:
    print("own:", e)

try:
    import re
    _cl = json.loads(re.search(r"var CL=(\{.*?\})", open("live.html", encoding="utf-8").read(), re.S).group(1))
    _slug = lambda t: _cl.get((out.get("names") or {}).get(t) or "")
    out["crests"] = {t: _slug(t) for f in out["fixtures"] if f.get("league_id") in _TOP for t in (f["home"], f["away"])
                     if _slug(t) and os.path.exists(f"assets/clubs/{_slug(t)}.png")}
except Exception as e:
    print("crests failed:", type(e).__name__)
# Goal / full-time pushes (Ahly, Zamalek, Egypt, Salah, Marmoush). Never lets a push error stop the data update.
try:
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import push_live
    pstate, sent = push_live.run(out["fixtures"], get, key=os.environ.get("ONESIGNAL_API_KEY", "").strip() or None,
                                 state=push_live.load_state(),
                                 fb_token=os.environ.get("FACEBOOK_PAGE_TOKEN", "").strip() or None)
    if pstate != push_live.load_state():
        json.dump(pstate, open(push_live.STATE, "w"), ensure_ascii=False)
    print("pushes:", sent)
except Exception as e:
    print("push step failed:", e)
# Match pages: events + numbers of every covered match (BOBOS 27 Dec 2026)
try:
    import match_data
    print("match pages:", match_data.live(out["fixtures"], get))
except Exception as e:
    print("match pages step failed:", e)
# New news stories -> Facebook page (banner photo + hook + link in the caption). Never stops the data update.
try:
    import post_news_fb
    print("facebook news:", post_news_fb.run(os.environ.get("FACEBOOK_PAGE_TOKEN", "").strip() or None))
    try:
        import fbpages
        for _i, (_pid, _tk) in enumerate(fbpages.extra()):   # each extra page a few minutes after the one before (fbpages.STAGGER)
            print("facebook news (extra page):", post_news_fb.run(_tk, state="live/fbnews-%s.json" % _pid, page=_pid, extra_wait=fbpages.delay(_i)))
        import push_live as _pl
        print("facebook queue (extra pages):", fbpages.run_queue({"goal": lambda tk, pid, p: _pl.fb_send(tk, p["text"], p["url"], p.get("image"), page=pid)}))
    except Exception as e:
        print("facebook news extra failed:", e)
except Exception as e:
    print("facebook news step failed:", e)
# New news stories -> OneSignal push (headline + link + banner), automatic, no browser needed.
try:
    import push_news
    print("news pushes:", push_news.run(os.environ.get("ONESIGNAL_API_KEY", "").strip() or None))
except Exception as e:
    print("news push step failed:", e)
# The phone app (28 Dec 2026): its matches file, line-ups and personal alerts. Never stops the data update.
try:
    import push_app
    print("app data:", push_app.data(get, season))
    try: print("world data:", push_app.world(get, season))
    except Exception as e: print("world data failed:", e)
    print("app pushes:", push_app.push(out["fixtures"], get, os.environ.get("ONESIGNAL_API_KEY", "").strip() or None, now.strftime("%Y-%m-%d")))
except Exception as e:
    print("app step failed:", e)
# Write only when scores/status/table changed (at most every 5 minutes), or every 15 minutes, so a 5-minute schedule does not flood GitHub Pages with builds
def sig(o):
    return json.dumps([[(f["id"], f["status"], f["gh"], f["ga"]) for f in o.get("fixtures", [])],
                       [(r["team"], r["p"], r["pts"], r.get("live")) for r in o.get("egypt_table", [])],
                       {k: [(r["team"], r["p"], r["pts"], r.get("live")) for r in v] for k, v in (o.get("tables_live") or {}).items()}, o.get("errors"), [(o.get("next") or {}).get(k) for k in ("id", "ts", "status")],
                       [(f["id"], f["status"], f["gh"], f["ga"], f["ts"]) for f in (o.get("egypt_round") or {}).get("matches", [])]], sort_keys=True)
try:
    age = (now - datetime.datetime.strptime(prev["updated"], "%Y-%m-%d %H:%M").replace(tzinfo=CAIRO)).total_seconds()
except Exception:
    age = 1e9
# a kick-off, goal or whistle in the Egyptian league or of Ahly/Zamalek/Egypt is written at once
def urgent(o):
    return [(f["id"], f["status"], f["gh"], f["ga"]) for f in o.get("fixtures", []) if f.get("league_id") == 233 or {f["home"], f["away"]} & {"Al Ahly", "Zamalek SC", "Egypt"}]
if prev and age < 900 and (sig(out) == sig(prev) or age < 300) and urgent(out) == urgent(prev):
    print("no change, file kept")
else:
    json.dump(out, open("live/data.json", "w"), ensure_ascii=False)
print("fixtures", len(out["fixtures"]), "table rows", len(rows), "errors", out["errors"])
