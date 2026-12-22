"""English UI layer: writes {SITE}/lang.js (toggle + translator) and {SITE}/lang-en.json (dictionary).
News/article bodies stay Arabic; chrome, headings, tables, live scores, team names, dates are translated in the browser."""
import json, hashlib, os, re, sys

STR = {
 # navigation / footer
 "الرئيسية": "Home", "الدوري المصري": "Egyptian League", "كأس مصر": "Egypt Cup", "كأس الرابطة": "League Cup", "المحترفين": "Egyptians Abroad",
 "المنتخبات": "National Teams", "أفريقيا والعالم": "Africa & World", "البطولات الدولية": "International Competitions",
 "جداول الدوريات الكبرى": "Major League Tables", "مقالات": "Articles", "فيديوهات": "Videos", "فيديوهات Kora247": "Kora247 Videos", "فيديوهات أخرى": "More videos", "كل الفيديوهات": "All videos", "أخبار هذا الفيديو": "Stories in this video", "صفحة الفيديو": "Video page", "⚽ مباريات اليوم": "⚽ Today's Matches", "مباريات اليوم": "Today's Matches", "🔔 اشترك": "🔔 Subscribe",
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
