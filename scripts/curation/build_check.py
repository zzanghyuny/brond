#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""'브동산 적정가는 얼마나 맞았나' 검증 글 생성. 데이터 check-2026.json(청약홈 경쟁률 + 접수 전 글의 판정값)."""
import json, os, re, html
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
L = json.load(open('scripts/curation/check-2026.json', encoding='utf8'))
S = 'fair-price-check-2026'; D = 'posts/images/%s/' % S
B = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; R = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
def f(p, s): return FontProperties(fname=p, size=s)
rate = lambda e: e['r1'] / e['supply']
ok = lambda g: sum(rate(e) >= 1 for e in g)
V = ['저평가', '적정', '고평가']; G = {v: [e for e in L if e['verdict'] == v] for v in V}
# 도표: 판정별 1순위 경쟁률 분포(로그축)
fig = plt.figure(figsize=(7.2, 5.4), dpi=150, facecolor='white'); ax = fig.add_axes([.13, .13, .83, .68])
ax.set_xscale('log'); ax.set_xlim(.01, 250); ax.set_ylim(-.6, 2.6); ax.axvspan(1, 250, color='#F6F1E6', zorder=0); ax.axvline(1, color='#111', lw=1.2)
for i, v in enumerate(V):
    g = sorted(G[v], key=rate)
    for k, e in enumerate(g):
        big = e['supply'] >= 500
        ax.scatter(max(rate(e), .012), 2 - i + ((k % 3) - 1) * .16, s=70, facecolor='#111111' if big else '#C8A45C', edgecolor='white', lw=.8, zorder=3)
    ax.text(.0088, 2 - i, v, fontproperties=f(B, 13), ha='right', va='center')
    ax.text(230, 2 - i + .36, '%d곳 중 %d곳 1대 1 이상' % (len(g), ok(g)), fontproperties=f(R, 10.5), ha='right', color='#555')
ax.set_yticks([]); ax.set_xticks([.01, .1, 1, 10, 100]); ax.set_xticklabels(['0.01', '0.1', '1대 1', '10', '100대 1'], fontproperties=f(R, 10.5)); ax.minorticks_off()
for s in ('top', 'left', 'right'): ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color('#BBB')
fig.text(.03, .945, '브동산 판정과 실제 1순위 경쟁률', fontproperties=f(B, 16)); fig.text(.03, .885, '접수 전에 판정한 46개 단지 · 점 하나가 한 단지', fontproperties=f(R, 11), color='#555')
fig.text(.97, .885, '● 공급 500세대 이상', fontproperties=f(R, 10.5), color='#111', ha='right'); fig.text(.97, .935, '● 500세대 미만', fontproperties=f(R, 10.5), color='#A8843C', ha='right')
fig.text(.03, .025, '자료: 청약홈 경쟁률(2027.1.1 조회), 브동산 계산', fontproperties=f(R, 9.5), color='#8A8A8A')
fig.savefig(D + 'chart.png'); plt.close(fig)
from PIL import Image
im = Image.open(D + 'chart.png').convert('RGB'); im.resize((720, int(im.height * 720 / im.width))).save(D + 'thumb.jpg', quality=88)

def link(e): return '<a href="/posts/%s.html">%s</a>' % (e['slug'], e['name']) if e['keep'] else e['name']
def tr(e): return '<tr><td>%s</td><td class="figure">%s</td><td class="figure">%s</td><td class="figure">%s</td><td class="figure">%s</td></tr>' % (link(e), e['prem'].replace('−', '-'), format(e['supply'], ','), format(e['r1'], ','), ('%.1f' % rate(e) if rate(e) >= .095 else '%.2f' % rate(e)) + '대 1')
def table(v): return '<div class="tablewrap"><table><thead><tr><th>단지</th><th>예상 프리미엄</th><th>공급</th><th>1순위 접수</th><th>경쟁률</th></tr></thead><tbody>' + ''.join(map(tr, sorted(G[v], key=rate, reverse=True))) + '</tbody></table></div>'
def split(v, b): g = [e for e in G[v] if (e['supply'] >= 500) == b]; return len(g), ok(g)
title = '전국 - 브동산 적정가는 얼마나 맞았나 | 접수 전에 판정한 46개 단지를 실제 청약 경쟁률과 맞춰 봤다'
src = open('posts/jinju-elif-jinju.html', encoding='utf8').read()
head = src[:src.find('</head>')]
head = re.sub(r'<title>.*?</title>', '<title>브동산 적정가는 얼마나 맞았나 — 46개 단지 청약 결과 검증 | 브동산</title>', head, flags=re.S)
desc = '청약 접수 전에 저평가·적정·고평가로 판정한 46개 단지를 청약홈 1순위 경쟁률과 비교했다. 맞은 단지와 틀린 단지, 모형이 놓친 것까지 모두 공개한다.'
head = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="%s">\n<meta property="og:image" content="https://www.brandongsan.com/%schart.png">' % (desc, D), head)
head = re.sub(r'\n?<meta property="og:image"[^>]*jinju[^>]*>', '', head).replace('posts/jinju-elif-jinju.html', 'posts/%s.html' % S)
ulv = lambda *x: '<ul class="plain">' + ''.join('<li>%s</li>' % i for i in x) + '</ul>'
a, b = split('저평가', False), split('저평가', True)
body = f'''<body>
<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="/realestate.html">☰ 목록</a></div></div>
<div class="wrap">
<div class="titleblock"><h1>{title}</h1></div>
<div class="byline"><span class="avatar">브</span><span class="who">브동산</span><span class="dot">·</span><span class="when">2027. 1. 1</span><span class="tag">청약 언박싱 검증 노트</span></div>
</div>
<div class="hairline"></div>
<div class="wrap content">
<div class="cover"><img src="images/{S}/chart.png" alt="판정별 1순위 경쟁률 분포. 저평가 12곳 중 7곳, 적정 12곳 중 6곳, 고평가 22곳 중 4곳이 1대 1 이상" style="width:100%;display:block;"></div>
<div class="cover-cap">가로축은 1순위 경쟁률이다(한 칸마다 10배). 오른쪽 바탕색 영역이 1대 1 이상이다. 브동산 작성.</div>
<section id="s1"><h2>방향은 대체로 맞았고, 물량 앞에서는 틀렸다</h2>
<p class="lede">브동산은 청약 접수 전에 단지마다 적정가를 계산하고 저평가·적정·고평가로 판정해 왔다. 그 판정이 실제로 쓸모가 있었는지 확인하려면 결과와 맞춰 보는 수밖에 없다. 2026년 9월 29일부터 12월 30일 사이에 1순위를 접수한 단지 가운데, 접수 전날까지 판정을 남긴 46곳을 골랐다.</p>
<div class="tablewrap"><table><thead><tr><th>접수 전 판정</th><th>단지 수</th><th>1순위 1대 1 이상</th><th>비율</th></tr></thead><tbody>{''.join('<tr><td>%s</td><td class="figure">%d</td><td class="figure">%d</td><td class="figure">%d%%</td></tr>' % (v, len(G[v]), ok(G[v]), round(100 * ok(G[v]) / len(G[v]))) for v in V)}</tbody></table></div>
<p>저평가로 본 단지는 절반 넘게 1순위에서 모집 세대수를 채웠고, 고평가로 본 단지는 다섯 곳 중 한 곳도 채 안 됐다. 순서는 기대한 대로다. 하지만 저평가로 봤는데 크게 미달한 단지가 다섯 곳, 고평가로 봤는데 사람이 몰린 단지가 네 곳 있었다. 이 글은 그 아홉 곳에 더 많은 자리를 쓴다.</p></section>
<section id="s2"><h2>저평가 판정을 가른 것은 공급 세대수였다</h2>
<p>저평가 12곳을 공급 규모로 나눠 보니 결과가 선명하게 갈렸다.</p>
<div class="stat-pair"><div class="stat-box"><div class="sk">저평가 · 공급 500세대 미만</div><div class="sv">{a[1]} / {a[0]}곳</div><span class="delta">모두 1대 1 이상</span></div><div class="stat-box"><div class="sk">저평가 · 공급 500세대 이상</div><div class="sv">{b[1]} / {b[0]}곳</div><span class="delta">청라 아크원 푸르지오만 1대 1 이상</span></div></div>
<p>미달한 다섯 곳은 평택에 세 곳(힐스테이트 고덕엘리스트, 고덕 우미 린 더 프리미어, 한화포레나 지제역), 화성 향남에 한 곳, 구미에 한 곳이다. 평택 세 단지의 공급을 합치면 3,538세대인데 1순위 접수는 698건이었다.</p>
<p>이유는 계산 방식에 있다. 브동산 적정가는 비교단지 두 곳의 시세를 평점과 연식으로 보정해 평균한 값이다. 지금 그 동네에 새 아파트가 몇 채 나오는지는 들어가지 않는다. 그래서 공급이 몰린 지역에서도 비교단지 시세만 높으면 저평가가 나온다. 저평가라는 말은 시세보다 싸다는 뜻이지, 그 가격에 살 사람이 충분하다는 뜻이 아니었다.</p>
<p class="note">500세대 기준은 결과를 본 뒤에 나눈 것이라 법칙이 아니다. 12곳은 적은 표본이며, 앞으로 나올 단지에서도 같은지 계속 확인할 생각이다.</p>
{table('저평가')}</section>
<section id="s3"><h2>고평가인데 사람이 몰린 네 곳</h2>
<p>가장 크게 어긋난 곳은 부천대장 하우스토리 디센트다. 고평가로 봤지만 1순위가 129.5대 1이었다. 경희궁 에피트(27.9대 1), 더샵 천안라크원(5.4대 1), 울산 화정1지구 아르엘(1.9대 1)도 판정과 반대로 움직였다.</p>
{ulv('<b>부천대장:</b> 분양가상한제 공공분양이고 일반공급이 82세대뿐이었다. 3기 신도시와 대장홍대선에 대한 기대는 준공된 비교단지 시세로 계산할 수 없다.', '<b>경희궁 에피트:</b> 사대문 안에서 신축 84㎡가 나오는 일이 드물다. 모형은 작은 세대수를 감점했지만 신청자는 드물다는 점을 더 높게 쳤다.', '<b>더샵 천안라크원:</b> 84㎡A와 118㎡에 신청이 몰리고 102㎡는 미달했다. 단지 평균만 계산하면 이런 쏠림이 보이지 않는다.', '<b>화정1지구 아르엘:</b> 667세대에 1,251건으로, 네 곳 가운데 차이가 가장 작았다.')}
<p>이 네 곳에서 판정을 고치지는 않았다. 경쟁률은 얼마나 많은 사람이 원했는지를 보여 주지만, 분양가가 현재 시세보다 싸다는 증거는 아니기 때문이다. 대신 상한제 공공분양이나 도심 희소 단지에서는 우리 판정을 경쟁률 예상에 쓰지 말아야 한다는 선을 그었다.</p>
{table('고평가')}</section>
<section id="s4"><h2>적정 판정끼리는 역과의 거리에서 크게 갈렸다</h2>
<p>적정은 분양가와 적정가의 차이가 3% 안쪽이라는 뜻이다. 열두 곳 중 여섯 곳이 1순위 1대 1을 넘겼는데, 안을 보면 편차가 가장 컸다. GTX-A 운정중앙역에서 약 300m인 운정중앙역 시티프라디움은 42.5대 1, 남부터미널역 앞 서초 롯데캐슬 아트팰리스는 24.5대 1이었다. 반대로 가장 가까운 운행 역이 직선 2.4km인 송도 대광로제비앙 모아엘가는 0.1대 1에 그쳤다.</p>
<p>모형에서 교통은 100점 중 20점이다. 가격이 비슷하게 맞춰진 단지끼리는 이 20점이 실제 선택에서 훨씬 크게 작용하는 것으로 보인다. 다만 역이 없는 세종에서도 엘 수자인이 8.0대 1을 기록했으니 모든 지역에 같은 식으로 적용할 수는 없다.</p>
{table('적정')}</section>
<section id="s5"><h2>그래서 판정을 이렇게 읽어 주면 좋겠다</h2>
{ulv('저평가이면서 공급이 500세대를 넘으면, 같은 지역에서 최근 미달이 났는지 먼저 확인한다.', '고평가라도 상한제 공공분양이나 서울 도심이라면 경쟁이 심할 수 있다. 당첨 가능성은 가점이나 저축총액으로 따로 본다.', '단지 평균보다 내가 넣을 타입을 본다. 한 단지 안에서도 타입에 따라 수십 대 1과 미달이 함께 나왔다.', '예상 프리미엄의 크기는 순위가 아니다. +2.42억인 단지가 5.6대 1, +5,960만인 단지가 14.1대 1이었다.')}
<p>모형도 손볼 곳이 생겼다. 같은 시·군·구에서 최근 석 달 동안 나온 공급과 미달 여부를 적정가 옆에 따로 적는 방법을 검토하고 있다. 점수에 섞으면 시세 비교라는 본래 뜻이 흐려지기 때문에, 숫자를 바꾸기보다 경고로 붙이는 쪽이 낫다고 본다.</p></section>
<section id="s6"><h2>어떻게 확인했나</h2>
{ulv('<b>판정값:</b> 1순위 접수일 전날까지 저장된 글의 예상 프리미엄을 썼다. 접수 뒤에 글을 고쳤더라도 고치기 전 숫자를 기준으로 했다.', '<b>경쟁률:</b> 청약홈이 공개한 단지별 경쟁률표를 2027년 1월 1일에 조회했다. 1순위 해당·기타지역 접수를 모두 더해 표의 공급 세대수로 나눴다. 청약홈의 지역별 순위 내 경쟁률과는 계산이 다르다.', '<b>뺀 단지:</b> 조합원 취소분 두 곳은 모집이 10세대 이하라 뺐고, 접수 전 판정값을 확인할 수 없는 글과 접수 뒤에 쓴 글도 모두 뺐다.', '<b>알 수 없는 것:</b> 당첨자가 실제로 계약했는지, 입주 뒤 시세가 적정가에 가까워졌는지는 아직 모른다. 이 글은 청약 수요와의 비교일 뿐 가격 예측이 맞았다는 증명이 아니다.')}
<p>적정가를 계산하는 자세한 방법은 <a href="/about.html">소개 페이지</a>에 적어 두었다.</p></section></div>
<footer><div class="wrap"><div class="hairline" style="margin-bottom:20px;"></div><p>본 콘텐츠는 <b>브동산</b>이 청약홈 경쟁률 공개 자료와 접수 전에 쓴 분석 글을 대조해 만든 정보성 콘텐츠이며, 투자 권유나 청약 대행이 아니다.</p></div></footer>
</body>
</html>
'''
open('posts/%s.html' % S, 'w', encoding='utf8').write(head + '<style>h1,h2{word-break:keep-all}td.figure{white-space:nowrap}th{word-break:keep-all}td:first-child{min-width:118px;word-break:keep-all}th,td{padding:10px 8px}</style>\n</head>\n' + body)
pd = open('posts-data.js', encoding='utf8').read()
if 'id: "%s"' % S not in pd:
    pd = pd.replace('const POSTS = [\n', 'const POSTS = [\n  { id: "%s", category: "realestate", region: "전국", tag: "청약 언박싱 검증 노트", title: "%s", date: "2027-01-01", dateLabel: "2027. 1. 1", url: "posts/%s.html", thumb: "%sthumb.jpg", preview: `<p>접수 전에 저평가로 본 12곳 중 7곳, 고평가로 본 22곳 중 4곳이 1순위에서 1대 1을 넘겼다. 맞은 단지와 틀린 단지를 모두 공개하고, 모형이 무엇을 놓쳤는지 정리했다.</p>` },\n' % (S, title, S, D), 1)
    open('posts-data.js', 'w', encoding='utf8').write(pd)
print({v: (len(G[v]), ok(G[v])) for v in V}, a, b, sum(e['supply'] for e in G['저평가'] if e['region'] == '경기' and ('고덕' in e['name'] or '지제' in e['name'])), sum(e['r1'] for e in G['저평가'] if '고덕' in e['name'] or '지제' in e['name']))
