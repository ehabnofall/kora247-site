"""The Kora247 phone app (28 Dec 2026). Runs inside the live job (tools/fetch_live.py), three things:
1) data():   live/app.json = every Egyptian club + its matches (last 12 days, next 45), asked once an hour.
2) lineups(): live/xi/<fixture id>.json = official line-ups of the clubs' matches, from 60 minutes before kick-off.
3) push():   alerts for APP users only, each one gets just the clubs and the kinds he chose (table kora_follow in Supabase through the
   function kora-follow; it answers only this repo's job). kinds: g goals, l line-up, b 30 minutes before, s start and end, n club news.
   App users carry the OneSignal tag app=1; the pushes to everybody (push_live.send, push_news.send) leave them out.
State: live/app_push.json (keys only, nothing secret). NEVER add predictions or anything like betting (BOBOS)."""
import json, os, re, time, urllib.request, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP, XI, STATE, NEWS = (os.path.join(ROOT, p) for p in ("live/app.json", "live/xi", "live/app_push.json", "m/news.json"))
FN = "https://jhgowslwawyoiqevhivz.supabase.co/functions/v1/kora-follow"
SITE = "https://kora247.online"
APP_ID = "5d0fc148-c4e9-4061-ae34-ab470f7bdf69"
ON = {"1H", "HT", "2H", "ET", "BT", "P", "LIVE", "INT", "SUSP"}
DONE = {"FT", "AET", "PEN"}
SLUG = {"Pyramids FC": "pyramids", "Al Ahly": "ahly", "Zamalek SC": "zamalek", "Al Ittihad": "ittihad", "Ceramica Cleopatra": "ceramica", "Future FC": "modern-sport", "Enppi": "enppi",
        "Masr": "zed", "AL Masry": "masry", "El Mokawloon": "mokawloon", "National Bank of Egypt": "nbe", "Smouha SC": "smouha", "Ghazl El Mehalla": "ghazl-mahalla", "Wadi Degla": "wadi-degla",
        "Olympic El Qanah": "canal", "El Geish": "talaea-elgaish", "Abu Qair Semad": "abuqir", "Petrojet": "montakhab-suez", "Asyut Petrol": "petrol-asyut", "El Gouna FC": "gouna", "Egypt": "egypt"}
SHORT = {"enppi": "إنبي", "ceramica": "سيراميكا", "egypt": "منتخب مصر"}
VENUE = {1649987: "Al Salam Stadium"}      # where the data service has the wrong ground
LEAGUES = {233, 714, 895, 12, 20, 6, 29, 1, 10}
# the clubs of the seven big leagues (tools/world_clubs.py), followed in all their competitions
try:
    from world_clubs import WORLD
except Exception as _e:
    print("world clubs:", _e); WORLD = {}
WLEAGUES = {39, 140, 135, 78, 61, 307, 203, 45, 48, 143, 137, 81, 66, 2, 3, 848, 206, 551, 504, 528, 531, 556, 547, 529, 526, 17}
WAPP = os.path.join(ROOT, "live/world.json")


def _load(p, d):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return d


def _save(p, o):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))


def name(en):
    from push_live import ar
    try:
        from ar_names import ALL
    except Exception:
        ALL = {}
    return SHORT.get(SLUG.get(en)) or ALL.get(en) or ar(en)


def card_names(h, a):
    try:
        from short_names import pair
        return pair(h, a)
    except Exception as e:
        print("short names:", e); return h, a


def crest(en):
    w = WORLD.get(en)
    s = SLUG.get(en) or (w and w[2 if len(w) > 2 else 0]) or (_load(APP, {}).get("crest") or {}).get(en) or (_load(WAPP, {}).get("crest") or {}).get(en) or ""
    return "flag-egypt" if s == "egypt" else s


NUM = ["صفر", "واحد", "اثنين", "ثلاثة", "أربعة", "خمسة", "ستة", "سبعة", "ثمانية", "تسعة", "عشرة"]
BRAND = "كورا توينتي فور سِفِن. "


def voice(kind, title, h, a, mid):
    """what the phone SAYS (Loud.java), in BOBOS's order (29 Dec): كورة توينتي فور سفن، هدف، الأهلي واحد الاتحاد صفر. mid is written away - home. Words can be changed here, no new app."""
    n = lambda x: NUM[int(x)] if int(x) < len(NUM) else x
    head = "هدف" if "هدف " in title and "أُلغي" not in title else "تم إلغاء الهدف" if "أُلغي الهدف" in title else re.sub(r"\d+", lambda m: "ثلاثين" if m[0] == "30" else m[0], re.sub(r"[^\u0600-\u06FF0-9 ]", "", title)).strip()
    if " - " not in mid or "بدأت" in title:
        return "%s%s. %s ضد %s." % (BRAND, head, h, a)
    x, y = mid.split(" - ")
    return "%s%s. %s %s، %s %s." % (BRAND, head, h, n(y), a, n(x))


# the app's own recorded voices (1 Jan 2027, Loud.java): a phrase = an id, «_200» = 200 ms of silence. A new club needs a recording for BOTH voices in m/v/<raneem|basel>/<id>.pcm
CLUB = set(SLUG.values())
SAYS = {"ASC Kara": "asc-kara", "Raja Casablanca": "raja", "Maghreb Fès": "fes", "Club Africain": "club-africain", "Al Hilal Omdurman": "hilal-sudan", "1º de Agosto": "primeiro", "Horoya": "horoya", "MC Alger": "mc-alger", "Young Africans": "young-africans"}


try:
    from say_world import SAY as _S
    WSAY = {WORLD[t][0]: i for t, i in _S.items() if t in WORLD}      # followed id -> recording of the name
except Exception as _e:
    print("world names:", _e); WSAY = {}


HEADS = (("نهاية الشوط الأول", "h1-end"), ("بداية الشوط الثاني", "h2"), ("كارت أحمر", "red"), ("ضربة جزاء ضائعة", "miss"), ("توقفت المباراة", "stop"), ("تأجلت المباراة", "post"), ("أُلغيت المباراة", "off"))


def clips(kind, title, home, away, mid):
    """the same words as voice(), as ids of the recordings. A club without a recording: only what happened is said"""
    try:
        from say_world import SAY
    except Exception:
        SAY = {}
    h, a = (SLUG.get(x) or SAYS.get(x) or SAY.get(x) for x in (home, away))
    new = next((v for w, v in HEADS if w in title), "")
    if new in ("h1-end", "h2"): new += "-2"
    if new and not os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "m", "v", "raneem", new + ".pcm")):
        return "brand"      # not recorded yet: the card says it
    head = "cancel" if "أُلغي" in title else "goal" if "هدف " in title else "lineup" if kind == "l" else "et-wait" if "انتظار" in title else "et1-end" if "نهاية الشوط الإضافي الأول" in title else "et2-end" if "نهاية الشوط الإضافي الثاني" in title else "et1" if "الإضافي الأول" in title else "et2" if "الإضافي الثاني" in title else "pens" if "بدء ركلات" in title else "start" if "بدأت" in title else "end" if "انتهت" in title else "soon"
    head = new or (head + "-2" if head in ("et-wait", "et1", "et1-end", "et2", "et2-end", "pens") else head)      # -2 = رنيم in her own voice (phones keep the first files)
    if kind == "b" and int((re.findall(r"\d+", title) or [0])[0]) >= 26:
        head = "half"
    q = "brand _180 " + head
    if not h or not a:
        return q
    if head in ("lineup", "start", "soon", "half", "post", "off"):
        return q + " _250 %s _60 vs _60 %s" % (h, a)
    x, y = (int(z) for z in mid.split(" - "))      # away - home
    return q + " _250 %s _40 n%d _200 %s _40 n%d" % (h, y, a, x) if max(x, y) <= 10 else q


def sides(f):
    """[home, away] as the ids people follow, "" = a team nobody can follow. Egyptian clubs in Egyptian and African competitions, the big clubs of the world in theirs"""
    if f.get("league_id") in WLEAGUES:
        return [(WORLD.get(f[x]) or [""])[0] for x in ("home", "away")]
    return [SLUG.get(f[x], "") for x in ("home", "away")]


def ours(f):
    """our clubs only in Egyptian and African competitions (there are other teams called Al Ittihad), the national team in its own"""
    if f.get("league_id") in WLEAGUES:
        return any(sides(f))
    return f.get("league_id") in LEAGUES and bool({f["home"], f["away"]} & set(SLUG)) and (f.get("league_id") != 10 or "Egypt" in (f["home"], f["away"]))


def data(get, season, now=None):
    now = now or time.time()
    old = _load(APP, {})
    if now - old.get("t", 0) < 3600:
        return False
    d0, d1 = (datetime.datetime.fromtimestamp(now + x * 86400, datetime.timezone.utc).strftime("%Y-%m-%d") for x in (-12, 45))
    rows, bad = {}, 0
    for q in ["league=%d&season=%s" % (l, season) for l in (233, 714, 895, 12, 20)] + ["team=32&season=%s" % season]:
        try:
            r = get("fixtures?%s&from=%s&to=%s&timezone=Africa/Cairo" % (q, d0, d1)).get("response") or []
        except Exception as e:
            print("app data failed", q, e); bad += 1; continue
        for x in r:
            f = {"home": x["teams"]["home"]["name"], "away": x["teams"]["away"]["name"], "league_id": x["league"]["id"]}
            if ours(f):
                rows[x["fixture"]["id"]] = [x["fixture"]["id"], x["fixture"]["timestamp"], f["home"], f["away"], x["fixture"]["status"]["short"], x["goals"]["home"], x["goals"]["away"], f["league_id"], VENUE.get(x["fixture"]["id"]) or (x["fixture"].get("venue") or {}).get("name") or ""]
    if bad or not rows:      # keep the last good file, ask again at the next poll
        return False
    names = {t: name(t) for r in rows.values() for t in (r[2], r[3])}
    crest = {}
    try:
        import re
        cl = json.loads(re.search(r"var CL=(\{.*?\})", open(os.path.join(ROOT, "live.html"), encoding="utf-8").read(), re.S).group(1))
        for t, a in names.items():
            s = SLUG.get(t) or cl.get(a)
            s = "flag-egypt" if s == "egypt" else s
            if s and os.path.exists(os.path.join(ROOT, "assets/clubs/%s.png" % s)):
                crest[t] = s
    except Exception as e:
        print("app crests:", e)
    _save(APP, {"t": int(now), "clubs": [{"e": e, "s": s, "a": name(e)} for e, s in SLUG.items()], "names": names, "crest": crest, "m": sorted(rows.values(), key=lambda r: (r[1], r[0]))})
    return True


def world(get, season, now=None):
    """live/world.json: the matches of the clubs of the seven big leagues (last 10 days, next 35), asked every two hours; the app loads it only for people who follow one of them"""
    now = now or time.time()
    old = _load(WAPP, {})
    if now - old.get("t", 0) < 7200 or now - old.get("try", 0) < 900:
        return False
    d0, d1 = (datetime.datetime.fromtimestamp(now + x * 86400, datetime.timezone.utc).strftime("%Y-%m-%d") for x in (-10, 35))
    rows, bad = {}, 0
    for l in sorted(WLEAGUES):
        try:
            a = get("fixtures?league=%d&season=%s&from=%s&to=%s&timezone=Africa/Cairo" % (l, season, d0, d1))
            if a.get("errors"):
                raise RuntimeError(str(a["errors"])[:120])
            r = a.get("response") or []
        except Exception as e:
            print("world data failed", l, e); bad += 1; continue
        for x in r:
            f = {"home": x["teams"]["home"]["name"], "away": x["teams"]["away"]["name"], "league_id": x["league"]["id"]}
            if ours(f):
                rows[x["fixture"]["id"]] = [x["fixture"]["id"], x["fixture"]["timestamp"], f["home"], f["away"], x["fixture"]["status"]["short"], x["goals"]["home"], x["goals"]["away"], f["league_id"], (x["fixture"].get("venue") or {}).get("name") or ""]
    if bad or not rows:      # keep the last good file, ask again in 15 minutes
        old["try"] = int(now); _save(WAPP, old); return False
    names = {t: name(t) for r in rows.values() for t in (r[2], r[3]) if t not in WORLD}
    crest_ = {}
    try:
        cl = json.loads(re.search(r"var CL=(\{.*?\})", open(os.path.join(ROOT, "live.html"), encoding="utf-8").read(), re.S).group(1))
        crest_ = {t: cl[a] for t, a in names.items() if a in cl and os.path.exists(os.path.join(ROOT, "assets/clubs/%s.png" % cl[a]))}
    except Exception as e:
        print("world crests:", e)
    _save(WAPP, {"t": int(now), "names": names, "crest": crest_, "m": sorted(rows.values(), key=lambda r: (r[1], r[0]))})
    return len(rows)


def follows():
    """[(subscription id, {club: kinds})] ; needs the job's own identity (permission id-token: write)"""
    u, t = os.environ.get("ACTIONS_ID_TOKEN_REQUEST_URL"), os.environ.get("ACTIONS_ID_TOKEN_REQUEST_TOKEN")
    if not u or not t:
        raise RuntimeError("no identity token in this job")
    with urllib.request.urlopen(urllib.request.Request(u + "&audience=kora247", headers={"Authorization": "Bearer " + t}), timeout=20) as r:
        tok = json.load(r)["value"]
    with urllib.request.urlopen(urllib.request.Request(FN, headers={"Authorization": "Bearer " + tok}), timeout=30) as r:
        return [(x["sub"], x["follow"]) for x in json.load(r)["subs"]]


def send(key, ids, title, text, url, topic=None, image=None):
    for i in range(0, len(ids), 2000):
        b = {"app_id": APP_ID, "target_channel": "push", "include_subscription_ids": ids[i:i + 2000], "headings": {"en": title, "ar": title}, "contents": {"en": text, "ar": text}, "url": url}
        if topic:
            b["web_push_topic"] = topic[:32]      # the newest alert of a match takes the place of the one before
        if image:
            b["chrome_web_image"] = image
        with urllib.request.urlopen(urllib.request.Request("https://api.onesignal.com/notifications?c=push", data=json.dumps(b).encode(), method="POST",
                                    headers={"Content-Type": "application/json", "Authorization": "Key " + key}), timeout=30) as r:
            r.read()


# the text of an alert is what a phone READS ALOUD (the card shows its own): no × («multiply»), no dash between the numbers (BOBOS 28 Dec)
def events(fixtures, st, get, now, today):
    """[(kind, [clubs], title, text, url, topic, image)] and writes line-ups. First sight of a match in play sends nothing."""
    out, fx, first = [], st.setdefault("fx", {}), not st.get("ready")
    for f in fixtures:
        if not ours(f):
            continue
        k, h, a = str(f["id"]), name(f["home"]), name(f["away"])
        ch, ca = card_names(h, a)      # long names are short on the card (tools/short_names.py)
        c = fx.setdefault(k, {})
        s, g = f["status"], [f["gh"] or 0, f["ga"] or 0]
        clubs, big = [x for x in sides(f) if x], f.get("league_id") in WLEAGUES
        url, topic = "%s/m/?a=1#match/%s" % (SITE, k), "m" + k
        # what the app draws on the glass card (Card.java): crests, names, the middle (away left, home right) and the line under it
        add = lambda kind, title, text, mid="×", sub="": out.append((kind, clubs, title, text, url, topic, None, {"hs": crest(f["home"]), "as": crest(f["away"]), "hn": ch, "an": ca, "m": mid, "s": sub, "v": voice(kind, title, ch, ca, mid), "q": clips(kind, title, f["home"], f["away"], mid)}))
        try:
            hh, mm = (int(x) for x in f["time"].split(":"))
            mins = ((datetime.datetime.strptime(today, "%Y-%m-%d") + datetime.timedelta(hours=hh - 2, minutes=mm)).replace(tzinfo=datetime.timezone.utc).timestamp() - now) / 60
        except Exception:
            mins = None
        c.setdefault("d", today)
        if s in ("NS", "TBD"): c["ns"] = 1; c.pop("off", None)
        if s in ("NS", "TBD") and mins is not None:
            if (-5 <= mins <= 45 and now - c.get("lt", 0) >= 420 if big else -10 <= mins <= 60 and now - c.get("lt", 0) >= 170) and not c.get("l"):
                c["lt"] = int(now)
                try:
                    if os.path.exists(os.path.join(XI, k + ".json")) or lineup(f, get("fixtures/lineups?fixture=%s" % k).get("response") or []):      # a line-up put in by hand counts too
                        c["l"] = 1
                        add("l", "📋 التشكيل الرسمي", "%s ضد %s" % (h, a))
                except Exception as e:
                    print("app line-up failed", k, e)
            if 0 < mins <= 31 and not c.get("b"):
                c["b"] = 1
                add("b", "⏰ باقي %d دقيقة" % max(1, round(mins)), "%s ضد %s" % (h, a))
        elif s in ("PST", "CANC", "ABD"):
            if (c.get("ns") or "g" in c) and not c.get("off"):
                add("s", "📅 تأجلت المباراة" if s == "PST" else "🚫 أُلغيت المباراة", "%s ضد %s" % (h, a), "×", "مؤجلة" if s == "PST" else "أُلغيت")
            c["off"] = 1
        elif s in ON or s in DONE:
            seen = "g" in c
            if not seen and (first or s in DONE or (f.get("elapsed") or 0) > 6):
                c["g"], c["st"] = g, s; continue          # we join a match that is already on: no old news
            if not seen:
                c["g"] = [0, 0]; add("s", "🟢 بدأت المباراة", "%s ضد %s" % (h, a), "0 - 0", "الشوط الأول")
            score, mid0 = "%s %d، %s %d" % (h, g[0], a, g[1]), "%d - %d" % (g[1], g[0])
            y, was = c.get("y", ""), c.get("st")      # h half time, 2 second half, i interrupted (BOBOS 1 Jan 2027: nothing may be missing)
            if s == "HT" and "h" not in y:
                c["y"] = y = y + "h"
                if was in ("1H", "LIVE"): add("s", "⏸️ نهاية الشوط الأول", score, mid0, "استراحة")
            if s == "2H" and "2" not in y:
                c["y"] = y = y + "2"
                if was == "HT": add("s", "🟢 بداية الشوط الثاني", score, mid0, "الشوط الثاني")
            if s in ("SUSP", "INT") and "i" not in y:
                c["y"] = y = y + "i"
                if seen: add("s", "⚠️ توقفت المباراة", score, mid0, "المباراة متوقفة")
            # red cards and missed penalties, out of the match file (written by the same job); the shoot-out is not a missed penalty
            try: ev = json.load(open("live/matches/%s.json" % k, encoding="utf-8")).get("ev") or []
            except Exception: ev = []
            for kk, tt in (("red", "🟥 كارت أحمر: %s"), ("miss", "❌ ضربة جزاء ضائعة: %s")):
                mine = [e for e in ev if e.get("k") == kk and not (kk == "miss" and (s in ("P", "PEN") or (e.get("m") or 0) >= 120))]
                n0 = c.get(kk)
                if n0 is not None and len(mine) > n0 and s in ON:
                    for e in mine[n0:]:
                        pl = e.get("p") or ""
                        add("s", tt % (ca if e.get("s") else ch), score + (" • " + pl if pl else ""), mid0, " • ".join(q for q in (pl, "د%s" % e["m"] if e.get("m") else "") if q))
                if n0 is None or len(mine) > n0: c[kk] = len(mine)
            # extra time and penalties, each once (BOBOS 1 Jan 2027: «في انتظار شوطين إضافيين، الشوط الإضافي الأول، الشوط الإضافي الثاني»)
            el = f.get("elapsed") or 0
            z = c.get("x", "")   # w waiting, 1 first, a its end, 2 second, b its end, p penalties
            x = ("b" if "2" in z else "a" if "1" in z else "w") if s == "BT" and "p" not in z else ("2" if "a" in z or "2" in z or el > 105 else "1") if s == "ET" else "p" if s == "P" else ""
            if x and x not in c.get("x", ""):
                if seen and not (x == "2" and el > 109):      # found too late: no old news
                    add("s", {"w": "⏳ في انتظار شوطين إضافيين", "1": "🟢 بداية الشوط الإضافي الأول", "a": "⏸️ نهاية الشوط الإضافي الأول", "b": "⏸️ نهاية الشوط الإضافي الثاني", "2": "🟢 بداية الشوط الإضافي الثاني", "p": "🥅 بدء ركلات الترجيح"}[x], "%s %d، %s %d" % (h, g[0], a, g[1]), "%d - %d" % (g[1], g[0]), {"w": "وقت إضافي", "a": "نهاية الشوط الإضافي الأول", "b": "نهاية الشوط الإضافي الثاني", "1": "الشوط الإضافي الأول", "2": "الشوط الإضافي الثاني", "p": "ركلات الترجيح"}[x])
                c["x"] = c.get("x", "") + x
            if g != c["g"]:
                up = sum(g) > sum(c["g"])
                if up:
                    who = f["home"] if g[0] > c["g"][0] else f["away"]
                    txt = "%s %d، %s %d" % (h, g[0], a, g[1])
                    sc = ""
                    try:
                        import match_data
                        gl = [e for e in get("fixtures/events?fixture=%s" % k).get("response") or [] if e.get("type") == "Goal" and e.get("detail") != "Missed Penalty"]
                        if len(gl) >= sum(g):
                            p = match_data.pname((gl[-1].get("player") or {}).get("name"))
                            sc = p if p and not any("a" <= ch.lower() <= "z" for ch in p) else ""
                    except Exception as e:
                        print("app scorer:", e)
                    add("g", "⚽ هدف %s!" % (ch if who == f["home"] else ca), txt + (" • " + sc if sc else "") + (" • د%s" % f["elapsed"] if f.get("elapsed") else ""),
                        "%d - %d" % (g[1], g[0]), " • ".join(x for x in (sc, "د%s" % f["elapsed"] if f.get("elapsed") else "") if x))
                else:
                    add("g", "🚫 أُلغي الهدف", "%s %d، %s %d" % (h, g[0], a, g[1]), "%d - %d" % (g[1], g[0]), "د%s" % f["elapsed"] if f.get("elapsed") else "")
                c["g"] = g
            if s in DONE and c.get("st") not in DONE:
                pen = ""
                if s == "PEN":      # the score alone would say a draw
                    try:
                        w = ((get("fixtures?id=%s" % k).get("response") or [{}])[0].get("score") or {}).get("penalty") or {}
                        if w.get("home") is not None: pen = "%s فاز بركلات الترجيح %d-%d" % (ch if w["home"] > w["away"] else ca, max(w["home"], w["away"]), min(w["home"], w["away"]))
                    except Exception as e:
                        print("app penalties:", e)
                add("s", "🏁 انتهت المباراة", "%s %d، %s %d" % (h, g[0], a, g[1]) + (" • " + pen if pen else ""), "%d - %d" % (g[1], g[0]), pen or ("بعد وقت إضافي" if s == "AET" else "النتيجة النهائية"))
            c["st"] = s
    st["ready"] = 1
    for k in [k for k, v in fx.items() if v.get("d", today) < (datetime.datetime.strptime(today, "%Y-%m-%d") - datetime.timedelta(days=2)).strftime("%Y-%m-%d")]:
        fx.pop(k)
    return out


def lineup(f, resp):
    if len(resp) < 2 or any(len(t.get("startXI") or []) < 11 for t in resp):
        return False
    import match_data
    s = {}
    for t in resp:
        s[(t.get("team") or {}).get("name")] = {"f": t.get("formation") or "", "c": match_data.pname((t.get("coach") or {}).get("name")),
            "x": [[p["player"].get("number"), match_data.pname(p["player"]["name"]), p["player"].get("pos") or ""] for p in t["startXI"]],
            "b": [[p["player"].get("number"), match_data.pname(p["player"]["name"])] for p in t.get("substitutes") or []]}
    if f["home"] not in s or f["away"] not in s:
        return False
    _save(os.path.join(XI, "%s.json" % f["id"]), [s[f["home"]], s[f["away"]]])
    return True


def old_lineups(st, get, most=5):
    """line-ups of matches already on or over that have none yet (BOBOS 28 Dec): a few at each poll, two tries each, never an alert"""
    tried, rows = st.setdefault("xt", {}), {}
    for m in _load(os.path.join(ROOT, "live/matches/index.json"), []):
        rows[m["id"]] = (m["ts"], m["h"], m["a"], m["st"])
    for r in _load(APP, {}).get("m") or []:
        rows[r[0]] = (r[1], r[2], r[3], r[4])
    n = 0
    for i, (ts, h, a, s) in sorted(rows.items(), key=lambda x: -x[1][0]):
        if s in ("NS", "TBD", "PST", "CANC") or tried.get(str(i), 0) >= 2 or os.path.exists(os.path.join(XI, "%s.json" % i)):
            continue
        if n >= most:
            break
        n += 1
        try:
            ok = lineup({"id": i, "home": h, "away": a}, get("fixtures/lineups?fixture=%s" % i).get("response") or [])
        except Exception as e:
            print("old line-up:", e); break
        if not ok:
            tried[str(i)] = tried.get(str(i), 0) + 1
    for i in [i for i in tried if int(i) not in rows]:
        tried.pop(i)


def said(c):
    """«خبر جديد عن الأهلي والجونة»: the second club comes with its «و» (BOBOS 2 Jan 2027; recordings and-<club>, and = the letter alone)"""
    q = "brand"
    if c:
        q += " _180 news _30 " + WSAY.get(c[0], c[0])
    if len(c) > 1:
        q += " _50 and-" + c[1] if c[1] in CLUB and c[1] != "abuqir" else " _50 and _20 " + WSAY.get(c[1], c[1])
    return q


def news(st, now):
    """club stories: 5 minutes after they are on the site, 3 at most each time"""
    out, seen = [], st.setdefault("news", {})
    rows = _load(NEWS, [])
    if not st.get("nready"):
        seen.update({r["i"]: 1 for r in rows}); st["nready"] = 1; return out
    new = [r for r in rows if seen.get(r["i"]) != 1 and not r["i"].startswith(("m-", "official-lineup-"))]
    for r in new:
        t0 = seen.setdefault(r["i"], int(now))
        if now - t0 >= 300:
            seen[r["i"]] = 1
            if r.get("c") and len(out) < 3:
                out.append(("n", r["c"], "Kora247", r["t"], SITE + "/news/%s.html" % r["i"], None, SITE + "/" + r["p"] if r.get("p") else None, {"v": BRAND + "خبر جديد. " + r["t"].replace("..", "،"), "q": said([s for s in r["c"] if s in CLUB or s in WSAY])}))
    ids = {r["i"] for r in rows}
    for i in [i for i in seen if i not in ids]:
        seen.pop(i)
    return out


def push(fixtures, get, key, today, now=None, subs=None, post=send):
    now = now or time.time()
    st = _load(STATE, {})
    ev = events(fixtures, st, get, now, today) + news(st, now)
    n = 0
    if ev:
        try:
            subs = follows() if subs is None else subs
        except Exception as e:
            print("app followers not read:", e); subs = []
        for kind, clubs, title, text, url, topic, image, card in ev:
            if os.environ.get("ACTIONS_ID_TOKEN_REQUEST_URL") and post is send:      # the Android app: straight through Firebase
                try:
                    import fcm
                    fcm.send(kind, clubs, title, text, url.replace("?a=1", "?a=2"), topic, image, card=card)
                    if kind in "gs":
                        fcm.send("x", clubs, ttl=300)
                except Exception as e:
                    print("app firebase:", e)
            ids = [s for s, fo in subs if any(kind in fo.get(c, "") for c in clubs)]
            if ids and key:
                try:
                    post(key, ids, title, text, url, topic, image); n += len(ids)
                except Exception as e:
                    print("app push failed:", e)
    try:
        old_lineups(st, get)
    except Exception as e:
        print("old line-ups:", e)
    _save(STATE, st)
    return [e[2:4] for e in ev], n
