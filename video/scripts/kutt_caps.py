"""《声学大佬系列（二）：Heinrich Kuttruff》（文：子鱼）· 风格 B（大字幕快剪）。
开头是子鱼在圣诞派对上“有眼不识泰山”的故事，中间一道盲听题：拍一下手，听哪个房间更大。"""
import synth
from scripts.dk import *

AID = KUT
PAGE, OUTPUT = 'caps.html', 'Kuttruff_B版'
VOICE, RATE = 'zh-CN-YunjianNeural', '+38%'
GAP, LEAD, TAIL = 0.1, 0.25, 1.0
VOICE_DB, CLIP_DB, MUSIC_DB, DUCK = -19.0, -21.0, -34.0, 0.6
CLIPS = {'k_small': dict(gen=lambda: clap_in('classroom'), pair='r1', limit=0.5), 'k_big': dict(gen=lambda: clap_in('boston'), pair='r1', limit=0.5)}
SOURCES = ['原文：《声学大佬系列（二）：Heinrich Kuttruff》，文：子鱼',
           '资料：亚琛工业大学声学研究所纪念文章；欧洲声学协会悼词',
           '拍手声和房间是程序模拟的示意']
META = dict(hdr='<span>声学</span><i>·</i><span>大咖</span>', figs=KUT_FIG,
            chaps=[['开场', ['hook']], ['这个人', ['who', 'cv']], ['房间声学', ['book', 'quiz']], ['结论', ['outro']]])
T = lambda n, t, e: [n, t, e]
NAME = '{Heinrich Kuttruff|海因里希·库特鲁夫}'

SCENES = [
    dict(id='hook', type='bhook', data=dict(lines=[['“我叫库特鲁夫', 'a', 'l1'], ['你叫啥呀？”', 'b', 'l2']],
                                            bubs=[['我：这老头谁呀？', 'b1'], ['导师的导师', 'b2'], ['房间声学“圣经”的作者', 'b3']], go=['有眼不识泰山', 'go']), steps=[
        say(f"[[l1]]读博第一年，所里的圣诞派对，对面一位老头热情地自我介绍：我叫 {NAME}，[[l2]]你叫啥呀？"),
        say("[[b1]]我心想：这老头谁呀？也不出名啊。[[b2]]后来才知道，他是我导师的导师，[[b3]]房间声学“圣经”的作者。[[go]]真是有眼不识泰山。"),
    ]),
    dict(id='who', type='w', data=dict(widget='quote', tag=T('01', '这个老头', '👴'), items=[
        dict(cn='年近九十，每年圣诞派对都来，还隔三差五自己开车到所里的图书馆查资料，写他那本书的第六版', who='子鱼', cue='q1'),
        dict(cn='学术界只适合这样的人：把学术当成一辈子的爱好', who='子鱼', cue='q2')]), steps=[
        say("[[q1]]那时他已经年近九十，精神头十足。每年圣诞派对都来，还隔三差五*自己开车*到所里的图书馆查资料，写他那本书的第六版。"),
        say("[[q2]]我一直觉得，学术界只适合这样的人：把学术当成一辈子的*爱好*。"),
    ]),
    dict(id='cv', type='w', data=dict(widget='list', tag=T('02', '一生', '🧭'), items=[
        dict(t='1930 年', s='出生于德国', cue='c1'), dict(t='1956 年', s='亚琛工业大学物理学博士', cue='c2'),
        dict(t='1965–1995', s='领导亚琛工业大学声学研究所三十年', cue='c3'), dict(t='2024 年 9 月', s='在亚琛去世，94 岁', cue='c4')]), steps=[
        say("[[c1]]他 {1930 年|一九三零年}出生，[[c2]]{1956 年|一九五六年}在亚琛工业大学拿到物理学博士，[[c3]]之后领导亚琛工业大学声学研究所整整三十年，带出了一大批声学人。"),
        say("[[c4]]{2024 年|二零二四年}九月，他在亚琛去世，享年九十四岁。"),
    ]),
    dict(id='book', type='w', data=dict(widget='figs', tag=T('03', '房间声学的“圣经”', '📗'), mode='one', items=[
        dict(src=KUT_FIG['book'], tag='Room Acoustics', cap='1973 年第一版，如今第六版', cue='r1'),
        dict(src=KUT_FIG['hall'], tag='房间声学', cap='一个房间里，声音怎么反射、怎么衰减', cue='r2')]), steps=[
        say("[[r1]]他写的《Room Acoustics》，房间声学，{1973 年|一九七三年}第一版，一直改到第六版，被叫作这个领域的*圣经*，学声学的几乎人手一本。"),
        say("[[r2]]它讲的是：声音在一个房间里怎么反射、怎么衰减。他用*统计*的办法，把成千上万次反射，算成几个简单的数。"),
    ]),
    dict(id='quiz', type='ab', data=dict(tag=T('04', '拍一下手', '👏'), title='哪个房间更大？', sub='同一下拍手 · 程序模拟', blind=True,
                                         a=dict(clip='k_small', label='教室', kind='440'), b=dict(clip='k_big', label='音乐厅', kind='432'))),
    dict(id='outro', type='bout', data=dict(concl='把学术当成一辈子的爱好', big=['想读博了', '算了算了'], sources=SOURCES), steps=[
        say("[[concl]]九十岁还在改自己的书，这大概就是把学术当成一辈子的爱好。"),
        say("[[ask]]你身边有没有这样的扫地僧？评论区说说。"),
    ]),
]
S = {sc['id']: sc for sc in SCENES}
S['quiz']['steps'] = [
    say("考考你。同样拍一下手，换两个房间，先听 A："), clip('k_small'),
    say("再听 B："), clip('k_big'),
    say("哪个房间*更大*？"), wait(1.4),
    say("[[reveal]]是 B，余音拖得更长。混响时间，就是这本书里最核心的一个数：声音停了以后，要多久才降下去六十分贝。"),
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
    title='声学大佬（二）：Kuttruff',   # 原标题超过 20 字，按原标题压短；封面仍是原标题
    body='读博第一年，圣诞派对上一位老头跟我自我介绍，我心想：这谁呀？后来才知道，他是我导师的导师，房间声学“圣经”的作者 Heinrich Kuttruff。\n\n这期讲讲这位年近九十还自己开车去图书馆写书的老教授，他那本《Room Acoustics》讲了什么，中间一道盲听题：拍一下手，听哪个房间更大。拍手声是程序模拟的。原文：子鱼。',
    tags='声学 科普 建筑声学 混响 科学家 德国 留学 读博 学术 涨知识',
)
