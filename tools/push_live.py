"""Goal and full-time push notifications (OneSignal) for the live scores job.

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


def ar(name):
    return AR.get(name, name)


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


def run(fixtures, get, post=send, key=None, state=None):
    """fixtures: list from data.json. get(path)->json. Returns (new_state, list_of_messages_sent)."""
    first_run = state is None
    state = state or {"fx": {}, "done": []}
    fx, done = state.setdefault("fx", {}), set(state.setdefault("done", []))
    sent = []

    def push(text):
        sent.append(text)
        if key:
            try:
                post(key, text, SITE + "/live.html")
            except Exception as e:  # a failed push must never stop the data update
                print("push failed:", e)

    for f in fixtures:
        fid = str(f["id"])
        home, away = f["home"], f["away"]
        watched = home in WATCH_TEAMS or away in WATCH_TEAMS
        # 1) full time (first run only marks old finished matches as done, without notifying)
        if f["status"] in DONE:
            if fid not in done:
                done.add(fid)
                if watched and not first_run:
                    push("🏁 نهاية المباراة: %s %s-%s %s" % (ar(home), f["gh"] or 0, f["ga"] or 0, ar(away)))
            continue
        # 2) goals of live matches that matter
        if f["status"] not in LIVE:
            continue
        if not (watched or home in PLAYER_TEAMS or away in PLAYER_TEAMS):
            continue
        try:
            events = get("fixtures/events?fixture=%s" % fid).get("response", [])
        except Exception as e:
            print("events failed for", fid, e)
            continue
        seen = set(fx.get(fid, {}).get("ev", []))
        # A match seen for the first time early (kick-off just happened) has genuinely new goals;
        # one first seen late (job started mid-match) has old goals, which we only record.
        seeded = fx[fid]["seeded"] if fid in fx else (not first_run and (f.get("elapsed") or 0) <= 15)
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
                push("⚽ جووول! %s %s-%s %s%s%s د%s" % (ar(home), f["gh"] or 0, f["ga"] or 0, ar(away), who, extra, t.get("elapsed")))
        fx[fid] = {"ev": sorted(seen), "seeded": True}

    # keep the state small
    for fid in list(fx)[:-60]:
        del fx[fid]
    state["done"] = sorted(done)[-200:]
    return state, sent
