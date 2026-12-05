"""Material for《耳虫（耳朵里的虫子？）：洗脑神曲的那些事儿》(zhihu-103490549, 文：贰沐).

Figures from the article (watermark strip cropped): the earworm cartoon, the brain-and-tap drawing, the white-bear
slide. Screenshots of TV shows, music videos and celebrities, and memes, are not used; no copyrighted songs are played.
Sounds, all on the synthetic piano:
- 《两只老虎》(the public-domain Frère Jacques tune);
- two made-up melodies for the quiz: one with the features Jakubowski et al. (2017) found in earworms — quick tempo,
  a simple up-and-down contour that repeats, one unexpected leap — and one slow, wandering, never repeating;
- an unfinished scale (do re mi fa sol la si …), then its last do.
"""
import numpy as np
from core import SR, fade
from scripts.notes_common import figure, piano, midi

AID = 'zhihu-103490549'
FIG_URLS = {
    'worm': figure(AID, 1, crop=(0, 0, 300, 212))['url'],
    'tap': figure(AID, 4)['url'],
    'bear': figure(AID, 6, crop=(0, 0, 638, 300))['url'],
}


def _play(notes, bass=(), d=None, vel=0.7):
    """notes: (midi, start s, length s)."""
    end = d or max(a + l for _, a, l in notes) + 1.0
    x = np.zeros(int(end * SR))
    for n, a, l in notes:
        p = piano(midi(n), min(l + 0.6, end - a), vel, 0.45); i = int(a * SR); x[i:i + len(p)] += p[:len(x) - i]
    for n, a, l in bass:
        p = piano(midi(n), min(l + 0.4, end - a), 0.55, 0.6); i = int(a * SR); x[i:i + len(p)] += 0.8 * p[:len(x) - i]
    x = x / (np.abs(x).max() + 1e-9) * 0.7
    return fade(np.stack([x, x], 1).astype('f4'), 0.01, 0.4)


def tigers():
    """两只老虎，两只老虎，跑得快，跑得快."""
    b = 0.33
    seq = [(60, 1), (62, 1), (64, 1), (60, 1)] * 2 + [(64, 1), (65, 1), (67, 2)] * 2
    notes, t = [], 0.0
    for n, k in seq:
        notes.append((n + 12, t, k * b)); t += k * b
    bass = [(48, i * 4 * b, 4 * b) for i in range(int(t / (4 * b)) + 1)]
    return _play(notes, bass, d=t + 0.8)


def sticky():
    """Quick, simple, repeating, with one surprising leap (up a sixth) each time round."""
    b = 0.2
    motif = [(67, 1), (67, 1), (69, 1), (67, 1), (64, 2), (60, 1), (69, 1), (67, 4)]
    notes, t = [], 0.0
    for _ in range(3):
        for n, k in motif:
            notes.append((n + 12, t, k * b)); t += k * b
    bass = [(48 if i % 2 == 0 else 43, i * 6 * b, 6 * b) for i in range(int(t / (6 * b)) + 1)]
    return _play(notes, bass, d=t + 0.6)


def plain():
    """Slow and wandering: no repeats, small random steps, uneven rhythm."""
    rng = np.random.default_rng(4)
    notes, t, n = [], 0.0, 72
    while t < 6.2:
        n = int(np.clip(n + rng.choice([-2, -1, 1, 2, 3, -3]), 64, 81))
        k = rng.choice([0.45, 0.6, 0.75, 0.9])
        notes.append((n, t, k)); t += k
    bass = [(48, 0, 3.0), (45, 3.0, 3.4)]
    return _play(notes, bass, d=t + 0.6)


def scale():
    """do re mi fa sol la si — and stop."""
    return _play([(60 + s, i * 0.42, 0.42) for i, s in enumerate([0, 2, 4, 5, 7, 9, 11])], d=3.6)


def last_do():
    return _play([(71, 0.0, 0.3), (72, 0.3, 1.2)], [(48, 0.3, 1.2)], d=2.2)


CLIPS = {
    'e_tigers': dict(gen=tigers),
    'e_sticky': dict(gen=sticky, pair='r1'),
    'e_plain': dict(gen=plain, pair='r1'),
    'e_scale': dict(gen=scale, pair='sc'),
    'e_do': dict(gen=last_do, pair='sc'),
}
SOURCES = ['原文：《耳虫（耳朵里的虫子？）：洗脑神曲的那些事儿》，文：贰沐',
           '参考：Jakubowski 等 2017, Dissecting an earworm；Byron & Fowles 2013',
           '片中旋律都是程序弹的：《两只老虎》是传统曲调，两段对比旋律是另写的']

say = lambda text, **o: ('say', text, o)
clip = lambda name, **o: ('clip', name, o)
wait = lambda d, **o: ('wait', d, o)
