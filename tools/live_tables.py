"""Live league tables (BOBOS 24 Dec 2026): from the first whistle both teams show one more match played and are marked live (their crest pulses green);
if the match is abandoned / cancelled / postponed the extra match goes away by itself. After the final whistle the result is added at once
(points, goals, rank) until API-Football's own table has it. State: live/kick.json {fixture: {l, h, a, bh, ba, st, gh, ga, ts}} (bh/ba = matches played before kick-off)."""
import json, time
FILE = "live/kick.json"
ON = ("1H", "HT", "2H", "ET", "BT", "P", "LIVE", "INT", "SUSP")
PLAY = ("1H", "HT", "2H", "ET", "BT", "P", "LIVE", "INT")     # crest pulses
DONE = ("FT", "AET", "PEN")


def load():
    try: return json.load(open(FILE, encoding="utf-8"))
    except Exception: return {}


def update(kick, fixtures, tables, now=None):
    """tables = {league id: API rows}. Returns the new state."""
    now = now or time.time(); kick = {k: dict(v) for k, v in kick.items()}
    P = {l: {r["team"]: r["p"] for r in rows} for l, rows in tables.items()}
    for f in fixtures:
        l, k, st = f.get("league_id"), str(f["id"]), f.get("status")
        p = P.get(l)
        if not p or f["home"] not in p or f["away"] not in p: continue
        if st in ON and k not in kick:
            kick[k] = {"l": l, "h": f["home"], "a": f["away"], "bh": p[f["home"]], "ba": p[f["away"]], "ts": int(now)}
        if k in kick:
            if st in ON or st in DONE: kick[k].update(st=st, gh=f.get("gh") or 0, ga=f.get("ga") or 0)
            else: kick.pop(k)          # ABD, CANC, PST, back to NS ...: the match does not count
    for k, v in list(kick.items()):
        p = P.get(v["l"], {})
        if now - v["ts"] > 43200 or (v.get("st") in DONE and p.get(v["h"], 0) > v["bh"] and p.get(v["a"], 0) > v["ba"]): kick.pop(k)
    return kick


def apply(rows, lid, kick):
    """copy of the API rows with the live changes"""
    rows = [dict(r) for r in rows]; R = {r["team"]: r for r in rows}; moved = False
    for v in kick.values():
        if v["l"] != lid: continue
        for t, b, f, g in ((v["h"], v["bh"], v["gh"], v["ga"]), (v["a"], v["ba"], v["ga"], v["gh"])):
            r = R.get(t)
            if not r: continue
            if v["st"] in PLAY: r["live"] = 1
            if r["p"] > b: continue    # the API already counts it
            r["p"] += 1
            if v["st"] in DONE:
                moved = True; r["w"] += f > g; r["d"] += f == g; r["l"] += f < g
                r["gf"] += f; r["ga"] += g; r["gd"] += f - g; r["pts"] += 3 if f > g else 1 if f == g else 0
    if moved:
        rows.sort(key=lambda r: (-r["pts"], -r["gd"], -r["gf"], r["rank"]))
        for i, r in enumerate(rows, 1): r["rank"] = i
    return rows
