import json, os, urllib.request
KEY=os.environ["API_FOOTBALL_KEY"].strip()
def get(p):
    r=urllib.request.Request("https://v3.football.api-sports.io/"+p,headers={"x-apisports-key":KEY})
    return json.load(urllib.request.urlopen(r,timeout=30))["response"]
for q in ("Raja Casablanca",):
    for t in get("teams?search=Raja"):
        print("TEAM",t["team"]["id"],t["team"]["name"],t["team"]["country"])
fx=get("fixtures?date=2026-12-20&timezone=Africa/Cairo")
for f in fx:
    if "Ahly" in f["teams"]["home"]["name"] or "Ahly" in f["teams"]["away"]["name"]:
        print("FIX",f["fixture"]["id"],f["teams"]["home"]["name"],f["teams"]["home"]["id"],f["teams"]["away"]["name"],f["teams"]["away"]["id"],f["fixture"]["date"])
        for side in ("home","away"):
            tid=f["teams"][side]["id"]
            sq=get(f"players/squads?team={tid}")
            for s in sq: print("SQUAD",s["team"]["name"],json.dumps([[p["name"],p["number"],p["position"]] for p in s["players"]],ensure_ascii=False))
