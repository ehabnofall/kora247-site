"""The day before a round of the Egyptian League starts (BOBOS, 26 Dec 2026): the round picture + the league table, both fresh, side by side in one
post on the 3 Facebook pages, and as two stories on the 3 pages + Instagram. (The personal profile has no API: a news run posts it in the Mac Chrome.)
  python3 tools/round_post.py check   -> called by the live job through tools/reel/check.py: starts round_post.yml once, on the eve from 19:00 Cairo
  python3 tools/round_post.py prepare -> writes live/wa/story-round.jpg + story-table.jpg (1080x1920) and marks the round in live/round_post.json
  python3 tools/round_post.py post <sha of that commit>
"""
import datetime as dt, json, os, subprocess, sys, time, urllib.error, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, 'reel')]; os.chdir(os.path.join(H, '..'))
ST = 'live/round_post.json'; NOW = dt.datetime.now(dt.timezone(dt.timedelta(hours=2)))
D = ['الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد']
load = lambda p, z: json.load(open(p, encoding='utf-8')) if os.path.exists(p) else z

def info():
    r = load('live/data.json', {}).get('egypt_round') or {}; ms = sorted(r.get('matches') or [], key=lambda m: (m['date'], m['time']))
    return r.get('num'), ms, (f"{r.get('num')}-{ms[0]['date']}" if ms else None)

def due():
    n, ms, key = info()
    return bool(ms) and dt.date.fromisoformat(ms[0]['date']) - NOW.date() == dt.timedelta(days=1) and NOW.hour >= 19 and key not in load(ST, {}).get('done', {})

def text():
    import push_live as P
    n, ms, _ = info(); day = 'اليوم' if ms[0]['date'] == NOW.date().isoformat() else 'غدًا'; out = [f'📅 مواعيد مباريات الجولة {n} من الدوري المصري، ومعها جدول الترتيب قبل انطلاقها {day}.', '']
    big = [m for m in ms if {m['home'], m['away']} & {'Al Ahly', 'Zamalek SC'}]
    for m in big:
        t = dt.date.fromisoformat(m['date']); h, mi = map(int, m['time'].split(':'))
        out.append(f"⚽ {P.ar(m['home'])} × {P.ar(m['away'])}: {D[t.weekday()]} {h % 12 or 12}:{mi:02d} {'مساءً' if h > 11 else 'صباحًا'}")
    return '\n'.join(out + ['', 'ما توقعاتكم لنتائج الجولة؟ اكتبوها في التعليقات.', '', '#الدوري_المصري #الأهلي #الزمالك'])

def pics():
    w = load('live/wa.json', {}); return ['live/wa/' + x['img'].rsplit('/', 1)[1] for x in (w['round'], w['tables']['egypt'])]

def story(src, out, H=1920, room=1640):
    from PIL import Image, ImageDraw, ImageFilter
    im = Image.open(src).convert('RGB'); bg = Image.linear_gradient('L').resize((1080, H)); bg = Image.composite(Image.new('RGB', bg.size, '#3a0709'), Image.new('RGB', bg.size, '#0b0b0d'), bg)
    g = Image.new('L', (270, 480)); ImageDraw.Draw(g).ellipse((15, -110, 255, 110), fill=150); bg.paste('#b10d14', (0, 0), g.filter(ImageFilter.GaussianBlur(40)).resize(bg.size))
    k = min(1040 / im.width, room / im.height); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    m = Image.new('L', im.size); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 34, fill=255)
    bg.paste(im, ((1080 - im.width) // 2, (H - im.height) // 2), m); bg.save(out, quality=92)

if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'check':
        if due():
            r = subprocess.run(['gh', 'workflow', 'run', 'round_post.yml'], capture_output=True, text=True); print('round post trigger', r.returncode, r.stderr[:200])
    elif a == 'text': print(text(), pics())
    elif a == 'prepare':
        if not due() and os.environ.get('FORCE') != 'true': print('nothing due'); sys.exit()
        n, ms, key = info(); s = load(ST, {'done': {}})
        if key in s['done']: sys.exit('already posted: ' + key)
        for p, o in zip(pics(), ('story-round', 'story-table')): story(p, f'live/wa/{o}.jpg')
        for i, p in enumerate(pics()): story(p, f'/tmp/p{i}.jpg', 2160, 2060)     # 1:2, the shape Facebook gives two pictures side by side: nothing is cut off
        s['done'][key] = NOW.strftime('%Y-%m-%d %H:%M'); s['profile'] = key; json.dump(s, open(ST, 'w', encoding='utf-8'), ensure_ascii=False); open('/tmp/go', 'w').write(key)
    elif a == 'repost':      # BOBOS's order only: takes this round's post down on each page (exactly one, by its first words) and posts it again; no stories
        import fbpages, ig_post as I, push_live as P
        P.LEAD = '\n\nكل المواعيد والنتائج 👇 '; n, ms, _ = info(); head = f'📅 مواعيد مباريات الجولة {n} '; bad = 0
        for i, p in enumerate(pics()): story(p, f'/tmp/p{i}.jpg', 2160, 2060)
        find = lambda pg, tk: [x for x in I.call(pg + '/published_posts', dict(fields='id,message,created_time', limit=50, access_token=tk)).get('data', []) if (x.get('message') or '').startswith(head)]
        for pg, tk in [(fbpages.MAIN, os.environ['FACEBOOK_PAGE_TOKEN'].strip())] + fbpages.extra():
            try:
                old = find(pg, tk); print(pg, 'found', [(x['id'], x['created_time']) for x in old], flush=True)
                if len(old) != 1: raise RuntimeError('not exactly one old post: nothing touched')
                with urllib.request.urlopen(urllib.request.Request(I.G + old[0]['id'] + '?access_token=' + tk, method='DELETE'), timeout=60) as r: print(pg, 'deleted', json.load(r).get('success'), flush=True)
                time.sleep(5); print(pg, 'post', P.fb_send(tk, text(), P.SITE + '/league.html', ['/tmp/p0.jpg', '/tmp/p1.jpg'], page=pg), flush=True)
                time.sleep(20); print(pg, 'now', [(x['id'], x['created_time']) for x in find(pg, tk)], flush=True)
            except urllib.error.HTTPError as e: bad = 1; er = json.load(e).get('error', {}); print(pg, 'FAILED', er.get('code'), (er.get('message') or '')[:160], flush=True)
            except (Exception, SystemExit) as e: bad = 1; print(pg, 'FAILED', str(e)[:200], flush=True)
        sys.exit(bad)
    elif a == 'post':
        import fbpages, ig_post as I, push_live as P
        sha = sys.argv[2]; t = text(); im = ['/tmp/p0.jpg', '/tmp/p1.jpg']; bad = 0; P.LEAD = '\n\nكل المواعيد والنتائج 👇 '; S = ['live/wa/story-round.jpg', 'live/wa/story-table.jpg']
        def go(n, f):
            global bad
            try: print(n, f(), flush=True)
            except (Exception, SystemExit) as e: bad = 1; print(n, 'FAILED', e, getattr(e, 'read', lambda: b'')()[:200], flush=True)
        raw = lambda f: f'https://raw.githubusercontent.com/{I.REPO}/{sha}/{f}'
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
        pages = [(fbpages.MAIN, os.environ['FACEBOOK_PAGE_TOKEN'].strip())] + fbpages.extra(); redo = os.environ.get('REDO', '').strip()
        if redo:      # "page:round,page:table" = only these page stories (one that failed)
            for x in redo.split(','):
                pg, w = x.strip().split(':'); go('redo story ' + x, lambda: fbstory(pg, dict(pages)[pg], f'live/wa/story-{w}.jpg'))
            sys.exit(bad)
        for i, (pg, tk) in enumerate(pages):
            if i: time.sleep(60)
            go('post ' + pg, lambda: P.fb_send(tk, t, P.SITE + '/league.html', im, page=pg))
            for f in S: go('story ' + pg + ' ' + f[14:], lambda: fbstory(pg, tk, f))
        for f in S: go('story instagram ' + f[14:], lambda: igstory(f))
        sys.exit(bad)
