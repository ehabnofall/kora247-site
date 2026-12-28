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
sys.exit(bad)
