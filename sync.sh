#!/bin/bash
# put the site's current app screens inside the app (run before every push)
S=${1:-/home/claude/kora247-site}; A=src/main/assets/shell; rm -rf $A
python3 - "$S" "$A" <<'P'
import json, os, shutil, sys
s, a = sys.argv[1:]
for p in list(json.load(open(s + '/m/shell.json'))['files']) + ['m/shell.json']: os.makedirs(os.path.dirname(f'{a}/{p}'), exist_ok=True); shutil.copy(f'{s}/{p}', f'{a}/{p}')
P
du -sh $A
