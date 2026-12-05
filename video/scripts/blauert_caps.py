"""《声学大咖系列（四）：Jens Blauert》（文：子鱼）· 风格 B（大字幕快剪）。
钩子：戴上耳机，声音从左耳绕到右耳。中间一道盲听题：哪段从左边来。"""
import synth
from scripts.dk import *

AID = BLA
PAGE, OUTPUT = 'caps.html', 'Blauert_B版'
VOICE, RATE = 'zh-CN-YunjianNeural', '+38%'
GAP, LEAD, TAIL = 0.1, 0.25, 1.0
VOICE_DB, CLIP_DB, MUSIC_DB, DUCK = -19.0, -21.0, -34.0, 0.6
CLIPS = {'l_travel': dict(gen=travel), 'l_left': dict(gen=lambda: side(True), pair='r1'), 'l_right': dict(gen=lambda: side(False), pair='r1')}
SOURCES = ['原文：《声学大咖系列（四）：Jens Blauert》，文：子鱼',
           '资料：Blauert, Spatial Hearing（1983）；波鸿鲁尔大学；美国声学学会',
           '方向声音是程序模拟的，需要戴耳机']
META = dict(hdr='<span>声学</span><i>·</i><span>大咖</span>', figs=BLA_FIG,
            chaps=[['开场', ['hook']], ['这个人', ['cv']], ['空间听觉', ['book', 'quiz']], ['双耳技术', ['bin']], ['结论', ['outro']]])
T = lambda n, t, e: [n, t, e]
NAME = '{Jens Blauert|延斯·布劳尔特}'

SCENES = [
    dict(id='hook', type='bhook', data=dict(lines=[['戴上耳机', 'a', 'l1'], ['声音绕着你走', 'b', 'l2']],
                                            bubs=[['从左耳', 'b1'], ['到右耳', 'b2'], ['你怎么知道它在哪？', 'b3']], go=['空间听觉', 'go']), steps=[
        say("[[l1]]戴上耳机，[[l2]]听这个声音走一圈："),
        clip('l_travel'),
        say(f"[[b1]]从左耳，[[b2]]到右耳。[[b3]]你闭着眼也知道它在哪。是怎么知道的？[[go]]把这件事研究了一辈子的人，叫 {NAME}。"),
    ]),
    dict(id='cv', type='w', data=dict(widget='list', tag=T('01', '这个人', '🎓'), items=[
        dict(t='1938 年', s='生于德国汉堡', cue='c1'), dict(t='1969 年', s='亚琛工业大学博士，学通信工程', cue='c2'),
        dict(t='1974 年起', s='在波鸿鲁尔大学创办通信声学研究所', cue='c3'), dict(t='著作', s='一百五十多篇论文，好几本书', cue='c4')]), steps=[
        say("[[c1]]他 {1938 年|一九三八年}生在汉堡，[[c2]]在亚琛工业大学学通信工程，{1969 年|一九六九年}拿到博士。[[c3]]后来在波鸿鲁尔大学创办了通信声学研究所，[[c4]]一百五十多篇论文，好几本书。"),
    ]),
    dict(id='book', type='w', data=dict(widget='figs', tag=T('02', '一本书', '📘'), mode='one', items=[
        dict(src=BLA_FIG['book'], tag='Spatial Hearing', cap='《空间听觉：人类声音定位的心理物理学》', cue='k1'),
        dict(src=BLA_FIG['langs'], tag='德、俄、日、中……', cap='翻译成了好几种语言', cue='k2')]), steps=[
        say("[[k1]]他最有名的，是这本 Spatial Hearing，*空间听觉*，讲人是怎么靠两只耳朵，听出声音从哪来。几十年来，一直是这个领域的标准参考书。"),
        say("[[k2]]德文、俄文、日文、中文，都有译本。"),
    ]),
    dict(id='quiz', type='ab', data=dict(tag=T('03', '盲听 · 戴耳机', '🎧'), title='哪段从左边来？', sub='程序模拟 · 两段都只有一点点差别', blind=True,
                                         a=dict(clip='l_left', label='左边', kind='432'), b=dict(clip='l_right', label='右边', kind='440'))),
    dict(id='bin', type='w', data=dict(widget='list', tag=T('04', '双耳技术', '👂'), items=[
        dict(t='人工头录音', s='在一个假人的两只耳朵里放麦克风', cue='d1'), dict(t='戴耳机回放', s='像身临其境', cue='d2'),
        dict(t='用在哪', s='音乐、游戏、虚拟现实、助听器', cue='d3')]), steps=[
        say("[[d1]]他还推动了*双耳技术*：在一个假人的两只耳朵里放上麦克风录音，[[d2]]戴耳机回放，就像你自己站在那儿。[[d3]]今天的游戏、虚拟现实、助听器里，都有这套东西的影子。"),
    ]),
    dict(id='outro', type='bout', data=dict(concl='两只耳朵，就能听出一个立体的世界', big=['左右分得清', '前后分不清'], sources=SOURCES), steps=[
        say("[[concl]]两只耳朵，就能听出一个立体的世界。"),
        say("[[ask]]你戴耳机的时候，有没有觉得声音在脑袋里？评论区说说。"),
    ]),
]
S = {sc['id']: sc for sc in SCENES}
S['quiz']['steps'] = [
    say("考考你。两段沙沙声，先听 A："), clip('l_left'),
    say("再听 B："), clip('l_right'),
    say("哪段从*左边*来？"), wait(1.4),
    say("[[reveal]]是 A。离声音近的那只耳朵，早听到 0.6 毫秒，也更响一点，大脑一算就知道方向。他的书，把这些规律讲得清清楚楚。"),
]


def music(total, scenes):
    return synth.bgm_caps(total)[0]


def sfx(scenes):
    ev = [(s['start'] - 0.08, 'pop', -20) for s in scenes[1:]]
    for s in scenes:
        if 'reveal' in s['cues']:
            ev.append((s['cues']['reveal'], 'ding', -16))
    return ev


XHS = dict(
    aid=AID, cover_t=10.0,
    title='声学大咖（四）：Jens Blauert',   # 原标题超过 20 字，按原标题压短；封面仍是原标题
    body='戴上耳机，听一个声音从左耳走到右耳。你闭着眼也知道它在哪，是怎么知道的？把这件事研究了一辈子的人，叫 Jens Blauert。\n\n这期讲讲他和他那本《空间听觉》，一道戴耳机的盲听题：哪段从左边来，以及今天游戏、VR 和助听器里都用到的双耳技术。方向声音是程序模拟的，一定要戴耳机。原文：子鱼。',
    tags='声学 科普 空间音频 双耳 耳机 心理声学 科学家 德国 VR 涨知识',
)
