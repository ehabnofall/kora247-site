# Executed by build.py after the news pages (shares its globals): one page per Kora247 video + videos.html.
# Source: SITE/videos/videos.json, written by kora247-site/tools/reel/archive.py (reels workflow, or by hand for other videos).
# BOBOS 21 Dec 2026: keep every video on the site (more pages for Google) and share links must open the video itself.
import json as _vj, os as _vo, datetime as _vdt
VIDEOS = []
try:
    VIDEOS = _vj.load(open(f'{SITE}/videos/videos.json', encoding='utf-8'))
except Exception:
    pass
_vo.makedirs(f'{SITE}/videos', exist_ok=True)
_AR_MON = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
_AR_DAY = ['الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد']
def _vdate(v):
    d = _vdt.datetime.fromisoformat(v['made'])
    return f'{_AR_DAY[d.weekday()]} {d.day} {_AR_MON[d.month - 1]} {d.year}'
def _viso_dur(s):
    s = int(round(s or 0)); return f'PT{s // 60}M{s % 60}S'
def _vcard(v):
    return (f'<a href="videos/{v["id"]}.html" class="n3d" style="display: block; border-radius: 14px; overflow: hidden; text-decoration: none">'
            f'<img src="{v["jpg"]}" alt="{E(v["title"])}" loading="lazy" style="width: 100%; aspect-ratio: 9/16; object-fit: cover; display: block">'
            f'<div style="padding: 8px 10px; font-weight: 800; font-size: 14px; line-height: 1.6">▶ {E(v["title"])}</div></a>')
def _vgrid(lst):
    return ('<div class="cgc" style="--w: 150px; gap: 14px">'
            + ''.join(_vcard(v) for v in lst) + '</div>')
_known = {a['id'] for a in ALL}
_title = {a['id']: a['title'] for a in ALL}
for _i, v in enumerate(VIDEOS):
    URL = f'https://kora247.online/videos/{v["id"]}.html'
    items = [dict(it, title=_title[it['id']]) for it in v.get('items', []) if it.get('id') in _known]  # always the story's CURRENT title (no old source names)
    cap = [l for l in v.get('caption', '').split('\n') if l.strip() and 'kora247.online' not in l and not l.strip().startswith('#') and not l.strip().startswith('•') and 'التفاصيل' not in l and '👇' not in l]
    intro = ' '.join(cap)[:400]
    desc = (intro or v['title']) + ('' if not items else ' — ' + '، '.join(it['title'] for it in items))
    stories = ''
    if items:
        stories = ('<h2 style="margin: 6px 0 0; font-size: 21px; color: #fff; border-right: 4px solid #e30613; padding-right: 10px">أخبار هذا الفيديو</h2>'
                   '<div style="display: flex; flex-direction: column; gap: 8px">'
                   + ''.join(f'<a href="news/{it["id"]}.html" class="n3d" style="padding: 12px 16px; border-radius: 10px; font-weight: 700; line-height: 1.7">{E(it["title"])} ←</a>' for it in items) + '</div>')
    others = [o for o in VIDEOS if o['id'] != v['id']][:8]
    ld = {'@context': 'https://schema.org', '@type': 'VideoObject', 'name': v['title'], 'description': desc[:300],
          'thumbnailUrl': [v['jpg']], 'uploadDate': v['made'], 'duration': _viso_dur(v.get('dur')),
          'contentUrl': v['mp4'], 'embedUrl': URL, 'inLanguage': 'ar',
          'publisher': {'@type': 'Organization', 'name': 'Kora247', 'logo': {'@type': 'ImageObject', 'url': 'https://kora247.online/assets/logo.png'}}}
    page = f'''<main style="max-width: 860px; margin: 0 auto; padding: 28px 18px; display: flex; flex-direction: column; gap: 20px">
<span style="color: #ff5c5c; font-weight: 800; font-size: 14px">فيديو • {E(_vdate(v))}</span>
<h1 style="margin: 0; font-size: 30px; line-height: 1.5; font-weight: 900">{E(v["title"])}</h1>
<video controls playsinline preload="metadata" poster="{v["jpg"]}" src="{v["mp4"]}" style="width: 100%; max-width: 400px; aspect-ratio: 9/16; align-self: center; border-radius: 16px; background: #000; display: block; box-shadow: 0 8px 30px rgba(200,15,25,.3)"></video>
{share_bar(URL, v["title"])}
{f'<p style="margin: 0; line-height: 2; font-size: 18px; color: #e6e6e6">{E(intro)}</p>' if intro else ''}
{stories}
{('<h2 style="margin: 6px 0 0; font-size: 21px; color: #fff; border-right: 4px solid #e30613; padding-right: 10px">فيديوهات أخرى</h2>' + _vgrid(others)) if others else ''}
<div style="display: flex; flex-wrap: wrap; gap: 10px"><a href="videos.html" class="b3d" style="padding: 10px 18px; border-radius: 10px; font-weight: 800">كل الفيديوهات</a>
<a href="index.html" class="n3d" style="padding: 10px 18px; border-radius: 10px; font-weight: 700">العودة إلى الرئيسية</a></div>
</main>
<script type="application/ld+json">{_vj.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script>
'''
    hd = set_title(nav_href(AHEAD, 'videos.html'), v['title'] + ' | فيديو Kora247', desc[:155]).replace(
        '<meta property="og:image" content="https://kora247.online/assets/logo.png">',
        f'<meta property="og:image" content="{v["jpg"]}">\n<meta property="og:url" content="{URL}">\n<meta property="og:type" content="video.other">\n'
        f'<meta property="og:video" content="{v["mp4"]}">\n<meta property="og:video:secure_url" content="{v["mp4"]}">\n<meta property="og:video:type" content="video/mp4">\n'
        f'<meta property="og:video:width" content="720">\n<meta property="og:video:height" content="1280">\n'
        f'<meta property="og:description" content="{E(desc[:200])}">\n<meta name="twitter:card" content="summary_large_image">')
    open(f'{SITE}/videos/{v["id"]}.html', 'w', encoding='utf-8').write(hd + page + FOOT.replace('</body>', SHARE_JS + '</body>'))
if VIDEOS:
    _vpage = f'''<main style="max-width: 1100px; margin: 0 auto; padding: 28px 18px; display: flex; flex-direction: column; gap: 20px">
<h1 style="margin: 0; font-size: 30px; font-weight: 900">فيديوهات Kora247</h1>
<p style="margin: 0; line-height: 2; font-size: 17px; color: #d0d0d0">أخبار الكرة المصرية والعربية والعالمية في فيديوهات قصيرة: حصيلة اليوم، وأخبار الصباح والظهيرة، وفيديوهات أيام مباريات الأهلي والزمالك.</p>
{_vgrid(VIDEOS)}
</main>
'''
    open(f'{SITE}/videos.html', 'w', encoding='utf-8').write(set_title(nav_href(HEAD, 'videos.html'), 'فيديوهات Kora247 | أخبار الكرة المصرية بالفيديو', 'كل فيديوهات Kora247: حصيلة أخبار الكرة المصرية يوميًا بالفيديو.') + _vpage + FOOT)
print('videos:', len(VIDEOS))
