"""English UI layer: writes {SITE}/lang.js (toggle + translator) and {SITE}/lang-en.json (dictionary).
News/article bodies stay Arabic; chrome, headings, tables, live scores, team names, dates are translated in the browser."""
import json, hashlib, os, re, sys

STR = {
 # navigation / footer
 "الرئيسية": "Home", "الدوري المصري": "Egyptian League", "كأس مصر": "Egypt Cup", "كأس الرابطة": "League Cup", "المحترفين": "Egyptians Abroad",
 "المنتخبات": "National Teams", "أفريقيا والعالم": "Africa & World", "البطولات الدولية": "International Competitions",
 "جداول الدوريات الكبرى": "Major League Tables", "مقالات": "Articles", "أرقام المباريات": "Match Stats", "فيديوهات": "Videos", "فيديوهات Kora247": "Kora247 Videos", "فيديوهات أخرى": "More videos", "كل الفيديوهات": "All videos", "أخبار هذا الفيديو": "Stories in this video", "صفحة الفيديو": "Video page", "⚽ مباريات اليوم": "⚽ Today's Matches", "مباريات اليوم": "Today's Matches", "🔔 اشترك": "🔔 Subscribe",
 "للإشعارات": " for alerts", "دوري المحترفين": "Professional League", "استاد المقاولون العرب": "Arab Contractors Stadium", "استاد السلام": "El Salam Stadium", "استاد السويس الجديد": "New Suez Stadium", "منتخب السويس بتروجت": "Suez FC (Petrojet)", "ليفربول": "Liverpool", "📲 حمّل التطبيق": "📲 Get the app", "من نحن": "About Us", "اتصل بنا": "Contact Us", "سياسة الخصوصية": "Privacy Policy",
 "شروط الاستخدام": "Terms of Use", "حقوق الملكية الفكرية": "Copyright", "بحث": "Search", "ابحث عن لاعب أو فريق…": "Search…",
 "أخبار الكرة المصرية على مدار الساعة": "Egyptian football news around the clock", "أخبار الكرة المصرية": "Egyptian Football News",
 "© 2026 Kora247.online – جميع الحقوق محفوظة": "© 2026 Kora247.online – All rights reserved", "تحديث": "Refresh",
 # sections
 "آخر الأخبار": "Latest News", "أخبار أمس": "Yesterday's News", "المحترفون المصريون": "Egyptian Pros Abroad", "المحترفون": "Pros", "ترتيب الدوري المصري": "Egyptian League Standings",
 "منتخب مصر": "Egypt National Team", "منتخبات مصر": "Egypt National Teams", "مباريات الجولة المقبلة": "Next Round Fixtures",
 "مباريات الجولة الحادية عشرة": "Round 11 Fixtures", "الجدول كاملًا ←": "Full table →", "صفحة المنتخبات ←": "National teams page →", "كل المواعيد والملاعب ←": "All fixtures and venues →",
 "أخبار الدوري": "League News", "أخبار الكأس": "Cup News", "أخبار البطولة": "Tournament News", "أخبار المنتخب": "National Team News", "كل المقالات": "All Articles",
 "العودة إلى الرئيسية": "Back to Home", "شارك:": "Share:", "تم نسخ الرابط": "Link copied", "الدوري المصري الممتاز": "Egyptian Premier League",
 "ترتيب الدوري المصري الممتاز": "Egyptian Premier League Standings", "جدول الدوري المصري الممتاز": "Egyptian Premier League Table", "جدول الدوري المصري": "Egyptian League Table",
 "جدول الترتيب كاملًا": "Full standings", "اليوم": "Today", "الساعة": "Time", "الملعب": "Venue", "المكان": "Venue", "الموعد": "Date", "المنتخب": "Team", "الجولة": "Round",
 "الكرة النسائية": "Women's Football", "الكرة المصرية": "Egyptian Football", "المباراة": "Match", "ضد": "vs", "النتيجة": "Result", "النتائج": "Results",
 "المباريات القادمة": "Upcoming Matches", "المباريات المقبلة": "Upcoming Matches", "مباريات اليوم والنتائج المباشرة": "Today's Matches & Live Scores",
 "🔈 فعّل صوت الأهداف وصافرة الحكم": "🔈 Enable goal and whistle sounds",
 # table headers / results
 "لعب": "P", "الفريق": "Team", "نقاط": "Pts", "النقاط": "Pts", "له": "GF", "عليه": "GA", "الفارق": "GD", "ف": "W", "ت": "D", "خ": "L", "فاز": "Won", "تعادل": "Draw", "خسر": "Lost",
 "انتهت": "Full time", "مؤجلة": "Postponed", "يتحدد لاحقًا": "To be decided", "ملاحظة": "Note", "اليوم": "Today",
 # competitions
 "دوري أبطال أفريقيا": "CAF Champions League", "الكونفدرالية الأفريقية": "CAF Confederation Cup", "الكونفدرالية": "Confederation Cup", "كوبا ليبرتادوريس": "Copa Libertadores",
 "كوبا سود أمريكانا": "Copa Sudamericana", "كأس العالم": "World Cup", "كأس الإنتركونتيننتال": "Intercontinental Cup", "كأس الأمم الأفريقية": "Africa Cup of Nations",
 "دوري المؤتمر الأوروبي": "UEFA Conference League", "دوري أبطال أوروبا": "UEFA Champions League", "تصفيات كأس العالم": "World Cup Qualifiers", "الدوري الأوروبي": "UEFA Europa League",
 "كأس الرابطة الإنجليزية": "EFL Cup", "كأس ملك إسبانيا": "Copa del Rey", "كأس إيطاليا": "Coppa Italia", "الدوري السعودي": "Saudi Pro League",
 "الدوري الإيطالي": "Serie A", "الدوري الفرنسي": "Ligue 1", "الدوري التركي": "Turkish Süper Lig", "الدوري الألماني": "Bundesliga", "الدوري الإنجليزي": "Premier League", "الدوري الإسباني": "La Liga",
 # stages
 "النهائي": "Final", "نصف النهائي": "Semi-finals", "ربع النهائي": "Quarter-finals", "دور الـ16": "Round of 16", "دور الـ32": "Round of 32", "الأدوار الإقصائية": "Knockout Stage",
 "دور المجموعات": "Group Stage", "ترتيب المجموعات": "Group Standings", "الملحق": "Play-off", "كأس التحدي": "Challenger Cup", "الدور الثاني": "Second Round",
 "بعد وقت إضافي": "After extra time", "بعد التمديد": "After extra time", "• تأهل": "• Qualified", "• ركلات الترجيح": "• Penalties", "خريطة الأدوار الإقصائية": "Knockout Bracket",
 "الذهاب": "1st leg", "الإياب": "2nd leg", "مجموع المباراتين": "Aggregate", "مباراة المركز الثالث": "Third-place match",
 "↔ اسحب يمينًا ويسارًا لمشاهدة كل الأدوار": "↔ Swipe left and right to see all rounds",
 "الجولة الأولى": "Round 1", "الجولة الثانية": "Round 2", "الجولة الثالثة": "Round 3", "الجولة الرابعة": "Round 4", "الجولة الخامسة": "Round 5", "الجولة السادسة": "Round 6",
 "المجموعة الأولى": "Group 1", "المجموعة الثانية": "Group 2", "المجموعة الثالثة": "Group 3", "المجموعة الرابعة": "Group 4",
 # about / app
 "رسالتنا": "Our Mission", "سياستنا التحريرية": "Editorial Policy", "تواصل معنا": "Contact Us", "طلبات التصحيح": "Corrections", "صفحتنا على فيسبوك": "Our Facebook page",
 "حمّل تطبيق Kora247 على هاتفك": "Get the Kora247 app on your phone", "📲 ثبّت التطبيق الآن": "📲 Install the app now", "اشترك للإشعارات": "Subscribe to alerts", "🔔 الإشعارات": "🔔 Alerts",
 "طلبات إزالة المحتوى": "Content removal requests", "استخدام محتوى الموقع": "Using site content", "العلامات التجارية": "Trademarks", "التعديلات": "Changes", "حماية الأطفال": "Children's privacy",
 "ملفات تعريف الارتباط (الكوكيز)": "Cookies", "الإحصاءات والطقس": "Statistics and weather", "المعلومات التي نجمعها": "Information we collect", "عداد الزوار والإشعارات": "Visitor counter and notifications",
 "أزرار المشاركة والروابط الخارجية": "Share buttons and external links", "إعدادات الإعلانات في Google": "Google ad settings", "التواصل": "Contact",
 "ثبّت التطبيق الآن": "Install the app now", "تثبيت": "Install", "السماح": "Allow", "المشاركة": "Share", "إضافة إلى الشاشة الرئيسية": "Add to Home Screen",
 # share
 "@نسخ الرابط": "Copy link", "نسخ الرابط": "Copy link", "واتساب": "WhatsApp", "فيسبوك": "Facebook", "تيليجرام": "Telegram", "ماسنجر": "Messenger", "إكس": "X", "مشاركة": "Share",
}
STR.update({"آخر تحديث: 1 يناير 2027":"Last updated: 1 January 2027","تطبيق Kora247 على أندرويد":"The Kora247 Android app"})
STR.update({"قناتنا على يوتيوب":"Our YouTube channel","يوتيوب (YouTube API Services)":"YouTube (YouTube API Services)","محتوى Kora247 على يوتيوب":"Kora247 content on YouTube","آخر تحديث: 19 ديسمبر 2026":"Last updated: 19 December 2026"})

STR.update({"يستخدم Kora247 خدمات YouTube API Services لرفع مقاطع الفيديو الإخبارية القصيرة التي ينتجها فريق الموقع إلى قناتنا الرسمية على يوتيوب فقط. ولا نستخدم هذه الخدمات لجمع أي بيانات عن زوار الموقع أو مستخدمي يوتيوب، ولا نقرأ أو نخزن أو نشارك أي بيانات من حسابات الآخرين.": "Kora247 uses YouTube API Services only to upload the short news videos produced by our team to our own official YouTube channel. We do not use these services to collect any data about our visitors or YouTube users, and we do not read, store or share any data from anyone else's account.", "ويخضع استخدامك لمقاطعنا على يوتيوب لـ": "Your use of our videos on YouTube is subject to the", "شروط خدمة يوتيوب": "YouTube Terms of Service", "ولـ": "and the", "سياسة خصوصية Google": "Google Privacy Policy", "البيانات الوحيدة المرتبطة بهذه الخدمة هي رمز تفويض (OAuth) خاص بقناتنا نحن، محفوظ بشكل مشفر ويُستخدم لرفع فيديوهاتنا فقط. ويمكن لمالك القناة إلغاء هذا التفويض في أي وقت من": "The only data involved in this service is an OAuth authorization token for our own channel, stored encrypted and used only to upload our videos. The channel owner can revoke this authorization at any time from the", "صفحة أذونات حساب Google": "Google Account permissions page", "، وعندها يتوقف الرفع ونحذف الرمز المحفوظ خلال 7 أيام. وإذا كانت لديك أي بيانات تعتقد أنها مرتبطة بهذه الخدمة وتريد حذفها، فتواصل معنا عبر صفحة اتصل بنا وسنحذفها خلال 7 أيام.": "; uploads then stop and we delete the stored token within 7 days. If you believe any of your data is connected to this service and want it deleted, contact us through our Contact page and we will delete it within 7 days.", "ننشر مقاطع فيديو قصيرة على قناتنا في يوتيوب باستخدام خدمات YouTube API Services. وبمشاهدتك لهذه المقاطع أو التفاعل معها على يوتيوب فإنك توافق على": "We publish short videos on our YouTube channel using YouTube API Services. By watching or interacting with these videos on YouTube you agree to the", "، وتخضع بياناتك هناك لـ": ", and your data there is governed by the", ". وتوضح": ". Our", "كيف نستخدم هذه الخدمات.": "explains how we use these services."})

STR.update({"يمكنكم أيضًا متابعتنا على":"You can also follow us on"})

DAYS = {"الأحد": "Sunday", "الاثنين": "Monday", "الإثنين": "Monday", "الثلاثاء": "Tuesday", "الأربعاء": "Wednesday", "الخميس": "Thursday", "الجمعة": "Friday", "السبت": "Saturday"}
MONTHS = {"يناير": "January", "فبراير": "February", "مارس": "March", "أبريل": "April", "مايو": "May", "يونيو": "June", "يوليو": "July", "أغسطس": "August",
          "سبتمبر": "September", "أكتوبر": "October", "نوفمبر": "November", "ديسمبر": "December"}
OVERRIDE = {"بيراميدز": "Pyramids FC", "الأهلي": "Al Ahly", "الزمالك": "Zamalek", "سيراميكا كليوباترا": "Ceramica Cleopatra", "الاتحاد السكندري": "Al Ittihad (Alexandria)",
            "زد": "ZED FC", "المقاولون العرب": "Al Mokawloon Al Arab", "مودرن سبورت": "Modern Sport", "البنك الأهلي": "National Bank of Egypt", "سموحة": "Smouha",
            "المصري": "Al Masry", "الشرقية إنبي": "Enppi", "إنبي": "Enppi", "وادي دجلة": "Wadi Degla", "غزل المحلة": "Ghazl El Mahalla", "طلائع الجيش": "Tala'ea El Gaish",
            "القناة": "Canal SC", "أبو قير للأسمدة": "Abu Qir Fertilizers", "منتخب السويس": "Suez FC", "بترول أسيوط": "Petrol Asyut", "الجونة": "El Gouna",
            "الاتحاد": "Al Ittihad (Jeddah)", "الهلال": "Al Hilal", "النصر": "Al Nassr", "مصر": "Egypt"}


STR.update({
 "أخبار اليوم":"Today's News",
 "يملك منتخب مصر 8 نقاط من أربع مباريات في تصفيات كأس الأمم الأفريقية 2027، بعد التعادل مع أنغولا، والفوز بخماسية على كل من جنوب السودان ومالاوي، ثم التعادل السلبي.":"Egypt have 8 points from four matches in the 2027 Africa Cup of Nations qualifiers, after the draw with Angola, 5-0 wins over both South Sudan and Malawi, then the goalless draw.",
})
STR.update({
 "صناعة هدف في الفوز على يابلونيتس":"Set up a goal in the win over Jablonec",
 "هدفان في التدريبات قبل مواجهة هال سيتي":"Two goals in training before the Hull City clash",
 "أنت الزائر رقم":"You are visitor no.",
})

def build(site):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ar_names
    api = set()
    for f in ("live/tables.json", "live/data.json"):
        try:
            d = json.load(open(os.path.join(site, f), encoding="utf-8"))
            for lg in (d.get("leagues") or {}).values():
                api |= {r["team"] for r in lg.get("rows", [])}
            api |= {t["team"] for t in d.get("egypt_table", [])}
            api |= {x for fx in d.get("fixtures", []) for x in (fx["home"], fx["away"])}
        except Exception:
            pass
    best = {}
    for en, ar in ar_names.ALL.items():
        if not en or not re.search(r"[A-Za-z]", en) or en.startswith(" ") or ar.startswith(" "):
            continue
        sc = (0 if en in api else 1, 1 if "-" in en else 0, len(en))
        if ar not in best or sc < best[ar][0]:
            best[ar] = (sc, en)
    names = {ar: en for ar, (sc, en) in best.items()}
    names.update(OVERRIDE)
    data = {"s": {k.lstrip("@"): v for k, v in STR.items()}, "n": names, "d": DAYS, "m": MONTHS, "i": []}
    # ---- news stories: titles go in the main file, full text in en-news/<id>.json ----
    import articles, articles_new
    from news_en import EN
    norm = lambda t: " ".join(str(t).split())
    os.makedirs(os.path.join(site, "en-news"), exist_ok=True)
    arts = {a["id"]: a for a in list(articles_new.NEW) + list(articles.ARTICLES)}
    for aid, en in EN.items():
        a = arts.get(aid)
        if not a:
            continue
        data["s"][norm(a["title"])] = en["t"]
        s2 = {}
        def zipit(ar_list, en_list, what):
            if len(ar_list) != len(en_list):
                raise SystemExit("news_en mismatch in %s %s: %d vs %d" % (aid, what, len(ar_list), len(en_list)))
            return list(zip(ar_list, en_list))
        for (k, v), (ek, ev) in zipit(a.get("facts", []), en.get("f", []), "facts"):
            s2[norm(k)] = ek; s2[norm(v)] = ev
        for p_, e_ in zipit(a["body"], en["b"], "body"):
            if p_.startswith("## ") and e_.startswith("## "):  # sub-heading paragraphs
                p_, e_ = p_[3:], e_[3:]
            s2[norm(p_)] = e_
        for (i_, t_), e_ in zipit(a.get("links", []), en.get("l", []), "links"):
            s2[norm(t_)] = e_
        for (t_, v_), (et, ev) in zipit(a.get("lineups", []), en.get("lu", []), "lineups"):
            s2[norm(t_)] = et; s2[norm(v_)] = ev
        for m_, e_ in zipit(a.get("mid", []), en.get("mid", []), "mid"):   # captions of pictures inside the story
            s2[norm(m_[2])] = e_
        json.dump({"s": s2}, open(os.path.join(site, "en-news", aid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        if os.path.exists(os.path.join(site, "assets", "news", a["card"] + "-en-2026-12-10.jpg")):
            data["i"].append(a["card"])
    js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lang_src.js"), encoding="utf-8").read()
    json.dump(data, open(os.path.join(site, "lang-en.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    open(os.path.join(site, "lang.js"), "w", encoding="utf-8").write(js)
    return hashlib.md5((js + json.dumps(data, sort_keys=True)).encode()).hexdigest()[:8]

# __EXTRA2__
STR.update({"المزيد من الأخبار ←":"More news →","آرسنال":"Arsenal","أرارات أرمينيا":"Ararat-Armenia","أسكو كارا":"ASKO Kara","أنغولا":"Angola","أورلاندو بايرتس":"Orlando Pirates","أورهوس":"Aarhus","أوروجواي":"Uruguay","أوفي كريت":"OFI Crete","أوكلاند":"Auckland City","أوليمبيا":"Olimpia","أومونيا":"Omonia","أوهيجينز":"O'Higgins","أيك أثينا":"AEK Athens","إجناتيا":"Egnatia","إستوديانتس":"Estudiantes","إنتر إسكالدس":"Inter d'Escaldes","إنتر ميلان":"Inter Milan","إندبندينتي ديل فالي":"Independiente del Valle","إندبندينتي ريفادافيا":"Independiente Rivadavia","إندبندينتي ميديين":"Independiente Medellín","إيبيريا 1999":"Iberia 1999","اتحاد العاصمة":"USM Alger","الأهلي الليبي":"Al Ahli Tripoli","المغرب الفاسي":"Maghreb de Fès","المنيا":"Minya","باراجواي":"Paraguay","باريس سان جيرمان":"Paris Saint-Germain","باناثينايكوس":"Panathinaikos","بايرن ميونخ":"Bayern Munich","بترو أتلتيكو":"Petro de Luanda","براجانتينو":"Bragantino","بران":"Brann","برشلونة":"Barcelona","بروكسي":"Pro Sports","بريميرو دي أجوستو":"Primeiro de Agosto","بشكتاش":"Besiktas","بلاتينسي":"Platense","بلاك بولز":"Black Bulls","بوراتس بانيا لوكا":"Borac Banja Luka","بوليفار":"Bolívar","تسيليه":"Celje","توريينسي":"Torreense","تولوكا":"Toluca","تون":"Thun","تيجري":"Tigre","جالطة سراي":"Galatasaray","جنت":"Gent","جوبا":"Juba","حوريا":"Horoya","ديبورتس توليما":"Deportes Tolima","ديربان سيتي":"Durban City","روساريو سنترال":"Rosario Central","ريال باماكو":"Real Bamako","ريال مدريد":"Real Madrid","ريجا":"Riga","ريد أروز":"Red Arrows","ريكوليتا":"Recoleta","سالزبورج":"Salzburg","سانت ترويدن":"Sint-Truiden","سانتا في":"Independiente Santa Fe","ساو تومي وبرينسيب":"São Tomé and Príncipe","سبورتنج كريستال":"Sporting Cristal","سبورتنج لشبونة":"Sporting CP","سسكا صوفيا":"CSKA Sofia","سلوفان براتيسلافا":"Slovan Bratislava","سيرو بورتينيو":"Cerro Porteño","سيلتيك":"Celtic","سينجيدا بلاك ستارز":"Singida Black Stars","سيينسيانو":"Cienciano","شتورم جراتس":"Sturm Graz","صباح":"Sabah","عزام":"Azam","فاسكو دا جاما":"Vasco da Gama","فايكنج":"Viking","فيرينتسفاروش":"Ferencváros","فيكتوريا بلزن":"Viktoria Plzeň","كاراكاس":"Caracas","كاونو زالجيريس":"Žalgiris Kaunas","كايرات":"Kairat","كرايوفا":"Universitatea Craiova","كوبس":"KuPS","كوكيمبو أونيدو":"Coquimbo Unido","كولومب سبورتيف":"Colombe Sportive","لاسك لينتس":"LASK Linz","لانوس":"Lanús","لوجانو":"Lugano","ليجا دي كيتو":"LDU Quito","ليخ بوزنان":"Lech Poznań","ليفسكي صوفيا":"Levski Sofia","ليلستروم":"Lillestrøm","لينكولن ريد إمبس":"Lincoln Red Imps","ماكارا":"Macará","مانييما يونيون":"Maniema Union","ميالبي":"Mjällby","ميتيلاند":"Midtjylland","ميراسول":"Mirassol","ميلان":"Milan","نواذيبو":"FC Nouadhibou","نوردشيلاند":"Nordsjælland","نيميخن":"NEC Nijmegen","هارتس":"Hearts","هايدوك سبليت":"Hajduk Split","هبوعيل بئر السبع":"Hapoel Beer Sheva","ويلييتي":"Wileitty","يابلونيتس":"Jablonec","ياجيلونيا":"Jagiellonia","يوفنتوس":"Juventus","يونيفرسيداد سنترال":"Universidad Central","يونيفرسيداد كاتوليكا":"Universidad Católica","يونيون سانت جيلواز":"Union Saint-Gilloise","مونتفيديو سيتي توركي":"Montevideo City Torque","القاهرة":"Cairo","• الإياب":"• 2nd leg","🏆 إسبانيا":"🏆 Spain","🏆 السنغال":"🏆 Senegal","🏆 بالميراس":"🏆 Palmeiras","🏆 بوكا جونيورز":"🏆 Boca Juniors","محمد صلاح":"Mohamed Salah","عمر مرموش":"Omar Marmoush","الأهلي أو بتروجت":"Al Ahly or Petrojet","الزمالك أو إنبي":"Zamalek or ENPPI","بيراميدز أو البنك الأهلي":"Pyramids or National Bank","الفائز من المواجهة الأولى":"Winner of match 1","الفائز من المواجهة الثانية":"Winner of match 2","الفائز من المواجهة الثالثة":"Winner of match 3","الفائز من المواجهة الرابعة":"Winner of match 4","مواجهة محتملة بين الأهلي والزمالك":"Possible Ahly vs Zamalek tie","من نتائج دور الـ32":"From the Round of 32","المصرية للاتصالات":"Telecom Egypt","سمنود":"Semouha Samannoud","ليلونجوي":"Lilongwe","نتائج المنتخب في التصفيات":"Team results in the qualifiers","ترتيب المجموعات بعد الجولة الثالثة":"Group standings after Round 3","يتأهل صاحبا المركزين الأول والثاني من كل مجموعة إلى ربع النهائي.":"The top two in each group advance to the quarter-finals.","الملحق المؤهل لدور الـ16":"Round of 16 play-off","كأس عاصمة مصر":"Egyptian Capital Cup","تصفيات أمم أفريقيا 2027":"2027 Africa Cup of Nations qualifiers","المنتخب الأول – تصفيات كأس الأمم الأفريقية 2027":"Senior team – 2027 Africa Cup of Nations qualifiers","موسم 2026 / 2027":"2026 / 2027 season","باقي مباريات المجموعات في يناير 2027 ▾":"Remaining group matches in January 2027 ▾","نتائج المجموعة ▾":"Group results ▾","النقطة الخضراء النابضة = الفريق يلعب الآن":"Pulsing green dot = team is playing now","🏆 يُحسم الأربعاء 16 ديسمبر":"🏆 Decided Wednesday 16 December","15–17 يناير 2027":"15–17 January 2027","22–24 يناير 2027":"22–24 January 2027","8–10 يناير 2027":"8–10 January 2027","2–3 بركلات الترجيح":"2–3 on penalties","5–3 بركلات الترجيح":"5–3 on penalties","الجولتان 5 و6":"Rounds 5 & 6"})

STR.setdefault('الزمالك','Zamalek')
STR.setdefault('الأهلي','Al Ahly')
STR.setdefault('المحترفون','Egyptians Abroad')
STR.setdefault('المنتخبات','National Teams')
STR.setdefault('أفريقيا والعالم','Africa & World')
STR.setdefault('كأس مصر','Egypt Cup')
STR.setdefault('كأس الرابطة','League Cup')
STR.setdefault('دوري المحترفين','Professional League')

STR.update({"مباريات الجولة الثانية عشرة":"Round 12 Fixtures","يُعلن لاحقًا":"To be announced"})

STR.update({"كأس الرابطة المصرية":"Egyptian League Cup","كأس ألمانيا":"DFB-Pokal","كأس الاتحاد الإنجليزي":"FA Cup","كأس فرنسا":"Coupe de France",
 "تصفيات أفريقيا لكأس العالم":"CAF World Cup Qualifiers","كأس أمم أفريقيا":"Africa Cup of Nations","مباريات ودية دولية":"International Friendlies",
 "لم تبدأ":"Not started","لم يحدد":"TBD","انتهت بعد الأشواط الإضافية":"Full time (AET)","انتهت بركلات الترجيح":"Full time (pens)","بين الشوطين":"Half time",
 "متوقفة":"Suspended","ملغاة":"Cancelled","استراحة":"Break","ركلات الترجيح":"Penalties","مباشر":"Live",
 "لا توجد مباريات للبطولات الكبرى اليوم.":"No matches in the major competitions today.","جارٍ تجهيز البيانات…":"Preparing data…","تلعب الآن":"Playing now",
 "🔊 الأصوات مفعّلة (اضغط للإيقاف)":"🔊 Sounds on (tap to turn off)"})
STR.update({"كأس العالم 2030":"World Cup 2030","كل الأخبار":"All News","أرشيف كامل لأخبار الكرة المصرية":"Full archive of Egyptian football news"})

STR.update({"جدول الدوري الإنجليزي":"Premier League Table","جدول الدوري الإسباني":"La Liga Table","جدول الدوري الإيطالي":"Serie A Table","جدول الدوري الألماني":"Bundesliga Table","جدول الدوري الفرنسي":"Ligue 1 Table","جدول الدوري السعودي":"Saudi Pro League Table","جدول الدوري التركي":"Turkish Süper Lig Table","جارٍ تجهيز الجدول… يتحدث تلقائيًا كل نصف ساعة.":"Preparing the table… it updates automatically every half hour.","جارٍ التحميل…":"Loading…"})

# 23 Dec: remaining Arabic strings seen in English mode (tags, notes, legal/app pages, old story titles, videos)
STR.update({
"كأس الكونفدرالية الأفريقية": "CAF Confederation Cup", "الانتقالات": "Transfers", "كرة عالمية": "World Football",
"الكرة الطائرة": "Volleyball", "كأس السوبر": "Super Cup", "السوبر الإيطالي": "Italian Super Cup", "السوبر المصري": "Egyptian Super Cup",
"محترفون": "Pros", "الدوري المغربي": "Moroccan League", "منتخبات عربية": "Arab National Teams", "منتخب ألمانيا": "Germany",
"كأس السوبر السعودي": "Saudi Super Cup", "الكرة العالمية": "World Football", "وداع الكينج": "Farewell to the King",
"الدوريات الأوروبية": "European Leagues", "التحكيم": "Refereeing", "مواعيد المباريات": "Fixtures", "أفريقيا": "Africa",
"🔊 شغّل بالصوت": "🔊 Play with sound", "🔇 كتم الصوت": "🔇 Mute", "كل المواعيد والنتائج ←": "All Fixtures & Results →",
"موسم 2026 / 2027": "Season 2026/27", "يتحدث تلقائيًا بعد كل مباراة": "Updates automatically after every match",
"Group 2 • المدير الفني: علي ماهر • يتأهل أول منتخبين": "Group 2 • Coach: Ali Maher • Top two qualify",
"المدير الفني: علي ماهر": "Coach: Ali Maher", "يتأهل أول منتخبين": "Top two qualify",
"فيديو": "Video",
"نجوم الزمالك يتجاوزون المنافسة ويدعون للخطيب بالشفاء بعد جراحته الدقيقة": "Zamalek Stars Put Rivalry Aside and Wish El Khatib a Speedy Recovery After Delicate Surgery",
"التعاون السعودي يطارد إمام عاشور.. ومدربه الصربي يؤكد: اهتمامنا حقيقي": "Saudi Side Al Taawoun Chase Emam Ashour.. Their Serbian Coach: Our Interest Is Real",
"كأس مصر: خمسة أندية في ربع النهائي وثلاث مواجهات مؤجلة تحسم المقاعد المتبقية": "Egypt Cup: Five Clubs in the Quarter-Finals, Three Postponed Ties to Settle the Rest",
"ترتيب مجموعات كأس عاصمة مصر بعد الجولة الثالثة.. بيراميدز بالعلامة الكاملة والزمالك بلا نقاط": "Capital Cup Groups After Round 3.. Pyramids Perfect, Zamalek Without a Point",
"صلاح يصنع وطرابزون سبور يهزم يابلونيتس بثنائية في دوري المؤتمر": "Salah Assists as Trabzonspor Beat Jablonec 2-0 in the Conference League",
"منتخب مصر ثانيًا في مجموعته بتصفيات أمم أفريقيا 2027 ويستعد لمواجهة أنغولا في مارس": "Egypt Second in Their 2027 AFCON Qualifying Group, Angola Next in March",
"ريال مدريد يهزم أرسنال برباعية في لندن ويتأهل مباشرة إلى ثمن نهائي دوري الأبطال": "Real Madrid Beat Arsenal 4-2 in London and Go Straight Into the Champions League Last 16",
"برشلونة يقلب الطاولة على مانشستر سيتي بهدف رافينيا في كامب نو": "Barcelona Turn the Tables on Manchester City With Raphinha's Goal at Camp Nou",
"أخبار الكرة المصرية والعربية والعالمية في فيديوهات قصيرة: حصيلة اليوم، وأخبار الصباح والظهيرة، وفيديوهات أيام مباريات الأهلي والزمالك.": "Egyptian, Arab and world football news in short videos: the day's roundup, morning and noon news, and match-day videos for Al Ahly and Zamalek.",
"وداعًا الكينج محمد منير.. رحل وبقي صوته": "Farewell, King Mohamed Mounir.. He Is Gone, His Voice Remains",
"أهداف الأهلي 3-1 الرجاء بالكرتون": "Al Ahly 3-1 Raja Goals, in Cartoon",
"الأهلي ضد الرجاء المغربي.. يوم المباراة في كأس الكونفدرالية": "Al Ahly v Raja.. Match Day in the CAF Confederation Cup",
"يتأهل أول فريقين من كل مجموعة إلى ربع النهائي. الزمالك يتصدر المجموعة B، وبيراميدز يتصدر المجموعة D.": "The top two in each group reach the quarter-finals. Zamalek lead Group B and Pyramids lead Group D.",
"يتأهل أول فريقين من كل مجموعة إلى ربع النهائي. الأهلي يتصدر المجموعة A بالعلامة الكاملة.": "The top two in each group reach the quarter-finals. Al Ahly lead Group A with a perfect record.",
"صفحة اتصل بنا": "the Contact Us page",
})

STR.update({
"افتح الموقع": "Open the site",
"من متصفح": "from the browser",
"اضغط زر": "Tap",
"اختر": "choose",
"Kora247.online موقع إخباري رياضي مصري متخصص في كرة القدم المصرية، يقدم لزواره على مدار الساعة أخبار الدوري المصري الممتاز وكأس مصر وكأس الرابطة، ونتائج المباريات وجداول الترتيب، وأخبار اللاعبين المصريين المحترفين في الخارج، ومسيرة المنتخبات المصرية، إلى جانب أبرز أخبار الأندية والمنتخبات العالمية التي تحظى بشعبية في مصر.": "Kora247.online is an Egyptian sports news site dedicated to Egyptian football. Around the clock it brings its visitors news of the Egyptian Premier League, the Egypt Cup and the League Cup, match results and league tables, news of Egyptian players abroad and of Egypt's national teams, as well as the main news of the world clubs and national teams that are popular in Egypt.",
"نسعى إلى تقديم المعلومة الرياضية بدقة وسرعة، وبأسلوب مهني واضح، مع مراجعة النتائج والأرقام قبل نشرها، وتصحيح أي خطأ فور اكتشافه.": "We aim to deliver sports information accurately and quickly, in a clear professional style, checking results and figures before publishing and correcting any mistake as soon as it is found.",
"نكتب أخبارنا وتقاريرنا بأسلوبنا الخاص، ولا ننسخ محتوى المواقع الأخرى.": "We write our news and reports in our own style and do not copy other sites' content.",
"نعتمد على مصادر موثوقة ونتحقق من النتائج والأهداف والأرقام قبل النشر.": "We rely on trusted sources and check results, goals and figures before publishing.",
"نفصل بين الخبر والرأي، ولا ننشر الشائعات أو ما يمس الحياة الخاصة للاعبين.": "We separate news from opinion, and we do not publish rumours or anything that intrudes on players' private lives.",
"الصور المنشورة على الموقع تصميمات خاصة بالموقع.": "Images on the site are the site's own designs.",
"يسعدنا تلقي ملاحظاتكم واقتراحاتكم عبر": "We welcome your comments and suggestions via",
"نحترم خصوصية زوار موقع Kora247.online، وتوضح هذه الصفحة نوع المعلومات التي قد تُجمع عند استخدام الموقع وكيفية التعامل معها.": "We respect the privacy of Kora247.online visitors. This page explains what information may be collected when you use the site and how it is handled.",
"لا يطلب الموقع من زواره التسجيل أو إدخال أي بيانات شخصية لتصفح المحتوى. وكأي موقع على الإنترنت، قد تسجل خوادم الاستضافة بيانات تقنية تلقائية مثل عنوان IP ونوع المتصفح ووقت الزيارة، لأغراض تشغيل الموقع وحمايته.": "The site does not ask visitors to register or enter any personal data to browse its content. Like any website, hosting servers may automatically log technical data such as IP address, browser type and visit time, to run and protect the site.",
"لا يستخدم الموقع حاليًا ملفات تعريف ارتباط للتتبع أو الإعلان. وفي حال استخدام خدمات إعلانية أو تحليلية من أطراف ثالثة مستقبلًا، مثل Google AdSense أو Google Analytics، فقد تستخدم هذه الخدمات ملفات تعريف الارتباط لعرض إعلانات تناسب اهتمامات الزائر أو لقياس عدد الزيارات، وسيتم تحديث هذه الصفحة لتوضيح ذلك.": "The site does not currently use cookies for tracking or advertising. If third-party advertising or analytics services such as Google AdSense or Google Analytics are used in future, they may use cookies to show ads matching visitors' interests or to measure traffic, and this page will be updated to explain that.",
"ويمكن للزائر التحكم في ملفات تعريف الارتباط أو حذفها من إعدادات المتصفح، كما يمكنه إدارة الإعلانات المخصصة من خلال": "Visitors can control or delete cookies in their browser settings, and can manage personalised ads through",
"يعرض الموقع عدد زواره عبر خدمة عدّ خارجية لا تحفظ أي بيانات شخصية، ويُحفظ رقم زيارتك في متصفحك فقط. وإذا اشتركت في الإشعارات فإن خدمة OneSignal تحفظ معرّفًا لجهازك لإرسال التنبيهات، ويمكنك إلغاء الاشتراك في أي وقت من إعدادات المتصفح أو الهاتف.": "The site shows its visitor count through an external counting service that stores no personal data; your visit number is kept in your browser only. If you subscribe to notifications, OneSignal stores an identifier for your device to send alerts, and you can unsubscribe at any time from your browser or phone settings.",
"يستخدم الموقع خدمة Google Analytics لمعرفة أعداد الزوار والمدن والدول التي يزورون منها والصفحات الأكثر قراءة، دون معرفة هوية أي زائر. كما يعرض لكل زائر الوقت وحالة الطقس في مدينته عبر خدمتي ipwho.is وOpen-Meteo، وتُحفظ هذه المعلومة في متصفحه فقط ولا تُحفظ على خوادمنا.": "The site uses Google Analytics to know visitor numbers, the cities and countries they come from and the most-read pages, without identifying any visitor. It also shows each visitor the time and weather in their city via ipwho.is and Open-Meteo; this is kept in the visitor's browser only and not on our servers.",
"تتيح أزرار المشاركة نشر روابط الأخبار على فيسبوك وواتساب وماسنجر وإكس وتيليجرام، ولا تُفعَّل إلا عند الضغط عليها. وتخضع هذه المواقع لسياسات الخصوصية الخاصة بها.": "Share buttons let you post story links to Facebook, WhatsApp, Messenger, X and Telegram, and work only when tapped. Those sites have their own privacy policies.",
"هذه السياسة تشمل أيضًا تطبيق «كورة 247» على أندرويد. لا يطلب التطبيق تسجيل حساب ولا اسمك ولا رقم هاتفك، ولا يصل إلى صورك أو جهات اتصالك أو الموقع الدقيق لجهازك، ولا يعرض إعلانات، ولا نبيع أي بيانات.": "This policy also covers the Kora247 app for Android. The app does not ask for an account, your name or your phone number, does not access your photos, contacts or your device's precise location, shows no ads, and we do not sell any data.",
"لعرض المدينة والطقس تُقدَّر مدينتك من عنوان اتصالك بالإنترنت عبر خدمات خارجية (ipwho.is وBigDataCloud وOpen-Meteo)، وتبقى النتيجة على هاتفك. ولكي تصلك الإشعارات يُسجَّل جهازك برمز في خدمة Firebase من جوجل للفرق التي اخترتها فقط.": "To show your city and the weather, your city is estimated from your internet address through external services (ipwho.is, BigDataCloud and Open-Meteo), and the result stays on your phone. To send you alerts, your device is registered with a token in Google's Firebase service, only for the teams you chose.",
"إذا اخترت بنفسك «احفظ إعداداتي» نحفظ بصمة مشفّرة من بريدك الإلكتروني مع فرقك وإعداداتك، ولا نحفظ البريد نفسه ولا نرسل إليه شيئًا، ويمكنك مسحها في أي وقت من الشاشة نفسها. وعند التصويت على خبر نسجل التصويت مع رقم عشوائي للجهاز لمنع التكرار، دون معرفة هويتك. ونستخدم إحصاءات جوجل لمعرفة عدد مرات فتح التطبيق.": "If you choose \"Save my settings\" yourself, we store an encrypted fingerprint of your email address with your teams and settings. We do not store the address itself or send anything to it, and you can delete this at any time from the same screen. When you vote on a story, we record the vote with a random number for the device to prevent repeats, without knowing who you are. We use Google statistics to know how many times the app is opened.",
"جميع البيانات تُنقل عبر اتصال مشفّر. ولطلب حذف أي بيانات مرتبطة باستخدامك للتطبيق تواصل معنا عبر صفحة اتصل بنا.": "All data is sent over an encrypted connection. To ask for the deletion of any data linked to your use of the app, contact us through the contact page.",
"المحتوى رياضي عام، ولا نجمع عن قصد أي بيانات شخصية من الأطفال.": "The content is general sports content, and we do not knowingly collect any personal data from children.",
"قد نحدّث هذه السياسة من وقت لآخر، ويُعد استمرار استخدام الموقع بعد التحديث موافقة على السياسة المعدلة.": "We may update this policy from time to time; continuing to use the site after an update means accepting the revised policy.",
"لأي استفسار حول الخصوصية، تواصلوا معنا عبر": "For any privacy question, contact us via",
"باستخدامك موقع Kora247.online فإنك توافق على الشروط التالية:": "By using Kora247.online you agree to the following terms:",
"المحتوى المنشور على الموقع لأغراض إخبارية وإعلامية عامة.": "Content on the site is for general news and information purposes.",
"نبذل أقصى جهد للتأكد من دقة النتائج والمعلومات، لكننا لا نضمن خلوها التام من الأخطاء، ونصحح أي خطأ فور العلم به.": "We do our best to ensure results and information are accurate, but we cannot guarantee they are completely free of errors, and we correct any mistake as soon as we learn of it.",
"يُسمح بمشاركة روابط الأخبار على مواقع التواصل الاجتماعي، ولا يُسمح بنسخ المقالات أو الصور كاملة وإعادة نشرها دون إذن مسبق.": "Sharing story links on social media is allowed; copying whole articles or images and republishing them without prior permission is not.",
"لا يتحمل الموقع مسؤولية محتوى المواقع الخارجية التي قد تُذكر أو يُشار إليها.": "The site is not responsible for the content of external sites that may be mentioned or referred to.",
"يحتفظ الموقع بحق تعديل هذه الشروط في أي وقت.": "The site reserves the right to change these terms at any time.",
"جميع النصوص والتقارير والتصميمات المنشورة على موقع Kora247.online، بما فيها الشعار والصور المصممة الخاصة بالأخبار، مملوكة للموقع ومحمية بموجب قوانين حقوق الملكية الفكرية.": "All texts, reports and designs published on Kora247.online, including the logo and the designed news images, are owned by the site and protected by intellectual property laws.",
"يُسمح بالاقتباس المحدود من الأخبار مع ذكر اسم الموقع ووضع رابط مباشر للخبر الأصلي.": "Limited quotation from our news is allowed with the site's name and a direct link to the original story.",
"لا يُسمح بنسخ المقالات كاملة أو إعادة نشر الصور المصممة أو الشعار دون إذن كتابي مسبق.": "Copying whole articles or republishing the designed images or the logo is not allowed without prior written permission.",
"أسماء الأندية والمنتخبات والبطولات وشعاراتها علامات مملوكة لأصحابها، ويقتصر ذكرها على الاستخدام الإخباري.": "Names and crests of clubs, national teams and competitions are trademarks of their owners and are mentioned for news use only.",
"نحترم حقوق الملكية الفكرية للآخرين. إذا كنت ترى أن محتوى منشورًا على الموقع ينتهك حقوقك، يُرجى مراسلتنا عبر": "We respect others' intellectual property rights. If you believe content published on the site infringes your rights, please contact us via",
"مع إرفاق:": "attaching:",
"رابط الصفحة التي تحتوي على المحتوى محل الشكوى.": "The link to the page containing the content in question.",
"وصف للعمل المحمي وما يثبت ملكيتك له.": "A description of the protected work and proof that you own it.",
"وسيلة للتواصل معك.": "A way to contact you.",
"وسنراجع الطلب ونتخذ الإجراء المناسب، بما في ذلك إزالة المحتوى عند ثبوت الانتهاك، في أقرب وقت ممكن.": "We will review the request and take the appropriate action, including removing the content if the infringement is confirmed, as soon as possible.",
"نرحب بتواصلكم معنا لأي استفسار أو ملاحظة أو تصحيح لمعلومة منشورة، أو لطلبات التعاون والإعلان.": "We welcome your messages for any question, comment or correction of published information, or for partnership and advertising requests.",
"يمكنكم مراسلتنا مباشرة عبر صفحة الموقع الرسمية على فيسبوك:": "You can message us directly through the site's official Facebook page:",
"إذا لاحظتم خطأ في نتيجة أو اسم أو رقم منشور على الموقع، يُرجى إرسال رابط الصفحة مع توضيح الخطأ، وسنراجعه ونصححه في أسرع وقت.": "If you notice a mistake in a result, name or figure published on the site, please send the page link with an explanation, and we will review and correct it as soon as possible.",
"حقوق الملكية": "Copyright",
"لطلبات إزالة محتوى يتعلق بحقوق الملكية الفكرية، يُرجى مراجعة": "For removal requests related to intellectual property, please see",
"صفحة حقوق الملكية الفكرية": "the Copyright page",
"يمكنك تثبيت موقع Kora247.online على شاشة هاتفك ليعمل كتطبيق مستقل بأيقونته الخاصة، يفتح بلمسة واحدة دون شريط المتصفح، ويظهر على أيقونته رقم بعدد الأخبار الجديدة التي لم تقرأها بعد.": "You can install Kora247.online on your phone's home screen so it works as a standalone app with its own icon, opens with one tap without the browser bar, and shows a badge with the number of new stories you have not read yet.",
"على آيفون (Safari)": "On iPhone (Safari)",
"(المربع الذي يخرج منه سهم لأعلى) أسفل الشاشة.": "(the square with an arrow pointing up) at the bottom of the screen.",
"مرّر القائمة واختر": "Scroll the menu and choose",
"اضغط": "Tap",
"إضافة": "Add",
"، وستظهر أيقونة Kora247 على شاشتك.": ", and the Kora247 icon will appear on your screen.",
"افتح التطبيق من الأيقونة الجديدة دائمًا، لا من المتصفح.": "Always open the app from the new icon, not from the browser.",
"على أندرويد (Chrome)": "On Android (Chrome)",
"إذا ظهر زر": "If the button",
"في هذه الصفحة فاضغطه، أو اضغط النقاط الثلاث أعلى الشاشة.": "appears on this page, tap it, or tap the three dots at the top of the screen.",
"تثبيت التطبيق": "Install app",
"(Install app) أو": "(Install app) or",
"أكّد التثبيت، وستجد أيقونة Kora247 بين تطبيقاتك.": "Confirm the installation and you will find the Kora247 icon among your apps.",
"على الكمبيوتر (Chrome أو Edge)": "On a computer (Chrome or Edge)",
"افتح الموقع، ثم اضغط أيقونة التثبيت في نهاية شريط العنوان.": "Open the site, then click the install icon at the end of the address bar.",
"، وسيفتح الموقع في نافذة مستقلة كبرنامج.": ", and the site will open in its own window like a program.",
"أعلى الصفحة ثم اختر": "at the top of the page, then choose",
"، ليصلك إشعار فور نشر أي خبر جديد. على آيفون تعمل الإشعارات من داخل التطبيق فقط: ثبّت التطبيق أولًا بالخطوات السابقة، ثم افتحه من أيقونته واضغط زر الاشتراك.": ", to get a notification as soon as any new story is published. On iPhone, notifications work only inside the app: install it first with the steps above, then open it from its icon and tap the subscribe button.",
"عدّاد الأخبار على الأيقونة": "News counter on the icon",
"يظهر على أيقونة التطبيق رقم بعدد الأخبار الجديدة التي لم تفتحها، ويقل الرقم كلما قرأت خبرًا. يعمل العداد على أندرويد والكمبيوتر، وعلى آيفون بنظام iOS 16.4 أو أحدث بعد تثبيت التطبيق على الشاشة الرئيسية.": "The app icon shows a badge with the number of new stories you have not opened, and it goes down as you read. The counter works on Android and computers, and on iPhone with iOS 16.4 or later after installing the app on the home screen."
})
STR.update({"حصيلة اليوم":"Day Roundup","أخبار الصباح":"Morning News","أخبار الظهيرة":"Noon News","أخبار الصباح | الأهلي والرجاء الليلة":"Morning News | Al Ahly v Raja Tonight","أخبار الكورة المصرية في المساء.. السبت 19 ديسمبر":"Egyptian Football News Tonight.. Saturday 19 December","أهم أخبار الكورة المصرية في مساء السبت 19 ديسمبر 2026 في أقل من دقيقة.":"The top Egyptian football news of Saturday evening, 19 December 2026, in under a minute."})
STR.update({"موسم 2026 / 2027 •":"Season 2026/27 •","• يتحدث تلقائيًا بعد كل مباراة":"• Updates automatically after every match",
"رحل الفنان الكبير محمد منير صباح الاثنين 21 ديسمبر 2026 عن 72 عامًا، بعد مسيرة امتدت قرابة خمسة عقود، من منشية النوبة في أسوان إلى قلوب أجيال كاملة. Kora247 تودع الكينج في رحلة قصيرة مع حكايته.":"The great artist Mohamed Mounir died on the morning of Monday 21 December 2026, aged 72, after a career of nearly five decades that took him from Manshiyat al-Nuba in Aswan to the hearts of whole generations. Kora247 bids farewell to the King with a short journey through his story.",
"النقطة الخضراء النابضة = الفريق يلعب الآن":"Pulsing green dot = the team is playing now","الشعار النابض = الفريق يلعب الآن (أخضر: فائز، أحمر: خاسر، رمادي: متعادل)":"Pulsing crest = the team is playing now (green: winning, red: losing, grey: level)"})
STR.update({"حصيلة اليوم من Kora247 ⚽":"Kora247 Day Roundup ⚽","أخبار الصباح من Kora247 ⚽":"Kora247 Morning News ⚽","أخبار الظهيرة من Kora247 ⚽":"Kora247 Noon News ⚽",
"أهداف الأهلي 3-1 الرجاء بالكرتون 🎨🔴 ⚽ كوكا ⚽ بن شرقي ⚽ عمر الساعي":"Al Ahly 3-1 Raja goals in cartoon 🎨🔴 ⚽ Koka ⚽ Benacharki ⚽ Omar El Saie",
"أخبار الصباح من Kora247: الأهلي يواجه الرجاء الليلة في السادسة مساءً، وأبرز أخبار الكرة المصرية والعالمية.":"Kora247 Morning News: Al Ahly face Raja tonight at 6 pm, plus the top Egyptian and world football news."})
STR.update({"حصيلة يوم الأحد 20 ديسمبر 2026 في فيديو واحد: عودة الأهلي القاتلة أمام الرجاء، وكلام قمصان بعد المباراة، وموعد مواجهة سيراميكا في الدوري.": "The day's roundup for Sunday 20 December 2026 in one video: Al Ahly's late comeback against Raja, Komsan after the match, and the date of the league meeting with Ceramica.", "يوم مباراة الأهلي والرجاء المغربي في الجولة الثالثة من دور المجموعات بكأس الكونفدرالية الأفريقية: موقف الفريقين، وأهمية المواجهة، وموعد صافرة البداية.": "Match day for Al Ahly v Raja in round three of the CAF Confederation Cup group stage: where both teams stand, why the game matters, and kick-off time.", "أهم أخبار الكرة المصرية ظهيرة الأحد 20 ديسمبر 2026 في فيديو واحد من Kora247: الأهلي قبل موقعة الرجاء، والزمالك بعد أفريقيا، وطائرة الأهلي في مونديال الأندية، وصلاح وطرابزون في أوروبا.": "The top Egyptian football news at noon on Sunday 20 December 2026 in one Kora247 video: Al Ahly before the Raja clash, Zamalek after Africa, Al Ahly volleyball at the Club World Cup, and Salah and Trabzonspor in Europe.", "أهم أخبار صباح الاثنين 21 ديسمبر 2026 من Kora247: جلسة انضباط عبد الناصر محمد، وتجديد محمد هاني مع الأهلي، والزمالك قبل الطلائع، وثنائية مبابي في ريازور.": "The top news on the morning of Monday 21 December 2026 from Kora247: Abdelnasser Mohamed's disciplinary hearing, Mohamed Hany's new Al Ahly contract, Zamalek before Talaea, and Mbappé's double at Riazor."})

STR.update({"كل الكورة على واتساب":"All football on WhatsApp","مواعيد المباريات وجداول الدوريات وآخر الأخبار، مجانًا":"Match times, league tables and the latest news, free","شاهد الفيديو":"Watch the video","إغلاق":"Close"})
STR.update({"ابعته لصاحبك":"Share with a friend"})
STR.update({"إيه رأيك في الخبر؟":"What do you think of this story?","إيه رأيك في المقال؟":"What do you think of this article?","عجبني":"Like","ماعجبنيش":"Dislike"})

STR.update({"بقلم : BOBOS":"By: BOBOS"})

STR.setdefault("الميركاتو الشتوي", "Transfers"); STR.setdefault("دوري الأبطال", "Champions League"); STR.setdefault("بيراميدز", "Pyramids")

STR.update({"كل التواريخ":"All dates","أخبار الدوري المصري":"Egyptian League news","أخبار كأس مصر":"Egypt Cup news","أخبار كأس الرابطة":"League Cup news","أخبار المحترفين المصريين":"Egyptians abroad: news","أخبار منتخب مصر":"Egypt national team news","أخبار أفريقيا والعالم":"Africa and world news"})

STR.update({"الأحداث والأرقام": "Events and numbers", "أحداث وأرقام كل المباريات": "Events and numbers of every match", "كل المباريات": "All the matches", "أحداث وأرقام المباراة": "Match events and numbers"})

# 29 Dec: football memes
STR.update({"ميمز الكورة": "Football Memes", "كل الميمز": "All the memes", "إيه رأيك في الميم؟": "What do you think of this meme?", "مباريات اليوم": "Today's Matches",
 "خرجتوا من دور الـ16؟ إحنا ناس بنحب الثبات 😂": "Out in the round of 16 again? We are people who love stability 😂",
    "طيارة الدوحة بتنادي.. والأهلي رده جاهز 😂✈️": "The Doha flight is calling.. and Al Ahly have their answer ready 😂✈️"})
STR.update({"خسرتوا ليه يا زملكاوي؟ 😂": "So why did you lose, Zamalek fan? 😂", "أهلاوي بيتفرج على ماتش الزمالك وبيراميدز 😂": "An Al Ahly fan watching Zamalek v Pyramids 😂",
 "الأهلي اعتذر عن السوبر.. تيجي تلعب مكانه؟ 😂": "Al Ahly pulled out of the Super Cup.. want their place? 😂", "32 دقيقة بدل ضائع.. زي مديري بالظبط 😂": "32 minutes of stoppage time.. just like my boss 😂"})
STR.update({"تطبيق كورة 247 قادم إليكم قريبًا":"The Kora247 app is coming soon"})
