"""《声学大咖系列（三）：Leo Beranek》（文：子鱼）· 风格 B（大字幕快剪）。
钩子：一个做声学的，公司做出了互联网的前身；活到 102 岁。中间一道盲听题：同一段钢琴，哪个更适合音乐厅。
原文有几处查不实的说法（如 2025 年追授格莱美、“世界上第一个消声室”），片里不用。"""
import synth
from scripts.dk import *

AID = BER
PAGE, OUTPUT = 'caps.html', 'Beranek_B版'
VOICE, RATE = 'zh-CN-YunjianNeural', '+38%'
GAP, LEAD, TAIL = 0.1, 0.25, 1.0
VOICE_DB, CLIP_DB, MUSIC_DB, DUCK = -19.0, -21.0, -34.0, 0.6
CLIPS = {'b_hall': dict(gen=lambda: piano_in('boston'), pair='r1'), 'b_cath': dict(gen=lambda: piano_in('cathedral'), pair='r1')}
SOURCES = ['原文：《声学大咖系列（三）：Leo Beranek》，文：子鱼',
           '资料：Beranek 自传 Riding the Waves；纽约时报讣告；IEEE 工程技术史维基',
           '钢琴和房间是程序模拟的示意']
META = dict(hdr='<span>声学</span><i>·</i><span>大咖</span>', figs=BER_FIG,
            chaps=[['开场', ['hook']], ['农场少年', ['life']], ['互联网', ['net']], ['消声室', ['cage']], ['音乐厅', ['quiz', 'book']], ['结论', ['outro']]])
T = lambda n, t, e: [n, t, e]
NAME = '{Leo Beranek|利奥·白瑞纳克}'

SCENES = [
    dict(id='hook', type='bhook', data=dict(lines=[['一个做声学的', 'a', 'l1'], ['顺手造了互联网的前身', 'b', 'l2']],
                                            bubs=[['活到 102 岁', 'b1'], ['98 岁还在出书', 'b2'], ['音乐厅大师', 'b3']], go=['Leo Beranek', 'go']), steps=[
        say("[[l1]]一个做声学的，[[l2]]他的公司做出了*互联网*的前身。"),
        say(f"[[b1]]他活到一百零二岁，[[b2]]九十八岁还在出新版教材，[[b3]]还是音乐厅声学的大师。[[go]]他叫 {NAME}。"),
    ]),
    dict(id='life', type='w', data=dict(widget='list', tag=T('01', '农场少年', '🌾'), items=[
        dict(t='1914 年', s='生在美国爱荷华州的农场', cue='a1'), dict(t='大萧条', s='银行倒闭，打零工、卖丝袜凑学费', cue='a2'),
        dict(t='1940 年', s='哈佛大学博士', cue='a3'), dict(t='1948 年', s='和同事合伙创办 BBN，做声学咨询', cue='a4')]), steps=[
        say("[[a1]]他 {1914 年|一九一四年}生在爱荷华州的一个农场，[[a2]]赶上大萧条，银行倒闭，存款没了，就去地里干活、卖丝袜，凑学费。"),
        say("[[a3]]{1940 年|一九四零年}拿到哈佛博士，[[a4]]{1948 年|一九四八年}和同事合伙开了一家声学咨询公司，叫 BBN。"),
    ]),
    dict(id='net', type='w', data=dict(widget='list', tag=T('02', '做着做着，做出了互联网', '🌐'), items=[
        dict(t='从声学咨询起家', s='联合国大会厅、林肯中心……', cue='n1'), dict(t='人才越聚越多', s='声学、计算机、人工智能', cue='n2'),
        dict(t='接下美国国防部的项目', s='做出 ARPANET 的关键设备', cue='n3'), dict(t='ARPANET', s='今天互联网的前身', cue='n4')]), steps=[
        say("[[n1]]BBN 从声学咨询起家，联合国大会厅、林肯中心都找他们做过声学。[[n2]]他特别会挑人，公司里声学、计算机、人工智能的高手越聚越多。"),
        say("[[n3]]后来接下美国国防部的项目，做出了 ARPANET 的关键设备，[[n4]]那就是今天*互联网*的前身。"),
    ]),
    dict(id='cage', type='w', data=dict(widget='figs', tag=T('03', '一间消声室和一首“无声”的曲子', '🔇'), mode='one', items=[
        dict(src=BER_FIG['chamber'], tag='消声室', cap='墙上全是吸声的楔子', cue='m1')]), steps=[
        say("[[m1]]二战时，他在哈佛主持建了一间*消声室*。后来作曲家约翰·凯奇进去体验，说听到了一高一低两个声音，工程师告诉他：那是你的神经系统和血液在响。"),
        say("凯奇后来写出了那首著名的《4 分 33 秒》：整首曲子，一个音都不弹。"),
    ]),
    dict(id='quiz', type='ab', data=dict(tag=T('04', '盲听', '🎹'), title='哪个更适合开音乐会？', sub='同一段钢琴 · 程序模拟', blind=True,
                                         a=dict(clip='b_hall', label='音乐厅', kind='432'), b=dict(clip='b_cath', label='大教堂', kind='440'))),
    dict(id='book', type='w', data=dict(widget='figs', tag=T('05', '走遍音乐厅', '🎻'), mode='one', items=[
        dict(src=BER_FIG['book'], tag='Concert Halls and Opera Houses', cap='几十年里走访、测量世界各地上百座音乐厅和歌剧院', cue='k1')]), steps=[
        say("[[k1]]他花了几十年，走访、测量世界各地上百座音乐厅和歌剧院，写成这本书，告诉建筑师：什么样的厅，听音乐最舒服。"),
        say("他还给喷气式飞机定过噪声标准，给办公室、学校、工厂定过噪声限值；{2002 年|二零零二年}获得美国国家科学奖章。"),
    ]),
    dict(id='outro', type='bout', data=dict(concl='好奇心，能让人走一百零二年', big=['做声学更酷', '造互联网更酷'], sources=SOURCES), steps=[
        say("[[concl]]一个农场少年，从声音出发，走了一百零二年。"),
        say("[[ask]]你觉得是做声学酷，还是造互联网酷？评论区说说。"),
    ]),
]
S = {sc['id']: sc for sc in SCENES}
S['quiz']['steps'] = [
    say("他最出名的，是音乐厅。考考你：同一段钢琴，放进两个地方，先听 A："), clip('b_hall'),
    say("再听 B："), clip('b_cath'),
    say("哪个更适合*开音乐会*？"), wait(1.4),
    say("[[reveal]]是 A，音乐厅，余音两秒左右，饱满又清楚。B 是大教堂，余音六秒，音和音糊成了一片。"),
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
    aid=AID, cover_t=5.0,
    title='声学大咖（三）：Leo Beranek',   # 原标题超过 20 字，按原标题压短；封面仍是原标题
    body='一个做声学的，他的公司做出了互联网的前身。他活到 102 岁，98 岁还在出新版教材，还是音乐厅声学的大师：Leo Beranek。\n\n这期讲他从爱荷华农场少年到 BBN 创始人的一生，一间消声室怎么启发了《4分33秒》，中间一道盲听题：同一段钢琴，哪个更适合开音乐会。钢琴和房间是程序模拟的。原文：子鱼。',
    tags='声学 科普 音乐厅 互联网 科学家 人物传记 建筑声学 消声室 冷知识 涨知识',
)
