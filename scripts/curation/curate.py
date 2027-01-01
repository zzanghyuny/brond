#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""웹사이트 공개 글 관리 (2027-01-01 Paul 지시, 애드센스 대응 개편).
 - scripts/curation/site.json의 posts·extra에 있는 글만 공개한다. 나머지 글은 지우지 않고 숨긴다:
   <meta name="robots" content="noindex,follow">, 목록·홈·사이트맵·피드에서 제외. 주소는 그대로 열린다.
 - auto_from 이후 날짜의 새 청약 글은 한 주(월~일)에 weekly_limit편까지 자동으로 공개, 넘으면 숨긴다.
 - 공개 글: 단지별 소제목, 실제 청약 결과 표, 함께 읽을 글 링크를 넣는다.
 - 사이트맵·피드·정적 목록(index/realestate/archive)을 새로 쓴다.
 lockdown_cheongyak_only.py 끝에서 자동 실행된다. 여러 번 실행해도 결과가 같다."""
import re, json, os, html, datetime
from email.utils import format_datetime
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SITE = 'https://www.brandongsan.com'
CF = 'scripts/curation/site.json'
cfg = json.load(open(CF, encoding='utf8'))
pd = open('posts-data.js', encoding='utf8').read()

def load_posts():
    out = []
    for b in re.findall(r'\n\s*\{\s*id:.*?(?=\n\s*\{\s*id:|\n\];)', pd, re.S):
        def g(k):
            m = re.search(r'\b' + k + r':\s*"((?:[^"\\]|\\.)*)"', b); return m.group(1) if m else ''
        pv = re.search(r'preview:\s*`(.*?)`', b, re.S)
        d = {k: g(k) for k in ('id', 'region', 'tag', 'title', 'date', 'url')}
        d['preview'] = pv.group(1) if pv else ''
        d['slug'] = d['url'].split('/')[-1].replace('.html', '')
        out.append(d)
    return out
P = [p for p in load_posts() if '청약 언박싱' in p['tag']]
keep = list(cfg['posts']) + cfg['extra']

# 새 글 자동 공개(주 weekly_limit편)
week = {}
for p in sorted(P, key=lambda p: p['date']):
    if p['slug'] in keep or p['date'] < cfg['auto_from'] or p['slug'] in cfg.get('hide', []): continue
    w = '%d-%02d' % datetime.date.fromisoformat(p['date']).isocalendar()[:2]
    if w not in week:
        week[w] = sum(1 for q in P if q['slug'] in keep and q['date'] >= cfg['auto_from'] and '%d-%02d' % datetime.date.fromisoformat(q['date']).isocalendar()[:2] == w)
    if week[w] < cfg['weekly_limit']:
        cfg['posts'][p['slug']] = {'headings': None, 'note': None}; keep.append(p['slug']); week[w] += 1
        print('공개 추가', p['slug'])
json.dump(cfg, open(CF, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
BY = {p['slug']: p for p in P}
pub = sorted([BY[s] for s in keep if s in BY], key=lambda p: p['date'], reverse=True)
name = lambda p: re.sub(r'^.*?\s-\s', '', p['title'].split('|')[0]).strip()
n = lambda v: format(v, ',')

def result_block(slug, c):
    r, note = c.get('result'), c.get('note')
    if not note: return ''
    o = ['<!--result:start--><section id="result">']
    if r:
        d = r['date'].split('-'); ds = '%s년 %d월 %d일' % (d[0], int(d[1]), int(d[2]))
        o.append('<h2>실제 청약 결과와 맞춰 보니</h2>')
        o.append('<p class="lede">%s 1순위 접수 결과는 <b>%s세대에 %s건, %.1f대 1</b>이다.%s</p>' % (
            ds, n(r['supply']), n(r['r1']), r['r1'] / r['supply'],
            ' 접수 전 브동산 판정은 %s(예상 프리미엄 %s)였다.' % (r['verdict'], r['prem'].replace('−', '-')) if r.get('verdict') else ''))
        rows = ''
        ids = []
        for t in r['types']:
            if t[4] not in ids: ids.append(t[4])
            lab = t[0] + (' <span class="note">(공고 %d)</span>' % (ids.index(t[4]) + 1) if r['multi'] else '')
            short = t[2] + t[3] < t[1]
            rows += '<tr><td>%s</td><td class="figure">%s</td><td class="figure">%s</td><td class="figure">%.1f대 1</td><td class="figure">%s</td></tr>' % (lab, n(t[1]), n(t[2]), t[2] / t[1], '미달' if short else '채움')
        o.append('<div class="tablewrap"><table><thead><tr><th>타입</th><th>공급</th><th>1순위 접수</th><th>1순위 경쟁률</th><th>2순위까지</th></tr></thead><tbody>%s</tbody></table></div>' % rows)
    else:
        o.append('<h2>비슷한 단지는 결과가 어땠을까</h2>')
    o += ['<p>%s</p>' % x for x in note]
    o.append('<p class="note">자료: 청약홈 청약접수 경쟁률(2027년 1월 1일 조회). 공급 세대수는 경쟁률표 기준으로 특별공급에서 넘어온 물량을 포함하며, 경쟁률은 1순위 접수 건수(해당·기타지역 합계)를 공급 세대수로 나눈 값이다. 계약 여부는 공개되지 않아 확인하지 못했다.</p></section><!--result:end-->')
    return ''.join(o)

GROUP = [('서울',), ('경기',), ('인천',), ('충남', '대전', '세종', '충북', '강원'), ('경북', '대구', '경남', '부산', '울산', '전북', '광주', '제주', '전국')]
def related(p):
    g = next((x for x in GROUP if p['region'] in x), ())
    same = [q for q in pub if q['slug'] != p['slug'] and q['region'] in g and q['slug'] not in cfg['extra']]
    rest = [q for q in pub if q['slug'] != p['slug'] and q not in same and q['slug'] not in cfg['extra']]
    k = pub.index(p)
    rest = rest[k % max(len(rest), 1):] + rest[:k % max(len(rest), 1)]
    L = [BY[s] for s in cfg['extra'] if s in BY and s != p['slug']] + (same + rest)[:3]
    return '<section id="related"><h2>함께 읽을 글</h2><div class="related-list">' + ''.join('<a class="related-item" href="/%s"><span class="r-tag">%s · %s</span><span class="r-title">%s</span></a>' % (q['url'], q['region'], q['tag'], html.escape(q['title'], quote=False)) for q in L) + '</div></section>'

def noindex(h, on):
    h = re.sub(r'\n?<meta name="robots"[^>]*>', '', h)
    return h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,follow">', 1) if on else h

hid = 0
for p in P:
    if not os.path.exists(p['url']): continue
    h0 = h = open(p['url'], encoding='utf8').read()
    if p['slug'] not in keep:
        h = noindex(h, True); hid += 1
    else:
        h = noindex(h, False).replace('<body>\n<body>', '<body>').replace('<body><body>', '<body>')
        h = re.sub(r'scripts/beodongsan/comp_scan\.py, ', '', h); h = re.sub(r' ?\(scripts/beodongsan/comp_scan\.py\)', '', h)
        if 'ca-pub-1191746063892692' not in h:
            h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="google-adsense-account" content="ca-pub-1191746063892692">\n<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1191746063892692" crossorigin="anonymous"></script>', 1)
        c = cfg['posts'].get(p['slug'], {})
        if c.get('headings'):
            for i, t in enumerate(c['headings'], 1):
                h = re.sub(r'(<section id="s%d"[^>]*>\s*<h2[^>]*>).*?(</h2>)' % i, lambda m: m.group(1) + t + m.group(2), h, count=1, flags=re.S)
        h = re.sub(r'(<h2[^>]*>)\s*\d+\.\s*', r'\1', h)
        h = re.sub(r'<!--result:start-->.*?<!--result:end-->\s*', '', h, flags=re.S)
        h = re.sub(r'<section id="related">.*?</section>\s*', '', h, flags=re.S)
        rb = result_block(p['slug'], c)
        if rb:
            h = h.replace('<section id="s2"', rb + '\n<section id="s2"', 1)
            if c.get('result') and '결과 추가' not in h:
                h = re.sub(r'(<span class="when">[^<]*)(</span>)', r'\1 · 2027. 1. 1 청약 결과 추가\2', h, count=1)
        i = h.rfind('</section>') + len('</section>')
        h = h[:i] + '\n' + related(p) + h[i:]
        if p['slug'] in cfg['posts']:
            tt = '%s 분양가·적정가 분석%s | 브동산' % (name(p), '과 청약 결과' if c.get('result') else '')
            if p['slug'] not in ('mullae-lottecastle-newstay', 'gwanggyo-centreville-general-vs-equity', 'gyeyang-a2-a3-first-move-in'):
                h = re.sub(r'<title>.*?</title>', '<title>%s</title>' % tt, h, count=1, flags=re.S)
    if h != h0: open(p['url'], 'w', encoding='utf8').write(h)

# posts-data.js 공개 필터
MK = '/* site-curation */'
pd = re.sub(r'\n' + re.escape(MK) + r'.*', '', pd, flags=re.S).rstrip('\n')
pd += '\n' + MK + '\nvar SITE_KEEP = ' + json.dumps([p['url'] for p in pub], ensure_ascii=False) + ';\nPOSTS.splice(0, POSTS.length, ...POSTS.filter(p => SITE_KEEP.indexOf(p.url) > -1));\n'
open('posts-data.js', 'w', encoding='utf8').write(pd)

# 사이트맵
u = ['  <url><loc>%s%s</loc>%s<changefreq>%s</changefreq><priority>%s</priority></url>' % (SITE, a, l, f, r) for a, l, f, r in
     [('/', '<lastmod>%s</lastmod>' % pub[0]['date'], 'weekly', '1.0'), ('/realestate.html', '<lastmod>%s</lastmod>' % pub[0]['date'], 'weekly', '0.9'), ('/archive.html', '', 'weekly', '0.6'), ('/about.html', '', 'monthly', '0.5'), ('/contact.html', '', 'yearly', '0.3'), ('/privacy.html', '', 'yearly', '0.2')]]
for p in pub:
    lm = max(p['date'], '2027-01-01')
    u.append('  <url><loc>%s/%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>' % (SITE, p['url'], lm))
open('sitemap.xml', 'w', encoding='utf8').write('<?xml version="1.0" encoding="UTF-8"?>\n<!-- scripts/curation/curate.py가 만든다. 손으로 고치지 않는다. -->\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(u) + '\n</urlset>\n')

# 피드
def rfc(d): return format_datetime(datetime.datetime.fromisoformat(d + 'T09:00:00+09:00'))
fx = open('feed.xml', encoding='utf8').read()
head = re.sub(r'<lastBuildDate>.*?</lastBuildDate>', '<lastBuildDate>%s</lastBuildDate>' % rfc(pub[0]['date']), fx[:fx.find('<item>')] if '<item>' in fx else fx.split('</channel>')[0])
items = ''.join('<item><title>%s</title><link>%s/%s</link><guid>%s/%s</guid><pubDate>%s</pubDate><description>%s</description></item>\n' % (html.escape(p['title'], quote=False), SITE, p['url'], SITE, p['url'], rfc(p['date']), html.escape(re.sub(r'<[^>]+>', '', p['preview']).strip(), quote=False)) for p in pub[:20])
open('feed.xml', 'w', encoding='utf8').write(head.rstrip() + '\n' + items + '</channel>\n</rss>\n')

# 정적 목록
def ul(L): return '<ul class="static-post-links" style="list-style:none;padding:0;margin:0 0 20px;">\n' + '\n'.join('  <li style="margin:0 0 12px;line-height:1.65;"><a href="/%s" style="text-decoration:underline;text-underline-offset:3px;">%s</a> <small style="color:#666;">%s</small></li>' % (p['url'], html.escape(p['title'], quote=False), p['date']) for p in L) + '\n</ul>'
for f, L in (('index.html', pub[:6]), ('realestate.html', pub)):
    s = open(f, encoding='utf8').read()
    s = re.sub(r'<ul class="static-post-links".*?</ul>', lambda m: ul(L), s, count=1, flags=re.S)
    open(f, 'w', encoding='utf8').write(s)
a = open('archive.html', encoding='utf8').read()
re_head = open('realestate.html', encoding='utf8').read()
nav = '<header class="site-header"><div class="wrap sh-row"><a class="brand" href="/"><span class="b">브</span><span class="rest">동산</span></a><nav class="site-nav"><a href="/">홈</a><a href="/realestate.html">부동산이야기</a><a href="/about.html">소개</a><a href="/contact.html">문의</a></nav></div></header>'
a = re.sub(r'<header class="site-header">.*?</header>', lambda m: nav, a, count=1, flags=re.S)
secs = ''
for lab, g in (('서울', GROUP[0]), ('경기', GROUP[1]), ('인천', GROUP[2]), ('충청·강원·세종', GROUP[3]), ('영남·호남·제주', GROUP[4][:-1]), ('전국', ('전국',))):
    L = [p for p in pub if p['region'] in g]
    if L: secs += '<section class="archive-group"><h2>%s (%d)</h2>\n%s</section>\n' % (lab, len(L), ul(L))
a = re.sub(r'<main class="wrap page">.*?</main>', lambda m: '<main class="wrap page"><h1>브동산 전체 글 목록</h1><p class="page-sub">청약 단지의 분양가를 분석한 글 %d편을 지역별로 모았습니다.</p>\n%s</main>' % (len(pub), secs), a, count=1, flags=re.S)
a = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="브동산이 공개한 아파트 청약·분양가 분석 글을 지역별로 모은 목록입니다.">', a, count=1)
open('archive.html', 'w', encoding='utf8').write(a)
print('공개', len(pub), '숨김', hid)
miss = [s for s in keep if s not in BY]
if miss: print('등록 안 됨', miss)
