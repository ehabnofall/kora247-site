"""Extra Facebook pages that get the same automatic posts as Kora247.Online (news photos, goal posts, reels).
Each page needs its own page token in a repo secret; with no token the page is simply skipped.
FACEBOOK_PAGE_TOKEN_2 -> the old 26K page renamed "Kora247 Online" (facebook.com/kora247.online.eg)."""
import json, os, urllib.request

MAIN = "1467601473107029"    # Kora247.Online (has its own token FACEBOOK_PAGE_TOKEN)
SECOND = "1533671636883651"   # public page id of facebook.com/kora247.online.eg (checked again from the token at run time)
_cache = {}


def _page_id(token, fallback):
    if token in _cache:
        return _cache[token]
    pid = fallback
    try:
        with urllib.request.urlopen("https://graph.facebook.com/v21.0/me?fields=id&access_token=" + token, timeout=20) as r:
            pid = json.load(r).get("id") or fallback
    except Exception as e:
        print("fbpages: could not read page id from token:", e)
    _cache[token] = pid
    return pid


def extra():
    """[(page_id, token)] for every extra page that has a token."""
    out = []
    t = os.environ.get("FACEBOOK_PAGE_TOKEN_2", "").strip()
    if t:
        pid = _page_id(t, SECOND)
        if pid == MAIN:
            print("fbpages: FACEBOOK_PAGE_TOKEN_2 belongs to the main page, skipped (it would double-post)")
        else:
            out.append((pid, t))
    return out
