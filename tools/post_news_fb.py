"""Post every NEW news story on the Facebook page as: banner photo + caption (hook headline + link). Facebook pays nothing for link shares, so the link goes in the caption of a photo post.
Runs inside the live job (tools/fetch_live.py). State: live/fbnews.json {"posted": [...], "seen": {id: unix_time}}.
First run seeds every story that already exists as posted, so only stories published afterwards are posted. A story waits ~4 minutes after it appears (GitHub Pages deploy) before it is posted."""
import json, os, re, time, uuid, urllib.request, html

STATE = "live/fbnews.json"
PAGE = "1467601473107029"
WAIT = 240      # seconds between first seen and posting (site deploy)
MAX_PER_RUN = 4


def _state(path=STATE):
    try:
        return json.load(open(path, encoding="utf-8"))
    except Exception:
        return None


def story_info(sid):
    p = open("news/%s.html" % sid, encoding="utf-8").read()
    t = re.search(r'<meta property="og:title" content="([^"]*)"', p)
    i = re.search(r'<meta property="og:image" content="https://kora247\.online/([^"]*)"', p)
    title = html.unescape(t.group(1)) if t else None
    if title:
        title = re.sub(r"\s*\|\s*Kora247\s*$", "", title)
    return title, (i.group(1) if i else None)


def fb_photo(token, caption, image_path, page=PAGE):
    bd = uuid.uuid4().hex
    parts = []
    for k, v in (("caption", caption), ("access_token", token)):
        parts.append(("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n" % (bd, k, v)).encode())
    parts.append(("--%s\r\nContent-Disposition: form-data; name=\"source\"; filename=\"news.jpg\"\r\nContent-Type: image/jpeg\r\n\r\n" % bd).encode())
    parts.append(open(image_path, "rb").read())
    parts.append(("\r\n--%s--\r\n" % bd).encode())
    req = urllib.request.Request("https://graph.facebook.com/v21.0/%s/photos" % page, data=b"".join(parts), method="POST",
                                 headers={"Content-Type": "multipart/form-data; boundary=" + bd})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.status


def run(token, post=None, now=None, state=STATE, page=PAGE, extra_wait=0):
    """state/page: a second page keeps its own state file so it never misses or repeats a story."""
    if post is None:
        post = lambda tk, cap, img: fb_photo(tk, cap, img, page)
    STATE_ = state
    now = now or time.time()
    ids = json.load(open("news.json", encoding="utf-8"))["ids"]
    st = _state(STATE_)
    if st is None:                       # first run: everything that exists is considered already posted
        json.dump({"posted": ids, "seen": {}}, open(STATE_, "w", encoding="utf-8"), ensure_ascii=False)
        return []
    posted, seen, sent, changed = set(st.get("posted", [])), st.get("seen", {}), [], False
    new = [i for i in ids if i not in posted and not i.startswith(("m-", "official-lineup-"))]
    for sid in new:
        if sid not in seen:
            seen[sid] = now; changed = True
    many = len(new) > MAX_PER_RUN; last = st.get("last", 0)      # after a break of the job (29 Dec 2026) many wait: one every 5 minutes, never a flood
    if many and now - last < 300: token = None
    for sid in reversed(new):            # oldest first, so the newest ends on top of the page
        if len(sent) >= (1 if many else MAX_PER_RUN) or now - seen[sid] < WAIT + extra_wait or not token:
            continue
        try:
            title, img = story_info(sid)
            if not title or not img or not os.path.exists(img):
                raise ValueError("missing title or image")
            post(token, "%s\n\nالتفاصيل كاملة 👇\nhttps://kora247.online/news/%s.html" % (title, sid), img)
            posted.add(sid); sent.append(sid); changed = True; last = now
        except Exception as e:
            print("facebook news post failed", sid, e)
            seen[sid] = now + 600        # retry in ~14 minutes
            changed = True
    if changed:
        json.dump({"posted": sorted(posted, key=ids.index) if all(p in ids for p in posted) else sorted(posted), "seen": {k: v for k, v in seen.items() if k not in posted}, "last": int(last)},
                  open(STATE_, "w", encoding="utf-8"), ensure_ascii=False)
    return sent
