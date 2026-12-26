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
meta = {}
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
        src = re.sub(r'<div class="tag[^"]*">.*?</div><div class="date">.*?</div>\n<h1>.*?</h1><div class="sub">.*?</div>',
                     f'<div class="tag{" short" if len(tag) <= 12 else ""}">{E(tag)}</div><div class="date">{E(date)}</div>\n<h1>{h1}</h1><div class="sub">{E(sub)}</div>', src, flags=re.S)
        src = src.replace('</style>', 'h1,.sub{direction:ltr;text-align:left}h1{font-size:46px;line-height:1.2}.tag,.date{font-family:CairoL,Cairo}</style>', 1)
    else:
        src = C.cards[a['card']]
        # English text runs left-to-right but the crests keep the Arabic order (first club on the RIGHT): with two crests the score must be reversed so the number on the left belongs to the LEFT crest
        _cm = re.search(r'(<div style="position:absolute;left:60px;top:140px;bottom:110px;.*?</div>)(?=<div class="wm">)', src, flags=re.S)
        _bm = re.match(r'^\s*(\d+)\s*([-\u2013])\s*(\d+)\s*$', big or '')
        if _cm and _cm.group(1).count('<img') == 2 and _bm:
            big = f'{_bm.group(3)} {_bm.group(2)} {_bm.group(1)}'
            inner = (f'<div class="big">{big}</div>') + f'<h1>{h1}</h1>' + (f'<div class="sub">{E(sub)}</div>' if sub else '')
        ml = re.search(r'\.main\{left:(\d+)px', src)
        css = EXTRA + (C.crest_css(int(ml.group(1))) if ml else '')
        _pcr = re.search(r'<div class="pcr">.*?</style>', src, flags=re.S)   # crests under the headline (player photo cards)
        if _pcr: inner += _pcr.group(0) + '<style>.pcr{margin-left:%dpx}</style>' % max(0, 650 - int(ml.group(1)))   # clear of the stripes on the left
        base = C.page(inner, tag, date, extra_css=css)
        crest = re.search(r'(<div style="position:absolute;left:60px;top:140px;bottom:110px;.*?</div>)(?=<div class="wm">)', src, flags=re.S)
        if crest and crest.group(1).count('/assets/players/') == 2:   # two players: in English the first named is on the LEFT
            src_b = re.sub(r'(<img[^>]*/assets/players/[^>]*>)(<img[^>]*/assets/players/[^>]*>)', r'\2\1', crest.group(1))
        else: src_b = crest.group(1) if crest else ''
        src = base.replace('<div class="wm">', src_b + '<div class="wm">', 1)
        src = src.replace('<html dir="rtl">', '<html dir="ltr">')
    out[a['card']] = src
    meta[a['card']] = (tag, date)

def _cr(n):
    s = C.slug_of(n)
    return f'<img src="file://{C.CLUB_SRC}/{s}.png" style="width:40px;height:40px;object-fit:contain;vertical-align:middle">' if s else ''
def _rows(rows):
    return ''.join(f'<div class="row"><span class="t">{_cr(a)} {E(ea)}</span><span class="s">{ga} - {gb}</span><span class="t l">{E(eb)} {_cr(b)}</span></div>' for a, ea, ga, gb, b, eb in rows)
LTR = EXTRA + '.row{direction:ltr}.row .t{text-align:left}.row .t.l{text-align:right}.main{justify-content:flex-start;top:150px;gap:12px}.row{padding:6px 24px}'
def _tab(h1, rows, tag, date, size=44, css=''):
    inner = f'<h1 style="font-size:{size}px">{E(h1)}</h1>' + _rows(rows)
    return C.page(inner, tag, date, extra_css=LTR + css).replace('<html dir="rtl">', '<html dir="ltr">')
if 'results' in out:
    out['results'] = _tab("Round 10 Results", [("منتخب السويس بتروجت","Suez Petrojet",0,2,"بيراميدز","Pyramids"),("بترول أسيوط","Petrol Asyut",0,2,"زد","Zed"),("غزل المحلة","Ghazl El Mahalla",1,2,"الأهلي","Al Ahly"),("أبو قير للأسمدة","Abu Qir Fertilizers",1,0,"سموحة","Smouha")], meta['results'][0], 'Thursday, 10 December 2026')
if 'mohtarfeen' in out:
    out['mohtarfeen'] = _tab("Professional League – Today's Results", [("ميجا سبورت","Mega Sport",1,3,"بروكسي","Proxy"),("ديروط","Deirout",1,1,"فاركو","Farco"),("حرس الحدود","Border Guard",1,0,"الترسانة","Tersana"),("الإنتاج الحربي","Military Production",1,0,"تيم إف سي","Team FC")], meta['mohtarfeen'][0], meta['mohtarfeen'][1], 40, '.row{padding:4px 24px;font-size:26px}.row .s{font-size:30px}.main{gap:10px}')
if 'africa' in out:
    inner = '<h1>Ranking of Africa\'s Best Players</h1><div class="row"><span class="t">Mohamed Salah</span><span class="s">4</span></div><div class="row"><span class="t">Omar Marmoush</span><span class="s">7</span></div><div class="sub">6 Egyptian players on the list</div>'
    out['africa'] = C.page(inner, meta['africa'][0], 'December 2026', extra_css=EXTRA + '.row{direction:ltr}.row .t{text-align:left}').replace('<html dir="rtl">', '<html dir="ltr">')

def render():
    todo = C.changed('cards_en', out)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for name in todo:
            src = out[name]
            pg = b.new_page(viewport={'width': 1200, 'height': 675})
            open(f'/home/claude/gen/cards_en/{name}.html', 'w', encoding='utf-8').write(src)
            pg.goto(f'file:///home/claude/gen/cards_en/{name}.html'); pg.wait_for_timeout(400)
            pg.screenshot(path=f'/home/claude/gen/cards_en/{name}.png'); pg.close()
        b.close()
    C.drawn('cards_en', out, todo)
    print('en cards drawn:', len(todo), 'of', len(out))
if __name__ == '__main__':
    render()
