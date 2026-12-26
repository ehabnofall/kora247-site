#!/bin/bash
# Build images and pages, then publish kora247.online (main branch) and save the source (source branch).
set -e
GEN=/home/claude/gen
SITE=/home/claude/kora247-site
cd "$GEN"
# get any news another run published meanwhile, so we never overwrite it
git -c user.name=Kora247 -c user.email=noreply@kora247.online pull -q --rebase --autostash origin source || true
(cd "$SITE" && git pull -q --rebase --autostash origin main || true)
rm -f /tmp/cards_changed; touch /tmp/cards_changed
python3 cards.py
python3 cards_en.py
# QA GATE 1 (before anything is published): banner layout (text over date/tag/logo/crests, wrong crests)
python3 qa.py cards || { echo 'QA FAILED on banners: fix them, nothing was published'; exit 1; }
python3 - <<'EOF'
from PIL import Image
import glob, os
new = set(open('/tmp/cards_changed').read().split())   # only the banners drawn now (or missing on the site)
for p in glob.glob('/home/claude/gen/cards/*.png'):
    n = os.path.basename(p)[:-4]
    out = f'/home/claude/kora247-site/assets/news/{n}-2026-12-10.jpg'
    if 'cards/' + n not in new and os.path.exists(out): continue
    Image.open(p).convert('RGB').save(out, quality=80, optimize=True, progressive=True)
for p in glob.glob('/home/claude/gen/cards_en/*.png'):
    n = os.path.basename(p)[:-4]
    out = f'/home/claude/kora247-site/assets/news/{n}-en-2026-12-10.jpg'
    if 'cards_en/' + n not in new and os.path.exists(out): continue
    Image.open(p).convert('RGB').save(out, quality=80, optimize=True, progressive=True)
EOF
python3 build.py
# QA GATE 2: built site (broken images/links/og:image)
python3 qa.py site || { echo 'QA FAILED on the built site: nothing was published'; exit 1; }
# QA GATE 2b: the site bot still answers right (only when its code changed)
if ! git diff --quiet HEAD -- bot/bot.src.js bot/make_bot.py; then python3 bot/test_bot.py 2>/dev/null | grep -v '^OK' | tee /tmp/bot_test.txt; grep -q 'BOT TEST OK' /tmp/bot_test.txt || { echo 'BOT TEST FAILED: nothing was published'; exit 1; }; fi
[ -z "$DRYRUN" ] || { echo "DRY RUN: built and checked, nothing published"; exit 0; }
MSG="${1:-Kora247 news update}"
cd "$SITE"
# commit FIRST, then replay on top of what others pushed: a stash here left conflict marks on the live home page (22 Dec 20:58)
git add -A
if ! git diff --cached --quiet; then
  git -c user.name="Kora247" -c user.email="noreply@kora247.online" commit -qm "$MSG"
  # the other account / live job may have pushed meanwhile: replay our commit on top (our freshly built pages win), then push (22 Dec)
  git -c user.name=Kora247 -c user.email=noreply@kora247.online pull -q --rebase -X theirs origin main || { git rebase --abort; echo 'PUSH FAILED: conflict'; exit 1; }
  for try in 1 2 3; do
    # never publish conflict marks
    if git grep -qE '^(<<<<<<< |>>>>>>> )' -- '*.html' '*.js' '*.json' '*.xml' '*.css'; then echo 'PUSH FAILED: conflict marks in pages'; exit 1; fi
    git -c push.negotiate=true push -q origin main && break
    [ $try = 3 ] && { echo 'PUSH FAILED: main rejected 3 times'; exit 1; }
    git -c user.name=Kora247 -c user.email=noreply@kora247.online pull -q --rebase -X theirs origin main || { git rebase --abort; echo 'PUSH FAILED: conflict'; exit 1; }
  done
fi
cd "$GEN"
git add -A
if ! git diff --cached --quiet; then
  git -c user.name="Kora247" -c user.email="noreply@kora247.online" commit -qm "$MSG"
  git pull -q --rebase --autostash origin source || true   # the other account may have pushed meanwhile (22 Dec)
  git -c push.negotiate=true push -q origin source
fi
# QA GATE 3 (after publishing): wait for the GitHub Pages deploy of our commit and report its result
SHA=$(git -C "$SITE" rev-parse HEAD)
for i in $(seq 1 18); do
  R=$(gh api "repos/ehabnofall/kora247-site/actions/runs?per_page=6" --jq '[.workflow_runs[]|select(.name=="pages build and deployment")][0]|"\(.status) \(.conclusion) \(.head_sha)"' 2>/dev/null || true)
  case "$R" in completed\ success*) echo "deploy OK ($R)"; break;; completed\ failure*) echo "DEPLOY FAILED: $R"; break;; esac
  sleep 10
done
echo "published (check the live site in a browser: new story page + home + 1 banner, see CLAUDE.md QA)"
