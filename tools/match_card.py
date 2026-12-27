"""Picture of a match's numbers (1200x630 JPG) that travels with the shared link, exactly like the picture of a news story (BOBOS 27 Dec 2026 22:16 Cairo).
make(o) -> live/matches/<id>.jpg. o = the stored match. Home team on the right, like the match page. Bars in the shirt colours."""
import colorsys, collections, html, os, subprocess, tempfile, datetime as dt
import banner as B
ROOT = B.ROOT
FIX = {'zamalek': '#e9ebf0', 'ahly': '#d90f0f', 'pyramids': '#6cc5f0', 'man-city': '#6cabdd', 'newcastle': '#241f20', 'tottenham': '#132257', 'ittihad': '#0a8a3c', 'real-madrid': '#e9ebf0', 'chelsea': '#034694', 'liverpool': '#c8102e', 'man-united': '#da291c'}
ROWS = (('pos', 'الاستحواذ'), ('xg', 'الأهداف المتوقعة'), ('sh', 'التسديدات'), ('on', 'على المرمى'), ('co', 'الركنيات'), ('pa', 'التمريرات الصحيحة'), ('fo', 'الأخطاء'))
D = ['الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد']
M = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']


def _crest_color(name):
    s = B.CREST.get(name)
    if s in FIX:
        return FIX[s]
    try:
        from PIL import Image
        im = Image.open(os.path.join(ROOT, 'assets', 'clubs', s + '.png')).convert('RGBA').resize((48, 48))
        c = collections.Counter()
        for r, g, b, a in im.getdata():
            h, l, q = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
            if a > 200 and q > .35 and .15 < l < .75: c[(r // 40, g // 40, b // 40)] += 1
        return '#%02x%02x%02x' % tuple(min(255, v * 40 + 20) for v in c.most_common(1)[0][0])
    except Exception:
        return '#5a606d'


def kits(o):
    k = [_crest_color(n) if c == '#444' else c for c, n in zip(o.get('kit') or ['#444', '#444'], (o['ha'], o['aa']))]
    rgb = lambda c: [int((c[1:] if len(c) == 7 else ''.join(x * 2 for x in c[1:4]))[i:i + 2], 16) for i in (0, 2, 4)]
    far = lambda a, b: sum(abs(x - y) for x, y in zip(rgb(a), rgb(b)))
    if far(*k) < 110: k[1] = '#e9ebf0' if far(k[0], '#e9ebf0') > 200 else '#241f20'
    return k


def page(o):
    e, f = html.escape, lambda n: 'file://%s/assets/fonts/%s' % (ROOT, n)
    k, s = kits(o), o.get('s') or {}
    logo = 'file://%s/assets/logo-clear.png' % ROOT
    st = {'HT': 'نهاية الشوط الأول', 'FT': 'انتهت', 'AET': 'بعد وقت إضافي', 'PEN': 'ركلات الترجيح'}.get(o['st'], 'مباشر')
    d = dt.datetime.fromtimestamp(o['ts'], dt.timezone(dt.timedelta(hours=2)))
    v = lambda n, x: '%.2f' % x if n == 'xg' else '%d%%' % x if n == 'pos' else str(x)
    rows = ''.join('<div class="w"><b>%s</b><div><span>%s</span><p><i style="width:%.1f%%;background:%s"></i><i style="flex:1;background:%s;border-right:4px solid #fff"></i></p></div><b>%s</b></div>' % (
        v(n, s[n][0]), t, 100 * s[n][0] / (s[n][0] + s[n][1]) if s[n][0] + s[n][1] else 50, k[0], k[1], v(n, s[n][1])) for n, t in [r for r in ROWS if r[0] in s][:6])
    gl = lambda i: ' • '.join(e(x['p']) + (' (ر.ج)' if x['k'] == 'pen' else ' (عكسي)' if x['k'] == 'own' else '') + ' %s' % (x['m'] + (x.get('x') or 0)) for x in o['ev'] if x['k'] in ('goal', 'pen', 'own') and x['s'] == i)
    team = lambda n, i: '<div class="t">%s<div><strong style="font-size:%dpx">%s</strong><small>%s</small></div></div>' % (B._crest(n).replace('class="cr"', 'class="cr" style="filter:brightness(0) invert(1)"') if n == 'توتنهام' else B._crest(n), 42 if len(n) < 13 else 32, e(n), gl(i))
    return """<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>
@font-face{font-family:C;font-weight:700;src:url(%s)}@font-face{font-family:C;font-weight:900;src:url(%s)}@font-face{font-family:L;font-weight:900;src:url(%s)}
*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;overflow:hidden;position:relative;font-family:C,L,sans-serif;font-weight:900;color:#fff;background:radial-gradient(900px 500px at 85%% 10%%,rgba(217,15,15,.5),transparent 60%%),linear-gradient(135deg,#0b0b0d 0%%,#18181b 55%%,#2a0606 100%%)}
.mk{position:absolute;left:50%%;top:60%%;width:900px;transform:translate(-50%%,-50%%) rotate(-12deg);opacity:.17}.lg{position:absolute;left:30px;top:16px;width:206px}
.tag{position:absolute;right:34px;top:20px;font-size:34px;border:solid transparent;border-image:url(file://%s/assets/btn/tag-long.png) 0 76 fill/0 1.05em/0 stretch;border-width:0 1.05em;padding:.28em .45em;line-height:1.4;white-space:nowrap}
.dt{position:absolute;left:250px;right:330px;top:34px;text-align:center;font-size:25px;font-weight:700;color:#e8c9c9}
.h{position:absolute;left:30px;right:30px;top:124px;height:134px;display:grid;grid-template-columns:1fr 210px 1fr;align-items:center}.t{display:flex;align-items:center;gap:18px;min-width:0}.t:last-child{flex-direction:row-reverse;text-align:left}.t>div{min-width:0}.t strong{display:block;line-height:1.3;white-space:nowrap}.t small{display:block;font-size:20px;line-height:1.35;font-weight:700;color:#ffd0d0}
.cr{width:120px;height:120px;object-fit:contain;flex:none;filter:drop-shadow(0 8px 16px rgba(0,0,0,.6))}.sc{text-align:center}.sc b{display:block;font:900 88px/1 L;white-space:nowrap;direction:ltr}.sc small{font-size:24px;color:#ffb3b3}
.r{position:absolute;left:44px;right:44px;top:272px;height:308px;display:flex;flex-direction:column;justify-content:space-between}.w{display:grid;grid-template-columns:120px 1fr 120px;align-items:center;text-align:center}.w b{font:900 37px/1 L;direction:ltr}.w span{display:block;font-size:22px;line-height:1.15;color:#fff}.w p{display:flex;height:19px;border:3px solid #fff;border-radius:10px;overflow:hidden}.w i{display:block}
.u{position:absolute;left:0;right:0;bottom:8px;text-align:center;font:900 24px/1.3 L}</style></head><body>
<img class="mk" src="%s"><img class="lg" src="%s"><div class="tag">أرقام المباراة</div><div class="dt">%s %d %s %d</div>
<div class="h">%s<div class="sc"><b>%s - %s</b><small>%s</small></div>%s</div><div class="r">%s</div><div class="u">kora247.online</div></body></html>""" % (
        f('cairo-arabic-700-normal.woff2'), f('cairo-arabic-900-normal.woff2'), f('cairo-latin-900-normal.woff2'), ROOT, logo, logo, D[d.weekday()], d.day, M[d.month - 1], d.year,
        team(o['ha'], 0), o['ga'] or 0, o['gh'] or 0, st, team(o['aa'], 1), rows)


def make(o):
    if len([r for r in ROWS if r[0] in (o.get('s') or {})]) < 4:
        return False
    b = B.chrome_bin()
    if not b: return False
    d = tempfile.mkdtemp(prefix='mc'); src, png = d + '/a.html', d + '/a.png'
    open(src, 'w', encoding='utf-8').write(page(o))
    try:
        subprocess.run([b, '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--force-device-scale-factor=1', '--virtual-time-budget=4000', '--window-size=1200,630', '--screenshot=' + png, 'file://' + src], timeout=60, capture_output=True)
        from PIL import Image
        Image.open(png).convert('RGB').save(os.path.join(ROOT, 'live', 'matches', '%s.jpg' % o['id']), quality=86, optimize=True, progressive=True)
        return True
    except Exception as x:
        print('match card failed', o['id'], x); return False
