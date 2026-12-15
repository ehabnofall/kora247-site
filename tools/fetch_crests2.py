"""Second pass: several alternative searches per team, the API country must match. Merges into tools/new_crests.json."""
import difflib, json, os, re, urllib.parse, urllib.request
KEY = os.environ["API_FOOTBALL_KEY"].strip()
H = {"x-apisports-key": KEY, "User-Agent": "kora247"}
def get(path):
    return json.load(urllib.request.urlopen(urllib.request.Request("https://v3.football.api-sports.io/" + path, headers=H), timeout=30))
BAD = re.compile(r"(\bW\b|Women|U\d\d|\bII\b|\bB\b|Reserves|Youth)", re.I)
rep = json.load(open("tools/new_crests.json", encoding="utf-8"))
for r in json.load(open("tools/crest_requests2.json", encoding="utf-8")):
    found = None
    cands = []
    for q in r["alts"]:
        try:
            d = get("teams?search=" + urllib.parse.quote(q))
        except Exception as e:
            print("ERR", r["ar"], q, e); continue
        for it in d.get("response", []):
            t = it["team"]
            if t.get("national") or BAD.search(t["name"]) or any(x.lower() in t["name"].lower() for x in r.get("exclude", [])):
                continue
            cands.append((t["name"], t.get("country")))
            if (t.get("country") or "").replace(" ", "-").lower() == r["country"].lower():
                found = found or t
        if found:
            break
    if not found:
        rep[r["ar"]] = {"error": "no match", "candidates": cands[:8]}; print("MISS", r["ar"], cands[:8]); continue
    slug = re.sub(r"[^a-z0-9]+", "-", found["name"].lower().encode("ascii", "ignore").decode()).strip("-")
    img = urllib.request.urlopen(urllib.request.Request(found["logo"], headers={"User-Agent": "kora247"}), timeout=30).read()
    open("tools/new_crests/%s.png" % slug, "wb").write(img)
    rep[r["ar"]] = {"slug": slug, "api_id": found["id"], "api_name": found["name"], "country": found.get("country"), "score": 9, "bytes": len(img)}
    print("OK  ", r["ar"], "->", found["name"], found.get("country"))
json.dump(rep, open("tools/new_crests.json", "w"), ensure_ascii=False, indent=1)
