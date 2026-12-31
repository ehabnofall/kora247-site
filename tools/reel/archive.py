"""Keep every Kora247 video on the site for good (BOBOS 21 Dec 2026: «نحتفظ بالفيديوهات كلها على الموقع عشان نكتر الصفحات عشان جوجل»).

  python3 tools/reel/archive.py VIDEO.mp4 ID [META.json] [--when ISO]

- makes a web copy (720x1280, ~2 MB) + poster,
- appends them to branch "videos" (never force-pushed, so old files stay) under v/ID.mp4 and v/ID.jpg,
- adds/updates the entry in videos/videos.json on the checked-out main (newest first).
The gen build (videos.py) turns videos/videos.json into one page per video: videos/ID.html, plus videos.html.
META.json = the file make_reel.meta() writes beside each reel: {"title", "caption", "items": [{"id","title"}]}.
"""
import json, os, subprocess, sys, tempfile, datetime as dt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
REPO = os.environ.get('GITHUB_REPOSITORY', 'ehabnofall/kora247-site')
CAIRO = dt.timezone(dt.timedelta(hours=2))


def sh(*a, cwd=None):
    return subprocess.run(a, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def push_url():
    tok = os.environ.get('GITHUB_TOKEN')
    return f'https://x-access-token:{tok}@github.com/{REPO}.git' if tok else f'https://github.com/{REPO}.git'


def main():
    args = [a for a in sys.argv[1:]]
    when = None
    if '--when' in args:
        i = args.index('--when'); when = args[i + 1]; del args[i:i + 2]
    pos = '8'  # second of the poster picture
    if '--poster' in args:
        i = args.index('--poster'); pos = args[i + 1]; del args[i:i + 2]
    mp4, vid = args[0], args[1]
    meta = json.load(open(args[2], encoding='utf-8')) if len(args) > 2 and os.path.exists(args[2]) else {}
    tmp = tempfile.mkdtemp()
    web, jpg = os.path.join(tmp, vid + '.mp4'), os.path.join(tmp, vid + '.jpg')
    sh('ffmpeg', '-y', '-loglevel', 'error', '-i', mp4, '-vf', 'scale=720:1280', '-c:v', 'libx264', '-preset', 'veryfast',
       '-crf', '28', '-c:a', 'aac', '-b:a', '112k', '-movflags', '+faststart', web)
    sh('ffmpeg', '-y', '-loglevel', 'error', '-ss', pos, '-i', mp4, '-frames:v', '1', '-vf', 'scale=720:1280', '-q:v', '4', jpg)
    dur = float(sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', web) or 0)
    # branch "videos": only the new files travel (blobless, sparse clone); history is kept
    rep = os.path.join(tmp, 'rep')
    try:
        sh('git', 'clone', '-q', '--depth', '1', '--filter=blob:none', '--no-checkout', '-b', 'videos', push_url(), rep)
        sh('git', 'sparse-checkout', 'set', '--no-cone', 'README.md', cwd=rep)
        sh('git', 'checkout', '-q', 'videos', cwd=rep)
    except subprocess.CalledProcessError:
        os.makedirs(rep, exist_ok=True)
        sh('git', 'init', '-q', '-b', 'videos', cwd=rep)
        open(os.path.join(rep, 'README.md'), 'w').write('Kora247 video archive (append-only, served through jsDelivr).\n')
    os.makedirs(os.path.join(rep, 'v'), exist_ok=True)
    for f in (web, jpg):
        os.replace(f, os.path.join(rep, 'v', os.path.basename(f)))
    sh('git', 'add', '-f', '--sparse', 'README.md', f'v/{vid}.mp4', f'v/{vid}.jpg', cwd=rep)
    sh('git', '-c', 'user.name=Kora247', '-c', 'user.email=noreply@kora247.online', 'commit', '-q', '-m', f'video {vid}', cwd=rep)
    sh('git', 'push', '-q', push_url(), 'HEAD:videos', cwd=rep)
    sha = sh('git', 'rev-parse', 'HEAD', cwd=rep)
    cdn = f'https://cdn.jsdelivr.net/gh/{REPO}@{sha}/v/{vid}'
    made = when or dt.datetime.now(CAIRO).isoformat(timespec='seconds')
    entry = dict(id=vid, title=meta.get('title', vid).replace(' | Kora247', ''), caption=meta.get('caption', ''),
                 items=meta.get('items', []), made=made, dur=round(dur, 1), mp4=cdn + '.mp4', jpg=cdn + '.jpg')
    p = os.path.join(ROOT, 'videos', 'videos.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    try: lst = json.load(open(p, encoding='utf-8'))
    except Exception: lst = []
    lst = [e for e in lst if e['id'] != vid] + [entry]
    lst.sort(key=lambda e: e['made'], reverse=True)
    json.dump(lst, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('archived', vid, sha[:8], round(dur, 1), 's')
    return vid


if __name__ == '__main__':
    main()
