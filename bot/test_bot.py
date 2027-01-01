"""Real questions with the answer they must give. Run before publishing any change to the bot: python3 bot/test_bot.py (exit 1 = do not publish).
Facts age: when a story changes, update the expected words."""
import subprocess, sys, time
from playwright.sync_api import sync_playwright
AR = [("محمد هاني","العضلة الضامة"),("مين حكم ماتش الزمالك وبيراميدز","بسيوني"),("نتيجة الأهلي وسيراميكا","2 - 2"),("الأهلي عمل ايه مع سيراميكا","2 - 2"),("آخر نتيجة للزمالك","النتيجة"),
 ("إمام عاشور هيمشي؟","عاشور"),("الونش هيلعب؟","بمزق"),("مين هداف الدوري","ممدوح"),("هدافين الدوري المصري","ممدوح"),("هداف مباريات الزمالك وبيراميدز","بن شرقي"),("هداف ماتشات الزمالك وبيراميدز","بن شرقي"),("بن شرقي جدد؟","شرقي"),("مصطفى محمد","مصطفى محمد"),("محمد عبد المنعم","نيس"),("الدباغ","الدباغ"),
 ("الزمالك كام نقطة","ورصيده"),("الفرق بين الأهلي وبيراميدز","الفرق"),("ترتيب الدوري المصري","بيراميدز"),("ترتيب الدوري السعودي","الهلال"),("مين متصدر الدوري الإنجليزي","متصدر"),
 ("مباريات النهارده","النهارده"),("ماتشات بكره","بكره"),("مواعيد مباريات الجولة القادمة","مباريات الجولة"),("مباريات الجولة","شارك الصورة"),("مواعيد الدوري المصري القادمة","مباريات الجولة"),("ماتشات الدوري الجاية","مباريات الجولة"),("ماتش الأهلي الجاي","الأهلي"),("آخر الأخبار","آخر الأخبار عندنا"),("اخبار الزمالك","آخر أخبار الزمالك"),("ليفربول","ليفربول"),
 ("ازيك","أهلاً بيك"),("شكرا","العفو"),("انت مين","أنا بوت"),("سعر الدولار النهارده","مش لاقي"),("اعمل كشري ازاي","مش لاقي"),("الطقس بكره","مش لاقي"),("asdf","مش لاقي")]
EN = [("Mohamed Hany","adductor"),("who is the referee of Zamalek Pyramids","Bassiouny"),("Ahly Ceramica score","2 - 2"),("Next Ahly match","Al Ahly"),("Next round fixtures","fixtures"),("premier league table","Arsenal"),("How many points does Zamalek have?","points"),
 ("Ashour","Ashour"),("Haaland","Haaland"),("hi","Welcome"),("weather today","could not find")]
srv = subprocess.Popen(['python3','-m','http.server','8799','-d','/home/claude/kora247-site'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL); time.sleep(1); bad = 0
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for q_, T in (('', AR), ('?lang=en', EN)):
            g = b.new_page()
            g.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url else r.abort())
            g.goto('http://127.0.0.1:8799/about.html' + q_, wait_until='load'); g.wait_for_timeout(500)
            for q, w in T:
                t = g.evaluate("async q=>{var d=document.createElement('div');d.innerHTML=await K247BOT_ANSWER(q);d.querySelectorAll('.st').forEach((e,i)=>{if(i)e.remove()});return d.textContent}", q)
                ok = w in t; bad += not ok; print('OK ' if ok else 'BAD', q, '|', t[:170 if ok else 400].replace('\n', ' '))
finally:
    srv.kill()
print('BOT TEST', 'FAILED %d' % bad if bad else 'OK'); sys.exit(1 if bad else 0)
