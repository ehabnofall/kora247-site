"""Match push notifications: kick-off, half-time, second-half start, goals and full time (OneSignal) for the live scores job.

Runs inside tools/fetch_live.py (GitHub Actions). Only for: Al Ahly, Zamalek, Egypt national team,
and goals by Salah / Marmoush. State lives in live/push.json (event keys only, nothing secret).
The OneSignal key comes from the repository secret ONESIGNAL_API_KEY (never stored in the repo).
"""
import time
import json, os, re, urllib.request

APP_ID = "5d0fc148-c4e9-4061-ae34-ab470f7bdf69"
SITE = "https://kora247.online"
STATE = "live/push.json"
LIVE = {"1H", "HT", "2H", "ET", "BT", "P", "LIVE", "INT", "SUSP"}
DONE = {"FT", "AET", "PEN"}
WATCH_TEAMS = {"Al Ahly", "Zamalek SC", "Zamalek", "Egypt"}
PLAYER_RE = re.compile(r"\bM(ohamed|\.)?\s*Salah\b|\bMarmoush\b", re.I)
# teams whose matches we also read goal events for, only to catch Salah / Marmoush goals
PLAYER_TEAMS = {"Trabzonspor", "Tottenham", "Egypt"}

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
    r = AR.get(name) or _ALL.get(name)
    if r:
        return r
    try:
        from translit_ar import translit
        return translit(name)
    except Exception:
        return name


def load_state():
    try:
        return json.load(open(STATE))
    except Exception:
        return None


def send(key, text, url):
    body = json.dumps({
        "app_id": APP_ID, "target_channel": "push", "filters": [{"field": "tag", "key": "app", "relation": "not_exists"}],
        "headings": {"en": "Kora247", "ar": "Kora247"}, "contents": {"en": text, "ar": text}, "url": url,
    }).encode()
    req = urllib.request.Request("https://api.onesignal.com/notifications?c=push", data=body, method="POST",
                                 headers={"Content-Type": "application/json", "Authorization": "Key " + key})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status


LEAD = "\n\nلحظة بلحظة 👇 "   # the line before the link (flash.py can change it)
FB_PAGE_ID = "1467601473107029"  # Kora247.Online page (public id)


def fb_send(token, text, url, image=None, page=None):
    """_fb_send; a post with several pictures that Facebook refuses goes out with the first picture only."""
    try:
        return _fb_send(token, text, url, image, page)
    except Exception as e:
        if not isinstance(image, (list, tuple)):
            raise
        print("several pictures refused, posting the first one:", e)
        return _fb_send(token, text, url, image[0], page)


def _fb_send(token, text, url, image=None, page=None):
    """Post to the Kora247.Online Facebook page (Graph API, page token from the repo secret).
    With a banner image it is a photo post (caption = text + link); otherwise a text post with the link card."""
    import urllib.parse, uuid
    if isinstance(image, (list, tuple)):    # several pictures in one post: upload unpublished, then one feed post
        ids = []
        for im in image:
            bd = uuid.uuid4().hex
            body = b"".join(("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n" % (bd, k, v)).encode() for k, v in (("published", "false"), ("access_token", token)))
            body += ("--%s\r\nContent-Disposition: form-data; name=\"source\"; filename=\"p.png\"\r\nContent-Type: image/png\r\n\r\n" % bd).encode() + open(im, "rb").read() + ("\r\n--%s--\r\n" % bd).encode()
            with urllib.request.urlopen(urllib.request.Request("https://graph.facebook.com/v21.0/%s/photos" % (page or FB_PAGE_ID), data=body, method="POST",
                                        headers={"Content-Type": "multipart/form-data; boundary=" + bd}), timeout=60) as r:
                ids.append(json.load(r)["id"])
        d = {"message": text + LEAD + url, "access_token": token}
        d.update({"attached_media[%d]" % i: json.dumps({"media_fbid": x}) for i, x in enumerate(ids)})
        req = urllib.request.Request("https://graph.facebook.com/v21.0/%s/feed" % (page or FB_PAGE_ID), data=urllib.parse.urlencode(d).encode(), method="POST")
    elif image:
        bd = uuid.uuid4().hex
        parts = []
        for k, v in (("caption", text + LEAD + url), ("access_token", token)):
            parts.append(("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n" % (bd, k, v)).encode())
        parts.append(("--%s\r\nContent-Disposition: form-data; name=\"source\"; filename=\"banner.png\"\r\nContent-Type: image/png\r\n\r\n" % bd).encode())
        parts.append(open(image, "rb").read())
        parts.append(("\r\n--%s--\r\n" % bd).encode())
        req = urllib.request.Request("https://graph.facebook.com/v21.0/%s/photos" % (page or FB_PAGE_ID), data=b"".join(parts), method="POST",
                                     headers={"Content-Type": "multipart/form-data; boundary=" + bd})
    else:
        data = urllib.parse.urlencode({"message": text + LEAD.rstrip(), "link": url, "access_token": token}).encode()
        req = urllib.request.Request("https://graph.facebook.com/v21.0/%s/feed" % (page or FB_PAGE_ID), data=data, method="POST")
    with urllib.request.urlopen(req, timeout=60) as r:
        st = r.status
    if page is None:                      # same post on the extra pages (fbpages.py); never fails the main post
        try:
            import fbpages, shutil, os as _os
            def keep(im):   # keep a copy: the banner file may be replaced before the delayed post
                o = "/tmp/fbq-%d-%s" % (time.time_ns(), _os.path.basename(im))
                shutil.copy(im, o)
                return o
            img = [keep(i) for i in image] if isinstance(image, (list, tuple)) else keep(image) if image and _os.path.exists(image) else None
            fbpages.enqueue("goal", {"text": text, "url": url, "image": img})
        except Exception as e:
            print("fbpages:", e)
    return st


LEAGUE_AR = {"CAF Confederation Cup": "كأس الكونفدرالية الأفريقية", "CAF Champions League": "دوري أبطال أفريقيا",
             "Premier League": "الدوري المصري", "Egypt Cup": "كأس مصر", "League Cup": "كأس الرابطة",
             "Africa Cup of Nations": "كأس الأمم الأفريقية", "World Cup": "كأس العالم", "Friendlies": "مباراة ودية"}
HOURS = ["الثانية عشرة", "الواحدة", "الثانية", "الثالثة", "الرابعة", "الخامسة", "السادسة", "السابعة", "الثامنة", "التاسعة", "العاشرة", "الحادية عشرة"]
KITS = {"Pyramids FC": {"body": "#6cc5f0", "trim": "#ffffff", "num": "#14264a"}, "Al Ittihad": {"body": "#0a8a3c", "trim": "#ffffff", "num": "#ffffff"},
        "Al Ahly": {"body": "#d90f0f", "trim": "#ffffff", "num": "#ffffff"},
        "Zamalek SC": {"body": "#ffffff", "trim": "#c8102e", "num": "#c8102e", "stripe": "#c8102e"},
        "Egypt": {"body": "#c8102e", "trim": "#ffffff", "num": "#ffffff"},
        "Ceramica Cleopatra": {"body": "#0a1040", "trim": "#ffffff", "num": "#ffffff"},
        "Raja Casablanca": {"body": "#0a7a3c", "trim": "#ffffff", "num": "#ffffff"}}


def time_words(hhmm):
    h, m = (int(x) for x in hhmm.split(":"))
    t = HOURS[h % 12] + ("" if m == 0 else " والنصف" if m == 30 else " و%d دقيقة" % m)
    return t + (" صباحًا" if h < 12 else " مساءً" if h >= 17 else " عصرًا")


def _kit(team, colors, gk):
    c = (colors or {}).get("goalkeeper" if gk else "player") or {}
    if c.get("primary"):
        k = {"body": "#" + c["primary"], "num": "#" + (c.get("number") or "ffffff"), "trim": "#" + (c.get("border") or c.get("number") or "ffffff")}
        if not gk and team == "Zamalek SC" and c["primary"].lower() in ("ffffff", "fefefe"):
            k["stripe"] = "#c8102e"
        return k
    if gk:
        return {"body": "#1d1d1f", "trim": "#ffd400", "num": "#ffd400"}
    return KITS.get(team) or {"body": "#444", "trim": "#fff", "num": "#fff"}


def pname(name):
    """Player name in Arabic: the squad list first (players_ar), else rule-based transliteration."""
    if not name:
        return name
    try:
        from players_ar import ar as _par
        out = _par(name)
    except Exception:
        out = name
    if out == name and any("a" <= c.lower() <= "z" for c in name):
        try:
            from translit_ar import translit
            out = translit(name) or name
        except Exception:
            pass
    return out


def lineup_post(f, resp):
    """resp = fixtures/lineups response. Returns (text, spec) or (None, None) until both XIs are out."""
    if len(resp) < 2 or any(len(t.get("startXI") or []) < 11 for t in resp):
        return None, None
    from players_ar import ar as par
    sides, lines = {}, []
    for t in resp:
        nm = (t.get("team") or {}).get("name") or ""
        xi = [[p["player"]["name"], p["player"]["number"], p["player"].get("pos"), p["player"].get("grid") or ""] for p in t["startXI"]]
        if any(not g for *_, g in xi):
            return None, None
        side = {"team": nm, "ar": ar(nm), "formation": t.get("formation") or "",
                "xi": xi, "kit": _kit(nm, (t.get("team") or {}).get("colors"), False), "gk": _kit(nm, (t.get("team") or {}).get("colors"), True)}
        side.update(id=(t.get("team") or {}).get("id"), ids=[p["player"].get("id") for p in t["startXI"]],
                    subs=[p["player"]["name"] for p in (t.get("substitutes") or [])])   # for the automatic site story
        sides[nm] = side
        subs = [pname(p["player"]["name"]) for p in (t.get("substitutes") or [])]
        lines += ["", "%s (%s):" % (side["ar"], side["formation"]), "، ".join(pname(n) for n, *_ in xi)]
        if subs:
            lines.append("الاحتياط: " + "، ".join(subs))
    h, a = sides.get(f["home"]), sides.get(f["away"])
    if not h or not a:
        return None, None
    info = "%s • %s" % (LEAGUE_AR.get(f.get("league"), ar(f.get("league") or "")), time_words(f["time"])) if f.get("time") else ""
    text = "📋 التشكيل الرسمي: %s × %s" % (h["ar"], a["ar"]) + "\n" + "\n".join(lines)
    return text, {"home": h, "away": a, "info": info}


def story(f, spec):
    """start lineup_story.yml: it writes and publishes the site story with both pictures by itself (about 3 minutes)"""
    import base64
    d = {"fid": f["id"], "home": spec["home"], "away": spec["away"], "time": f["time"], "league": f.get("league") or "", "league_ar": LEAGUE_AR.get(f.get("league"), ar(f.get("league") or ""))}
    body = json.dumps({"ref": "main", "inputs": {"data": base64.b64encode(json.dumps(d, ensure_ascii=False).encode()).decode()}}).encode()
    req = urllib.request.Request("https://api.github.com/repos/ehabnofall/kora247-site/actions/workflows/lineup_story.yml/dispatches", data=body, method="POST",
                                 headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status


def motm_post(f, teams):
    """BOBOS 27 Dec 2026: ratings are NOT the official award; never call this «رجل المباراة» (it contradicted the real one).
    teams = fixtures/players response. Returns (text, banner event) or (None, None) while ratings are missing."""
    best, tops = None, []
    for t in teams:
        rated = []
        for x in t.get("players", []):
            g = (x.get("statistics") or [{}])[0].get("games") or {}
            try:
                r = float(g.get("rating"))
            except (TypeError, ValueError):
                continue
            rated.append((r, pname((x.get("player") or {}).get("name") or "")))
        if not rated:
            continue
        rated.sort(reverse=True)
        tm = ar((t.get("team") or {}).get("name") or "")
        tops.append((tm, rated[:3]))
        if best is None or rated[0][0] > best[0]:
            best = (rated[0][0], rated[0][1], tm)
    if not best or len(tops) < 2:
        return None, None
    home, away = f["home"], f["away"]
    lines = ["⭐ الأعلى تقييمًا بالأرقام: %s (%s) • التقييم %.1f" % (best[1], best[2], best[0]),
             "%s %s-%s %s" % (ar(home), f["gh"] or 0, f["ga"] or 0, ar(away)), "", "أعلى التقييمات:"]
    for tm, rs in tops:
        lines.append("%s: %s" % (tm, " • ".join("%s %.1f" % (n, r) for r, n in rs)))
    return "\n".join(lines), ("motm", home, away, f["gh"] or 0, f["ga"] or 0, None, "%s • التقييم %.1f" % (best[1], best[0]))


def run(fixtures, get, post=send, key=None, state=None, fb_token=None, fb_post=fb_send, banner_fn=None):
    """fixtures: list from data.json. get(path)->json. Returns (new_state, list_of_messages_sent)."""
    first_run = state is None
    state = state or {"fx": {}, "done": []}
    fx, done = state.setdefault("fx", {}), set(state.setdefault("done", []))
    sent = []

    _ps = {}

    def possession(h, a):
        """ball possession (home, away) in per cent from the API, or None (then the picture simply has no possession). BOBOS 27 Dec 2026."""
        if (h, a) not in _ps:
            _ps[h, a] = None
            try:
                fid = next(f["id"] for f in fixtures if (f["home"], f["away"]) == (h, a))
                v = {}
                for t in get("fixtures/statistics?fixture=%s" % fid).get("response", []):
                    for x in t.get("statistics") or []:
                        if x.get("type") == "Ball Possession" and x.get("value"):
                            v[(t.get("team") or {}).get("name")] = int(str(x["value"]).strip("% "))
                if h in v and a in v and 98 <= v[h] + v[a] <= 102 and min(v[h], v[a]) > 0:
                    _ps[h, a] = (v[h], 100 - v[h])
            except Exception as e:
                print("possession failed:", e)
        return _ps[h, a]

    def shirts(h, a):
        """shirt colours worn tonight (home, away) for the possession bar (BOBOS 27 Dec 2026: the bar has the colour of the shirts, never our red).
        1) tools/lineup_manual.json {fixture: {"kits": {home, away}}} (flash.py writes it), 2) the API line-up colours, 3) the usual kit."""
        c = {h: _kit(h, None, False)["body"], a: _kit(a, None, False)["body"]}
        try:
            fid = str(next(f["id"] for f in fixtures if (f["home"], f["away"]) == (h, a)))
            for t in get("fixtures/lineups?fixture=%s" % fid).get("response", []):
                n, k = (t.get("team") or {}).get("name"), (((t.get("team") or {}).get("colors") or {}).get("player") or {}).get("primary")
                if n in c and k:
                    c[n] = "#" + k.lstrip("#")
        except Exception as e:
            print("shirt colours failed:", e)
        try:
            m = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lineup_manual.json"), encoding="utf-8")).get(fid, {}).get("kits") or {}
            c.update({n: k for n, k in m.items() if n in c})
        except Exception:
            pass
        return c[h], c[a]

    def push(text, ev=None, card=None, quiet=False):
        """ev = (kind, home_en, away_en, gh, ga, minute, scorer): every watched moment goes to Facebook with a banner.
        card = {team, photo, bust, detail, name}: goal picture with the scorer's photo (goal_card.py), ordinary banner if it fails.
        quiet = Facebook only (the phone push already went out before the scorer was known)."""
        if not quiet:
            sent.append(text)
        if ev and fb_token:
            try:
                img = None
                try:
                    bf = banner_fn
                    if bf is None:
                        import banner as _b
                        bf = _b.make
                    k, h, a, gh_, ga_, mn, sc = ev
                    kw = {"poss": possession(h, a)} if k in ("goal", "ht", "h2", "ft") and banner_fn is None else {}
                    if kw.get("poss"):
                        kw["shirts"] = shirts(h, a)
                    if card and banner_fn is None:
                        try:
                            import goal_card as _g
                            img = _g.make(ar(h), ar(a), gh_, ga_, mn, card["name"], ar(card["team"]), photo=card["photo"], bust=card["bust"], detail=card["detail"], no=card.get("no"), **kw)
                        except Exception as e:
                            print("goal card failed:", e)
                    img = img or bf(k, ar(h), ar(a), gh_, ga_, mn, sc, **kw)
                except Exception as e:  # no banner is fine: post the text alone
                    print("banner failed:", e)
                fb_post(fb_token, text, SITE + "/live.html", img)
            except Exception as e:  # Facebook problems (expired token...) must never stop pushes or data
                print("facebook post failed:", e)
        if key and not quiet:
            try:
                post(key, text, SITE + "/live.html")
            except Exception as e:  # a failed push must never stop the data update
                print("push failed:", e)

    def goal_post(f, e, gh, ga, card, quiet=False):
        p, el, d = e.get("player") or {}, (e.get("time") or {}).get("elapsed"), e.get("detail")
        name = card["name"] if card else pname(p.get("name")) or ""
        extra = " (ركلة جزاء)" if d == "Penalty" else " (هدف عكسي)" if d == "Own Goal" else ""
        push("⚽ جووول! %s %s-%s %s%s%s د%s" % (ar(f["home"]), gh, ga, ar(f["away"]), " • " + name if name else "", extra, el),
             ("goal", f["home"], f["away"], gh, ga, el, name), card, quiet)

    def goals(f, cur, events, seeded, watched):
        home, away = f["home"], f["away"]
        seen = set(cur.get("ev", []))
        late = dict(cur.get("late", {}))   # goals already pushed to phones whose Facebook post waits for the scorer: key -> [time, gh, ga]
        gkey = lambda e: "%s:%s:%s:%s" % ((e.get("time") or {}).get("elapsed"), (e.get("time") or {}).get("extra") or 0, (e.get("player") or {}).get("id"), e.get("detail"))
        now_keys = {gkey(e) for e in events if e.get("type") == "Goal" and e.get("detail") != "Missed Penalty"}
        # the API often gives a goal first without a scorer or a minute off, then corrects it: same goal, never a second post
        gone = seen - now_keys if now_keys else set()
        for n in sorted(now_keys - seen):
            old = next((g for g in sorted(gone) if abs(int(g.split(":")[0]) - int(n.split(":")[0])) <= 2), None)
            if old:
                gone.discard(old); seen.discard(old); seen.add(n)
                if old in late:
                    late[n] = late.pop(old)

        def scorer_card(e):
            """who scored, for which club, and the photo. Own goal: the club that gained it is worked out from the score."""
            t_ = (e.get("team") or {}).get("name")
            det, pl = e.get("detail") or "", e.get("player") or {}
            if det == "Own Goal":
                gl = [((x.get("team") or {}).get("name"), x.get("detail")) for x in events if x.get("type") == "Goal" and x.get("detail") != "Missed Penalty"]
                other = {home: away, away: home}
                cnt = lambda swap: tuple(sum((other.get(a) if swap and d == "Own Goal" else a) == c for a, d in gl) for c in (home, away))
                now = (f["gh"] or 0, f["ga"] or 0)
                if cnt(False) != now and cnt(True) == now:
                    t_ = other.get(t_)
                elif cnt(False) != now:
                    return None
            if t_ not in (home, away):
                return None
            hit = None
            if det != "Own Goal":
                try:
                    import goal_card as _g
                    hit = _g.find(t_, pl.get("id"), pl.get("name"))
                except Exception as x:
                    print("photo lookup failed:", x)
            return {"team": t_, "photo": hit and hit[1], "bust": bool(hit and hit[2]), "no": hit and hit[3], "detail": det, "name": hit[0] if hit else pname(pl.get("name")) or ""}

        for e in events:
            if e.get("type") != "Goal" or e.get("detail") == "Missed Penalty" or "shootout" in (e.get("comments") or "").lower():
                continue
            t = e.get("time", {})
            p = e.get("player") or {}
            k = "%s:%s:%s:%s" % (t.get("elapsed"), t.get("extra") or 0, p.get("id"), e.get("detail"))
            if k in seen:
                if k in late and (p.get("id") or p.get("name") or time.time() - late[k][0] > 240):   # the scorer's name arrived (or 4 minutes passed)
                    _, gh0, ga0 = late.pop(k)
                    goal_post(f, e, gh0, ga0, scorer_card(e), quiet=True)
                continue
            seen.add(k)
            if not seeded:  # goals that were already in the match when we first saw it
                continue
            star = bool(PLAYER_RE.search(p.get("name") or ""))
            if watched or star:
                if not (p.get("id") or p.get("name")) and fb_token:   # no scorer yet: phones now, Facebook waits for the name and the photo
                    late[k] = [time.time(), f["gh"] or 0, f["ga"] or 0]
                    push("⚽ جووول! %s %s-%s %s د%s" % (ar(home), f["gh"] or 0, f["ga"] or 0, ar(away), t.get("elapsed")))
                else:
                    goal_post(f, e, f["gh"] or 0, f["ga"] or 0, scorer_card(e))
        cur["late"] = {k: v for k, v in late.items() if k in seen}
        cur["ev"] = sorted(seen)
        cur["seeded"] = True

    # man of the match: API-Football ratings settle a few minutes after the final whistle.
    # From 8 to 60 minutes after full time, ask once per poll; post when ratings exist, then forget the match.
    lu = set(state.get("lu", []))
    motm = state.setdefault("motm", {})
    byid = {str(f["id"]): f for f in fixtures}
    for fid, t0 in list(motm.items()):
        age = time.time() - t0
        if age > 3600 or fid not in byid:
            motm.pop(fid, None)
            continue
        if age < 480:
            continue
        try:
            text, ev = motm_post(byid[fid], get("fixtures/players?fixture=%s" % fid).get("response", []))
        except Exception as e:
            print("ratings failed for", fid, e)
            continue
        if text:
            motm.pop(fid, None)
            push(text, ev)

    for f in fixtures:
        fid = str(f["id"])
        home, away = f["home"], f["away"]
        watched = home in WATCH_TEAMS or away in WATCH_TEAMS
        # 0) official line-ups: from 75 minutes before kick-off, ask once per poll until both XIs are out, then post once
        if watched and not first_run and f["status"] in ("NS", "TBD") and f.get("time") and fid not in lu:
            try:
                import datetime as _dt
                cai = _dt.timezone(_dt.timedelta(hours=2))
                now = _dt.datetime.now(cai)
                hh, mm = (int(x) for x in f["time"].split(":"))
                mins = (now.replace(hour=hh, minute=mm, second=0, microsecond=0) - now).total_seconds() / 60
                try:
                    if json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lineup_manual.json"), encoding="utf-8")).get(fid, {}).get("posted"):
                        lu.add(fid)
                except Exception:
                    pass
                if -5 <= mins <= 75 and fid not in lu:
                    text, spec = lineup_post(f, get("fixtures/lineups?fixture=%s" % fid).get("response", []))
                    man = None
                    if not text:  # the API is late: tools/lineup_manual.json {fixture id: {text, img (repo path)}} posts at once, still only one time
                        try:
                            man = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lineup_manual.json"), encoding="utf-8")).get(fid)
                            text = (man or {}).get("text")
                        except Exception:
                            man = None
                    if text:
                        lu.add(fid)
                        img = None
                        try:
                            import lineup_banner, lineup_team
                            img = (lineup_team.pair(spec["home"], spec["away"], spec["info"]) or lineup_banner.make(spec)) if not man else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", man["img"])
                        except Exception as e:
                            print("lineup banner failed:", e)
                        sent.append(text)
                        if fb_token:
                            try:
                                fb_post(fb_token, text, SITE + "/live.html", img)
                            except Exception as e:
                                print("facebook lineup post failed:", e)
                        if spec and os.environ.get("GH_TOKEN"):
                            try:
                                print("site story started:", story(f, spec))
                            except Exception as e:
                                print("site story failed to start:", e)
                        if key:
                            try:
                                post(key, "📋 التشكيل الرسمي: %s × %s" % (ar(home), ar(away)), SITE + "/live.html")
                            except Exception as e:
                                print("push failed:", e)
            except Exception as e:
                print("lineups failed for", fid, e)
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
                    state.setdefault("motm", {})[fid] = time.time()
                    push("صافرة النهاية: %s %s-%s %s" % (ar(home), f["gh"] or 0, f["ga"] or 0, ar(away)),
                         ("ft", home, away, f["gh"] or 0, f["ga"] or 0, None, None))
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
                    push("صافرة البداية: %s × %s" % (ar(home), ar(away)), ("ko", home, away, 0, 0, None, None))
            if st == "HT" and "ht" not in fl:
                fl.add("ht")
                if not first_run:
                    push("صافرة نهاية الشوط الأول: " + score, ("ht", home, away, f["gh"] or 0, f["ga"] or 0, None, None))
            if st in ("2H", "ET", "BT", "P") and "h2" not in fl:
                fl.add("h2")
                fl.add("ht")
                if not first_run and st == "2H" and el <= 55:
                    push("صافرة بداية الشوط الثاني: " + score, ("h2", home, away, f["gh"] or 0, f["ga"] or 0, None, None))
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
    # keep every finished match that is still in today's list (a numeric/lexical cap of 200 once dropped new ids and re-posted full time every 2 minutes)
    ids = {str(f["id"]) for f in fixtures}
    state["done"] = sorted(d for d in done if d in ids)
    state["lu"] = sorted(d for d in lu if d in ids)
    return state, sent
