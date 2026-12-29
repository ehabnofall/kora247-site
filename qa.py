"""Quality gate for Kora247 (run by publish.sh before AND after publishing).
  python3 qa.py cards  -> layout check of every rendered banner (cards/*.html): text overlapping the tag/date/logo/crests, text outside the banner, crests that do not match the clubs in the story title.
  python3 qa.py site   -> check of the built site: broken images/links/og:image, stories without English file, tiny/empty images.
Exit code 1 and a list of problems when anything is wrong, so publish.sh stops BEFORE pushing."""
import sys, os, re, glob, json, html
SITE = '/home/claude/kora247-site'
GEN = '/home/claude/gen'
bad = []

def cards():
    from playwright.sync_api import sync_playwright
    JS = """() => {
      const out=[]; const W=innerWidth,H=innerHeight;
      const box=e=>{const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height}};
      const hit=(a,b)=>a.l<b.r-2&&b.l<a.r-2&&a.t<b.b-2&&b.t<a.b-2;
      const fixed=[...document.querySelectorAll('.tag,.date,.logo,.wm,.site,.cornermark')].filter(e=>e.offsetParent!==null||getComputedStyle(e).position==='absolute');
      const text=[...document.querySelectorAll('.big,h1,.sub,.row,.hd,.tr,.nm,.sc')];
      for(const t of text){const bt=box(t); if(!bt.w||!bt.h) continue;
        if(bt.l<-1||bt.t<-1||bt.r>W+1||bt.b>H+1) out.push('outside banner: '+t.className+' '+(t.innerText||'').slice(0,30));
        for(const f of fixed){const bf=box(f); if(bf.w&&hit(bt,bf)) out.push(t.className+' overlaps '+f.className+' ['+(t.innerText||'').slice(0,25).replace(/\\n/g,' ')+']');}}
      const imgs=[...document.querySelectorAll('.main img, .teams img, img.cr')].filter(i=>!i.className.includes('mark'));
      for(const i of imgs){const bi=box(i); for(const t of text){const bt=box(t); if(bt.w&&bi.w&&hit(bi,bt)&&!t.contains(i)) out.push('crest overlaps text: '+t.className);}}
      return [...new Set(out)];
    }"""
    n = 0
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        # only the banners drawn in this run (older ones passed this check when they were drawn); QA_ALL=1 checks everything
        new = set(open('/tmp/cards_changed').read().split()) if os.path.exists('/tmp/cards_changed') and not os.environ.get('QA_ALL') else None
        for f in sorted(glob.glob(f'{GEN}/cards/*.html') + glob.glob(f'{GEN}/cards_en/*.html')):
            if new is not None and os.path.basename(os.path.dirname(f)) + '/' + os.path.basename(f)[:-5] not in new: continue
            name = os.path.basename(os.path.dirname(f)).replace('cards_en','EN') + '/' + os.path.basename(f)[:-5]
            pg = b.new_page(viewport={'width': 1080 if name.endswith('/table') else 1200, 'height': 1350 if name.endswith('/table') else 675})
            pg.goto('file://' + f); pg.wait_for_timeout(250)
            for p in pg.evaluate(JS): bad.append(f'CARD {name}: {p}')
            pg.close(); n += 1
        b.close()
    # crest vs title check
    sys.path.insert(0, GEN)
    try:
        import cards as C
        for a in C.NEW:
            cs = a.get('cardspec') or {}
            if cs.get('photo') or 'clubs' in cs: continue
            if a.get('club') or True:
                found = C.clubs_in(a['title'])
                if len(found) > 2: bad.append(f"CARD {a['card']}: title mentions {len(found)} clubs {found}; crests may be wrong, set cardspec clubs=[...]")
    except Exception as e:
        bad.append('CARD crest check failed: %s' % e)
    print('cards checked:', n)

def site():
    n = 0
    for f in glob.glob(f'{SITE}/*.html') + glob.glob(f'{SITE}/news/*.html') + glob.glob(f'{SITE}/maqalat/*.html') + glob.glob(f'{SITE}/memes/*.html'):
        if 'google' in os.path.basename(f): continue
        s = open(f, encoding='utf-8').read(); n += 1
        rel = os.path.relpath(f, SITE)
        based = '<base href="/">' in s
        if '<input id="q"' in s and 'id="k247-notify"' not in s: bad.append(f'SITE {rel}: the notifications button is missing')
        for m in re.finditer(r'(?:src|href)="([^"#?]+\.(?:jpg|jpeg|png|webp|svg|css|js|mp4|json|woff2))', s):
            u = m.group(1)
            if u.startswith(('http', '//', 'data:')) or "'" in u or '+' in u or '$' in u: continue
            p = os.path.join(SITE, u.lstrip('/')) if (u.startswith('/') or based) else os.path.normpath(os.path.join(os.path.dirname(f), u))
            if not os.path.exists(p): bad.append(f'SITE {rel}: missing file {u}')
        for m in re.finditer(r'<meta property="og:image" content="https://kora247\.online/([^"]+)"', s):
            if not os.path.exists(os.path.join(SITE, m.group(1).split('?')[0])): bad.append(f'SITE {rel}: og:image missing {m.group(1)}')
    for f in glob.glob(f'{SITE}/assets/news/*.jpg'):
        if os.path.getsize(f) < 8000: bad.append(f'SITE tiny image {os.path.basename(f)}')
    ids = json.load(open(f'{SITE}/news.json', encoding='utf-8')).get('ids', [])
    miss = [i for i in ids if not i.startswith('m-') and not os.path.exists(f'{SITE}/en-news/{i}.json')]
    if miss: print('note: %d stories without English version (fall back to Arabic): %s' % (len(miss), ', '.join(miss[:6])))
    import subprocess
    # the live job's own programs (29 Dec 2026: one missing import stopped Facebook, alerts and live scores for 14 hours, silently)
    try: import pyflakes
    except ImportError: subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'pyflakes', '--break-system-packages'], capture_output=True)
    r = subprocess.run([sys.executable, '-m', 'pyflakes'] + glob.glob(f'{SITE}/tools/*.py') + glob.glob(f'{SITE}/tools/reel/*.py'), capture_output=True, text=True)
    bad.extend('TOOLS ' + l.replace(SITE, '') for l in (r.stdout + r.stderr).splitlines() if 'undefined name' in l or 'syntax' in l.lower() or 'indent' in l.lower())
    try:
        import datetime as _d; u = _d.datetime.strptime(json.load(open(f'{SITE}/live/data.json', encoding='utf-8'))['updated'], '%Y-%m-%d %H:%M'); late = (_d.datetime.utcnow() + _d.timedelta(hours=2) - u).total_seconds() / 60
        if late > 40: print('!!! LIVE JOB IS STOPPED: live/data.json is %d minutes old. Facebook, alerts and scores stand still. Read the log of live.yml NOW and tell BOBOS.' % late)
    except Exception as e: print('live age:', e)
    for jf in ('app.js', 'lang.js'):
        fp = f'{SITE}/{jf}'
        if os.path.exists(fp):
            r = subprocess.run(['node', '--check', fp], capture_output=True, text=True)
            if r.returncode != 0: bad.append(f'SITE {jf}: JavaScript syntax error: ' + (r.stderr.strip().splitlines() or ['?'])[-1][:150])
    print('site pages checked:', n)

def sources():
    # BOBOS 21 Dec 2026: NEVER name any source on the site (no news sites, papers, TV/web outlets, «مصدر لـ...»).
    # Checked for stories dated 21 Dec 2026 or later, Arabic and English.
    import importlib.util
    sys.path.insert(0, GEN)
    from articles_new import NEW
    AR = re.compile(r'يلا ?كورة|في ?الجول(?![ةا])|فيلجول|مصراوي|اليوم السابع|كووورة|الأهرام|مصدر لـ|لموقع(?!ة)|موقع «|صحيفة|جريدة|بحسب «|وفق ما (نقله|نشره|ذكره)|بحسب ما (نقله|نقلته|نشره|نشرته|ذكره|ذكرته)|نقلت? عنه')
    EN = re.compile(r'yalla ?kora|filgoal|masrawy|youm7|al-?ahram|kooora|according to (the )?\w+ (site|website|newspaper|outlet)|told (the )?(site|website|newspaper)|quoted by|newspaper', re.I)
    new_ids = {a['id'] for a in NEW if a.get('date_iso', '') >= '2026-12-21'}
    for a in NEW:
        if a['id'] not in new_ids: continue
        txt = ' '.join([a.get('title', '')] + [' '.join(map(str, f)) for f in a.get('facts', [])] + list(a.get('body', [])) + [str(a.get('cardspec', ''))])
        m = AR.search(txt)
        if re.search(r'(قال|يقول) الإعلامي', txt): bad.append(f'WORDING in {a["id"]}: write «صرّح الإعلامي», not «قال الإعلامي» (BOBOS 22 Dec)')
        if m: bad.append(f'SOURCE NAMED in {a["id"]}: «{m.group(0)}» — never mention sources (BOBOS rule)')
    for f in glob.glob(f'{GEN}/news_en/part_*.py'):
        sp = importlib.util.spec_from_file_location('p', f); mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
        for k, v in mod.EN.items():
            if k in new_ids:
                m = EN.search(str(v))
                if m: bad.append(f'SOURCE NAMED in English {k}: «{m.group(0)}»')

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'cards'
    if what == 'cards': sources()
    cards() if what == 'cards' else site()
    if what != 'cards':   # the phone app's screens: every file must match its fingerprint, or phones never take the new set
        import hashlib, json as _j; sh = _j.load(open(f'{SITE}/m/shell.json'))['files']
        bad.extend(f'APP SCREENS: {p} does not match m/shell.json' for p, h in sh.items() if not os.path.exists(f'{SITE}/{p}') or hashlib.md5(open(f'{SITE}/{p}', 'rb').read()).hexdigest() != h)
    if bad:
        print('QA FAILED (%d):' % len(bad)); [print(' -', b) for b in bad[:60]]
        sys.exit(1)
    print('QA OK')
