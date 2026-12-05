"""Material for《小孩是怎样学会说话的？》(zhihu-258608732, 文：贰沐).

Figures from the article (watermarks cropped, painted on flat backgrounds or inpainted on grey ones): the crying-baby
cartoon, the gorilla, the chimp-vs-human vocal tract, the pregnant mother with headphones, the newborn cry
spectrogram, the “mama” cartoon. The article's French and German sentences. The comedy-sketch video in the article is
not used. Synthesised here:
- a mother's sentence (another synthetic voice) as heard outside, and as a fetus would hear it through the belly and
  amniotic fluid: muffled (steep low-pass), with heartbeat and gut rumble;
- a piano phrase full-band, and squeezed into one octave (250–500 Hz) — about a tenth of an adult's hearing range;
- newborn-like cries (glottal pulses through infant formants): a German-like contour that peaks early and falls, and a
  French-like contour that rises and peaks late (after Mampe et al. 2009, which the article describes).
"""
import numpy as np
from scipy import signal
from core import SR, fade, speak, decode
from scripts.notes_common import figure, inpaint, sitefile, piano, midi

AID = 'zhihu-258608732'
FIG_URLS = {
    'cry': figure(AID, 1)['url'],
    'gorilla': figure(AID, 2, crop=(0, 0, 640, 315))['url'],
    'tract': inpaint(AID, 3, (600, 338, 767, 374), thr=-1)['url'],
    'belly': figure(AID, 5, paint=[(810, 950, 1010, 1000)])['url'],
    'spec': inpaint(AID, 8, (410, 333, 526, 360), thr=-1)['url'],
    'mama': figure(AID, 9, paint=[(400, 476, 512, 505)], fill=(255, 255, 255))['url'],
}
AU = lambda n: sitefile(f'../acoustics-media/{AID}/audio-{n}.mp3')


def _st(y, fin=0.05, fout=0.3):
    y = y / (np.abs(y).max() + 1e-9) * 0.7
    return fade(np.stack([y, y], 1).astype('f4'), fin, fout)


MOM = '宝宝，你听得到妈妈说话吗？妈妈好想快点见到你呀。'


def _mom():
    x = decode(speak(MOM, 'zh-CN-XiaoxiaoNeural', '-5%')['file'], None, None)[:, 0].astype(float)
    return np.pad(x, (int(0.15 * SR), int(0.3 * SR)))


def outside():
    return _st(_mom())


def womb():
    """Muffled through the belly and amniotic fluid, plus heartbeat (about 75 a minute) and gut rumble."""
    x = _mom()
    y = signal.sosfilt(signal.butter(4, 420, 'low', fs=SR, output='sos'), x) * 1.6
    n = len(y); t = np.arange(n) / SR
    beat = np.zeros(n)
    for s in np.arange(0.2, n / SR, 60 / 75):
        for dt, g in ((0.0, 1.0), (0.28, 0.6)):                      # lub, dub
            i = int((s + dt) * SR); m = min(int(0.12 * SR), n - i)
            if m > 0:
                tt = np.arange(m) / SR
                beat[i:i + m] += g * np.sin(2 * np.pi * 55 * tt) * np.exp(-tt / 0.03)
    rng = np.random.default_rng(3)
    rumble = signal.sosfilt(signal.butter(2, 180, 'low', fs=SR, output='sos'), rng.standard_normal(n))
    rumble *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.3 * t) ** 2
    mix = y / (np.abs(y).max() + 1e-9) + 0.55 * beat + 0.12 * rumble / (np.abs(rumble).max() + 1e-9)
    return _st(mix)


def tune():
    x = np.zeros(int(5.0 * SR))
    for n, at, v in ((72, 0.0, .7), (76, 0.5, .6), (79, 1.0, .65), (84, 1.5, .7), (79, 2.2, .55), (76, 2.8, .6), (72, 3.4, .65)):
        p = piano(midi(n), min(1.6, 5.0 - at), v, 0.45); i = int(at * SR); x[i:i + len(p)] += p[:len(x) - i]
    for n, at in ((48, 0.0), (55, 1.5), (53, 2.8)):
        p = piano(midi(n), 2.2, 0.7, 0.5); i = int(at * SR); x[i:i + len(p)] += 1.2 * p[:len(x) - i]
    return x


def band(one_octave):
    x = tune()
    if one_octave:
        x = signal.sosfilt(signal.butter(6, [250, 500], 'bandpass', fs=SR, output='sos'), x)
    return _st(x, 0.02, 0.4)


def cries(late):
    """Three newborn-like cries. late=False: the pitch peaks early and falls (German-like);
    late=True: it rises and peaks late (French-like)."""
    rng = np.random.default_rng(11 if late else 12)
    out = []
    for k in range(3):
        d = 0.95 + 0.1 * k
        n = int(d * SR); u = np.arange(n) / n
        peak = 0.75 if late else 0.22
        f0 = np.where(u < peak, 340 + 160 * np.clip(u / peak, 0, 1) ** 0.8, 500 - 170 * np.clip((u - peak) / (1 - peak), 0, 1) ** 1.2)
        f0 *= 1 + 0.02 * np.sin(2 * np.pi * 7 * u * d) + 0.008 * rng.standard_normal(n).cumsum() / np.sqrt(np.arange(1, n + 1))
        ph = np.cumsum(f0) / SR % 1.0
        g = np.where(ph < 0.55, np.sin(np.pi * ph / 0.55) ** 2, 0.0)
        src = np.diff(g, prepend=0.0) + 0.02 * rng.standard_normal(n)
        y = np.zeros(n)
        for f, bw, a in ((1050, 160, 1.0), (2000, 220, 0.6), (3300, 300, 0.3)):    # short infant vocal tract
            r = np.exp(-np.pi * bw / SR)
            y += a * signal.lfilter([1 - r], [1, -2 * r * np.cos(2 * np.pi * f / SR), r * r], src)
        env = np.sin(np.pi * np.clip(u * 1.05, 0, 1)) ** 0.6
        out += [y * env, np.zeros(int(0.32 * SR))]
    y = np.concatenate(out)
    return _st(y, 0.01, 0.2)


CLIPS = {
    'k_fr': dict(src=AU(1), ss=0.0, d=8.8, fin=0.02, fout=0.3, pair='lang'),
    'k_de': dict(src=AU(2), ss=0.0, d=5.2, fin=0.02, fout=0.3, pair='lang'),
    'k_out': dict(gen=outside, pair='womb'),
    'k_in': dict(gen=womb, pair='womb', limit=0.5),
    'k_full': dict(gen=lambda: band(False), pair='oct'),
    'k_oct': dict(gen=lambda: band(True), pair='oct'),
    'k_cde': dict(gen=lambda: cries(False), pair='cry'),
    'k_cfr': dict(gen=lambda: cries(True), pair='cry'),
}
SOURCES = ['原文：《小孩是怎样学会说话的？》，文：贰沐',
           '参考：Trevor Cox, Now You’re Talking；Mampe 等 2009，法国和德国新生儿哭声的旋律；López-Teijón 等 2015',
           '子宫里的声音、一个倍频程的音乐和两种宝宝哭声都是程序模拟的；法语、德语两句是原文录音']

say = lambda text, **o: ('say', text, o)
clip = lambda name, **o: ('clip', name, o)
wait = lambda d, **o: ('wait', d, o)
