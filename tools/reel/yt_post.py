"""Upload each new reel of this run to the Kora247 YouTube channel as a Short (reels.yml).
  python3 yt_post.py SHA remote1 local1 [remote2 local2 ...]
Title and description come from <local>.mp4.json (make_reel.meta). Needs secrets YT_CLIENT_ID,
YT_CLIENT_SECRET, YT_REFRESH_TOKEN; without them it prints "skipped". Never fails the workflow."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
if not all(os.environ.get(k) for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")):
    print("yt_post skipped: no YouTube secrets"); sys.exit(0)
import yt_upload
files = sys.argv[2:]
for local in files[1::2]:
    try:
        meta = json.load(open(local + ".json", encoding="utf-8"))
    except Exception:
        meta = {}
    title = (meta.get("title") or "أخبار الكرة المصرية | Kora247").replace(" | Kora247", "")[:85] + " | Kora247 #Shorts"
    desc = (meta.get("caption") or "") + "\n\nالتفاصيل كاملة على https://kora247.online\n#Kora247 #الكرة_المصرية #Shorts"
    try:
        yt_upload.upload(local, title, desc, ["Kora247", "الكرة المصرية", "الأهلي", "الزمالك", "Shorts"])
    except Exception as e:
        print("yt_post failed for", local, e)
