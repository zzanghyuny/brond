# -*- coding: utf-8 -*-
"""도시이야기 글을 사이트 목록에 등록한다: posts-data.js · city-story.html · archive.html(개수) · feed.xml · sitemap.xml.
사용: python3 register_post.py <slug> <YYYY-MM-DD> <No.NNN 숫자>   (저장소 루트 기준으로 실행 위치 무관, 여러 번 실행해도 같음)"""
import os, re, sys, html
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
slug, date, no = sys.argv[1], sys.argv[2], int(sys.argv[3])
y, m, d = (int(x) for x in date.split('-'))
P = open(f'{R}/posts/{slug}.html', encoding='utf-8').read()
title = html.unescape(re.search(r'<title>(.*?)</title>', P, re.S).group(1)).split(' | 브동산')[0].strip()
desc = html.unescape(re.search(r'<meta name="description" content="(.*?)"', P, re.S).group(1)).strip()
url = f'posts/{slug}.html'; full = f'https://www.brandongsan.com/{url}'
def rw(path, fn):
    p = f'{R}/{path}'; s = open(p, encoding='utf-8').read(); t = fn(s)
    if t != s: open(p, 'w', encoding='utf-8').write(t); print('updated', path)
# posts-data.js — 도시이야기 첫 항목 앞에 넣는다
def pdata(s):
    if f'id: "{slug}"' in s: return s
    ent = (f'  {{\n    id: "{slug}",\n    category: "city",\n    tag: "도시이야기 No.{no:03d}",\n    title: "{title}",\n    date: "{date}",\n'
           f'    dateLabel: "{y}. {m}. {d}",\n    url: "{url}", thumb: "posts/images/{slug}/thumb.jpg",\n    preview: `<p>{desc}</p>`\n  }},\n')
    i = s.index('    category: "city",'); j = s.rindex('  {\n', 0, i)
    return s[:j] + ent + s[j:]
rw('posts-data.js', pdata)
li = (f'  <li style="margin:0 0 12px;line-height:1.65;"><a href="/{url}" style="text-decoration:underline;text-underline-offset:3px;">{title}</a> '
      f'<small style="color:#666;">{date}</small></li>\n')
def listing(s, count=False):
    if f'href="/{url}"' in s: return s
    k = s.index('city-structure.html" style="text-decoration'); j = s.rindex('  <li', 0, k)
    s = s[:j] + li + s[j:]
    if count: s = re.sub(r'<h2>도시이야기 \((\d+)\)</h2>', lambda mm: f'<h2>도시이야기 ({int(mm.group(1)) + 1})</h2>', s, count=1)
    return s
if os.path.exists(f'{R}/city-story.html') and 'city-structure.html" style="text-decoration' in open(f'{R}/city-story.html', encoding='utf-8').read():
    rw('city-story.html', listing)
rw('archive.html', lambda s: listing(s, True))
DOW = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
import datetime
dw = DOW[datetime.date(y, m, d).weekday()]
item = (f'    <item>\n      <title>{html.escape(title, quote=False)}</title>\n      <link>{full}</link>\n      <guid isPermaLink="true">{full}</guid>\n'
        f'      <pubDate>{dw}, {d:02d} {MON[m - 1]} {y} 06:00:00 +0900</pubDate>\n      <category>도시이야기</category>\n      <description>{html.escape(desc, quote=False)}</description>\n    </item>\n')
def feed(s):
    if full in s: return s
    j = s.index('    <item>'); return s[:j] + item + s[j:]
rw('feed.xml', feed)
def smap(s):
    if full in s: return s
    j = s.rindex('</urlset>'); return s[:j] + f'  <url><loc>{full}</loc><lastmod>{date}</lastmod></url>\n' + s[j:]
rw('sitemap.xml', smap)
