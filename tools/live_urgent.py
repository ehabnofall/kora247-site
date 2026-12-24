"""Two values for the live job: a mark that changes with every kick-off / goal / whistle of the Egyptian league, Ahly, Zamalek or Egypt, and the seconds to sleep."""
import hashlib, json
F = [f for f in json.load(open("live/data.json"))["fixtures"] if f.get("league_id") == 233 or {f["home"], f["away"]} & {"Al Ahly", "Zamalek SC", "Egypt"}]
on = any(f["status"] in ("1H", "HT", "2H", "ET", "BT", "P", "LIVE", "INT") for f in F)
print(hashlib.md5(json.dumps([(f["id"], f["status"], f["gh"], f["ga"]) for f in F]).encode()).hexdigest()[:8], 50 if on else 120)
