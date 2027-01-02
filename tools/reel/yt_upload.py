"""Kora247 Shorts Uploader - uploads one of our own rendered news videos to our own
YouTube channel (Kora247, @kora247online) as a Short.

Runs inside our GitHub Actions workflow (reels.yml) right after the video is rendered.
Auth: OAuth 2.0 refresh token of the channel owner (scope youtube.upload), stored as
GitHub repository secrets YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.
API calls: 1 x videos.insert per video (about 3-4 per day). Nothing else is read or stored.

Usage: python3 yt_upload.py VIDEO.mp4 "Title" "Description" [tag1,tag2,...]
"""
import json, os, sys, urllib.parse, urllib.request

TOKEN_URL = "https://oauth2.googleapis.com/token"
UPLOAD_URL = "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status"


def access_token():
    data = urllib.parse.urlencode({
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    with urllib.request.urlopen(urllib.request.Request(TOKEN_URL, data=data), timeout=30) as r:
        return json.load(r)["access_token"]


# Names searched for in the title and the caption; (found in the text, tag written).
NAMES = ["الأهلي", "الزمالك", "بيراميدز", "الإسماعيلي", "المصري البورسعيدي", "الاتحاد السكندري", "سيراميكا", "سموحة", "غزل المحلة",
         "المقاولون العرب", "مودرن سبورت", "البنك الأهلي", "زد", "إنبي", "بتروجت", "طلائع الجيش", "الجونة", "حرس الحدود", "وادي دجلة", "كهرباء الإسماعيلية",
         "منتخب مصر", "محمد صلاح", "عمر مرموش", "إمام عاشور", "مروان عطية", "تريزيجيه", "زيزو", "حسين الشحات", "محمد الشناوي", "سامي قمصان", "قمصان",
         "ليفربول", "مانشستر سيتي", "مانشستر يونايتد", "آرسنال", "تشيلسي", "ليدز", "إيفرتون", "برشلونة", "ريال مدريد", "أتلتيكو مدريد", "بايرن ميونخ",
         "يوفنتوس", "ميلان", "إنتر", "نابولي", "باريس سان جيرمان", "الدوري المصري", "كأس مصر", "كأس الرابطة", "السوبر المصري", "دوري أبطال أفريقيا",
         "الكونفدرالية", "دوري أبطال أوروبا", "الدوري الإنجليزي", "الدوري الإسباني", "الدوري الإيطالي", "الدوري الألماني", "الدوري الفرنسي",
         "الانتقالات", "كرة السلة", "الكرة النسائية"]


def video_tags(title, description, tags):
    """Tags of THIS video (BOBOS, 2 Jan 2027): its hashtags, the clubs, players and competitions named in it, then the channel's own.
    A club that is not in the video is never a tag. YouTube allows 500 characters in all (a tag with a space counts 2 more)."""
    import re
    text = " " + re.sub(r"https?://\S+", " ", title + " \n " + description) + " "
    has = lambda n: re.search(r"(?<![\w])[وفبل]?" + re.escape(n) + r"(?![\w])", text.replace("_", " "))
    out = [h.replace("_", " ") for h in re.findall(r"#(\w+)", text)] + [n for n in NAMES if has(n)]
    out += [t for t in tags if t not in NAMES or has(t)]
    out += ["Kora247", "كورة 247", "الكرة المصرية", "أخبار الكرة المصرية", "كرة القدم", "أخبار الرياضة", "Egyptian football"]
    good, used, seen = [], 0, set()
    for t in out:
        n = len(t) + (2 if " " in t else 0) + 1
        if t.lower() in seen or len(t) < 2 or used + n > 480: continue
        seen.add(t.lower()); good.append(t); used += n
    return good


def upload(path, title, description, tags):
    tags = video_tags(title, description, tags)
    print("tags:", " | ".join(tags))
    tok = access_token()
    meta = {
        "snippet": {"title": title[:100], "description": description[:4900], "tags": tags,
                    "categoryId": "17", "defaultLanguage": "ar", "defaultAudioLanguage": "ar"},       # 17 = Sports
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False,
                   "containsSyntheticMedia": bool(os.environ.get("YT_AI"))},
    }
    size = os.path.getsize(path)
    # 1) start a resumable upload session
    req = urllib.request.Request(UPLOAD_URL, data=json.dumps(meta).encode(), method="POST", headers={
        "Authorization": "Bearer " + tok, "Content-Type": "application/json; charset=UTF-8",
        "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    with urllib.request.urlopen(req, timeout=60) as r:
        session = r.headers["Location"]
    # 2) send the video bytes
    with open(path, "rb") as f:
        req = urllib.request.Request(session, data=f.read(), method="PUT", headers={
            "Authorization": "Bearer " + tok, "Content-Type": "video/mp4", "Content-Length": str(size)})
    with urllib.request.urlopen(req, timeout=600) as r:
        video = json.load(r)
    print("uploaded: https://youtube.com/shorts/" + video["id"])
    return video["id"]


def set_thumbnail(video_id, jpg):
    """Custom cover (1280x720 JPEG, under 2 MB). Needs a channel with custom thumbnails allowed (phone-verified)."""
    tok = access_token()
    data = open(jpg, "rb").read()
    req = urllib.request.Request("https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId=" + video_id,
                                 data=data, method="POST", headers={"Authorization": "Bearer " + tok, "Content-Type": "image/jpeg"})
    with urllib.request.urlopen(req, timeout=60) as r:
        r.read()
    print("thumbnail set for", video_id)


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    tags = sys.argv[4].split(",") if len(sys.argv) > 4 else ["Kora247", "الكرة المصرية"]
    upload(sys.argv[1], sys.argv[2], sys.argv[3], tags)
