"""Question to the fans, two clubs (1200x630): python3 tools/question.py out.jpg "الأهلي" "بيراميدز" "هل يهاب الأهلي بيراميدز؟" "أم يتحاشى اللقاء بسبب مستواه الحالي؟"
BOBOS's red button, Cairo only (Zain is for player names). Then post it with flash.py ("lead", "nopush")."""
import html, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import banner as B


def make(out, a, b, q, q2=""):
    h = B.page("ko", a, b, 0, 0)
    u, sl = B._btn("سؤال للجماهير")
    h = re.sub(r'<div class="tag">.*?</div>', '<div class="tag">سؤال للجماهير</div>', h).replace("0 - 0", "؟")
    h = h.replace('<div class="sub"></div>', '<div class="sub q">%s<br><span>%s</span></div>' % (html.escape(q), html.escape(q2)))
    h = h.replace("</style>", ".teams{top:138px!important}.nm{font-size:38px!important;margin-top:6px!important}.sc{font-family:Cairo!important;font-size:170px!important;color:#ff3b3b}.q{top:398px!important;font-size:58px!important;font-weight:900!important;line-height:1.35!important;color:#fff!important}.q span{font-size:40px;color:#ffcf40}.wm{bottom:14px!important}</style>", 1)
    d = tempfile.mkdtemp(); f = os.path.join(d, "q.html"); p = os.path.join(d, "q.png"); open(f, "w", encoding="utf-8").write(h)
    subprocess.run([B.chrome_bin(), "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=4000", "--window-size=1200,630", "--screenshot=" + p, "file://" + f], capture_output=True)
    from PIL import Image
    Image.open(p).convert("RGB").save(out, quality=92)


if __name__ == "__main__":
    make(*sys.argv[1:])
