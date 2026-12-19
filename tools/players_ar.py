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
# Young Africans
"Abdutwalib Mshery": "مشيري", "Kouassi Yao": "كواسي ياو", "Ibrahim Hamad": "إبراهيم حمد", "Dickson Job": "ديكسون جوب",
"Mohamed Hussein": "محمد حسين", "Housseine Zakouani": "زاكواني", "Duke Abuya": "ديوك أبويا", "Mudathir Yahya": "مدثر يحيى",
"Stephane Aziz Ki": "عزيز كي", "Peter Shalulile": "شالوليلي", "Clement Mzize": "مزيزي",
}

import re as _re


def _key(n):
    n = _re.sub(r"[.\-']", " ", (n or "").lower())
    n = _re.sub(r"\b(el|al)\s+", "el", n)
    return " ".join(n.split())


_KEYED = {_key(k): v for k, v in AR.items()}


def ar(name):
    return AR.get(name) or _KEYED.get(_key(name)) or name
