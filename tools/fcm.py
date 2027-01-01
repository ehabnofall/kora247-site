"""Alerts straight to the Kora247 phone app through Firebase (project kora247-app), no browser and NO KEY anywhere: this repo's jobs prove who they are
with their GitHub identity (permission id-token: write) and Google gives them a short pass (workload identity pool «github», set up by BOBOS 28 Dec 2026).
The app itself subscribes to topics «<club>-<kind>» (ahly-g, zamalek-n ...); kind x = silent refresh of the widget and the lock-screen score."""
import json, os, time, urllib.request, urllib.parse
PROV = "//iam.googleapis.com/projects/190979682497/locations/global/workloadIdentityPools/github/providers/github"
SA = "firebase-adminsdk-fbsvc@kora247-app.iam.gserviceaccount.com"
_t = [0, None]


def _j(url, body=None, h=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None, headers={"Content-Type": "application/json", **(h or {})}), timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            m = json.loads(e.read()).get("error")
            m = m.get("message") if isinstance(m, dict) else m
        except Exception:
            m = ""
        raise RuntimeError("%s %s %s" % (urllib.parse.urlparse(url).netloc, e.code, str(m)[:300])) from None


def token():
    if time.time() < _t[0]:
        return _t[1]
    g = _j(os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"] + "&audience=" + urllib.parse.quote("https:" + PROV, safe=""), h={"Authorization": "Bearer " + os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]})["value"]
    s = _j("https://sts.googleapis.com/v1/token", {"grantType": "urn:ietf:params:oauth:grant-type:token-exchange", "audience": PROV, "scope": "https://www.googleapis.com/auth/cloud-platform",
           "requestedTokenType": "urn:ietf:params:oauth:token-type:access_token", "subjectTokenType": "urn:ietf:params:oauth:token-type:jwt", "subjectToken": g})["access_token"]
    a = _j("https://iamcredentials.googleapis.com/v1/projects/-/serviceAccounts/%s:generateAccessToken" % SA, {"scope": ["https://www.googleapis.com/auth/cloud-platform", "https://www.googleapis.com/auth/firebase"]}, {"Authorization": "Bearer " + s})
    _t[:] = [time.time() + 2700, a["accessToken"]]
    return _t[1]


def send(kind, clubs, title="", text="", url="", topic=None, image=None, ttl=3600, card=None):
    """one message to everybody who follows any of these clubs with this kind; a phone gets it once"""
    d = {"k": kind, "t": title, "b": text, "u": url, "g": topic or "", "i": image or ""}
    d.update({k: str(v) for k, v in (card or {}).items()})
    m = {"data": d, "android": {"priority": "HIGH", "ttl": "%ds" % ttl}}
    tp = ["%s-%s" % (c, kind) for c in list(dict.fromkeys(clubs))[:5]]
    if len(tp) == 1:
        m["topic"] = tp[0]
    else:
        m["condition"] = " || ".join("'%s' in topics" % x for x in tp)
    return _j("https://fcm.googleapis.com/v1/projects/kora247-app/messages:send", {"message": m}, {"Authorization": "Bearer " + token()}).get("name")


def config(path):
    """google-services.json for the build (never printed, never committed)"""
    import base64
    h = {"Authorization": "Bearer " + token()}
    a = next(x for x in _j("https://firebase.googleapis.com/v1beta1/projects/kora247-app/androidApps", h=h)["apps"] if x["packageName"] == "online.kora247.app")
    open(path, "wb").write(base64.b64decode(_j("https://firebase.googleapis.com/v1beta1/projects/-/androidApps/%s/config" % a["appId"], h=h)["configFileContents"]))


if __name__ == "__main__":
    import sys
    if sys.argv[1] == "config":
        config(sys.argv[2]); print("config ready")
    elif sys.argv[1] == "test":
        club = sys.argv[2]; M = "https://kora247.online/m/?a=2#match/1612327"; V = "الأهلي %d، القناة %d"
        A, B = "الأهلي ضد القناة", {"hs": "ahly", "as": "canal", "hn": "الأهلي", "an": "القناة"}
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from push_app import clips
        if club.endswith("+world"):      # three alerts with clubs of the big leagues: their voices come from the site
            club = club[:-6]
            for k, t, h, hn, hs, x, xn, xs, m, sub in [("g", "⚽ تجربة: هدف ليفربول!", "Liverpool", "ليفربول", "liverpool", "Real Madrid", "ريال مدريد", "real-madrid", "1 - 2", "د75"),
                                                       ("s", "🏁 تجربة: انتهت المباراة", "Barcelona", "برشلونة", "barcelona", "Bayern München", "بايرن ميونخ", "bayern", "2 - 3", "النتيجة النهائية"),
                                                       ("s", "🟢 تجربة: بدأت المباراة", "Atalanta", "أطلانطا", "atalanta", "Juventus", "يوفنتوس", "juventus", "0 - 0", "الشوط الأول")]:
                y, z = m.split(" - ")
                print(k, bool(send(k, [club], t, "%s %s، %s %s" % (hn, z, xn, y), M, "w" + hs[:3], ttl=600, card={"hs": hs, "as": xs, "hn": hn, "an": xn, "m": m, "s": sub, "q": clips(k, t, h, x, m)})), flush=True); time.sleep(float(sys.argv[3]))
            sys.exit()
        for k, t, b, g, m, sub in [("b", "⏰ تجربة: باقي 30 دقيقة", A, "t1", "×", ""), ("l", "📋 تجربة: التشكيل الرسمي", A, "t2", "×", ""), ("s", "🟢 تجربة: بدأت المباراة", A, "t3", "0 - 0", "الشوط الأول"),
                                   ("g", "⚽ تجربة: هدف الأهلي!", V % (1, 0) + " • د23", "t4", "0 - 1", "د23"), ("g", "🚫 تجربة: أُلغي الهدف", V % (0, 0), "t4", "0 - 0", "د24"), ("s", "🏁 تجربة: انتهت المباراة", V % (1, 0), "t5", "0 - 1", "النتيجة النهائية")]:
            print(k, bool(send(k, [club], t, b, M, g, ttl=600, card=dict(B, m=m, s=sub, q=clips(k, t, "Al Ahly", "Olympic El Qanah", m)))), flush=True); time.sleep(float(sys.argv[3]) if len(sys.argv) > 3 else 8)
        n = next(r for r in json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "m/news.json"), encoding="utf-8")) if club in r["c"])
        print("n", bool(send("n", [club], "Kora247", n["t"], "https://kora247.online/news/%s.html" % n["i"], "t6", "https://kora247.online/" + n["p"] if n.get("p") else None, ttl=600, card={"q": "brand _180 news _30 " + club})))
