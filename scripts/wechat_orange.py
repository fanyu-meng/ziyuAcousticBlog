"""公众号「暖橙卡片」版式（2026-12-16 本人从五个版式里选定）。

style(body, summary)  把只含 h2/p/ul/ol/table/figure 的正文 HTML 排成可直接放进公众号草稿的内联样式。
footer()              固定结尾：往期精选、公众号二维码、投稿说明、联系人微信。内容（含个人微信码）只放本机，不进公开仓库；
                      换机器时从任意一篇已发公众号文章的结尾取。
media(title, file)    音视频占位框。视频要在公众号编辑器里插入，插好后删掉占位框。
preview(title, html)  手机宽度的预览页，带「复制正文」按钮。

命令行：python3 scripts/wechat_orange.py 正文.html "标题" "一句话摘要" 预览.html
"""
import html as H, json, os, re, sys

FOOTER = os.environ.get('WECHAT_FOOTER') or os.path.expanduser('~/Documents/AIAgent_Playground/公众号/公众号自动发文章/公众号结尾.json')
C, BG, INK = '#d9651b', '#fdf3e7', '#3a332c'
FONT = "-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif"
P = f'margin:0 0 20px;font-size:16px;line-height:1.9;color:{INK};text-align:left;letter-spacing:0.3px;'
CARD = f'margin:0 0 12px;padding:12px 14px;background:{BG};border-radius:6px;font-size:15px;line-height:1.8;color:{INK};word-break:break-word;'
PILL = f'display:inline-block;background:{C};color:#fff;font-size:17px;font-weight:700;line-height:1.5;padding:6px 16px;border-radius:20px;'
TH = f'padding:8px 6px;font-size:13px;color:#fff;background:{C};border:1px solid {C};text-align:center;font-weight:700;'
TD = f'padding:8px 6px;font-size:13px;line-height:1.6;color:{INK};border:1px solid #e2e2e2;text-align:center;'


def pill(text):
    return f'<section style="margin:44px 0 18px;"><section style="{PILL}">{text}</section></section>'


def media(title, file):
    return (f'<section style="margin:0 0 24px;padding:14px 16px;border:1.5px dashed {C};border-radius:8px;background:{BG};text-align:center;">'
            f'<section style="font-size:15px;font-weight:700;color:{C};line-height:1.6;">▶ {title}</section>'
            f'<section style="font-size:12px;color:#999;line-height:1.6;margin-top:4px;">【在此处插入视频 {file}，然后删除本框】</section></section>')


def _items(m):
    ordered, out = m.group(1) == 'ol', []
    for n, li in enumerate(re.findall(r'<li[^>]*>(.*?)</li>', m.group(2), re.S), 1):
        mark = f'{n}' if ordered else '●'
        size = '15px;vertical-align:baseline' if ordered else '9px;vertical-align:middle'
        out.append(f'<section style="{CARD}"><span style="display:inline-block;min-width:22px;color:{C};font-weight:700;font-size:{size};">{mark}</span>{li}</section>')
    return '<section style="margin:0 0 20px;">' + ''.join(out) + '</section>'


def _table(m):
    n = [-1]

    def row(r):
        n[0] += 1
        bg = BG if n[0] % 2 == 0 and n[0] else '#ffffff'
        t = re.sub(r'<th[^>]*>', f'<th style="{TH}">', r.group(0))
        return re.sub(r'<td[^>]*>', f'<td style="{TD}background:{bg};">', t)
    t = re.sub(r'<tr[^>]*>.*?</tr>', row, m.group(0), flags=re.S)
    t = re.sub(r'<table[^>]*>', '<table style="border-collapse:collapse;width:100%;">', t)
    return f'<section style="margin:0 0 20px;overflow-x:auto;">{t}</section>'


def footer():
    d = json.load(open(FOOTER, encoding='utf-8'))
    im = d['图片']
    links = ''.join(f'<p style="margin:0 0 6px;font-size:14px;line-height:1.7;text-align:left;"><a href="{H.escape(u)}" style="color:#576b95;text-decoration:none;">{H.escape(t)}</a></p>' for t, u in d['往期精选'])
    line = f'margin:0;font-size:15px;line-height:1.8;color:{INK};'

    def qr(src, name):
        return (f'<section style="display:inline-block;vertical-align:top;width:50%;text-align:center;box-sizing:border-box;padding:0 6px;">'
                f'<img src="{src}" alt="{name}" style="width:60%;max-width:150px;display:inline-block;"><p style="margin:4px 0 0;font-size:14px;color:{INK};text-align:center;">{name}</p></section>')
    return (pill('往期精选') + f'<section style="padding:0 4px;">{links}</section>'
            f'<section style="margin:36px 0 24px;padding:14px 12px;background:{BG};border-left:6px solid {C};border-right:6px solid {C};">'
            f'<section style="display:inline-block;vertical-align:middle;width:38%;"><img src="{im["公众号二维码"]}" alt="公众号二维码" style="width:100%;display:block;"></section>'
            f'<section style="display:inline-block;vertical-align:middle;width:60%;padding-left:14px;box-sizing:border-box;">'
            f'<p style="{line}font-weight:700;">扫码关注我们</p><p style="{line}font-weight:700;">转载请联系作者</p><p style="{line}">知乎专栏/小红书：</p><p style="{line}">子鱼说声学</p></section></section>'
            f'<p style="{line}">欢迎投稿，只要你从事的领域和声学相关。</p><p style="{line}">中文世界的声学科普平台，期待你的参与。</p>'
            f'<p style="{line}margin-bottom:16px;">投稿请联系我们，添加微信请注明单位、从事的声学方向和姓名。</p>'
            f'<section style="margin:0 0 20px;font-size:0;">{qr(im["贰沐微信"], "贰沐")}{qr(im["子鱼微信"], "子鱼")}</section>'
            f'<p style="margin:0;text-align:right;font-size:15px;color:{INK};">点“在看”给我一朵小黄花<img src="{im["小黄花"]}" alt="" style="width:17px;display:inline-block;vertical-align:middle;"></p>')


def style(body, summary='', with_footer=True):
    b, n = body, [0]

    def h2(m):
        n[0] += 1
        return pill(f'{n[0]} · ' + re.sub(r'^\s*(?:[一二三四五六七八九十]+、|\d+[.、·]\s*)', '', m.group(1)))
    # 参考部分：从「参考」开始整段改小字
    k = re.search(r'<h2[^>]*>\s*(参考[^<]*)</h2>|<p[^>]*>\s*(?:<strong>)?(参考(?:来源|文献|资料)?)[:：]?(?:</strong>)?\s*</p>', b)
    main, ref = (b[:k.start()], b[k.end():]) if k else (b, '')
    main = re.sub(r'<(ul|ol)[^>]*>(.*?)</\1>', _items, main, flags=re.S)
    main = re.sub(r'<table.*?</table>', _table, main, flags=re.S)
    main = re.sub(r'<p>', f'<p style="{P}">', main)
    main = re.sub(r'<h2[^>]*>(.*?)</h2>', h2, main, flags=re.S)
    main = re.sub(r'<h3[^>]*>(.*?)</h3>', rf'<p style="margin:28px 0 12px;font-size:16px;font-weight:700;color:{C};">\1</p>', main, flags=re.S)
    main = re.sub(r'<strong>', f'<strong style="color:{C};font-weight:700;">', main)
    main = re.sub(r'<hr\s*/?>', '', main)
    main = re.sub(r'<figure[^>]*>', '<section style="margin:0 0 20px;text-align:center;">', main).replace('</figure>', '</section>')
    main = re.sub(r'<figcaption[^>]*>', '<section style="font-size:13px;color:#888;line-height:1.6;margin-top:6px;">', main).replace('</figcaption>', '</section>')
    main = re.sub(r'<img ', '<img style="max-width:100%;border-radius:4px;" ', main)
    main = re.sub(r'<a ', f'<a style="color:{C};text-decoration:none;" ', main)
    out = ''
    if summary:
        out += f'<section style="margin:8px 0 32px;padding:16px 18px;background:{BG};border-radius:8px;font-size:16px;line-height:1.85;color:{INK};"><strong style="color:{C};">一句话：</strong>{summary}</section>'
    out += main
    if k:
        ref = re.sub(r'<hr\s*/?>', '', ref)
        ref = re.sub(r'<a ', '<a style="color:#888;text-decoration:none;" ', ref)
        ref = re.sub(r'<p[^>]*>', '<p style="font-size:12px;line-height:1.7;color:#888;margin:0 0 8px;text-align:left;word-break:normal;overflow-wrap:anywhere;">', ref)
        out += f'<section style="margin:48px 0 0;padding-top:16px;border-top:1px solid #ddd;"><p style="font-size:14px;font-weight:700;color:{C};margin:0 0 8px;">{k.group(1) or k.group(2)}</p>{ref}</section>'
    if with_footer:
        out += footer()
    return f'<section style="font-family:{FONT};padding:8px 4px;">{out}</section>'


def preview(title, content):
    return f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer"><title>{H.escape(title)}</title>
<style>body{{margin:0;background:#eef0f3;font-family:{FONT}}}.bar{{position:sticky;top:0;background:#fff;border-bottom:1px solid #ddd;padding:10px 16px;text-align:center}}button{{background:{C};color:#fff;border:0;border-radius:8px;padding:10px 18px;font-size:15px;font-weight:700}}.phone{{background:#fff;max-width:420px;margin:16px auto;padding:20px 16px;box-sizing:border-box}}h1{{font-size:22px;line-height:1.4;margin:0 0 14px}}</style></head><body>
<div class="bar"><button id="c">复制正文</button></div><div class="phone"><h1>{H.escape(title)}</h1><div id="a">{content}</div></div>
<script>document.getElementById("c").onclick=function(){{var r=document.createRange();r.selectNodeContents(document.getElementById("a"));var s=getSelection();s.removeAllRanges();s.addRange(r);this.textContent=document.execCommand("copy")?"已复制":"已全选，请手动复制"}}</script></body></html>'''


if __name__ == '__main__':
    src, title, summary, dst = sys.argv[1:5]
    open(dst, 'w', encoding='utf-8').write(preview(title, style(open(src, encoding='utf-8').read(), summary)))
    print(dst)
