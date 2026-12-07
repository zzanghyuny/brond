# -*- coding: utf-8 -*-
"""김포 2호선 신정지선 연장 총정리 — 사이트 글 생성. 수치·일정은 보도 기준, 확정 전 계획안임을 본문에 명시."""
import os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SLUG = 'kimpo-2-line-extension'
TITLE = '경기 - 서울 2호선 신정지선 김포 연장 총정리 | 2조6천억, 까치산에서 김포까지 — 아직 계획안이다'
DESC = '서울 2호선 신정지선 김포 연장 사업이 제5차 국가철도망 구축계획(2026~2035) 공청회안에 신규 반영된 경과와 남은 절차, 신정차량기지 이전, GTX-D 연계 효과를 보도 기준으로 정리했다.'
IMG = 'images/kimpo-2-line-extension/'
def build():
    src = open(os.path.join(ROOT, 'posts', 'crypto-realestate-2026-12.html'), encoding='utf8').read()
    head = src[:src.find('<body')]
    head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="https://www.brandongsan.com/posts/{SLUG}.html">', head)
    head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, flags=re.S)
    head = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{DESC}">', head)
    body = f'''<body>
<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/realestate.html">☰ 목록</a></div></div>
<div class="wrap">
<div class="titleblock"><h1>{TITLE}</h1><p class="subline">제5차 국가철도망 공청회안 반영(2026.12.4) · 연내 확정 예정 · 개통 시점은 아직 정해지지 않았다</p></div>
<div class="byline"><span class="avatar">브</span><span class="who">브동산</span><span class="dot">·</span><span class="when">2026. 12. 8</span><span class="tag">철도 리포트 No.003</span></div>
</div>
<div class="hairline"></div>
<div class="wrap content">
<div class="cover"><img src="{IMG}cover.jpg" alt="김포·서울 서남부 위성사진" style="width:100%;display:block;"></div>
<div class="cover-cap">위성사진: Mapbox Satellite(© Maxar © Mapbox © OpenStreetMap). 노선 위치를 표시하지 않은 배경 사진이다. 노선 개략도는 공식 계획안이 나온 뒤 다시 그린다.</div>

<section id="s1"><h2>1. 핵심 요약 — 계획에 들어갔지만 아직 확정은 아니다</h2>
<p class="lede">서울 2호선 신정지선을 김포까지 잇는 사업이 4일 공개된 제5차 국가철도망 구축계획(2026~2035) 공청회안에 신규 사업으로 반영됐다. 정부는 8일 광역교통시행계획 공청회를 거쳐 연내 최종 계획을 확정·고시할 예정이다.</p>
<dl class="summary-brief" aria-label="핵심 정보">
<div><dt>01 · 노선</dt><dd>까치산역(강서구 화곡동)에서 양천구 신월동을 거쳐 김포시까지.</dd></div>
<div><dt>02 · 사업비</dt><dd>총사업비 약 <strong>2조6,000억원</strong>(보도 기준 추산).</dd></div>
<div><dt>03 · 현재 단계</dt><dd>국가계획 공청회안 반영. 확정 고시, 예비타당성조사, 신정차량기지 이전 협의가 남았다.</dd></div>
<div><dt>04 · 기대 효과</dt><dd>김포골드라인 출퇴근 수요 분산, 김포~강남 이동 단축(GTX-D 연계 시 환승 없이 30~40분대 전망).</dd></div>
<div><dt>05 · 유의</dt><dd>보도에 나온 역 위치와 노선은 계획안 기준이며, 역 신설 요구는 주민 요구안이지 확정안이 아니다.</dd></div>
</dl>
</section>

<section id="s2"><h2>2. 경과 — 2024년 업무협약에서 국가계획 반영까지</h2>
<div class="tablewrap"><table class="rt"><thead><tr><th>시점</th><th>일</th></tr></thead><tbody>
<tr><td><b>2024.3</b></td><td>김포시와 양천구가 업무협약을 맺었다.</td></tr>
<tr><td><b>2024.7</b></td><td>김포시 주관으로 사전타당성조사 공동용역에 들어가 최적 노선과 신정차량기지 이전 후보지를 검토했다.</td></tr>
<tr><td><b>2024.12</b></td><td>경기도를 통해 국가계획 반영을 신청했다.</td></tr>
<tr><td><b>2025.6</b></td><td>서울시가 경기도와 함께 정부에 공동 제안했다.</td></tr>
<tr><td><b>2025.10</b></td><td>김포시와 양천구가 국가철도망 구축계획에 반영해 달라고 정부에 공동 건의했다.</td></tr>
<tr><td><b>2026.12.4</b></td><td>제5차 국가철도망 공청회안에 신규 사업으로 반영됐다. 김병수 전 김포시장은 계획 반영을 출발선이라고 말했다.</td></tr>
<tr><td><b>2026.12.8</b></td><td>제5차 광역교통시행계획 공청회 예정.</td></tr>
</tbody></table></div>
<p class="note">출처: 헤럴드경제(2026.12.4), 김포시 발표, 국회의원 공동 보도자료(2026.12.4), 세계일보·문화일보(2026.12.4). 날짜는 보도 기준이다.</p>
</section>

<section id="s3"><h2>3. 노선과 연결 — 까치산 · 신월 · 김포를 잇는다</h2>
<p>신정지선은 현재 종점인 까치산역에서 양천구 신월동을 거쳐 김포시까지 연장되는 구상이다. 서울 강서구 화곡동에서 시작해 서울 서남권을 지나 김포로 들어가는 축이다. 역 위치와 정거장 수, 공사 구간은 계획안 확정 후에 정해진다.</p>
<p>김포에서는 GTX-D 노선도 함께 반영됐다. 김포에서 강남을 거쳐 하남, 원주까지 이어지는 노선이다. 보도에 따르면 두 노선이 모두 개통하면 김포에서 강남까지 환승 없이 30~40분대에 이동할 수 있다. 현재 김포 장기역에서 강남역까지는 약 70분이 걸린다.</p>
<p class="note">개략 노선도는 공식 계획안 도면이 공개되면 다시 그린다.</p>
</section>

<section id="s4"><h2>4. 신정차량기지 — 이전과 복합개발이 핵심 변수</h2>
<p>신정차량기지는 1992년 6월 준공된 양천구 신정동 일원의 차량기지다. 면적은 23만4,286㎡다. 서울시 용역 결과에 따르면 이 부지의 토지이용가치는 약 1조9,254억원으로 추산된다. 차량기지가 옮겨 가면 부지를 개발할 수 있어 이전 협의가 사업의 열쇠가 된다는 분석이 나온다.</p>
<p>김병수 전 시장은 신정차량기지 이전 협의가 남은 과정이라고 말했다. 이전 후보지에 고촌읍이 포함된다는 보도도 있어 고촌 주민들의 관심이 큰 편이다.</p>
</section>

<section id="s5"><h2>5. 남은 절차와 주민 요구 — 확정까지 무엇이 남았나</h2>
<ul>
<li><b>연내 최종 계획 확정과 고시.</b> 광역교통시행계획 공청회(12.8)와 철도산업위원회 심의를 거친다.</li>
<li><b>예비타당성조사.</b> 경제성 검토가 필요하다. 사업비 규모가 커서 조사 결과가 사업 시기를 좌우할 수 있다.</li>
<li><b>신정차량기지 이전 협의.</b> 서울시와 양천구, 김포시 사이의 협의가 필요하다.</li>
<li><b>역사 위치.</b> 고촌 교통특위는 보름초 사거리역 신설을 요구안으로 전달했다. 이것은 주민 요구이며 확정 역 위치가 아니다.</li>
</ul>
<p class="note">일정과 금액은 보도 기준이다. 개통 연도는 아직 공식으로 정해지지 않았다.</p>
</section>

<section id="s6"><h2>6. 김포골드라인과 헷갈리지 않으려면</h2>
<p>김포골드라인에는 별개의 연장 사업도 있다. 양촌역에서 검단오류역까지 7.04km를 잇는 학운 연장으로, 총사업비는 7,395억원이다. 경기도 도시철도망 구축계획에 반영된 사업이다. 서울 2호선 신정지선 김포 연장과는 다른 사업이다.</p>
<p>김포골드라인은 출퇴근 시간대 혼잡도가 200%를 넘는다는 보도가 있다. 2호선 연장이 실현되면 이 혼잡을 나눠 받을 수 있다는 기대가 크다.</p>
</section>

<section id="s7"><h2>7. 결론 — 계획 반영이지 확정이 아니다</h2>
<p>서울 2호선 신정지선 김포 연장은 국가계획안에 들어갔다는 점에서 중요한 단계다. 하지만 확정 고시, 예비타당성조사, 차량기지 이전 협의가 모두 끝나야 실제 사업이 된다. 부동산을 보는 입장에서는 계획안 내용과 확정 여부를 나눠서 보는 것이 중요하다. 역 위치와 개통 시점은 공식 고시를 기다려야 한다.</p>
<p>고시 이후 노선도와 역 위치가 확인되면 이 글을 업데이트한다.</p>
</section>
<section id="related"><h2>부동산이야기의 다른 포스팅</h2><div class="related-list">
<a class="related-item" href="https://www.brandongsan.com/posts/rail-plan-5th-new-lines.html"><span class="r-tag">철도 리포트 No.002</span><span class="r-title">전국 - 우리 동네에 철도가? 5차 국가철도망 신규 75개 노선 총정리</span></a>
<a class="related-item" href="https://www.brandongsan.com/posts/gyeonggi-nambu-railway-5th-plan.html"><span class="r-tag">철도 리포트 No.001</span><span class="r-title">경기 - 경기남부광역철도, 5차 철도망 들어갔다</span></a>
</div></section>
</div>
<footer>
  <div class="wrap">
    <div class="hairline" style="margin-bottom:20px;"></div>
    <p>
      본 콘텐츠는 <b>브동산</b>이 공개된 언론 보도와 정부·지자체 발표를 모아 정리한 정보성 콘텐츠이며, 부동산 투자 권유가 아니다. 노선·역 위치·사업비·일정은 계획안 기준이며 확정 고시에 따라 달라질 수 있다.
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
