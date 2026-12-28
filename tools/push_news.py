"""Send one OneSignal push per NEW news story (hook headline + link + banner). Runs inside the live job (tools/fetch_live.py).
State: live/pushnews.json {"posted": [...], "seen": {id: unix_time}}. First run marks every existing story as already pushed.
A story waits ~4 minutes (site deploy) before its push. At most 3 pushes per run; ids starting m- are ignored.
The OneSignal key comes from the repo secret ONESIGNAL_API_KEY."""
import json, os, time, urllib.request
import post_news_fb as F

STATE = "live/pushnews.json"
APP_ID = "5d0fc148-c4e9-4061-ae34-ab470f7bdf69"
WAIT = 240
MAX_PER_RUN = 3


def send(key, title, url, image):
    body = {"app_id": APP_ID, "target_channel": "push", "filters": [{"field": "tag", "key": "app", "relation": "not_exists"}],
            "headings": {"en": "Kora247", "ar": "Kora247"}, "contents": {"en": title, "ar": title}, "url": url}
    if image:
        body["big_picture"] = image
        body["chrome_web_image"] = image
    req = urllib.request.Request("https://api.onesignal.com/notifications?c=push", data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "Authorization": "Key " + key})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status


def run(key, post=send, now=None):
    now = now or time.time()
    ids = json.load(open("news.json", encoding="utf-8"))["ids"]
    try:
        st = json.load(open(STATE, encoding="utf-8"))
    except Exception:
        st = None
    if st is None:
        json.dump({"posted": ids, "seen": {}}, open(STATE, "w", encoding="utf-8"), ensure_ascii=False)
        return []
    posted, seen, sent, changed = set(st.get("posted", [])), st.get("seen", {}), [], False
    new = [i for i in ids if i not in posted and not i.startswith(("m-", "official-lineup-"))]
    for sid in new:
        if sid not in seen:
            seen[sid] = now; changed = True
    # newest story is first in news.json: push the 3 newest ones, mark older leftovers as done without pushing
    for sid in new[MAX_PER_RUN:]:
        if now - seen[sid] >= WAIT:
            posted.add(sid); changed = True
    for sid in reversed(new[:MAX_PER_RUN]):
        if now - seen[sid] < WAIT or not key:
            continue
        try:
            title, img = F.story_info(sid)
            if not title:
                raise ValueError("missing title")
            post(key, title, "https://kora247.online/news/%s.html" % sid, ("https://kora247.online/" + img) if img else None)
            posted.add(sid); sent.append(sid); changed = True
        except Exception as e:
            print("news push failed", sid, e)
            seen[sid] = now + 600
            changed = True
    if changed:
        json.dump({"posted": sorted(posted), "seen": {k: v for k, v in seen.items() if k not in posted}},
                  open(STATE, "w", encoding="utf-8"), ensure_ascii=False)
    return sent
