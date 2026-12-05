"""《耳虫（耳朵里的虫子？）：洗脑神曲的那些事儿》（文：贰沐）· 风格 B（大字幕快剪）。
新路子：一上来让你“读着读着就唱出来”，中间一道盲听题、一个白熊小实验、一段没弹完的音阶，评论区留“你脑子里在循环哪首”。"""
import synth
from scripts.earworm import *

PAGE, OUTPUT = 'caps.html', '耳虫_B版'
VOICE, RATE = 'zh-CN-YunjianNeural', '+38%'
GAP, LEAD, TAIL = 0.1, 0.25, 1.0
VOICE_DB, CLIP_DB, MUSIC_DB, DUCK = -19.0, -21.0, -34.0, 0.6
META = dict(hdr='<span>耳虫</span><i>·</i><span>洗脑神曲</span>', figs=FIG_URLS,
            chaps=[['开场', ['hook']], ['是什么', ['what']], ['为什么洗脑', ['why', 'quiz']], ['怎么赶走', ['bear', 'finish']], ['结论', ['outro']]])
T = lambda n, t, e: [n, t, e]

SCENES = [
    dict(id='hook', type='bhook', data=dict(lines=[['两只老虎', 'a', 'l1'], ['两只老虎', 'b', 'l2']],
                                            bubs=[['跑得快', 'b1'], ['跑得快', 'b2'], ['唱出来了吧？', 'b3']], go=['这就是“耳虫”', 'go']), steps=[
        say("[[l1]]两只老虎，[[l2]]两只老虎，[[b1]]跑得快，[[b2]]跑得快。"),
        say("[[b3]]读到这儿，你是不是已经在心里*唱*起来了？想好好念，反而有点费劲。是这个调吧："),
        clip('e_tigers'),
        say("[[go]]这就是*耳虫*。"),
    ]),
    dict(id='what', type='w', data=dict(widget='figs', tag=T('01', '耳虫是什么', '🐛'), mode='one', items=[
        dict(src=FIG_URLS['worm'], tag='Earworm', cap='脑子里不由自主、一遍遍重复的音乐片段', cue='w1')]), steps=[
        say("[[w1]]耳虫，英文 earworm，来自德语 Ohrwurm，指的是脑子里不由自主、一遍遍重复的一小段音乐，一般十五到二十秒。"),
        say("它还有个名字特别贴切：*单曲循环综合征*。而且往往只会那几句，前面是什么、后面怎么唱，都不知道。"),
    ]),
    dict(id='why', type='w', data=dict(widget='list', tag=T('02', '神曲为什么洗脑', '🧠'), items=[
        dict(t='节奏欢快', s='容易跟着动', cue='y1'), dict(t='旋律走向简单', s='上去、下来，好记', cue='y2'),
        dict(t='几个特别的音程', s='简单里带点不一样', cue='y3'), dict(t='听得多', s='听六遍比听两遍更容易洗脑', cue='y4')]), steps=[
        say("[[y1]]伦敦一个研究团队，分析了将近两百首“洗脑神曲”，找出三个关键：节奏欢快，[[y2]]旋律走向简单，[[y3]]再加上几个特别的音程，好记，又有点与众不同。"),
        say("[[y4]]还有一条：*听得越多*，越容易洗脑。听六遍，比听两遍更容易卡住。短视频一遍遍循环播放，难怪神曲一批一批地冒出来。"),
    ]),
    dict(id='quiz', type='ab', data=dict(tag=T('03', '盲听', '🎹'), title='哪段更容易卡在脑子里？', sub='两段旋律都是现写的 · 程序弹奏', blind=True,
                                         a=dict(clip='e_sticky', label='洗脑配方', kind='432'), b=dict(clip='e_plain', label='慢、不重复', kind='440'))),
    dict(id='bear', type='w', data=dict(widget='figs', tag=T('04', '先做个小实验', '🐻'), mode='one', items=[
        dict(src=FIG_URLS['bear'], tag='白熊效应', cap='越不让想，越会去想', cue='b1')]), steps=[
        say("[[b1]]那怎么把它赶走？先做个小实验：接下来三秒，*不要*去想一只白熊。"), wait(2.2),
        say("是不是满脑子都是白熊？这就是*白熊效应*：越不让想，越会去想。"),
        say("心理学家的办法是：别跟它较劲，去想、去做别的事。对付耳虫也一样，换一首歌。不过小心，新虫子赶走了旧虫子。"),
    ]),
    dict(id='finish', type='w', data=dict(widget='list', tag=T('05', '最好的办法：唱完它', '🎼'), items=[
        dict(t='do re mi fa sol la si……', s='停在这儿', cue='f1'), dict(t='补上最后一个 do', s='舒服了', cue='f2')]), steps=[
        say("[[f1]]另一个办法，是把整首歌*唱完*。耳虫老在循环，一个原因是我们不知道结尾在哪。传说有人故意在莫扎特楼下弹不完整的音阶，听："),
        clip('e_scale'), say("是不是特别想补上最后一个音？"), wait(1.0),
        clip('e_do'), say("[[f2]]据说莫扎特会冲下楼，把它弹完。所以，被哪首歌缠上了，干脆把它完整学会，一口气唱到结尾。"),
    ]),
    dict(id='outro', type='bout', data=dict(concl='想甩掉耳虫？把它唱完', big=['唱完就好了', '越唱越上头'], sources=SOURCES), steps=[
        say("[[concl]]耳虫到底怎么来的，科学家还没完全弄清楚。但想甩掉它，可以试试：把它唱完。"),
        say("[[ask]]最近哪首歌，在你脑子里单曲循环？评论区说说。"),
    ]),
]
S = {sc['id']: sc for sc in SCENES}
S['quiz']['steps'] = [
    say("考考你。两段我现写的旋律，先听 A："), clip('e_sticky'),
    say("再听 B："), clip('e_plain'),
    say("哪段更容易*卡在你脑子里*？"), wait(1.4),
    say("[[reveal]]多半是 A。它就是按洗脑配方写的：节奏快，旋律简单，还一遍遍重复，中间再来一个意外的大跳。"),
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
    aid=AID, cover_t=6.0,
    title='耳虫（耳朵里的虫子？）：洗脑神曲那些事儿',   # 原标题超过 20 字，按原标题压短；封面仍是原标题
    body='两只老虎，两只老虎，跑得快，跑得快。读到这儿，你是不是已经唱出来了？这就是“耳虫”。\n\n这期讲耳虫是什么、神曲为什么洗脑（研究找出的三个配方），一道盲听题考你哪段旋律更容易卡在脑子里，一个“不要想白熊”的小实验，以及甩掉耳虫最好的办法。片中旋律都是程序弹的。原文：贰沐。',
    tags='声学 科普 耳虫 洗脑神曲 心理学 音乐 单曲循环 冷知识 白熊效应 涨知识',
)
