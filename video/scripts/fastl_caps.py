"""《声学大咖系列（五）：Hugo Fastl》（文：子鱼）· 风格 B（大字幕快剪）。
钩子：红色的火车听起来更响？中间放两遍一模一样的火车声，一次配红车、一次配绿车，让观众自己判断。"""
import synth
from scripts.dk import *

AID = FAS
PAGE, OUTPUT = 'caps.html', 'Fastl_B版'
VOICE, RATE = 'zh-CN-YunjianNeural', '+38%'
GAP, LEAD, TAIL = 0.1, 0.25, 1.0
VOICE_DB, CLIP_DB, MUSIC_DB, DUCK = -19.0, -21.0, -34.0, 0.6
CLIPS = {'f_red': dict(gen=train, pair='r1'), 'f_green': dict(gen=train, pair='r1')}
SOURCES = ['原文：《声学大咖系列（五）：Hugo Fastl》，文：子鱼',
           '资料：Zwicker & Fastl, Psychoacoustics: Facts and Models；慕尼黑工业大学；Fastl 等关于颜色与响度的研究',
           '火车声和火车图都是程序做的；两段火车声一模一样']
META = dict(hdr='<span>声学</span><i>·</i><span>大咖</span>', figs=FAS_FIG,
            chaps=[['开场', ['hook']], ['红车绿车', ['train']], ['这个人', ['cv', 'book']], ['研究', ['work']], ['结论', ['outro']]])
T = lambda n, t, e: [n, t, e]
NAME = '{Hugo Fastl|雨果·法斯特尔}'

SCENES = [
    dict(id='hook', type='bhook', data=dict(lines=[['红色的火车', 'a', 'l1'], ['听起来更响？', 'b', 'l2']],
                                            bubs=[['同一个声音', 'b1'], ['只换了颜色', 'b2']], go=['自己试试', 'go']), steps=[
        say("[[l1]]同一列火车的声音，车身刷成红色，[[l2]]听起来会不会*更响*？"),
        say("[[b1]]声音一模一样，[[b2]]只换颜色。[[go]]你自己试试。"),
    ]),
    dict(id='train', type='w', data=dict(widget='figs', tag=T('01', '红车，还是绿车', '🚆'), mode='one', items=[
        dict(src=FAS_FIG['red'], tag='红色的火车', cap='听这一列', cue='t1'), dict(src=FAS_FIG['green'], tag='绿色的火车', cap='再听这一列', cue='t2')]), steps=[
        say("[[t1]]先看红色的车，听："), clip('f_red'),
        say("[[t2]]再看绿色的，听："), clip('f_green'),
        say("哪列*更响*？"), wait(1.4),
        say(f"其实两段声音*一模一样*。可在实验里，人们普遍觉得红色的更响，响度评分高了一成多。做这个实验的，是德国心理声学家 {NAME}。"),
    ]),
    dict(id='cv', type='w', data=dict(widget='list', tag=T('02', '工程师，也是低音提琴手', '🎻'), items=[
        dict(t='1944 年', s='出生', cue='c1'), dict(t='慕尼黑工业大学', s='电气工程', cue='c2'),
        dict(t='慕尼黑音乐学院', s='主修低音提琴', cue='c3'), dict(t='1974 年', s='博士，之后在慕尼黑工业大学教书做研究', cue='c4')]), steps=[
        say("[[c1]]他 {1944 年|一九四四年}出生，[[c2]]在慕尼黑工业大学学电气工程，[[c3]]同时还在慕尼黑音乐学院学*低音提琴*，[[c4]]{1974 年|一九七四年}拿到博士，一辈子在慕尼黑工业大学研究声音和人的感觉。"),
    ]),
    dict(id='book', type='w', data=dict(widget='figs', tag=T('03', '一本书', '📙'), mode='one', items=[
        dict(src=FAS_FIG['book'], tag='Psychoacoustics', cap='和 Zwicker 合著的《心理声学》', cue='k1')]), steps=[
        say("[[k1]]他和老师茨维克合写的这本《心理声学》，是这个领域的权威。我硕士开始做声学课题，读的第一本书就是它。"),
        say("我们做 {432|四三二} 赫兹那一期时，讲人耳能分辨多小的音高差，引用的就是这本书。"),
    ]),
    dict(id='work', type='w', data=dict(widget='list', tag=T('04', '他研究什么', '🔬'), items=[
        dict(t='声音和感觉', s='响度、粗糙度、音调', cue='w1'), dict(t='眼睛也会影响耳朵', s='颜色、画面改变响度判断', cue='w2'),
        dict(t='汽车音质', s='电动车该发出什么声音', cue='w3'), dict(t='听力测试', s='设计测试用的背景噪声', cue='w4')]), steps=[
        say("[[w1]]他研究的，是声音和人的感觉之间的数量关系：多响、多粗糙、什么音调。[[w2]]刚才的红车绿车告诉我们，*眼睛*也会改变耳朵的判断。"),
        say("[[w3]]他还研究汽车的音质，比如电动车该发出什么声音，[[w4]]也给听力测试设计过背景噪声。"),
    ]),
    dict(id='outro', type='bout', data=dict(concl='耳朵听到的，不只是声音', big=['红车更响', '没区别'], sources=SOURCES), steps=[
        say("[[concl]]所以，你听到的，不只是声音。"),
        say("[[ask]]刚才那两列火车，你觉得哪列更响？评论区说说。"),
    ]),
]


def music(total, scenes):
    return synth.bgm_caps(total)[0]


def sfx(scenes):
    return [(s['start'] - 0.08, 'pop', -20) for s in scenes[1:]]


XHS = dict(
    aid=AID, cover_t=4.0,
    body='同一列火车的声音，车身刷成红色，听起来会不会更响？这期先让你自己试：两段一模一样的火车声，一次配红车，一次配绿车。\n\n然后讲讲做这个实验的心理声学家 Hugo Fastl：工程师，也是低音提琴手，和老师合写了心理声学的权威著作，还研究电动车该发出什么声音。火车声和图是程序做的。原文：子鱼。',
    tags='声学 科普 心理声学 颜色 错觉 科学家 德国 汽车 冷知识 涨知识',
)
