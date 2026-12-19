import json, os, urllib.request
KEY=os.environ["API_FOOTBALL_KEY"].strip()
r=urllib.request.Request("https://v3.football.api-sports.io/fixtures/lineups?fixture=1647694",headers={"x-apisports-key":KEY})
d=json.load(urllib.request.urlopen(r,timeout=30))["response"]
out=[{"team":t["team"]["name"],"formation":t["formation"],"coach":(t.get("coach") or {}).get("name"),
 "xi":[[p["player"]["name"],p["player"]["number"],p["player"]["pos"],p["player"]["grid"]] for p in t["startXI"]],
 "subs":[[p["player"]["name"],p["player"]["number"]] for p in t["substitutes"]]} for t in d]
print("LJSON"+json.dumps(out,ensure_ascii=False))
