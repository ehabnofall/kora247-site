"""The minute of extra time. API-Football starts its extra-time clock at the 90-minute whistle and does not wait for the break, so it ran 5 minutes ahead
(BOBOS 1 Jan 2027: «الأهلي بيلعب في الدقيقة 94 والشاشة كاتبة 99»). We count from the moment WE see the half begin. State: live/et.json {id: [half, start, last status]}."""
import json, time

P = "live/et.json"


def minute(i, st, el, now=None, path=P):
    now = now or time.time(); i = str(i)
    if st not in ("BT", "ET"): return el
    try: S = json.load(open(path))
    except Exception: S = {}
    s = S.get(i)
    if st == "BT":
        new = [s[0] if s else 0, 0, "BT"]
    elif not s: new = [2 if (el or 0) > 105 else 1, 0, "ET"]      # the beginning was not seen: the API's own minute stays
    else: new = s if s[2] == "ET" else [min(2, s[0] + 1), int(now), "ET"]
    # the API may not report the change of ends at all (1 Jan 2027: ET straight from 105 to 106): then it is right by now, take its minute
    if st == "ET" and new[0] == 1 and (el or 0) > 105 and now - new[1] >= 900: new = [2, 0, "ET"]
    if new != s:
        S[i] = new
        S = dict(list(S.items())[-20:])
        json.dump(S, open(path, "w"))
    if st == "BT" or not new[1]: return el
    base = 90 if new[0] == 1 else 105
    m = min(base + 15, base + 1 + int((now - new[1]) // 60))
    return min(el, m) if el and el > base else m
