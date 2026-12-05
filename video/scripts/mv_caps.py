"""《声学大咖系列（一）：Michael Vorländer》（文：子鱼、贰沐）· 风格 B（大字幕快剪）。

按本人喜欢的多普勒、432Hz 两条的路子：开头先给声音，讲人也落在“能听的东西”上（可听化），中间一道盲听题，
口吻是“我的导师”，有梗有态度，节奏快、两分钟出头。
"""
import synth
from scripts.mv import *

PAGE, OUTPUT = 'caps.html', 'Vorlaender_B版'
VOICE, RATE = 'zh-CN-YunjianNeural', '+38%'
GAP, LEAD, TAIL = 0.1, 0.25, 1.0
VOICE_DB, CLIP_DB, MUSIC_DB, DUCK = -19.0, -21.0, -34.0, 0.6
META = dict(hdr='<span>声学</span><i>·</i><span>大咖</span>', figs=FIG_URLS,
            chaps=[['开场', ['hook']], ['这个人', ['who', 'cv']], ['可听化', ['book', 'quiz', 'tour']], ['奖', ['prize']], ['结论', ['outro']]])
T = lambda n, t, e: [n, t, e]

SCENES = [
    dict(id='hook', type='bhook', data=dict(lines=[['声学界的', 'a', 'l1'], ['布拉德·皮特', 'b', 'l2']],
                                            bubs=[['三百多篇论文', 'b1'], ['美国声学学会主席', 'b2'], ['一众迷妹', 'b3']], go=['他是我的导师', 'go']), steps=[
        say("[[l1]]声学界的[[l2]]*布拉德·皮特*，能在房子盖好之前，先算出它的声音。听："),
        clip('mv_open'),
        say("同一句“你好呀”，换到大教堂里，就成了这样。[[b1]]三百多篇论文，[[b2]]美国声学学会主席，[[b3]]据说还有一众*迷妹*。[[go]]他是我的导师：{Michael Vorländer|迈克尔·福兰德}。"),
    ]),
    dict(id='who', type='w', data=dict(widget='quote', tag=T('01', '这个人什么样', '🎩'), items=[
        dict(cn='为人温和，风趣幽默。2017 年跟他去香港开会，我第一次见识了学术界的追星现场，当起了临时摄影师', who='子鱼', cue='q1'),
        dict(cn='文章里的实验描述和数据，一定要让同行可以重复！', who='贰沐：他改论文时说的话', cue='q2')]), steps=[
        say("[[q1]]他为人温和，风趣幽默。{2017 年|二零一七年}跟他去香港开会，我第一次见识了学术界的*追星现场*，当起了临时摄影师。后来找工作，也借了不少导师名声的光。"),
        say("[[q2]]可一做起学术，他又特别*较真*。我们的贰沐记得他改论文时的一句话：实验描述和数据，一定要让别人也能*重复*出来！"),
    ]),
    dict(id='cv', type='w', data=dict(widget='list', tag=T('02', '一路走来', '🧭'), items=[
        dict(t='多特蒙德、亚琛', s='学物理', cue='c1'), dict(t='1989 年', s='亚琛工业大学博士', cue='c2'),
        dict(t='1991–1996', s='德国联邦物理技术研究院，建筑声学实验室主任', cue='c3'),
        dict(t='1996 起', s='亚琛工业大学声学研究所所长', cue='c4'),
        dict(t='欧洲、国际、德国声学学会', s='都当过主席', cue='c5'), dict(t='2024–2027', s='美国声学学会主席', cue='c6')]), steps=[
        say("[[c1]]他在多特蒙德和亚琛学物理，[[c2]]{1989 年|一九八九年}拿到博士，[[c3]]又在德国联邦物理技术研究院管过建筑声学实验室。"),
        say("[[c4]]{1996 年|一九九六年}起，当了亚琛工业大学声学研究所的所长。[[c5]]欧洲声学协会、国际声学委员会、德国声学学会，主席当了一圈，[[c6]]现在轮到美国声学学会。"),
    ]),
    dict(id='book', type='w', data=dict(widget='figs', tag=T('03', '他最有名的一本书', '📕'), mode='one', items=[
        dict(src=FIG_URLS['book'], tag='Auralization · 2008', cap='《可听化》：这个领域的奠基之作', cue='k1')]), steps=[
        say("[[k1]]他最有名的，是 {2008 年|二零零八年}出版的这本 Auralization，*可听化*，被公认是这个领域的奠基之作。"),
        say("可听化是什么？一句话：房子*还没盖*，先用电脑算出它的声音，让你戴上耳机，提前“走进去”听。"),
    ]),
    dict(id='quiz', type='ab', data=dict(tag=T('04', '你先听听', '👂'), title='哪段在音乐厅里？', sub='同一句话 · 电脑算出来的', blind=True,
                                         a=dict(clip='mv_class', label='教室', kind='440'), b=dict(clip='mv_hall', label='音乐厅', kind='432'))),
    dict(id='tour', type='w', data=dict(widget='list', tag=T('05', '一句话，五个房间', '🏛️'), clip='mv_tour', parts=TOUR, items=[
        dict(t='消声室', s='一点回声都没有'), dict(t='卧室', s='混响 0.4 秒'), dict(t='教室', s='0.8 秒'),
        dict(t='音乐厅', s='1.9 秒'), dict(t='大教堂', s='6 秒')]), steps=[
        say("干脆一口气听完：同一句话，放进五个房间。"),
        clip('mv_tour'),
        say("房间越大、墙越硬，余音就拖得越长。设计师在开工之前，就能先用*耳朵*把关。这几段是按混响时间算的示意，不是真实测量。"),
    ]),
    dict(id='prize', type='w', data=dict(widget='list', tag=T('06', '奖拿到手软', '🏅'), items=[
        dict(t='2005', s='英国声学学会 RWB Stephens 奖章', cue='p1'), dict(t='2006', s='美国声学学会会士', cue='p2'),
        dict(t='2014', s='欧洲声学协会奖', cue='p3'), dict(t='2018', s='美国声学学会 Sabine 奖章', cue='p4'),
        dict(t='2021', s='英国声学学会瑞利奖章', cue='p5')]), steps=[
        say("[[p1]]奖也拿到手软。[[p2]]美国声学学会会士，[[p3]]欧洲声学协会奖，[[p4]]还有赛宾奖章，赛宾就是建筑声学之父；[[p5]]以及瑞利奖章，瑞利，就是解释了天空为什么是蓝色的那位。"),
    ]),
    dict(id='outro', type='bout', data=dict(concl='让还没盖好的房间，先响起来', big=['想听音乐厅', '想听自家客厅'], sources=SOURCES), steps=[
        say("[[concl]]可听化，就是让还没盖好的房间，*先响起来*。这是声学大咖系列的第一位。"),
        say("[[ask]]如果能提前听一个还没建好的地方，你最想听哪里？评论区说说。"),
    ]),
]
S = {sc['id']: sc for sc in SCENES}
S['quiz']['steps'] = [
    say("考考你。同一句话，一段在教室，一段在音乐厅，都是电脑算出来的。先听 A："), clip('mv_class'),
    say("再听 B："), clip('mv_hall'),
    say("哪段在*音乐厅*里？"), wait(1.4),
    say("[[reveal]]是 B，余音更长、更饱满。教室的混响短，说话才听得清。"),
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
    aid=AID, cover_t=7.0,
    title='声学大咖（一）：Vorländer',   # 原标题超过 20 字，按原标题压短；封面仍是原标题
    body='声学界也有布拉德·皮特：三百多篇论文，美国声学学会主席，据说还有一众迷妹。他是我的导师 Michael Vorländer。\n\n这期讲讲他是个什么样的人，一路怎么走来，以及他最有名的那本《Auralization》（可听化）：房子还没盖，先用电脑算出它的声音。中间有一道盲听题，同一句话放进五个房间听一遍。房间里的声音是程序算出来的示意。原文：子鱼、贰沐。',
    tags='声学 科普 建筑声学 可听化 音乐厅 混响 科学家 德国 留学 涨知识',
)
