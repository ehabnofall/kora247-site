"""Post one ready mp4 (max 60 s) as a Story on the Facebook page + Instagram. Used by post_reel.yml with story=yes.
Usage: python3 story_post.py <commit sha on branch reels> <mp4 name on that commit, also present locally>"""
import json, os, sys, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ig_post as I

G = 'https://graph.facebook.com/v21.0/'


def facebook(token, mp4, page=None):
    pg = page or I.PAGE
    st = I.call(pg + '/video_stories', dict(upload_phase='start', access_token=token), post=True)
    blob = open(mp4, 'rb').read()
    req = urllib.request.Request(st['upload_url'], data=blob, method='POST', headers={
        'Authorization': 'OAuth ' + token, 'offset': '0', 'file_size': str(len(blob)), 'Content-Type': 'application/octet-stream'})
    with urllib.request.urlopen(req, timeout=300) as r: r.read()
    return I.call(pg + '/video_stories', dict(upload_phase='finish', video_id=st['video_id'], access_token=token), post=True)


def instagram(token, url):
    ig = I.call(I.PAGE, dict(fields='instagram_business_account', access_token=token))['instagram_business_account']['id']
    c = I.call(f'{ig}/media', dict(media_type='STORIES', video_url=url, access_token=token), post=True)['id']
    for _ in range(25):
        time.sleep(20)  # few status calls: every one counts for Meta's hourly limit
        st = I.call(c, dict(fields='status_code,status', access_token=token))
        if st.get('status_code') == 'FINISHED':
            return I.call(f'{ig}/media_publish', dict(creation_id=c, access_token=token), post=True)
        if st.get('status_code') in ('ERROR', 'EXPIRED'): raise SystemExit(f'story: processing failed {st}')
    raise SystemExit('story: still processing after 10 minutes')


if __name__ == '__main__':
    sha, f = sys.argv[1:3]; bad = 0
    jobs = [('facebook story', lambda: facebook(os.environ['FACEBOOK_PAGE_TOKEN'], f)),
                     ('instagram story', lambda: instagram(os.environ['IG_TOKEN'].strip(), f'https://raw.githubusercontent.com/{I.REPO}/{sha}/{f}'))]
    if os.environ.get('STORY') == 'facebook':  # the 3 Facebook pages, no Instagram
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import fbpages
        jobs = jobs[:1] + [('facebook story ' + pid, lambda pid=pid, tk=tk: facebook(tk, f, pid)) for pid, tk in fbpages.extra()]
    for name, go in jobs:
        try: print(name, go())
        except (Exception, SystemExit) as e: print(name, 'FAILED', e); bad = 1
    sys.exit(bad)
