"""《“恐怖谷理论”也会发生在声音上吗？》（文：子鱼）· 风格 B（大字幕快剪）。
新路子：开口就点破“你听到的我就是合成的”，中间同一句话从机器到像人三段，评论区留“哪段最诡异”。"""
import synth
from scripts.uv import *

PAGE, OUTPUT = 'caps.html', '声音恐怖谷_B版'
VOICE, RATE = 'zh-CN-YunjianNeural', '+38%'
GAP, LEAD, TAIL = 0.1, 0.25, 1.0
VOICE_DB, CLIP_DB, MUSIC_DB, DUCK = -19.0, -21.0, -34.0, 0.6
META = dict(hdr='<span>声音</span><i>·</i><span>恐怖谷</span>', figs=FIG_URLS,
            chaps=[['开场', ['hook']], ['恐怖谷', ['valley']], ['听三段', ['ladder']], ['研究', ['study', 'more']], ['答案', ['answer']], ['结论', ['outro']]])
T = lambda n, t, e: [n, t, e]

SCENES = [
    dict(id='hook', type='bhook', data=dict(lines=[['你现在听到的', 'a', 'l1'], ['是合成的声音', 'b', 'l2']],
                                            bubs=[['像人吗？', 'b1'], ['会发毛吗？', 'b2']], go=['声音有没有恐怖谷？', 'go']), steps=[
        say("[[l1]]你现在听到的这个声音，[[l2]]其实是*合成*的。[[b1]]像不像人？[[b2]]听久了，会不会有点发毛？"),
        say("[[go]]机器人有恐怖谷，声音有没有？"),
    ]),
    dict(id='valley', type='w', data=dict(widget='figs', tag=T('01', '什么是恐怖谷', '🤖'), mode='one', items=[
        dict(src=FIG_URLS['curve'], tag='恐怖谷', cap='横轴：有多像人 · 纵轴：好感度', cue='v1')]), steps=[
        say("[[v1]]{1970 年|一九七零年}，日本机器人专家森政弘提出：机器人越像人，我们越有好感；可像到一定程度，“像人又不是人”，好感会突然掉进谷底，像看到木偶、尸体、僵尸。"),
        say("等它像到跟真人分不出来，好感又回来了。中间那个坑，就叫*恐怖谷*。"),
    ]),
    dict(id='ladder', type='w', data=dict(widget='list', tag=T('02', '同一句话，三个版本', '🎧'), clip='u_ladder', parts=LADDER, items=[
        dict(t='一听就是机器', s='音高一条直线'), dict(t='有点像人，但不对劲', s='音高一格一格地跳'), dict(t='很像人', s='其实也是合成的')]), steps=[
        say("换成声音呢？同一句话，从机器到像人，听三段："),
        clip('u_ladder'),
        say("哪一段让你*最不舒服*？先记住你的答案。"),
    ]),
    dict(id='study', type='w', data=dict(widget='list', tag=T('03', '研究怎么说', '🔬'), items=[
        dict(t='脸很像人，声音却很假', s='或者反过来：会发毛', cue='s1'), dict(t='嘴型和声音对不上', s='也会发毛', cue='s2'),
        dict(t='单纯的声音呢？', s='……', cue='s3')]), steps=[
        say("研究发现，[[s1]]脸和声音的“像人程度”对不上，比如脸很真、声音很假，会让人发毛；[[s2]]嘴型和声音不同步，也会。"),
        say("[[s3]]可如果只有声音，没有脸呢？"),
    ]),
    dict(id='more', type='w', data=dict(widget='list', tag=T('04', '两个例子', '🎤'), items=[
        dict(t='会唱歌的机器人', s='2008 年，模仿人的发声器官', cue='m1'), dict(t='闭上眼睛听', s='只是聒噪，并不吓人', cue='m2'),
        dict(t='VR 里的声音', s='像在脑袋里、和画面对不上', cue='m3'), dict(t='感觉', s='只是不真实，并不恐怖', cue='m4')]), steps=[
        say("[[m1]]{2008 年|二零零八年}，日本做过一个会唱歌的机器人，模仿人的发声器官，用来帮听障的人练习发音。看着瘆人，[[m2]]可闭上眼睛听，只是聒噪，并不吓人。"),
        say("[[m3]]虚拟现实里，声音有时像在脑袋里，或者和看到的画面对不上，[[m4]]也只是觉得不真实，不会害怕。"),
    ]),
    dict(id='answer', type='w', data=dict(widget='quote', tag=T('05', '答案有点意外', '💡'), items=[
        dict(cn='一段语音如果不像人声，我们会直接把它归为合成的，不会误以为是人，更不会害怕', who='Trevor Cox 教授', cue='a1'),
        dict(cn='电话、对讲机、语音消息，早就让我们对各种“变了味”的人声见怪不怪', who='', cue='a2')]), steps=[
        say("[[a1]]英国声学教授 {Trevor Cox|特雷弗·考克斯}的看法是：一段语音不像人，我们会直接把它归为“合成的”，不会误以为是人，更不会害怕。"),
        say("[[a2]]电话、对讲机、语音消息，早就让我们对各种变了味的人声见怪不怪。所以，单纯的人声，恐怖谷*可能根本不存在*。要真有，好莱坞的音效师早拿来吓人了。"),
    ]),
    dict(id='outro', type='bout', data=dict(concl='声音的恐怖谷，可能不存在', big=['第二段最怪', '都不怪'], sources=SOURCES), steps=[
        say("[[concl]]所以，像我这样的合成声音，你可以放心听。"),
        say("[[ask]]刚才三段，你觉得哪段最诡异？评论区说说。"),
    ]),
]


def music(total, scenes):
    return synth.bgm_caps(total)[0]


def sfx(scenes):
    return [(s['start'] - 0.08, 'pop', -20) for s in scenes[1:]]


XHS = dict(
    aid=AID, cover_t=4.0,
    body='你现在听到的这个声音，其实是合成的。像不像人？听久了，会不会有点发毛？机器人有恐怖谷，声音有没有？\n\n这期讲什么是恐怖谷，同一句话从机器到像人听三段，研究怎么说，以及一个有点意外的答案。三段声音都是程序合成的。评论区说说你觉得哪段最诡异。原文：子鱼。',
    tags='声学 科普 恐怖谷 AI配音 合成语音 心理学 机器人 冷知识 声音 涨知识',
)
