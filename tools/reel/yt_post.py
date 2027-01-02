"""Upload each new reel of this run to the Kora247 YouTube channel as a Short (reels.yml).
  python3 yt_post.py SHA remote1 local1 [remote2 local2 ...]
Title and description come from <local>.mp4.json (make_reel.meta). Needs secrets YT_CLIENT_ID,
YT_CLIENT_SECRET, YT_REFRESH_TOKEN; without them it prints "skipped". Never fails the workflow."""
import datetime, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
if not all(os.environ.get(k) for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")):
    print("yt_post skipped: no YouTube secrets"); sys.exit(0)
import yt_upload


SUB_H = 148   # height of yt-subscribe.png


def subscribe(mp4, top=1466):
    """YouTube copy (BOBOS 24 Dec): the last line «تابعنا للمزيد» becomes a red «اشترك في القناة» button. Falls back to the original."""
    out = mp4[:-4] + "-sub.mp4"
    try:
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4], check=True, capture_output=True, text=True).stdout)
        at = d - 1.35
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-loop", "1", "-t", f"{d:.2f}", "-i", os.path.join(os.path.dirname(os.path.abspath(__file__)), "yt-subscribe.png"),
                        "-filter_complex", f"[1:v]format=rgba,fade=in:st={at:.2f}:d=0.2:alpha=1[s];[0:v][s]overlay=(W-w)/2:{top}:enable='gte(t,{at:.2f})':shortest=1,format=yuv420p[v]",
                        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "copy", "-movflags", "+faststart", out], check=True)
        return out
    except Exception as e:
        print("yt_post subscribe ending failed:", e); return mp4


files = sys.argv[2:]
for local in files[1::2]:
    slot_name = os.path.basename(local)[5:-4]                      # reel-morning.mp4 -> morning
    cut = os.path.join(os.path.dirname(local), f"yt-{slot_name}.mp4")
    # A hand-made cut in the new look wins: yt-own-<date>-<slot>.mp4 (+ .json) on branch reels, put there before the slot.
    try:
        import urllib.request
        d = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=2))).date().isoformat()
        u = f"https://raw.githubusercontent.com/{os.environ.get('GITHUB_REPOSITORY', 'ehabnofall/kora247-site')}/reels/yt-own-{d}-{slot_name}.mp4"
        js = urllib.request.urlopen(u + ".json", timeout=30).read(); mp4 = urllib.request.urlopen(u, timeout=180).read()
        open(cut, "wb").write(mp4); open(cut + ".json", "wb").write(js); open(cut + ".hand", "w").write("1"); print("yt_post: hand-made cut", u)
    except Exception as e:
        print("yt_post: no hand-made cut for", slot_name, e)
    hand = os.path.exists(cut + ".hand")
    own = os.path.exists(cut) and os.path.exists(cut + ".json")     # the 19 s YouTube cut (make_reel.py, BOBOS 2 Jan 2027)
    if own: local = cut
    try:
        meta = json.load(open(local + ".json", encoding="utf-8"))
    except Exception:
        meta = {}
    title = (meta.get("title") or "أخبار الكرة المصرية | Kora247").replace(" | Kora247", "")
    if len(title) > 82: title = title[:82].rsplit(" ", 1)[0].rstrip(" .،:") + ".."
    title += " | Kora247 #Shorts"
    desc = (meta.get("caption") or "") + "\n\nالتفاصيل كاملة على https://kora247.online\n#Kora247 #الكرة_المصرية #Shorts"
    tags = ["Kora247", "الكرة المصرية", "الأهلي", "الزمالك"]
    # The cover BOBOS made the look of: «أخبار الصباح» / «أخبار الظهيرة» / «حصيلة اليوم» / «يوم المباراة» + the day (cover.py).
    name = os.path.basename(local)
    slot = "matchday" if "matchday" in name else next((k for k in ("morning", "noon", "evening") if k in name), None)
    day = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=2))).date().isoformat()
    tall = local[:-4] + "-cover.jpg"; wide_jpg = local[:-4] + "-cover-wide.jpg"
    try:
        subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "cover.py"), slot or "أخبار/Kora247", day, tall], check=True)
        # 16:9 for the normal video: the tall cover in the middle of a blurred copy of itself, 1280x720.
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tall, "-filter_complex",
                        "[0:v]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,boxblur=24:5,eq=brightness=-0.15[bg];"
                        "[0:v]scale=-2:720[fg];[bg][fg]overlay=(W-w)/2:0", "-frames:v", "1", "-q:v", "3", wide_jpg], check=True)
    except Exception as e:
        print("yt_post cover make failed:", e); tall = wide_jpg = None
    src = subscribe(local, 1386 - 1 - SUB_H // 2 if hand else 1466)   # the new ending has its follow line higher
    try:
        short = src
        if tall and not own:  # the Short opens on our cover for half a second (the API cannot set a Shorts cover)
            try:
                short = local[:-4] + "-yt.mp4"
                subprocess.run(["bash", os.path.join(os.path.dirname(__file__), "tiktok_copy.sh"), src, tall, short], check=True)
            except Exception as e:
                print("yt_post cover-first copy failed:", e); short = src
        sid = yt_upload.upload(short, title, desc, tags + ["Shorts"])
        if tall:
            try: yt_upload.set_thumbnail(sid, tall)
            except Exception as e: print("yt_post short cover failed:", e)
    except Exception as e:
        print("yt_post short failed for", local, e)
    # BOBOS 22 Dec: also as a normal (long-form) video, so both kinds count towards monetisation.
    # A 16:9 frame is never a Short: the vertical video sits in the middle of a blurred copy of itself.
    wide = local[:-4] + "-wide.mp4"
    try:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-filter_complex",
                        "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=28:6,eq=brightness=-0.12[bg];"
                        "[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p[v]",
                        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
                        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", wide], check=True)
        vid = yt_upload.upload(wide, title.replace(" #Shorts", ""), desc.replace(" #Shorts", ""), tags)
        try:
            yt_upload.set_thumbnail(vid, wide_jpg)
        except Exception as e:
            print("yt_post cover failed (custom thumbnails need a verified channel):", e)
    except Exception as e:
        print("yt_post video failed for", local, e)
