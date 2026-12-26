"""Builds kora247-site/assets/bot.js from bot.src.js (club names filled in). Run: python3 make_bot.py"""
import json, sys, os
SITE = '/home/claude/kora247-site'
sys.path.insert(0, SITE + '/tools'); os.chdir(SITE)
from wa_text import ar, LCOMP
T = json.load(open('live/tables.json'))['leagues']; D = json.load(open('live/data.json'))
teams = [r['team'] for r in D['egypt_table']] + [r['team'] for l in T.values() for r in l['rows']]
names = {t: ar(t) for t in teams}
names['Al-Ittihad FC'] = 'اتحاد جدة'
names['Inter'] = 'إنتر ميلان'; names['AC Milan'] = 'ميلان'; names['Konyaspor'] = 'كونيا سبور'
os.system('git checkout -q live/wa.json')   # importing wa_text rewrites it
s = open('/home/claude/gen/bot/bot.src.js').read()
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
s = s.replace('__NAMES__', J(names)).replace('__COMP__', J(LCOMP))
open('assets/bot.js', 'w').write(s); print('bot.js', len(s))
