"""BOBOS's own two tracks as the music of the weekly video, its Short, the year review and the h2h races (1 Jan 2027: «موسيقى مخصوصة للاخبار وفيديوهاتنا»).
Never a synthesised bed again. bed(T, cuts, path, bpm, kind, ends): the track on the beat grid of the pictures, jumps back 8 bars on a bar line when the video is longer, a light air sweep on every cut, fade at the end."""
import os, subprocess, wave
import numpy as np
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../kora247-site/assets/sounds/'); SR = 44100
TR = {'news': ('music-news.mp3', 127.22, .541, -1), 'matchday': ('music-matchday.mp3', 126.22, .059, 0)}   # file, its bpm, first bar line (s, at 125 bpm), semitones


def track(kind, need, bpm):
    f, own, first, semi = TR[kind]; pf = 2 ** (semi / 12); tempo = bpm / own
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', S + f, '-af', f'aresample=48000,asetrate={round(48000 * pf)},aresample={SR},atempo={tempo / pf:.5f}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, '<f4').astype(float); x = x[int(first * 125 / bpm * SR):]; bar = 4 * 60 / bpm; k = int(.03 * SR); w = np.linspace(0, 1, k)
    n = int(len(x) / SR / bar) - 1; n -= n % 4 if n >= 8 else 0; loop = x[:int(n * bar * SR) + k]; body = len(loop) - k; out = np.zeros(int((need + n * bar) * SR) + k)
    for i in range(int(need / (n * bar)) + 1):
        s = loop.copy()
        if i: s[:k] *= w
        s[-k:] *= 1 - w; a = i * body; out[a:a + len(s)] += s[:len(out) - a]
    return out[:int(need * SR)]


def bed(T, cuts, path, bpm=125, kind='news', fade=.9):
    n = int(T * SR); o = track(kind, T, bpm)[:n]; o = np.pad(o, (0, n - len(o))); o *= .8 / abs(o).max(); rng = np.random.default_rng(3)
    x = np.arange(int(.34 * SR)) / SR; sw = np.convolve(rng.normal(0, 1, len(x)), np.ones(9) / 9, 'same') * (x / .34) ** 2
    for c in cuts:
        i = int((c - .3) * SR)
        if 0 <= i < n: e = min(n, i + len(sw)); o[i:e] += .12 * sw[:e - i]
    k = int(fade * SR); o[-k:] *= np.linspace(1, 0, k); o = np.tanh(o); o *= .8 / abs(o).max()
    w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype('<i2').tobytes()); w.close()
