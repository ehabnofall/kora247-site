"""Tell Bing/Yandex/Seznam/Naver (IndexNow) about new or changed pages right after every publish."""
import json, subprocess, sys, urllib.request
KEY = "809aeb6c86ce25c0714ff01933da94f0"
HOST = "kora247.online"
before, after = sys.argv[1], sys.argv[2]
try:
    out = subprocess.check_output(["git", "diff", "--name-only", before, after], text=True)
except Exception:
    out = subprocess.check_output(["git", "show", "--name-only", "--format=", after], text=True)
urls = []
for f in out.split():
    if f.endswith(".html") and not f.startswith(("google", "tools/")):
        urls.append(f"https://{HOST}/" + ("" if f == "index.html" else f))
urls = sorted(set(urls))[:10000]
if not urls:
    print("nothing to send"); sys.exit(0)
body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
try:
    r = urllib.request.urlopen(req, timeout=30); print("IndexNow", r.status, len(urls), "urls")
except Exception as e:
    print("IndexNow error", e)
