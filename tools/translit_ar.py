"""Last-resort Latin -> Arabic for team names that are not in ar_names.py yet,
so the live page never shows a name in Latin letters. Proper names are added to
ar_names.py by the news runs from live/missing_names.json."""
import re, unicodedata

WORDS = {
 "fc": "", "sc": "", "cf": "", "ac": "", "afc": "", "cd": "", "ca": "", "club": "", "sk": "", "fk": "", "if": "", "bk": "",
 "united": "يونايتد", "utd": "يونايتد", "city": "سيتي", "real": "ريال", "sporting": "سبورتنج", "athletic": "أتلتيك",
 "atletico": "أتلتيكو", "deportivo": "ديبورتيفو", "olympique": "أولمبيك", "olympic": "أولمبيك", "racing": "راسينج",
 "union": "يونيون", "inter": "إنتر", "dynamo": "دينامو", "dinamo": "دينامو", "sport": "سبورت", "sports": "سبورتس",
 "stars": "ستارز", "star": "ستار", "rangers": "رينجرز", "rovers": "روفرز", "wanderers": "واندررز", "town": "تاون",
 "black": "بلاك", "bulls": "بولز", "lions": "ليونز", "eagles": "إيجلز", "white": "وايت", "young": "يانج",
 "al": "ال", "el": "ال", "de": "دي", "do": "دو", "da": "دا", "la": "لا", "le": "لو", "les": "لي", "of": "أوف",
 "saint": "سانت", "st": "سانت", "san": "سان", "santa": "سانتا", "national": "ناشونال", "royal": "رويال",
 "academy": "أكاديمي", "women": "للسيدات", "reserves": "الرديف", "ii": "الثاني", "b": "ب",
}
DI = [("sch", "ش"), ("tch", "تش"), ("sh", "ش"), ("ch", "تش"), ("kh", "خ"), ("gh", "غ"), ("th", "ث"), ("ph", "ف"),
      ("dj", "ج"), ("ou", "و"), ("oo", "و"), ("ee", "ي"), ("ei", "ي"), ("ie", "ي"), ("ai", "اي"), ("ay", "اي"),
      ("qu", "ك"), ("ck", "ك"), ("ll", "ل"), ("ss", "س"), ("tt", "ت"), ("nn", "ن"), ("mm", "م"), ("rr", "ر"),
      ("pp", "ب"), ("ff", "ف"), ("zz", "ز"), ("gu", "ج")]
CH = {"b": "ب", "c": "ك", "d": "د", "f": "ف", "g": "ج", "h": "ه", "j": "ج", "k": "ك", "l": "ل", "m": "م", "n": "ن",
      "p": "ب", "q": "ك", "r": "ر", "s": "س", "t": "ت", "v": "ف", "w": "و", "x": "كس", "y": "ي", "z": "ز",
      "a": "ا", "e": "ي", "i": "ي", "o": "و", "u": "و"}


def _word(w):
    lw = w.lower()
    if lw in WORDS:
        return WORDS[lw]
    if lw.isdigit():
        return lw
    out, i = "", 0
    while i < len(lw):
        two = next((a for a in DI if lw.startswith(a[0], i)), None)
        if two:
            out += two[1]; i += len(two[0]); continue
        ch = lw[i]
        if ch == "c" and i + 1 < len(lw) and lw[i + 1] in "eiy":
            out += "س"
        elif ch in "aeiou":
            if i == 0:
                out += "أ" if ch in "aeo" else ("إ" if ch == "i" else "أو")
            elif ch == "e" and i == len(lw) - 1:
                out += ""            # silent final e
            elif ch == "e" and i + 1 < len(lw) and lw[i + 1] not in "aeiou" and i + 2 < len(lw):
                out += ""            # short e between consonants
            else:
                out += CH[ch]
        else:
            out += CH.get(ch, "")
        i += 1
    if out.endswith("ا") and lw.endswith("a") and len(out) > 2:
        out = out[:-1] + "ا"
    return out


def translit(name):
    s = unicodedata.normalize("NFKD", name)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^A-Za-z0-9 ]", " ", s)
    words, parts, glue = s.split(), [], ""
    for w in words:
        if w.lower() in ("al", "el") and len(words) > 1:
            glue = "ال"; continue
        t = _word(w)
        if glue and t:
            t = glue + t; glue = ""
        parts.append(t)
    r = " ".join(p for p in parts if p).strip()
    return r or name
