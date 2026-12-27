# Sync of the live job with main (27 Dec 2026: two writers of live/matches/*.json left the job in a half-finished rebase, and nothing was pushed for 15 minutes in the middle of a match).
# usage: bash tools/live_sync.sh pull | push. The job's own live/ files win over the ones on main; everything else comes from main. Never leaves a rebase or a conflict behind.
export GIT_EDITOR=true
rm -rf /tmp/live_keep; cp -r live /tmp/live_keep      # as the job wrote it, before git touches anything
rescue(){
  git rebase --abort 2>/dev/null; git merge --abort 2>/dev/null; git stash drop -q 2>/dev/null
  git fetch -q origin main && git reset -q --hard origin/main || return 1
  python3 - <<'P'
import os, shutil, json
for d, _, fs in os.walk('/tmp/live_keep'):
    for f in fs:
        s = os.path.join(d, f); t = os.path.join('live', os.path.relpath(s, '/tmp/live_keep'))
        if '/matches' in d and os.path.exists(t): continue      # match pages: main is as good, the next poll writes them again
        if f.endswith('.json'):
            try: json.load(open(s, encoding='utf-8'))
            except Exception: print('live_sync: broken', s); continue
        os.makedirs(os.path.dirname(t), exist_ok=True); shutil.copy2(s, t)
P
  echo "live_sync: rescued"; }
bad(){ [ -d .git/rebase-merge ] || [ -d .git/rebase-apply ] || [ -n "$(git ls-files -u)" ]; }
if [ "$1" = pull ]; then
  bad && rescue
  git pull -q --rebase --autostash -X theirs origin main; if [ $? -ne 0 ] || bad; then rescue; fi
else
  for i in 1 2 3; do
    if git pull -q --rebase -X theirs origin main && ! bad && git push -q origin HEAD:main; then exit 0; fi
    rescue && git add live && { git diff --cached --quiet || git commit -q -m "Live scores update"; }
  done
fi
exit 0
