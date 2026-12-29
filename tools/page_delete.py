"""Deletes ONE named post from the 3 Kora247 pages, only after BOBOS said yes: python3 tools/page_delete.py <name in tools/posts>. Finds it by its first line; more than one hit on a page = nothing deleted there."""
import os, sys, urllib.request, urllib.error, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, 'reel')]
import fbpages, ig_post as I
first = open(f'{H}/posts/{sys.argv[1]}.txt', encoding='utf-8').read().strip().split('\n')[0]; bad = 0; assert len(first) > 20
find = lambda pg, tk: [x['id'] for x in I.call(pg + '/published_posts', dict(fields='id,message', limit=25, access_token=tk)).get('data', []) if (x.get('message') or '').startswith(first)]
for pg, tk in [(fbpages.MAIN, os.environ['FACEBOOK_PAGE_TOKEN'].strip())] + fbpages.extra():
    try:
        f = find(pg, tk)
        if len(f) != 1: print(pg, 'found', f, 'nothing deleted', flush=True); bad |= len(f) > 1; continue
        r = urllib.request.Request('https://graph.facebook.com/v21.0/' + f[0], data=b'', headers={'Authorization': 'Bearer ' + tk}, method='DELETE')
        print(pg, f[0], 'deleted', json.load(urllib.request.urlopen(r, timeout=40)).get('success'), 'left', find(pg, tk), flush=True)
    except urllib.error.HTTPError as e: bad = 1; print(pg, 'FAILED', e.code, flush=True)
    except Exception as e: bad = 1; print(pg, 'FAILED', type(e).__name__, flush=True)
sys.exit(bad)
