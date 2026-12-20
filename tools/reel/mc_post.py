"""Post the reels just made to YouTube Shorts, Instagram Reels and TikTok through Metricool (brand Kora247).

Runs in .github/workflows/reels.yml right after the videos are pushed to the "reels" branch.
Facebook is NOT posted here: make_reel.py already posts it through the Graph API.

Needs the GitHub secret METRICOOL_TOKEN (Metricool > Account settings > API). Without it the step does nothing.
Usage: python3 mc_post.py <commit sha on branch reels> <file on that commit> <reel mp4 with its .json beside it> [...]
"""
import datetime as dt, json, os, sys, urllib.request

BLOG, USER = '9075302', '7237068'
API = f'https://app.metricool.com/api/v2/scheduler/posts?blogId={BLOG}&userId={USER}'
REPO = os.environ.get('GITHUB_REPOSITORY', 'ehabnofall/kora247-site')


def post(token, url, caption, title):
    when = (dt.datetime.utcnow() + dt.timedelta(hours=2, minutes=4)).strftime('%Y-%m-%dT%H:%M:00')  # Cairo/Helsinki +02:00
    body = dict(
        publicationDate=dict(dateTime=when, timezone='Europe/Helsinki'), text=caption, media=[url], autoPublish=True, draft=False,
        providers=[dict(network='youtube'), dict(network='instagram'), dict(network='tiktok')],
        youtubeData=dict(title=title, type='short', privacy='public', category='SPORTS', madeForKids=False),
        instagramData=dict(type='REEL', showReelOnFeed=True),
        tiktokData=dict(privacyOption='PUBLIC_TO_EVERYONE', title=title))
    req = urllib.request.Request(API, data=json.dumps(body, ensure_ascii=False).encode(), method='POST',
                                 headers={'X-Mc-Auth': token, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, r.read().decode()[:300]


def main():
    token = os.environ.get('METRICOOL_TOKEN', '').strip()
    if not token:
        print('mc_post: no METRICOOL_TOKEN secret, skipped'); return
    sha, pairs = sys.argv[1], sys.argv[2:]
    for i in range(0, len(pairs), 2):
        remote, local = pairs[i], pairs[i + 1]
        try:
            m = json.load(open(local + '.json', encoding='utf-8'))
        except Exception:
            print('mc_post: no caption for', local); continue
        url = f'https://raw.githubusercontent.com/{REPO}/{sha}/{remote}'
        try:
            print('mc_post', remote, *post(token, url, m['caption'], m['title']))
        except Exception as e:
            print('mc_post FAILED', remote, e, getattr(e, 'read', lambda: b'')().decode()[:300])


if __name__ == '__main__':
    main()
