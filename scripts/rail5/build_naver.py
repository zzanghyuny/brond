# -*- coding: utf-8 -*-
"""5차 철도망 네이버 원고(존댓말, 사이트와 구성 절반 이상 다르게) → naver-html/rail-plan-5th-new-lines.html"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lines import LINES
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SLUG = 'rail-plan-5th-new-lines'
U = f'https://www.brandongsan.com/posts/images/{SLUG}/'
NT = '5차 국가철도망 신규 노선 총정리 | 우리 동네에 철도가 들어올까? (12월 4일 공청회 안)'

def im(f, cap):
    return f'<p><img src="{U}{f}" alt="{cap}"></p><p class="note">{cap}</p>'

def names(region, st='new'):
    return [l[0] for l in LINES if l[2] == region and l[3] == st]

def region_rows():
    rows = ''
    rep = {'수도권': 'GTX-D·E·F · 6호선 남양주 · 2호선 김포', '충청': '중부권 동서횡단 · CTX 서대전 · KTX 세종선',
           '호남': '대전~전주 · 전주~김천 · 광주~화순', '영남': '가덕도~울산 · 동대구~창원~가덕도', '강원': '원주~춘천 · 평창정선선'}
    for r in ['수도권', '충청', '호남', '영남', '강원']:
        rows += f'<tr><td>{r}</td><td>{len(names(r))}개</td><td>{rep[r]}</td></tr>'
    return rows

def ul(items): return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

def build():
    h = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<!--
slug: {SLUG}
title: {NT}
category: 부동산
naver_category: 부동산정보
tags: 5차국가철도망,국가철도망구축계획,5차철도망,철도망공청회,GTX-D,GTX-E,GTX-F,신규노선,광역철도,지하철연장,중부권동서횡단철도,원주춘천철도,가덕도신공항,부동산정보
cover_candidates: map-korea.png (대표사진 = 전국 신규 노선 개략 지도)
-->
<title>{NT} — 네이버 블로그 복사용</title>
<style>
body{{font-family:'Nanum Gothic',sans-serif;line-height:1.8;font-size:16px;color:#111;max-width:720px;margin:0 auto;padding:24px;}}
h1{{font-size:26px;}} h2{{font-size:20px;font-weight:800;margin-top:42px;border-top:1px solid #E3E3E3;padding-top:30px;}} h3{{font-size:16.5px;}}
table{{width:100%;border-collapse:collapse;margin:14px 0;font-size:14.5px;}} th,td{{border:1px solid #E3E3E3;padding:8px 10px;text-align:left;}} thead th{{background:#FAFAFA;font-weight:800;}}
.note{{font-size:13px;color:#8A8A8A;}} img{{max-width:100%;display:block;}} ul{{padding-left:20px;}} li{{margin:8px 0;}}
</style>
</head>
<body>

<p><strong>12월 4일 공청회에서 제5차 국가철도망 구축계획(2026~2035) 신규 철도사업 75개, 103.6조 원이 공개됐습니다. 우리 동네 노선이 들어갔는지 권역별로 바로 찾아보실 수 있게 정리했어요.</strong></p>
<p style="color:#8A8A8A;font-size:13px;">브동산 · 철도 리포트 No.002 · 2026. 12. 5 (12월 4일 공청회 안, 확정 전)</p>
<h1>{NT}</h1>

{im('map-korea.png', '브동산 제작 개략도 — 사업 이름의 두 끝점을 이은 선이며 실제 노선이 아닙니다 · 경계 통계청 · © Mapbox © OpenStreetMap')}

<h2>1. 먼저 결론 — 권역별로 몇 개가 들어갔나</h2>
<p>공청회 발표 목록을 정리한 보도 기준으로 신규 사업을 브동산이 권역별로 나눠 봤어요. 두 권역에 걸친 사업은 한 권역에만 셌고, GTX-D·E·F는 한 건으로 셌어요. 75개 전체 세부 목록은 확정 고시 때 다시 확인이 필요해요.</p>
<table><thead><tr><th>권역</th><th>신규</th><th>대표 노선</th></tr></thead><tbody>{region_rows()}</tbody></table>
<p>아직 <b>공청회 안</b>이에요. 철도산업위원회 심의를 거쳐 연내 확정·고시될 예정이라, 그 사이에 노선이 빠지거나 더해질 수 있습니다.</p>

<h2>2. 국토부 보도자료부터 보면</h2>
{im('molit-release-p1.jpg', '자료: 국토교통부 보도자료(2026.12.2) 1쪽 화면 갈무리 · 공공누리 제1유형')}
<p>국토부는 공청회 이틀 전 보도자료에서 이번 계획의 방향을 세 가지로 밝혔어요.</p>
{ul(['신규 철도사업 투자를 크게 늘린다 — 신규 사업비 103.6조 원으로 4차 계획(약 43조 원)의 2.4배예요.',
     '5극3특 지방 주도 성장과 3대 메가프로젝트를 철도로 받친다 — 신규 사업비의 약 60%를 비수도권에 배정했다고 발표됐어요.',
     '전국 어디서나 철도 혜택을 고르게 — 고속철도망을 4×4에서 5×5 격자로 넓히는 방향이에요.'])}
<p>11월에는 약 11.4만 명이 참여한 국민 설문조사도 있었다고 해요.</p>

<h2>3. 수도권은 이렇게 달라져요</h2>
{im('map-metro.png', '브동산 제작 수도권 개략도 — GTX-D는 보도된 동서축을 개략으로, GTX-E·F와 경기남부광역철도는 경로 미공개라 지도에서 뺐어요')}
{im('molit-p42-map.jpg', '자료: 국토교통부·한국교통연구원 공청회 발표자료(2026.12.4) 42쪽 수도권 노선도 일부 — 빨간 선이 신규사업이에요')}
<h3>GTX와 광역급행</h3>
{ul(['GTX-D·E·F — D는 인천공항·김포에서 부천을 지나 강남권, 팔당·원주 방면으로 가는 동서축으로 보도됐어요.', '경기남부 광역철도', '서울 8호선 의정부 연장 · 고양은평선 일산 연장', '위례과천선 의왕 연장 · 광명시흥선'])}
{im('aerial-bucheon.jpg', '위성 © Mapbox © OpenStreetMap — 부천종합운동장 일대. 7호선·서해선·GTX-B에 GTX-D·F가 더해지는 환승역으로 거론돼요.')}
<h3>새 아파트가 들어서는 곳으로 — 지하철 연장</h3>
{ul(['서울 6호선 남양주 연장', '서울 2호선 신정지선 김포 연장', '위례신사선 하남 연장'])}
<p>고양신사선·제2경인선·신구로선·위례삼동선·일산선 연장·분당선 연장·신분당선(호매실~봉담)·인천 2호선 고양 연장·별내선 연장 9개는 4차에서 넘어온 이월 사업이에요.</p>
{im('aerial-namyangju.jpg', '위성 © Mapbox © OpenStreetMap — 남양주 덕소 일대(6호선 연장 방면, 역 위치는 아직 없어요)')}
{im('aerial-gimpo.jpg', '위성 © Mapbox © OpenStreetMap — 김포 고촌 일대(2호선 신정지선 연장 방면)')}
<h3>출퇴근 시간은 얼마나?</h3>
{im('chart-time.png', '브동산 제작 그래프 — 수치는 공청회 발표자료')}
{im('molit-p47-time.jpg', '자료: 국토교통부·한국교통연구원 공청회 발표자료(2026.12.4) 47쪽 — 수도권 통행시간 단축 예시')}
<p>부천에서 강남까지 55분이 18분으로, 인천에서 남양주까지 106분이 49분으로 줄어든다는 수치가 나왔어요. 송파~화성(66→36분), 김포~강동(78→35분), 양재~의왕(33→24분)도 함께 실렸어요. 의왕~천안 3복선화, 수서~평택 2복선화로 의왕~수원 구간 혼잡도는 120%에서 60%로 낮아진다고 해요.</p>

<h2>4. 지방은 이렇게 달라져요</h2>
<h3>충청 — {len(names('충청'))}개</h3>
<p>서산에서 천안·청주를 지나 울진까지 잇자는 <b>중부권 동서횡단철도</b>가 들어갔어요. CTX 서대전 연장, 고속철도 세종 연결선, 중부내륙선 감곡~충북혁신도시 지선, 대전~전주, 청주공항~김천도 신규예요.</p>
<h3>호남 — {len(names('호남'))}개</h3>
<p>전주는 대전~전주, 전주~김천의 끝점이 됐어요. 광주~화순 광역철도, 광주 신산업선, 전북권 광역철도, 논산~익산 고속화, 국가식품클러스터 인입선, 고흥 우주선이 함께 들어갔습니다.</p>
<h3>영남 — {len(names('영남'))}개</h3>
<p>가덕도신공항~울산(태화강) 광역철도, 동대구~창원~가덕도신공항 고속화, 녹산~진해 광역철도가 가덕도로 모여요. 대구경북신공항 쪽은 김천구미~신공항~의성, 신공항 광역철도 안동 연장, 통합신공항 순환 광역철도가 들어갔어요.</p>
{im('aerial-gadeok.jpg', '위성 © Mapbox © OpenStreetMap — 가덕도')}
<h3>강원 — {len(names('강원'))}개</h3>
<p>강원 남북을 잇는 <b>원주~춘천</b>, 그리고 평창정선선·태백영동선이 신규예요. 공청회 신규 목록에서 제주 노선은 보이지 않았어요.</p>
{im('aerial-wonju.jpg', '위성 © Mapbox © OpenStreetMap — 원주 혁신도시 일대')}

<h2>5. 이런 게 궁금하실 거예요</h2>
<p><b>Q. 우리 동네 노선이 없어요.</b><br>신규 75개와 별도로 '추가검토사업' 35개가 공개됐어요. 장래 추진 대상이라 이번 10년 계획의 신규 사업은 아니에요. 보도에 따르면 신천신림선, 대장홍대선 청라 연장, 의성~영덕선, KTX 파주 연장, 서울 3호선 양주 연장 등이 여기에 있어요.</p>
<p><b>Q. 계획에 들어가면 언제 타나요?</b><br>계획 반영은 첫 단계예요. 예비타당성조사, 기본계획, 설계, 착공을 거쳐야 해요. 4차에서 넘어온 이월 사업이 25개나 다시 실린 것도 그만큼 시간이 걸린다는 뜻이에요.</p>
<p><b>Q. 역은 어디에 생기나요?</b><br>지금 단계에서는 '어디와 어디를 잇는다'까지만 나와 있어요. 분양 광고의 '역 예정지' 문구는 확정 고시와 꼭 대조해 보세요.</p>

<h2>6. 정리</h2>
<p>이번 공청회 안은 수도권은 GTX와 지하철 연장으로 출퇴근 시간을 줄이고, 지방은 광역철도와 고속철도로 권역끼리 잇는 데 무게를 뒀어요. 확정 고시가 나오면 바뀐 점을 다시 정리해 드릴게요.</p>
<p>권역별 전체 사업 표와 분류는 브동산 홈페이지 글에 모아 두었어요.<br>👉 <a href="https://www.brandongsan.com/posts/{SLUG}.html">https://www.brandongsan.com/posts/{SLUG}.html</a></p>
<p class="note">이 글은 국토교통부 보도자료(2026.12.2)와 12월 4일 공청회 발표(보도 기준)를 정리한 정보 글이에요. 확정 전 계획이며 투자 권유가 아닙니다. 지도는 브동산이 그린 개략도로 실제 노선이 아니에요.</p>
</body></html>
'''
    out = os.path.join(ROOT, 'naver-html', SLUG + '.html')
    open(out, 'w', encoding='utf8').write(h); print(out)

if __name__ == '__main__':
    build()
