# -*- coding: utf-8 -*-
"""비트코인 급락 × 부동산 자금 계획 정보 글 — 사이트 글 + 네이버 원고 생성.
수치는 출처와 기준 시점을 본문에 함께 적는다. 현재 시세가 아니라 시점별 시세다."""
import os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SLUG = 'crypto-realestate-2026-12'
TITLE = '전국 - 비트코인 고점 대비 59% 하락, 부동산 자금 계획은 이렇게 점검해 보자'
DESC = '2025년 10월 사상 최고가(12만6천달러대) 이후 2026년 12월 초 5만달러대까지 밀린 비트코인 급락 흐름을 정리하고, 같은 자금을 부동산 청약·분양에 묶을 때 확인할 항목을 정리했다.'
IMG = f'images/crypto-realestate/'

def build():
    src = open(os.path.join(ROOT, 'posts', 'bunsangje-price-history.html'), encoding='utf8').read()
    head = src[:src.find('<body')]
    head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="https://www.brandongsan.com/posts/{SLUG}.html">', head)
    head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, flags=re.S)
    head = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{DESC}">', head)
    body = f'''<body>
<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/realestate.html">☰ 목록</a></div></div>
<div class="wrap">
<div class="titleblock"><h1>{TITLE}</h1><p class="subline">비트코인 사상 최고가 대비 약 59% 하락(2026.12.4 기준) · 같은 자금을 청약에 묶었을 때 점검할 것</p></div>
<div class="byline"><span class="avatar">브</span><span class="who">브동산</span><span class="dot">·</span><span class="when">2026. 12. 6</span><span class="tag">정보 리포트 No.002</span></div>
</div>
<div class="hairline"></div>
<div class="wrap content">
<div class="cover"><img src="{IMG}chart-btc-drawdown.png" alt="비트코인 사상 최고가 대비 하락 막대 그래프" style="width:100%;display:block;"></div>
<div class="cover-cap">그래프: 브동산 작성. 2025년 10월 6일 사상 최고가, 2026년 12월 3일과 4일 KST 시세. 시점별 시세이며 현재가가 아니다.</div>

<section id="s1"><h2>1. 핵심 요약 — 고점에서 절반 아래로</h2>
<p class="lede">연합뉴스는 2025년 10월 6일 비트코인이 코인베이스 기준 12만6,279.63달러로 사상 최고가를 썼다고 보도했다. 토큰포스트마켓의 12월 4일 KST 04시 59분 시세는 5만1,345.60달러였다. 최고가 대비 약 59% 낮은 수준이다.</p>
<dl class="summary-brief" aria-label="핵심 정보">
<div><dt>01 · 고점</dt><dd>2025.10.6 코인베이스 기준 <strong>12만6,279.63달러</strong>(연합뉴스).</dd></div>
<div><dt>02 · 최근 저점권</dt><dd>2026.12.3 KST 00시 02분 <strong>59,438.87달러</strong>, 12.4 KST 04시 59분 <strong>51,345.60달러</strong>(토큰포스트마켓).</dd></div>
<div><dt>03 · 하락률</dt><dd>블록미디어는 12월 4일 종가가 5만1,850달러이고 고점 대비 약 59%라고 전했다. 종가 기준으로는 2024년 2월 이후 최저다.</dd></div>
<div><dt>04 · 11월</dt><dd>11월 한 달 24% 하락해 2022년 6월 이후 최악의 달이 됐다는 보도가 있다.</dd></div>
<div><dt>05 · 유의</dt><dd>이 글의 수치는 기사에 나온 시점별 시세다. 지금 시세와 다를 수 있다.</dd></div>
</dl>
</section>

<section id="s2"><h2>2. 왜 빠졌나 — 보도에 나온 원인 세 가지</h2>
<p>블록미디어는 12월 3일 엔비디아 관련 악재와 미국 고용지표 발표를 앞둔 경계감이 겹쳐 비트코인이 6만달러 아래로 내려갔다고 전했다. 같은 날 블랙록은 ETF 자금 유출을 기관 이탈이 아니라 차익거래 청산이라고 설명했다.</p>
<ul>
<li><b>현물 ETF 자금.</b> 한 ETF 발행사의 비트코인 상품에서 6주 연속 순유출이 이어져 28억달러가 빠졌다는 보도가 있다.</li>
<li><b>연말 전망의 하향.</b> 코인셰어즈는 내년 비트코인 가격이 6만~9만달러 범위에 갇힐 것이라고 전망했다. 크립토퀀트 일부 분석가는 5만달러까지 밀릴 수 있다고 봤다.</li>
<li><b>시장 심리.</b> 매수 주체가 줄고 있다는 분석이 나온다. 다만 심리 지표는 참고용이다.</li>
</ul>
<p class="note">출처: 블록미디어(2026.12.3·12.4), 토큰포스트마켓(2026.12.3·12.4 KST), 연합뉴스(2025.10.6), 코인셰어즈 전망 보도. 원인은 보도마다 해석이 다르다.</p>
</section>

<section id="s3"><h2>3. 부동산과 다른 점 — 같은 자금이라도 구조가 다르다</h2>
<p>두 자산을 같은 '자금 계획'으로 묶을 때 먼저 봐야 할 차이는 가격이 드러나는 방식이다. 비트코인은 초 단위로 가격이 움직이고 언제든 팔 수 있다. 주택은 거래 신고와 실거래가가 몇 주 뒤에야 공개되고, 팔 때까지 사고파는 시간과 거래비용이 든다.</p>
<div class="tablewrap"><table class="rt"><thead><tr><th>구분</th><th>비트코인</th><th>청약·분양 아파트</th></tr></thead><tbody>
<tr><td><b>가격 확인</b></td><td>실시간으로 확인</td><td>분양가는 확정되지만 시세는 실거래 신고 뒤에 확인</td></tr>
<tr><td><b>현금 흐름</b></td><td>당장 팔면 바로 현금</td><td>계약금·중도금·잔금 일정이 정해져 있음(단지마다 다름)</td></tr>
<tr><td><b>대출</b></td><td>대출 구조가 일반적이지 않음</td><td>주택담보대출은 규제(LTV·DSR)와 금리에 묶임</td></tr>
<tr><td><b>거래 비용</b></td><td>거래소 수수료</td><td>취득세·중개보수 등 비용이 큼</td></tr>
<tr><td><b>제도 제약</b></td><td>제약이 적음</td><td>전매제한·거주의무·재당첨 제한 등 제약이 있음</td></tr>
</tbody></table></div>
<p class="note">위 내용은 일반적인 구조 비교다. 세부 조건은 단지 공고문과 금융기관 안내로 확인해야 한다.</p>
</section>

<section id="s4"><h2>4. 자금 계획 점검 — 하락 시나리오를 먼저 그려 본다</h2>
<p>청약 자금은 계약금부터 잔금까지 몇 해에 걸쳐 나간다. 같은 돈이 가상자산에 묶여 있다면 가격이 떨어진 시점에 현금이 필요해질 수 있다. 그래서 자금을 나누기 전에 다음 항목을 한 번씩 적어 보는 편이 좋다.</p>
<ul>
<li><b>필요 현금의 총액.</b> 계약금, 중도금 일정, 잔금, 취득세와 중개보수를 합친다.</li>
<li><b>현금이 필요한 날짜.</b> 중도금 납부일처럼 날짜가 정해진 지출을 달력에 적는다.</li>
<li><b>가격이 떨어졌을 때의 현금.</b> 가상자산 평가액이 절반이 되면 같은 일정에 필요한 돈을 채울 수 있는지 계산한다.</li>
<li><b>대출 한도.</b> 금리와 한도가 바뀌면 자금 계획이 어떻게 바뀌는지 본다.</li>
</ul>
<p>반포124 같은 고가 단지에서는 이 계산이 특히 중요하다. 분양가 자체가 수억 원대라 현금 동원력이 청약 조건이 되기 때문이다. 단지별 자금 구조는 <a href="https://www.brandongsan.com/posts/banpo-dh-classtre.html">디에이치 반포124 청약 분석</a>에서 확인할 수 있다.</p>
</section>

<section id="s5"><h2>5. 결론 — 가격을 맞히는 것보다 현금 흐름을 먼저</h2>
<p>비트코인은 고점 대비 절반 가까이 낮아졌고, 보도들은 원인과 전망을 서로 다르게 본다. 이 글은 어느 방향으로 움직일지 예측하지 않는다. 대신 같은 자금을 부동산 일정에 묶을 때 확인해야 할 항목을 정리했다.</p>
<p>자금을 어디에 둘지는 개인의 상황과 위험 감내 수준에 따라 달라진다. 구체적인 판단이 필요하면 금융 전문가나 세무 전문가와 상담하는 편이 낫다.</p>
</section>
<section id="related"><h2>부동산이야기의 다른 포스팅</h2><div class="related-list">
<a class="related-item" href="https://www.brandongsan.com/posts/banpo-dh-classtre.html"><span class="r-tag">청약 언박싱 No.055</span><span class="r-title">서울 - 디에이치 반포124 | 분양가 3.3㎡당 9,768만원 확정, 84㎡ 약 33.2억, 예상 프리미엄 +24.07억</span></a>
<a class="related-item" href="https://www.brandongsan.com/posts/bunsangje-price-history.html"><span class="r-tag">정보 리포트 No.001</span><span class="r-title">서울 - 분양가상한제 가격 역사 | 원베일리 5,669만에서 디에이치 반포124 9,768만까지</span></a>
</div></section>
</div>

<footer>
  <div class="wrap">
    <div class="hairline" style="margin-bottom:20px;"></div>
    <p>
      본 콘텐츠는 <b>브동산</b>이 공개된 언론 보도를 모아 정리한 정보성 콘텐츠이며, 가상자산·부동산의 매수·매도 권유나 투자 조언이 아니다. 인용한 시세는 기사에 적힌 시점의 값이며 현재 시세와 다를 수 있다. 개인의 자금 계획은 전문가와 상담해 결정해야 한다.
    </p>
  </div>
</footer>
</body>
</html>
'''
    out = os.path.join(ROOT, 'posts', SLUG + '.html')
    open(out, 'w', encoding='utf8').write(head + body)
    print(out)

if __name__ == '__main__':
    build()
