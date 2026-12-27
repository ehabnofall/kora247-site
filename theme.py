"""THE WHITE LOOK (BOBOS chose «أبيض نضيف» on 27 Dec 2026). Runs last in build.py, on every page and page script just written:
the generators still write the old dark colours, this file turns them into the light ones, by property (background / border / text).
A page already done carries <!--light-->. Footer, logo, his red buttons and the pictures stay as they are. New dark colour in a generator = add it here
(python3 theme_check.py lists text that is hard to read)."""
import re, os, glob, hashlib
BG = {**dict.fromkeys(('#0d0d0f', '#0f0f11', '#050506', '#0b0b0d'), '#f3f4f6'),
      **dict.fromkeys(('#18181b', '#141416', '#141417', '#17171a', '#1b1b1f', '#19191c', '#1a1a1e', '#1a1a1d', '#16161a', '#151518', '#1c1c20', '#1c1c1f', '#121214', '#111113', '#101012'), '#ffffff'),
      **dict.fromkeys(('#1d1d21', '#1f1f24', '#222226', '#2a2a2e', '#26262b', '#2b2b30', '#202024', '#232327', '#242428', '#333', '#2e2e33', '#3a3a40', '#303036'), '#eceef2'),
      '#221012': '#fdecec', '#2a1215': '#fdecec', '#102216': '#e6f6ec'}
LINE = {**dict.fromkeys(('#222', '#26262a', '#26262b', '#2a2a2e', '#2c2c32', '#2e2e33', '#33333a', '#333', '#3a3a40', '#1f1f24', '#222226'), '#e2e4e9'),
        **dict.fromkeys(('#4a4a52', '#55555c', '#555', '#5f5f5f', '#44444b', '#666'), '#c5cad4')}
INK = {**dict.fromkeys(('#f2f2f2', '#e6e6e6', '#e0e0e0', '#e8e8e8', '#eee', '#eeeeee', '#f5f5f5', '#ededed'), '#17181c'),
       **dict.fromkeys(('#d8d8d8', '#d6d6d6', '#cfcfcf', '#ddd', '#c3c8d0', '#ccc', '#d0d0d0'), '#33363f'),
       **dict.fromkeys(('#bdbdbd', '#b5b5b5', '#9a9a9a', '#8a8a8a', '#777', '#999', '#aaa', '#a0a0a0', '#888', '#9a9aa2', '#b0b0b0'), '#5a606d'),
       **dict.fromkeys(('#ff7a7a', '#ff5c5c', '#ff6b6b', '#f87171', '#ff8f8f', '#ff3b3b', '#ff5a5a', '#ff4747', '#ff9a9a'), '#c40d0d'),
       **dict.fromkeys(('#4ade80', '#22e55c', '#35c766', '#34d399'), '#0f7a37'),
       **dict.fromkeys(('#facc15', '#ffd21f', '#ffd54a', '#ffd166', '#fbbf24'), '#8a5a00'), '#7ab8ff': '#1557b0', '#60a5fa': '#1557b0'}
HEAD_OLD = 'radial-gradient(ellipse at 20% 0%, rgba(217,15,15,.35), transparent 55%), radial-gradient(ellipse at 85% 120%, rgba(200,200,210,.18), transparent 50%), linear-gradient(180deg,#1b1b1f 0%,#0b0b0d 100%)'
HEX = re.compile(r'#[0-9a-fA-F]{3,8}\b')
DECL = re.compile(r'''(?<![\w-])(background(?:-color|-image)?|border(?:-(?:top|bottom|left|right|color|inline-start|inline-end|block|inline)(?:-color)?)?|outline|color|--c)(\s*:\s*|\s*=\s*['"])([^;"'}<>`]*)''')
def _d(m):
    p, sep, v = m.groups()
    T = BG if p.startswith('background') else INK if p in ('color', '--c') else LINE
    if p.startswith('background') and '#ff' in v.lower() and 'gradient' in v: return m[0]          # button plates
    if p.startswith('background') and re.match(r'linear-gradient\(#3a3a40', v): return m[0]
    v = HEX.sub(lambda h: T.get(h[0].lower(), h[0]), v)
    if p.startswith('background'): v = re.sub(r'^rgba\(255, ?255, ?255, ?(0?\.0\d+|0?\.1\d*)\)', '#f3f4f6', v)
    if T is LINE: v = re.sub(r'rgba\(255, ?255, ?255, ?0?\.[0-2]\d*\)', '#e2e4e9', v)
    return p + sep + v
# white words with no background of their own stood on a dark card: dark now (css rules and style="" alike)
BLOCK = re.compile(r'''(style="[^"]*"|\{[^{}]*\}|cssText\s*=\s*(?:"[^"]*"|'[^']*'))''')
def _w(m): return m[0] if re.search(r'background[^;]*(#|gradient|url|rgba\((?:0|200|217),)', m[0]) or 'position:absolute' in m[0] else re.sub(r'(?<![\w-])(color\s*:\s*)(#fff(?:fff)?|white)\b', r'\1#17181c', m[0])
QUOT = re.compile(r'''(['"])(#[0-9a-fA-F]{3,6})\1''')
def _q(m): h = m[2].lower(); return m[1] + (INK.get(h) or BG.get(h) or m[2]) + m[1]
KEEP = re.compile(r'(<footer.*?</footer>|<section id="k247-wacard".*?</section>|<section style="background: #d90f0f.*?</section>|<!--keep-->.*?<!--/keep-->|(?:^|(?<=[}\n>]))[^{}<>\n]*\.(?:b3d|n3d)[^{}]*\{[^}]*\})', re.S)
def light(s):
    s = s.replace('''/* Tottenham's crest is dark blue: white on our dark pages */img[src*="clubs/tottenham.png"]''', '''.tb img[src*="clubs/tottenham.png"]''')
    s = s.replace(HEAD_OLD, 'linear-gradient(180deg,#ffffff,#eceef2)').replace('box-shadow: inset 0 -1px 0 #9a9aa2', 'box-shadow: none')
    s = s.replace('radial-gradient(ellipse 60% 75% at 50% 50%,rgba(210,25,35,.55) 0%,rgba(150,15,25,.38) 30%,rgba(70,8,14,.22) 58%,#050506 100%)', '#f3f4f6')
    s = s.replace('linear-gradient(115deg,#0d3a20,#0b2416 55%,#1a0a0c)', 'linear-gradient(120deg,#13823e,#07552a)').replace('<section id="k247-wacard" style="background:#0d0d0f', '<section id="k247-wacard" style="background:#f3f4f6')
    out = ''.join(x if i % 2 else QUOT.sub(_q, BLOCK.sub(_w, DECL.sub(_d, x))) for i, x in enumerate(KEEP.split(s)))
    out = out.replace('<meta name="theme-color" content="#0d0d0f">', '<meta name="theme-color" content="#ffffff">').replace('content="black-translucent"', 'content="default"')
    return re.sub(r'box-shadow:\s*0 \d+px \d+px rgba\(0,0,0,\.[4-6]\d*\)', 'box-shadow: 0 3px 12px rgba(20,20,40,.16)', out)
def run(SITE):
    v = {}
    for js in ('egypt-live.js', 'live-core.js'):
        f = f'{SITE}/assets/{js}'; s = open(f, encoding='utf-8').read()
        if not s.startswith('/*light*/'): s = '/*light*/' + light(s); open(f, 'w', encoding='utf-8').write(s)
        v[js] = hashlib.md5(s.encode()).hexdigest()[:8]
    f = f'{SITE}/app.js'; s = open(f, encoding='utf-8').read()          # search results, visitor line
    if not s.startswith('/*light*/'): s = '/*light*/' + light(s); open(f, 'w', encoding='utf-8').write(s)
    app = hashlib.md5(s.encode()).hexdigest()[:8]; n = 0
    for f in glob.glob(f'{SITE}/*.html') + [x for d in ('news', 'maqalat', 'videos', 'live') for x in glob.glob(f'{SITE}/{d}/*.html')] + [f'{SITE}/assets/manual-tpl.html']:
        s = open(f, encoding='utf-8').read()
        if '<!--light-->' in s or os.path.basename(f).startswith(('google', 'relay')): continue
        s = light(s)
        for js, h in v.items(): s = re.sub(r'(assets/%s)(\?v=[\w.]+)?' % re.escape(js), r'\1?v=' + h, s)
        s = re.sub(r'(src="/app\.js)\?v=\w+', r'\1?v=' + app, s)
        s = s.replace('</head>', '<!--light--></head>', 1); open(f, 'w', encoding='utf-8').write(s); n += 1
    print('light theme:', n, 'pages')
if __name__ == '__main__':
    import sys; run(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kora247-site')
