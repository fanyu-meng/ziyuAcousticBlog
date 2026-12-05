"""Material for《世界上最安静的房间：你能在这里待满一分钟吗？》(wechat-2247486940-1, 文：贰沐).

The article's photo of the chamber (Microsoft). Sounds, all synthesised:
- one sentence (another synthetic voice) in an ordinary room and in an anechoic room (the room module of the 建筑声学
  video: same dry source, a statistical impulse response for each room);
- “inside”: what is left when every outside sound is gone — your own heartbeat, then the hiss of blood by the ear,
  a joint clicking, a swallow, the stomach — added one by one.
"""
import numpy as np
from scipy import signal
from core import SR, fade
from scripts.notes_common import figure
from scripts.arch import in_room, sentence

AID = 'wechat-2247486940-1'
FIG_URLS = {'room': figure(AID, 1)['url']}
TEXT = '你好，听得到我说话吗？'


def voice(key):
    return in_room(sentence(TEXT, voice='zh-CN-YunxiNeural'), key, tail=0.9)


INSIDE = [0.0, 4.0, 8.0, 11.0, 14.0]          # heartbeat, + blood hiss, + joint click, + swallow, + stomach


def inside(d=18.0):
    n = int(d * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(9)
    y = np.zeros(n)
    beat_env = np.zeros(n)
    for s in np.arange(0.3, d, 60 / 68):                       # heartbeat, about 68 a minute
        for dt, g in ((0.0, 1.0), (0.3, 0.65)):
            i = int((s + dt) * SR); m = min(int(0.16 * SR), n - i)
            if m <= 0:
                continue
            tt = np.arange(m) / SR
            thump = np.sin(2 * np.pi * 48 * tt) + 0.5 * np.sin(2 * np.pi * 96 * tt) + 0.25 * np.sin(2 * np.pi * 160 * tt)
            y[i:i + m] += g * thump * np.exp(-tt / 0.035)
            beat_env[i:i + m] += g * np.exp(-tt / 0.12)
    hiss = signal.sosfilt(signal.butter(2, [300, 2500], 'bandpass', fs=SR, output='sos'), rng.standard_normal(n))
    hiss *= (0.6 + 0.6 * np.convolve(beat_env, np.hanning(int(0.2 * SR)) / np.hanning(int(0.2 * SR)).sum(), 'same'))
    y += 0.05 * hiss * np.clip((t - INSIDE[1]) / 1.0, 0, 1)
    for at in (INSIDE[2] + 0.3, INSIDE[2] + 1.4):              # joint clicks
        i = int(at * SR); m = int(0.02 * SR); tt = np.arange(m) / SR
        y[i:i + m] += 0.5 * rng.standard_normal(m) * np.exp(-tt / 0.002)
    i = int((INSIDE[3] + 0.4) * SR); m = int(0.5 * SR); tt = np.arange(m) / SR     # swallow: a low gulp and a click
    y[i:i + m] += 0.6 * np.sin(2 * np.pi * (180 - 120 * tt) * tt) * np.exp(-tt / 0.12)
    y[i + int(0.25 * SR):i + int(0.27 * SR)] += 0.4 * rng.standard_normal(int(0.02 * SR))
    for s in np.arange(INSIDE[4] + 0.2, d - 0.6, 0.18):         # stomach gurgle: bubbly low tones
        if rng.random() < 0.7:
            i = int(s * SR); m = int(0.15 * SR); tt = np.arange(m) / SR
            f = rng.uniform(120, 320)
            y[i:i + m] += 0.25 * np.sin(2 * np.pi * f * tt * (1 + 2 * tt)) * np.exp(-tt / 0.05)
    y = y / np.abs(y).max() * 0.7
    return fade(np.stack([y, y], 1).astype('f4'), 0.3, 0.8)


CLIPS = {
    'q_room': dict(gen=lambda: voice('bedroom'), pair='r1'),
    'q_dead': dict(gen=lambda: voice('anechoic'), pair='r1'),
    'q_inside': dict(gen=inside, parts=INSIDE, limit=0.5),
}
SOURCES = ['原文：《世界上最安静的房间：你能在这里待满一分钟吗？》，文：贰沐',
           '图片：Microsoft · 资料：吉尼斯世界纪录（2015，微软 Building 87 消声室）',
           '片中的说话声和身体里的声音都是程序模拟的']

say = lambda text, **o: ('say', text, o)
clip = lambda name, **o: ('clip', name, o)
wait = lambda d, **o: ('wait', d, o)
