"""《声学大咖系列（六）：Julius O. Smith》（文：子鱼）· 风格 B（大字幕快剪）。
钩子：几行代码弹出一把吉他（Karplus–Strong，最简单的数字波导）。原文关于 Shazam 的几处说法查不实，片里不用。"""
import synth
from scripts.dk import *

AID = JOS
PAGE, OUTPUT = 'caps.html', 'JuliusSmith_B版'
VOICE, RATE = 'zh-CN-YunjianNeural', '+38%'
GAP, LEAD, TAIL = 0.1, 0.25, 1.0
VOICE_DB, CLIP_DB, MUSIC_DB, DUCK = -19.0, -21.0, -34.0, 0.6
CLIPS = {'j_tune': dict(gen=tune, limit=0.35), 'j_bts': dict(gen=burst_then_string, parts=WG, limit=0.35), 'j_three': dict(gen=three, parts=VOICES, limit=0.35)}   # plucks are spiky
SOURCES = ['原文：《声学大咖系列（六）：Julius O. Smith》，文：子鱼',
           '资料：Smith, Physical Modeling Using Digital Waveguides（1992）；斯坦福大学 CCRMA；Karplus & Strong（1983）',
           '片中的琴声都是程序合成的']
META = dict(hdr='<span>声学</span><i>·</i><span>大咖</span>', figs={},
            chaps=[['开场', ['hook']], ['这个人', ['cv']], ['数字波导', ['wg', 'three']], ['影响', ['impact']], ['结论', ['outro']]])
T = lambda n, t, e: [n, t, e]
NAME = '{Julius O. Smith|朱利叶斯·史密斯}'

SCENES = [
    dict(id='hook', type='bhook', data=dict(lines=[['几行代码', 'a', 'l1'], ['弹一把吉他', 'b', 'l2']],
                                            bubs=[['没有录音', 'b1'], ['全是算出来的', 'b2']], go=['数字波导', 'go']), steps=[
        say("[[l1]]几行代码，[[l2]]能不能弹出一把吉他？听："),
        clip('j_tune'),
        say(f"[[b1]]这里面没有一点录音，[[b2]]每个音都是算出来的。[[go]]背后的方法叫*数字波导*，提出它的人，叫 {NAME}。"),
    ]),
    dict(id='cv', type='w', data=dict(widget='list', tag=T('01', '这个人', '🎓'), items=[
        dict(t='1953 年', s='出生于美国', cue='c1'), dict(t='1983 年', s='斯坦福电机博士，课题是给小提琴建模', cue='c2'),
        dict(t='1986–1991', s='乔布斯的 NeXT 电脑，音频软件首席工程师', cue='c3'),
        dict(t='之后', s='斯坦福计算机音乐与声学研究中心教授', cue='c4')]), steps=[
        say("[[c1]]他 {1953 年|一九五三年}出生，[[c2]]在斯坦福读电机博士，课题就是给*小提琴*建模。"),
        say("[[c3]]后来去了乔布斯创办的 NeXT 电脑公司，做音频软件的首席工程师，[[c4]]再回到斯坦福，在计算机音乐与声学研究中心当教授。"),
    ]),
    dict(id='wg', type='w', data=dict(widget='list', tag=T('02', '数字波导是什么', '〰️'), clip='j_bts', parts=WG, items=[
        dict(t='先拨一下', s='一小段随机的噪声'), dict(t='放进一条“延迟线”', s='来回反射，每次损耗一点，就成了琴弦')]), steps=[
        say("琴弦一拨，振动沿着弦来回跑。数字波导，就是把这个来回，变成计算机里的一条*延迟线*。听，先是一小段噪声，再把它放进延迟线："),
        clip('j_bts'),
        say("每来回一次，损耗一点、变柔一点，噪声就变成了琴弦的声音。运算量小得惊人。"),
    ]),
    dict(id='three', type='w', data=dict(widget='list', tag=T('03', '改几个数，换一件乐器', '🎛️'), clip='j_three', parts=VOICES, items=[
        dict(t='像吉他', s='中等长度，正常损耗'), dict(t='像竖琴', s='拨得柔一点，余音更长'), dict(t='像贝斯', s='弦更长，音更低')]), steps=[
        say("改几个数，就是另一件乐器："), clip('j_three'),
    ]),
    dict(id='impact', type='w', data=dict(widget='list', tag=T('04', '他的影响', '🌍'), items=[
        dict(t='1992 年', s='发表数字波导的物理建模论文', cue='i1'), dict(t='1994 年', s='雅马哈 VL1：第一款基于波导的商用合成器', cue='i2'),
        dict(t='公开的在线教材', s='全世界学数字信号处理的人都在看', cue='i3')]), steps=[
        say("[[i1]]{1992 年|一九九二年}，他发表了用数字波导做物理建模的论文，[[i2]]两年后，雅马哈推出了第一款基于波导的商用合成器 VL1，吹奏感比以前的合成器真实得多。"),
        say("[[i3]]他还把自己的几本教材公开放在网上，全世界学数字信号处理的人，都在看。"),
    ]),
    dict(id='outro', type='bout', data=dict(concl='把物理方程，变成能弹的乐器', big=['想学编程弹琴', '还是真琴好'], sources=SOURCES), steps=[
        say("[[concl]]把一根弦的物理方程，变成一件能弹的乐器，这就是他做的事。"),
        say("[[ask]]你听得出合成的琴声和真琴有什么不一样吗？评论区说说。"),
    ]),
]


def music(total, scenes):
    return synth.bgm_caps(total)[0]


def sfx(scenes):
    return [(s['start'] - 0.08, 'pop', -20) for s in scenes[1:]]


XHS = dict(
    aid=AID, cover_t=10.0,
    title='声学大咖（六）：Julius Smith',   # 原标题超过 20 字，按原标题压短；封面仍是原标题
    body='几行代码，能不能弹出一把吉他？这期开头那段琴声，没有一点录音，每个音都是算出来的。背后的方法叫“数字波导”，提出它的人是斯坦福的 Julius O. Smith。\n\n这期讲讲他：给小提琴建模的博士课题，在乔布斯的 NeXT 做音频，数字波导到底是怎么回事（一小段噪声怎么变成琴弦），以及它怎么走进了雅马哈的合成器。琴声都是程序合成的。原文：子鱼。',
    tags='声学 科普 合成器 编程 吉他 数字信号处理 斯坦福 科学家 音乐科技 涨知识',
)
