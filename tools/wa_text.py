# Builds live/wa.json: ready-made Arabic texts for the WhatsApp auto-reply (Supabase function kora-wa).
# Runs after fetch_live.py in live.yml. No secrets, no personal data.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ar_names import ALL as AR, SUFFIX as SUF
from translit_ar import translit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
d = J("live/data.json")
NAMES = dict(d.get("names") or {})
# API name: (Arabic as we write it, crest file) — spelling or crest the general lists miss (24 Dec 2026)
FIX = {"Hull City": ("هال سيتي", "hull-city"), "Coventry": ("كوفنتري", "coventry"), "Ipswich": ("إبسويتش", "ipswich"), "Barcelona": ("برشلونة", "barcelona"),
       "Rayo Vallecano": ("رايو فاييكانو", "rayo"), "Racing Santander": ("راسينج سانتاندير", "racing-santander"), "Deportivo La Coruna": ("ديبورتيفو لاكورونيا", "deportivo-la-coruna"),
       "Malaga": ("مالاجا", "malaga"), "Juventus": ("يوفنتوس", "juventus"), "Frosinone": ("فروزينوني", "frosinone"), "Monza": ("مونزا", "monza"), "Venezia": ("فينيزيا", "venezia"),
       "Bayern München": ("بايرن ميونخ", "bayern"), "SV Elversberg": ("إلفرسبيرج", "sv-elversberg"), "SC Paderborn 07": ("بادربورن", "sc-paderborn-07"), "FC Schalke 04": ("شالكه", "fc-schalke-04"),
       "Union Berlin": ("يونيون برلين", "union-berlin"), "Paris Saint Germain": ("باريس سان جيرمان", "psg"), "Le Mans": ("لومان", "le-mans"), "Estac Troyes": ("تروا", "estac-troyes"),
       "Al-Ittihad FC": ("الاتحاد", "ittihad-jeddah"), "Al Shabab": ("الشباب", "shabab-saudi"), "NEOM": ("نيوم", "neom"), "Al-Ettifaq": ("الاتفاق", "ettifaq"), "Al Diriyah": ("الدرعية", "al-diriyah"),
       "Al Khaleej Saihat": ("الخليج", "khaleej"), "Al-Faisaly FC": ("الفيصلي", "al-faisaly-fc"), "Al Riyadh": ("الرياض", "al-riyadh"), "Al Taawon": ("التعاون", "taawoun"), "Al-Fateh": ("الفتح", "al-fateh"),
       "Abha": ("أبها", "abha"), "Galatasaray": ("جالطة سراي", "galatasaray"), "Beşiktaş": ("بشكتاش", "besiktas"), "Amed": ("آمد سبور", "amed"), "Gençlerbirliği S.K.": ("جنتشلر بيرليجي", "genclerbirligi"),
       "Çorum FK": ("تشوروم", "corum-fk"), "Erzurumspor FK": ("أرضروم سبور", "erzurumspor-fk")}

def ar(x):
    if x in FIX: return FIX[x][0]
    if x in NAMES: return NAMES[x]
    if x in AR: return AR[x]
    for k, v in SUF.items():
        if x.endswith(k) and x[:-len(k)] in AR: return AR[x[:-len(k)]] + v
    return translit(x)

LORDER = [233, 714, 895, 12, 20, 6, 29, 1, 2, 3, 848, 39, 48, 45, 140, 143, 135, 137, 78, 81, 61, 66, 307, 203, 10]
WATCH = ["Al Ahly", "Zamalek SC", "Zamalek", "Egypt", "Pyramids FC", "Liverpool", "Tottenham", "Trabzonspor"]
LCOMP = {233: "الدوري المصري", 714: "كأس مصر", 895: "كأس الرابطة", 12: "دوري أبطال أفريقيا", 20: "الكونفدرالية",
         6: "كأس أمم أفريقيا", 29: "تصفيات المونديال", 1: "كأس العالم", 2: "دوري أبطال أوروبا", 3: "الدوري الأوروبي",
         848: "دوري المؤتمر", 39: "الدوري الإنجليزي", 48: "كأس الرابطة الإنجليزية", 45: "كأس إنجلترا",
         140: "الدوري الإسباني", 143: "كأس ملك إسبانيا", 135: "الدوري الإيطالي", 137: "كأس إيطاليا",
         78: "الدوري الألماني", 81: "كأس ألمانيا", 61: "الدوري الفرنسي", 66: "كأس فرنسا", 307: "الدوري السعودي",
         203: "الدوري التركي", 10: "مباراة ودية"}
LIVE = ("1H", "2H", "ET", "BT", "P", "LIVE", "INT", "HT")
DONE = ("FT", "AET", "PEN")

def matches():
    fx = [f for f in d.get("fixtures", []) if f.get("home") and
          (f.get("league_id") in LORDER or f.get("home") in WATCH or f.get("away") in WATCH)]
    def rank(f):
        w = [x for x in (f["home"], f["away"]) if x in WATCH]
        return (-100 + WATCH.index(w[0])) if w else (LORDER.index(f["league_id"]) if f.get("league_id") in LORDER else 99)
    fx = sorted(fx, key=lambda f: (rank(f), f.get("time", "")))[:12]
    if not fx:
        return "⚽ مفيش مباريات مهمة النهارده.\n\nكل المواعيد على الموقع:\nhttps://kora247.online/live.html"
    out, comp = ["⚽ *أهم مباريات النهارده* (بتوقيت القاهرة)"], None
    for f in sorted(fx, key=lambda f: (LORDER.index(f["league_id"]) if f.get("league_id") in LORDER else 99, f.get("time", ""))):
        c = LCOMP.get(f.get("league_id"), f.get("league", ""))
        if c != comp:
            out.append(f"\n🏆 *{c}*"); comp = c
        h, a, st = ar(f["home"]), ar(f["away"]), f.get("status", "NS")
        if st in LIVE:
            s = "استراحة" if st == "HT" else f"الدقيقة {f.get('elapsed') or ''}"
            out.append(f"🟢 {h} {f.get('gh')} - {f.get('ga')} {a}  ({s})")
        elif st in DONE:
            out.append(f"🔴 {h} {f.get('gh')} - {f.get('ga')} {a}  (انتهت)")
        elif st in ("PST", "CANC", "ABD"):
            out.append(f"⚪ {h} × {a}  (مؤجلة)")
        else:
            out.append(f"🕒 {f.get('time', '')}  {h} × {a}")
    out.append("\nالتفاصيل لحظة بلحظة:\nhttps://kora247.online/live.html")
    return "\n".join(out)

def table(title, rows, link):
    out = [f"🏆 *جدول {title}*", "الترتيب. الفريق — النقاط (لعب)"]
    for r in rows[:20]:
        out.append(f"{r['rank']}. {ar(r['team'])}{ {'w': ' 🟢', 'l': ' 🔴', 'd': ' ⚪'}.get(r.get('live'), '') } — *{r['pts']}* ({r['p']})")
    out.append(f"\nالجدول كامل:\n{link}")
    return "\n".join(out)

def news():
    s = J("search.json")[:3]
    out = ["📰 *آخر الأخبار*"]
    for i, x in enumerate(s, 1):
        out.append(f"\n{i}. *{x['t']}*\nhttps://kora247.online{x['u']}")
    return "\n".join(out)

LG = [("egypt", "الدوري المصري", None), ("pl", "الدوري الإنجليزي", "39"), ("laliga", "الدوري الإسباني", "140"),
      ("seriea", "الدوري الإيطالي", "135"), ("bundes", "الدوري الألماني", "78"), ("ligue1", "الدوري الفرنسي", "61"),
      ("saudi", "الدوري السعودي", "307"), ("turkey", "الدوري التركي", "203")]
try:
    T = J("live/tables.json").get("leagues", {})
except Exception:
    T = {}
for _k, _v in (d.get("tables_live") or {}).items():   # leagues with a match on now (live_tables.py)
    if _k in T: T[_k] = dict(T[_k], rows=_v)
res = {"updated": d.get("updated"), "matches": matches(), "news": news(), "tables": {}}
for key, title, lid in LG:
    rows = d.get("egypt_table") if key == "egypt" else (T.get(lid) or {}).get("rows")
    if rows:
        res["tables"][key] = {"title": title, "text": table(title, rows, f"https://kora247.online/tables.html#{key}")}

# pictures of the tables: live/wa/<league>-<hash>.jpg, drawn only when a table changes; the text stays as the fallback
def pictures():
    import glob, hashlib
    import table_img
    from banner import CREST
    os.makedirs(os.path.join(ROOT, "live/wa"), exist_ok=True)
    y, m = (int(x) for x in str(d.get("updated") or "2026-12")[:7].split("-")[:2]) if str(d.get("updated") or "")[:4].isdigit() else (2026, 12)
    y -= m < 7
    for key, title, lid in LG:
        rows = d.get("egypt_table") if key == "egypt" else (T.get(lid) or {}).get("rows")
        if not rows: continue
        R = [dict(rank=r["rank"], ar=ar(r["team"]), crest=FIX[r["team"]][1] if r["team"] in FIX else CREST.get(ar(r["team"])), p=r["p"], gd=r["gd"], pts=r["pts"], live=r.get("live", 0)) for r in rows[:20]]
        R = [dict(r, crest=r["crest"] if r["crest"] and os.path.exists(f"{ROOT}/assets/clubs/{r['crest']}.png") else None) for r in R]
        h = hashlib.md5(json.dumps([6 if key == 'egypt' else 5, y, R], ensure_ascii=False).encode()).hexdigest()[:10]
        rel = f"live/wa/{key}-{h}.jpg"; f = os.path.join(ROOT, rel)
        if not os.path.exists(f):
            png = table_img.make("جدول " + title, f"موسم {y} – {y + 1}", R, "/tmp/wa-table.png")
            if not png: continue
            try:
                from PIL import Image
            except ImportError:      # a runner without pillow
                import subprocess
                subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "pillow"], check=False)
                import importlib, site; importlib.reload(site); importlib.invalidate_caches()
                from PIL import Image
            Image.open(png).convert("RGB").save(f, quality=88, optimize=True)
            for o in sorted(glob.glob(os.path.join(ROOT, f"live/wa/{key}-*.jpg")), key=os.path.getmtime)[:-3]: os.remove(o)
            print("table picture", rel)
        res["tables"][key]["img"] = "https://raw.githubusercontent.com/ehabnofall/kora247-site/main/" + rel
        now = [f for f in d.get("fixtures", []) if f.get("league_id") == int(lid or 233) and f.get("status") in LIVE]
        on = "".join(f"\n🟢 {ar(f['home'])} {f.get('gh') or 0} - {f.get('ga') or 0} {ar(f['away'])} ({'استراحة' if f['status'] == 'HT' else 'د ' + str(f.get('elapsed') or '')})" for f in now)
        res["tables"][key]["cap"] = f"🏆 *جدول {title}*\nآخر تحديث: {str(d.get('updated') or '')[:16]} بتوقيت القاهرة{chr(10) + chr(10) + 'بيلعبوا دلوقتي:' + on if on else ''}\n\nالجدول كامل:\nhttps://kora247.online/tables.html#{key}\n\nابعته لصاحبك:\nhttps://kora247.online/share.html"
# the next round of the Egyptian League (BOBOS, 26 Dec 2026): text + picture (tools/round_img.py), for WhatsApp and the site bot
_D = ["الاثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة", "السبت", "الأحد"]
_M = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
def the_round():
    import datetime
    r = d.get("egypt_round") or {}; now = {f["id"]: f for f in d.get("fixtures", []) if f.get("id")}
    ms = [dict(m, **{k: now[m["id"]].get(k) for k in ("status", "elapsed", "gh", "ga") if m["id"] in now}) for m in r.get("matches") or []]
    if not ms: return None
    days, out = [], [f"📅 *مواعيد مباريات الجولة {r.get('num') or 'القادمة'}*", "الدوري المصري، بتوقيت القاهرة"]
    for m in ms:
        t = datetime.date.fromisoformat(m["date"]); lab = f"{_D[t.weekday()]} {t.day} {_M[t.month - 1]}"
        if not days or days[-1][0] != lab: days.append((lab, [])); out.append(f"\n*{lab}*")
        h, a, st = ar(m["home"]), ar(m["away"]), m.get("status") or "NS"; hh, mm = map(int, m["time"].split(":")); k = f"{hh % 12 or 12}:{mm:02d} {'م' if hh > 11 else 'ص'}"
        c = [x if x and os.path.exists(f"{ROOT}/assets/clubs/{x}.png") else None for x in (_crest(m["home"]), _crest(m["away"]))]
        x = dict(h=h, a=a, hc=c[0], ac=c[1], mid=k, sub="", col="#b5b5b5")
        if st in LIVE or st in DONE:      # written right to left: the home team's goals come out on the right, beside its name
            x.update(mid=f"{m.get('gh') or 0} - {m.get('ga') or 0}", sub="مباشر" if st in LIVE else "انتهت", col="#22e55c" if st in LIVE else "#ff5c5c")
            out.append(f"{'🟢' if st in LIVE else '🔴'} {h} {m.get('gh') or 0} - {m.get('ga') or 0} {a} ({('استراحة' if st == 'HT' else 'د ' + str(m.get('elapsed') or '')) if st in LIVE else 'انتهت'})")
        elif st in ("PST", "CANC", "ABD"): x.update(mid="مؤجلة"); out.append(f"⚪ {h} × {a} (مؤجلة)")
        else: out.append(f"🕒 {k}  {h} × {a}")
        days[-1][1].append(x)
    return {"num": r.get("num"), "text": "\n".join(out) + "\n\nكل المواعيد والنتائج:\nhttps://kora247.online/league.html#fixtures", "days": days}
def _crest(t):
    from banner import CREST
    return FIX[t][1] if t in FIX else CREST.get(ar(t))
def round_picture(r):
    import glob, hashlib
    import round_img
    h = hashlib.md5(json.dumps([1, r["num"], r["days"]], ensure_ascii=False).encode()).hexdigest()[:10]; rel = f"live/wa/round-{h}.jpg"; f = os.path.join(ROOT, rel)
    if not os.path.exists(f):
        os.makedirs(os.path.dirname(f), exist_ok=True)
        png = round_img.make(r["num"] or "القادمة", r["days"], "/tmp/wa-round.png")
        if not png: return
        from PIL import Image
        Image.open(png).convert("RGB").save(f, quality=88, optimize=True)
        for o in sorted(glob.glob(os.path.join(ROOT, "live/wa/round-*.jpg")), key=os.path.getmtime)[:-3]: os.remove(o)
        print("round picture", rel)
    r["img"] = "https://raw.githubusercontent.com/ehabnofall/kora247-site/main/" + rel
    r["cap"] = f"📅 *مواعيد مباريات الجولة {r['num'] or 'القادمة'}* من الدوري المصري، بتوقيت القاهرة\n\nكل المواعيد والنتائج:\nhttps://kora247.online/league.html#fixtures"

try:
    pictures()
except Exception as e:
    print("table pictures failed:", e)
try:
    _r = the_round()
    if _r:
        try: round_picture(_r)
        except Exception as e: print("round picture failed:", e)
        _r.pop("days"); res["round"] = _r
except Exception as e:
    print("round failed:", e)
json.dump(res, open(os.path.join(ROOT, "live/wa.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("wa.json ok", len(res["tables"]), "tables")
