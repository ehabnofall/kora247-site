"""Post the reels just made to Instagram (kora247_online) as Reels through the Instagram Graph API.

Runs in .github/workflows/reels.yml right after the videos are pushed to the "reels" branch (public URL).
Needs the GitHub secret IG_TOKEN: a long-lived token with instagram_basic + instagram_content_publish
(made in the Graph API Explorer, app "kora247 Posts"). Without it the step does nothing.
Usage: python3 ig_post.py <commit sha on branch reels> <file on that commit> <reel mp4 with its .json beside it> [...]
"""
import json, os, sys, time, urllib.parse, urllib.request

G = 'https://graph.facebook.com/v21.0/'
PAGE = '1467601473107029'
REPO = os.environ.get('GITHUB_REPOSITORY', 'ehabnofall/kora247-site')


def call(path, params, post=False):
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(G + path + ('' if post else '?' + data.decode()), data=data if post else None, method='POST' if post else 'GET')
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        raise SystemExit(f'ig_post: {path} -> {e.code} {e.read().decode()[:300]}')


def reel(token, ig, url, caption, cover=None):
    p = dict(media_type='REELS', video_url=url, caption=caption[:2200], share_to_feed='true', access_token=token)
    if cover:
        p['cover_url'] = cover  # our cover in BOBOS's look (cover-latest.jpg on branch reels)
    c = call(f'{ig}/media', p, post=True)['id']
    for _ in range(60):  # up to ~10 minutes for Instagram to fetch and process the video
        st = call(c, dict(fields='status_code,status', access_token=token))
        if st.get('status_code') == 'FINISHED':
            return call(f'{ig}/media_publish', dict(creation_id=c, access_token=token), post=True)
        if st.get('status_code') in ('ERROR', 'EXPIRED'):
            raise SystemExit(f'ig_post: processing failed {st}')
        time.sleep(10)
    raise SystemExit('ig_post: still processing after 10 minutes')


def main():
    token = os.environ.get('IG_TOKEN', '').strip()
    if not token:
        print('ig_post: no IG_TOKEN secret, skipped'); return
    ig = call(PAGE, dict(fields='instagram_business_account', access_token=token)).get('instagram_business_account', {}).get('id')
    if not ig:
        raise SystemExit('ig_post: the page has no linked Instagram account')
    sha, pairs = sys.argv[1], sys.argv[2:]
    for i in range(0, len(pairs), 2):
        remote, local = pairs[i], pairs[i + 1]
        try:
            m = json.load(open(local + '.json', encoding='utf-8'))
        except Exception:
            print('ig_post: no caption for', local); continue
        url = f'https://raw.githubusercontent.com/{REPO}/{sha}/{remote}'
        own = remote[:-4] + '-cover.jpg'  # a hand-made video's own cover, else the news cover
        cover = f'https://raw.githubusercontent.com/{REPO}/{sha}/' + (own if os.path.exists(own) else 'cover-latest.jpg')
        try:
            urllib.request.urlopen(urllib.request.Request(cover, method='HEAD'), timeout=30)
        except Exception:
            cover = None
        print('ig_post', remote, 'cover' if cover else 'no cover', reel(token, ig, url, m['caption'], cover))


if __name__ == '__main__':
    main()
