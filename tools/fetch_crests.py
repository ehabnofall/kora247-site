"""One-off: fetch club/national-team crests from API-Football (our paid plan) for the names in tools/crest_requests.json.
Saves originals to tools/new_crests/<slug>.png and a report to tools/new_crests.json. Never overwrites an existing slug."""
import difflib, io, json, os, re, sys, urllib.parse, urllib.request
KEY = os.environ["API_FOOTBALL_KEY"].strip()
H = {"x-apisports-key": KEY, "User-Agent": "kora247"}
def get(path):
    r = urllib.request.urlopen(urllib.request.Request("https://v3.football.api-sports.io/" + path, headers=H), timeout=30)
    return json.load(r)
def norm(s): return re.sub(r"[^a-z0-9]", "", s.lower())
BAD = re.compile(r"(\bW\b|Women|U\d\d|\bII\b|\bB\b|Reserves|Youth)", re.I)
reqs = json.load(open("tools/crest_requests.json", encoding="utf-8"))
os.makedirs("tools/new_crests", exist_ok=True)
rep = {}
for r in reqs:
    slug = re.sub(r"[^a-z0-9]+", "-", r["q"].lower()).strip("-") + ("-nt" if r["national"] else "")
    try:
        d = get("teams?search=" + urllib.parse.quote(r["q"].replace("'", "").replace("/", " ").replace(".", "")))
    except Exception as e:
        rep[r["ar"]] = {"error": str(e)}; print("ERR", r["ar"], e); continue
    best, bs = None, 0
    for it in d.get("response", []):
        t, v = it["team"], it.get("venue") or {}
        if bool(t.get("national")) != r["national"] or BAD.search(t["name"]):
            continue
        sc = difflib.SequenceMatcher(None, norm(t["name"]), norm(r["q"])).ratio()
        if (t.get("country") or "").replace(" ", "-").lower() == r["country"].lower():
            sc += 0.5
        if sc > bs: best, bs = t, sc
    if not best or bs < 0.8:
        rep[r["ar"]] = {"error": "no good match", "q": r["q"], "candidates": [(i["team"]["name"], i["team"].get("country")) for i in d.get("response", [])[:5]]}
        print("MISS", r["ar"], rep[r["ar"]]); continue
    try:
        img = urllib.request.urlopen(urllib.request.Request(best["logo"], headers={"User-Agent": "kora247"}), timeout=30).read()
        open("tools/new_crests/%s.png" % slug, "wb").write(img)
        rep[r["ar"]] = {"slug": slug, "api_id": best["id"], "api_name": best["name"], "country": best.get("country"), "score": round(bs, 2), "bytes": len(img)}
        print("OK  ", r["ar"], "->", best["name"], best.get("country"), round(bs, 2))
    except Exception as e:
        rep[r["ar"]] = {"error": "logo " + str(e)}; print("ERR logo", r["ar"], e)
json.dump(rep, open("tools/new_crests.json", "w"), ensure_ascii=False, indent=1)
print("done", sum(1 for v in rep.values() if "slug" in v), "of", len(reqs))
