"""Between two full passes of the live job: look at the scores every 5 seconds (BOBOS 1 Jan 2027: a goal alert came more than a minute late) and send the app's
alerts AT ONCE, before anything else. python3 tools/live_fast.py <seconds>. Ends early when something happened, so the full pass follows at once.
The scores come from the function kora-live (one API call for everybody, it also guards the daily limit)."""
import json, os, sys, time, datetime, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
URL = "https://jhgowslwawyoiqevhivz.supabase.co/functions/v1/kora-live"
KEY = os.environ.get("API_FOOTBALL_KEY", "").strip()


def read():
    with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "kora247-live"}), timeout=8) as r:
        return json.load(r)


def get(path):
    with urllib.request.urlopen(urllib.request.Request("https://v3.football.api-sports.io/" + path, headers={"x-apisports-key": KEY}), timeout=20) as r:
        return json.load(r)


def mark(fx, ours):
    return {f["id"]: (f["status"], f["gh"], f["ga"]) for f in fx if ours(f)}


def run(secs, read=read, get=get, sleep=time.sleep, clock=time.time, pushes=None):
    import push_app
    push = pushes or push_app.push
    end, old = clock() + secs, None
    try: old = mark(json.load(open("live/fast.json")), push_app.ours)
    except Exception: pass
    while clock() < end:
        t = clock()
        try:
            d = read()
            if d.get("source") == "api":
                now = mark(d["fixtures"], push_app.ours)
                if old is not None and any(old.get(k) not in (None, v) for k, v in now.items()):
                    today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=2)).strftime("%Y-%m-%d")
                    print("fast:", [(k, old.get(k), v) for k, v in now.items() if old.get(k) not in (None, v)], push(d["fixtures"], get, os.environ.get("ONESIGNAL_API_KEY", "").strip() or None, today), flush=True)
                    json.dump([f for f in d["fixtures"] if push_app.ours(f)], open("live/fast.json", "w"), ensure_ascii=False)
                    return True
                if old is None: json.dump([f for f in d["fixtures"] if push_app.ours(f)], open("live/fast.json", "w"), ensure_ascii=False)
                old = now if old is None else {**old, **now}
        except Exception as e:
            print("fast:", type(e).__name__, e, flush=True)
        sleep(max(0, min(5 - (clock() - t), end - clock())))
    return False


if __name__ == "__main__":
    run(float(sys.argv[1]))
