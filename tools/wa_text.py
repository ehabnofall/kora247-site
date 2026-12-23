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

def ar(x):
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
        out.append(f"{r['rank']}. {ar(r['team'])} — *{r['pts']}* ({r['p']})")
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
res = {"updated": d.get("updated"), "matches": matches(), "news": news(), "tables": {}}
for key, title, lid in LG:
    rows = d.get("egypt_table") if key == "egypt" else (T.get(lid) or {}).get("rows")
    if rows:
        res["tables"][key] = {"title": title, "text": table(title, rows, f"https://kora247.online/tables.html#{key}")}
json.dump(res, open(os.path.join(ROOT, "live/wa.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("wa.json ok", len(res["tables"]), "tables")
