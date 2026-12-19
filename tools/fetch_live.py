"""Fetch today's matches and the Egyptian league table from API-Football.
Runs in GitHub Actions; the key comes from the repository secret API_FOOTBALL_KEY (never stored in the repo)."""
import json, os, urllib.request, datetime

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
d = get(f"fixtures?date={now:%Y-%m-%d}&timezone=Africa/Cairo")
out["errors"]["fixtures"] = d.get("errors")
out["fixtures"] = [{
    "id": f["fixture"]["id"], "time": f["fixture"]["date"][11:16], "status": f["fixture"]["status"]["short"],
    "elapsed": f["fixture"]["status"]["elapsed"], "league_id": f["league"]["id"], "league": f["league"]["name"],
    "country": f["league"]["country"], "round": f["league"].get("round"),
    "home": f["teams"]["home"]["name"], "away": f["teams"]["away"]["name"],
    "gh": f["goals"]["home"], "ga": f["goals"]["away"]} for f in d.get("response", [])]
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
t = get(f"standings?league=233&season={season}")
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
    out["egypt_table"] = prev.get("egypt_table", [])
    out["egypt_season"] = prev.get("egypt_season", season)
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
# New news stories -> Facebook page (banner photo + hook + link in the caption). Never stops the data update.
try:
    import post_news_fb
    print("facebook news:", post_news_fb.run(os.environ.get("FACEBOOK_PAGE_TOKEN", "").strip() or None))
except Exception as e:
    print("facebook news step failed:", e)
# New news stories -> OneSignal push (headline + link + banner), automatic, no browser needed.
try:
    import push_news
    print("news pushes:", push_news.run(os.environ.get("ONESIGNAL_API_KEY", "").strip() or None))
except Exception as e:
    print("news push step failed:", e)
# Write only when scores/status/table changed (at most every 5 minutes), or every 15 minutes, so a 5-minute schedule does not flood GitHub Pages with builds
def sig(o):
    return json.dumps([[(f["id"], f["status"], f["gh"], f["ga"]) for f in o.get("fixtures", [])],
                       [(r["team"], r["p"], r["pts"]) for r in o.get("egypt_table", [])], o.get("errors")], sort_keys=True)
try:
    age = (now - datetime.datetime.strptime(prev["updated"], "%Y-%m-%d %H:%M").replace(tzinfo=CAIRO)).total_seconds()
except Exception:
    age = 1e9
if prev and age < 900 and (sig(out) == sig(prev) or age < 300):
    print("no change, file kept")
else:
    json.dump(out, open("live/data.json", "w"), ensure_ascii=False)
print("fixtures", len(out["fixtures"]), "table rows", len(rows), "errors", out["errors"])
