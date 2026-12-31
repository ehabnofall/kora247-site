"""Post the weekly long video «حصيلة الأسبوع» everywhere (weekly.yml). BOBOS 24 Dec 2026: every Thursday 22:30 Cairo, everywhere like the reels.
Files on branch "reels" (made by gen/weekly): weekly.mp4 (16:9), weekly-tall.mp4 (9:16, whole), weekly-teaser.mp4 (9:16, < 60 s),
weekly-wide.jpg, weekly-cover.jpg, weekly.json {title, short_title, caption, yt_caption, teaser_caption}.
Usage: python3 weekly_post.py <sha> [parts]   parts = youtube,short,facebook,instagram,stories (default all). Run from the folder with the files."""
import json, os, subprocess, sys, time, uuid
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '..')]
import urllib.error, urllib.request
import fbpages, ig_post as I, story_post as ST, yt_upload
sha = sys.argv[1]; parts = (sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else 'youtube,short,facebook,instagram,stories').split(',')
m = json.load(open('weekly.json', encoding='utf-8')); RAW = f'https://raw.githubusercontent.com/{I.REPO}/{sha}/'
TAGS = m.get('tags') or ["Kora247", "الكرة المصرية", "الأهلي", "الزمالك", "الدوري المصري", "حصيلة الأسبوع"]; bad = 0


def fb_video(page, token, mp4, title, desc, thumb):
    """a normal page video (Reels through the API stop at 90 s)"""
    b = uuid.uuid4().hex; body = b''
    for k, v in dict(title=title, description=desc, access_token=token).items():
        body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    for k, f, t in (('thumb', thumb, 'image/jpeg'), ('source', mp4, 'video/mp4')):
        body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{f}"\r\nContent-Type: {t}\r\n\r\n'.encode() + open(f, 'rb').read() + b'\r\n'
    body += f'--{b}--\r\n'.encode()
    with urllib.request.urlopen(urllib.request.Request(f'https://graph-video.facebook.com/v21.0/{page}/videos', data=body, method='POST',
            headers={'Content-Type': 'multipart/form-data; boundary=' + b}), timeout=900) as r:
        return json.load(r).get('id')


def go(name, f):
    global bad
    try: print(name, f(), flush=True)
    except (Exception, SystemExit) as e:
        bad = 1; print(name, 'FAILED', type(e).__name__, str(e)[:300], getattr(e, 'read', lambda: b'')()[:300], flush=True)


def youtube():
    v = yt_upload.upload('weekly.mp4', m['title'], m['yt_caption'], TAGS); go('  thumbnail', lambda: yt_upload.set_thumbnail(v, 'weekly-wide.jpg')); return v


def short():
    # weekly-short.mp4 (gen/weekly/short.py): fast, music only, ends on "link in the comments"
    return yt_upload.upload('weekly-short.mp4', m['short_title'] + ' #Shorts', m.get('short_caption') or m['teaser_caption'] + ' #Shorts', TAGS + ['Shorts'])


def instagram():
    tk = os.environ['IG_TOKEN'].strip(); ig = I.call(I.PAGE, dict(fields='instagram_business_account', access_token=tk))['instagram_business_account']['id']
    return I.reel(tk, ig, RAW + 'weekly-tall.mp4', m['caption'], RAW + 'weekly-cover.jpg')


pages = [(fbpages.MAIN, os.environ.get('FACEBOOK_PAGE_TOKEN', '').strip())] + fbpages.extra()
if 'youtube' in parts: go('YOUTUBE', youtube)
if 'facebook' in parts:
    for p, tk in pages: go('FACEBOOK ' + p, lambda: fb_video(p, tk, 'weekly.mp4', m['title'], m['caption'], 'weekly-wide.jpg'))
if 'instagram' in parts: go('INSTAGRAM', instagram)
if 'short' in parts: go('SHORT', short)
if 'stories' in parts:
    for p, tk in pages: go('STORY ' + p, lambda: ST.facebook(tk, 'weekly-teaser.mp4', p))
    go('STORY instagram', lambda: ST.instagram(os.environ['IG_TOKEN'].strip(), RAW + 'weekly-teaser.mp4'))
cl = next((x for x in parts if x == 'clips' or x.startswith('clips=')), None)  # "clips" = all, "clips=9-16" = these; add "noig"/"onlyig"
if cl:
    lo, hi = ([int(n) for n in cl[6:].split('-')] * 2)[:2] if '=' in cl else (1, 99)
    # a long video cut into story pieces weekly-clip-01..NN.mp4 (up to 30 s each, two digits so they sort), one after the other on every page (BOBOS 31 Dec 2026)
    # Meta stops the app after a few hundred calls an hour (#4, 31 Dec 2026: 8 of 16 pieces went out): max 8 pieces a run, next run an hour later
    for c in sorted(x for x in os.listdir('.') if x.startswith('weekly-clip-') and lo <= int(x[12:-4]) <= hi):
        for p, tk in ([] if 'onlyig' in parts else pages): go(f'STORY {c} {p}', lambda: ST.facebook(tk, c, p))
        if 'noig' not in parts: go(f'STORY {c} instagram', lambda: ST.instagram(os.environ['IG_TOKEN'].strip(), RAW + c))
        time.sleep(15)


def drop(token, i):
    # takes one story down by its id
    for x in ([i] if ':' not in i else [i.split(':')[1], i.replace(':', '_')]):
        try:
            with urllib.request.urlopen(urllib.request.Request(ST.G + x + '?access_token=' + token, method='DELETE'), timeout=60) as r: return json.load(r)
        except urllib.error.HTTPError as e: err = json.load(e).get('error', {}); last = (err.get('code'), (err.get('message') or '')[:160])
    raise RuntimeError(last)


# parts entries "drop=<page>:<story post id>" and "dropig=<media id>": take exactly these stories down (BOBOS's order only)
for x in parts:
    if x.startswith('drop='): go('DROP ' + x[5:], lambda: drop(dict(pages)[x[5:].split(':')[0]], x[5:]))
    if x.startswith('dropig='): go('DROPIG ' + x[7:], lambda: drop(os.environ['IG_TOKEN'].strip(), x[7:]))
sys.exit(bad)
