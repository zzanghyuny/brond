# -*- coding: utf-8 -*-
"""네이버 원고 2편 생성 후 표를 PNG로 변환한다.
  python3 build_naver.py   → naver-html/banpo-dh-classtre-confirmed.html, naver-html/bunsangje-price-history.html"""
import os, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE = 'https://www.brandongsan.com/posts/images/'
SP = '<p> </p><p> </p><p> </p>'

def im(slug, f, alt, cap=None, auto=False):
    h = f'<img src="{BASE}{slug}/{f}" alt="{alt}" style="width:100%;{"height:auto;" if auto else ""}display:block;">'
    if cap: h += f'\n<p class="note">{cap}</p>'
    return h + '\n'

import re
def fix2(body):
    def f(m):
        t=m.group(0)
        th=re.search(r'<thead>.*?</thead>',t,flags=re.S)
        if th and len(re.findall(r'<th>',th.group(0)))==2:
            t=t.replace(th.group(0),'')
            t=re.sub(r'<th>(.*?)</th>',r'<td>\1</td>',t,flags=re.S)
        return t
    return re.sub(r'<table>.*?</table>',f,body,flags=re.S)

def wrap(slug, title, cat, tags, cover, body):
    body=fix2(body)
    return f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<!--
slug: {slug}
title: {title}
category: 부동산
naver_category: {cat}
tags: {tags}
cover_candidates: {cover}
-->
<title>{title} — 네이버 블로그 복사용</title>
<style>body{{max-width:700px;margin:0 auto;padding:16px;font-family:'Nanum Gothic',sans-serif;line-height:1.8}}.note{{font-size:13px;color:#8A8A8A}}table{{width:100%;border-collapse:collapse}}th,td{{border:1px solid #E3E3E3;padding:8px;text-align:left}}</style>
</head>

<body>
{body}
</body></html>
'''

def h2(t): return f'{SP}<h2><b><span style="font-size:20px;">{t}</span></b></h2>\n<p> </p>'

# ================= 1. 반포124 확정가 원고 =================
S = 'banpo-dh-classtre'
units = [('59A','59.98','unit-59a'),('59B','59.99','unit-59b'),('80B','80.62','unit-80b'),('80A','80.72','unit-80a'),('84B','84.99','unit-84b'),('84A','84.98','unit-84a'),('99A','99.98','unit-99a'),('114B','114.97','unit-114b'),('114A','114.92','unit-114a'),('130A','130.96','unit-130a'),('130C','130.89','unit-130c')]
ub = ''
for n,(t,a,f) in enumerate(units,1):
    c = f'이미지 {n:02d} · {t} · 전용 {a}㎡ 평면도 · 서울시 정비사업 정보몽땅(조합 공개)'
    ub += im(S, f + '.jpg', c, c, True)
b1 = f'''<p><strong>서울 서초구 반포동 디에이치 반포124의 일반분양가가 3.3㎡당 9,768만원으로 확정됐습니다. 5,007세대 중 1,801세대를 일반분양하고, 전용 84㎡는 약 33.2억 원입니다. 브동산 분석 적정가격은 57.28억 원이라 예상 프리미엄은 +24.07억입니다.</strong></p><p style="color:#8A8A8A;font-size:13px;">브동산 · 청약 언박싱 No.055 · 2026. 12. 5 (12월 4일 분양가 확정 기준)</p>
<h1>디에이치 반포124 | 분양가 3.3㎡당 9,768만원 확정, 84㎡ 약 33.2억, 브동산 적정가 57.3억 예상 프리미엄 +24.07억</h1>
{h2('1. 결론부터 — 예상 프리미엄은 +24.07억')}
<p>어제(12월 4일) 서초구 분양가심사위원회가 재심의에서 분양가를 정했습니다. 조합이 1억 원 이상을 요구하고 심의위원은 9,000만 원 이하를 말했는데, 1억 원 선을 조금 밑도는 값으로 정리됐습니다.</p>
{im(S,'chart-confirmed.png','확정 분양가 33.21억과 브동산 적정가격 57.28억, 예상 프리미엄 +24.07억 그래프','비교단지 2곳의 보정가격 평균이 브동산 분석 적정가격. 분양가는 3.3㎡당 9,768만원에 약 34평을 가정한 추정이며 전용 84㎡ 총액 기준.')}
<p><b>예상 프리미엄은 +24.07억이고, 브동산 판정은 저평가입니다.</b></p>
{im(S,'cover.jpg','현대건설 공식 홈페이지 디에이치 반포 124 조감 이미지','현대건설 공식 홈페이지 — 디에이치 반포 124(구 디에이치 클래스트) 조감 이미지. 단지명 변경 전 게시본이라 실제와 차이가 있을 수 있습니다.')}
<table><thead><tr><th>구분</th><th>내용</th></tr></thead><tbody>
<tr><th>위치</th><td>서울 서초구 반포동 810번지 일원 (반포주공1단지 1·2·4주구)</td></tr>
<tr><th>규모</th><td>지하 5층~지상 35층, 50개 동, 5,007세대 · 일반분양 1,801세대</td></tr>
<tr><th>분양가</th><td>3.3㎡당 9,768만원 확정 (직전 최고 트리니원 8,484만원보다 15.1% 높음) · 84㎡ 약 33.2억(추정)</td></tr>
<tr><th>일정</th><td>입주자모집공고 12월 17일 · 특별공급 12월 28일 · 당첨자 발표 1월 7일 · 입주 내년 11월 (보도 기준, 서초구청 협의 후 확정)</td></tr>
<tr><th>시공</th><td>현대건설 (분양가상한제 적용)</td></tr>
<tr><th>주의</th><td>84㎡ 금액은 공고 전 추정입니다. 전매제한·실거주 의무는 공고에서 확정됩니다.</td></tr>
</tbody></table>
<p class="note">출처: 뉴스핌·MTN·뉴스1·시사저널·서울경제 보도(2026.12.4), 브동산 정리</p>
{h2('2. 왜 이 가격이 나왔을까 — 입지와 가격 비교')}
<h3>입지</h3>
<p>한강변 반포주공1단지 안에서도 1·2·4주구는 바로 옆 3주구(트리니원)와 같은 생활권입니다. 비교단지는 서초구 2016년 이후 준공·500세대 이상 단지를 KB 시세로 훑어, SITE에서 가까운 두 곳(트리니원·원베일리)을 골랐습니다.</p>
{im(S,'chart-map-naver.png','디에이치 반포124 위치 개략도','SITE·비교단지·주변 역과 학교의 상대 위치를 나타낸 브동산 자체 제작 개략도. 축척과 거리는 실제와 다릅니다.')}
{im(S,'map-sat.jpg','반포 일대 위성사진 — 디에이치 반포124와 주변 신축 단지','지도: Mapbox 위성사진에 브동산이 단지 위치를 표시했습니다(개략). © Mapbox © OpenStreetMap')}
{im(S,'chart-a-score.png','디에이치 반포124 평점 비교표: 입지·브랜드·상품성·종합평점','입지 40점·브랜드 20점·상품성 40점, 100점 만점 기준 브동산 모형 자체 산정.')}
<h3>보정가격과 적정가격</h3>
<table><thead><tr><th>비교단지</th><th>KB 일반가</th><th>보정가격</th></tr></thead><tbody>
<tr><th>반포래미안트리니원 (2026.08 입주 · 2,091세대)</th><td>51.00억</td><td>53.61억</td></tr>
<tr><th>래미안원베일리 (2023.08 입주 · 2,990세대)</th><td>59.50억</td><td>60.95억</td></tr>
<tr><th>브동산 적정가격 (평균)</th><td>-</td><td><b>57.28억</b></td></tr>
</tbody></table>
<p>트리니원은 입주 1년 4개월차, 원베일리는 4년 4개월차로 연식을 보정했고, 실거래는 KB보다 높게 보도돼 왔습니다.</p>
<p class="note">출처: KB부동산 일반거래가(2026.11.20), 분양가 심의 관련 언론 보도(2026.12.4)</p>
{h2('3. 브동산 한줄평')}
<p><b>분양가상한제 역대 최고가라도 적정가격보다 24억 원 낮은 자리입니다.</b></p>
<p>다만 84㎡ 33억 원대 현금 동원력이 먼저입니다. 분양가가 25억 원을 넘으면 잔금 대출 한도가 크게 줄어든다는 보도가 있습니다.</p>
{h2('4. 지역 최근 분양단지')}
<table><thead><tr><th>단지</th><th>공고 기준</th><th>분양가</th></tr></thead><tbody>
<tr><th>래미안 트리니원 (반포 3주구)</th><td>2025.10</td><td>84㎡ 평균 26.64억 (상한제)</td></tr>
<tr><th>아크로 드 서초 (서초동)</th><td>2026.03</td><td>59㎡ 평균 18.12억</td></tr>
<tr><th>디에이치 신반포에스테라 (잠원동)</th><td>2026.10</td><td>84㎡ 입찰기준가 평균 43.06억</td></tr>
<tr><th><b>디에이치 반포124</b></th><td>2026.12 예정</td><td><b>84㎡ 약 33.2억 (추정)</b></td></tr>
</tbody></table>
<p>바로 옆 3주구는 1년 전 84㎡ 26.64억이었습니다. 신반포에스테라는 최고가 입찰 방식이라 상한제 가격과 성격이 다릅니다.</p>
{h2('5. 분양 사이트 자료로 한 번에 보기')}
<p><b>브동산 한줄평: 24억 원짜리 저평가, 문제는 현금입니다.</b></p>
<p> </p>
{ub}<h3>정리</h3>
<table><thead><tr><th>타입</th><th>일반분양 세대</th><th>분양가</th></tr></thead><tbody>
<tr><th>59㎡</th><td>281</td><td>공고 후</td></tr><tr><th>80㎡</th><td>23</td><td>공고 후</td></tr><tr><th>84㎡</th><td>1,358</td><td>약 33.2억(추정)</td></tr><tr><th>99㎡</th><td>82</td><td>공고 후</td></tr><tr><th>114㎡</th><td>44</td><td>공고 후</td></tr><tr><th>130㎡</th><td>44</td><td>공고 후</td></tr>
</tbody></table>
<p>세대수는 1,832세대로 보도됐을 때 구성입니다. 84㎡가 74%라 가점 높은 실수요가 몰릴 가능성이 큽니다. 공식 분양 홈페이지와 견본주택은 아직 공개되지 않았습니다.</p>
{h2('6. 결론')}
<table><thead><tr><th>구분</th><th>날짜</th></tr></thead><tbody>
<tr><th>분양가 재심의</th><td>12월 4일 완료 (3.3㎡당 9,768만원)</td></tr>
<tr><th>입주자모집공고</th><td>12월 17일 예정</td></tr>
<tr><th>특별공급</th><td>12월 28일 예정</td></tr>
<tr><th>당첨자 발표</th><td>내년 1월 7일 예정</td></tr>
</tbody></table>
<p><b>상한제 최고가여도 시세와의 간격은 24억 원, 필요한 것은 점수보다 33억 원입니다.</b></p>
<p>공고가 나오면 타입별 분양가로 예상 프리미엄을 다시 계산합니다. 3.3㎡당 가격이 어떻게 여기까지 왔는지는 <a href='https://www.brandongsan.com/posts/bunsangje-price-history.html'>분양가상한제 가격 역사</a>에서 정리했습니다.</p>
<p>자세한 평가표와 적정가격 산출 과정은 <a href='https://www.brandongsan.com/posts/banpo-dh-classtre.html'>브동산 홈페이지</a>에서 확인하실 수 있습니다.</p>
<p class="note">본 글은 정보 제공용이며 투자 권유가 아닙니다. 청약 전 입주자모집공고문을 꼭 확인하세요.</p>
'''
open(f'{ROOT}/naver-html/banpo-dh-classtre-confirmed.html','w',encoding='utf-8').write(
 wrap(S,'디에이치 반포124 | 분양가 3.3㎡당 9,768만원 확정, 84㎡ 약 33.2억, 브동산 적정가 57.3억 예상 프리미엄 +24.07억','부동산이야기',
 '디에이치반포124,반포주공1단지,분양가확정,분양가상한제,반포,서초구,현대건설,서울청약,래미안원베일리,반포래미안트리니원,예상프리미엄,청약,부동산정보','chart-map-naver.png (대표사진 = 입지 개략도)',b1))

# ================= 2. 분상제 가격 역사 원고 =================
S2 = 'bunsangje-price-history'
b2 = f'''<p><strong>분양가상한제 적용 아파트의 최고 분양가는 2021년 1월 래미안 원베일리의 3.3㎡당 5,669만 원에서 시작해, 12월 4일 디에이치 반포124의 9,768만 원까지 다섯 번 경신됐습니다. 약 6년 만에 72% 오른 셈입니다.</strong></p><p style="color:#8A8A8A;font-size:13px;">브동산 · 정보 리포트 No.001 · 2026. 12. 5</p>
<h1>분양가상한제 역대 최고가 계보 | 원베일리 5,669만 원에서 디에이치 반포124 9,768만 원까지</h1>
{h2('1. 한눈에 보는 최고가 기록 여섯 개')}
<p>분양가를 눌러 놓는 제도인데 최고가 기록은 계속 올라갔습니다. 아래 그래프는 기록이 바뀐 순간만 이어 그린 것입니다.</p>
{im(S2,'chart-record-history.png','분양가상한제 역대 최고가 계보: 원베일리 5,669만, 메이플자이 6,705만, 원펜타스 6,737만, 청담르엘 7,209만, 트리니원 8,484만, 반포124 9,768만','그래프: 브동산 작성 — 언론 보도의 분양가 결정액(3.3㎡당) 기준')}
<table><thead><tr><th>시점</th><th>단지</th><th>3.3㎡당</th></tr></thead><tbody>
<tr><th>2021.1</th><td>래미안 원베일리 (반포)</td><td>5,669만</td></tr>
<tr><th>2023.12</th><td>메이플자이 (잠원)</td><td>6,705만</td></tr>
<tr><th>2024.6</th><td>래미안 원펜타스 (반포)</td><td>6,737만</td></tr>
<tr><th>2024.8</th><td>청담르엘 (청담)</td><td>7,209만</td></tr>
<tr><th>2025.9</th><td>래미안 트리니원 (반포)</td><td>8,484만</td></tr>
<tr><th><b>2026.12</b></th><td><b>디에이치 반포124 (반포)</b></td><td><b>9,768만</b></td></tr>
</tbody></table>
<p>여섯 곳 중 다섯이 반포·잠원, 한 곳이 청담입니다. 직전 기록 대비로는 +18.3% → +0.5% → +7.0% → +17.7% → +15.1% 순입니다.</p>
<p class="note">출처: 한경 매거진·서울경제·비즈한국·경향신문·SBS Biz·뉴스핌·MTN 등 보도, 브동산 정리</p>
{h2('2. 반포 한 동네에서 기록이 네 번 났다')}
<p>지도로 보면 이유가 보입니다. 원베일리, 원펜타스, 트리니원, 그리고 이번 반포124가 모두 한 화면에 들어옵니다. 같은 반포주공1단지에서도 3주구(트리니원)는 8,484만 원, 1·2·4주구는 9,768만 원으로 1년 사이 15%가 벌어졌습니다.</p>
{im(S2,'map-banpo-sat.jpg','반포 일대 위성사진과 상한제 최고가 단지 위치','지도: Mapbox 위성사진에 브동산이 단지 위치를 표시했습니다(개략). © Mapbox © OpenStreetMap')}
<p>원펜타스 때는 기록이 거의 제자리였습니다(6,705만 → 6,737만). 당시 심의에서 3년 전에 받은 택지비 감정평가(3.3㎡당 4,169만 원)가 적용됐기 때문입니다. 조합이 신청한 7,500만 원 안팎보다 한참 낮게 결정됐습니다.</p>
{h2('3. 84㎡ 총액으로 바꿔 보면')}
<p>3.3㎡당 가격은 직관적이지 않으니 국민평형 전용 84㎡로 바꿔 보겠습니다.</p>
<table><thead><tr><th>단지</th><th>84㎡ 분양가</th></tr></thead><tbody>
<tr><th>래미안 원펜타스 (2024.6)</th><td>최고 23.3억</td></tr>
<tr><th>래미안 트리니원 (2025.9)</th><td>평균 26.64억 (공고 기준)</td></tr>
<tr><th><b>디에이치 반포124 (2026.12)</b></th><td><b>약 33.2억 (3.3㎡당 9,768만 × 약 34평 가정)</b></td></tr>
</tbody></table>
<p>세 금액은 최고가·평균·추정으로 기준이 다릅니다. 그래도 25억 원을 넘으면 잔금 시점 대출이 크게 제한된다는 보도가 있어, 가격이 오를수록 청약의 문턱이 점수에서 현금으로 옮겨 갑니다.</p>
{h2('4. 상한제 가격은 어떻게 계산될까')}
<p>쉽게 말해 세 가지를 더합니다. 땅값(택지비), 표준 건축비(기본형건축비), 그리고 추가 비용(가산비)입니다.</p>
<table><thead><tr><th>항목</th><th>설명</th></tr></thead><tbody>
<tr><th>택지비</th><td>감정평가로 결정. 평가 시점에 따라 크게 달라짐</td></tr>
<tr><th>기본형건축비</th><td>국토교통부가 연 2회 정기 고시, 물가가 크게 오르면 추가 고시</td></tr>
<tr><th>가산비</th><td>기본형 밖의 추가 비용. 심의에서 인정 범위가 쟁점</td></tr>
</tbody></table>
<p>이번 반포124 심의에서도 학교용지 확보·조성 비용 같은 가산비를 얼마나 인정하느냐를 두고 의견이 갈렸다고 보도됐습니다. 조합은 3.3㎡당 1억 100만 원을, 심의위원은 8,000만 원대를 말했고 결국 그 사이에서 정해졌습니다.</p>
{h2('5. 제도는 어떻게 흘러왔나')}
<table><thead><tr><th>시기</th><th>일</th></tr></thead><tbody>
<tr><th>1977</th><td>정부가 처음 분양가를 규제(분양상한가)</td></tr>
<tr><th>2007.9</th><td>민간택지 공동주택까지 상한제 확대</td></tr>
<tr><th>2015.4</th><td>민간택지 상한제를 사실상 폐지</td></tr>
<tr><th>2019.11</th><td>서울 일부 지역 지정으로 부활</td></tr>
<tr><th>2020.7</th><td>유예 종료, 민간택지 상한제 본격 시행</td></tr>
</tbody></table>
<p class="note">출처: YTN(2019.8), 경향신문(2020.8), 한국경제 용어사전, 비즈워치(2020.7). 시행일이 보도마다 7월 29일·30일로 달라 '2020년 7월'로 적었습니다.</p>
{h2('6. 정리')}
<p><b>상한제 최고가는 시세와 함께 움직였고, 다음 기록은 아직 알 수 없습니다.</b></p>
<p>분양가가 확정될 때마다 이 글의 계보를 이어서 업데이트합니다.</p>
<p>반포124가 시세와 비교해 어느 자리인지는 <a href='https://www.brandongsan.com/posts/banpo-dh-classtre.html'>디에이치 반포124 적정가 분석</a>에서, 전체 계보와 제도 연표는 <a href='https://www.brandongsan.com/posts/bunsangje-price-history.html'>브동산 홈페이지</a>에서 확인하실 수 있습니다.</p>
<p class="note">본 글은 정보 제공용이며 투자 권유가 아닙니다. 가격은 결정·확정 시점의 보도 금액입니다.</p>
'''
open(f'{ROOT}/naver-html/bunsangje-price-history.html','w',encoding='utf-8').write(
 wrap(S2,'분양가상한제 역대 최고가 계보 | 원베일리 5,669만 원에서 디에이치 반포124 9,768만 원까지','부동산정보',
 '분양가상한제,분상제,역대최고분양가,디에이치반포124,래미안트리니원,래미안원펜타스,메이플자이,청담르엘,래미안원베일리,반포,분양가심사위원회,분양가,부동산정보','chart-record-history.png',b2))
print('written')
