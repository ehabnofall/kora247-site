"""Make a Kora247 news-roundup Reel (vertical 1080x1920 MP4) and, with --post, publish it as a Facebook Reel.
Usage: python3 tools/reel/make_reel.py SLOT [--post] [--crests DIR] [--now ISO]
SLOT = morning | noon | evening.  Reads reels.json (built by legal.py on every publish).
State of posted reels: live/reels.json {"done": {"YYYY-MM-DD": [slots]}}."""
import json, os, sys, subprocess, datetime as dt, time, urllib.request, urllib.parse, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CAIRO = dt.timezone(dt.timedelta(hours=2))
PAGE = "1467601473107029"
SLOTS = {  # title, window start (hour, minute, days back)
    'morning': ('الصباح', (23, 30, 1)),
    'noon': ('الظهيرة', (11, 0, 0)),
    'evening': ('اليوم', (0, 0, 0)),  # BOBOS 20 Dec: evening reel = «حصيلة اليوم», the whole day, posted on all four networks
}
DAYS = ['الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد']
MONTHS = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
FPS = 30


def pick(slot, now, crest_dir, max_items=6):
    h, m, back = SLOTS[slot][1]
    start = (now - dt.timedelta(days=back)).replace(hour=h, minute=m, second=0, microsecond=0)
    items = json.load(open(os.path.join(ROOT, 'reels.json'), encoding='utf-8'))
    win = [a for a in items if start <= dt.datetime.fromisoformat(a['time']) <= now]

    # BOBOS 21 Dec 2026: the Mohamed Mounir death story must LEAD the noon reel (and any reel of that day).
    # PIN_IDS: substring match on the story id; a pinned story is always first and always included.
    PIN_IDS = ('mounir',)
    pins = [a for a in win if any(k in a['id'] for k in PIN_IDS)]
    if pins and now.date().isoformat() == '2026-12-21':
        win = [a for a in win if a not in pins]
    else:
        pins = []

    def rank(a):
        r = 0
        if a.get('hero'): r -= 100
        if a.get('club') in ('ahly', 'zamalek'): r -= 50
        if a.get('section') in ('national', 'pros'): r -= 20
        return (r, -dt.datetime.fromisoformat(a['time']).timestamp())
    win.sort(key=rank)
    win = pins + win
    # BOBOS 24 Dec: the last 6 important stories in every reel. At most 2 per club first, so the reel is varied;
    # a short window is filled with the newest older stories that were not in an earlier reel.
    def take(pool, cap):
        for a in pool:
            if len(sel) >= max_items: return
            c = a.get('club') or ''
            if a in sel or (cap and c and sum(x.get('club') == c for x in sel) >= cap): continue
            sel.append(a)
    sel = []
    take(win, 2); take(win, 0)
    if len(win) >= 2 and len(sel) < max_items:
        try:  # videos/videos.json = every reel already made, with its stories (tools/reel/archive.py)
            v = json.load(open(os.path.join(ROOT, 'videos', 'videos.json'), encoding='utf-8'))
            used = {x['id'] for r in (v if isinstance(v, list) else list(v.values())[0]) for x in r.get('items', [])}
        except Exception as e: print('used stories:', e); used = set()
        old = [a for a in items if dt.datetime.fromisoformat(a['time']) < start and a['id'] not in used
               and now - dt.datetime.fromisoformat(a['time']) < dt.timedelta(hours=26)]
        old.sort(key=rank); take(old, 2)
    out = []
    for a in sel:
        cr = [os.path.join(crest_dir, c + '.png') for c in a.get('clubs', [])]
        cr = ['file://' + c for c in cr if os.path.exists(c)]
        out.append(dict(a, crests=cr))
    return out


def matches_today(now, crest_dir, n=2):
    """the finished matches of the day with their numbers (live/matches, tools/match_data.py) for the evening round-up (BOBOS 27 Dec 2026): Ahly / Zamalek / Egypt first, then Pyramids; at most n"""
    D = os.path.join(ROOT, 'live', 'matches'); out = []
    try:
        cm = json.load(open(os.path.join(ROOT, 'tools', 'crest_map.json'), encoding='utf-8'))
        ix = json.load(open(os.path.join(D, 'index.json'), encoding='utf-8'))
    except Exception as e:
        print('reel: no match numbers', e); return []
    def rk(m): t = {m['h'], m['a']}; return 0 if t & {'Al Ahly', 'Zamalek SC', 'Egypt'} else 1 if 'Pyramids FC' in t else 9
    day = [m for m in ix if m['st'] in ('FT', 'AET', 'PEN') and dt.datetime.fromtimestamp(m['ts'], CAIRO).date() == now.date() and rk(m) < 9]
    for m in sorted(day, key=rk)[:n]:
        o = json.load(open(os.path.join(D, '%s.json' % m['id']), encoding='utf-8')); s = o['s']
        rows = [[lab, s[k][0], s[k][1], u] for k, lab, u in (('pos', 'الاستحواذ', '%'), ('sh', 'التسديدات', ''), ('on', 'على المرمى', ''), ('co', 'الركنيات', ''), ('pa', 'التمريرات الصحيحة', ''), ('fo', 'الأخطاء', '')) if k in s]
        cr = [os.path.join(crest_dir, str(cm.get(x)) + '.png') for x in (o['ha'], o['aa'])]
        cr = [c if os.path.exists(c) else os.path.join(ROOT, 'assets', 'clubs', os.path.basename(c)) for c in cr]
        if len(rows) < 4 or not all(os.path.exists(c) for c in cr): continue
        kit = [k if k != '#444' else ('#e9ebf0', '#5a606d')[i] for i, k in enumerate(o['kit'])]
        out.append(dict(tag='أرقام المباراة', ha=o['ha'], aa=o['aa'], gh=o['gh'], ga=o['ga'], kit=kit, rows=rows, crests=['file://' + c for c in cr]))
    return out


def render(data, out_mp4, page='reel.html'):
    from playwright.sync_api import sync_playwright
    open(os.path.join(HERE, 'data.js'), 'w', encoding='utf-8').write('window.DATA=' + json.dumps(data, ensure_ascii=False) + ';')
    tmp = out_mp4 + '.tmp.mp4'
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=['--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto('file://' + os.path.join(HERE, page))
        pg.wait_for_timeout(1500)
        pg.evaluate("Promise.all(['900 130px C','700 42px C'].map(f=>document.fonts.load(f,'الزمالك kora'))).then(()=>document.fonts.ready).then(()=>1)")
        pg.wait_for_timeout(300)
        bad = pg.evaluate("[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src)")
        if bad: print('reel: images not loaded', bad)
        pg.evaluate('fit()')
        total = pg.evaluate('TOTAL'); segs = pg.evaluate('SEGS')
        # match-day clock: one tick each time the minute hand passes a 30-degree mark, a bell when it stops
        ticks = pg.evaluate("""(()=>{if(typeof SEG==='undefined'||!SEG.S5)return [];const a=SEG.S5[0],out=[];let last=0;
          for(let lt=.25;lt<=1.16;lt+=.002){const n=Math.floor(eio(p(lt,.25,1.15))*24);if(n>last){out.push(a+lt);last=n;}}return out;})()""")
        n = int(total * FPS)
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f'render({i / FPS})')
            ff.stdin.write(pg.screenshot(type='jpeg', quality=90))
        ff.stdin.close(); rc = ff.wait(); b.close()
    if rc: raise SystemExit('ffmpeg failed')
    wav = out_mp4 + '.wav'
    audio(total, segs, wav, ticks)
    # BOBOS 20 Dec 2026: the Kora247 identity sound closes EVERY reel (assets/sounds/outro-kora247.mp3, ~4 s)
    outro = os.path.join(ROOT, 'assets', 'sounds', 'outro-kora247.mp3')
    if os.path.exists(outro):
        st = max(0.0, total - 4.05)
        mixed = wav + '.mix.wav'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-i', outro, '-filter_complex',
                        f"[0:a]aformat=sample_rates=44100:channel_layouts=stereo,afade=t=out:st={st:.2f}:d=0.4[b];"
                        f"[1:a]aformat=sample_rates=44100:channel_layouts=stereo,adelay={int(st*1000)}|{int(st*1000)}[o];"
                        f"[b][o]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]",
                        '-map', '[a]', mixed], check=True)
        os.replace(mixed, wav)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k',
                    '-shortest', '-movflags', '+faststart', out_mp4], check=True)
    os.remove(tmp); os.remove(wav)
    return total


# ---------------- original sound (no copyrighted music) ----------------
SR = 44100
def _lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    try:
        from scipy.signal import lfilter
        return lfilter([1 - a], [1, -a], x)
    except Exception:
        y = np.zeros_like(x); s = 0.
        for k in range(len(x)): s = (1 - a) * x[k] + a * s; y[k] = s
        return y


def audio(total, segs, path, ticks=()):
    rng = np.random.default_rng(7)
    n = int(SR * total); t = np.arange(n) / SR; out = np.zeros(n)
    def add(sig, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if i < n: out[i:j] += g * sig[:j - i]
    def X(L): return np.arange(int(L * SR)) / SR
    def kick():
        x = X(.45); f = 45 + 110 * np.exp(-x * 30); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 7)
    def boom():
        x = X(1.6); f = 38 + 60 * np.exp(-x * 8); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 2.2)
        return np.tanh(1.6 * (s + _lp(rng.normal(0, 1, len(x)), 900) * np.exp(-x * 6) * 1.2))
    def hat():
        x = X(.06); w = rng.normal(0, 1, len(x)); return (w - _lp(w, 6000)) * np.exp(-x * 70)
    def clap():
        x = X(.25); w = rng.normal(0, 1, len(x)); w = _lp(w, 4000) - _lp(w, 900)
        return w * (np.exp(-x * 22) + 0.6 * np.exp(-np.maximum(0, x - .012) * 30) * (x > .012))
    def whoosh(L=.6):
        x = X(L); w = rng.normal(0, 1, len(x)); y = np.zeros_like(w); ch = 512
        for i in range(0, len(w), ch):
            fc = 300 + 5000 * i / len(w); seg = w[i:i + ch]; y[i:i + ch] = _lp(seg, fc) - _lp(seg, fc * .35)
        return y * np.sin(np.pi * np.linspace(0, 1, len(x))) ** 2 * 3
    def shimmer():
        x = X(2.0)
        return sum(np.sin(2 * np.pi * f * x + i) * np.exp(-x * (1.5 + i * .3)) for i, f in enumerate([1318.5, 1760, 2217, 2637])) * np.minimum(1, x / .01) * .25
    pad = sum(np.sin(2 * np.pi * f * t) * g for f, g in [(55, .5), (110, .35), (130.81, .18), (164.81, .15), (220, .08)])
    pad *= (0.55 + 0.45 * np.sin(2 * np.pi * t * 0.25)) * np.minimum(1, t / 1.0) * np.minimum(1, (total - t) / 1.2)
    out += _lp(pad, 700) * 0.22
    beat = 0.48; ends = segs[-1][0]
    cuts = [s[0] for s in segs[1:]]
    for k in np.arange(0.4, ends, beat):
        if any(c - .35 < k < c + .1 for c in cuts): continue
        add(kick(), k, .9); add(hat(), k + beat / 2, .22)
    for k in np.arange(0.4 + beat, ends, beat * 2): add(clap(), k, .32)
    for c in cuts: add(whoosh(.6), c - .4, .55); add(boom(), c + .2, .7)
    add(boom(), .35, .75); add(shimmer(), ends + .6, 1.0)
    def tick(hi):
        x = X(.05); w = rng.normal(0, 1, len(x)); w = w - _lp(w, 2500)
        return (w * .6 + np.sin(2 * np.pi * (3200 if hi else 2400) * x)) * np.exp(-x * 140)
    def bell():
        x = X(1.4)
        return sum(np.sin(2 * np.pi * f * x) * g * np.exp(-x * d) for f, g, d in [(880, 1, 3), (1760, .5, 5), (2640, .25, 7), (1318.5, .3, 4)])
    for i, k in enumerate(ticks): add(tick(i % 2 == 0), k, .55)
    if ticks: add(bell(), ticks[-1] + .03, .5)
    out = np.tanh(out * 1.2); out /= np.max(np.abs(out)) * 1.12
    pcm = (np.stack([out, out], 1) * 32767).astype('<i2')
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()


def meta(mp4, caption, title, items=None):
    # caption + title beside the video, for tools/reel/mc_post.py (YouTube, Instagram, TikTok through Metricool)
    # items = the stories in the video, for its page on the site (tools/reel/archive.py)
    json.dump(dict(caption=caption, title=title[:95], items=[dict(id=a['id'], title=a['title']) for a in (items or [])]),
              open(mp4 + '.json', 'w', encoding='utf-8'), ensure_ascii=False)


# ---------------- Facebook Reels upload ----------------
def _post(url, fields, headers=None, data=None):
    body = data if data is not None else urllib.parse.urlencode(fields).encode()
    req = urllib.request.Request(url, data=body, method='POST', headers=headers or {})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read().decode() or '{}')


def make_cover(slot, day, out_jpg):
    """the cover in BOBOS's look (tools/reel/cover.py) for this reel: أخبار الصباح / أخبار الظهيرة / حصيلة اليوم + date"""
    import subprocess
    try:
        subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cover.py'), slot, day, out_jpg],
                       check=True, timeout=180)
        return out_jpg if os.path.exists(out_jpg) else None
    except Exception as e:
        print('cover failed', e); return None


def fb_cover(token, vid, jpg):
    """set the reel's cover on Facebook (POST /{video}/thumbnails, is_preferred). Never fails the post."""
    import time, uuid
    for i in range(6):  # Facebook needs the video processed first
        time.sleep(20)
        try:
            b = uuid.uuid4().hex
            body = (f'--{b}\r\nContent-Disposition: form-data; name="is_preferred"\r\n\r\ntrue\r\n'
                    f'--{b}\r\nContent-Disposition: form-data; name="access_token"\r\n\r\n{token}\r\n'
                    f'--{b}\r\nContent-Disposition: form-data; name="source"; filename="cover.jpg"\r\nContent-Type: image/jpeg\r\n\r\n').encode() \
                + open(jpg, 'rb').read() + f'\r\n--{b}--\r\n'.encode()
            r = _post(f'https://graph.facebook.com/v21.0/{vid}/thumbnails', None,
                      headers={'Content-Type': 'multipart/form-data; boundary=' + b}, data=body)
            print('facebook cover set', vid, r); return True
        except urllib.error.HTTPError as e:
            print('facebook cover try', i + 1, e.code, e.read().decode()[:200])
        except Exception as e:
            print('facebook cover try', i + 1, e)
    return False


def fb_reel(token, mp4, caption, cover=None, page=None):
    """page=None: the main page, then the same reel on every extra page (tools/fbpages.py)."""
    pg = page or PAGE
    st = _post(f'https://graph.facebook.com/v21.0/{pg}/video_reels', {'upload_phase': 'start', 'access_token': token})
    vid = st['video_id']
    blob = open(mp4, 'rb').read()
    _post(st.get('upload_url') or f'https://rupload.facebook.com/video-upload/v21.0/{vid}', None,
          headers={'Authorization': 'OAuth ' + token, 'offset': '0', 'file_size': str(len(blob)), 'Content-Type': 'application/octet-stream'}, data=blob)
    fin = _post(f'https://graph.facebook.com/v21.0/{pg}/video_reels',
                {'upload_phase': 'finish', 'video_id': vid, 'video_state': 'PUBLISHED', 'description': caption, 'access_token': token})
    if cover:
        fb_cover(token, vid, cover)
    if page is None:
        try:
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
            import fbpages
            for i, (pid, tk) in enumerate(fbpages.extra()):
                time.sleep(fbpages.STAGGER)   # each page a few minutes after the one before
                try:
                    print('facebook reel (extra page)', pid, fb_reel(tk, mp4, caption, cover, page=pid))
                except Exception as e:
                    print('facebook reel failed on extra page', pid, e)
        except Exception as e:
            print('fbpages:', e)
    return vid, fin


def main():
    args = sys.argv[1:]
    slot = args[0]
    if slot == 'matchday':
        import matchday
        return matchday.main(args)
    crest_dir = os.path.abspath(args[args.index('--crests') + 1] if '--crests' in args else os.path.join(ROOT, '..', 'gen', 'club_logos'))
    now = dt.datetime.fromisoformat(args[args.index('--now') + 1]) if '--now' in args else dt.datetime.now(CAIRO)
    items = pick(slot, now, crest_dir)
    if len(items) < 2:
        print('reel: not enough stories for', slot, len(items)); return
    d = now
    big = 'حصيلة' if slot == 'evening' else 'أخبار'
    data = dict(big=big, slot=SLOTS[slot][0], date=f'{DAYS[d.weekday()]} {d.day} {MONTHS[d.month - 1]} {d.year}', items=items, item=3.84, wa=True)
    if slot == 'evening': data['matches'] = matches_today(now, crest_dir)
    out = os.path.join(ROOT, f'reel-{slot}.mp4')
    total = render(data, out)
    print('reel rendered', out, round(total, 1), 's', os.path.getsize(out) // 1024, 'KB', [a['id'] for a in items])
    cap = f'{big} {SLOTS[slot][0]} من Kora247 ⚽\n\n' + '\n'.join('• ' + a['title'] for a in items) + '\n\nالتفاصيل كاملة 👇\nhttps://kora247.online\n\n' + ' '.join(dict.fromkeys([{'ahly': '#الأهلي', 'zamalek': '#الزمالك', 'pyramids': '#بيراميدز'}.get(a.get('club'), '') for a in items if a.get('club') in ('ahly', 'zamalek', 'pyramids')])) + ' #الكرة_المصرية #Kora247'
    meta(out, cap, f'{big} {SLOTS[slot][0]} | {data["date"]} | Kora247', items)
    if '--post' in args:
        token = os.environ.get('FACEBOOK_PAGE_TOKEN')
        if not token: print('no FACEBOOK_PAGE_TOKEN'); return
        vid, fin = fb_reel(token, out, cap, make_cover(slot, d.strftime('%Y-%m-%d'), out + '.cover.jpg'))
        print('facebook reel', vid, fin)
        st_path = os.path.join(ROOT, 'live', 'reels.json')
        try: st = json.load(open(st_path))
        except Exception: st = {}
        st.setdefault('posted', {}).setdefault(d.strftime('%Y-%m-%d'), []).append(slot)
        json.dump(st, open(st_path, 'w'), ensure_ascii=False)


if __name__ == '__main__':
    main()
