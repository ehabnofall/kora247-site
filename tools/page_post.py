"""One picture post on the 3 Kora247 Facebook pages (BOBOS's order only): tools/posts/<name>.jpg + <name>.txt.  python3 tools/page_post.py <name>
Skips a page that already has a post with the same first line (last 50 posts)."""
import os, sys, time, urllib.error
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, 'reel')]
import fbpages, ig_post as I, push_live as P
n = sys.argv[1]; t = open(f'{H}/posts/{n}.txt', encoding='utf-8').read().strip(); P.LEAD = '\n\nالكورة كلها هنا 👇 '; bad = 0
U = open(f'{H}/posts/{n}.url').read().strip() if os.path.exists(f'{H}/posts/{n}.url') else P.SITE + '/'   # an article has its own link
if U != P.SITE + '/': P.LEAD = '\n\nاقرأ المقال كاملًا 👇 '
# the picture post is told from the ad's reel (same first line) by its last lines
find = lambda pg, tk: [(x['id'], x['created_time']) for x in I.call(pg + '/published_posts', dict(fields='id,message,created_time', limit=50, access_token=tk)).get('data', []) if (x.get('message') or '').startswith(t[:150])]
for i, (pg, tk) in enumerate([(fbpages.MAIN, os.environ['FACEBOOK_PAGE_TOKEN'].strip())] + fbpages.extra()):
    try:
        if find(pg, tk): print(pg, 'already there', find(pg, tk)); continue
        print(pg, 'post', P.fb_send(tk, t, U, f'{H}/posts/{n}.jpg', page=pg), flush=True); time.sleep(15); print(pg, 'now', find(pg, tk), flush=True)
    except urllib.error.HTTPError as e: bad = 1; print(pg, 'FAILED', e.code, flush=True)
    except (Exception, SystemExit) as e: bad = 1; print(pg, 'FAILED', str(e)[:200], flush=True)
# <name>.ig = also a feed picture on Instagram (31 Dec 2026)
if os.path.exists(f'{H}/posts/{n}.ig'):
    pic = f'{n}-ig' if os.path.exists(f'{H}/posts/{n}-ig.jpg') else n   # Instagram refuses a picture taller than 4:5
    try:
        tk = os.environ['IG_TOKEN'].strip(); ig = I.call(I.PAGE, dict(fields='instagram_business_account', access_token=tk))['instagram_business_account']['id']
        old = [x['permalink'] for x in I.call(ig + '/media', dict(fields='caption,permalink', limit=30, access_token=tk)).get('data', []) if (x.get('caption') or '').startswith(t[:150])]
        if old: print('instagram already there', old)
        else:
            c = I.call(ig + '/media', dict(image_url=f'https://raw.githubusercontent.com/{I.REPO}/{os.environ["GITHUB_SHA"]}/tools/posts/{pic}.jpg', caption=t, access_token=tk), post=True)['id']
            for _ in range(20):
                if I.call(c, dict(fields='status_code', access_token=tk)).get('status_code') == 'FINISHED': break
                time.sleep(4)
            m = I.call(ig + '/media_publish', dict(creation_id=c, access_token=tk), post=True)['id']; print('instagram ok', m, I.call(m, dict(fields='permalink', access_token=tk)).get('permalink'), flush=True)
    except urllib.error.HTTPError as e: bad = 1; print('instagram FAILED', e.code, flush=True)
    except (Exception, SystemExit) as e: bad = 1; print('instagram FAILED', type(e).__name__, flush=True)
sys.exit(bad)
