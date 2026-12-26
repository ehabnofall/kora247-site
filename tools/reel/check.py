"""Called every 2 minutes by the live job. Starts the Reels workflow once per slot per day (Cairo time):
matchday 09:30 (only when Al Ahly or Zamalek play), morning 11:00, noon 16:00, evening 23:30 (after the results). State: live/reels.json."""
import json, subprocess, datetime as dt
CAIRO = dt.timezone(dt.timedelta(hours=2))
WINDOWS = {'matchday': ((9, 30), (10, 29)), 'morning': ((11, 0), (11, 59)), 'noon': ((16, 0), (16, 59)), 'evening': ((23, 30), (23, 59))}
P = 'live/reels.json'
def plays_today():
    try:
        if json.load(open('matchday.json')).get('date') == dt.datetime.now(CAIRO).strftime('%Y-%m-%d'): return True
    except Exception: pass
    try:
        f = json.load(open('live/data.json'))['fixtures']
        return any(x.get('status') in ('NS', 'TBD') and any(n in (x['home'], x['away']) for n in ('Al Ahly', 'Zamalek SC', 'Zamalek')) for x in f)
    except Exception: return False
now = dt.datetime.now(CAIRO); hm = (now.hour, now.minute); day = now.strftime('%Y-%m-%d')
try: st = json.load(open(P))
except Exception: st = {}
trig = st.setdefault('triggered', {})
for k in list(trig):
    if k < (now - dt.timedelta(days=7)).strftime('%Y-%m-%d'): del trig[k]
for slot, (a, b) in WINDOWS.items():
    if slot == 'matchday' and not plays_today(): continue
    if a <= hm <= b and slot not in trig.get(day, []) and slot not in st.get('posted', {}).get(day, []):
        r = subprocess.run(['gh', 'workflow', 'run', 'reels.yml', '-f', 'slot=' + slot], capture_output=True, text=True)
        print('reel trigger', slot, r.returncode, r.stderr.strip()[:200])
        if r.returncode == 0:
            trig.setdefault(day, []).append(slot)
json.dump(st, open(P, 'w'), ensure_ascii=False)
try:      # the eve of a league round: matches + table on the pages and stories (tools/round_post.py)
    r = subprocess.run(['python3', 'tools/round_post.py', 'check'], capture_output=True, text=True, timeout=60); print(r.stdout.strip() or r.stderr.strip()[-200:])
except Exception as e: print('round_post check', e)
