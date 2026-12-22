"""One-off (BOBOS 22 Dec): upload the past reels as NORMAL 16:9 videos, oldest first, each with its cover.
Files are fetched from branches videos / reels by the workflow into /tmp/bf/<branch>/<path>."""
import json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import yt_upload
here = os.path.dirname(__file__)
for i, e in enumerate(json.load(open(os.path.join(here, "backfill.json"), encoding="utf-8"))):
    src = f"/tmp/bf/{e['branch']}/{e['path']}"
    wide, tall, wjpg = f"/tmp/bf/w{i}.mp4", f"/tmp/bf/c{i}.jpg", f"/tmp/bf/cw{i}.jpg"
    try:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-filter_complex",
                        "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=28:6,eq=brightness=-0.12[bg];"
                        "[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p[v]",
                        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
                        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", wide], check=True)
        subprocess.run([sys.executable, os.path.join(here, "cover.py"), e["cover"], e["day"], tall], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tall, "-filter_complex",
                        "[0:v]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,boxblur=24:5,eq=brightness=-0.15[bg];"
                        "[0:v]scale=-2:720[fg];[bg][fg]overlay=(W-w)/2:0", "-frames:v", "1", "-q:v", "3", wjpg], check=True)
        vid = yt_upload.upload(wide, e["title"], e["desc"], ["Kora247", "الكرة المصرية", "الأهلي", "الزمالك"])
        try:
            yt_upload.set_thumbnail(vid, wjpg)
        except Exception as x:
            print("cover failed", vid, x)
        print("BF_OK", i, e["path"], vid)
    except Exception as x:
        print("BF_FAIL", i, e["path"], x)
    time.sleep(20)   # keep the upload order clean
