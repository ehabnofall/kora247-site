import json, os, urllib.request
KEY=os.environ["API_FOOTBALL_KEY"].strip()
def get(p):
    r=urllib.request.Request("https://v3.football.api-sports.io/"+p,headers={"x-apisports-key":KEY})
    return json.load(urllib.request.urlopen(r,timeout=30))
s=get("status")["response"]; print("PLAN",s.get("subscription"),"REQ",s.get("requests"))
for fid in ("1647694",):
    l=get(f"fixtures/lineups?fixture={fid}")
    print("LINEUPS",fid,len(l["response"]),[ (t["team"]["name"],t.get("formation"),len(t.get("startXI") or [])) for t in l["response"]])
    p=get(f"fixtures/players?fixture={fid}")
    for t in p["response"]:
        rs=[(x["player"]["name"],x["statistics"][0]["games"].get("rating")) for x in t["players"]]
        print("PLAYERS",t["team"]["name"],len(rs),sorted([r for r in rs if r[1]],key=lambda r:-float(r[1]))[:3])
    if not p["response"]: print("PLAYERS none", p.get("errors"))
