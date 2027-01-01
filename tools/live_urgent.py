"""Two values for the live job: a mark that changes with every kick-off / goal / whistle of the Egyptian league, Ahly, Zamalek or Egypt, and the seconds to sleep."""
import hashlib, json
F = [f for f in json.load(open("live/data.json"))["fixtures"] if f.get("league_id") == 233 or {f["home"], f["away"]} & {"Al Ahly", "Zamalek SC", "Egypt"}]
try:      # every match we cover (BOBOS 1 Jan 2027: all the clubs we cover, every 5 seconds)
    import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import push_app
    W = [f for f in json.load(open("live/data.json"))["fixtures"] if push_app.ours(f)]
except Exception: W = F
on = any(f["status"] in ("1H", "HT", "2H", "ET", "BT", "P", "LIVE", "INT") for f in F + W)


def soon():
    """a kick-off is due: from 4 minutes before the hour on the ticket until the whistle is seen (BOBOS 28 Dec: the start alert came 4 minutes late)"""
    import datetime
    n = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=2)
    for f in F + W:
        try:
            h, m = map(int, f["time"].split(":"))
        except Exception:
            continue
        if f["status"] in ("NS", "TBD") and -4 <= n.hour * 60 + n.minute - h * 60 - m <= 20:
            return True
    return False


print(hashlib.md5(json.dumps([(f["id"], f["status"], f["gh"], f["ga"]) for f in F]).encode()).hexdigest()[:8], 40 if soon() or on else 120)
