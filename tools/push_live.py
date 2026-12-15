"""Match push notifications: kick-off, half-time, second-half start, goals and full time (OneSignal) for the live scores job.

Runs inside tools/fetch_live.py (GitHub Actions). Only for: Al Ahly, Zamalek, Egypt national team,
and goals by Salah / Marmoush. State lives in live/push.json (event keys only, nothing secret).
The OneSignal key comes from the repository secret ONESIGNAL_API_KEY (never stored in the repo).
"""
import json, os, re, urllib.request

APP_ID = "5d0fc148-c4e9-4061-ae34-ab470f7bdf69"
SITE = "https://kora247.online"
STATE = "live/push.json"
LIVE = {"1H", "HT", "2H", "ET", "BT", "P", "LIVE", "INT", "SUSP"}
DONE = {"FT", "AET", "PEN"}
WATCH_TEAMS = {"Al Ahly", "Zamalek SC", "Zamalek", "Egypt"}
PLAYER_RE = re.compile(r"\bM(ohamed|\.)?\s*Salah\b|\bMarmoush\b", re.I)
# teams whose matches we also read goal events for, only to catch Salah / Marmoush goals
PLAYER_TEAMS = {"Liverpool", "Manchester City", "Egypt"}

AR = {
    "Al Ahly": "الأهلي", "Zamalek SC": "الزمالك", "Zamalek": "الزمالك", "Egypt": "منتخب مصر",
    "Pyramids FC": "بيراميدز", "Al Masry": "المصري", "Ismaily SC": "الإسماعيلي", "Smouha SC": "سموحة",
    "Smouha": "سموحة", "Future FC": "مودرن سبورت", "Modern Sport FC": "مودرن سبورت", "Masr": "زد",
    "ZED FC": "زد", "Ceramica Cleopatra": "سيراميكا كليوباترا", "ENPPI": "إنبي", "Al Ittihad": "الاتحاد السكندري",
    "El Mokawloon": "المقاولون العرب", "National Bank of Egypt": "البنك الأهلي", "Ghazl El Mahalla": "غزل المحلة",
    "Wadi Degla": "وادي دجلة", "El Gouna FC": "الجونة", "Olympic El Qanah": "القناة",
    "Abu Qair Semad": "أبو قير للأسمدة", "Petrol Asyut": "بترول أسيوط", "Petrojet": "بتروجت",
    "Tala'ea El Gaish": "طلائع الجيش", "Liverpool": "ليفربول", "Manchester City": "مانشستر سيتي",
    "Fenerbahce": "فنربخشة", "Trabzonspor": "طرابزون سبور", "Real Madrid": "ريال مدريد", "Barcelona": "برشلونة",
}


try:
    from ar_names import ALL as _ALL
except Exception:
    _ALL = {}


def ar(name):
    return AR.get(name) or _ALL.get(name, name)


def load_state():
    try:
        return json.load(open(STATE))
    except Exception:
        return None


def send(key, text, url):
    body = json.dumps({
        "app_id": APP_ID, "target_channel": "push", "included_segments": ["Total Subscriptions"],
        "headings": {"en": "Kora247", "ar": "Kora247"}, "contents": {"en": text, "ar": text}, "url": url,
    }).encode()
    req = urllib.request.Request("https://api.onesignal.com/notifications?c=push", data=body, method="POST",
                                 headers={"Content-Type": "application/json", "Authorization": "Key " + key})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status


FB_PAGE_ID = "1467601473107029"  # Kora247.Online page (public id)


def fb_send(token, text, url):
    """Post a goal on the Kora247.Online Facebook page (Graph API, page token from the repo secret)."""
    import urllib.parse
    data = urllib.parse.urlencode({"message": text + "\n\nلحظة بلحظة 👇", "link": url, "access_token": token}).encode()
    req = urllib.request.Request("https://graph.facebook.com/v21.0/%s/feed" % FB_PAGE_ID, data=data, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status


def run(fixtures, get, post=send, key=None, state=None, fb_token=None, fb_post=fb_send):
    """fixtures: list from data.json. get(path)->json. Returns (new_state, list_of_messages_sent)."""
    first_run = state is None
    state = state or {"fx": {}, "done": []}
    fx, done = state.setdefault("fx", {}), set(state.setdefault("done", []))
    sent = []

    def push(text, to_fb=False):
        sent.append(text)
        if to_fb and fb_token:  # goals only go to Facebook
            try:
                fb_post(fb_token, text, SITE + "/live.html")
            except Exception as e:  # Facebook problems (expired token...) must never stop pushes or data
                print("facebook post failed:", e)
        if key:
            try:
                post(key, text, SITE + "/live.html")
            except Exception as e:  # a failed push must never stop the data update
                print("push failed:", e)

    def goals(f, cur, events, seeded, watched):
        home, away = f["home"], f["away"]
        seen = set(cur.get("ev", []))
        for e in events:
            if e.get("type") != "Goal" or e.get("detail") == "Missed Penalty":
                continue
            t = e.get("time", {})
            p = e.get("player") or {}
            k = "%s:%s:%s:%s" % (t.get("elapsed"), t.get("extra") or 0, p.get("id"), e.get("detail"))
            if k in seen:
                continue
            seen.add(k)
            if not seeded:  # goals that were already in the match when we first saw it
                continue
            star = bool(PLAYER_RE.search(p.get("name") or ""))
            if watched or star:
                extra = " (ركلة جزاء)" if e.get("detail") == "Penalty" else " (هدف عكسي)" if e.get("detail") == "Own Goal" else ""
                who = (" • " + p["name"]) if p.get("name") else ""
                push("⚽ جووول! %s %s-%s %s%s%s د%s" % (ar(home), f["gh"] or 0, f["ga"] or 0, ar(away), who, extra, t.get("elapsed")), True)
        cur["ev"] = sorted(seen)
        cur["seeded"] = True

    for f in fixtures:
        fid = str(f["id"])
        home, away = f["home"], f["away"]
        watched = home in WATCH_TEAMS or away in WATCH_TEAMS
        # 1) full time (first run only marks old finished matches as done, without notifying)
        if f["status"] in DONE:
            if fid not in done:
                done.add(fid)
                if watched and not first_run and fid in fx:  # a goal scored just before the final whistle
                    try:
                        goals(f, fx[fid], get("fixtures/events?fixture=%s" % fid).get("response", []), fx[fid].get("seeded", False), True)
                    except Exception as e:
                        print("final events failed for", fid, e)
                if watched and not first_run:
                    push("🏁 نهاية المباراة: %s %s-%s %s" % (ar(home), f["gh"] or 0, f["ga"] or 0, ar(away)))
            continue
        # 2) live matches that matter
        if f["status"] not in LIVE:
            continue
        if not (watched or home in PLAYER_TEAMS or away in PLAYER_TEAMS):
            continue
        st, el = f["status"], f.get("elapsed") or 0
        known = fid in fx
        cur = fx.setdefault(fid, {})
        fl = set(cur.get("fl", []))
        # 2a) kick-off / half-time / second-half start (only the 4 key moments + goals + full time)
        if watched:
            score = "%s %s-%s %s" % (ar(home), f["gh"] or 0, f["ga"] or 0, ar(away))
            if "ko" not in fl:
                fl.add("ko")
                if not first_run and st == "1H" and el <= 15:
                    push("🟢 انطلقت المباراة: %s × %s" % (ar(home), ar(away)))
            if st == "HT" and "ht" not in fl:
                fl.add("ht")
                if not first_run:
                    push("⏸️ نهاية الشوط الأول: " + score)
            if st in ("2H", "ET", "BT", "P") and "h2" not in fl:
                fl.add("h2")
                fl.add("ht")
                if not first_run and st == "2H" and el <= 55:
                    push("▶️ بدأ الشوط الثاني: " + score)
        else:
            fl.add("ko")
        cur["fl"] = sorted(fl)
        # 2b) goals
        try:
            events = get("fixtures/events?fixture=%s" % fid).get("response", [])
        except Exception as e:
            print("events failed for", fid, e)
            continue
        # A match seen for the first time early (kick-off just happened) has genuinely new goals;
        # one first seen late (job started mid-match) has old goals, which we only record.
        seeded = cur["seeded"] if "seeded" in cur else (not first_run and el <= 15)
        goals(f, cur, events, seeded, watched)

    # keep the state small
    for fid in list(fx)[:-60]:
        del fx[fid]
    state["done"] = sorted(done)[-200:]
    return state, sent
