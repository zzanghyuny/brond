#!/usr/bin/env python3
"""월간 미분양 통계 네이버 원고 — naver-html/unsold-stats-YYYY-MM.html (작업 원본, 커밋하지 않음 · 어사이드 전달은 드라이브 사본)
  python3 build_naver.py scripts/unsold_stats/2026-10.json
그다음: python3 scripts/naver_tables_to_png.py naver-html/<slug>.html posts/images/<slug> <slug>
        (쇼핑커넥트 칸 없음, 2026.12.02)
"""
import json, os, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
D = json.load(open(sys.argv[1], encoding='utf8')); CITY = json.load(open(os.path.join(HERE, 'cities.json'), encoding='utf8'))
ym = D['ym']; y, m = ym.split('-'); m = int(m); pm = int(D['prev'].split('-')[1])
SLUG = f'unsold-stats-{ym}'; BASE = f'https://www.brandongsan.com/posts/images/{SLUG}/'
N = D['national']; nat, natp = N['cur'], N['prev']; dn = nat - natp
def won(v): return f'{v:,}'
def sgn(v): return ('+' if v > 0 else '−' if v < 0 else '±') + f'{abs(v):,}'
def man(v): return f'{v // 10000}만 {v % 10000:,}'
def disp(sd, sg): return f'{sd} {sg}' if sg.endswith('구') and sd in ('인천', '대구', '부산', '대전', '광주', '전남광주', '울산', '서울') else sg
def short(sg): return sg[:-1] if sg.endswith(('시', '군')) and len(sg) > 2 else sg
TD = 'border:1px solid #ccc;padding:6px;text-align:left'
def table(head, rows):
    h = '<table style="width:100%;border-collapse:collapse;word-break:keep-all"><tbody><tr>' + ''.join(f'<th style="{TD}">{x}</th>' for x in head) + '</tr>'
    for r in rows: h += '<tr>' + ''.join(f'<td style="{TD}">{x}</td>' for x in r) + '</tr>'
    return h + '</tbody></table>'
def img(fn, cap): return f'<img src="{BASE}{fn}" alt="{html.escape(cap)}" style="width:100%;height:auto;display:block;">\n<p class="note">{cap}</p>'
def photo(name):
    c = CITY.get(name)
    if not c or c['type'] != 'commons': return ''
    return img(f"city-{c['key']}.jpg", f"{html.escape(name)} · {html.escape(c['credit'])}")

t1, u1, d1 = D['top'][0], D['up'][0], D['down'][0]
_inc = f"(한 달 새 {sgn(u1[3] - u1[2])}호)" if u1[1] == t1[1] else f"·{short(u1[1])} {sgn(u1[3] - u1[2])}호 최다 증가"
TITLE = f"{m}월 미분양 통계 | {man(nat)}호, {short(t1[1])} {won(t1[3])}호로 1위{_inc}·{short(d1[1])} {sgn(d1[3] - d1[2])}호 최다 감소"
tags = ['미분양', f'{m}월미분양', '미분양통계', '미분양순위', '국토교통부', short(t1[1]) + '미분양', short(u1[1]) + '미분양', short(d1[1]) + '미분양',
        short(D['top'][1][1]) + '미분양', '줍줍', '선착순분양', '부동산정보']
tags = list(dict.fromkeys(tags))
metro = sum(D['sido'][k][1] for k in ('서울', '인천', '경기'))
b = []
b.append(f'<p><b>국토교통부가 {int(D["published"][5:7])}월 {int(D["published"][8:10])}일 공표한 {y}년 {m}월말 전국 미분양은 {won(nat)}호로, {pm}월말보다 {won(abs(dn))}호 {"늘었" if dn > 0 else "줄었"}습니다. 시·군·구별로는 {t1[0]} {t1[1]}{"이" if (ord(t1[1][-1]) - 0xAC00) % 28 else "가"} {won(t1[3])}호로 가장 많고, 한 달 새 가장 많이 늘어난 곳은 {u1[1]}({sgn(u1[3] - u1[2])}호), 가장 많이 줄어든 곳은 {d1[1]}({sgn(d1[3] - d1[2])}호)입니다.</b></p>')
b.append(f'<p style="color:#888888;font-size:13px;">브동산 미분양 통계 · {D["published"].replace("-", ".")}</p>')
b.append(f'<h1>{html.escape(TITLE)}</h1>')
b.append('<h2>1. 결론부터</h2>')
b.append(table(['구분', '숫자'], [[f'{m}월말 전국 미분양', f'{won(nat)}호 ({sgn(dn)})'], ['준공 후 미분양', f"{won(N['after_cur'])}호 ({sgn(N['after_cur'] - N['after_prev'])})"],
                                   ['가장 많은 곳', f'{t1[1]} {won(t1[3])}호'], ['가장 많이 늘어난 곳', f'{u1[1]} {sgn(u1[3] - u1[2])}호'], ['가장 많이 줄어든 곳', f'{d1[1]} {sgn(d1[3] - d1[2])}호'],
                                   ['수도권 · 지방', f'{won(metro)}호 · {won(nat - metro)}호']]))
b.append(f'<h2>2. 미분양 가장 많은 시·군·구 TOP 10</h2>')
b.append(img('chart-top10.png', f'브동산 작성 · {m}월말 미분양 많은 시·군·구 TOP 10 (국토교통부)'))
b.append(table(['순위', '시·군·구', f'{m}월말', '증감'], [[str(i + 1), disp(sd, sg) if disp(sd, sg) != sg else f'{sd} {sg}', won(c), sgn(c - p)] for i, (sd, sg, p, c) in enumerate(D['top'])]))
b.append(f'<p>1~3위 세 곳이 전국 미분양의 {sum(r[3] for r in D["top"][:3]) / nat * 100:.1f}%입니다.</p>')
for sd, sg, p, c in D['top'][:3]: b.append(photo(disp(sd, sg)))
b.append(f'<h2>3. 한 달 새 가장 많이 늘어난 곳 TOP 5</h2>')
b.append(img('chart-up.png', f'브동산 작성 · {pm}월말 → {m}월말 미분양 증가 TOP 5'))
b.append(table(['순위', '시·군·구', f'{pm}월 → {m}월', '증감'], [[str(i + 1), disp(sd, sg), f'{won(p)} → {won(c)}', sgn(c - p)] for i, (sd, sg, p, c) in enumerate(D['up'])]))
for sd, sg, p, c in D['up'][:3]:
    ph = photo(disp(sd, sg))
    if ph and disp(sd, sg) not in [disp(a, b2) for a, b2, *_ in D['top'][:3]]: b.append(ph)
b.append(f'<h2>4. 한 달 새 가장 많이 줄어든 곳 TOP 5</h2>')
b.append(img('chart-down.png', f'브동산 작성 · {pm}월말 → {m}월말 미분양 감소 TOP 5'))
b.append(table(['순위', '시·군·구', f'{pm}월 → {m}월', '증감'], [[str(i + 1), disp(sd, sg), f'{won(p)} → {won(c)}', sgn(c - p)] for i, (sd, sg, p, c) in enumerate(D['down'])]))
for sd, sg, p, c in D['down'][:3]:
    ph = photo(disp(sd, sg))
    if ph and disp(sd, sg) not in [disp(a, b2) for a, b2, *_ in D['top'][:3] + D['up'][:3]]: b.append(ph)
b.append('<h2>5. 브동산 한줄평</h2>')
b.append(f'<p>전국 미분양은 {won(abs(dn))}호 {"늘었" if dn > 0 else "줄었"}지만 변화는 몇 곳에 몰렸습니다. 늘어난 곳은 새로 분양한 물량, 줄어든 곳은 계약 진행이 함께 반영된 숫자라 단지별 조건은 따로 확인해야 합니다.</p>')
LOCK = '/* lockdown-cheongyak-only */' in open(os.path.join(ROOT, 'posts-data.js'), encoding='utf8').read()   # 사이트 잠금 중엔 사이트·줍줍찬스 링크를 넣지 않는다(지침서 사이트 잠금 모드)
b.append('<h2>6. 결론</h2>' if LOCK else '<h2>6. 결론 — 지역별 미분양 단지 보기</h2>')
b.append(f'<p><b>{m}월말 미분양 {won(nat)}호, {t1[1]} {won(t1[3])}호로 1위.</b></p><p style="font-size:16px;color:#000">출처: {html.escape(D["source"])}. 정보 제공용이며 투자 권유가 아닙니다.</p>')
if not LOCK: b.append(f'<p><a href="https://www.brandongsan.com/posts/{SLUG}.html">브동산 웹사이트에서 전체 표·시·도별 증감 보기</a></p>')
if not LOCK: b.append('<p><a href="https://www.brandongsan.com/jupjup/">전국 선착순 미분양 단지는 브동산 줍줍찬스에서</a></p>')
head = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<title>{html.escape(TITLE)}</title>
<style>body{{font:16px/1.7 system-ui,sans-serif;color:#000;max-width:720px;margin:auto;padding:16px;overflow-wrap:anywhere}}h1{{font-size:24px;line-height:1.35}}h2{{font-size:19px;margin:30px 0 16px}}p,figure{{margin:14px 0}}img{{max-width:100%;height:auto}}.note{{font-size:13px;color:#888}}</style>
<!--
slug: {SLUG}
title: {TITLE}
category: 부동산
naver_category: 부동산이야기
tags: {",".join(tags)}
cover_candidates: chart-top10.png (대표사진 = TOP10 그래프)
--><meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body>'''
os.makedirs(os.path.join(ROOT, 'naver-html'), exist_ok=True)
open(os.path.join(ROOT, 'naver-html', SLUG + '.html'), 'w', encoding='utf8').write(head + '\n'.join(x for x in b if x) + '\n</body></html>\n')
print(SLUG, TITLE); print('tags:', ','.join(tags))
