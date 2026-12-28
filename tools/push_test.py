"""Test push to ONE subscription (never to everybody): python3 tools/push_test.py <subscription id>. Prints the answer, never the key."""
import json, os, sys, time, urllib.request, urllib.error
from push_live import APP_ID
K = {"Content-Type": "application/json", "Authorization": "Key " + os.environ["ONESIGNAL_API_KEY"].strip()}
def call(url, body=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(body).encode() if body else None, headers=K), timeout=30) as r: return r.status, json.load(r)
    except urllib.error.HTTPError as e: return e.code, json.loads(e.read() or b"{}")
t = "تجربة الإشعارات ✅ لو وصلك ده يبقى الإشعارات اشتغلت"
s, j = call("https://api.onesignal.com/notifications?c=push", {"app_id": APP_ID, "target_channel": "push", "include_subscription_ids": [sys.argv[1]],
    "headings": {"en": "Kora247", "ar": "Kora247"}, "contents": {"en": t, "ar": t}, "url": "https://kora247.online/"})
print("send", s, {k: j.get(k) for k in ("id", "errors")})
if s != 200 or not j.get("id"): sys.exit(1)
for _ in range(4):
    time.sleep(12); s, r = call("https://api.onesignal.com/notifications/%s?app_id=%s" % (j["id"], APP_ID))
    print("status", s, {k: r.get(k) for k in ("successful", "failed", "errored", "remaining", "received")}, flush=True)
    if r.get("successful") or r.get("failed") or r.get("errored"): break
