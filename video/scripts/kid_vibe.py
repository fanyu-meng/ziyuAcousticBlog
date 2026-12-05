"""《小孩是怎样学会说话的？》（文：贰沐）· 风格 A（Vibe 知识风）。

照多普勒那条的路子：开头一个人人有感的问题，后面“主要靠听”：妈妈的声音在肚子里听起来什么样、
刚能听见时只听得到多窄的一段、法国宝宝和德国宝宝哭得不一样（盲听题），口吻轻松，有梗。
"""
import synth
from scripts.kid import *

PAGE, OUTPUT = 'vibe.html', '小孩学说话_A版'
VOICE, RATE = 'zh-CN-YunjianNeural', '+38%'
GAP, LEAD, TAIL = 0.12, 0.3, 1.2
VOICE_DB, CLIP_DB, MUSIC_DB, DUCK = -19.0, -21.0, -34.0, 0.55
W = lambda widget, head, **d: dict(widget=widget, head=head, **d)

SCENES = [
    dict(id='hook', type='full', data=dict(widget='hook', tcue='t0', no='00', chap='小孩学说话', img=FIG_URLS['cry'], ratio='16/10',
                                           title='嫌宝宝哭得烦？<br><em>TA 在练说话</em>', chips=[('会哭的孩子有奶吃', 'c1'), ('这期主要靠听', 'ear')]), steps=[
        say("宝宝一哭就停不下来，吃了奶，换了尿布，还在哭。先别急着嫌烦。"),
        say("[[c1]]常言道，会哭的孩子有奶吃。其实哭，还在帮 {TA|他}*学说话*：哭得越多，你可能越早听到那一声“妈妈”。[[ear]]这期主要靠听。"),
    ]),
    dict(id='organ', type='w', data=W('figs', ['01', '先会听，后会说', 'HEAR FIRST'], mode='one', items=[
        dict(src=FIG_URLS['gorilla'], tag='有人叫我？', cap='新生儿的喉，位置跟大猩猩更接近', cue='g1'),
        dict(src=FIG_URLS['tract'], tag='左：猩猩 · 右：成人', cap='喉的位置越高，舌头越不好控制', cue='g2')]), steps=[
        say("[[g1]]要学会说，先得会听。刚出生的宝宝，耳朵比嗓子发育得早。{TA|他}的喉位置还很高，跟*大猩猩*更接近。"),
        say("[[g2]]喉越高，舌头越不好控制，想说也说不清。三个月起，喉慢慢往下移，四岁左右才长好。"),
    ]),
    dict(id='octave', type='w', data=W('ab', ['02', '在肚子里就开始听', 'IN THE WOMB'], title='刚能听见时，只剩这么一点', sub='成年人能听十个倍频程，胎儿大约一个 · 程序模拟',
                                       a=dict(clip='k_full', label='成年人', kind='432'), b=dict(clip='k_oct', label='胎儿', kind='440')), steps=[
        say("胎儿大约 {24 周|二十四周}开始感知声音，几周后能听到*一个倍频程*那么宽。成年人能听十个，{TA|他}只有十分之一。大概是这个差别，先听完整的："),
        clip('k_full'),
        say("再听只剩一个倍频程的："), clip('k_oct'),
    ]),
    dict(id='womb', type='w', data=W('ab', ['03', '妈妈的声音', 'MOM, MUFFLED'], title='宝宝在肚子里听到的妈妈', sub='程序模拟 · 戴耳机听更清楚',
                                     a=dict(clip='k_out', label='你听到的', kind='432'), b=dict(clip='k_in', label='宝宝听到的', kind='440')), steps=[
        say("{TA|他}最先听到的，大多和妈妈有关。同一句话，你听到的是这样："), clip('k_out'),
        say("隔着肚皮和羊水，宝宝听到的，是这样："), clip('k_in'),
        say("闷闷的，还混着心跳和肠胃的咕噜声，像在水里听岸上的人说话。给早产儿放这种“子宫声”，能让{TA|他}的心率*降下来*。"),
    ]),
    dict(id='taijiao', type='w', data=W('figs', ['04', '音乐胎教有用吗', 'PRENATAL MUSIC'], mode='one', items=[
        dict(src=FIG_URLS['belly'], tag='在肚子上戴耳机？', cap='至今没有明显证据表明有好处', cue='t1')]), steps=[
        say("[[t1]]那在肚子上戴副耳机，给宝宝放音乐呢？至今*没有明显证据*表明有好处。"),
        say("反倒要担心会不会伤到{TA|他}正在发育的听力。在弄清楚之前，最自然的方式也许最好。"),
    ]),
    dict(id='crying', type='w', data=W('figs', ['05', '哭，是第一堂发声课', 'CRYING'], mode='one', items=[
        dict(src=FIG_URLS['spec'], tag='新生儿的哭声', cap='上：声压 · 下：时频图，一条条平行的线是谐波', cue='s1')]), steps=[
        say("[[s1]]咿呀学语，都从*哭*开始。九千个新生儿的统计：头几周平均每天哭两个小时，到第十二周降到一个小时。"),
        say("每次哭，都是一次音高和响度的练习：宝宝控制不好声带，只能控制呼吸，气越急，哭声越高越响。"),
    ]),
    dict(id='lang', type='w', data=W('ab', ['06', '先听两种语言', 'FRENCH · GERMAN'], title='法语和德语的语调', sub='原文录音',
                                     a=dict(clip='k_fr', label='法语', kind='432'), b=dict(clip='k_de', label='德语', kind='440')), steps=[
        say("德国的一个团队，比较了法国和德国新生儿的哭声。先听两种语言，法语："), clip('k_fr'),
        say("德语："), clip('k_de'),
        say("法语一句话，往往一路升上去，到句尾才降；德语里，降调来得早，也来得多。"),
    ]),
    dict(id='cry', type='w', data=W('ab', ['07', '盲听：哪个是法国宝宝', 'WHO IS FRENCH'], title='哪段像法国宝宝的哭声？', sub='按研究描述程序模拟',
                                    a=dict(clip='k_cde', label='德国宝宝', kind='440'), b=dict(clip='k_cfr', label='法国宝宝', kind='432')), steps=[]),
    dict(id='mama', type='w', data=W('list', ['08', '第一个词', 'MAMA'], items=[
        dict(t='平常的哭声', s='250 到 450 赫兹', cue='m1'), dict(t='尖叫', s='能到 1000 到 2000 赫兹', cue='m2'),
        dict(t='“唧唧”的嘎吱声', s='不连续', cue='m3'), dict(t='一段哭里分出几小段，还带旋律', s='快会叫“妈妈”了', cue='m4')]), steps=[
        say("[[m1]]宝宝的哭声，一般在 {250|二百五十} 到 {450 赫兹|四百五十赫兹}，[[m2]]吵起来能到一两千赫兹，[[m3]]还夹着“唧唧”的嘎吱声。"),
        say("[[m4]]哪天{TA|他}哭得特别长，仔细听，分成了几小段，还带着旋律，说明{TA|他}会把声音*分块*了。第一个词就要来了，多半是“妈妈”。"),
    ]),
    dict(id='outro', type='full', data=dict(widget='outro2', no='09', chap='结尾', concl='先学会听，<em>再从哭开始练说</em>',
                                            ask='你家宝宝的第一个词是什么？', sources=SOURCES), steps=[
        say("[[concl]]所以，宝宝是先学会听，再从哭开始练说的。下次 {TA|他}哭的时候，多点耐心，{TA|他}在上课呢。"),
        say("[[ask]]你家宝宝的第一个词是什么？评论区说说。"),
    ]),
]
S = {sc['id']: sc for sc in SCENES}
S['cry']['data']['blind'] = True
S['cry']['steps'] = [
    say("还在肚子里，宝宝就在听妈妈说话的语调。那 {TA|他}们的哭声，会不会也带口音？听两段模拟的哭声，A："), clip('k_cde'),
    say("B："), clip('k_cfr'),
    say("哪段像*法国宝宝*？"), wait(1.4),
    say("[[reveal]]是 B。研究发现，法国新生儿的哭声，到达最高音的时间*更晚*，就像法语的语调；德国宝宝的哭声，一上来就到顶，然后往下走。宝宝还没出生，就已经在学*妈妈的口音*了。"),
]


def music(total, scenes):
    return synth.bgm_vibe(total)[0]


def sfx(scenes):
    return [(s['start'] - 0.1, 'whoosh', -24) for s in scenes[1:]]


XHS = dict(
    aid=AID, cover_t=4.0,
    body='宝宝一哭就停不下来？先别嫌烦，TA 可能在练说话。\n\n这期主要靠听：宝宝在肚子里听到的妈妈是什么声音，刚能听见的时候只听得到多窄的一段，音乐胎教到底有没有用，以及法国宝宝和德国宝宝的哭声为什么不一样，一道盲听题考考你。子宫里的声音和两种哭声是程序模拟的，戴耳机听更清楚。原文：贰沐。',
    tags='声学 科普 育儿 宝宝 胎教 新生儿 语言发展 听力 冷知识 涨知识',
)
