"""Sends one alert of every kind to the phones that use the app, marked «تجربة». Only while the app is BOBOS's alone: refuses when more than 3 phones chose clubs. Never prints ids or the key."""
import json, os, sys, time, urllib.request
import push_app as P
key = os.environ["ONESIGNAL_API_KEY"].strip()
ids = [s for s, _ in P.follows()]
print("phones:", len(ids))
if not 1 <= len(ids) <= 3:
    sys.exit("not sent: 1 to 3 phones only")
M = P.SITE + "/m/?a=1#match/1612327"
n = json.load(open(P.NEWS, encoding="utf-8")); n = next(r for r in n if "ahly" in r["c"])
V = "الأهلي %d - %d الاتحاد السكندري"
T = [("⏰ تجربة: باقي 30 دقيقة", "الأهلي × الاتحاد السكندري", M, "t1", None), ("📋 تجربة: التشكيل الرسمي", "الأهلي × الاتحاد السكندري", M, "t2", None), ("🟢 تجربة: بدأت المباراة", "الأهلي × الاتحاد السكندري", M, "t3", None),
     ("⚽ تجربة: هدف الأهلي!", V % (1, 0) + " • د23", M, "t4", None), ("🏁 تجربة: انتهت المباراة", V % (1, 0), M, "t5", None), ("Kora247", n["t"], P.SITE + "/news/%s.html" % n["i"], "t6", P.SITE + "/" + n["p"] if n.get("p") else None)]
out = []
def call(u, b=None):
    with urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(b).encode() if b else None, headers={"Content-Type": "application/json", "Authorization": "Key " + key}), timeout=30) as r:
        return json.load(r)
for t, x, u, top, im in T:
    b = {"app_id": P.APP_ID, "target_channel": "push", "include_subscription_ids": ids, "headings": {"en": t, "ar": t}, "contents": {"en": x, "ar": x}, "url": u, "web_push_topic": top}
    if im: b["chrome_web_image"] = im
    r = call("https://api.onesignal.com/notifications?c=push", b); out.append((t, r.get("id"))); print("sent", bool(r.get("id")), "errors" if r.get("errors") else "", flush=True); time.sleep(12)
time.sleep(15)
for t, i in out:
    if i:
        r = call("https://api.onesignal.com/notifications/%s?app_id=%s" % (i, P.APP_ID)); print({k: r.get(k) for k in ("successful", "failed", "errored", "remaining", "received")})
