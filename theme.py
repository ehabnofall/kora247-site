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
       **dict.fromkeys(('#ff7a7a', '#ff4d4d', '#ff5c5c', '#ff6b6b', '#f87171', '#ff8f8f', '#ff3b3b', '#ff5a5a', '#ff4747', '#ff9a9a'), '#c40d0d'),
       **dict.fromkeys(('#4ade80', '#22e55c', '#35c766', '#34d399'), '#0f7a37'),
       **dict.fromkeys(('#facc15', '#ffd21f', '#ffd54a', '#ffd166', '#fbbf24'), '#8a5a00'), '#7ab8ff': '#1557b0', '#60a5fa': '#1557b0'}
HEAD_OLD = 'radial-gradient(ellipse at 20% 0%, rgba(217,15,15,.35), transparent 55%), radial-gradient(ellipse at 85% 120%, rgba(200,200,210,.18), transparent 50%), linear-gradient(180deg,#1b1b1f 0%,#0b0b0d 100%)'
# TWO LOOKS (27 Dec): every mapped colour becomes var(--name,<light>); assets/theme.css gives the light and the dark value, the visitor picks with the sun/moon button (dark = the old colours)
DUAL = os.environ.get('K247_DUAL', '0') == '1'
VARS = {}
def V(k, old, new):
    if not DUAL or old == new: return new
    n = k + (old.lstrip('#') if old.startswith('#') else hashlib.md5(old.encode()).hexdigest()[:6]); VARS[n] = (new, old)
    return f'var(--{n},{new})'
REEL_OLD = 'radial-gradient(ellipse 60% 75% at 50% 50%,rgba(210,25,35,.55) 0%,rgba(150,15,25,.38) 30%,rgba(70,8,14,.22) 58%,#050506 100%)'
HEX = re.compile(r'#[0-9a-fA-F]{3,8}\b')
DECL = re.compile(r'''(?<![\w-])(background(?:-color|-image)?|border(?:-(?:top|bottom|left|right|color|inline-start|inline-end|block|inline)(?:-color)?)?|outline|color|--c)(\s*:\s*|\s*=\s*['"])([^;"'}<>`]*)''')
def _d(m):
    p, sep, v = m.groups()
    T, k = (BG, 'kb') if p.startswith('background') else (INK, 'kt') if p in ('color', '--c') else (LINE, 'kl')
    if p.startswith('background') and '#ff' in v.lower() and 'gradient' in v: return m[0]          # button plates
    if p.startswith('background') and re.match(r'linear-gradient\(#3a3a40', v): return m[0]
    v = HEX.sub(lambda h: V(k, h[0].lower(), T[h[0].lower()]) if h[0].lower() in T else h[0], v)
    if p.startswith('background'): v = re.sub(r'^rgba\(255, ?255, ?255, ?(0?\.0\d+|0?\.1\d*)\)', lambda m: V('kb', m[0], '#f3f4f6'), v)
    if T is LINE: v = re.sub(r'rgba\(255, ?255, ?255, ?0?\.[0-2]\d*\)', lambda m: V('kl', m[0], '#e2e4e9'), v)
    return p + sep + v
# white words with no background of their own stood on a dark card: dark now (css rules and style="" alike)
BLOCK = re.compile(r'''(style="[^"]*"|\{[^{}]*\}|cssText\s*=\s*(?:"[^"]*"|'[^']*'))''')
def _w(m): return m[0] if re.search(r'background[^;]*(#|gradient|url|rgba\((?:0|200|217),)', m[0]) or 'position:absolute' in m[0] else re.sub(r'(?<![\w-])(color\s*:\s*)(#fff(?:fff)?|white)\b', lambda c: c[1] + V('kt', '#ffffff', '#17181c'), m[0])
QUOT = re.compile(r'''(['"])(#[0-9a-fA-F]{3,6})\1''')
def _q(m): h = m[2].lower(); return m[1] + (V('kt', h, INK[h]) if h in INK else V('kb', h, BG[h]) if h in BG else m[2]) + m[1]
KEEP = re.compile(r'(<footer.*?</footer>|<section id="k247-wacard".*?</section>|<section style="background: #d90f0f.*?</section>|<!--keep-->.*?<!--/keep-->|(?:^|(?<=[}\n>]))[^{}<>\n]*\.(?:b3d|n3d)[^{}]*\{[^}]*\})', re.S)
def light(s):
    s = s.replace('''/* Tottenham's crest is dark blue: white on our dark pages */img[src*="clubs/tottenham.png"]''', '''.tb img[src*="clubs/tottenham.png"]''')
    s = s.replace(HEAD_OLD, V('kg', HEAD_OLD, 'linear-gradient(180deg,#ffffff,#eceef2)')).replace('box-shadow: inset 0 -1px 0 #9a9aa2', 'box-shadow: none')
    s = s.replace(REEL_OLD, V('kg', REEL_OLD, '#f3f4f6'))
    s = s.replace('linear-gradient(115deg,#0d3a20,#0b2416 55%,#1a0a0c)', 'linear-gradient(120deg,#13823e,#07552a)').replace('<section id="k247-wacard" style="background:#0d0d0f', '<section id="k247-wacard" style="background:' + V('kb', '#0d0d0f', '#f3f4f6'))
    out = ''.join(x if i % 2 else QUOT.sub(_q, BLOCK.sub(_w, DECL.sub(_d, x))) for i, x in enumerate(KEEP.split(s)))
    out = out.replace('<meta name="theme-color" content="#0d0d0f">', '<meta name="theme-color" content="#ffffff">').replace('content="black-translucent"', 'content="default"')
    return re.sub(r'box-shadow:\s*0 \d+px \d+px rgba\(0,0,0,\.[4-6]\d*\)', 'box-shadow: 0 3px 12px rgba(20,20,40,.16)', out)
BOT_DARK = '--bq1:#141417;--bq2:#3a3a40;--bq3:#fff;--bq4:#26262b;--bq5:#ff8f8f;--bq6:#c9c9cf;--bq7:#1d1d21;--bq8:#0d0d0f;--bq9:#fff;'
BTN_CSS = """.k-th{position:relative;display:inline-flex;align-items:center;max-width:100%}.k-th #q{padding-inline-end:46px!important;text-overflow:ellipsis}.k-th #q::placeholder{text-overflow:ellipsis}
#k-theme{position:absolute;inset-inline-end:4px;top:50%;transform:translateY(-50%);width:38px;height:38px;border-radius:50%;border:0;padding:0;cursor:pointer;display:flex;align-items:center;justify-content:center;background:#d90f0f;color:#fff;-webkit-tap-highlight-color:transparent}
#k-theme svg{width:21px;height:21px;display:block}#k-theme .su{display:none}html[data-theme=dark] #k-theme .su{display:block}html[data-theme=dark] #k-theme .mo{display:none}
html[data-theme=dark] img[src*="clubs/tottenham.png"]{filter:brightness(0) invert(1)}
"""
THEME_JS = """/* two looks: white (default) and dark; the choice stays on this device */
(function(){var H=document.documentElement,K='k247theme',t='';try{t=localStorage.getItem(K)||''}catch(e){}
function meta(){var m=document.querySelector('meta[name="theme-color"]');if(m)m.content=H.dataset.theme==='dark'?'#0d0d0f':'#ffffff'}
if(t==='dark')H.dataset.theme='dark';
function add(){meta();var q=document.getElementById('q');if(!q||document.getElementById('k-theme'))return;
var w=document.createElement('span');w.className='k-th';q.parentNode.insertBefore(w,q);w.appendChild(q);
var b=document.createElement('button');b.id='k-theme';b.type='button';
b.innerHTML='<svg class="mo" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.7 14.6A8.8 8.8 0 0 1 9.4 3.3a.6.6 0 0 0-.8-.7 9.9 9.9 0 1 0 12.8 12.8.6.6 0 0 0-.7-.8z"/></svg><svg class="su" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.4" fill="currentColor"/><path d="M12 1.8v2.4M12 19.8v2.4M1.8 12h2.4M19.8 12h2.4M4.8 4.8l1.7 1.7M17.5 17.5l1.7 1.7M4.8 19.2l1.7-1.7M17.5 6.5l1.7-1.7"/></svg>';
function lab(){var d=H.dataset.theme==='dark',en=false;try{en=localStorage.getItem('k247lang')==='en'}catch(e){}b.title=d?(en?'Light look':'الشكل الفاتح'):(en?'Dark look':'الشكل الغامق');b.setAttribute('aria-label',b.title)}
b.onclick=function(){var d=H.dataset.theme==='dark';if(d)delete H.dataset.theme;else H.dataset.theme='dark';try{if(d)localStorage.removeItem(K);else localStorage.setItem(K,'dark')}catch(e){}meta();lab()};
lab();w.appendChild(b)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',add);else add();})();
"""
def run(SITE):
    v = {}
    for js in ('egypt-live.js', 'live-core.js'):
        f = f'{SITE}/assets/{js}'; s = open(f, encoding='utf-8').read()
        if not s.startswith('/*light*/'): s = '/*light*/' + light(s); open(f, 'w', encoding='utf-8').write(s)
        v[js] = hashlib.md5(s.encode()).hexdigest()[:8]
    f = f'{SITE}/app.js'; s = open(f, encoding='utf-8').read()          # search results, visitor line
    if not s.startswith('/*light*/'): s = '/*light*/' + light(s); open(f, 'w', encoding='utf-8').write(s)
    app = hashlib.md5(s.encode()).hexdigest()[:8]; n = 0; done = []
    for f in glob.glob(f'{SITE}/*.html') + [x for d in ('news', 'maqalat', 'videos', 'live') for x in glob.glob(f'{SITE}/{d}/*.html')] + [f'{SITE}/assets/manual-tpl.html']:
        s = open(f, encoding='utf-8').read()
        if '<!--light-->' in s or os.path.basename(f).startswith(('google', 'relay')): continue
        s = light(s)
        for js, h in v.items(): s = re.sub(r'(assets/%s)(\?v=[\w.]+)?' % re.escape(js), r'\1?v=' + h, s)
        s = re.sub(r'(src="/app\.js)\?v=\w+', r'\1?v=' + app, s)
        s = s.replace('</head>', '<!--light--></head>', 1)
        if DUAL: s = s.replace('<style', '<link rel="stylesheet" href="/assets/theme.css?v=@TV@"><script src="/assets/theme.js?v=@TV@"></script>\n<style', 1); done.append(f)
        open(f, 'w', encoding='utf-8').write(s); n += 1
    if DUAL:
        css = ':root{' + ''.join(f'--{k}:{a};' for k, (a, b) in sorted(VARS.items())) + '}\nhtml[data-theme=dark]{color-scheme:dark;' + ''.join(f'--{k}:{b};' for k, (a, b) in sorted(VARS.items())) + BOT_DARK + '}\n' + BTN_CSS
        open(f'{SITE}/assets/theme.css', 'w').write(css); open(f'{SITE}/assets/theme.js', 'w').write(THEME_JS); tv = hashlib.md5((css + THEME_JS).encode()).hexdigest()[:8]
        for f in done: s = open(f, encoding='utf-8').read(); open(f, 'w', encoding='utf-8').write(s.replace('@TV@', tv))
    print('light theme:', n, 'pages')
if __name__ == '__main__':
    import sys; run(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kora247-site')
