"""Fetch standings of the big leagues from API-Football into live/tables.json (separate from the live-score job).
Key comes from the repository secret API_FOOTBALL_KEY (never stored in the repo)."""
import json, os, urllib.request, datetime
KEY = os.environ.get("API_FOOTBALL_KEY", "").strip()
BASE = "https://v3.football.api-sports.io/"
CAIRO = datetime.timezone(datetime.timedelta(hours=2))
now = datetime.datetime.now(CAIRO)
season = now.year if now.month >= 8 else now.year - 1
LEAGUES = [39, 140, 135, 78, 61, 307, 203]
def get(path):
    req = urllib.request.Request(BASE + path, headers={"x-apisports-key": KEY})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)
try:
    prev = json.load(open("live/tables.json"))
except Exception:
    prev = {"leagues": {}}
out = {"updated": now.strftime("%Y-%m-%d %H:%M"), "leagues": dict(prev.get("leagues", {}))}
for lid in LEAGUES:
    try:
        t = get(f"standings?league={lid}&season={season}")
        rows = []
        for lg in t.get("response", []):
            for grp in lg["league"]["standings"][:1]:
                for r in grp:
                    a = r["all"]
                    rows.append({"rank": r["rank"], "team": r["team"]["name"], "p": a["played"], "w": a["win"], "d": a["draw"], "l": a["lose"],
                                 "gf": a["goals"]["for"], "ga": a["goals"]["against"], "gd": r["goalsDiff"], "pts": r["points"]})
        if rows:
            out["leagues"][str(lid)] = {"rows": rows, "updated": now.strftime("%Y-%m-%d %H:%M")}
        else:
            print(lid, "no rows", t.get("errors"))
    except Exception as e:
        print(lid, "failed", e)
old = json.dumps(prev.get("leagues", {}), sort_keys=True)
if json.dumps(out["leagues"], sort_keys=True) != old:
    json.dump(out, open("live/tables.json", "w"), ensure_ascii=False)
    print("tables written", {k: len(v["rows"]) for k, v in out["leagues"].items()})
else:
    print("no change")
