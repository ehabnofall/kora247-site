"""English of the phone app (BOBOS 2 Jan 2027: «اوك ابتدي»). ONE structure: app.js is the only code. build_m.py turns it into app-en.js with the words below.
A new Arabic phrase in app.js must get its English here (build_m.py prints «app phrases without English»)."""
CLUBS = {'pyramids': 'Pyramids', 'ahly': 'Al Ahly', 'zamalek': 'Zamalek', 'ittihad': 'Al Ittihad', 'ceramica': 'Ceramica', 'modern-sport': 'Modern Sport', 'enppi': 'Enppi', 'zed': 'ZED', 'masry': 'Al Masry',
         'mokawloon': 'Al Mokawloon', 'nbe': 'National Bank', 'smouha': 'Smouha', 'ghazl-mahalla': 'Ghazl El Mahalla', 'wadi-degla': 'Wadi Degla', 'canal': 'Canal', 'talaea-elgaish': "Tala'ea El Gaish",
         'abuqir': 'Abu Qir', 'montakhab-suez': 'Suez', 'petrol-asyut': 'Petrol Asyut', 'gouna': 'El Gouna', 'egypt': 'Egypt',
         'psg': 'Paris Saint-Germain', 'hilal': 'Al Hilal', 'nassr': 'Al Nassr', 'qadsiah': 'Al Qadsiah', 'ahli-saudi': 'Al Ahli (Jeddah)', 'ittihad-saudi': 'Al Ittihad (Jeddah)', 'hazem': 'Al Hazem', 'fayha': 'Al Fayha',
         'al-ettifaq': 'Al Ettifaq', 'al-khaleej-saihat': 'Al Khaleej', 'al-faisaly-fc': 'Al Faisaly', 'al-fateh': 'Al Fateh', 'hoffenheim': 'Hoffenheim', 'mainz': 'Mainz', 'koln': 'Köln', 'freiburg': 'Freiburg', 'augsburg': 'Augsburg',
         'sv-elversberg': 'Elversberg', 'hamburg': 'Hamburg', 'paderborn': 'Paderborn', 'schalke': 'Schalke', 'brest': 'Brest', 'estac-troyes': 'Troyes', 'roma': 'Roma', 'genclerbirligi': 'Gençlerbirliği', 'gladbach': 'Gladbach', 'deportivo-la-coruna': 'Deportivo'}
# whole pieces of the code, before the words
RAW = {"</b>هدف</span>": "</b>Goals</span>", "</b>لعب</span>": "</b>Played</span>", "'باقي يوم و'+ar(h)+' ساعة'": "'In 1 day, '+ar(h)+' h'", "'الميم'": "'this meme'", "'الخبر'": "'this story'"}
W = {
'اقفل التطبيق وافتحه تاني واللغة هتتغير': 'Close the app and open it again to change the language',
'⚽ الأهداف': '⚽ Goals', '👕 التشكيل': '👕 Line-up', '⏰ قبل الماتش': '⏰ Before the match', '🏁 البداية والنهاية': '🏁 Start and end', '📰 الأخبار': '📰 News',
'الدوري المصري': 'Egyptian League', 'كأس مصر': 'Egypt Cup', 'كأس الرابطة': 'League Cup', 'دوري أبطال أفريقيا': 'CAF Champions League', 'الكونفدرالية الأفريقية': 'CAF Confederation Cup', 'دوري أبطال أوروبا': 'Champions League',
'الدوري الأوروبي': 'Europa League', 'الدوري الإنجليزي': 'Premier League', 'كأس الرابطة الإنجليزية': 'English League Cup', 'كأس الاتحاد الإنجليزي': 'FA Cup', 'كأس ملك إسبانيا': 'Copa del Rey', 'كأس إيطاليا': 'Coppa Italia',
'كأس ألمانيا': 'German Cup', 'كأس فرنسا': 'French Cup', 'الدوري الإسباني': 'La Liga', 'الدوري الإيطالي': 'Serie A', 'الدوري الألماني': 'Bundesliga', 'الدوري الفرنسي': 'Ligue 1', 'الدوري السعودي': 'Saudi League', 'الدوري التركي': 'Turkish League',
'كأس أمم أفريقيا': 'Africa Cup of Nations', 'كأس العالم': 'World Cup', 'تصفيات كأس العالم': 'World Cup qualifiers', 'مباراة ودية': 'Friendly', 'دوري المؤتمر الأوروبي': 'Conference League', 'كأس تركيا': 'Turkish Cup',
'السوبر التركي': 'Turkish Super Cup', 'كأس الملك السعودي': "Saudi King's Cup", 'الدرع الخيرية': 'Community Shield', 'السوبر الأوروبي': 'UEFA Super Cup', 'السوبر الإسباني': 'Spanish Super Cup', 'السوبر الإيطالي': 'Italian Super Cup',
'السوبر الألماني': 'German Super Cup', 'السوبر الفرنسي': 'French Super Cup', 'دوري أبطال آسيا للنخبة': 'AFC Champions League Elite',
'صباحًا': 'AM', 'مساءً': 'PM', 'اليوم': 'Today', 'غدًا': 'Tomorrow', 'أمس': 'Yesterday', 'استراحة': 'Half-time', 'ركلات الترجيح': 'Penalties', 'وقت إضافي': 'Extra time', 'إضافي • الدقيقة ': 'Extra time • minute ', 'الدقيقة ': 'Minute ', 'مباشر': 'Live',
'باقي ': 'In ', ' أيام': ' days', ' يومًا': ' days',
'ستاد المقاولون العرب': 'Arab Contractors Stadium', 'ستاد برج العرب': 'Borg El Arab Stadium', 'ستاد السلام': 'Al Salam Stadium', 'ستاد 30 يونيو': '30 June Stadium', 'ستاد بتروسبورت': 'Petro Sport Stadium', 'ستاد الإسكندرية': 'Alexandria Stadium',
'ستاد جامعة أسيوط': 'Asyut University Stadium', 'ستاد السويس': 'Suez Stadium', 'ستاد هيئة قناة السويس': 'Suez Canal Stadium', 'ستاد السويس الجديد': 'New Suez Stadium', 'ستاد جهاز الرياضة العسكري': 'Military Sports Stadium', 'ستاد غزل المحلة': 'Ghazl El Mahalla Stadium',
'ستاد الجونة': 'El Gouna Stadium', 'ستاد القاهرة الدولي': 'Cairo International Stadium', 'ستاد السكة الحديد': 'El Sekka El Hadid Stadium', 'ستاد الكلية الحربية': 'Military Academy Stadium', 'ستاد النادي المصري': 'Al Masry Club Stadium',
'ملعب الاتحاد': 'Etihad Stadium', 'ملعب توتنهام': 'Tottenham Hotspur Stadium', 'ستاد جابر الأحمد الدولي': 'Jaber Al Ahmad Stadium', 'ملعب محمد الخامس': 'Stade Mohammed V', 'ستاد الهلال': 'Al Hilal Stadium', 'ملعب حمادي العقربي': 'Hammadi Agrebi Stadium',
'ملعب سيلهرست بارك': 'Selhurst Park', 'ملعب سان سيرو': 'San Siro', 'ملعب ريازور': 'Riazor', 'ملعب جامعة الملك سعود': 'King Saud University Stadium', 'ملعب أنفيلد': 'Anfield', 'ملعب الأمير فيصل بن فهد': 'Prince Faisal bin Fahd Stadium',
'ملعب سانت جيمس بارك': "St James\u2019 Park", 'ملعب أولد ترافورد': 'Old Trafford', 'ملعب فيلا بارك': 'Villa Park', 'ملعب الإمارات': 'Emirates Stadium', 'ملعب كرافن كوتيدج': 'Craven Cottage', 'ملعب ريد بول أرينا': 'Red Bull Arena',
'الأعلى تقييمًا بالأرقام': 'Highest rated by the numbers', 'انتهت': 'Full-time', 'مباراة ': 'Next match: ', ' القادمة': '', 'لم يُعلن موعد المباراة القادمة بعد': 'The next match has no date yet',
'الإشعارات مقفولة على موبايلك': 'Alerts are off on your phone', 'اضغط هنا وافتحها عشان يوصلك الهدف': 'Tap here and turn them on to get every goal', 'ضيف المباريات على شاشة موبايلك': 'Add matches to your home screen', 'النتيجة قدامك من غير ما تفتح التطبيق': 'See the score without opening the app',
'إخفاء': 'Hide', 'المركز': 'Place', 'نقطة': 'Points', 'لعب': 'P', 'هدف': 'Goal', 'آخر نتيجة': 'Last result', 'فرقك الأخرى': 'Your other clubs', 'أخبار ': 'News: ', 'لا توجد أخبار جديدة الآن': 'No new stories right now', 'لحظة واحدة…': 'One moment…',
'مباريات فرقي': 'My clubs', 'لا توجد مباريات هنا الآن': 'No matches here right now', 'فرقي': 'My clubs', 'كل الأخبار': 'All news', 'لا توجد أخبار هنا الآن': 'No stories here right now', 'المزيد من الأخبار': 'More news', 'الترتيب يتحدّث مع كل هدف': 'The table moves with every goal',
'الفارق': 'GD', 'نقاط': 'Pts', 'مهزوم الآن': 'Losing now', 'متعادل الآن': 'Drawing now', 'فائز الآن': 'Winning now', 'ترتيب ': 'Table: ', 'شارك الجدول': 'Share the table', 'هذه المباراة غير متاحة الآن': 'This match is not available right now',
'الأحداث': 'Events', 'التشكيل': 'Line-ups', 'الأرقام': 'Numbers', 'هدف من ركلة جزاء': 'Goal from a penalty', 'هدف عكسي': 'Own goal', 'إنذار': 'Yellow card', 'طرد': 'Red card', 'ركلة جزاء ضائعة': 'Missed penalty', 'قرار من غرفة الفيديو': 'VAR decision',
'دخول ': 'On: ', 'خروج ': 'Off: ', ' • صناعة ': ' • Assist: ', 'الأحداث تظهر هنا مع بداية المباراة': 'Events appear here when the match starts', 'لا توجد أحداث مسجلة لهذه المباراة': 'No events recorded for this match', 'الاحتياط: ': 'Bench: ', '، ': ', ',
'التشكيل الرسمي يظهر هنا قبل المباراة بحوالي ساعة': 'The official line-ups appear here about an hour before kick-off', 'التشكيل غير متاح لهذه المباراة': 'No line-ups for this match', 'الاستحواذ': 'Possession', 'الأهداف المتوقعة': 'Expected goals', 'التسديدات': 'Shots',
'على المرمى': 'On target', 'الركنيات': 'Corners', 'تصديات الحارس': 'Saves', 'التمريرات الصحيحة': 'Accurate passes', 'الأخطاء': 'Fouls', 'التسلل': 'Offsides', 'الإنذارات': 'Yellow cards', 'الأرقام تظهر هنا مع بداية المباراة': 'Numbers appear here when the match starts',
'الأرقام غير متاحة لهذه المباراة': 'No numbers for this match', 'شارك المباراة': 'Share the match', 'المصري': 'Egypt', 'الإنجليزي': 'England', 'الإسباني': 'Spain', 'الإيطالي': 'Italy', 'الألماني': 'Germany', 'الفرنسي': 'France', 'السعودي': 'Saudi', 'التركي': 'Türkiye',
'بتشجع مين؟': 'Who do you support?', 'اختار فريق أو أكتر، وأول واحد هو فريقك الأساسي': 'Pick one club or more. The first one is your main club', 'حفظ': 'Save', 'يلا بينا': "Let\u2019s go", 'عندك إعدادات محفوظة؟ رجّعها بإيميلك': 'Saved your settings? Get them back',
'إشعاراتي': 'My alerts', 'لكل فريق اختار اللي يوصلك': 'Choose what you get for each club. Alerts arrive in Arabic for now', 'الإشعارات مش بتوصل؟': 'Alerts not arriving?', 'افتح إعدادات الإشعارات في الموبايل': 'Open the alert settings of your phone',
'الإشعارات مقفولة لتطبيق Kora247 من إعدادات موبايلك. افتحها من هناك الأول.': 'Alerts for Kora247 are off in your phone settings. Turn them on there first.', 'الإشعارات لسه مش مفتوحة على موبايلك.': 'Alerts are not on yet on your phone.', 'افتح الإشعارات': 'Turn on alerts',
'⭐ الأساسي': '⭐ Main', 'اجعله الأساسي': 'Make it main', '+ ضيف فريق أو شيل فريق': '+ Add or remove a club', 'النتيجة على شاشة القفل': 'Score on the lock screen', 'طول ما فريقك بيلعب': 'While your club is playing',
'تعذّر التحميل. تأكد من الإنترنت ثم اسحب الشاشة لأسفل.': 'Could not load. Check your internet, then pull the screen down.', 'إيه رأيك في ': 'What do you think of ', '؟': '?', '👍 عجبني ': '👍 Like ', '👎 ماعجبنيش ': '👎 Dislike ', 'شارك': 'Share', 'أخبار أخرى': 'More stories',
'الفيديوهات': 'Videos', 'حصيلة اليوم وأخبار المباريات في دقيقة': "The day\u2019s football in a minute. The videos are in Arabic", 'شارك الفيديو': 'Share the video', 'كل الفيديوهات': 'All videos', 'ميمز الكورة': 'Football memes', 'اضحك وابعت لصاحبك': 'Laugh and send it to a friend',
'المقالات': 'Articles', 'حكايات وآراء من عالم الكرة': 'Stories and opinions from football. The articles are in Arabic for now', 'المحترفون المصريون': 'Egyptians abroad', 'أخبار نجومنا في كل الدوريات': 'Our stars in every league', 'أرقام المباريات': 'Match numbers',
'افتح أي مباراة لتشاهد أحداثها وتشكيلها وأرقامها': 'Open any match for its events, line-ups and numbers', 'احفظ إعداداتي': 'Save my settings', 'لو غيّرت موبايلك، اكتب نفس الإيميل وترجع فرقك وإشعاراتك زي ما كانت': 'Changed your phone? Type the same e-mail and your clubs and alerts come back',
'إيميلك': 'Your e-mail', 'احفظ من جديد': 'Save again', 'احفظ': 'Save', 'رجّع إعداداتي': 'Get my settings back', '✅ إعداداتك محفوظة، وأي تغيير بيتحفظ لوحده': '✅ Your settings are saved, and every change is saved by itself',
'من غير باسورد. الإيميل بيتحفظ كبصمة مشفّرة، ومش هنبعتلك عليه أي حاجة.': 'No password. The e-mail is kept only as an encrypted fingerprint, and we never send anything to it.', 'امسح إعداداتي المحفوظة': 'Delete my saved settings', 'اكتب الإيميل صح، زي: name@example.com': 'Type a full e-mail, like: name@example.com',
'محاولات كتير. جرّب بكرة.': 'Too many tries. Try again tomorrow.', 'ما قدرناش نوصل. تأكد من الإنترنت وجرّب تاني.': 'No connection. Check your internet and try again.', '✅ اتحفظت. أي تغيير بعد كده بيتحفظ لوحده': '✅ Saved. Every change from now on is saved by itself',
'مفيش إعدادات محفوظة على الإيميل ده': 'No settings are saved for this e-mail', 'اتمسحت. إعداداتك لسه على الموبايل ده بس': 'Deleted. Your settings are still on this phone only', 'الخصوصية': 'Privacy',
'لا يطلب تطبيق Kora247 تسجيل حساب ولا اسمك ولا رقمك، ولا يصل إلى صورك أو جهات اتصالك أو موقعك.': 'The Kora247 app does not ask for an account, your name or your number, and it has no access to your photos, contacts or location.',
'الفرق التي تختارها وأنواع الإشعارات محفوظة على موبايلك. ولكي تصلك الإشعارات، يُسجَّل الموبايل في خدمة إشعارات جوجل (Firebase) للفرق التي اخترتها فقط، بدون اسمك.': "The clubs and the kinds of alerts you choose are kept on your phone. To receive alerts, the phone is signed up with Google\u2019s messaging service (Firebase) for the clubs you chose only, without your name.",
'إذا اخترت «احفظ إعداداتي»، نحفظ بصمة مشفّرة من إيميلك مع فرقك وإعداداتك، ولا نحفظ الإيميل نفسه ولا نرسل إليه شيئًا. يمكنك مسحها في أي وقت من نفس الشاشة.': 'If you choose “Save my settings”, we keep an encrypted fingerprint of your e-mail with your clubs and settings. We do not keep the e-mail itself and never send anything to it. You can delete this at any time on the same screen.',
'لعرض المدينة والجو في أعلى التطبيق، تُقدَّر المدينة من عنوان اتصالك بالإنترنت عن طريق خدمات خارجية (ipwho.is وBigDataCloud وOpen-Meteo)، وتبقى النتيجة على موبايلك فقط.': 'To show the city and the weather at the top, the city is estimated from your internet address by outside services (ipwho.is, BigDataCloud and Open-Meteo). The result stays on your phone only.',
'رأيك في الأخبار (عجبني أو ماعجبنيش) يُحسب كرقم فقط، بدون أي بيانات عنك.': 'Your opinion of a story (like or dislike) is counted as a number only, with no data about you.',
'نستخدم إحصاءات جوجل لمعرفة عدد مرات فتح التطبيق، وقد يحفظ أندرويد نسخة من إعداداتك في حسابك على جوجل إذا كان النسخ الاحتياطي مفعّلًا.': 'We use Google Analytics to know how many times the app is opened. Android may keep a copy of your settings in your Google account if backup is on.',
'للتواصل معنا: «كل الكورة على واتساب» من صفحة «المزيد».': 'To contact us: “All football on WhatsApp” on the “More” screen.', 'شكل التطبيق': 'App look', 'اكتشف': 'Discover', 'اسأل بوت كورة 247': 'Ask the Kora247 bot', 'كل الكورة على واتساب': 'All football on WhatsApp',
'شارك كورة 247 مع أصحابك': 'Share Kora247 with friends', 'البطولات الدولية': 'International competitions', 'المحترفون': 'Egyptians abroad', 'منتخب مصر': 'Egypt national team', 'فريقي': 'My club', 'المباريات': 'Matches', 'الأخبار': 'News', 'الجدول': 'Table', 'المزيد': 'More',
'مباريات الجولة القادمة': "Next round\u2019s matches", 'الإشعارات مقفولة': 'Alerts are off', 'افتحها عشان يوصلك الهدف والتشكيل': 'Turn them on to get goals and line-ups', 'مش دلوقتي': 'Not now', 'نوّر الشاشة': 'Light up the screen', 'لما ييجي تنبيه والموبايل مقفول': 'When an alert comes and the phone is locked',
'اقرا التنبيه بصوت': 'Read alerts aloud', 'بعد الصوت بتاعنا، بالعربي': 'After our sound, in Arabic', 'الصوت': 'Voice', 'رنيم': 'Raneem', 'باسل': 'Basel', 'جرّب تنبيه': 'Try an alert', 'اقفل الشاشة دلوقتي، جاي بعد ثواني': 'Lock the screen now, it comes in seconds',
'هيوصلك بعد 8 ثواني، اقفل الشاشة واستنى': 'It arrives in 8 seconds. Lock the screen and wait', 'جهازك متسجل لتنبيهات فرقك': "This phone is signed up for your clubs\u2019 alerts", 'جهازك لسه بيتسجل': 'This phone is still being signed up', 'كل التنبيهات اللي اخترتها هتوصل هنا': 'Every alert you chose will arrive here',
'سيب التطبيق مفتوح والنت شغال دقيقة': 'Keep the app open with internet on for a minute', 'الصوت ده مش موجود على موبايلك، فهيقرا بالصوت العربي اللي عندك': 'This voice is not on your phone, so the Arabic voice you have will read',
'مفيش صوت عربي على موبايلك. نزّله من الصفحة اللي هتفتح وارجع شغّلها': 'Your phone has no Arabic voice. Download it from the page that opens, then come back and turn this on', 'صافي': 'Clear', 'غيوم خفيفة': 'Light clouds', 'غيوم': 'Cloudy', 'شبورة': 'Fog', 'رذاذ': 'Drizzle', 'مطر': 'Rain', 'ثلج': 'Snow', 'زخات مطر': 'Showers', 'رعد': 'Thunder',
'الأبيض': 'White', 'الداكن': 'Dark', 'الأحمر': 'Red', 'الأزرق': 'Blue', 'الأخضر': 'Green', 'اختار الشكل اللي يعجبك': 'Pick the look you like', 'كل الكورة في مكان واحد: نتائج وأخبار وجداول ⚽': 'All the football in one place: scores, news and tables ⚽', 'ثلاثين فريق هو الحد الأقصى': 'Thirty clubs is the limit',
}
# spoken by the phone in Arabic, or read by the code itself: stay as they are
KEEP = ['توينتي', 'مدينة|مركز', 'العربية']
"""the shell of the page (index.html)"""
SHELL = {'رجوع': 'Back', 'إشعاراتي': 'My alerts', 'المدينة والساعة والجو': 'City, time and weather', 'آخر الأخبار': 'Latest news', 'مفيش إنترنت دلوقتي. دي آخر معلومات وصلت': 'No internet right now. This is the last update we have'}


def js(src, core):
    """app.js -> app-en.js"""
    import re
    AR = re.compile(r'[\u0600-\u06ff]'); miss = []
    src = re.sub(r'/\*[\s\S]*?\*/', '', src)
    for a, b in RAW.items():
        assert a in src, a
        src = src.replace(a, b)
    out = []
    for line in src.split('\n'):
        if re.search(r'\bhd\[|\bhd\.', line) or any(k in line for k in KEEP) and 'replace(/^(' in line: out.append(line); continue      # reads the Arabic site page itself
        def f(m):
            t = m.group(0)
            if not AR.search(t) or any(k in t for k in KEEP): return t
            if t in W: return W[t].replace("'", '\u2019')   # a straight quote would end the text in the code
            miss.append(t); return t
        out.append(re.sub(r"[^'\"<>]+", f, line))
    src = '\n'.join(out)
    assert 'var EN=0;' in src
    i = core.index('var AR='); j = core.index('function title()')
    core = 'window.K247T=(function(){var D=null;' + core[i:j] + 'return {set:function(d){D=d;},add:function(s){for(var k in s)D.s[k]=s[k];},walk:walk,t:function(s){return D?T(s):null;}};})();\n'
    return core + src.replace('var EN=0;', 'var EN=1;'), miss
