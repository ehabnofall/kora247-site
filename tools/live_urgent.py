"""Two values for the live job: a mark that changes with every kick-off / goal / whistle of the Egyptian league, Ahly, Zamalek or Egypt, and the seconds to sleep."""
import hashlib, json
F = [f for f in json.load(open("live/data.json"))["fixtures"] if f.get("league_id") == 233 or {f["home"], f["away"]} & {"Al Ahly", "Zamalek SC", "Egypt"}]
on = any(f["status"] in ("1H", "HT", "2H", "ET", "BT", "P", "LIVE", "INT") for f in F)


def soon():
    """a kick-off is due: from 4 minutes before the hour on the ticket until the whistle is seen (BOBOS 28 Dec: the start alert came 4 minutes late)"""
    import datetime
    n = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=2)
    for f in F:
        try:
            h, m = map(int, f["time"].split(":"))
        except Exception:
            continue
        if f["status"] in ("NS", "TBD") and -4 <= n.hour * 60 + n.minute - h * 60 - m <= 20:
            return True
    return False


print(hashlib.md5(json.dumps([(f["id"], f["status"], f["gh"], f["ga"]) for f in F]).encode()).hexdigest()[:8], 12 if soon() else 25 if on else 120)
