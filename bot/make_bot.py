"""Builds kora247-site/assets/bot.js from bot.src.js (club names filled in). Run: python3 make_bot.py"""
import json, sys, os
SITE = '/home/claude/kora247-site'
sys.path.insert(0, SITE + '/tools'); os.chdir(SITE)
from wa_text import ar, LCOMP, FIX
from banner import CREST
T = json.load(open('live/tables.json'))['leagues']; D = json.load(open('live/data.json'))
teams = [r['team'] for r in D['egypt_table']] + [r['team'] for l in T.values() for r in l['rows']]
names = {t: ar(t) for t in teams}
names['Al-Ittihad FC'] = 'اتحاد جدة'
names['Inter'] = 'إنتر ميلان'; names['AC Milan'] = 'ميلان'; names['Konyaspor'] = 'كونيا سبور'
os.system('git checkout -q live/wa.json')   # importing wa_text rewrites it
L = json.load(open('lang-en.json')); P = dict(L['s']); P.update(L['n'])
EN = {'Masr': 'ZED', 'Petrojet': 'Suez FC (Petrojet)', 'Al Ahly': 'Al Ahly', 'Al-Ittihad FC': 'Al Ittihad (Jeddah)', 'Al-Ahli Jeddah': 'Al Ahli (Saudi)', 'Inter': 'Inter Milan', 'AC Milan': 'AC Milan',
      'Al-Hilal Saudi FC': 'Al Hilal', 'Al-Nassr': 'Al Nassr', 'Zamalek SC': 'Zamalek', 'Pyramids FC': 'Pyramids', 'Paris Saint Germain': 'Paris Saint-Germain', 'Bayern München': 'Bayern Munich'}
ENL = {233: 'Egyptian League', 714: 'Egypt Cup', 895: 'League Cup', 12: 'CAF Champions League', 20: 'CAF Confederation Cup', 6: 'Africa Cup of Nations', 29: 'World Cup qualifying', 1: 'World Cup', 2: 'Champions League',
       3: 'Europa League', 848: 'Conference League', 39: 'Premier League', 48: 'EFL Cup', 45: 'FA Cup', 140: 'La Liga', 143: 'Copa del Rey', 135: 'Serie A', 137: 'Coppa Italia', 78: 'Bundesliga', 81: 'DFB-Pokal',
       61: 'Ligue 1', 66: 'Coupe de France', 307: 'Saudi League', 203: 'Turkish League', 10: 'Friendly'}
namesen = {t: EN.get(t) or P.get(names[t]) or t for t in names}
# the English stories the bot searches
def day(x):
    for m_ in ('d', 'm'):
        for a, b in L[m_].items(): x = x.replace(a, b)
    return x
idx = []
for e in json.load(open('search.json')):
    f = 'en-news/' + e['u'].split('/')[-1][:-5] + '.json'
    if not e['u'].startswith('/news/') or not os.path.exists(f): continue
    t = json.load(open(f))['s']
    T_ = t.get(e['t']) or P.get(e['t'])
    if not T_: continue
    v_ = [v for k, v in t.items() if k != e['t'] and v not in P.values() and 'December 2026' != v[-13:]]
    n_ = next((i for i, v in enumerate(v_) if len(v) > 110), 0)
    x = ' '.join(v_[:n_]) + ' ¦ ' + ' '.join(v_[n_:])
    idx.append({'u': e['u'], 't': T_, 'g': P.get(e['g'], e['g']), 'd': day(e['d']), 'x': x[:1100]})
json.dump(idx, open('search-en.json', 'w'), ensure_ascii=False); print('search-en', len(idx))
crest = {t: (FIX[t][1] if t in FIX else CREST.get(ar(t))) for t in teams}
crest = {t: c for t, c in crest.items() if c and os.path.exists(f'assets/clubs/{c}.png')}; print('no crest:', [t for t in teams if t not in crest])
s = open('/home/claude/gen/bot/bot.src.js').read()
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
s = s.replace('__CR__', J(crest)).replace('__NAMESEN__', J(namesen)).replace('__COMPEN__', J(ENL)).replace('__NAMES__', J(names)).replace('__COMP__', J(LCOMP))
open('assets/bot.js', 'w').write(s); print('bot.js', len(s))
