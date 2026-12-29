"""One picture (1080x1920) as a STORY on the 3 Kora247 pages + Instagram, by BOBOS's order only: tools/posts/<name>-story.jpg.  python3 tools/page_story.py <name> <sha>"""
import json, os, sys, time, urllib.error, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, 'reel')]
import fbpages, ig_post as I
F = f'tools/posts/{sys.argv[1]}-story.jpg'; bad = 0; raw = lambda f: f'https://raw.githubusercontent.com/{I.REPO}/{sys.argv[2]}/{f}'
def fbstory(pg, tk, f):
    import uuid          # the file itself, not its address: Facebook sometimes fails to fetch the address (26 Dec 2026)
    for n in range(4):
        bd = uuid.uuid4().hex; part = lambda k, v: f'--{bd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'
        body = (part('published', 'false') + part('access_token', tk) + f'--{bd}\r\nContent-Disposition: form-data; name="source"; filename="s.jpg"\r\nContent-Type: image/jpeg\r\n\r\n').encode() + open(f, 'rb').read() + f'\r\n--{bd}--\r\n'.encode()
        try:
            with urllib.request.urlopen(urllib.request.Request(I.G + pg + '/photos', data=body, method='POST', headers={'Content-Type': 'multipart/form-data; boundary=' + bd}), timeout=90) as r: p = json.load(r)['id']
            break
        except urllib.error.HTTPError:
            if n == 3: raise
            time.sleep(15)
    return I.call(pg + '/photo_stories', dict(photo_id=p, access_token=tk), post=True)
def igstory(f):
    tk = os.environ['IG_TOKEN'].strip(); ig = I.call(I.PAGE, dict(fields='instagram_business_account', access_token=tk))['instagram_business_account']['id']
    c = I.call(f'{ig}/media', dict(media_type='STORIES', image_url=raw(f), access_token=tk), post=True)['id']
    for _ in range(20):
        if I.call(c, dict(fields='status_code', access_token=tk)).get('status_code') == 'FINISHED': break
        time.sleep(4)
    return I.call(f'{ig}/media_publish', dict(creation_id=c, access_token=tk), post=True)
def go(n, f):
    global bad
    try: r = f(); print(n, 'ok', (r or {}).get('post_id') or (r or {}).get('id'), flush=True)
    except urllib.error.HTTPError as e: bad = 1; print(n, 'FAILED', e.code, flush=True)
    except (Exception, SystemExit) as e: bad = 1; print(n, 'FAILED', type(e).__name__, flush=True)
for pg, tk in [(fbpages.MAIN, os.environ['FACEBOOK_PAGE_TOKEN'].strip())] + fbpages.extra(): go('story ' + pg, lambda: fbstory(pg, tk, F))
go('story instagram', lambda: igstory(F))
sys.exit(bad)
