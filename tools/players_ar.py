"""Arabic names for players shown on line-up banners. Unknown names stay in Latin letters."""
AR = {
# Zamalek
"Mohamed Awad": "محمد عواد", "Omar Gaber": "عمر جابر", "Mohamed Ismail": "محمد إسماعيل", "Mahmoud Hamdi": "الونش",
"Ahmed Fatouh": "أحمد فتوح", "Abdallah El-Said": "عبد الله السعيد", "Oday Dabbagh": "عدي الدباغ", "Mohamed Shehata": "محمد شحاتة",
"Mohammed Hamad": "محمد حمد", "Chico Banza": "شيكو بانزا", "Ahmed Sherif": "أحمد شريف", "Mahmoud Bentayg": "محمود بنتايك",
"Mahmoud Gehad": "محمود جهاد", "Hossam Ashraf": "حسام أشرف", "Ahmed Esho": "أحمد عيشو", "Mohamed El Sayed": "محمد السيد",
"Mahdi Soliman": "مهدي سليمان", "El Sayed Osama": "السيد أسامة", "Mohamed Farag": "محمد فرج", "Ahmed Rabia": "أحمد ربيع",
"Naser Mansi": "ناصر منسي",
# Al Ahly (API-Football spellings vary: the lookup below ignores case, dots, hyphens and "El")
"Mohamed El Shenawy": "محمد الشناوي", "Mostafa Shobeir": "مصطفى شوبير", "Hamza Alaa": "حمزة علاء",
"Yasser Ibrahim": "ياسر إبراهيم", "Ashraf Dari": "أشرف داري", "Achraf Dari": "أشرف داري", "Hady Riad": "هادي رياض", "Hadi Riad": "هادي رياض",
"Mohamed Hany": "محمد هاني", "Ahmed Eid": "أحمد عيد", "Tawfik Mohamed": "توفيق محمد", "Ahmed Nabil Koka": "أحمد نبيل كوكا", "Ahmed Nabil": "أحمد نبيل كوكا",
"Marwan Attia": "مروان عطية", "Akram Tawfik": "أكرم توفيق", "Omar El Saie": "عمر الساعي", "Omar Al Saie": "عمر الساعي",
"Mohamed Magdy Afsha": "أفشة", "Mohamed Magdy": "أفشة", "Afsha": "أفشة", "Ali Mahmoud": "علي محمود", "Emam Ashour": "إمام عاشور", "Imam Ashour": "إمام عاشور",
"Taher Mohamed Taher": "طاهر محمد طاهر", "Taher Mohamed": "طاهر محمد طاهر", "Hussein El Shahat": "حسين الشحات", "Hussein Elshahat": "حسين الشحات",
"Ahmed Sayed Zizo": "زيزو", "Ahmed Zizo": "زيزو", "Zizo": "زيزو", "Ahmed Sayed": "زيزو", "Mohamed Abdallah": "محمد عبد الله",
"Achraf Bencharki": "بن شرقي", "Ashraf Bencharki": "بن شرقي", "Aktay Abdallah": "أقطاي عبد الله", "Sofiane Bendjedida": "بنجديدة",
"Mounsef Bakrar": "منصف بقرار", "Mahmoud Salah": "محمود صلاح", "Karim Fouad": "كريم فؤاد", "Ahmed Reda": "أحمد رضا",
"Mohamed Raafat": "محمد رأفت", "Karim El Debes": "كريم الدبيس", "Ahmed Kabaka": "كباكا", "Ahmed Khaled Kabaka": "كباكا",
"A. Dari": "أشرف داري", "Hady Reyad": "هادي رياض", "Mohamed Magdi Kafsha": "أفشة", "Omar El Saeey": "عمر الساعي",
"Ahmed Koka": "أحمد نبيل كوكا", "M. Raafat": "محمد رأفت", "A. Abdallah": "أقطاي عبد الله", "M. Abdallah": "محمد عبد الله",
"M. Bakrar": "منصف بقرار", "A. Bencharki": "بن شرقي", "S. Benjdida": "بنجديدة", "O. Moawad": "معوض", "M. Salah": "محمود صلاح",
"Amr El Gazar": "عمرو الجزار", "Yassin Marei": "ياسين مرعي", "Ahmed Hashem": "أحمد هاشم",
# Raja Casablanca (2026-27 squad as API-Football lists it)
"M. Harrar": "المهدي الحرار", "Mehdi Harrar": "المهدي الحرار", "K. Kbiri": "الكبيري", "S. Antra": "عنترة", "Yassine Zoubir": "ياسين الزبير",
"Michael Agbepkonu": "أغبيكونو", "B. Arrassi": "العراسي", "B. Benoun": "بدر بنون", "Badr Benoun": "بدر بنون",
"M. Boulacsout": "محمد بولكسوت", "Mohamed Boulacsout": "محمد بولكسوت", "A. El Amloud": "أيوب العملود", "Ayoub El Amloud": "أيوب العملود",
"Marian Huja": "ماريان هوجا", "A. Khammas": "خماس", "Eddine Knaidil": "شمس الدين قنديل", "Chemseddine Knaidil": "شمس الدين قنديل",
"I. Mokadem": "إسماعيل مقدم", "Ismail Mokadem": "إسماعيل مقدم", "M. Al Makahasi": "محمد المكعازي", "Mohamed Al Makaazi": "محمد المكعازي",
"Y. Bakiz": "بكيز", "A. Barkok": "أيمن بركوك", "Aymen Barkok": "أيمن بركوك", "Anass Benomar": "أنس بنعمر", "O. Chraibi": "الشرايبي",
"I. Zidani": "الزيداني", "A. Bettaieb": "بالطيب", "Y. Dahmani": "الدحماني", "M. El Idrissy": "الإدريسي", "A. Ennaffati": "آدم النفاتي",
"Adam Ennaffati": "آدم النفاتي", "Felipinho": "فيليبينيو", "Y. Iguiz": "إيكيز", "I. Khafi": "الخافي", "A. Laftah": "لفتاح",
"B. Ould-Chikh": "بلال ولد الشيخ", "Bilal Ould-Chikh": "بلال ولد الشيخ", "M. Oyewusi": "أويووسي", "P. Sakho": "ساخو",
"Mohammed Abu Zurayq": "محمد أبو زريق",
# Young Africans
"Abdutwalib Mshery": "مشيري", "Kouassi Yao": "كواسي ياو", "Ibrahim Hamad": "إبراهيم حمد", "Dickson Job": "ديكسون جوب",
"Mohamed Hussein": "محمد حسين", "Housseine Zakouani": "زاكواني", "Duke Abuya": "ديوك أبويا", "Mudathir Yahya": "مدثر يحيى",
"N. Gradisar": "جراديشار", "N. Gradišar": "جراديشار", "Nejc Gradisar": "جراديشار", "Nejc Gradišar": "جراديشار",
"Stephane Aziz Ki": "عزيز كي", "Peter Shalulile": "شالوليلي", "Clement Mzize": "مزيزي",
}

import re as _re


def _key(n):
    n = _re.sub(r"[.\-']", " ", (n or "").lower())
    toks = [t for t in n.split() if t not in ("el", "al")]
    toks = [t[2:] if t[:2] in ("el", "al") and len(t) > 5 else t for t in toks]
    return " ".join(toks)


_KEYED = {_key(k): v for k, v in AR.items()}


_LAST = {}
for _k, _v in _KEYED.items():
    _LAST.setdefault(_k.split()[-1], set()).add(_v)
_LAST = {k: next(iter(v)) for k, v in _LAST.items() if len(v) == 1 and len(k) > 3}


try:
    import json as _json, os as _os
    TOK = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "names_ar.json"), encoding="utf-8"))
except Exception:
    TOK = {}


_COMMON = set(TOK.pop("_common", "").split())   # surnames that players of several clubs have: an initial is not enough («M. Hamdi» is not الونش)


def words_ar(name):
    """Arabic spelling word by word (names_ar.json: every word used in the Egyptian league squads, 24 Dec 2026). None when a word is unknown.
    An initial at the start is dropped («J. Arthur» -> آرثر), «El/Al» joins the next word, «Abd El X» -> عبد الX."""
    w = _re.sub(r"[.\-'’]", " ", (name or "").lower()).split()
    while len(w) > 1 and len(w[0]) == 1:
        w = w[1:]
    while len(w) > 1 and w[-1] in ("el", "al"):
        w = w[:-1]
    out, i = [], 0
    while i < len(w):
        t = w[i]
        if len(t) == 1:
            i += 1; continue
        if t in ("abd", "abdel", "abdul") and i + 1 < len(w):
            j = i + 1
            if w[j] in ("el", "al", "ul") and j + 1 < len(w): j += 1
            v = TOK.get(w[j])
            if not v: return None
            out.append("عبد " + ("ال" + v if not v.startswith("ال") else v)); i = j + 1; continue
        if t == "aboul" and i + 1 < len(w) and TOK.get(w[i + 1]):
            out.append("أبو ال" + TOK[w[i + 1]]); i += 2; continue
        if t in ("el", "al") and i + 1 < len(w):
            v = TOK.get(w[i + 1])
            if not v: return None
            out.append(v if v.startswith("ال") else "ال" + v); i += 2; continue
        v = TOK.get(t)
        if not v and t[:2] in ("el", "al") and TOK.get(t[2:]):
            v = "ال" + TOK[t[2:]]
        if not v: return None
        out.append(v); i += 1
    return " ".join(out) or None


def ar(name):
    """Exact name, the same name ignoring case/dots/hyphens/El, a surname that only one known player has (only when the given name is missing or an initial:
    «Ahmed Hany» is not «Mohamed Hany»), then word by word."""
    k = _key(name); t = k.split()
    return (AR.get(name) or _KEYED.get(k) or (_LAST.get(t[-1]) if t and (len(t) == 1 or len(t[0]) == 1) and t[-1] not in _COMMON else None)
            or words_ar(name) or name)
