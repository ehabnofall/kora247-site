"""Cover (YouTube Shorts thumbnail) of a reel, 1080x1920, in the look of the reels.
Usage: python3 tools/reel/cover.py morning|noon|evening|matchday 2026-12-21 out.jpg
Other videos: the slot can be "line 1/line 2", and the day "-" or any text for the red pill."""
import sys, pathlib, datetime
from playwright.sync_api import sync_playwright
T = {"morning": ("أخبار", "الصباح"), "noon": ("أخبار", "الظهيرة"), "evening": ("حصيلة", "اليوم"), "matchday": ("يوم", "المباراة")}
DAYS = ["الاثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة", "السبت", "الأحد"]
MON = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
slot, day, out = sys.argv[1:4]
photo = sys.argv[4] if len(sys.argv) > 4 else None   # optional picture: one line of text "white/red" under it
if day[:4].isdigit() and len(day) == 10:
    d = datetime.date.fromisoformat(day)
    day = f"{DAYS[d.weekday()]} {d.day} {MON[d.month-1]} {d.year}"
with sync_playwright() as p:
    b = p.chromium.launch(args=["--allow-file-access-from-files"])
    g = b.new_page(viewport={"width": 1080, "height": 1920})
    g.goto((pathlib.Path(__file__).parent / "cover.html").resolve().as_uri())
    g.evaluate("Promise.all(['900 90px C','700 90px C'].flatMap(f=>[document.fonts.load(f,'أ'),document.fonts.load(f,'k')]))")
    g.evaluate("a=>set(...a)", [*(T.get(slot) or slot.split("/")), day])
    if photo:
        if photo.endswith('.png'): g.evaluate("document.body.classList.add('cut')")   # a cut-out (transparent background)
        g.evaluate("([u,a,b])=>{document.body.classList.add('pic');document.getElementById('ph').style.backgroundImage='url('+u+')';document.getElementById('a').style.fontSize='';document.getElementById('a').innerHTML='<span>'+a+' <i>'+b+'</i></span>'}", [pathlib.Path(photo).resolve().as_uri(), *slot.split("/")])
    g.wait_for_timeout(500)
    g.screenshot(path=out, type="jpeg", quality=90)
    b.close()
