#!/usr/bin/env python3
"""올파포 84㎡ 20억 썰 글 초안(사이트). 강남 하락 리포트 글의 머리·꼬리 틀을 재사용한다. 등록은 별도(승인 후)."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
SLUG = "olpapo-84-20eok-2026-12"; DL = "2026. 12. 20"; TAG = "강동 하락 리포트 No.001"
TITLE = "올파포 19.85억 썰, 진짜일까? 최고가 33억에서 -40%가 가능한 조건"
DESC = "올림픽파크포레온 국평 19.85억 급매 썰을 국토부 실거래로 확인했다. 2026년 4~11월 84㎡ 중개거래 56건의 추이, 6월 고점 대비 하락 속도, 20억이 되려면 필요한 낙폭을 정리."
IMG = f"images/{SLUG}/"
g = (ROOT / "posts/gangnam-drop-2026-12.html").read_text(encoding="utf-8")
head = g[:g.index('<div class="cover">')]
head = re.sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", head, flags=re.S)
head = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{DESC}">', head)
head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="https://www.brandongsan.com/posts/{SLUG}.html">', head)
head = re.sub(r'<h1>.*?</h1>', f'<h1>{TITLE}</h1>', head, count=1, flags=re.S)
head = re.sub(r'<span class="when">.*?</span><span class="tag">.*?</span>', f'<span class="when">{DL}</span><span class="tag">{TAG}</span>', head, flags=re.S)
head = head.replace("강남 하락 리포트 No.001", TAG)
def fig(f, alt, cap): return f'<figure class="photo-block"><img src="{IMG}{f}" alt="{alt}" loading="lazy" style="width:100%;display:block;"><figcaption class="note">{cap}</figcaption></figure>'
body = f'''<div class="cover"><img src="{IMG}comment-capture-blur.png" alt="커뮤니티에 올라온 올파포 국평 19장 급매 글과 댓글" style="width:100%;display:block;"></div>
<div class="cover-cap">이미지: 부동산 커뮤니티 게시글·댓글 캡처(2026.12.18 게시, 작성자 닉네임 가림). 중개업소에서 들었다는 말을 옮긴 글이며 실거래 신고 내역이 아니다.</div>

<section id="s1"><h2>1. 핵심 요약 — 20억 아래 거래는 아직 없다</h2>
<p class="lede">12월 18일 한 커뮤니티에 "부동산 방문 시 초초급매로 19.85까지 가능하다는 매물을 들었다"는 댓글이 올라와 '올파포 국평 19장 급매'라는 제목으로 퍼졌다. 국토교통부 실거래 신고를 확인하면 올림픽파크포레온 전용 84㎡의 20억 미만 거래는 한 건도 없다. 썰은 거래가 아니라 말이다.</p>
<dl class="summary-brief" aria-label="핵심 정보">
<div><dt>01 · 확인한 것</dt><dd>2026년 4~11월 신고된 전용 84㎡ 매매 <strong>중개거래 56건</strong>(해제 2건 제외). 거래가는 22.5억~32.0억, 중앙값 <strong>28.3억</strong>.</dd></div>
<div><dt>02 · 20억 미만</dt><dd><strong>0건</strong>. 가장 낮은 중개거래는 5월 8일 35층 22.5억 1건이고, 그다음은 26.5억이다. 직거래 2건(23.0억·26.4억)은 별도로 봤다.</dd></div>
<div><dt>03 · 속도</dt><dd>월 중앙값이 6월 <strong>31.3억</strong>에서 11월 <strong>28.0억</strong>으로 5개월간 <strong>−10.5%</strong>, 월평균 약 0.7억씩 내렸다. 다만 4~5월 수준(27.6~28.0억)으로 돌아온 모습에 가깝다.</dd></div>
<div><dt>04 · 20억이 되려면</dt><dd>지금(28.0억)에서 <strong>−29%</strong>, 보도된 최고가 33억 대비로는 <strong>−40%</strong>. 같은 글에서 다룬 강남3구 최대 하락률은 −17.9%였다.</dd></div>
<div><dt>05 · 분양가</dt><dd>일반분양 84㎡ 분양가 12.36~13.20억. 20억도 분양가의 1.5배 이상이다.</dd></div>
</dl></section>

<section id="s2"><h2>2. 썰과 실거래, 한 장에 놓으면</h2>
{fig("chart-olpapo-84-trend.png", "올림픽파크포레온 전용 84㎡ 실거래 추이", "그래프: 올림픽파크포레온(강동구 둔촌동) 전용 84.98~84.99㎡ 매매 — 회색 점 개별 중개거래, 검은 선 월 중앙값, 점선 19.85억 썰, 황동 띠 일반분양 분양가 · 국토교통부 실거래가 공개자료를 브동산이 다시 그림")}
<p>점들은 22.5억 1건을 빼면 26.5억 위에 모여 있다. 가장 최근 석 달(9월 21일 이후) 중개거래 12건은 27.7억~31.9억이고 중앙값은 28.3억이다. 썰의 19.85억은 그래프의 점선처럼 어떤 거래와도 닿지 않는다.</p>
<p>썰이 아무 근거 없는 말이라는 뜻은 아니다. 호가와 실제 거래 사이에는 틈이 있다. 8월에는 28.5억 특급매 매물이 등록됐다는 보도가 있었고, 이 글의 11월 중앙값 28.0억은 그 수준에 닿았다. 20억까지 열려 있다는 말은 거래로 확인되기 전까지 호가 이야기로 다뤄야 한다.</p></section>

<section id="s3"><h2>3. 얼마나 빨리 내리고 있나</h2>
<ul class="plain"><li><b>6월 고점</b> — 월 중앙값 31.3억(3건, 최고 32.0억).</li><li><b>7~8월</b> — 30.0억.</li><li><b>9~11월</b> — 28.9억, 28.2억, 28.0억.</li></ul>
<p>6월에서 11월까지 낙폭은 −3.3억(−10.5%)이다. 다만 월별 거래가 많지 않다. 6월 3건, 7월 1건, 8월 5건으로 표본이 얇아 중앙값이 한두 건에 흔들린다. 4~5월에는 35건이 몰려 27.6~28.0억을 형성했고, 지금 가격은 그 수준과 거의 같다. 고점에서 내려왔다기보다 6~8월의 높은 거래가 걷히고 있다고 보는 편이 숫자에 가깝다.</p>
<p>이 속도(월 약 0.7억)를 그대로 늘리면 28억에서 20억까지 약 1년이 걸리는 계산이다. 시장은 한 속도로 움직이지 않으므로 예측이 아니라 이 썰의 크기를 가늠하는 산식으로만 봐야 한다.</p></section>

<section id="s4"><h2>4. 20억이 되려면 무엇이 필요한가</h2>
<table class="rank"><thead><tr><th>기준</th><th>가격</th><th>19.85억까지 필요한 낙폭</th></tr></thead><tbody>
<tr><td>11월 월 중앙값</td><td>28.0억</td><td><b>−29%</b></td></tr>
<tr><td>6월 월 중앙값</td><td>31.3억</td><td>−37%</td></tr>
<tr><td>최고가(2025년 10월, 보도 기준)</td><td>33억</td><td>−40%</td></tr>
<tr><td>일반분양 분양가 상단</td><td>13.20억</td><td>+50%(여전히 위)</td></tr></tbody></table>
<p class="note">최고가 33억은 2025년 10월 거래를 전한 언론 보도(헤럴드경제, 2026.8.7)를 인용했다. 이 글이 쓴 실거래 자료에는 2026년 4월 이후 신고분이 대부분이라 그 이전 거래는 직접 확인하지 못했다.</p>
<p>같은 시장에서 비교할 숫자가 있다. 브동산이 12월 12일에 낸 <a href="https://www.brandongsan.com/posts/gangnam-drop-2026-12.html">강남 하락 리포트 No.001</a>에서 강남3구 아파트 179곳 중 고점 대비 가장 많이 내린 단지는 압구정 현대8차 −17.9%였다. 20억이 되려면 올파포는 그보다 훨씬 큰 폭을 거쳐야 한다.</p>
<p>하락 압력은 분명히 있다. 정부는 초고가 주택 양도세 부담을 늘리는 방향이면서 2027년까지는 현행 유지 계획이어서 사실상 "내년까지 팔라"는 신호라는 해석이 나온다. 반대로 지지 요인으로는 GTX-D 노선 계획이 거론된다(<a href="https://www.brandongsan.com/posts/gtx-def-5th-plan.html">GTX-D·E·F 정리</a>). 어느 쪽이 클지는 이 글의 숫자만으로는 판단할 수 없다.</p></section>

<section id="s5"><h2>5. 지금 걸려 있는 매물은 얼마인가</h2>
<!-- [캡처 삽입 자리] 네이버 부동산 올림픽파크포레온 전용 84㎡ 매매 매물 최저 호가 화면(촬영일시 표시). 어사이드가 게시 때 캡처해 넣는다. -->
<p>실거래는 이미 끝난 거래이고, 호가는 지금 팔겠다는 가격이다. 네이버 부동산에서 84㎡ 매매 매물을 낮은 가격순으로 놓고 최저 호가를 확인한 화면이다.</p>
<p><b>호가 확인 칸</b>: 최저 호가 ○○억(층·동·촬영일시) — 캡처 후 채운다.</p></section>

<section id="s6"><h2>6. 앞으로 볼 신호</h2>
<ul class="plain"><li><b>실거래 신고</b> — 계약 후 30일 안에 신고되므로 12월 거래는 1월에 윤곽이 나온다. 20억대 초반 거래가 신고되는지가 첫 번째 확인 지점이다.</li><li><b>매물 건수와 호가 간격</b> — 최저 호가와 최근 거래 중앙값의 차이가 벌어지면 매도자가 가격을 낮추는 중이라는 신호다.</li><li><b>거래 건수</b> — 4~5월 35건에서 가을 이후 월 3~5건으로 줄었다. 거래가 얼어붙은 상태의 가격은 한두 건에 크게 움직인다.</li></ul>
<p>브동산은 이 단지의 실거래를 매일 수집한다. 새로 신고되는 84㎡ 거래와 해제 거래는 다음 회차에 반영한다.</p></section>

<section id="s7"><h2>7. 기준과 한계</h2>
<ul class="plain"><li><b>대상</b>: 서울 강동구 둔촌동 올림픽파크포레온, 전용 84.98~84.99㎡, 2026년 4월 1일~12월 20일 수집분. 해제된 거래는 제외했다. 월 중앙값은 중개거래만 썼다.</li><li><b>출처</b>: 국토교통부 아파트 매매 실거래가 공개자료(공공데이터포털), 2026.12.20 조회. 신고 기한(계약 후 30일) 때문에 11월 이후 거래는 더 늘 수 있다.</li><li><b>분양가</b>: 12.36~13.20억은 입주자모집공고(2022.11) 기준 84㎡ 분양가 범위다. 타입별 공급 물량으로 가중한 평균은 공고문의 타입별 금액 확인 후 반영한다.</li><li><b>썰</b>: 19.85억은 커뮤니티 게시글의 전언이며 브동산이 매물을 확인한 것이 아니다.</li></ul>
<p>투자 권유가 아니라 공개 자료를 정리한 정보다. 이 단지의 거래 흐름은 새 신고분이 나오는 대로 이어서 다룬다.</p></section>
'''
foot = g[g.rindex("</div>\n<footer>"):]
foot = re.sub(r"<footer>.*?</footer>", '<footer><div class="wrap"><div class="hairline" style="margin-bottom:20px;"></div><p>본 콘텐츠는 <b>브동산</b>이 국토교통부 아파트 매매 실거래가 공개자료(2026.12.20 조회)와 언론 보도를 모아 정리한 정보성 콘텐츠이며, 투자 권유나 매수·매도 대행이 아니다. 그래프는 브동산이 공개 수치로 다시 그렸다.</p></div></footer>', foot, flags=re.S)
(ROOT / "posts" / f"{SLUG}.html").write_text(head + body + foot, encoding="utf-8")
print("ok")
