"""AUTOMATIC line-up story (BOBOS 24 Dec 2026: "عاوزه اوتوماتيك ... ينزل الخبر والبوستات تلقائيا").
Run by kora247-site/.github/workflows/lineup_story.yml, which the live job (push_live.py) and flash.py start when a line-up is posted.
Usage: python3 auto_lineup.py data.json [dry]   data = {fid, home, away: push_live side dicts, info, time, league_ar, venue}; env API_FOOTBALL_KEY (optional: changes from the last match)
Writes both pictures, one Arabic story in articles_new.py and its English text in news_en/part_auto_<fid>.py. publish.sh does the rest."""
import datetime as dt, json, os, re, sys, urllib.request
G = '/home/claude/gen'; S = '/home/claude/kora247-site'
sys.path[:0] = [S + '/tools', G]
import push_live as P, lineup_team as L
from clubs import slug_of
j = json.load(open(sys.argv[1], encoding='utf-8')); dry = 'dry' in sys.argv; fid = str(j['fid'])
BIG = {'Al Ahly': ('الأهلي', 'ahly'), 'Zamalek SC': ('الزمالك', 'zamalek'), 'Egypt': ('منتخب مصر', '')}
# the team the story is about: Ahly/Zamalek/Egypt (home side if both are big)
me, op = (j['home'], j['away']) if j['home']['team'] in BIG else (j['away'], j['home'])
if me['team'] not in BIG: sys.exit('no Ahly/Zamalek/Egypt in this match')
both = op['team'] in BIG
src = open(G + '/articles_new.py', encoding='utf-8').read()
sid = f'official-lineup-{fid}'
now = dt.datetime.now(dt.timezone(dt.timedelta(hours=2))); iso = now.strftime('%Y-%m-%d')
if f'id="{sid}"' in src: sys.exit('story already there')
MON = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']; DAY = ['الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد']
day = f'{DAY[now.weekday()]} {now.day} {MON[now.month-1]} {now.year}'

if not dry and 'force' not in sys.argv:
    from articles_new import NEW
    if any('official-lineup' in x['id'] and x.get('date_iso') == iso and slug_of(op['ar']) in (x.get('cardspec') or {}).get('clubs', []) for x in NEW): sys.exit('a line-up story of this match was already written by hand')


def rows(s):
    r = {}
    for n, num, pos, g in s['xi']: a, b = map(int, g.split(':')); r.setdefault(a, []).append((b, n))
    return [[P.pname(n) for _, n in sorted(r[k], reverse=True)] for k in sorted(r)], [[n for _, n in sorted(r[k], reverse=True)] for k in sorted(r)]


def listed(a, w='و'): return a[0] if len(a) == 1 else ' '.join([a[0]] + [w + x for x in a[1:]])
def lines(s):
    r = rows(s)[0]; mid = [n for q in r[2:-1] for n in q]
    return f"{r[0][0]} في حراسة المرمى، وأمامه {listed(r[1])}، وفي الوسط {listed(mid)}، وفي الهجوم {listed(r[-1])}"
def eng(a): return a[0] if len(a) == 1 else ', '.join(a[:-1]) + ' and ' + a[-1]
def lines_en(s):
    r = rows(s)[1]; mid = [n for q in r[2:-1] for n in q]
    return f"{r[0][0]} in goal behind {eng(r[1])}, with {eng(mid)} in midfield and {eng(r[-1])} in attack"


def api(path):
    q = urllib.request.Request('https://v3.football.api-sports.io/' + path, headers={'x-apisports-key': os.environ['API_FOOTBALL_KEY'].strip()})
    return json.load(urllib.request.urlopen(q, timeout=30))['response']


def changes(s):
    """(in, out, previous opponent) against the last finished match's line-up, or None"""
    try:
        tid = s['id']; f = next(x for x in api(f'fixtures?team={tid}&last=3') if str(x['fixture']['id']) != fid and x['fixture']['status']['short'] in ('FT', 'AET', 'PEN'))
        t = next(x for x in api(f"fixtures/lineups?fixture={f['fixture']['id']}") if x['team']['id'] == tid)
        old = {p['player']['id']: p['player']['name'] for p in t['startXI']}; new = dict(zip(s['ids'], [x[0] for x in s['xi']]))
        if len(old) != 11 or len(new) != 11 or None in new: return None
        o = f['teams']['away' if f['teams']['home']['id'] == tid else 'home']['name']
        return [n for i, n in new.items() if i not in old], [n for i, n in old.items() if i not in new], o
    except Exception as e:
        print('no changes list:', e); return None


ch = changes(me) if os.environ.get('API_FOOTBALL_KEY') else None
CNT = {1: 'تغييرًا واحدًا', 2: 'تغييرين', **{i: f'{i} تغييرات' for i in range(3, 11)}, 11: '11 تغييرًا'}
subs = [P.pname(x) for x in me.get('subs', [])][:9]; subs_en = me.get('subs', [])[:9]
MA, OA = me['ar'], op['ar']; ME, OE = me['team'].replace(' SC', ''), op['team'].replace(' SC', '').replace(' FC', '')
when = P.time_words(j['time']); striker = rows(me)[0][-1]; star = striker[len(striker) // 2]; star_en = rows(me)[1][-1][len(striker) // 2]
if ch and ch[0]:
    t = f"{CNT[len(ch[0])]} في القائمة الأساسية.. التشكيل الرسمي ل{MA[1:] if MA.startswith('ال') else MA} أمام {OA}"; te = f"{len(ch[0])} {'Change' if len(ch[0]) == 1 else 'Changes'} in the Starting Eleven.. {ME}'s Official Line-up Against {OE}"
    sub = f"{CNT[len(ch[0])]} عن المباراة الماضية"
else:
    t = f"{star} يقود الهجوم.. التشكيل الرسمي ل{MA[1:] if MA.startswith('ال') else MA} أمام {OA}"; te = f"{star_en} Leads the Attack.. {ME}'s Official Line-up Against {OE}"; sub = f"{star} في الهجوم وخطة {me['formation']}"
t = t.replace('تغييرًا واحدًا في', 'تغيير واحد في').replace('تغييرين في', 'تغييران في'); sub = sub.replace('تغييرًا واحدًا', 'تغيير واحد').replace('تغييرين', 'تغييران')
b1 = f"أُعلن التشكيل الرسمي ل{MA[1:] if MA.startswith('ال') else MA} لمواجهة {OA} في {when} اليوم ضمن منافسات {j['league_ar']}. ويبدأ {lines(me)}، بخطة {me['formation']}."
e1 = f"{ME}'s official line-up to face {OE} today at {j['time']} Cairo time in the {j['league']} has been named. They start with {lines_en(me)}, in a {me['formation']} shape."
b2 = e2 = ''
if ch and ch[0]:
    b2 += f"وأجرى المدرب {CNT[len(ch[0])]} عن التشكيل الذي بدأ المباراة الماضية أمام {P.ar(ch[2])}: دخل {listed([P.pname(x) for x in ch[0]])}، وخرج من القائمة الأساسية {listed([P.pname(x) for x in ch[1]])}. "
    e2 += f"The coach made {len(ch[0])} {'change' if len(ch[0]) == 1 else 'changes'} from the team that started the last match against {ch[2]}: {eng(ch[0])} came in, and {eng(ch[1])} dropped out of the starting eleven. "
elif ch: b2 += f"ولم يغيّر المدرب شيئًا في التشكيل الذي بدأ المباراة الماضية أمام {P.ar(ch[2])}. "; e2 += f"The coach kept the same team that started the last match against {ch[2]}. "
if subs: b2 += f"ويجلس على مقاعد البدلاء {listed(subs)}. "; e2 += f"On the bench are {eng(subs_en)}. "
b2 += f"أما {OA} فيبدأ ب{lines(op)}، بخطة {op['formation']}."; e2 += f"{OE} start with {lines_en(op)}, in a {op['formation']} shape."
n = len(ch[0]) if ch else None; atk = len(striker)
if n is None: b3 = f"الخطة {me['formation']} تعني أن الحمل الهجومي على {listed(striker)}، والاختبار الحقيقي هو سرعة وصول الكرة {'إليهم' if atk > 1 else 'إليه'} من الوسط."; e3 = f"The {me['formation']} shape puts the attacking load on {eng(rows(me)[1][-1])}, and the real test is how quickly midfield gets the ball {'to them' if atk > 1 else 'forward'}."
elif n <= 1: b3 = "الثبات على التشكيل رسالة ثقة، لكنه يعني أيضًا أن اللاعبين أنفسهم يتحملون ضغط المباريات. وإذا تعقدت المباراة فستكون دكة البدلاء هي الاختبار الحقيقي للمدرب."; e3 = "Keeping the same team is a show of trust, but it also means the same players carry the load of the fixtures. If the match gets difficult, the bench will be the coach's real test."
elif n <= 3: b3 = f"{CNT[n]} في القائمة الأساسية قرار محسوب: المدرب يجدد دماء الفريق من دون أن يهدم الانسجام. والعين الآن على من نال الفرصة، لأن مكانه في المباراة المقبلة يتحدد الليلة."; e3 = "It is a measured call: the coach freshens the team without breaking its understanding. All eyes are now on those given the chance, because their place in the next match is decided tonight."
else: b3 = f"{CNT[n]} دفعة واحدة مقامرة واضحة. إذا فاز الفريق فسيقال إن المدرب يملك قائمة عميقة، وإذا تعثر فسيكون السؤال الأول عن سبب كل هذا التغيير."; e3 = f"{n} changes at once is a clear gamble. If the team win, people will say the coach has a deep squad; if they stumble, the first question will be why he changed so much."
if n in (2, 3): b3 = b3.replace('تغييرين', 'تغييران', 1)
pics = []
info = f"{j['league_ar']} • {when}"; pr = L.pair(j['home'], j['away'], info)
if pr:
    for p, s in zip(pr, sorted((j['home'], j['away']), key=lambda q: q['team'] not in BIG) if not both else (j['home'], j['away'])):
        rel = f"assets/inline/lineup-{fid}-{len(pics)+1}.jpg"
        from PIL import Image
        Image.open(p).convert('RGB').save(f'{S}/{rel}', quality=86, optimize=True, progressive=True); pics.append([rel, f"التشكيل الرسمي ل{s['ar'][1:] if s['ar'].startswith('ال') else s['ar']}"])
facts = [['المباراة', f"{j['home']['ar']} – {j['away']['ar']}، {when}"], [f'خطة {MA}', me['formation']], [f'خطة {OA}', op['formation']]]; fe = [('Match', f"{j['home']['team']} – {j['away']['team']}, {j['time']} Cairo"), (f"{ME}'s shape", me['formation']), (f"{OE}'s shape", op['formation'])]
if ch: facts.append(['التغييرات', str(n) if n else 'لا شيء']); fe.append(('Changes', str(n) if n else 'None'))
cl = [c for c in (slug_of(MA), slug_of(OA)) if c]
h1 = f"التشكيل الرسمي ل{MA[1:] if MA.startswith('ال') else MA}<br>أمام {OA}"
iso_ = lambda x: re.sub(r'\b\d(?:-\d){2,4}\b', lambda m: '\u2066' + m[0] + '\u2069', x)   # shapes read 4-2-3-1 inside Arabic, not reversed
b1, b2, b3, sub = map(iso_, (b1, b2, b3, sub))
a = (f'\n_n(id="{sid}", images={json.dumps(pics, ensure_ascii=False)}, section={json.dumps("national" if me["team"] == "Egypt" else "league")}, tag={json.dumps(MA, ensure_ascii=False)}, club={json.dumps(BIG[me["team"]][1])}, hero=True, date_ar="{day}", date_iso="{iso}",\n'
     f' title={t!r},\n facts={facts!r},\n body={[b1, b2, b3]!r},\n links=[], card="{sid}", cardspec=dict(tag={MA!r}, date="{day}", big="", h1={h1!r}, sub={sub!r}, clubs={cl!r}))\n')
e = f'# automatic line-up story\nEN = {{{sid!r}: dict(t={te!r}, f={fe!r}, b={[e1, e2, e3]!r}, l=[], c=dict(h1={ME + "s official line-up<br>against " + OE!r}, sub={(str(n) + " changes from the last match") if n and n > 1 else (star_en + " in attack")!r}, tag={ME!r}))}}\n'.replace(f'{ME}s official', f"{ME} official")
print(t, '\n', *facts, '\n', b1, '\n', b2, '\n', b3, '\n\n', te, '\n', e1, '\n', e2, '\n', e3)
compile(a, 'a', 'exec'); compile(e, 'e', 'exec')
if not dry:
    open(G + '/articles_new.py', 'a', encoding='utf-8').write(a); open(f'{G}/news_en/part_auto_{fid}.py', 'w', encoding='utf-8').write(e)
