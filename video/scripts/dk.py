"""Material for the 声学大咖 series (二)–(六): Kuttruff, Beranek, Blauert, Fastl, Julius O. Smith.

Figures are the articles' own (book covers, a concert hall with a dummy head, an old anechoic-chamber photo); two
simple train drawings are made here for the Fastl colour test. Sounds, all synthesised:
- Kuttruff: a hand clap in a classroom and in a concert hall (the room module of the 建筑声学 video);
- Beranek: a piano phrase in a concert hall (1.9 s) and in a cathedral (6 s);
- Blauert: noise bursts reaching the left or the right ear first (time and level difference), and a sound that
  travels from the left ear round to the right (for headphones);
- Fastl: one passing-train noise, played twice;
- Smith: Karplus–Strong plucked strings (the simplest digital waveguide): a burst of noise in a delay line that loses
  a little at each pass — a guitar-like, a harp-like and a bass-like string, and a short tune.
Rooms are typical values, not measurements of named halls.
"""
import os
import numpy as np
from scipy import signal
from PIL import Image, ImageDraw
from core import SR, fade, CACHE
from scripts.notes_common import figure
from scripts.arch import in_room, clap, phrase


def _st(y, fin=0.01, fout=0.3):
    y = y / (np.abs(y).max() + 1e-9) * 0.7
    return fade(np.stack([y, y], 1).astype('f4'), fin, fout)


# ---------------------------------------------------------------- Kuttruff
KUT = 'zhihu-25649483005'
KUT_FIG = {'hall': figure(KUT, 1)['url'], 'book': figure(KUT, 2)['url']}


def clap_in(key):
    return in_room(clap(), key, norm=False, tail=2.2)


# ---------------------------------------------------------------- Beranek
BER = 'zhihu-32111656517'
BER_FIG = {'chamber': figure(BER, 1)['url'], 'book': figure(BER, 2)['url'], 'hall': figure(BER, 4)['url']}


def piano_in(key):
    return in_room(phrase(), key, tail=2.5)


# ---------------------------------------------------------------- Blauert
BLA = 'zhihu-1893542230658109853'
BLA_FIG = {'book': figure(BLA, 1)['url'], 'langs': figure(BLA, 2)['url']}


def _bursts(d=3.6, rate=3.0, seed=2):
    rng = np.random.default_rng(seed)
    n = int(d * SR); y = np.zeros(n); m = int(0.1 * SR); w = np.hanning(m) ** 0.5
    sos = signal.butter(2, [200, 4000], 'bandpass', fs=SR, output='sos')
    for k in range(int(d * rate)):
        i = int((0.15 + k / rate) * SR)
        if i + m < n:
            y[i:i + m] += signal.sosfilt(sos, rng.standard_normal(m)) * w
    return y


def side(left):
    """Bursts from one side: the near ear 0.6 ms earlier and 8 dB louder."""
    y = _bursts(); dl = int(0.0006 * SR)
    near, far = y, 10 ** (-8 / 20) * np.concatenate([np.zeros(dl), y[:-dl]])
    L, R = (near, far) if left else (far, near)
    out = np.stack([L, R], 1)
    return fade((out / np.abs(out).max() * 0.7).astype('f4'), 0.01, 0.2)


def travel(d=6.0):
    """A sound that moves from the left ear, across, to the right ear (time and level differences glide)."""
    y = _bursts(d, rate=5.0, seed=5)
    n = len(y); t = np.arange(n) / n
    az = -np.pi / 2 + np.pi * t                                     # -90° (left) to +90° (right)
    itd = 0.00066 * np.sin(az)                                      # seconds, positive: right ear first
    gl = 10 ** (-6 * np.clip(np.sin(az), 0, 1) / 20); gr = 10 ** (-6 * np.clip(-np.sin(az), 0, 1) / 20)
    idx = np.arange(n)
    L = gl * np.interp(idx - np.clip(itd, 0, None) * SR, idx, y)
    R = gr * np.interp(idx + np.clip(itd, None, 0) * SR, idx, y)
    out = np.stack([L, R], 1)
    return fade((out / np.abs(out).max() * 0.7).astype('f4'), 0.05, 0.4)


# ---------------------------------------------------------------- Fastl
FAS = 'zhihu-1897842188085334244'


def _train_png(color, name):
    out = f'{CACHE}/train_{name}.png'
    if not os.path.exists(out):
        W, H = 1000, 420
        im = Image.new('RGB', (W, H), (236, 240, 245)); d = ImageDraw.Draw(im)
        d.rectangle((0, 330, W, 345), fill=(90, 90, 90)); d.rectangle((0, 352, W, 360), fill=(90, 90, 90))
        for x in range(0, W, 40):
            d.rectangle((x, 345, x + 18, 352), fill=(120, 100, 80))
        for k, x0 in enumerate((40, 360, 680)):                      # three cars, the first one with a nose
            d.rounded_rectangle((x0, 150, x0 + 300, 320), 26, fill=color, outline=(30, 30, 30), width=5)
            for wx in range(x0 + 30, x0 + 280, 62):
                d.rounded_rectangle((wx, 185, wx + 42, 230), 8, fill=(210, 230, 245), outline=(30, 30, 30), width=3)
            for cx in (x0 + 60, x0 + 240):
                d.ellipse((cx - 22, 302, cx + 22, 346), fill=(40, 40, 40))
        d.polygon([(40, 150), (40, 320), (0, 320), (10, 220)], fill=color, outline=(30, 30, 30))
        im.save(out)
    return 'file://' + out


FAS_FIG = {'book': figure(FAS, 1)['url'], 'red': _train_png((214, 40, 46), 'red'), 'green': _train_png((40, 150, 70), 'green')}


def train(d=5.0):
    """A train going by: low rumble swelling and fading, wheel clatter on rail joints."""
    rng = np.random.default_rng(21)
    n = int(d * SR); t = np.arange(n) / SR
    env = np.exp(-((t - d / 2) / (d / 3.2)) ** 2)
    rumble = signal.sosfilt(signal.butter(3, 300, 'low', fs=SR, output='sos'), rng.standard_normal(n))
    hiss = signal.sosfilt(signal.butter(2, [800, 5000], 'bandpass', fs=SR, output='sos'), rng.standard_normal(n))
    y = (rumble / rumble.std() + 0.25 * hiss / hiss.std()) * env
    for s in np.arange(0.2, d - 0.1, 0.36):                            # clack-clack
        for dt in (0.0, 0.09):
            i = int((s + dt) * SR); m = min(int(0.05 * SR), n - i); tt = np.arange(m) / SR
            if m > 0:
                y[i:i + m] += 2.2 * env[i] * np.sin(2 * np.pi * 170 * tt) * np.exp(-tt / 0.012)
    return _st(y, 0.2, 0.5)


# ---------------------------------------------------------------- Julius O. Smith
JOS = 'wechat-2247486948-1'


def pluck(f, d=1.6, decay=0.996, bright=0.5, seed=0):
    """Karplus–Strong: a noise burst in a delay line, averaged and damped a little at every pass."""
    rng = np.random.default_rng(seed)
    N = max(2, int(round(SR / f)))
    buf = rng.uniform(-1, 1, N)
    buf = signal.lfilter([1 - bright], [1, -bright], buf)              # softer pick for lower `bright`
    out = np.zeros(int(d * SR))
    for i in range(len(out)):
        j = i % N
        out[i] = buf[j]
        buf[j] = decay * 0.5 * (buf[j] + buf[(j + 1) % N])
    return out


def _notes(seq, voice, d=None):
    end = d or max(a for _, a in seq) + 1.8
    y = np.zeros(int(end * SR))
    for k, (m, a) in enumerate(seq):
        p = voice(440 * 2 ** ((m - 69) / 12), seed=k); i = int(a * SR); y[i:i + len(p)] += p[:len(y) - i]
    return y


GUITAR = lambda f, seed=0: pluck(f, 1.8, 0.996, 0.5, seed)
HARP = lambda f, seed=0: pluck(f, 2.2, 0.998, 0.2, seed)
BASS = lambda f, seed=0: pluck(f / 2, 1.8, 0.994, 0.7, seed)
TUNE = [(52, 0.0), (59, 0.25), (64, 0.5), (67, 0.75), (71, 1.0), (67, 1.25), (64, 1.5), (59, 1.75),
        (52, 2.2), (60, 2.45), (64, 2.7), (69, 2.95), (72, 3.2)]


def tune():
    return _st(_notes(TUNE, GUITAR, 5.0), 0.005, 0.5)


VOICES = [0.0, 2.0, 4.4]


def three():
    """The same short phrase as a guitar-like, a harp-like and a bass-like string."""
    seq = [(60, 0.0), (64, 0.3), (67, 0.6), (72, 0.9)]
    parts = [_notes(seq, GUITAR, 2.0), _notes(seq, HARP, 2.4), _notes([(m - 12, a) for m, a in seq], BASS, 2.2)]
    return _st(np.concatenate(parts), 0.005, 0.4)


WG = [0.0, 0.6]


def burst_then_string():
    """First the bare noise burst, then the same burst let loose in the delay line."""
    rng = np.random.default_rng(3)
    N = int(SR / 196.0)
    b = np.zeros(int(0.6 * SR)); b[:N * 3] = rng.uniform(-1, 1, N * 3) * 0.6
    s = pluck(196.0, 2.0, 0.996, 0.5, 3)
    return _st(np.concatenate([b, s]), 0.002, 0.4)


say = lambda text, **o: ('say', text, o)
clip = lambda name, **o: ('clip', name, o)
wait = lambda d, **o: ('wait', d, o)
