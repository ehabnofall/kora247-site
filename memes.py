# «ميمز الكورة» (BOBOS 29 Dec 2026): memes.html + memes/<id>.html, and the screen «ميمز الكورة» of the phone app (it reads memes/memes.json).
# A NEW MEME = his finished picture, untouched, in gen/memes/<id>.jpg + one line here, NEWEST FIRST. Only pictures BOBOS sent for it.
MEMES = [
    dict(id='2027-01-02-round-16-again', title='خرجتوا من دور الـ16؟ إحنا ناس بنحب الثبات 😂', date='2 يناير 2027', alt='الأهلي يسأل: خرجتوا من الكاس من دور الـ16؟ أومال السنة اللي فاتت كنتوا فين؟ والزمالك يرد: من دور الـ16 برضه، إحنا ناس بنحب الثبات'),
    dict(id='2026-12-29-doha-plane', title='طيارة الدوحة بتنادي.. والأهلي رده جاهز 😂✈️', date='29 ديسمبر 2026', alt='أربعة مشاهد: اتحاد الكرة ينادي على طائرة الدوحة، والأهلي يرد: وأنا لو رايح الدوحة هكذب ليه؟'),
    dict(id='2026-12-28-zamalek-two-goals', title='خسرتوا ليه يا زملكاوي؟ 😂', date='28 ديسمبر 2026', alt='خسرتوا ليه يا زملكاوي؟ خسرنا إيه؟ ده إحنا جبنا جونين بس اتلغوا الاتنين'),
    dict(id='2026-12-27-ahlawy-90', title='أهلاوي بيتفرج على ماتش الزمالك وبيراميدز 😂', date='27 ديسمبر 2026', alt='إنت أهلاوي.. هتشجع مين في ماتش الزمالك وبيراميدز؟ الزمالك طبعًا يا فندم بس لحد الدقيقة 90!'),
    dict(id='2026-12-27-super-ceramica', title='الأهلي اعتذر عن السوبر.. تيجي تلعب مكانه؟ 😂', date='27 ديسمبر 2026', alt='الأهلي اعتذر عن السوبر، تيجي تلعب مكانه؟ طالما السفرية لقطر عليكم يبقى أنا جاي أنا والعيال'),
    dict(id='2026-12-25-32-minutes', title='32 دقيقة بدل ضائع.. زي مديري بالظبط 😂', date='25 ديسمبر 2026', alt='الدوري المصري: 32 دقيقة بدل ضائع في شوط. نفس مديري لما يقول «5 دقايق وتمشي»'),
]
import json as _mj, os as _mo
from PIL import Image as _MI
_mo.makedirs(f'{SITE}/memes', exist_ok=True)
MEME_CSS = '<style>.mm{background:#18181b;border-radius:18px;padding:14px;display:flex;flex-direction:column;gap:14px;align-items:center}.mm h2{margin:0;font-size:21px;line-height:1.6;font-weight:900;text-align:center}.mm>a,.mm>img{display:block;width:100%}.mm img{display:block;width:100%;height:auto;border-radius:12px}.mm .sharebar{justify-content:center}</style>'
_mw = []
for m in MEMES:
    im = _MI.open(f'/home/claude/gen/memes/{m["id"]}.jpg').convert('RGB'); m['w'], m['h'] = im.size; m['jpg'] = f'memes/{m["id"]}.jpg'
    if not _mo.path.exists(f'{SITE}/{m["jpg"]}') or _mo.path.getsize(f'{SITE}/{m["jpg"]}') < 1000: im.save(f'{SITE}/{m["jpg"]}', quality=88, optimize=True, progressive=True)
def _mcardm(m, link=True):
    img = f'<img src="{m["jpg"]}" alt="{E(m["alt"])}" width="{m["w"]}" height="{m["h"]}" loading="lazy">'
    u = f'https://kora247.online/memes/{m["id"]}.html'
    return (f'<section class="mm">' + (f'<h2>{E(m["title"])}</h2><a href="memes/{m["id"]}.html" aria-label="{E(m["title"])}">{img}</a>' if link else img)
            + like_box('meme-' + m['id'], 'الميم') + share_bar(u, m['title']) + '</section>')
for m in MEMES:
    u = f'https://kora247.online/memes/{m["id"]}.html'; rest = [o for o in MEMES if o is not m][:6]
    pg = (f'<main style="max-width: 860px; margin: 0 auto; padding: 28px 18px; display: flex; flex-direction: column; gap: 20px">\n<span style="color: #ff5c5c; font-weight: 800; font-size: 14px">ميمز الكورة • {E(m["date"])}</span>\n'
          f'<h1 style="margin: 0; font-size: 28px; line-height: 1.5; font-weight: 900">{E(m["title"])}</h1>\n{_mcardm(m, False)}\n' + ''.join(_mcardm(o) for o in rest) +
          '<div style="display: flex; flex-wrap: wrap; gap: 10px; justify-content: center"><a href="memes.html" class="b3d" style="padding: 10px 18px; border-radius: 10px; font-weight: 800">كل الميمز</a></div>\n</main>\n')
    hd = set_title(nav_href(AHEAD, 'memes.html'), m['title'] + ' | ميمز الكورة', m['alt']).replace('<meta property="og:image" content="https://kora247.online/assets/logo.png">',
        f'<meta property="og:image" content="https://kora247.online/{m["jpg"]}">\n<meta property="og:url" content="{u}">\n<meta property="og:description" content="{E(m["alt"])}">\n<meta name="twitter:card" content="summary_large_image">')
    assert m['jpg'] in hd, 'meme: share picture missing'
    open(f'{SITE}/memes/{m["id"]}.html', 'w', encoding='utf-8').write(hd + MEME_CSS + pg + FOOT.replace('</body>', SHARE_JS + LIKE_JS + '</body>'))
open(f'{SITE}/memes.html', 'w', encoding='utf-8').write(set_title(nav_href(HEAD, 'memes.html'), 'ميمز الكورة | Kora247', 'ميمز الكرة المصرية من Kora247: أطرف ما يحدث في الملاعب وخارجها في صورة واحدة.') + MEME_CSS +
    f'<main style="max-width: 860px; margin: 0 auto; padding: 28px 18px; display: flex; flex-direction: column; gap: 22px">\n<h1 style="margin: 0; font-size: 30px; font-weight: 900; text-align: center">ميمز الكورة</h1>\n' + ''.join(_mcardm(m) for m in MEMES) + '\n</main>\n' + FOOT.replace('</body>', SHARE_JS + LIKE_JS + '</body>'))
_mj.dump([{k: m[k] for k in ('id', 'title', 'date', 'alt', 'w', 'h')} for m in MEMES], open(f'{SITE}/memes/memes.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('memes:', len(MEMES))
