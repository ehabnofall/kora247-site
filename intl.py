# Executed at the end of build.py (shares its globals): «البطولات الدولية» tab and one page per competition.
import json as _json, re as _re, sys as _sys
_sys.path.insert(0, '/home/claude/gen/intl')
from ar import ar as _ar
exec(open('/home/claude/gen/intl_bracket.py', encoding='utf-8').read())
_ID = _json.load(open('/home/claude/gen/intl/data.json', encoding='utf-8'))
INTL_UPDATED = 'آخر تحديث: الأحد 13 ديسمبر 2026'

_MON = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
_DAY = ['الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد']
def _d(iso, year=True):
    import datetime as _dt
    y, m, d = map(int, iso.split('-'))
    w = _DAY[_dt.date(y, m, d).weekday()]
    return f'{w} {d} {_MON[m-1]}' + (f' {y}' if year else '')
_EMON = {'Dec': 'ديسمبر', 'Jan': 'يناير', 'Mar': 'مارس', 'Nov': 'نوفمبر'}
def _rng(s):  # "22–24 Jan" / "18 Dec" -> Arabic
    m = _re.match(r'(\d+)(?:–(\d+))? (\w+)', s)
    return (f'{m.group(1)}–{m.group(2)}' if m.group(2) else m.group(1)) + ' ' + _EMON.get(m.group(3), m.group(3))

def _sc(x):  # 'a–b' (right team first) -> shown left-to-right so each number sits on its team's side
    g = _re.match(r'(\d+)\s*[–-]\s*(\d+)', x)
    return f'<span dir="ltr">{g.group(2)}-{g.group(1)}</span>' if g else E(x)
def _goals(score):
    m = _re.match(r'(\d+)\s*[–-]\s*(\d+)', score)
    return (m.group(1), m.group(2)) if m else None

TEAMSTYLE = 'flex: 1; min-width: 0; font-weight: 800; font-size: 15px; line-height: 1.5'
def match_row(date_ar, home, score, away, note=''):
    g = _goals(score) if score not in ('v', '') else None
    if g:
        hw, aw = int(g[0]) > int(g[1]), int(g[1]) > int(g[0])
        mid = (f'<span style="display: inline-flex; gap: 6px; align-items: center; font-weight: 900; font-size: 18px; direction: ltr">'
               f'<span style="background: #2a2a2e; border-radius: 6px; padding: 2px 9px">{g[1]}</span>'
               f'<span style="color: #777">-</span>'
               f'<span style="background: #2a2a2e; border-radius: 6px; padding: 2px 9px">{g[0]}</span></span>')
    else:
        hw = aw = False
        mid = '<span style="color: #ff7a7a; font-weight: 900; font-size: 15px">ضد</span>'
    col = lambda w: '#fff' if w else '#cfcfcf'
    sub = f'<div style="text-align: center; color: #9a9a9a; font-size: 12px; margin-top: 4px">{note}</div>' if note else ''
    return (f'<div style="background: #18181b; border: 1px solid #26262b; border-radius: 12px; padding: 10px 14px">'
            f'<div style="color: #8a8a8a; font-size: 12px; font-weight: 700; margin-bottom: 6px">{date_ar}</div>'
            f'<div style="display: flex; align-items: center; gap: 10px">'
            f'<span style="{TEAMSTYLE}; text-align: right; color: {col(hw)}">{E(home)}</span>{mid}'
            f'<span style="{TEAMSTYLE}; text-align: left; color: {col(aw)}">{E(away)}</span></div>{sub}</div>')

def _note(score, pens=None, home=None, away=None):
    n = []
    if 'a.e.t' in score: n.append('بعد التمديد')
    if pens: n.append(f'ركلات الترجيح {_sc(pens[0] + "-" + pens[1])} لصالح {E(home if int(pens[0]) > int(pens[1]) else away)}')
    return ' • '.join(n)

def mgrid(rows):
    return '<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 10px">' + ''.join(rows) + '</div>'

def sub(title):
    return f'<h3 style="margin: 6px 0 0; font-size: 18px; font-weight: 900; color: #ff7a7a">{E(title)}</h3>'

def std_table(rows, mark=None):
    # rows: list of (pos, team_ar, pld, w, d, l, gf, ga, gd, pts)
    out = []
    for r in rows:
        hl = mark(r) if mark else ''
        out.append([f'<b style="color: {hl or "#fff"}">{r[0]}</b>', f'<b>{E(r[1])}</b>'] + [str(x).replace('−', '-') for x in r[2:8]] + [f'<span dir="ltr">{str(r[8]).replace("−", "-")}</span>'] + [f'<b style="color: #ff7a7a">{r[9]}</b>'])
    return table(['#', 'الفريق', 'لعب', 'ف', 'ت', 'خ', 'له', 'عليه', 'الفارق', 'نقاط'], out, wide=True)

def note_box(t):
    return f'<p style="margin: 0; background: #1d1d21; border-right: 4px solid #d90f0f; border-radius: 10px; padding: 12px 14px; color: #d6d6d6; line-height: 1.9; font-size: 15px">{t}</p>'

# ---------- CAF group stages (tables computed from results) ----------
def caf_groups(ms):
    G = {}
    for m in ms:
        t = G.setdefault(m['g'], {})
        for n in (m['home'], m['away']): t.setdefault(n, [0]*7)  # pld w d l gf ga pts
        g = _goals(m['score'])
        if not g: continue
        a, b = int(g[0]), int(g[1])
        for n, x, y in ((m['home'], a, b), (m['away'], b, a)):
            s = t[n]; s[0] += 1; s[4] += x; s[5] += y
            if x > y: s[1] += 1; s[6] += 3
            elif x == y: s[2] += 1; s[6] += 1
            else: s[3] += 1
    out = {}
    for g, t in G.items():
        rows = sorted(t.items(), key=lambda kv: (-kv[1][6], -(kv[1][4]-kv[1][5]), -kv[1][4], kv[0]))
        out[g] = [(i+1, _ar(n), s[0], s[1], s[2], s[3], s[4], s[5], f'{s[4]-s[5]:+d}' if s[4]-s[5] else '0', s[6]) for i, (n, s) in enumerate(rows)]
    return out

EGY = {'الأهلي', 'الزمالك', 'بيراميدز', 'المصري', 'مصر'}
def caf_page(ms, mx=None, egy_note=''):
    tabs = caf_groups(ms)
    top2 = lambda r: '#4ade80' if r[0] <= 2 else ''
    groups = ''.join(sub(f'المجموعة {"أ ب ج د".split()[" ABCD".index(g)-1]}') + std_table(tabs[g], top2) for g in sorted(tabs))
    played = [m for m in ms if m['score'] != 'v']
    up = [m for m in ms if m['score'] == 'v']
    res = mgrid([match_row(_d('2026-' + m['date'], False), _ar(m['home']), m['score'], _ar(m['away'])) for m in sorted(played, key=lambda m: m['date'], reverse=True)])
    nxt = [match_row(_d('2026-' + m['date'], False), _ar(m['home']), 'v', _ar(m['away'])) for m in sorted(up, key=lambda m: m['date'])]
    later = []
    if mx:
        byg = {}
        for g, team, cells in mx: byg.setdefault(g, []).append((team, cells))
        for g, rows in byg.items():
            names = [t for t, _ in rows]
            for i, (t, cells) in enumerate(rows):
                for j, c in enumerate(cells):
                    if i != j and _re.match(r'^\d+(–\d+)? (Jan)$', c):
                        later.append((c, _ar(t), _ar(names[j])))
        later.sort(key=lambda x: int(x[0].split()[0].split('–')[0]))
    more = ''
    if later:
        more = ('<details style="margin-top: 4px"><summary style="cursor: pointer; color: #ff7a7a; font-weight: 800; padding: 8px 0">باقي مباريات المجموعات في يناير 2027 ▾</summary>'
                + mgrid([match_row(_rng(c) + ' 2027', h, 'v', a) for c, h, a in later]) + '</details>')
    return (box('ترتيب المجموعات', note_box('يتأهل أول فريقين من كل مجموعة إلى ربع النهائي.' + egy_note) + groups)
            + box('المباريات القادمة', mgrid(nxt) + more)
            + box('النتائج', res))

# ---------- UEFA league phase ----------
def uefa_page(k, cut):
    d = _ID[k]
    def mark(r):
        p = r[0]
        return '#4ade80' if p <= cut[0] else ('#facc15' if p <= cut[1] else '#f87171')
    rows = [(r['pos'], _ar(r['team']), r['pld'], r['w'], r['d'], r['l'], r['gf'], r['ga'], r['gd'], r['pts']) for r in d['table']]
    md = lambda s: s.replace('Matchday ', 'الجولة ')
    last, nxt = d['last'], d['next']
    res = mgrid([match_row(_d(m['date'], False), _ar(m['home']), m['score'], _ar(m['away'])) for m in last[1]])
    def cairo(t):
        if not t: return ''
        h, mi = map(int, t.split(':')); h = (h + 1) % 24
        return f' • {h:02d}:{mi:02d} بتوقيت القاهرة'
    up = mgrid([match_row(_d(m['date']) + cairo(m['time']), _ar(m['home']), 'v', _ar(m['away'])) for m in nxt[1]]) if nxt[0] else ''
    legend = (f'الأخضر: المراكز من 1 إلى {cut[0]} تتأهل مباشرة إلى دور الـ16. الأصفر: المراكز من {cut[0]+1} إلى {cut[1]} تلعب الملحق المؤهل لدور الـ16. '
              f'الأحمر: يودّع البطولة.')
    out = box(f'جدول الترتيب بعد {md(last[0])}', note_box(legend) + std_table(rows, mark))
    if up: out += box(f'المباريات القادمة • {md(nxt[0])}', up)
    out += box(f'نتائج {md(last[0])}', res)
    return out

# ---------- two-legged knockout ties ----------
RND = {'Round of 16': 'دور الـ16', 'Quarter-finals': 'ربع النهائي', 'Semi-finals': 'نصف النهائي', 'Knockout round play-offs': 'الملحق', 'Knockout play-offs': 'الملحق'}
def tie_card(t):
    agg = t['agg']; p = _re.search(r'\((\d+)–(\d+) p\)', agg); g = _goals(agg)
    a, b = int(g[0]), int(g[1])
    w1 = a > b or (a == b and p and int(p.group(1)) > int(p.group(2)))
    n1, n2 = _ar(t['t1']), _ar(t['t2'])
    note = f'الذهاب {_sc(t["l1"])} • الإياب {_sc(t["l2"])}'
    if p: note += f' • ركلات الترجيح {_sc(p.group(1) + "-" + p.group(2))}'
    note += f' • تأهل <b style="color: #4ade80">{E(n1 if w1 else n2)}</b>'
    return match_row('مجموع المباراتين', n1, f'{a}–{b}', n2, note)

def ko_ties_page(k, champion_line, champ, heads, playoff=None):
    d = _ID[k]
    ms = [_tie(t) for t in d['ties'] if t['rnd'] != playoff] + [_single(d['final'][0])]
    out = note_box(champion_line) + box('الأدوار الإقصائية', bracket(tree_from(ms, len(ms) - 1), heads, champ))
    po = [t for t in d['ties'] if t['rnd'] == playoff]
    if po:
        out += box('الملحق المؤهل لدور الـ16', mgrid([tie_card(t) for t in po]))
    return out

def single_ko_page(lst, champion_line):
    order = []
    for m in lst:
        if m['rnd'] not in order: order.append(m['rnd'])
    out = note_box(champion_line)
    for r in reversed(order):
        out += box(r, mgrid([match_row(_d(m['date']), _ar(m['home']), m['score'], _ar(m['away']), _note(m['score'], m['pens'], _ar(m['home']), _ar(m['away']))) for m in lst if m['rnd'] == r]))
    return out

def nat_groups(rows, letters, mark, mx_fix=False, year='2027'):
    byg = {}
    for r in rows: byg.setdefault(r['group'], []).append(r)
    out, fx = '', []
    for g, rs in byg.items():
        L = g.split()[-1]
        name = 'المجموعة ' + letters.get(L, L)
        trs = [(r['pos'], _ar(r['team']), r['pld'], r['w'], r['d'], r['l'], r['gf'], r['ga'], r['gd'], r['pts']) for r in rs]
        out += sub(name) + std_table(trs, mark)
        if mx_fix:
            for i, r in enumerate(rs):
                for j, c in enumerate(r['mx']):
                    if i != j and _re.match(r'^\d+ Mar$', c):
                        fx.append((int(c.split()[0]), name, _ar(r['team']), _ar(rs[j]['team'])))
    return out, fx


def _single(m, pens=None):
    g = _goals(m['score']); a, b = (int(g[0]), int(g[1])) if g else (None, None)
    if pens: w1 = int(pens[0]) > int(pens[1])
    elif g: w1 = a > b
    else: w1 = None
    p1, p2 = (pens if pens else ('', ''))
    h, aw = m['home'].replace(' (LP)', ''), m['away'].replace(' (LP)', '')
    tip = _d(m['date']) + (' • بعد التمديد' if 'a.e.t' in m['score'] else '')
    return dict(t1=h, t2=aw, winner=(h if w1 else aw) if w1 is not None else None, tip=tip,
                rows=[(_ar(h), '' if a is None else str(a), w1 is True, p1), (_ar(aw), '' if b is None else str(b), w1 is False, p2)])

def _tie(t):
    g = _goals(t['agg']); a, b = int(g[0]), int(g[1]); p = _re.search(r'\((\d+)–(\d+) p\)', t['agg'])
    w1 = a > b or (a == b and p and int(p.group(1)) > int(p.group(2)))
    tip = f'الذهاب {t["l1"]} • الإياب {t["l2"]}'
    return dict(t1=t['t1'], t2=t['t2'], winner=t['t1'] if w1 else t['t2'], tip=tip,
                rows=[(_ar(t['t1']), str(a), w1, p.group(1) if p else ''), (_ar(t['t2']), str(b), not w1, p.group(2) if p else '')])

def bracket_single(lst, heads, champ, skip=()):
    ms = [_single(m, m.get('pens')) for m in lst if m['rnd'] not in skip]
    return bracket(tree_from(ms, len(ms) - 1), heads, champ)

def group_results(rows):
    return mgrid([match_row(_d('2026-' + r[1]), _ar(r[2]), r[3], _ar(r[4])) for r in rows])

LET = dict(zip('ABCDEFGHIJKL', ['أ', 'ب', 'ج', 'د', 'هـ', 'و', 'ز', 'ح', 'ط', 'ي', 'ك', 'ل']))

def afcon_page():
    eg = lambda r: '#4ade80' if r[0] <= 2 else ''
    tabs, fx = nat_groups(_ID['afq'], LET, eg, mx_fix=True)
    fx.sort()
    egy = [f for f in fx if 'مصر' in (f[2], f[3])]
    up = mgrid([match_row(f'{d} مارس 2027 • {g}', h, 'v', a) for d, g, h, a in egy + [f for f in fx if f not in egy]])
    a25 = note_box('السنغال بطلة كأس الأمم الأفريقية 2025 في المغرب، بعد الفوز على المغرب بهدف دون رد بعد التمديد في النهائي. ومصر حلّت رابعة بعد الخسارة أمام نيجيريا بركلات الترجيح في مباراة المركز الثالث.') + bracket_single(_ID['afcon25'], ['نصف النهائي', 'ربع النهائي', 'دور الـ16'], 'السنغال', skip=('المركز الثالث',))
    return (box('تصفيات أمم أفريقيا 2027', note_box('البطولة المقبلة تقام في كينيا وتنزانيا وأوغندا. يتأهل أول فريقين من كل مجموعة، ومنتخب مصر في المجموعة الثانية، وتُلعب الجولتان الأخيرتان في مارس 2027.') + tabs)
            + box('المباريات القادمة • الجولتان 5 و6', up)
            + box('أمم أفريقيا 2025 • الأدوار الإقصائية', a25))

def wcq_page():
    first = lambda r: '#4ade80' if r[0] == 1 else ''
    tabs, _ = nat_groups(_ID['wcq'], LET, first)
    return box('تصفيات أفريقيا لكأس العالم 2026 • الترتيب النهائي',
               note_box('انتهت تصفيات أفريقيا لمونديال 2026، وتأهل متصدرو المجموعات التسع مباشرة، ومنهم مصر متصدرة المجموعة الأولى بـ26 نقطة دون أي هزيمة. تصفيات مونديال 2030 لم تبدأ بعد.') + tabs)

def wc_page():
    LETW = dict(zip('ABCDEFGHIJKL', ['أ', 'ب', 'ج', 'د', 'هـ', 'و', 'ز', 'ح', 'ط', 'ي', 'ك', 'ل']))
    q = lambda r: '#4ade80' if r[0] <= 2 else ('#facc15' if r[0] == 3 else '')
    groups = ''
    for L in 'ABCDEFGHIJKL':
        rs = [r for r in _ID['wcg'] if r[0] == L]
        groups += sub('المجموعة ' + LETW[L]) + std_table([(int(r[1]), _ar(r[2]), *r[3:11]) for r in rs], q)
        groups += ('<details><summary style="cursor: pointer; color: #ff7a7a; font-weight: 800; padding: 4px 0 8px">نتائج المجموعة ▾</summary>'
                   + group_results([m for m in _ID['wcgm'] if m[0] == L]) + '</details>')
    third = [m for m in _ID['wc'] if m['rnd'] == 'المركز الثالث'][0]
    return (note_box('إسبانيا بطلة كأس العالم 2026 بعد الفوز على الأرجنتين بهدف دون رد بعد التمديد في النهائي. ومصر تأهلت من المجموعة السابعة ووصلت إلى دور الـ16، وخرجت أمام الأرجنتين بثلاثة أهداف مقابل هدفين.')
            + box('الأدوار الإقصائية', bracket_single(_ID['wc'], ['نصف النهائي', 'ربع النهائي', 'دور الـ16', 'دور الـ32'], 'إسبانيا', skip=('المركز الثالث',))
                  + mgrid([match_row(_d(third['date']) + ' • مباراة المركز الثالث', _ar(third['home']), third['score'], _ar(third['away']))]))
            + box('دور المجموعات', note_box('يتأهل أول وثاني كل مجموعة، ومعهم أفضل 8 منتخبات من أصحاب المركز الثالث، إلى دور الـ32.') + groups))

def ic_page():
    ms = []
    for m in _ID['ic']:
        p = _re.search(r'Penalties .*? (\d+)–(\d+) ', m['raw'])
        mm = dict(m); mm['score'] = '' if 'Match' in m['score'] else m['score']
        ms.append(_single(mm, (p.group(1), p.group(2)) if p else None))
    return (note_box('النهائي يوم الأربعاء 16 ديسمبر في استاد أحمد بن علي بالريان، بين باريس سان جيرمان بطل أوروبا وصن داونز بطل أفريقيا.')
            + box('الأدوار الإقصائية', bracket(tree_from(ms, len(ms) - 1), ['كأس التحدي', 'الدور الثاني', 'الملحق'], 'يُحسم الأربعاء 16 ديسمبر')))

INTL = [
    ('caf-cl', 'دوري أبطال أفريقيا', lambda: caf_page(_ID['cl'], _ID['clmx'], ' الزمالك يتصدر المجموعة الثانية، وبيراميدز يتصدر المجموعة الرابعة.')),
    ('caf-cc', 'الكونفدرالية الأفريقية', lambda: caf_page(_ID['cc'], None, ' الأهلي يتصدر المجموعة الأولى بالعلامة الكاملة.')),
    ('afcon', 'كأس الأمم الأفريقية', afcon_page),
    ('wcq', 'تصفيات كأس العالم', wcq_page),
    ('world-cup', 'كأس العالم', wc_page),
    ('ucl', 'دوري أبطال أوروبا', lambda: uefa_page('ucl', (8, 24))),
    ('uel', 'الدوري الأوروبي', lambda: uefa_page('uel', (8, 24))),
    ('uecl', 'دوري المؤتمر الأوروبي', lambda: uefa_page('uecl', (8, 24))),
    ('libertadores', 'كوبا ليبرتادوريس', lambda: ko_ties_page('lib', 'بالميراس بطل كوبا ليبرتادوريس 2026 بعد الفوز على إستوديانتس بهدف دون رد في النهائي بمونتفيديو.', 'بالميراس', ['نصف النهائي', 'ربع النهائي', 'دور الـ16'])),
    ('sudamericana', 'كوبا سود أمريكانا', lambda: ko_ties_page('sud', 'بوكا جونيورز بطل كوبا سود أمريكانا 2026 بعد الفوز على أتلتيكو مينيرو بهدفين دون رد في النهائي ببارانكيا.', 'بوكا جونيورز', ['نصف النهائي', 'ربع النهائي', 'دور الـ16'], playoff='Knockout round play-offs')),
    ('intercontinental', 'كأس الإنتركونتيننتال', ic_page),
]

def intl_tabs(active):
    a = []
    for k, n, _ in INTL:
        on = k == active
        a.append(f'<a href="intl-{k}.html" class="{"b3d" if on else "n3d"}" style="flex: 0 0 auto; padding: 9px 15px; border-radius: 999px; font-weight: {800 if on else 700}; font-size: 14px; white-space: nowrap">{E(n)}</a>')
    return ('<style>.k-intl{display:flex;gap:8px;overflow-x:auto;padding-bottom:6px;-webkit-overflow-scrolling:touch}@media (min-width:760px){.k-intl{flex-wrap:wrap;overflow:visible}}</style>'
            '<div class="k-intl">' + ''.join(a) + '</div>'
            '<script>(function(){var e=document.querySelector(".k-intl .b3d");if(e&&window.innerWidth<760)e.scrollIntoView({inline:"center",block:"nearest"});})();</script>')

for _k, _n, _fn in INTL:
    _inner = intl_tabs(_k) + f'<div style="color: #8a8a8a; font-size: 13px; font-weight: 700">{INTL_UPDATED}</div>' + _fn()
    _html = page_shell('البطولات الدولية', f'{_n} | النتائج والترتيب والمباريات القادمة | Kora247',
                       f'{_n}: آخر النتائج وجدول الترتيب والمباريات القادمة والأدوار الإقصائية على Kora247.', _n, _inner)
    _html = _html.replace('<link rel="canonical" href="https://kora247.online/">', f'<link rel="canonical" href="https://kora247.online/intl-{_k}.html">')
    open(f'{SITE}/intl-{_k}.html', 'w', encoding='utf-8').write(_html)
# the tab itself opens on the CAF Champions League
import shutil as _shi
_shi.copyfile(f'{SITE}/intl-caf-cl.html', f'{SITE}/intl.html')
print('intl pages built', len(INTL))
