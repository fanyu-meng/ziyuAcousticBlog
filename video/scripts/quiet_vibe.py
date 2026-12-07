"""《世界上最安静的房间：你能在这里待满一分钟吗？》（文：贰沐）· 风格 A（Vibe 知识风）。
2026-12-07 本人说更喜欢 A 版，由 B 版（quiet_caps）改做：同样的盲听题和“进去待一会儿”，换成多普勒那条的深色知识风。"""
import synth
from scripts.quiet import *

PAGE, OUTPUT = 'vibe.html', '最安静的房间_A版'
VOICE, RATE = 'zh-CN-YunjianNeural', '+38%'
GAP, LEAD, TAIL = 0.12, 0.3, 1.2
VOICE_DB, CLIP_DB, MUSIC_DB, DUCK = -19.0, -21.0, -34.0, 0.55
W = lambda widget, head, **d: dict(widget=widget, head=head, **d)

SCENES = [
    dict(id='hook', type='full', data=dict(widget='hook', no='00', chap='最安静的房间', img=FIG_URLS['room'], ratio='16/9',
                                           title='世界上<br><em>最安静的房间</em>', chips=[('−20 分贝', 'b1'), ('吉尼斯认证', 'b2'), ('你能待满一分钟吗？', 'b3'), ('戴上耳机', 'go')]), steps=[
        say("世界上*最安静的房间*，在微软总部。[[b1]]里面的本底噪声只有{−20 分贝|负二十分贝}，[[b2]]吉尼斯世界纪录认证。"),
        say("[[b3]]你能在里面待满一分钟吗？[[go]]戴上耳机，我们一起进去。"),
    ]),
    dict(id='room', type='w', data=W('figs', ['01', '它长这样', 'ANECHOIC ROOM'], mode='one', items=[
        dict(src=FIG_URLS['room'], tag='消声室', cap='六面都是吸音棉，人走在中间的钢丝网上', cue='p1',
             marks=[dict(x=14, y=30, text='楔形吸音棉', cue='m1'), dict(x=48, y=84, text='钢丝网', cue='m2')])]), steps=[
        say("[[p1]]它学名叫*消声室*。[[m1]]六面墙全是楔形的吸音棉，能吸掉九成九以上的声音，几乎没有回声；[[m2]]人走在中间的钢丝网上。整个房间还“浮”在减振装置上，楼里的震动也传不进来。"),
    ]),
    dict(id='ladder', type='w', data=W('list', ['02', '有多安静', 'HOW QUIET'], items=[
        dict(t='普通办公室', s='40 到 50 分贝', cue='d1'), dict(t='安静的图书馆', s='30 分贝', cue='d2'),
        dict(t='人耳刚能听见', s='0 分贝', cue='d3'), dict(t='这间房间', s='零下 20 分贝', cue='d4')]), steps=[
        say("[[d1]]有多安静？普通办公室，四五十分贝；[[d2]]安静的图书馆，三十分贝；[[d3]]人耳刚能听见的声音，定为零分贝。"),
        say("[[d4]]而这间房间，是*零下二十分贝*：比你能听见的最小声音，还要小。"),
    ]),
    dict(id='voice', type='w', data=W('ab', ['03', '在里面说话', 'NO ECHO'], title='哪段是在消声室里说的？', sub='同一句话 · 程序模拟',
                                      a=dict(clip='q_room', label='普通房间', kind='440'), b=dict(clip='q_dead', label='消声室', kind='432')), steps=[]),
    dict(id='inside', type='w', data=W('list', ['04', '进去待一会儿', 'INSIDE'], clip='q_inside', parts=INSIDE, items=[
        dict(t='心跳', s='咚、咚'), dict(t='耳边血液流动', s='嘶嘶的'), dict(t='关节', s='咔哒'),
        dict(t='吞口水', s='咕咚'), dict(t='肠胃', s='咕噜咕噜')]), steps=[
        say("好，现在进去。门一关，外面的声音全没了。闭上眼睛，听："),
        clip('q_inside'),
        say("声音并没有消失，只是*全都来自你自己*。有人会头晕、紧张，甚至有点慌：大脑平时靠背景声判断空间和方向，突然什么都没了，反而不适应。这一段是模拟的。"),
    ]),
    dict(id='use', type='w', data=W('list', ['05', '它是干嘛用的', 'WHAT FOR'], items=[
        dict(t='测设备有多吵', s='风扇、电机、电脑', cue='u1'), dict(t='测耳机、麦克风、音箱', s='听它们最安静时的表现', cue='u2'),
        dict(t='校准助听器、听力筛查仪', s='医疗设备', cue='u3'), dict(t='研究人在极静环境下的反应', s='心理和生理', cue='u4')]), steps=[
        say("[[u1]]听着像酷刑室，它其实是个工程实验室：测风扇、电机、电脑有多吵，[[u2]]测耳机、麦克风和音箱，[[u3]]校准助听器和听力筛查仪，[[u4]]也研究人在这么静的地方会有什么反应。"),
    ]),
    dict(id='outro', type='full', data=dict(widget='outro2', no='06', chap='结尾', concl='最安静的地方，<br><em>你听到的是你自己</em>',
                                            ask='你觉得你能在里面待多久？', sources=SOURCES), steps=[
        say("[[concl]]所以，最安静的地方，你听到的，是你自己。"),
        say("[[ask]]你觉得你能在里面待多久？评论区说说。"),
    ]),
]
S = {sc['id']: sc for sc in SCENES}
S['voice']['data']['blind'] = True
S['voice']['steps'] = [
    say("在里面说话，是什么感觉？同一句话，先听 A："), clip('q_room'),
    say("再听 B："), clip('q_dead'),
    say("哪段是在*消声室*里说的？"), wait(1.4),
    say("[[reveal]]是 B。没有一点回声，声音一出口就像被*吸走*了，干巴巴的，离你特别近。"),
]


def music(total, scenes):
    return synth.bgm_vibe(total)[0]


def sfx(scenes):
    ev = [(s['start'] - 0.1, 'whoosh', -24) for s in scenes[1:]]
    for s in scenes:
        if 'reveal' in s['cues']:
            ev.append((s['cues']['reveal'], 'ding', -16))
    return ev


XHS = dict(
    aid=AID, cover_t=3.0,
    title='世界上最安静的房间：你能待满一分钟吗？',   # 原标题超过 20 字，按原标题压短；封面仍是原标题
    body='世界上最安静的房间在微软总部，本底噪声只有 −20 分贝，比人耳能听见的最小声音还小。你能在里面待满一分钟吗？\n\n这期带你“进去”：它为什么这么静、在里面说话是什么感觉（盲听题）、门一关你会听见什么，以及它到底是干嘛用的。戴上耳机，评论区说说你能待多久。片中的声音是程序模拟的。原文：贰沐。',
    tags='声学 科普 消声室 安静 挑战 冷知识 微软 吉尼斯 耳机 涨知识',
)
