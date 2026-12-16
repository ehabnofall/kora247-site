"""English versions of the news banners (assets/news/<card>-en-2026-12-10.jpg). Same design as cards.py, text from news_en."""
import sys, html, re
sys.path.insert(0, '/home/claude/gen')
import cards as C
from news_en import EN
import i18n_en
from articles_new import NEW
import articles
from playwright.sync_api import sync_playwright

E = html.escape
def en_date(ar):
    m = re.match(r'^(\S+) (\d{1,2}) (\S+) (\d{4})$', ar or '')
    if not m: return ar or ''
    return f"{i18n_en.DAYS.get(m[1], m[1])}, {m[2]} {i18n_en.MONTHS.get(m[3], m[3])} {m[4]}"
def en_tag(ar, c):
    return c.get('tag') or i18n_en.STR.get(ar, ar)

EXTRA = ('html,body{direction:ltr}.main{direction:ltr;text-align:left}h1,.sub,.big{text-align:left;direction:ltr}'
         '.tag{font-family:CairoL,Cairo,sans-serif}.date{font-family:CairoL,Cairo,sans-serif}h1{font-size:46px;line-height:1.2}')
out = {}
for a in list(NEW) + list(articles.ARTICLES):
    en = EN.get(a['id'])
    if not en: continue
    c = en.get('c') or {}
    cs = a.get('cardspec') or {}
    tag = en_tag(cs.get('tag', a['tag']), c)
    date = en_date(cs.get('date', a.get('date_ar', C.DATE_AR)))
    big = c.get('big', cs.get('big', ''))
    h1 = c.get('h1') or en['t']
    sub = c.get('sub', '')
    inner = (f'<div class="big">{big}</div>' if big else '') + f'<h1>{h1}</h1>' + (f'<div class="sub">{E(sub)}</div>' if sub else '')
    if cs.get('photo'):
        src = C.cards[a['card']]
        src = src.replace('<html dir="rtl">', '<html dir="ltr">')
        src = re.sub(r'<div class="tag">.*?</div><div class="date">.*?</div>\n<h1>.*?</h1><div class="sub">.*?</div>',
                     f'<div class="tag">{E(tag)}</div><div class="date">{E(date)}</div>\n<h1>{h1}</h1><div class="sub">{E(sub)}</div>', src, flags=re.S)
        src = src.replace('</style>', 'h1,.sub{direction:ltr;text-align:left}h1{font-size:46px;line-height:1.2}.tag,.date{font-family:CairoL,Cairo}</style>', 1)
    else:
        src = C.cards[a['card']]
        ml = re.search(r'\.main\{left:(\d+)px\}', src)
        css = EXTRA + ('.main{left:%spx}' % ml.group(1) if ml else '')
        base = C.page(inner, tag, date, extra_css=css)
        crest = re.search(r'(<div style="position:absolute;left:60px;top:140px;bottom:110px;.*?</div>)(?=<div class="wm">)', src, flags=re.S)
        src = base.replace('<div class="wm">', (crest.group(1) if crest else '') + '<div class="wm">', 1)
        src = src.replace('<html dir="rtl">', '<html dir="ltr">')
    out[a['card']] = src

def render():
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for name, src in out.items():
            pg = b.new_page(viewport={'width': 1200, 'height': 675})
            open(f'/home/claude/gen/cards_en/{name}.html', 'w', encoding='utf-8').write(src)
            pg.goto(f'file:///home/claude/gen/cards_en/{name}.html'); pg.wait_for_timeout(400)
            pg.screenshot(path=f'/home/claude/gen/cards_en/{name}.png'); pg.close()
        b.close()
    print('en cards:', len(out))
if __name__ == '__main__':
    render()
