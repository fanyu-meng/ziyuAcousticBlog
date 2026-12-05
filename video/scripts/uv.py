"""Material for《“恐怖谷理论”也会发生在声音上吗？》(zhihu-89396139, 文：子鱼，编译自 Trevor Cox 的博客).

The uncanny-valley curve from the article (the photos above it, of real people and film characters, cropped off; the
watermark painted out). The robot videos in the article are third-party footage and are not used. Sounds: one sentence
from another synthetic voice in three versions — resynthesised with the WORLD vocoder as an obvious robot (one flat
pitch, fully buzzy, ring-modulated), as an “almost human but off” voice (pitch snapped to semitones with a slow wobble,
formants nudged up), and as the plain synthetic voice.
"""
import numpy as np
from core import SR, fade, speak, decode
from scripts.notes_common import figure

AID = 'zhihu-89396139'
FIG_URLS = {'curve': figure(AID, 5, crop=(0, 190, 583, 569), paint=[(455, 525, 583, 560)], fill=(255, 255, 255))['url']}
TEXT = '你好，很高兴认识你，今天过得怎么样？'


def _src():
    x = decode(speak(TEXT, 'zh-CN-XiaoxiaoNeural', '+0%')['file'], None, None)[:, 0].astype(np.float64)
    return np.pad(x, (int(0.1 * SR), int(0.25 * SR)))


def _world(x):
    import pyworld as pw
    f0, t = pw.harvest(x, SR)
    return f0, t, pw.cheaptrick(x, f0, t, SR), pw.d4c(x, f0, t, SR)


def robot():
    import pyworld as pw
    x = _src(); f0, t, sp, ap = _world(x)
    v = f0 > 0
    f0 = np.where(v, 190.0, 0.0)
    y = pw.synthesize(f0, sp, np.where(v[:, None], 0.0, ap), SR)
    tt = np.arange(len(y)) / SR
    return 0.5 * y + 0.5 * y * np.sin(2 * np.pi * 32 * tt)


def almost():
    import pyworld as pw
    x = _src(); f0, t, sp, ap = _world(x)
    v = f0 > 0
    semis = np.round(12 * np.log2(np.where(v, f0, 1) / 440.0))
    wob = 0.6 * np.sin(2 * np.pi * 1.3 * t)
    f0 = np.where(v, 440.0 * 2 ** ((semis + wob) / 12), 0.0)
    bins = np.arange(sp.shape[1]); src = np.clip(bins / 1.07, 0, sp.shape[1] - 1)
    sp = np.array([np.exp(np.interp(src, bins, np.log(r + 1e-12))) for r in sp])
    return pw.synthesize(f0, sp, ap, SR)


LADDER = None


def ladder():
    """robot, almost, natural — one after another."""
    global LADDER
    parts, out, at = [], [], 0.0
    for y in (robot(), almost(), _src()):
        y = y / (np.sqrt(np.mean(y ** 2)) + 1e-9)
        parts.append(round(at, 2)); out += [y, np.zeros(int(0.5 * SR))]
        at += (len(y) + int(0.5 * SR)) / SR
    LADDER = parts
    y = np.concatenate(out[:-1]); y = y / np.abs(y).max() * 0.7
    return fade(np.stack([y, y], 1).astype('f4'), 0.01, 0.2)


_L = ladder()
CLIPS = {'u_ladder': dict(gen=lambda: _L, parts=LADDER)}
SOURCES = ['原文：《“恐怖谷理论”也会发生在声音上吗？》，文：子鱼，编译自 Trevor Cox 的博客',
           '参考：Mitchell 等 2011（脸和声音的“像人程度”不匹配）；Tinwell 等 2015（音画不同步）；森政弘 1970',
           '三段声音都是程序合成的，包括第三段']

say = lambda text, **o: ('say', text, o)
clip = lambda name, **o: ('clip', name, o)
wait = lambda d, **o: ('wait', d, o)
