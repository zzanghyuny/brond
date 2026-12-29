# -*- coding: utf-8 -*-
import os, sys, re, html, difflib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib'))
from paths import WORK as WK, REPO
TITLE = '코스트코는 왜 입장료부터 받을까요? | 회비가 영업이익의 절반인 이중요금의 비밀'
IMG = '01_네이버원고-이미지/'
TAGS = '코스트코,코스트코멤버십,코스트코연회비,연회비인상,이중요금,멤버십,갱신율,매몰비용,소비심리,행동경제학,브랜드마케팅,창고형마트,브동산,BRANDINSIGHT'
def img(f, alt): return f'<p><img src="{IMG}{f}" alt="{alt}" style="width:100%;display:block;"></p>'
def cap(t): return f'<p style="font-size:13px;color:#8A8A8A;text-align:center">{t}</p>'
B = []
B.append('<p><b>물건을 사기도 전에 돈부터 내야 들어갈 수 있는 가게가 있어요. 그런데도 회원들은 매년 다시 돈을 내고 들어가요. 그 입장료가 가게 이익의 절반쯤을 차지한다면, 코스트코는 무엇을 파는 회사일까요?</b></p>')
B.append('<p style="color:#8A8A8A;font-size:13px">브동산 · BRAND INSIGHT EP.06 · 2026. 12. 30</p>')
B.append(f'<h1>{TITLE}</h1>')
B.append(img('01_대표사진.jpg', '미국 코스트코 창고형 매장 내부'))
B.append(cap('사진: BrokenSphere, 위키미디어 공용(CC BY-SA 3.0)'))
B.append('<p>오늘은 코스트코 연회비 이야기를 해 볼게요. 한국에서 연회비를 올린 뒤에 어떤 일이 있었는지부터 보고, 그다음에 미국 숫자와 경제학 이론으로 넓혀 갈게요.</p>')
B.append('<h2>먼저 결론 세 줄</h2>')
B.append('<p>① 코스트코의 멤버십 수수료 수익은 영업이익의 약 50.6%예요. 다만 단순한 나눗셈이라 회비가 전부 이익이라는 뜻은 아니에요.<br>② 입장권과 이용권을 따로 받는 이중요금 구조로 설명할 수 있어요. 이건 브동산의 해석이에요.<br>③ 부동산의 분양가도 한 번에 내는 고정 요금이니, 입주 뒤에 계속 내는 돈까지 같이 봐야 해요.</p>')
B.append('<h2>1. 한국에서 연회비를 올렸더니</h2>')
B.append(img('02_한국연회비.png', '코스트코코리아 연회비 인상 전후: 골드스타 38,500원에서 43,000원 등'))
B.append('<p>코스트코코리아는 2025년 5월 1일 연회비를 올렸어요. SBS Biz 보도에 따르면 골드스타는 38,500원에서 43,000원으로 약 11.7%, 비즈니스는 33,000원에서 38,000원으로 약 15.2%, 이그제큐티브는 80,000원에서 86,000원으로 올랐어요.</p>')
B.append('<p>그런데 세계일보는 감사보고서를 인용해, 2026회계연도 매출이 8조179억 원으로 9.5% 늘고 영업이익은 3,149억 원으로 23.7% 늘었다고 전했어요. 연회비 등이 들어가는 기타영업수익도 1,871억 원으로 12.9% 늘었고요.</p>')
B.append('<p>여기서 주의할 점이 있어요. 한국 갱신율이 90%에 가깝다는 보도가 있지만 회사가 확인한 숫자가 아닌 추정이에요. 확인되는 건 인상 뒤에도 매출과 이익이 늘었다는 결과까지고, 회비를 올려도 회원이 떠나지 않는다는 직접 증거는 아니에요.</p>')
B.append('<h2>2. 미국도 7년 만에 올렸어요</h2>')
B.append('<p>미국은 2024년 9월 1일에 일반 회원이 60달러에서 65달러로, 이그제큐티브 회원이 120달러에서 130달러로 올랐어요. 2017년 이후 7년 만의 인상이었다고 CBS News와 Axios, Kiplinger가 전했어요.</p>')
B.append('<h2>3. 회비가 이익의 절반이라고요?</h2>')
B.append(img('03_수수료비중.png', '코스트코 영업이익 116.85억 달러 중 멤버십 수수료 59.07억 달러, 약 50.6%'))
B.append('<p>코스트코 2026회계연도(2026년 8월 30일 종료) 연차보고서를 요약한 보도에서 숫자를 가져왔어요. 멤버십 수수료 수익은 59.07억 달러로 전년 53.23억 달러보다 약 11% 늘었고, 영업이익은 116.85억 달러예요. 나누면 약 50.6%가 나와요.</p>')
B.append('<p>회원도 늘었어요. 유료 회원은 8,100만 명에서 8,410만 명이 됐고, 갱신율은 미국·캐나다 92.3%, 전 세계 89.8%예요. 이그제큐티브 회원 4,230만 명이 순매출의 약 75.2%를 차지한다는 요약도 있어요.</p>')
B.append('<p>이 숫자들은 10-K 원문을 직접 열어 확인하지 못하고 요약 보도를 근거로 했어요. 회사가 회원 관리 비용을 따로 공개하지 않아서 회비가 거의 다 이익이라고도 말할 수 없고요. 갱신율이 높다고 해서 가격이 싸서 갱신한다는 인과가 증명되는 것도 아니에요.</p>')
B.append('<h2>4. 상품값을 낮게 눌러 둔 가게</h2>')
B.append(img('05_푸드코너.jpg', '카트를 밀며 푸드 코너 앞을 지나는 사람들로 붐비는 창고형 매장'))
B.append(cap('사진: 玄史生, 위키미디어 공용(CC0) · 대만 내후 코스트코 1층 식품 코너'))
B.append('<p>이코노미스트는 2025년 2월 26일 기사에서 코스트코코리아의 매장당 상품 수가 약 4,000개로 일반 대형마트의 10분의 1쯤이라고 전했어요. 상품 마진율은 코스트코 15.1%, 이마트 26.9%로 비교했고요.</p>')
B.append('<p>마진을 낮게 두면 물건 값은 싸지지만 상품만 팔아서는 이익이 얇아져요. 그 빈틈을 회비가 메운다고 볼 수 있어요. 회비는 재고가 없고, 방문 횟수와 상관없이 먼저 들어오는 돈이거든요.</p>')
B.append('<h2>5. 이중요금, 놀이공원 입장권과 같은 구조</h2>')
B.append(img('04_이중요금.png', '이중요금 개념도: 고정 요금(연회비)과 사용 요금(물건값)'))
B.append('<p>경제학에서는 이런 가격 방식을 이중요금(two-part tariff)이라고 불러요. 먼저 고정 요금을 받고, 쓴 만큼 사용 요금을 또 받는 방식이에요. 월터 오이가 1971년 『쿼털리 저널 오브 이코노믹스』 85권 1호에 실린 「디즈니랜드의 딜레마」에서 놀이공원 입장권과 놀이기구 이용권을 예로 분석했어요.</p>')
B.append('<p>코스트코에 겹치면 연회비는 입장권, 물건 구매는 이용권이에요. 다만 오이의 이론은 독점 기업을 가정해요. 경쟁이 있는 실제 소매 시장에 그대로 맞는다고 보긴 어렵고, 코스트코가 이 논문을 따라 설계했다는 증거도 아니에요.</p>')
B.append('<h2>6. 먼저 낸 돈은 행동을 바꿔요</h2>')
B.append('<p>드라젠 프렐렉과 조지 로웬스타인은 1998년 『마케팅 사이언스』 17권 1호에서, 이미 값을 치른 소비는 공짜처럼 즐길 수 있다고 설명했어요. 쓴 만큼 내는 방식보다 정액 요금제를 편하게 느끼는 경향도 예측했고요.</p>')
B.append('<p>할 아크스와 캐서린 블러머는 1985년 『조직 행동과 인간 의사결정 과정』 35권에서 매몰비용 효과를 보였어요. 이미 투자한 게 있으면 그 일을 계속하려는 경향이 커지고, 낭비하는 사람으로 보이기 싫은 마음이 그 근거로 제시됐어요.</p>')
B.append('<p>그래서 회비를 먼저 낸 회원은 장을 볼 때 입장료를 따로 느끼지 않고, 본전을 뽑으려면 자주 가야 한다고 생각하기 쉬워요. 이것도 브동산의 해석이에요. 두 연구가 코스트코 회원을 직접 조사한 건 아니거든요.</p>')
B.append('<h2>7. 입장료에도 그림자는 있어요</h2>')
B.append('<p>회비를 올릴 때마다 싸다는 기대도 같이 올라가요. 그 기대를 지키려면 매장 가격이 약속을 지켜야 해요. 상위 등급 회원에게 매출이 쏠려 있다면 그분들의 이탈이 실적에 주는 영향도 클 거예요. 필요한 만큼만 사는 사람에게는 회비가 순비용이 되기도 하고요.</p>')
B.append('<h2>8. 집을 볼 때는 어떨까요</h2>')
B.append('<p>부동산에도 비슷한 구조가 있어요. 분양가는 한 번에 내는 큰 고정 요금이고, 입주하면 관리비, 취득세, 대출 이자 같은 사용 요금이 따라와요. 분양가만 싸 보여도 입주 뒤 고정비가 쌓일 수 있다는 뜻이에요. 다만 이 연결은 브동산의 해석이고, 부동산에서 이중요금을 확인한 연구가 있는 건 아니에요.</p>')
B.append('<p>청약을 볼 때 분양가 옆에 입주 뒤 계속 내는 돈을 적어 두세요. 이미 계약금을 냈다는 이유로 조건이 나빠져도 밀고 가는 마음도 조심하고요. 분양가가 적정한지는 비교단지와 시세로 다시 확인하는 쪽이 안전해요.</p>')
B.append('<h2>마무리 질문</h2>')
B.append('<p>여러분은 회원제 가게의 연회비가 올랐을 때, 계속 낼지 말지 무엇을 보고 정하시나요? 댓글로 나눠 주세요.</p>')
B.append('<h2>원문과 출처</h2>')
B.append('<p>참고 문헌 링크와 사진 출처를 모두 담은 원문은 브동산 웹사이트에 정리해 두었어요.</p>')
B.append('<p><b>브동산 BRAND INSIGHT — 원문 보기</b><br>https://www.brandongsan.com/posts/brand-insight-06-costco-membership.html</p>')
B.append('<p style="font-size:13px;color:#8A8A8A">주요 출처: Oi(1971) Quarterly Journal of Economics 85(1) · Prelec &amp; Loewenstein(1998) Marketing Science 17(1) · Arkes &amp; Blumer(1985) OBHDP 35(1) · 코스트코 FY2026 10-K 요약 보도 · SBS Biz(2025.2.3·4.25) · 이코노미스트(2025.2.26) · 세계일보(2026.11.19) · CBS News · Axios · Kiplinger</p>')
B.append('<p style="font-size:13px;color:#8A8A8A">사진: 위키미디어 공용 — BrokenSphere(CC BY-SA 3.0), 玄史生(CC0) · 그래프·그림: 브동산 자체 제작</p>')
B.append('<p style="font-size:13px;color:#8A8A8A">이 글은 공개된 연구·보도를 정리한 분석이에요. 언급한 브랜드와 제휴·협찬 관계가 없고, 특정 상품 구매나 투자를 권하지 않아요.</p>')
head = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<!--
slug: brand-insight-06-costco-membership
title: {TITLE}
category: 브랜드
naver_category: 브랜드이야기
tags: {TAGS}
cover_candidates: 01_네이버원고-이미지/01_대표사진.jpg (대표사진 = 코스트코 매장 내부 사진, 직접 업로드)
images: 01_네이버원고-이미지/01~05 (본문 순서대로 번호)
font: 나눔고딕
basis: 사이트 원문을 바탕으로 순서와 표현을 절반 이상 바꾼 네이버판(Paul 2026-12-01 지시)
-->
<title>{TITLE} — 네이버 블로그 복사용</title>
<style>
body{{font-family:'NanumGothic','Nanum Gothic','나눔고딕',sans-serif;line-height:1.9;font-size:16px;color:#111;max-width:720px;margin:0 auto;padding:24px;}}
h1{{font-size:24px;line-height:1.5;}} h2{{font-size:19px;font-weight:800;margin-top:48px;}}
img{{max-width:100%;display:block;margin:0 auto;}}
</style>
</head>
<body>

'''
out = head + '\n'.join(B) + '\n\n</body></html>\n'
d = os.path.join(WK, 'naver'); os.makedirs(d, exist_ok=True)
open(d + '/01_네이버원고.html', 'w', encoding='utf-8').write(out)
# 검증
def txt(s):
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S); s = re.sub(r'<(script|style|head)[^>]*>.*?</\1>', '', s, flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', ' ', s))
site = open(os.path.join(REPO, 'posts/brand-insight-06-costco-membership.html'), encoding='utf-8').read()
site = site[site.find('<div class="top-eyebrow">'):]
a, b = txt(site), txt(out)
sent = lambda t: [x.strip() for x in re.split(r'(?<=[.?!])\s+|\n', t) if len(x.strip()) > 15]
sa, sb = sent(a), sent(b)
sim = [max(difflib.SequenceMatcher(None, x, y).ratio() for y in sa) for x in sb]
print('naver 문장', len(sb), '평균 최대유사도 %.2f' % (sum(sim) / len(sim)), '0.7이상 문장', sum(1 for v in sim if v >= .7))
print('전체 유사도 %.2f' % difflib.SequenceMatcher(None, a, b, autojunk=False).quick_ratio())
nums = set(re.findall(r'\d[\d,\.]*\d|\d', b)); na = set(re.findall(r'\d[\d,\.]*\d|\d', a + open(HERE + '/research.md', encoding='utf-8').read()))
print('사이트·리서치에 없는 숫자:', sorted(n for n in nums if n not in na))
print('일반 글자수', len(re.sub(r'\s', '', b)))
