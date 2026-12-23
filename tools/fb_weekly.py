"""Weekly comparison of the 3 Kora247 Facebook pages (owner 23 Dec 2026: the pages that bring engagement and earnings continue).
Runs in .github/workflows/fb_weekly.yml every Monday. Writes live/fbweekly.json (last 12 weeks), no tokens in the file.
Metrics are read one by one; a metric Facebook refuses is simply skipped."""
import json, os, sys, time, datetime as dt, urllib.request, urllib.parse, urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fbpages

G = "https://graph.facebook.com/v21.0/"
OUT = "live/fbweekly.json"
METRICS = ["page_media_view", "page_total_media_view_unique", "page_impressions_unique", "page_post_engagements",
           "page_daily_follows_unique", "page_daily_unfollows_unique", "page_video_views", "content_monetization_earnings"]


def get(path, **q):
    with urllib.request.urlopen(G + path + "?" + urllib.parse.urlencode(q), timeout=40) as r:
        return json.load(r)


def page_stats(pid, token, since, until):
    out = {"id": pid}
    try:
        info = get(pid, fields="name,followers_count,fan_count", access_token=token)
        out.update(name=info.get("name"), followers=info.get("followers_count") or info.get("fan_count"))
    except Exception as e:
        out["error"] = str(e)[:200]
        return out
    for m in METRICS:
        try:
            d = get(pid + "/insights", metric=m, period="day", since=since, until=until, access_token=token).get("data", [])
            if not d:
                out.setdefault("missing", []).append(m); continue
            vals = d[0]["values"]
            tot = 0
            for v in vals:
                x = v.get("value")
                if isinstance(x, dict):   # earnings come as {"currency":..,"microAmount":..}
                    x = (x.get("microAmount") or 0) / 1e6
                tot += x or 0
            out[m] = round(tot, 2)
        except urllib.error.HTTPError as e:
            try:
                msg = json.load(e).get("error", {}).get("message", "")[:120]
            except Exception:
                msg = str(e)
            out.setdefault("refused", {})[m] = msg
        except Exception as e:
            out.setdefault("refused", {})[m] = str(e)[:120]
    # engagement from the posts themselves (works with the posting permission even when page insights are empty)
    try:
        url = pid + "/posts"
        q = dict(since=since, until=until, limit=100, access_token=token,
                 fields="reactions.summary(total_count).limit(0),comments.summary(total_count).limit(0),shares")
        posts = re_ = cm = sh = 0
        d = get(url, **q)
        while True:
            for x in d.get("data", []):
                posts += 1
                re_ += (x.get("reactions") or {}).get("summary", {}).get("total_count", 0)
                cm += (x.get("comments") or {}).get("summary", {}).get("total_count", 0)
                sh += (x.get("shares") or {}).get("count", 0)
            nxt = (d.get("paging") or {}).get("next")
            if not nxt or posts > 1000:
                break
            with urllib.request.urlopen(nxt, timeout=40) as r:
                d = json.load(r)
        out.update(posts=posts, reactions=re_, comments=cm, shares=sh)
    except Exception as e:
        out.setdefault("refused", {})["posts"] = str(e)[:120]
    return out


def main():
    until = dt.datetime.now(dt.timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    since = until - dt.timedelta(days=7)
    pages = [(fbpages.MAIN, os.environ.get("FACEBOOK_PAGE_TOKEN", "").strip())] + fbpages.extra()
    week = {"week_start": since.date().isoformat(), "week_end": (until - dt.timedelta(days=1)).date().isoformat(),
            "pages": [page_stats(pid, tk, int(since.timestamp()), int(until.timestamp())) for pid, tk in pages if tk]}
    try:
        hist = json.load(open(OUT))
    except Exception:
        hist = {"weeks": []}
    hist["weeks"] = [w for w in hist["weeks"] if w.get("week_start") != week["week_start"]] + [week]
    hist["weeks"] = hist["weeks"][-12:]
    hist["updated"] = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
    json.dump(hist, open(OUT, "w"), ensure_ascii=False, indent=1)
    print(json.dumps(week, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
