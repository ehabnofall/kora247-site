"""FLASH POST: breaking news / official line-up on Facebook + site push within a minute, without the site build (BOBOS 24 Dec 2026: 20 minutes is too late).
Local: python3 tools/flash.py file.json [dry|citest]   -> makes the picture locally for a look and dispatches flash.yml
CI   : python3 tools/flash.py ci
JSON : {"text": "...", "push": "short line", "url": "/live.html", "img": "assets/..jpg" (already on main; optional), "lead": "the words before the link", "nopush": true = Facebook only}
   or a line-up: {"lineup": {"fid": "1612317", "time": "20:00", "league": "الدوري المصري", "home": SIDE, "away": SIDE}}
   SIDE = {"team": "Al Ahly", "formation": "4-3-3", "rows": [["31 مصطفى شوبير"], ["36 كوكا", ...], ...]}  optional "kit": {"body","trim","num"} when the team wears another shirt tonight; rows from goalkeeper to attack; in each row LEFT side of the team first (= left to right as in a normal line-up picture that attacks upwards)"""
import base64, json, os, subprocess, sys, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); os.chdir(os.path.join(H, '..'))
import push_live as P
MAN = 'tools/lineup_manual.json'


def prepare(j):
    """-> text, push, url, image"""
    if 'lineup' not in j:
        return j['text'], j.get('push') or j['text'].split('\n')[0], P.SITE + j.get('url', '/'), j.get('img')
    import lineup_banner
    l = j['lineup']; side = {}; lines = []
    for k in ('home', 'away'):
        s = l[k]; nm = s['team']; xi = []
        for r, row in enumerate(s['rows'], 1):
            for c, x in enumerate(row, 1):
                n, name = x.split(' ', 1); xi.append([name, int(n), 'G' if r == 1 else 'M', f'{r}:{c}'])
        if len(xi) != 11 or len({x[1] for x in xi}) != 11: sys.exit(f'{nm}: {len(xi)} players / repeated number')
        side[k] = dict(team=nm, ar=P.ar(nm), formation=s['formation'], xi=xi, id=None, ids=[], subs=s.get('subs', []), kit=s.get('kit') or P._kit(nm, None, False), gk=s.get('gk') or P._kit(nm, None, True))
        lines += ['', f"{side[k]['ar']} ({s['formation']}):", '، '.join(x[0] for x in xi)]
    t = f"📋 التشكيل الرسمي: {side['home']['ar']} × {side['away']['ar']}"
    import lineup_team
    info = f"{l['league']} • {P.time_words(l['time'])}"; img = lineup_team.pair(side['home'], side['away'], info) or lineup_banner.make(dict(home=side['home'], away=side['away'], info=info))
    if not img: sys.exit('drawing failed')
    j['_spec'] = side
    return t + '\n' + '\n'.join(lines), t, P.SITE + '/live.html', img


if __name__ == '__main__':
    if sys.argv[1] != 'ci':
        j = json.load(open(sys.argv[1], encoding='utf-8')); t, p, u, i = prepare(j); print(t, '\nPUSH:', p, u, '\nPICTURE:', i)
        if 'dry' not in sys.argv:
            subprocess.run(['gh', 'api', '-X', 'POST', 'repos/ehabnofall/kora247-site/actions/workflows/flash.yml/dispatches', '-f', 'ref=main', '-f', 'inputs[dry]=' + ('true' if 'citest' in sys.argv else 'false'),
                            '-f', 'inputs[data]=' + base64.b64encode(json.dumps(j, ensure_ascii=False).encode()).decode()], check=True)
        sys.exit()
    j = json.loads(base64.b64decode(os.environ['DATA'])); t, p, u, img = prepare(j)
    if os.environ.get('DRY') == 'true': print('DRY', p, img); sys.exit()
    fid = str(j.get('lineup', {}).get('fid', ''))
    if fid:  # tell the live job first, so it never posts the same line-up again
        m = json.load(open(MAN, encoding='utf-8')) if os.path.exists(MAN) else {}
        if m.get(fid) or fid in json.load(open(P.STATE)).get('lu', []): sys.exit('this line-up is already posted')
        m[fid] = {'posted': True, 'kits': {j['lineup'][k]['team']: j['_spec'][k]['kit']['body'] for k in ('home', 'away')}}; json.dump(m, open(MAN, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        g = ['git', '-c', 'user.name=Kora247', '-c', 'user.email=noreply@kora247.online']
        subprocess.run(g + ['commit', '-qm', 'Line-up posted by flash', MAN], check=True)
        for _ in range(4):
            if not subprocess.run(g + ['pull', '-q', '--rebase', 'origin', 'main']).returncode and not subprocess.run(['git', 'push', '-q', 'origin', 'HEAD:main']).returncode: break
    import fbpages
    bad = 0
    if j.get('lead'): P.LEAD = '\n\n' + j['lead'] + ' '
    def go(n, f):
        global bad
        try: print(n, f(), flush=True)
        except Exception as e: bad = 1; print(n, 'FAILED', e, getattr(e, 'read', lambda: b'')()[:200], flush=True)
    go('main page', lambda: P.fb_send(os.environ['FACEBOOK_PAGE_TOKEN'].strip(), t, u, img, page=fbpages.MAIN))
    if not j.get('nopush'): go('site push', lambda: P.send(os.environ['ONESIGNAL_API_KEY'].strip(), p, u))
    if fid: go('site story', lambda: P.story({'id': fid, 'time': j['lineup']['time'], 'league': j['lineup'].get('league_en', 'Premier League')}, j['_spec']))
    for pid, tk in fbpages.extra():
        time.sleep(fbpages.STAGGER); go('page ' + pid, lambda: P.fb_send(tk, t, u, img, page=pid))
    sys.exit(bad)
