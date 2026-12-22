"""Upload each new reel of this run to the Kora247 YouTube channel as a Short (reels.yml).
  python3 yt_post.py SHA remote1 local1 [remote2 local2 ...]
Title and description come from <local>.mp4.json (make_reel.meta). Needs secrets YT_CLIENT_ID,
YT_CLIENT_SECRET, YT_REFRESH_TOKEN; without them it prints "skipped". Never fails the workflow."""
import json, os, subprocess, sys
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
    tags = ["Kora247", "الكرة المصرية", "الأهلي", "الزمالك"]
    try:
        yt_upload.upload(local, title, desc, tags + ["Shorts"])
    except Exception as e:
        print("yt_post short failed for", local, e)
    # BOBOS 22 Dec: also as a normal (long-form) video, so both kinds count towards monetisation.
    # A 16:9 frame is never a Short: the vertical video sits in the middle of a blurred copy of itself.
    wide = local[:-4] + "-wide.mp4"
    try:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", local, "-filter_complex",
                        "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=28:6,eq=brightness=-0.12[bg];"
                        "[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p[v]",
                        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
                        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", wide], check=True)
        vid = yt_upload.upload(wide, title.replace(" #Shorts", ""), desc.replace(" #Shorts", ""), tags)
        # The cover: the first story of the reel (second 8), 1280x720.
        jpg = wide[:-4] + ".jpg"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "8", "-i", wide, "-frames:v", "1",
                        "-vf", "scale=1280:720", "-q:v", "3", jpg], check=True)
        try:
            yt_upload.set_thumbnail(vid, jpg)
        except Exception as e:
            print("yt_post cover failed (custom thumbnails need a verified channel):", e)
    except Exception as e:
        print("yt_post video failed for", local, e)
