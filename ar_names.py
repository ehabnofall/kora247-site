# English (API-Football) team names -> Arabic, used by live.py for «مباريات اليوم».
# Merged on top of the AR map inside live.py. Add any English name you see on the live page here.
COUNTRIES = {
 "Egypt": "مصر", "Algeria": "الجزائر", "Morocco": "المغرب", "Tunisia": "تونس", "Libya": "ليبيا", "Sudan": "السودان",
 "Nigeria": "نيجيريا", "Ghana": "غانا", "Senegal": "السنغال", "Cameroon": "الكاميرون", "Ivory Coast": "كوت ديفوار",
 "Cote d'Ivoire": "كوت ديفوار", "Mali": "مالي", "Burkina Faso": "بوركينا فاسو", "Guinea": "غينيا", "Guinea-Bissau": "غينيا بيساو",
 "Gabon": "الجابون", "Congo": "الكونغو", "Congo DR": "الكونغو الديمقراطية", "DR Congo": "الكونغو الديمقراطية",
 "Angola": "أنجولا", "Zambia": "زامبيا", "Zimbabwe": "زيمبابوي", "Mozambique": "موزمبيق", "Tanzania": "تنزانيا",
 "Kenya": "كينيا", "Uganda": "أوغندا", "Ethiopia": "إثيوبيا", "Rwanda": "رواندا", "Burundi": "بوروندي",
 "South Africa": "جنوب أفريقيا", "Namibia": "ناميبيا", "Botswana": "بوتسوانا", "Malawi": "مالاوي", "Madagascar": "مدغشقر",
 "Mauritania": "موريتانيا", "Niger": "النيجر", "Chad": "تشاد", "Benin": "بنين", "Togo": "توجو", "Sierra Leone": "سيراليون",
 "Liberia": "ليبيريا", "Gambia": "جامبيا", "Cape Verde": "الرأس الأخضر", "Cape Verde Islands": "الرأس الأخضر",
 "Comoros": "جزر القمر", "Equatorial Guinea": "غينيا الاستوائية", "Central African Republic": "أفريقيا الوسطى",
 "Eswatini": "إسواتيني", "Lesotho": "ليسوتو", "South Sudan": "جنوب السودان", "Somalia": "الصومال", "Djibouti": "جيبوتي",
 "Eritrea": "إريتريا", "Mauritius": "موريشيوس", "Seychelles": "سيشل",
 "Saudi Arabia": "السعودية", "United Arab Emirates": "الإمارات", "UAE": "الإمارات", "Qatar": "قطر", "Kuwait": "الكويت",
 "Bahrain": "البحرين", "Oman": "عمان", "Iraq": "العراق", "Iran": "إيران", "Jordan": "الأردن", "Syria": "سوريا",
 "Lebanon": "لبنان", "Palestine": "فلسطين", "Yemen": "اليمن",
 "Turkey": "تركيا", "Türkiye": "تركيا", "Japan": "اليابان", "South Korea": "كوريا الجنوبية", "Korea Republic": "كوريا الجنوبية",
 "North Korea": "كوريا الشمالية", "China": "الصين", "China PR": "الصين", "India": "الهند", "Australia": "أستراليا",
 "New Zealand": "نيوزيلندا", "Uzbekistan": "أوزبكستان", "Kyrgyzstan": "قيرغيزستان", "Thailand": "تايلاند",
 "Vietnam": "فيتنام", "Indonesia": "إندونيسيا", "Malaysia": "ماليزيا", "Philippines": "الفلبين", "Singapore": "سنغافورة",
 "Kazakhstan": "كازاخستان", "Tajikistan": "طاجيكستان", "Turkmenistan": "تركمانستان", "Afghanistan": "أفغانستان",
 "England": "إنجلترا", "Scotland": "اسكتلندا", "Wales": "ويلز", "Northern Ireland": "أيرلندا الشمالية",
 "Ireland": "أيرلندا", "Republic of Ireland": "أيرلندا", "France": "فرنسا", "Germany": "ألمانيا", "Spain": "إسبانيا",
 "Italy": "إيطاليا", "Portugal": "البرتغال", "Netherlands": "هولندا", "Belgium": "بلجيكا", "Switzerland": "سويسرا",
 "Austria": "النمسا", "Croatia": "كرواتيا", "Serbia": "صربيا", "Poland": "بولندا", "Czech Republic": "التشيك",
 "Czechia": "التشيك", "Slovakia": "سلوفاكيا", "Slovenia": "سلوفينيا", "Hungary": "المجر", "Romania": "رومانيا",
 "Bulgaria": "بلغاريا", "Greece": "اليونان", "Denmark": "الدنمارك", "Sweden": "السويد", "Norway": "النرويج",
 "Finland": "فنلندا", "Iceland": "أيسلندا", "Ukraine": "أوكرانيا", "Russia": "روسيا", "Belarus": "بيلاروسيا",
 "Albania": "ألبانيا", "Bosnia and Herzegovina": "البوسنة والهرسك", "Bosnia & Herzegovina": "البوسنة والهرسك",
 "North Macedonia": "مقدونيا الشمالية", "Montenegro": "الجبل الأسود", "Kosovo": "كوسوفو", "Georgia": "جورجيا",
 "Armenia": "أرمينيا", "Azerbaijan": "أذربيجان", "Cyprus": "قبرص", "Israel": "إسرائيل", "Luxembourg": "لوكسمبورغ",
 "Malta": "مالطا", "Estonia": "إستونيا", "Latvia": "لاتفيا", "Lithuania": "ليتوانيا", "Moldova": "مولدوفا",
 "Brazil": "البرازيل", "Argentina": "الأرجنتين", "Uruguay": "أوروغواي", "Chile": "تشيلي", "Colombia": "كولومبيا",
 "Peru": "بيرو", "Ecuador": "الإكوادور", "Paraguay": "باراغواي", "Bolivia": "بوليفيا", "Venezuela": "فنزويلا",
 "USA": "الولايات المتحدة", "United States": "الولايات المتحدة", "Mexico": "المكسيك", "Canada": "كندا",
 "Costa Rica": "كوستاريكا", "Panama": "بنما", "Honduras": "هندوراس", "Jamaica": "جامايكا", "Haiti": "هايتي",
 "El Salvador": "السلفادور", "Guatemala": "غواتيمالا", "Cuba": "كوبا", "Trinidad and Tobago": "ترينيداد وتوباغو",
 "Curacao": "كوراساو", "Suriname": "سورينام",
}
CLUBS = {
 # England
 "Manchester City": "مانشستر سيتي", "Bradford": "برادفورد", "Arsenal": "أرسنال", "Chelsea": "تشيلسي", "Manchester United": "مانشستر يونايتد", "Tottenham": "توتنهام", "Newcastle": "نيوكاسل",
 "Aston Villa": "أستون فيلا", "West Ham": "وست هام", "Everton": "إيفرتون", "Brighton": "برايتون", "Wolves": "وولفرهامبتون",
 "Crystal Palace": "كريستال بالاس", "Fulham": "فولهام", "Brentford": "برينتفورد", "Bournemouth": "بورنموث", "Leeds": "ليدز",
 "Sunderland": "سندرلاند", "Burnley": "بيرنلي", "Nottingham Forest": "نوتنجهام فورست", "Leicester": "ليستر سيتي",
 "Southampton": "ساوثهامبتون", "Ipswich": "إبسويتش", "Norwich": "نوريتش", "Middlesbrough": "ميدلسبره", "Coventry": "كوفنتري",
 "Sheffield Utd": "شيفيلد يونايتد", "Sheffield Wednesday": "شيفيلد وينزداي", "West Brom": "وست بروميتش", "Birmingham": "برمنغهام",
 "Celtic": "سلتيك", "Rangers": "رينجرز",
 # Spain
 "Atletico Madrid": "أتلتيكو مدريد", "Sevilla": "إشبيلية", "Valencia": "فالنسيا", "Villarreal": "فياريال", "Real Betis": "ريال بيتيس",
 "Athletic Club": "أتلتيك بيلباو", "Real Sociedad": "ريال سوسيداد", "Girona": "جيرونا", "Celta Vigo": "سيلتا فيجو", "Getafe": "خيتافي",
 "Osasuna": "أوساسونا", "Rayo Vallecano": "رايو فاليكانو", "Mallorca": "ريال مايوركا", "Alaves": "ألافيس", "Espanyol": "إسبانيول",
 "Levante": "ليفانتي", "Elche": "إلتشي", "Oviedo": "ريال أوفييدو", "Las Palmas": "لاس بالماس", "Leganes": "ليغانيس",
 "Real Valladolid": "بلد الوليد", "Cadiz": "قادش", "Granada": "غرناطة", "Almeria": "ألميريا",
 # Italy
 "Napoli": "نابولي", "AS Roma": "روما", "Roma": "روما", "Lazio": "لاتسيو", "Atalanta": "أتالانتا", "Fiorentina": "فيورنتينا",
 "Udinese": "أودينيزي", "Bologna": "بولونيا", "Torino": "تورينو", "Genoa": "جنوى", "Sassuolo": "ساسولو", "Cagliari": "كالياري",
 "Lecce": "ليتشي", "Verona": "هيلاس فيرونا", "Parma": "بارما", "Como": "كومو", "Cremonese": "كريمونيزي", "Pisa": "بيزا",
 "Empoli": "إمبولي", "Monza": "مونزا", "Venezia": "فينيزيا", "Sampdoria": "سامبدوريا", "Palermo": "باليرمو",
 # Germany
 "Borussia Dortmund": "بوروسيا دورتموند", "Bayer Leverkusen": "باير ليفركوزن", "RB Leipzig": "لايبزيج", "Eintracht Frankfurt": "آينتراخت فرانكفورت",
 "VfB Stuttgart": "شتوتجارت", "Borussia Monchengladbach": "بوروسيا مونشنجلادباخ", "Werder Bremen": "فيردر بريمن", "Wolfsburg": "فولفسبورج",
 "Freiburg": "فرايبورج", "Mainz": "ماينز", "Augsburg": "أوجسبورج", "Hoffenheim": "هوفنهايم", "Union Berlin": "أونيون برلين",
 "FC St. Pauli": "سانت باولي", "St. Pauli": "سانت باولي", "FC Koln": "كولن", "1. FC Köln": "كولن", "Heidenheim": "هايدنهايم",
 "Hamburger SV": "هامبورج", "FC Schalke 04": "شالكه", "Hertha Berlin": "هيرتا برلين", "Hannover 96": "هانوفر", "Holstein Kiel": "هولشتاين كيل",
 "Bochum": "بوخوم", "Darmstadt": "دارمشتات",
 # France
 "Marseille": "مارسيليا", "Lyon": "ليون", "Monaco": "موناكو", "Lille": "ليل", "Toulouse": "تولوز", "Auxerre": "أوكسير", "Nice": "نيس",
 "Lens": "لانس", "Rennes": "رين", "Strasbourg": "ستراسبورج", "Nantes": "نانت", "Brest": "برست", "Reims": "ريمس", "Montpellier": "مونبلييه",
 "Angers": "أنجيه", "Le Havre": "لوهافر", "Lorient": "لوريان", "Metz": "ميتز", "Paris FC": "باريس إف سي", "Saint Etienne": "سانت إتيان",
 # Portugal / Netherlands / Belgium / others in Europe
 "Benfica": "بنفيكا", "FC Porto": "بورتو", "Porto": "بورتو", "Sporting CP": "سبورتينج لشبونة", "SC Braga": "سبورتينج براجا", "Braga": "براجا",
 "Ajax": "أياكس", "PSV Eindhoven": "آيندهوفن", "Feyenoord": "فينورد", "AZ Alkmaar": "ألكمار", "FC Twente": "تفينتي",
 "Club Brugge KV": "كلوب بروج", "Anderlecht": "أندرلخت", "Union St. Gilloise": "يونيون سان جيلواز", "Genk": "جنك",
 "Shakhtar Donetsk": "شاختار دونيتسك", "Dynamo Kyiv": "دينامو كييف", "Red Bull Salzburg": "ريد بول سالزبورج", "Young Boys": "يانج بويز",
 "FC Copenhagen": "كوبنهاجن", "Olympiakos Piraeus": "أولمبياكوس", "PAOK": "باوك", "Slavia Praha": "سلافيا براج", "Sparta Praha": "سبارتا براج",
 "Dinamo Zagreb": "دينامو زغرب", "Red Star Belgrade": "النجم الأحمر", "Ferencvaros": "فيرينكفاروش", "Qarabag": "قراباج", "Malmo FF": "مالمو",
 "Bodo/Glimt": "بودو جليمت", "Pafos": "بافوس", "Kairat Almaty": "كايرات ألماتي",
 # Turkey
 "Galatasaray": "جالاتا سراي", "Fenerbahçe": "فنربخشة", "Fenerbahce": "فنربخشة", "Besiktas": "بشيكتاش", "Beşiktaş": "بشيكتاش",
 "Trabzonspor": "طرابزون سبور", "Istanbul Basaksehir": "باشاك شهير", "Samsunspor": "سامسون سبور", "Konyaspor": "قونيا سبور",
 # Saudi / Gulf
 "Al-Hilal Saudi FC": "الهلال", "Al-Hilal": "الهلال", "Al-Nassr": "النصر", "Al-Ittihad FC": "الاتحاد", "Al-Ittihad": "الاتحاد",
 "Al-Ahli Jeddah": "الأهلي السعودي", "Al-Ahli Saudi FC": "الأهلي السعودي", "Al-Ahli": "الأهلي السعودي", "Al-Shabab": "الشباب", "Al-Ettifaq": "الاتفاق", "Al-Taawoun": "التعاون",
 "Al Fayha": "الفيحاء", "Al-Fayha": "الفيحاء", "Al-Raed": "الرائد", "Al-Khaleej": "الخليج", "Al-Riyadh": "الرياض", "Damac": "ضمك",
 "Al-Okhdood": "الأخدود", "Al-Hazm": "الحزم", "Al Hazm": "الحزم", "Al-Najma": "النجمة", "Al-Qadisiyah FC": "القادسية", "Al-Qadsiah": "القادسية",
 "Al-Fateh": "الفتح", "Al Kholood": "الخلود", "Al-Kholood": "الخلود", "NEOM": "نيوم", "Al-Wehda": "الوحدة", "Al-Orobah": "العروبة",
 "Al-Sadd": "السد", "Al Sadd": "السد", "Al-Duhail": "الدحيل", "Al Ain": "العين", "Al-Wasl": "الوصل", "Shabab Al Ahli": "شباب الأهلي دبي",
 "Al-Wahda FC": "الوحدة", "Sharjah": "الشارقة", "Al Jazira": "الجزيرة",
 # Egypt (names API-Football uses)
 "Abu Qair Semad": "أبو قير للأسمدة", "Abo Qair Semads": "أبو قير للأسمدة", "Olympic El Qanah": "القناة", "Ghazl El Mahalla": "غزل المحلة",
 "Ghazl El Mehalla": "غزل المحلة", "El Gouna FC": "الجونة", "El Gouna": "الجونة", "Tala'ea El Gaish": "طلائع الجيش", "Talaea El Gaish": "طلائع الجيش",
 "Haras El Hodood": "حرس الحدود", "Pharco FC": "فاركو", "Pharco": "فاركو", "Telecom Egypt": "تليفونات بني سويف", "El Entag El Harby": "الإنتاج الحربي",
 "Al Mokawloon Al Arab": "المقاولون العرب", "El Mokawloon": "المقاولون العرب", "Misr Lel Makkasa": "مصر للمقاصة", "Baladiyat El Mahalla": "بلدية المحلة",
 "AL Masry": "المصري", "Asyut Petrol": "بترول أسيوط", "El Geish": "طلائع الجيش", "Enppi": "إنبي", "Wadi Degla": "وادي دجلة", "Kahrabaa Ismailia": "كهرباء الإسماعيلية", "Petrol Asyut": "بترول أسيوط", "Masr": "زد",
 # Morocco / Tunisia / Algeria / Africa
 "Wydad AC": "الوداد", "Raja Casablanca": "الرجاء", "RS Berkane": "نهضة بركان", "FAR Rabat": "الجيش الملكي", "Esperance Tunis": "الترجي",
 "Club Africain": "النادي الأفريقي", "CS Sfaxien": "الصفاقسي", "CR Belouizdad": "شباب بلوزداد", "USM Alger": "اتحاد الجزائر",
 "MC Alger": "مولودية الجزائر", "Mamelodi Sundowns": "صن داونز", "Orlando Pirates": "أورلاندو بيراتس", "Kaizer Chiefs": "كايزر تشيفز",
 "TP Mazembe": "مازيمبي", "Young Africans": "يانج أفريكانز", "Simba": "سيمبا", "Al Hilal Omdurman": "الهلال السوداني", "Al Merreikh": "المريخ",
 # Americas
 "Flamengo": "فلامنجو", "Palmeiras": "بالميراس", "Corinthians": "كورينثيانز", "Sao Paulo": "ساو باولو", "Santos": "سانتوس", "Fluminense": "فلومينينسي",
 "Botafogo": "بوتافوجو", "Gremio": "جريميو", "Internacional": "إنترناسيونال", "Atletico Mineiro": "أتلتيكو مينيرو", "Cruzeiro": "كروزيرو",
 "River Plate": "ريفر بليت", "Boca Juniors": "بوكا جونيورز", "Inter Miami": "إنتر ميامي", "Los Angeles FC": "لوس أنجلوس", "LA Galaxy": "لوس أنجلوس جالاكسي",
 "Seattle Sounders": "سياتل ساوندرز", "Club America": "الأمريكي", "Monterrey": "مونتيري", "Tigres UANL": "تيجريس", "Cruz Azul": "كروز أزول",
 "Penarol": "بينارول", "Nacional": "ناسيونال", "Colo-Colo": "كولو كولو",
 # Asia
 "Urawa Reds": "أوراوا ريد دياموندز", "Al Ain FC": "العين", "Pohang Steelers": "بوهانج ستيلرز", "Ulsan HD": "أولسان",
}
# youth / women suffixes the API puts on national teams and clubs
SUFFIX = {" U23": " تحت 23 سنة", " U22": " تحت 22 سنة", " U21": " تحت 21 سنة", " U20": " تحت 20 سنة", " U19": " تحت 19 سنة",
          " U18": " تحت 18 سنة", " U17": " تحت 17 سنة", " U16": " تحت 16 سنة", " W": " (سيدات)", " Women": " (سيدات)",
          " II": " (الرديف)", " B": " (الرديف)"}
ALL = {**COUNTRIES, **CLUBS}

# Egyptian league names exactly as API-Football spells them in the standings (16 Dec 2026) -> the site's Arabic names
ALL.update({"Pyramids FC": "بيراميدز", "Al Ahly": "الأهلي", "Zamalek SC": "الزمالك", "Ceramica Cleopatra": "سيراميكا كليوباترا",
            "Al Ittihad": "الاتحاد السكندري", "Future FC": "مودرن سبورت", "National Bank of Egypt": "البنك الأهلي", "Smouha SC": "سموحة",
            "Petrojet": "منتخب السويس", "Masr": "زد", "El Mokawloon": "المقاولون العرب", "AL Masry": "المصري", "Enppi": "الشرقية إنبي",
            "Wadi Degla": "وادي دجلة", "Ghazl El Mehalla": "غزل المحلة", "El Geish": "طلائع الجيش", "Olympic El Qanah": "القناة",
            "Abu Qair Semad": "أبو قير للأسمدة", "Asyut Petrol": "بترول أسيوط", "El Gouna FC": "الجونة"})

# 17 Dec 2026: names seen on the live page without Arabic
ALL.update({"Abha": "أبها", "Al Riyadh": "الرياض", "FC Andorra": "أندورا", "Fleetwood Town": "فليتوود تاون", "Granada CF": "غرناطة",
            "Real Ávila": "ريال أبيلا", "Real Avila": "ريال أبيلا", "Sporting Gijon": "سبورتينج خيخون", "Tenerife": "تنريفي",
            "Salford City": "سالفورد سيتي", "Crewe": "كروي ألكسندرا", "Panathinaikos": "باناثينايكوس", "Lech Poznan": "ليخ بوزنان",
            "Gent": "خنت", "NEC Nijmegen": "نايميخن", "Twente": "تفينتي", "SC Freiburg": "فرايبورج", "FC Midtjylland": "ميتييلاند",
            "FC Lugano": "لوجانو", "FC Thun": "تون", "FK Crvena Zvezda": "النجم الأحمر", "FK Jablonec": "يابلونيتس", "Brann": "برون",
            "Heart Of Midlothian": "هارتس", "Universitatea Craiova": "كرايوفا", "HNK Hajduk Split": "هايدوك سبليت", "CSKA Sofia": "سسكا صوفيا",
            "Aarhus": "آرهوس", "FC Nordsjaelland": "نوردشيلاند", "Mjallby AIF": "ميلبي", "Tondela": "تونديلا", "Sarıyer": "ساريير",
            "Horriya": "حرية", "Tanta SC": "طنطا", "El Dakhleya": "الداخلية", "Kahraba Ismailia": "كهرباء الإسماعيلية",
            "El Entag EL Harby": "الانتاج الحربي", "Maleyet Kafr El Zayiat": "ملوي", "Al Shorta": "الشرطة", "Al Arabi": "العربي",
            "Shabab Al Ahli Dubai": "شباب الأهلي دبي", "Sepahan FC": "سباهان", "Persib Bandung": "برسيب باندونج", "Muharraq": "المحرق",
            "Khalidiya": "الخالدية", "Al Shamal": "الشمال", "Al Seeb": "السيب", "Sohar": "صحار", "Oman Club": "نادي عمان",
            "Cape Town City": "كيب تاون سيتي", "Vita Club": "فيتا كلوب", "Santa Fe": "سانتا فيه", "Bucaramanga": "بوكارامانجا",
            "LD Alajuelense": "ألخويلينسي", "Union St. Gilloise": "يونيون سان جيلواز", "St. Truiden": "سانت تروند", "Riga": "ريجا"})

ALL.update({"ES Tunis": "الترجي", "Petro de Luanda": "بترو دي لواندا", "Maniema Union": "مانييما يونيون",
            "Nimes": "نيم", "Cannes": "كان", "Rouen": "روان", "Bayonne": "بايون", "Clermont Foot": "كليرمون فوت", "RED Star FC 93": "ريد ستار",
            "Oberlauterbach": "أوبرلاوتربخ", "Stade Bordelais": "ستاد بوردو", "Versailles": "فرساي", "Pontarlier": "بونتارلييه",
            "Al Khaleej Saihat": "الخليج", "Al Diriyah": "الدرعية", "Al Taawon": "التعاون", "Al Ta'awon": "التعاون", "Al-Faisaly FC": "الفيصلي",
            "Al Faisaly": "الفيصلي", "Amed": "آمد", "Göztepe": "جوزتيبي", "Kasımpaşa": "كاسم باشا", "Reims": "ريمس", "Saint Etienne": "سانت إتيان"})
# added 19 Dec 2026 (BOBOS: no English names on the live page)
ALL.update({"Alanyaspor": "ألانيا سبور", "Başakşehir": "باشاك شهير", "Erzurumspor FK": "أرضروم سبور", "Eyüpspor": "أيوب سبور",
            "Annecy": "أنسي", "Chambly Thelle FC": "شامبلي", "Châteaubriant": "شاتوبريان", "Epinal": "إبينال", "Estac Troyes": "تروا",
            "La Tamponnaise": "لا تامبونيز", "Lannion": "لانيون", "Le Mans": "لومان", "Les Ulis": "ليه أوليس", "Limonest": "ليمونست",
            "Orleans": "أورليان", "Quevilly": "كيفيي", "Racing Colombes 92": "راسينج كولومب", "Saint Paul en Jarez": "سان بول أون جاريز",
            "Saint-Pierre Milizac": "سان بيير ميليزاك", "St Ouen l'Aumône": "سان أوين لومون", "St-Pryvé St-Hilaire": "سان بريفيه سان هيلير",
            "Stade Brestois 29": "بريست", "Thaon": "تاون", "Union Cosnoise": "يونيون كوسنواز", "Racing Santander": "راسينج سانتاندير",
            "1º de Agosto": "بريميرو دي أوجوستو", "ASC Kara": "أسكو دي كارا", "Al Ahli Tripoli": "أهلي طرابلس", "Azam": "عزام",
            "Durban City": "ديربان سيتي", "Red Arrows": "ريد أروز", "Singida Black Stars": "سينجيدا بلاك ستارز",
            "FC Augsburg": "أوجسبورج", "FSV Mainz 05": "ماينز", "SC Paderborn 07": "بادربورن", "SV Elversberg": "إلفرسبيرج",
            "Hull City": "هال سيتي", "Horoya": "حوريا كوناكري", "Maghreb Fès": "المغرب الفاسي", "Renaissance Berkane": "نهضة بركان"})
