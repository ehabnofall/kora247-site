# Executed after sections.py: legal pages, footer links, sitemap.
import re, glob, os
FB = "https://www.facebook.com/kora247online"
TODAY_ISO = "2026-12-11"
P = lambda t: f'<p style="margin: 0; line-height: 2; font-size: 17px; color: #e0e0e0">{t}</p>'
H = lambda t: f'<h2 style="margin: 10px 0 0; font-size: 22px; font-weight: 900; color: #ff7a7a">{t}</h2>'
UL = lambda items: '<ul style="margin: 0; padding-right: 22px; line-height: 2; font-size: 17px; color: #e0e0e0">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
UPD = f'<div style="color: #9a9a9a; font-size: 14px">آخر تحديث: 1 يناير 2027</div>'

LEGAL = {
"about": ("من نحن", "تعرف على موقع Kora247.online المتخصص في أخبار الكرة المصرية.", [
  P("Kora247.online موقع إخباري رياضي مصري متخصص في كرة القدم المصرية، يقدم لزواره على مدار الساعة أخبار الدوري المصري الممتاز وكأس مصر وكأس الرابطة، ونتائج المباريات وجداول الترتيب، وأخبار اللاعبين المصريين المحترفين في الخارج، ومسيرة المنتخبات المصرية، إلى جانب أبرز أخبار الأندية والمنتخبات العالمية التي تحظى بشعبية في مصر."),
  H("رسالتنا"), P("نسعى إلى تقديم المعلومة الرياضية بدقة وسرعة، وبأسلوب مهني واضح، مع مراجعة النتائج والأرقام قبل نشرها، وتصحيح أي خطأ فور اكتشافه."),
  H("سياستنا التحريرية"), UL(["نكتب أخبارنا وتقاريرنا بأسلوبنا الخاص، ولا ننسخ محتوى المواقع الأخرى.", "نعتمد على مصادر موثوقة ونتحقق من النتائج والأهداف والأرقام قبل النشر.", "نفصل بين الخبر والرأي، ولا ننشر الشائعات أو ما يمس الحياة الخاصة للاعبين.", "الصور المنشورة على الموقع تصميمات خاصة بالموقع."]),
  H("تواصل معنا"), P(f'يسعدنا تلقي ملاحظاتكم واقتراحاتكم عبر <a href="contact.html" style="color: #ff7a7a; text-decoration: underline">صفحة اتصل بنا</a>.')]),
"contact": ("اتصل بنا", "طرق التواصل مع فريق موقع Kora247.online.", [
  P("نرحب بتواصلكم معنا لأي استفسار أو ملاحظة أو تصحيح لمعلومة منشورة، أو لطلبات التعاون والإعلان."),
  H("صفحتنا على فيسبوك"), P(f'يمكنكم مراسلتنا مباشرة عبر صفحة الموقع الرسمية على فيسبوك: <a href="{FB}" target="_blank" rel="noopener" style="color: #ff7a7a; text-decoration: underline">Kora247.Online</a>'),
  H("طلبات التصحيح"), P("إذا لاحظتم خطأ في نتيجة أو اسم أو رقم منشور على الموقع، يُرجى إرسال رابط الصفحة مع توضيح الخطأ، وسنراجعه ونصححه في أسرع وقت."),
  H("حقوق الملكية"), P('لطلبات إزالة محتوى يتعلق بحقوق الملكية الفكرية، يُرجى مراجعة <a href="copyright.html" style="color: #ff7a7a; text-decoration: underline">صفحة حقوق الملكية الفكرية</a>.')]),
"privacy": ("سياسة الخصوصية", "سياسة الخصوصية لموقع Kora247.online وكيفية التعامل مع بيانات الزوار.", [
  UPD, P("نحترم خصوصية زوار موقع Kora247.online، وتوضح هذه الصفحة نوع المعلومات التي قد تُجمع عند استخدام الموقع وكيفية التعامل معها."),
  H("المعلومات التي نجمعها"), P("لا يطلب الموقع من زواره التسجيل أو إدخال أي بيانات شخصية لتصفح المحتوى. وكأي موقع على الإنترنت، قد تسجل خوادم الاستضافة بيانات تقنية تلقائية مثل عنوان IP ونوع المتصفح ووقت الزيارة، لأغراض تشغيل الموقع وحمايته."),
  H("ملفات تعريف الارتباط (الكوكيز)"), P("لا يستخدم الموقع حاليًا ملفات تعريف ارتباط للتتبع أو الإعلان. وفي حال استخدام خدمات إعلانية أو تحليلية من أطراف ثالثة مستقبلًا، مثل Google AdSense أو Google Analytics، فقد تستخدم هذه الخدمات ملفات تعريف الارتباط لعرض إعلانات تناسب اهتمامات الزائر أو لقياس عدد الزيارات، وسيتم تحديث هذه الصفحة لتوضيح ذلك."),
  P('ويمكن للزائر التحكم في ملفات تعريف الارتباط أو حذفها من إعدادات المتصفح، كما يمكنه إدارة الإعلانات المخصصة من خلال <a href="https://adssettings.google.com" target="_blank" rel="noopener" style="color: #ff7a7a; text-decoration: underline">إعدادات الإعلانات في Google</a>.'),
  H("عداد الزوار والإشعارات"), P("يعرض الموقع عدد زواره عبر خدمة عدّ خارجية لا تحفظ أي بيانات شخصية، ويُحفظ رقم زيارتك في متصفحك فقط. وإذا اشتركت في الإشعارات فإن خدمة OneSignal تحفظ معرّفًا لجهازك لإرسال التنبيهات، ويمكنك إلغاء الاشتراك في أي وقت من إعدادات المتصفح أو الهاتف."),
  H("الإحصاءات والطقس"), P("يستخدم الموقع خدمة Google Analytics لمعرفة أعداد الزوار والمدن والدول التي يزورون منها والصفحات الأكثر قراءة، دون معرفة هوية أي زائر. كما يعرض لكل زائر الوقت وحالة الطقس في مدينته عبر خدمتي ipwho.is وOpen-Meteo، وتُحفظ هذه المعلومة في متصفحه فقط ولا تُحفظ على خوادمنا."),
  H("أزرار المشاركة والروابط الخارجية"), P("تتيح أزرار المشاركة نشر روابط الأخبار على فيسبوك وواتساب وماسنجر وإكس وتيليجرام، ولا تُفعَّل إلا عند الضغط عليها. وتخضع هذه المواقع لسياسات الخصوصية الخاصة بها."),
  H("يوتيوب (YouTube API Services)"), P("يستخدم Kora247 خدمات YouTube API Services لرفع مقاطع الفيديو الإخبارية القصيرة التي ينتجها فريق الموقع إلى قناتنا الرسمية على يوتيوب فقط. ولا نستخدم هذه الخدمات لجمع أي بيانات عن زوار الموقع أو مستخدمي يوتيوب، ولا نقرأ أو نخزن أو نشارك أي بيانات من حسابات الآخرين."),
  P('ويخضع استخدامك لمقاطعنا على يوتيوب لـ <a href="https://www.youtube.com/t/terms" target="_blank" rel="noopener" style="color: #ff7a7a; text-decoration: underline">شروط خدمة يوتيوب</a> ولـ <a href="https://policies.google.com/privacy" target="_blank" rel="noopener" style="color: #ff7a7a; text-decoration: underline">سياسة خصوصية Google</a>.'),
  P('البيانات الوحيدة المرتبطة بهذه الخدمة هي رمز تفويض (OAuth) خاص بقناتنا نحن، محفوظ بشكل مشفر ويُستخدم لرفع فيديوهاتنا فقط. ويمكن لمالك القناة إلغاء هذا التفويض في أي وقت من <a href="https://security.google.com/settings/security/permissions" target="_blank" rel="noopener" style="color: #ff7a7a; text-decoration: underline">صفحة أذونات حساب Google</a>، وعندها يتوقف الرفع ونحذف الرمز المحفوظ خلال 7 أيام. وإذا كانت لديك أي بيانات تعتقد أنها مرتبطة بهذه الخدمة وتريد حذفها، فتواصل معنا عبر صفحة اتصل بنا وسنحذفها خلال 7 أيام.'),
  H("تطبيق Kora247 على أندرويد"), P("هذه السياسة تشمل أيضًا تطبيق «كورة 247» على أندرويد. لا يطلب التطبيق تسجيل حساب ولا اسمك ولا رقم هاتفك، ولا يصل إلى صورك أو جهات اتصالك أو الموقع الدقيق لجهازك، ولا يعرض إعلانات، ولا نبيع أي بيانات."), P("لعرض المدينة والطقس تُقدَّر مدينتك من عنوان اتصالك بالإنترنت عبر خدمات خارجية (ipwho.is وBigDataCloud وOpen-Meteo)، وتبقى النتيجة على هاتفك. ولكي تصلك الإشعارات يُسجَّل جهازك برمز في خدمة Firebase من جوجل للفرق التي اخترتها فقط."), P("إذا اخترت بنفسك «احفظ إعداداتي» نحفظ بصمة مشفّرة من بريدك الإلكتروني مع فرقك وإعداداتك، ولا نحفظ البريد نفسه ولا نرسل إليه شيئًا، ويمكنك مسحها في أي وقت من الشاشة نفسها. وعند التصويت على خبر نسجل التصويت مع رقم عشوائي للجهاز لمنع التكرار، دون معرفة هويتك. ونستخدم إحصاءات جوجل لمعرفة عدد مرات فتح التطبيق."), P("جميع البيانات تُنقل عبر اتصال مشفّر. ولطلب حذف أي بيانات مرتبطة باستخدامك للتطبيق تواصل معنا عبر صفحة اتصل بنا."),
  H("حماية الأطفال"), P("المحتوى رياضي عام، ولا نجمع عن قصد أي بيانات شخصية من الأطفال."),
  H("التعديلات"), P("قد نحدّث هذه السياسة من وقت لآخر، ويُعد استمرار استخدام الموقع بعد التحديث موافقة على السياسة المعدلة."),
  H("التواصل"), P('لأي استفسار حول الخصوصية، تواصلوا معنا عبر <a href="contact.html" style="color: #ff7a7a; text-decoration: underline">صفحة اتصل بنا</a>.')]),
"terms": ("شروط الاستخدام", "شروط استخدام موقع Kora247.online.", [
  UPD, P("باستخدامك موقع Kora247.online فإنك توافق على الشروط التالية:"),
  UL(["المحتوى المنشور على الموقع لأغراض إخبارية وإعلامية عامة.", "نبذل أقصى جهد للتأكد من دقة النتائج والمعلومات، لكننا لا نضمن خلوها التام من الأخطاء، ونصحح أي خطأ فور العلم به.", "يُسمح بمشاركة روابط الأخبار على مواقع التواصل الاجتماعي، ولا يُسمح بنسخ المقالات أو الصور كاملة وإعادة نشرها دون إذن مسبق.", "لا يتحمل الموقع مسؤولية محتوى المواقع الخارجية التي قد تُذكر أو يُشار إليها.", "يحتفظ الموقع بحق تعديل هذه الشروط في أي وقت."]),
  H("محتوى Kora247 على يوتيوب"), P('ننشر مقاطع فيديو قصيرة على قناتنا في يوتيوب باستخدام خدمات YouTube API Services. وبمشاهدتك لهذه المقاطع أو التفاعل معها على يوتيوب فإنك توافق على ' + '<a href="https://www.youtube.com/t/terms" target="_blank" rel="noopener" style="color: #ff7a7a; text-decoration: underline">شروط خدمة يوتيوب</a>' + '، وتخضع بياناتك هناك لـ ' + '<a href="https://policies.google.com/privacy" target="_blank" rel="noopener" style="color: #ff7a7a; text-decoration: underline">سياسة خصوصية Google</a>' + '. وتوضح ' + '<a href="privacy.html" style="color: #ff7a7a; text-decoration: underline">سياسة الخصوصية</a>' + ' كيف نستخدم هذه الخدمات.')]),
"copyright": ("حقوق الملكية الفكرية", "سياسة حقوق الملكية الفكرية وطلبات إزالة المحتوى في موقع Kora247.online.", [
  UPD, P("جميع النصوص والتقارير والتصميمات المنشورة على موقع Kora247.online، بما فيها الشعار والصور المصممة الخاصة بالأخبار، مملوكة للموقع ومحمية بموجب قوانين حقوق الملكية الفكرية."),
  H("استخدام محتوى الموقع"), UL(["يُسمح بالاقتباس المحدود من الأخبار مع ذكر اسم الموقع ووضع رابط مباشر للخبر الأصلي.", "لا يُسمح بنسخ المقالات كاملة أو إعادة نشر الصور المصممة أو الشعار دون إذن كتابي مسبق."]),
  H("العلامات التجارية"), P("أسماء الأندية والمنتخبات والبطولات وشعاراتها علامات مملوكة لأصحابها، ويقتصر ذكرها على الاستخدام الإخباري."),
  H("طلبات إزالة المحتوى"), P(f'نحترم حقوق الملكية الفكرية للآخرين. إذا كنت ترى أن محتوى منشورًا على الموقع ينتهك حقوقك، يُرجى مراسلتنا عبر <a href="{FB}" target="_blank" rel="noopener" style="color: #ff7a7a; text-decoration: underline">صفحتنا على فيسبوك</a> مع إرفاق:'),
  UL(["رابط الصفحة التي تحتوي على المحتوى محل الشكوى.", "وصف للعمل المحمي وما يثبت ملكيتك له.", "وسيلة للتواصل معك."]),
  P("وسنراجع الطلب ونتخذ الإجراء المناسب، بما في ذلك إزالة المحتوى عند ثبوت الانتهاك، في أقرب وقت ممكن.")]),
}

FOOTLINKS = '<div style="display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 14px">' + ''.join(
    f'<a href="{k}.html" style="color: #cfcfcf">{t}</a>' for k, t in [("about", "من نحن"), ("contact", "اتصل بنا"), ("privacy", "سياسة الخصوصية"), ("terms", "شروط الاستخدام"), ("copyright", "حقوق الملكية الفكرية")]) + '<a href="https://www.youtube.com/@kora247online" target="_blank" rel="noopener" style="color: #cfcfcf; display: inline-flex; align-items: center; gap: 6px"><svg width="22" height="16" viewBox="0 0 28 20" aria-hidden="true"><rect width="28" height="20" rx="5" fill="#FF0000"/><path d="M11 5.5v9l8-4.5z" fill="#fff"/></svg>قناتنا على يوتيوب</a></div>'
COPY = '<div style="width: 100%; color: #8a8a8a; font-size: 13px">© 2026 Kora247.online – جميع الحقوق محفوظة</div>'

for k, (title, desc, blocks) in LEGAL.items():
    inner = '<div style="display: flex; flex-direction: column; gap: 14px">' + ''.join(blocks) + '</div>'
    open(f'{SITE}/{k}.html', 'w', encoding='utf-8').write(page_shell('__none__', f'{title} | Kora247', desc, title, inner))

# add footer links + copyright to every page
for f in glob.glob(f'{SITE}/*.html') + glob.glob(f'{SITE}/news/*.html') + glob.glob(f'{SITE}/maqalat/*.html') + glob.glob(f'{SITE}/videos/*.html') + glob.glob(f'{SITE}/memes/*.html'):
    if f.endswith('akhbar.html'): continue
    s = open(f, encoding='utf-8').read()
    if 'privacy.html' in s and 'جميع الحقوق محفوظة' in s: continue
    s = s.replace('<span>أخبار الكرة المصرية على مدار الساعة</span>\n</div>', '<span>أخبار الكرة المصرية على مدار الساعة</span>\n' + FOOTLINKS + '\n' + COPY + '\n</div>', 1)
    open(f, 'w', encoding='utf-8').write(s)

# sitemap + robots
pages = ['index.html', 'league.html', 'matches.html', 'table.html', 'cup.html', 'league-cup.html', 'pros.html', 'national.html', 'world.html'] + [f'news/{a["id"]}.html' for a in ALL] + [f'{k}.html' for k in LEGAL] + ['app.html', 'live.html', 'tables.html', 'maqalat.html', 'intl.html'] + [f'intl-{k}.html' for k, _, _ in INTL] + [f'maqalat/{o["id"]}.html' for o in OPINIONS] + ((['videos.html'] + [f'videos/{v["id"]}.html' for v in VIDEOS]) if VIDEOS else []) + ['memes.html'] + [f'memes/{m["id"]}.html' for m in MEMES]
def loc(p): return 'https://kora247.online/' + ('' if p == 'index.html' else p)
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
for p in pages:
    img = ''
    if p.startswith('videos/'):
        v = next(x for x in VIDEOS if x['id'] == p[7:-5])
        img = f'<image:image><image:loc>{E(v["jpg"])}</image:loc></image:image>'
    if p.startswith('news/'):
        a = BYID[p[5:-5]]
        img = f'<image:image><image:loc>https://kora247.online/assets/news/{a["card"]}-{D}.jpg</image:loc></image:image>'
    pr = '1.0' if p == 'index.html' else ('0.8' if p.startswith('news/') or p in ('league.html', 'table.html') else ('0.3' if p[:-5] in LEGAL else '0.7'))
    lm = BYID[p[5:-5]].get('date_iso', TODAY_ISO) if p.startswith('news/') else (p[7:17] if p.startswith('videos/') else TODAY_ISO if p[:-5] in LEGAL or p.startswith('maqalat/') or p in ('app.html', 'maqalat.html') else __import__('datetime').datetime.now(__import__('datetime').timezone(__import__('datetime').timedelta(hours=2))).strftime('%Y-%m-%d'))  # pages that change every day carry today's date: Google re-reads them
    sm += f'<url><loc>{loc(p)}</loc><lastmod>{lm}</lastmod><priority>{pr}</priority>{img}</url>\n'
sm += '</urlset>\n'
open(f'{SITE}/sitemap.xml', 'w', encoding='utf-8').write(sm)
# Google News sitemap: stories from the last 2 days with their first-publish time (kept in pubtimes.json)
import json as _json, datetime as _dt, html as _html
_tz = _dt.timezone(_dt.timedelta(hours=2)); _now = _dt.datetime.now(_tz)
_pf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pubtimes.json')
try: _pt = _json.load(open(_pf))
except Exception: _pt = {}
for a in ALL:
    if a['id'] not in _pt:
        _pt[a['id']] = _now.isoformat(timespec='seconds')
_json.dump(_pt, open(_pf, 'w'), indent=0, sort_keys=True)
ns = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n'
for a in ALL:
    t = _dt.datetime.fromisoformat(_pt[a['id']])
    if _now - t > _dt.timedelta(hours=48): continue
    ns += (f'<url><loc>https://kora247.online/news/{a["id"]}.html</loc><news:news><news:publication><news:name>Kora247</news:name>'
           f'<news:language>ar</news:language></news:publication><news:publication_date>{t.isoformat(timespec="seconds")}</news:publication_date>'
           f'<news:title>{_html.escape(a["title"])}</news:title></news:news></url>\n')
ns += '</urlset>\n'
open(f'{SITE}/news-sitemap.xml', 'w', encoding='utf-8').write(ns)
# RSS feed (newest 50 stories, real first-publish times) + WebSub hub; Google reads feeds fast and the hub is pinged by .github/workflows/indexnow.yml
_rss_items = sorted(ALL, key=lambda a: _pt[a['id']], reverse=True)[:50]
rss = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n'
       '<title>Kora247 - أخبار الكرة المصرية</title>\n<link>https://kora247.online/</link>\n<description>آخر أخبار الكرة المصرية والعربية والعالمية</description>\n<language>ar</language>\n'
       '<atom:link href="https://kora247.online/feed.xml" rel="self" type="application/rss+xml"/>\n<atom:link href="https://pubsubhubbub.appspot.com/" rel="hub"/>\n')
for a in _rss_items:
    t = _dt.datetime.fromisoformat(_pt[a['id']])
    u = f"https://kora247.online/news/{a['id']}.html"
    rss += (f'<item><title>{_html.escape(a["title"])}</title><link>{u}</link><guid isPermaLink="true">{u}</guid>'
            f'<pubDate>{t.strftime("%a, %d %b %Y %H:%M:%S +0200")}</pubDate></item>\n')
rss += '</channel>\n</rss>\n'
open(f'{SITE}/feed.xml', 'w', encoding='utf-8').write(rss)
# akhbar.html (all stories) must be crawlable so Google follows its links; noindex,follow keeps the list page itself out of results
for _ak in glob.glob(f'{SITE}/akhbar*.html'):
    _s = open(_ak, encoding='utf-8').read()
    _s = re.sub(r'<meta name="robots"[^>]*>', '', _s)
    _s = _s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, follow">', 1)
    open(_ak, 'w', encoding='utf-8').write(_s)
open(f'{SITE}/robots.txt', 'w').write('User-agent: *\nAllow: /\n\nSitemap: https://kora247.online/sitemap.xml\nSitemap: https://kora247.online/news-sitemap.xml\nSitemap: https://kora247.online/feed.xml\n')

# canonical links
for f in glob.glob(f'{SITE}/*.html') + glob.glob(f'{SITE}/news/*.html') + glob.glob(f'{SITE}/maqalat/*.html') + glob.glob(f'{SITE}/videos/*.html') + glob.glob(f'{SITE}/memes/*.html'):
    if f.endswith('akhbar.html'): continue
    s = open(f, encoding='utf-8').read()
    if 'rel="canonical"' in s: continue
    rel = os.path.relpath(f, SITE).replace(os.sep, '/')
    s = s.replace('<meta charset="utf-8">', f'<meta charset="utf-8">\n<link rel="canonical" href="{loc(rel)}">', 1)
    open(f, 'w', encoding='utf-8').write(s)
print('legal + sitemap built', len(pages))
# ---- reels.json: data for the automatic Facebook Reels (tools/reels on main). Newest 40 stories with banner text + crest slugs.
try:
    from clubs import clubs_in as _clubs_in, SRC as _CSRC
    _rl = []
    for a in sorted(ALL, key=lambda a: _pt[a['id']], reverse=True)[:40]:
        cs = a.get('cardspec') or {}
        cl = ([a['club']] if a.get('club') else []) + [c for c in _clubs_in(a['title']) if c != a.get('club')]
        if 'clubs' in cs: cl = list(cs['clubs'])
        cl = [c for c in cl if os.path.exists(f'{_CSRC}/{c}.png')][:2]
        _rl.append(dict(id=a['id'], title=a['title'], h1=cs.get('h1', a['title']), sub=cs.get('sub', ''), big=cs.get('big', ''),
                        tag=cs.get('tag', a.get('tag', '')), clubs=cl, club=a.get('club', ''), hero=bool(a.get('hero')), section=a.get('section', ''),
                        time=_pt[a['id']]))
    _json.dump(_rl, open(f'{SITE}/reels.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
except Exception as _e:
    print('reels.json failed', _e)
