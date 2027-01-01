# builds the draft LOCALLY (nothing published), makes the two reading PDFs, then puts both working copies back
set -e
Q=/home/claude/gen/figures/qams; S=/home/claude/kora247-site; cd /home/claude/gen
cp $Q/sami-qamsan.png /tmp/sq.png; python3 - <<'P'
from PIL import Image
S='/home/claude/kora247-site/assets/';Q='/home/claude/gen/figures/qams/'
Image.open(Q+'sami-qamsan.png').save(S+'players/ahly/sami-qamsan.webp',quality=92,method=6)
Image.open(Q+'line-1.png').convert('RGB').save(S+'news/in/qamsan-line-2027-01-02.webp',quality=88,method=6)
import json
J=S+'players/players.json';d=json.load(open(J,encoding='utf-8'));d['ahly']['sami-qamsan']={'ar':'سامي قمصان','id':None,'no':None,'bust':True,'coach':True};json.dump(d,open(J,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
for n in('matches','halves','ceramica-35'):Image.open(Q+n+'.png').convert('RGB').save(S+f'news/in/qamsan-{n}-2027-01-02.webp',quality=90,method=6)
P
python3 $Q/draft.py
[ "$1" = publish ] && { python3 $Q/en.py; exit 0; }
DRYRUN=1 timeout 560 bash publish.sh draft 2>&1 | grep -E "QA|DRY|FAIL|rror"
