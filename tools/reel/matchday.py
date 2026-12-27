"""Match-day reel: on any day Al Ahly or Zamalek play, a morning reel (Facebook Reel + story copy) like the first Zamalek sample:
tonight/today, the two crests, the club's position, the table, why the match matters, kick-off time + venue, a question, end card.
Content: matchday.json at the site root, written by the morning news run (best: venue, status, importance from the sources).
If it is missing or not for today, an automatic version is built from live/data.json (+ the official Egyptian table for league games).
matchday.json format:
{"date": "YYYY-MM-DD", "matches": [{"club": "ahly"|"zamalek", "home": "الأهلي", "away": "الرجاء المغربي", "comp": "كأس الكونفدرالية",
  "round": "الجولة الثالثة • دور المجموعات", "kickoff": "18:00", "venue": "استاد القاهرة",
  "status": ["الأهلي على القمة", "بالعلامة الكاملة"], "chips": ["6 نقاط", "فوزان من فوزين"],
  "table_title": "ترتيب المجموعة", "table": [["الأهلي", 6], ["الرجاء المغربي", 3], ...],
  "players": ["pyramids/mostafa-fathi", ... 3 for each team, home team first: photos in assets/players, only men in the squad; adds the scene "who makes the difference?"],
  "importance": ["...", "..."], "question": "هل يقترب الأهلي من ربع النهائي؟", "hashtags": ["#الأهلي", "#الرجاء"]}]}"""
import json, os, sys, datetime as dt
import make_reel as M

CLUBS = {'ahly': ('الأهلي', ['Al Ahly'], '#الأهلي #AlAhly'), 'zamalek': ('الزمالك', ['Zamalek SC', 'Zamalek'], '#الزمالك #Zamalek')}
COMPS = {233: 'الدوري المصري', 714: 'كأس مصر', 895: 'كأس الرابطة', 12: 'دوري أبطال أفريقيا', 20: 'كأس الكونفدرالية', 539: 'السوبر المصري'}
HOURS = ['الثانية عشرة', 'الواحدة', 'الثانية', 'الثالثة', 'الرابعة', 'الخامسة', 'السادسة', 'السابعة', 'الثامنة', 'التاسعة', 'العاشرة', 'الحادية عشرة']
ORD = ['', 'الأول', 'الثاني', 'الثالث', 'الرابع', 'الخامس', 'السادس', 'السابع', 'الثامن', 'التاسع', 'العاشر', 'الحادي عشر', 'الثاني عشر',
       'الثالث عشر', 'الرابع عشر', 'الخامس عشر', 'السادس عشر', 'السابع عشر', 'الثامن عشر', 'التاسع عشر', 'العشرين']


def time_words(hhmm):
    h, m = map(int, hhmm.split(':'))
    hh, extra = h, ''
    if 10 <= m <= 20: extra = ' والربع'
    elif 25 <= m <= 35: extra = ' والنصف'
    elif 40 <= m <= 50: hh, extra = h + 1, ' إلا الربع'
    part = 'صباحًا' if hh < 12 else 'ظهرًا' if hh < 15 else 'عصرًا' if hh < 17 else 'مساءً'
    return HOURS[hh % 12] + extra, part, (hh % 12) or 12


def _names():
    sys.path.insert(0, os.path.join(M.ROOT, 'tools'))
    import ar_names
    return ar_names.ALL


def _slugs(crest_dir):
    gen = os.path.dirname(crest_dir)
    sys.path.insert(0, gen)
    try:
        import clubs
        return clubs.CLUB_AR
    except Exception:
        return {}


def auto_spec(today):
    d = json.load(open(os.path.join(M.ROOT, 'live', 'data.json'), encoding='utf-8'))
    AR = _names(); out = []
    for f in d.get('fixtures', []):
        for slug, (ar, en, _) in CLUBS.items():
            if f['home'] in en or f['away'] in en:
                if f.get('status') not in ('NS', 'TBD'): continue
                home, away = AR.get(f['home'], f['home']), AR.get(f['away'], f['away'])
                opp = away if f['home'] in en else home
                m = dict(club=slug, home=home, away=away, comp=COMPS.get(f.get('league_id'), f.get('league', '')), kickoff=f['time'],
                         round=('الجولة ' + f['round'].split('-')[-1].strip()) if '-' in f.get('round', '') else '', venue='',
                         status=[ar, f'في مواجهة {opp}'], chips=[], question=f'هل يحقق {ar} الفوز {"الليلة" if int(f["time"][:2]) >= 17 else "اليوم"}؟')
                if f.get('league_id') == 233 and d.get('egypt_table'):
                    T = d['egypt_table']; me = next((r for r in T if r['team'] in en), None)
                    if me:
                        m['status'] = [f'{ar} في المركز {ORD[me["rank"]] if me["rank"] < len(ORD) else me["rank"]}', f'برصيد {me["pts"]} نقطة']
                        m['chips'] = [f'فوز: {me["w"]}', f'تعادل: {me["d"]}', f'خسارة: {me["l"]}']
                        i = T.index(me); lo = max(0, min(i - 1, len(T) - 4))
                        m['table_title'] = 'ترتيب الدوري المصري'
                        m['table'] = [[AR.get(r['team'], r['team']), r['pts'], r['rank']] for r in T[lo:lo + 4]]
                out.append(m)
    return out


def build(m, crest_dir, today):
    SL = _slugs(crest_dir)
    def crest(name):
        s = SL.get((name or '').strip()) or SL.get((name or '').split(' ')[0])
        pth = os.path.join(crest_dir, f'{s}.png') if s else ''
        return 'file://' + pth if s and os.path.exists(pth) else ''
    ar = CLUBS[m['club']][0]
    l1, l2, hand = time_words(m['kickoff'])
    q = m.get('question') or f'هل يحقق {ar} الفوز؟'
    words = q.split(); hl = set(range(max(0, len(words) - 2), len(words)))
    table = []
    for i, r in enumerate(m.get('table') or []):
        n, pts = r[0], r[1]; pos = r[2] if len(r) > 2 else i + 1
        table.append(dict(n=n, p=pts, pos=pos, hl=(n == ar or n.startswith(ar)), crest=crest(n)))
    P = json.load(open(os.path.join(M.ROOT, 'assets/players/players.json'), encoding='utf-8')); teams = {}
    for k in m.get('players') or []:
        c, n = k.split('/'); f = os.path.join(M.ROOT, 'assets/players', k + '.webp')
        if n in P.get(c, {}) and os.path.exists(f): teams.setdefault(c, dict(crest='file://' + os.path.join(crest_dir, c + '.png'), list=[]))['list'].append(dict(n=P[c][n]['ar'], img='file://' + f))
    if len(teams) == 1:   # only one side's photos exist (BOBOS gives them): two rows of the same club
        t = next(iter(teams.values()))
        if len(t['list']) >= 6: teams = {0: dict(t, list=t['list'][:3]), 1: dict(t, list=t['list'][3:6])}
    return dict(players=list(teams.values()) if len(teams) == 2 else [], comp=m['comp'], kicker='الليلة' if int(m['kickoff'][:2]) >= 17 else 'اليوم', round=m.get('round', ''),
                home=m['home'], away=m['away'], home_crest=crest(m['home']), away_crest=crest(m['away']),
                club_crest=crest(ar), club_name=ar, status=(m.get('status') or [ar, ''])[:2] + [''] * (2 - len(m.get('status') or [ar, ''])),
                chips=m.get('chips') or [], table_title=m.get('table_title', ''), table=table, importance=m.get('importance') or [],
                time_l1=l1, time_l2=l2, clock_h=hand, venue=m.get('venue', ''), question=[dict(w=w, hl=i in hl) for i, w in enumerate(words)])


def main(args):
    crest_dir = os.path.abspath(args[args.index('--crests') + 1] if '--crests' in args else os.path.join(M.ROOT, '..', 'gen', 'club_logos'))
    now = dt.datetime.fromisoformat(args[args.index('--now') + 1]) if '--now' in args else dt.datetime.now(M.CAIRO)
    today = now.strftime('%Y-%m-%d')
    spec = None
    try:
        sp = json.load(open(os.path.join(M.ROOT, 'matchday.json'), encoding='utf-8'))
        if sp.get('date') == today: spec = sp.get('matches') or []
    except Exception:
        pass
    if not spec:
        spec = auto_spec(today); print('matchday: automatic version from live/data.json', len(spec))
    if not spec:
        print('matchday: Al Ahly / Zamalek do not play today'); return
    done = []
    for m in spec:
        data = build(m, crest_dir, today)
        out = os.path.join(M.ROOT, f'reel-matchday-{m["club"]}.mp4')
        total = M.render(data, out, page='matchday.html')
        print('matchday reel rendered', out, round(total, 1), 's')
        tags = ' '.join(m.get('hashtags') or []) or CLUBS[m['club']][2]
        comp_tag = '#' + data['comp'].replace(' ', '_') if data['comp'] else ''
        cap = (f'{data["kicker"]}.. {m["home"]} × {m["away"]} ⚽\n{data["comp"]} • {data["time_l1"]} {data["time_l2"]}'
               + (f' • {m["venue"]}' if m.get('venue') else '') + ('\n\nمن يصنع الفارق؟ اكتبوا اسمه في التعليقات ✍️' if data['players'] else '') + '\n\nكل التفاصيل والنتائج لحظة بلحظة 👇\nhttps://kora247.online\n\n'
               + f'{tags} {comp_tag} #Kora247')
        M.meta(out, cap, f'{m["home"]} ضد {m["away"]} {data["kicker"]} | Kora247')
        if '--post' in args and os.environ.get('FACEBOOK_PAGE_TOKEN'):
            vid, fin = M.fb_reel(os.environ['FACEBOOK_PAGE_TOKEN'], out, cap, M.make_cover('matchday', today.strftime('%Y-%m-%d') if hasattr(today, 'strftime') else str(today)[:10], out + '.cover.jpg'))
            print('facebook matchday reel', vid, fin)
            done.append(m['club'])
    if done:
        st_path = os.path.join(M.ROOT, 'live', 'reels.json')
        try: st = json.load(open(st_path))
        except Exception: st = {}
        st.setdefault('posted', {}).setdefault(today, []).append('matchday')
        json.dump(st, open(st_path, 'w'), ensure_ascii=False)
