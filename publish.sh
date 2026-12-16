#!/bin/bash
# Build images and pages, then publish kora247.online (main branch) and save the source (source branch).
set -e
GEN=/home/claude/gen
SITE=/home/claude/kora247-site
cd "$GEN"
# get any news another run published meanwhile, so we never overwrite it
git -c user.name=Kora247 -c user.email=noreply@kora247.online pull -q --rebase --autostash origin source || true
(cd "$SITE" && git pull -q --rebase --autostash origin main || true)
python3 cards.py
python3 cards_en.py
python3 - <<'EOF'
from PIL import Image
import glob, os
for p in glob.glob('/home/claude/gen/cards/*.png'):
    n = os.path.basename(p)[:-4]
    out = f'/home/claude/kora247-site/assets/news/{n}-2026-12-10.jpg'
    Image.open(p).convert('RGB').save(out, quality=80, optimize=True, progressive=True)
for p in glob.glob('/home/claude/gen/cards_en/*.png'):
    n = os.path.basename(p)[:-4]
    out = f'/home/claude/kora247-site/assets/news/{n}-en-2026-12-10.jpg'
    Image.open(p).convert('RGB').save(out, quality=80, optimize=True, progressive=True)
EOF
python3 build.py
MSG="${1:-Kora247 news update}"
cd "$SITE"
git pull -q --rebase --autostash origin main || true
git add -A
if ! git diff --cached --quiet; then
  git -c user.name="Kora247" -c user.email="noreply@kora247.online" commit -qm "$MSG"
  git -c push.negotiate=true push -q origin main
fi
cd "$GEN"
git add -A
if ! git diff --cached --quiet; then
  git -c user.name="Kora247" -c user.email="noreply@kora247.online" commit -qm "$MSG"
  git -c push.negotiate=true push -q origin source
fi
echo "published"
