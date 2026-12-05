"""Material for《声学大咖系列（一）：Michael Vorländer》(zhihu-17804559101, 文：子鱼、贰沐).

The article's book cover (《Auralization》, 2008). Sounds, made here with the room module from the 建筑声学 video:
one dry sentence (another synthetic voice, not the narrator's) put into five rooms by convolving it with a statistical
room impulse response for each room's reverberation time — a small, honest picture of what auralization does.
Rooms are typical values, not measurements of real buildings.
"""
import numpy as np
from core import SR, fade
from scripts.notes_common import figure
from scripts.arch import in_room, sentence, ROOMS

AID = 'zhihu-17804559101'
FIG_URLS = {'book': figure(AID, 2)['url']}
TEXT = '这句话，换个房间，听起来就不一样。'
ORDER = ['anechoic', 'bedroom', 'classroom', 'boston', 'cathedral']


def _dry():
    return sentence(TEXT, voice='zh-CN-XiaoxiaoNeural')


def one(key, text=TEXT, tail=None):
    return in_room(sentence(text, voice='zh-CN-XiaoxiaoNeural'), key, tail=tail)


def opener():
    """“你好呀” dry, then the same in the cathedral."""
    return np.concatenate([one('anechoic', '你好呀！'), np.zeros((int(0.35 * SR), 2), 'f4'), one('cathedral', '你好呀！', tail=3.2)])


def tour():
    """The sentence in five rooms, one after another (parts start where each room starts)."""
    x = _dry()
    parts, out, at = [], [], 0.0
    for k in ORDER:
        y = in_room(x, k, tail=min(ROOMS[k]['T'] * 0.6 + 0.3, 2.2))
        parts.append(round(at, 2)); out.append(y)
        gap = np.zeros((int(0.25 * SR), 2), 'f4'); out.append(gap)
        at += (len(y) + len(gap)) / SR
    return fade(np.concatenate(out[:-1]), 0.002, 0.3), parts


_TOUR, TOUR = None, None


def tour_audio():
    global _TOUR, TOUR
    if _TOUR is None:
        _TOUR, TOUR = tour()
    return _TOUR


tour_audio()
CLIPS = {
    'mv_open': dict(gen=opener),
    'mv_class': dict(gen=lambda: one('classroom'), pair='r1'),
    'mv_hall': dict(gen=lambda: one('boston'), pair='r1'),
    'mv_tour': dict(gen=tour_audio, parts=TOUR),
}
SOURCES = ['原文：《声学大咖系列（一）：Michael Vorländer》，文：子鱼、贰沐',
           '资料：亚琛工业大学声学研究所、欧洲声学协会、国际声学委员会、美国声学学会等官网；Vorländer, Auralization, Springer 2008',
           '房间里的声音是按混响时间算出来的示意，不是真实建筑的测量；人声是另一个合成声音']

say = lambda text, **o: ('say', text, o)
clip = lambda name, **o: ('clip', name, o)
wait = lambda d, **o: ('wait', d, o)
