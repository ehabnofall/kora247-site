"""Gate: every hand-made video must close with OUR ending, the end card of the news reels and the voice outro (BOBOS, again on 1 Jan 2027: «ما تنساش الاوترو عشان دايما بتنساها»).
python3 tools/reel/ending.py VIDEO  -> exit 1 when the card or the voice is missing. Add it with gen/h2h/sign.py."""
import os, subprocess, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))


def raw(a): return subprocess.run(['ffmpeg', '-v', 'error'] + a, check=True, capture_output=True).stdout


def voice(a):  # loudness envelope of the speech band, 20 ms steps
    x = np.frombuffer(a, '<f4').astype(float); n = len(x) // 320; e = np.sqrt((x[:n * 320].reshape(n, 320) ** 2).mean(1)); return e - e.mean()


def check(v):
    pic = lambda a: np.frombuffer(raw(a + ['-frames:v', '1', '-vf', 'scale=108:192', '-pix_fmt', 'gray', '-f', 'rawvideo', '-']), np.uint8).astype(float)
    a = pic(['-sseof', '-0.4', '-i', v]); card = max(float(np.corrcoef(a, pic(['-i', H + '/' + f]))[0, 1]) for f in ('endcard.png', 'endcard2.png'))  # the quiet card, or the new look (1 Jan 2027)
    af = ['-vn', '-ac', '1', '-ar', '16000', '-af', 'highpass=f=250,lowpass=f=3500', '-f', 'f32le', '-']
    x, o = voice(raw(['-sseof', '-6', '-i', v] + af)), voice(raw(['-i', H + '/../../assets/sounds/outro-kora247.mp3'] + af)); o = o[:190]; best = 0
    for i in range(0, max(1, len(x) - len(o) + 1)):
        w = x[i:i + len(o)]; k = min(len(w), len(o)); best = max(best, float(np.corrcoef(w[:k], o[:k])[0, 1]))
    return card, best


if __name__ == '__main__':
    c, s = check(sys.argv[1]); print(f'ending: card {c:.2f}, voice {s:.2f}')
    if c < .85 or s < .6: print('OUR ENDING IS MISSING: run gen/h2h/sign.py first'); sys.exit(1)
