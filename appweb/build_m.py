"""The phone app's page /m/ (BOBOS 28 Dec 2026). Called at the end of build.py with SITE and the stories (newest first)."""
import glob, hashlib, json, os, re, shutil, sys, time
from PIL import Image
H = '/home/claude/gen'


def rim(im):
    """a crest that is dark at its edge (Tottenham, Juventus, Al Hilal) gets a thin white rim, or it disappears on the dark and blue looks; on white nobody sees it"""
    from PIL import ImageFilter, ImageChops
    im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()); k = 150 / max(im.size); im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)   # always fills its box: small files came out half size (BOBOS's tablet, 1 Jan 2027)
    b = Image.new('RGBA', (160, 160)); b.paste(im, ((160 - im.width) // 2, (160 - im.height) // 2)); a = b.getchannel('A').point(lambda v: 255 if v > 110 else 0)
    edge = ImageChops.subtract(a, a.filter(ImageFilter.MinFilter(7))); g = b.convert('L')
    px = [l for l, e in zip(g.getdata(), edge.getdata()) if e]
    if not px or sum(l < 90 for l in px) / len(px) < .3: return b
    w = Image.new('RGBA', b.size, (255, 255, 255, 255)); w.putalpha(a.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(.9))); return Image.alpha_composite(w, b)


def make(SITE, stories, tags):
    sys.path.insert(0, f'{SITE}/tools')
    import push_app as P
    os.makedirs(f'{SITE}/m/c', exist_ok=True)
    clubs = [{"e": e, "s": s, "a": P.SHORT.get(s) or P.name(e)} for e, s in P.SLUG.items()]
    order = ['ahly', 'zamalek', 'pyramids', 'egypt', 'masry', 'ittihad', 'ismaily']
    clubs.sort(key=lambda c: order.index(c['s']) if c['s'] in order else 99)
    for c in clubs:
        o = f"{SITE}/m/c/{c['s']}.webp"
        if not os.path.exists(o):
            im = Image.open(f"{H}/club_logos/{'flag-egypt' if c['s'] == 'egypt' else c['s']}.png").convert('RGBA'); im = im.crop(im.getbbox()); im.thumbnail((200, 200), Image.LANCZOS); im.save(o, quality=88, method=6)
    # the 132 clubs of the seven big leagues (BOBOS 1 Jan 2027); their crests are not carried inside the app, the phone fetches them
    os.makedirs(f'{SITE}/m/w', exist_ok=True); big = []
    for e, w in P.WORLD.items():
        o = f"{SITE}/m/w/{w[0]}.webp"
        if not os.path.exists(o): n = f"{w[2] if len(w) > 2 else w[0]}.png"; im = Image.open(next(x for x in (f"{H}/club_logos/{n}", f"{SITE}/assets/clubs/{n}") if os.path.exists(x))).convert('RGBA'); rim(im).save(o, quality=86, method=6)   # the big file first
        big.append({"e": e, "s": w[0], "a": P.name(e), "l": w[1]})
    by = {(w[2] if len(w) > 2 else w[0]): w[0] for w in P.WORLD.values()}
    # names in headlines: long ones only, and never the Saudi ones (الاتحاد، النصر، الهلال are other clubs too); the crests of the card count for all
    wn = [(c['a'], c['s']) for c in big if c['l'] != 307 and len(c['a']) > 4] + [('كونيا سبور', 'konyaspor'), ('غلطة سراي', 'galatasaray'), ('طرابزون', 'trabzonspor'), ('الأهلي السعودي', by.get('ahli-saudi', '')), ('باريس سان جيرمان', by.get('psg', '')), ('بايرن ميونخ', by.get('bayern', ''))]
    ok = {c['s'] for c in clubs}
    names = sorted(((c['a'], c['s']) for c in clubs), key=lambda x: -len(x[0]))
    extra = [('الشرقية إنبي', 'enppi'), ('البنك الأهلي', 'nbe'), ('الأهلي السعودي', ''), ('الأهلي طرابلس', ''), ('المصري', ''), ('زد', ''), ('القناة', '')]   # plain words: only through the card's own club list
    rows = []
    PROS = set(re.findall(r'href="news/([\w-]+)\.html"', open(f'{SITE}/pros.html', encoding='utf-8').read().split('<main')[1].split('</main>')[0]))
    for a in stories[:220]:
        f = f"{SITE}/news/{a['id']}.html"
        if not os.path.exists(f): continue
        t, found = a['title'] + ' ' + a.get('tag', ''), [x for x in (a.get('cardspec') or {}).get('clubs') or [] if x in ok]
        if a.get('club') in ok: found.append(a['club'])
        for n, s in extra + names:
            if n in t:
                if s: found.append(s)
                t = t.replace(n, ' ')
        found += [by[x] for x in (a.get('cardspec') or {}).get('clubs') or [] if x in by and x not in ok] + [s for n, s in wn if s and re.search(r'(?<!\w)[وبل]?%s(?!\w)' % re.escape(n), a['title'])]
        if a.get('section') == 'national' or 'منتخب' in a['title']: found.append('egypt')
        m = re.search(r'<meta property="og:image" content="https://kora247\.online/([^"?]+)', open(f, encoding='utf-8').read())
        rows.append({"i": a['id'], "t": a['title'], "d": a.get('date_ar', ''), "c": sorted(set(found)), "p": m.group(1) if m else '', **({"s": "pros"} if a.get('section') == 'pros' or a['id'] in PROS else {})})
    # small pictures with short neutral names for the app: quick lists, and a second address when a phone (or a filter on its net) refuses the long one
    os.makedirs(f'{SITE}/m/p', exist_ok=True); keep = set()
    for r in rows[:80]:
        src = f"{SITE}/{r['p']}"
        if not r['p'] or not os.path.exists(src): continue
        q = 'm/p/' + hashlib.md5(open(src, 'rb').read()).hexdigest()[:10] + '.webp'; keep.add(os.path.basename(q)); r['q'] = q
        if not os.path.exists(f'{SITE}/{q}'): im = Image.open(src).convert('RGB'); im.thumbnail((720, 720), Image.LANCZOS); im.save(f'{SITE}/{q}', quality=78, method=6)
    # the same list in English (BOBOS 2 Jan 2027): only stories that have English, with the English picture
    import importlib.util as iu, i18n_en
    from news_en import EN as NE
    _e = iu.spec_from_file_location('en_app', f'{H}/appweb/en_app.py'); E = iu.module_from_spec(_e); _e.loader.exec_module(E)
    def dat(d):
        x = d.split(); return f"{i18n_en.DAYS.get(x[0], '')} {x[1]} {i18n_en.MONTHS.get(x[2], '')} {x[3]}".strip() if len(x) == 4 else ''
    enr = []
    for r in rows:
        if r['i'] not in NE: continue
        q = {k: v for k, v in r.items() if k != 'q'}; q['t'] = NE[r['i']]['t']; q['d'] = dat(r['d']); g = r['p'].replace('-2026-12-10.jpg', '-en-2026-12-10.jpg')
        if g != r['p'] and os.path.exists(f'{SITE}/{g}'):
            q['p'] = g
            if len(enr) < 30:
                o = 'm/p/' + hashlib.md5(open(f'{SITE}/{g}', 'rb').read()).hexdigest()[:10] + '.webp'; keep.add(os.path.basename(o)); q['q'] = o
                if not os.path.exists(f'{SITE}/{o}'): im = Image.open(f'{SITE}/{g}').convert('RGB'); im.thumbnail((720, 720), Image.LANCZOS); im.save(f'{SITE}/{o}', quality=78, method=6)
        elif 'q' in r: q['q'] = r['q']
        enr.append(q)
    json.dump({'ar': [[x['i'], x['t']] for x in rows[:12]], 'en': [[x['i'], x['t']] for x in enr[:12]]}, open(f'{SITE}/assets/ticker.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))   # the site's moving line
    json.dump(enr, open(f'{SITE}/m/news-en.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    old = [x for x in os.listdir(f'{SITE}/m/p') if x not in keep]
    for x in sorted(old, key=lambda x: os.path.getmtime(f'{SITE}/m/p/{x}'))[:-60]: os.remove(f'{SITE}/m/p/{x}')      # the last 60 stay: a phone may still hold the list before
    json.dump(rows, open(f'{SITE}/m/news.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    css, js = (open(f'{H}/appweb/{x}', encoding='utf-8').read() for x in ('app.css', 'app.js'))
    # the colours and the knock-out tree of the site's own texts, for the competition screens
    th = open(f'{SITE}/assets/theme.css', encoding='utf-8').read()
    css += '\n' + re.search(r':root\{--k[^}]*\}', th)[0] + '\n' + re.search(r'html\[data-theme=dark\]\{[^}]*\}', th)[0].replace('html[data-theme=dark]', 'html.dark')
    pg = open(f'{SITE}/intl-world-cup.html', encoding='utf-8').read()
    css += '\n' + next(x for x in re.findall(r'<style[^>]*>([\s\S]*?)</style>', pg) if '.brk-wrap{' in x).strip() + '\n.cgc{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,var(--w,300px)),1fr))}\n'
    tb = open(f'{SITE}/tables.html', encoding='utf-8').read(); dec = json.JSONDecoder()
    get = lambda k: dec.raw_decode(tb[re.search(r'[ ,]%s=' % k, tb).end():])[0]
    nm, cl, used = get('NM'), get('CL'), set()
    try:
        for x in json.load(open(f'{SITE}/live/tables.json', encoding='utf-8'))['leagues'].values(): used |= {q['team'] for q in x['rows']}
    except Exception as e: print('app names:', e)
    nm = {k: v for k, v in nm.items() if k in used or not used}
    # shirt colour of every club we know, for matches whose real shirt did not come with the numbers (same as match.html)
    mh = open(f'{SITE}/match.html', encoding='utf-8').read()
    kc, cn = (dec.raw_decode(mh[re.search(r'[ ,]%s=' % k, mh).end():])[0] for k in ('KC', 'CL'))
    shirt = {n: kc[s] for n, s in cn.items() if s in kc}
    names = json.dumps({"l": [[x[1], x[2]] for x in get('LG')], "n": nm, "c": {k: cl[v] for k, v in nm.items() if v in cl}, "k": shirt}, ensure_ascii=False, separators=(',', ':'))
    open(f'{SITE}/m/names.json', 'w', encoding='utf-8').write(names)
    for x in ('widget', 'b-bell', 'b-ar', 'b-en', 'bg-blue', 'bg-green', 'hd-red', 'hd-blue', 'hd-green'): shutil.copy(f'{H}/appweb/{x}{"-disc" if x == "widget" and open(f"{H}/appweb/CRESTS").read().strip() == "disc" else ""}.webp', f'{SITE}/m/{x}.webp')
    # real crests or plain discs in the clubs' colours (29 Dec 2026, in case a club or Google Play objects): one word in appweb/CRESTS, «real» or «disc», then publish
    disc = json.load(open(f'{H}/appweb/disc.json')) if open(f'{H}/appweb/CRESTS').read().strip() == 'disc' else None
    json.dump({"on": 1 if disc else 0, "c": disc or {}}, open(f'{SITE}/m/disc.json', 'w'), separators=(',', ':'))
    jse, miss = E.js(js, open(f'{H}/lang_src.js', encoding='utf-8').read())
    if miss: print('app phrases without English:', miss)
    jse = 'var CLUBS=' + json.dumps([{**c, 'a': E.CLUBS.get(c['s'], c['e'])} for c in clubs + big], ensure_ascii=False) + ';\nvar DISC=' + json.dumps(disc, separators=(',', ':')) + ';\n' + jse
    js = 'var CLUBS=' + json.dumps(clubs + big, ensure_ascii=False) + ';\nvar DISC=' + json.dumps(disc, separators=(',', ':')) + ';\n' + js
    for n, s in (('app.css', css), ('app.js', js), ('app-en.js', jse)): open(f'{SITE}/m/{n}', 'w', encoding='utf-8').write(s)
    import subprocess
    for n in ('app.js', 'app-en.js'): subprocess.run(['node', '--check', f'{SITE}/m/{n}'], check=True)   # broken code must never reach a phone
    ver = lambda s: hashlib.md5(s.encode()).hexdigest()[:8]
    core = ver(open(f'{SITE}/assets/live-core.js', encoding='utf-8').read())
    ff = ''.join("@font-face{font-family:Cairo;font-weight:%d;font-display:swap;src:url(/assets/fonts/cairo-%s-%d-normal.woff2) format('woff2');unicode-range:%s}" % (w, a, w, r) for w in (400, 700, 900)
                 for a, r in (('arabic', 'U+0600-06FF,U+0750-077F,U+200C-200E,U+2010-2011,U+204F,U+2E41,U+FB50-FDFF,U+FE80-FEFC'), ('latin', 'U+0000-00FF,U+2000-200B,U+2012-203E,U+2074,U+20AC')))
    ico = [('team', 'فريقي', '<path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/>'), ('matches', 'المباريات', '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'), ('news', 'الأخبار', '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 9h8M8 13h8M8 17h5"/>'), ('table', 'الجدول', '<path d="M5 20V11M12 20V5M19 20v-6"/>'), ('more', 'المزيد', '<path d="M4 7h16M4 12h16M4 17h16"/>')]
    ga = ''.join(re.findall(r"<script>addEventListener\('load'.*?</script>\n<script>window\.dataLayer.*?</script>", tags, re.S)[:1])
    boot = """<script>if(K247L2){var ew=__W__,ef=function(x){return ew[x]||x};[].forEach.call(document.querySelectorAll("[aria-label]"),function(b){b.setAttribute("aria-label",ef(b.getAttribute("aria-label")))});var lg=document.getElementById("lg");lg.lang="ar";lg.setAttribute("aria-label","\u0627\u0644\u0639\u0631\u0628\u064a\u0629");lg.firstChild.src="/m/b-ar.webp";var nt=document.getElementById("net");nt.textContent=ef(nt.textContent);[].forEach.call(document.querySelectorAll("#nav button"),function(b){b.lastChild.nodeValue=__N__[b.dataset.go]})}document.write('<script src="/m/'+(K247L2?"app-en.js?v=__E__":"app.js?v=__A__")+'"><\\/script>')</script>"""
    for a, b in (('__W__', json.dumps(E.SHELL, ensure_ascii=False)), ('__N__', json.dumps({"team": "My club", "matches": "Matches", "news": "News", "table": "Table", "more": "More"})), ('__E__', ver(jse)), ('__A__', ver(js))): boot = boot.replace(a, b)
    html = ('<!DOCTYPE html>\n<html lang="ar" dir="rtl" translate="no">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<title>Kora247</title>\n<meta name="robots" content="noindex">\n<meta name="google" content="notranslate">\n'
            '<meta name="description" content="تطبيق Kora247: فريقك ومبارياته وأخباره وإشعاراته في مكان واحد.">\n<meta name="theme-color" content="#0d0d0f">\n<link rel="icon" href="/assets/favicon.png?v=4">\n<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=4">\n'
            f'<script>try{{var l=localStorage.getItem("k247app-look")||(localStorage.getItem("k247app-dark")==="1"?"dark":"");document.documentElement.className=l==="dark"?"dark k dk":/^(red|blue|green)$/.test(l)?"dark k "+l:"k wh"}}catch(e){{}}</script>\n<script>var K247L2;try{{K247L2=localStorage.getItem("k247app-lang")==="en"}}catch(e){{}}if(K247L2){{document.documentElement.lang="en";document.documentElement.dir="ltr"}}</script>\n<style>{ff}</style>\n<link rel="stylesheet" href="/m/app.css?v={ver(css)}">\n{ga}\n</head>\n<body>\n'
            '<header id="top"><button class="bk" data-back="1" aria-label="رجوع"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button><img src="/assets/logo-clear.png" alt="Kora247" width="120" height="46"><span class="en"><button id="lg" data-lang="1" lang="en" aria-label="English"><img src="/m/b-en.webp" alt=""></button><button id="bl" data-go="alerts" aria-label="إشعاراتي"><img src="/m/b-bell.webp" alt=""></button></span><div id="wt" aria-label="المدينة والساعة والجو"><span></span><b></b><span></span></div></header><div id="nt" aria-label="آخر الأخبار"></div>\n<div id="net" hidden>مفيش إنترنت دلوقتي. دي آخر معلومات وصلت</div>\n<main id="v"></main>\n<nav id="nav">'
            + ''.join(f'<button data-go="{k}"><svg viewBox="0 0 24 24">{p}</svg>{t}</button>' for k, t, p in ico) +
            f'</nav>\n<script src="/assets/live-core.js?v={core}"></script>\n<script src="/assets/sky.js?v={ver(open(f'{SITE}/assets/sky.js', encoding='utf-8').read())}"></script>\n<script>window.K247BOTSRC="/assets/bot.js?v={ver(open(f'{SITE}/assets/bot.js', encoding='utf-8').read())}"</script>\n{boot}\n</body>\n</html>\n')
    open(f'{SITE}/m/index.html', 'w', encoding='utf-8').write(html)
    # the app carries these files inside it and fetches a newer set in the background (Shell.java)
    fs = ['m/index.html', 'm/app.js', 'm/app-en.js', 'm/app.css', 'm/names.json', 'm/disc.json', 'm/widget.webp', 'm/b-bell.webp', 'm/b-ar.webp', 'm/b-en.webp', 'm/bg-blue.webp', 'm/bg-green.webp', 'm/hd-red.webp', 'm/hd-blue.webp', 'm/hd-green.webp', 'assets/live-core.js', 'assets/sky.js', 'assets/bot.js', 'assets/bot/bot-ar-still.webp', 'assets/bot/bot.webp', 'assets/logo-clear.png', 'assets/icon-192.png'] + sorted('m/c/' + os.path.basename(x) for x in glob.glob(f'{SITE}/m/c/*.webp')) + sorted('assets/fonts/' + os.path.basename(x) for x in glob.glob(f'{SITE}/assets/fonts/cairo-*-normal.woff2'))
    files = {x: hashlib.md5(open(f'{SITE}/{x}', 'rb').read()).hexdigest() for x in fs}
    old = {}
    if os.path.exists(f'{SITE}/m/shell.json'): old = json.load(open(f'{SITE}/m/shell.json', encoding='utf-8'))
    if old.get('files') != files: json.dump({"t": int(time.time()), "n": 1, "files": files}, open(f'{SITE}/m/shell.json', 'w', encoding='utf-8'), separators=(',', ':'))
    print('phone app page:', len(rows), 'stories,', sum(1 for r in rows if r['c']), 'with a club')
