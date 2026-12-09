# -*- coding: utf-8 -*-
"""김포 2호선 신정지선 연장 총정리 — 사이트 글 생성. 수치·일정은 보도 기준, 확정 전 계획안임을 본문에 명시."""
import os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SLUG = 'kimpo-2-line-extension'
TITLE = '경기 - 서울 2호선 신정지선 김포 연장 총정리 | 광역교통시행계획안도 반영, 대광위 지도로 본 예상 노선은 까치산~신월~고촌~풍무'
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
<div class="titleblock"><h1>{TITLE}</h1><p class="subline">[업데이트 2026.12.9] 12.8 제5차 광역교통시행계획안 공청회 반영 · 대광위 지도로 예상 노선 추정 · 아직 확정 전 계획안</p></div>
<div class="byline"><span class="avatar">브</span><span class="who">브동산</span><span class="dot">·</span><span class="when">2026. 12. 9 업데이트</span><span class="tag">철도 리포트 No.003</span></div>
</div>
<div class="hairline"></div>
<div class="wrap content">
<div class="cover"><img src="{IMG}map-labeled.jpg" alt="까치산역·신월사거리·김포 방향을 표시한 위성 지도" style="width:100%;display:block;"></div>
<div class="cover-cap">지도: Mapbox 위성사진에 브동산이 위치를 표시했다(© Mapbox © OpenStreetMap © Maxar). 까치산~신월사거리는 양천구가 밝힌 경유지를 이은 개략선이고, 김포 안 노선과 역은 아직 정해지지 않았다.</div>

<section id="s1"><h2>1. 핵심 요약 — 계획에 들어갔지만 아직 확정은 아니다</h2>
<p class="lede">서울 2호선 신정지선을 김포까지 잇는 사업이 12월 4일 공개된 제5차 국가철도망 구축계획(2026~2035) 공청회안에 신규 사업으로 반영됐다. 국토교통부는 철도산업위원회 심의를 거쳐 이달 중 계획을 확정·고시할 예정이다.</p>
<dl class="summary-brief" aria-label="핵심 정보">
<div><dt>01 · 노선</dt><dd>신정지선 종점 까치산역(강서구 화곡동)에서 양천구 신월동(신월사거리)을 거쳐 김포시까지.</dd></div>
<div><dt>02 · 사업비</dt><dd>총사업비 약 <strong>2조6,000억원</strong>(김포시·국회의원 보도자료 기준).</dd></div>
<div><dt>03 · 현재 단계</dt><dd>국가철도망(12.4)·광역교통시행계획(12.8) 두 공청회안에 모두 반영. 확정 고시 → 예비타당성조사 → 신정차량기지 이전 협의가 남았다.</dd></div>
<div><dt>04 · 기대 효과</dt><dd>김포골드라인 출퇴근 수요 분산, 목동 등 서울 서남권 접근성 개선.</dd></div>
<div><dt>05 · 유의</dt><dd>김포 안 노선과 역 위치, 개통 연도는 공개되지 않았다. 보름초 사거리역은 주민 요구안이다.</dd></div>
</dl>
</section>

<section id="upd"><h2>2. [업데이트] 광역교통시행계획안에도 반영 — 대광위 지도로 본 예상 노선</h2>
<div class="warn"><b>업데이트(2026.12.9)</b> 12월 8일 대도시권광역교통위원회(대광위) 공청회에서 공개된 「제5차 대도시권 광역교통시행계획(2026~2030)안」에 신정지선 김포 연장이 신규 사업으로 들어갔다. 4일 국가철도망 구축계획안에 이어 두 번째 법정계획안이다. 다만 공개된 것은 확정안이 아니라 계획안이며, 최종 고시·예비타당성조사·국비 분담 협의가 남았다.</div>
<p>대광위는 이번 시행계획안에 수도권 신규 광역철도 11개 사업을 담았다. 서부권에서는 신정지선 김포 연장과 함께 고양은평선 일산 연장, 광명시흥선이 들어갔다. 시행계획 전체는 2030년까지 광역철도·광역도로·환승센터 등 180개 사업, 149조원 규모다.</p>
<h3>공청회 지도에서 ⑥번 선 읽기</h3>
<p>공청회 자료의 서부권 지도에는 사업마다 번호가 붙어 있다. 고양시 안의 짧은 ②번 선은 고양은평선 일산 연장(고양시청~식사동 약 2.04㎞)과 위치·길이가 맞고, 김포와 인천에서 내려와 부천에서 만나는 ⑨번 선은 GTX-D의 Y자 노선과 모양이 맞는다. 까치산 부근에서 시작해 김포로 이어지는 선은 갈색 ⑥번 하나뿐이라, 브동산은 ⑥번을 신정지선 김포 연장으로 읽었다.</p>
<figure class="rf"><img src="{IMG}mtc-plan-map-annotated.jpg" alt="대광위 제5차 광역교통시행계획안 공청회 서부권 지도, ⑥번 선 표시" loading="lazy" style="width:100%;display:block;"><figcaption>자료: 국토교통부 대도시권광역교통위원회 「제5차 대도시권 광역교통시행계획(안)」 공청회 자료(2026.12.8) 서부권 지도(독자 제보 화면). 황동색 원과 설명은 브동산이 덧붙인 추정이다.</figcaption></figure>
<h3>위성사진에 옮겨 본 예상 노선(브동산 추정)</h3>
<p>지도 속 ⑥번 선을 두 기준점(동쪽 끝 = 까치산역, ⑨번 선 김포 끝 = GTX-D 장기역)으로 위성사진에 옮겼다. 그러면 선은 까치산역에서 북서쪽으로 신월동을 지나고, 김포공항 동쪽 강서 일대를 거쳐 김포 고촌역 부근을 통과한 뒤, 서쪽으로 꺾여 풍무역 남서쪽(풍무·사우 남측)에서 끝난다. 고촌역은 지도 선과 거의 겹쳐 김포골드라인 환승역이 될 가능성이 있어 보인다.</p>
<figure class="rf"><img src="{IMG}route-estimate.jpg" alt="브동산이 위성사진에 옮긴 신정지선 김포 연장 예상 노선" loading="lazy" style="width:100%;display:block;"><figcaption>지도: 브동산 추정(Mapbox 위성사진 © Mapbox © OpenStreetMap © Maxar). 공청회 개략 지도를 옮긴 것이라 오차가 약 1㎞ 안팎이며 실제 선형·역 위치와 다를 수 있다.</figcaption></figure>
<div class="tablewrap"><table class="rt"><thead><tr><th>구간(추정)</th><th>정거장 후보 지역</th><th>근거</th></tr></thead><tbody>
<tr><td><b>까치산역</b></td><td>기존 2호선·5호선 환승역(시점)</td><td>⑥번 선 동쪽 끝</td></tr>
<tr><td><b>양천구 신월동</b></td><td>신월사거리 일대</td><td>보도된 경유지 · 양천구 역 신설 요구</td></tr>
<tr><td><b>강서 김포공항 동측</b></td><td>미정(공항 주변은 지하 통과 추정)</td><td>⑥번 선이 공항 동쪽을 지남</td></tr>
<tr><td><b>김포 고촌</b></td><td>고촌역(골드라인)·보름초 사거리 부근</td><td>⑥번 선이 고촌역 위치를 지남 · 주민 요구</td></tr>
<tr><td><b>김포 풍무·사우 남측</b></td><td>김포 쪽 종점 후보</td><td>⑥번 선 서쪽 끝</td></tr>
</tbody></table></div>
<p class="note">이 표와 지도는 공청회 개략 지도를 바탕으로 한 브동산의 추정이다. 정부는 노선 선형과 정거장 위치를 발표하지 않았다. 정거장 위치는 확정 고시 이후 기본계획 단계에서 정해진다.</p>
</section>

<section id="s2"><h2>3. 공식 자료로 확인하기 — 공청회 노선도와 보도자료</h2>
<p>국토교통부와 한국교통연구원이 공청회에서 공개한 수도권 노선도에는 신규 사업이 빨간 선으로 표시돼 있다. 김포와 양천·목동 사이에 여러 신규 노선이 함께 그려져 있어, 어느 선이 신정지선 연장인지는 발표자료 본문과 함께 봐야 한다. 노선도는 개략이며 실제 선형은 이후 기본계획에서 정해진다.</p>
<figure class="rf"><img src="{IMG}molit-p42-gimpo-crop.jpg" alt="제5차 국가철도망 공청회 수도권 노선도 중 김포·양천 일대" loading="lazy" style="width:100%;display:block;"><figcaption>자료: 국토교통부·한국교통연구원 「제5차 국가철도망 구축계획(2026~2035) 공청회」 발표자료(2026.12.4) 42쪽 수도권 노선도 중 김포·양천 일대 확대. 빨간 선 = 신규사업, 파란 선 = 시행 중 사업.</figcaption></figure><figure class="rf"><img src="{IMG}molit-release-p1.jpg" alt="국토교통부 보도자료 1쪽" loading="lazy" style="width:100%;display:block;"><figcaption>자료: 국토교통부 보도자료 1쪽 화면 갈무리 — 공공누리 제1유형</figcaption></figure><figure class="rf"><img src="{IMG}molit-cardnews-01.jpg" alt="국토교통부 카드뉴스 표지" loading="lazy" style="width:100%;display:block;"><figcaption>자료: 국토교통부 카드뉴스 「앞으로 10년, 대한민국 철도지도 어떻게 달라질까?」(대한민국 정책브리핑, 2026.12.3)</figcaption></figure>
<p class="note">제5차 계획 전체로 보면 신규 사업은 75개, 103조6,000억원이다. 4차 계획에서 이어지는 사업을 합한 총투자 규모는 236조원이다(국토교통부·한국교통연구원 공청회 발표, 연합뉴스 2026.12.4).</p>
</section>

<section id="s3"><h2>4. 경과 — 2024년 업무협약에서 국가계획 반영까지</h2>
<div class="tablewrap"><table class="rt"><thead><tr><th>시점</th><th>일</th></tr></thead><tbody>
<tr><td><b>2024.3</b></td><td>김포시와 양천구가 업무협약을 맺었다.</td></tr>
<tr><td><b>2024.7</b></td><td>김포시 주관으로 사전타당성조사 공동용역에 들어가 노선 대안과 신정차량기지 이전 후보지를 검토했다.</td></tr>
<tr><td><b>2024.11</b></td><td>중간보고회에서 대안노선, 차량기지 이전 최적입지, 수요·경제성을 논의했다.</td></tr>
<tr><td><b>2024.12</b></td><td>경기도를 통해 국가계획 반영을 신청했다.</td></tr>
<tr><td><b>2025.6</b></td><td>서울시가 경기도와 함께 정부에 공동 제안했다.</td></tr>
<tr><td><b>2026.10.12</b></td><td>김포시와 양천구가 김포시청에서 광역교통시행계획 반영을 요청하는 공동건의문에 서명했다.</td></tr>
<tr><td><b>2026.12.4</b></td><td>제5차 국가철도망 공청회안에 신규 사업으로 반영됐다. 서울시도 건의한 3개 사업 중 하나로 반영됐다고 밝혔다.</td></tr>
<tr><td><b>2026.12.8</b></td><td>제5차 대도시권 광역교통시행계획안(2026~2030) 공청회에서 신규 사업으로 반영됐다.</td></tr>
</tbody></table></div>
<p class="note">출처: 헤럴드경제·더퍼블릭(2026.12.4), 메트로신문(2024.11.20), 아이뉴스24·서울신문(2026.10.12), 연합뉴스(2026.12.4). 날짜는 보도 기준이다.</p>
</section>

<section id="s4"><h2>5. 하늘에서 본 노선 — 신정차량기지에서 고촌까지</h2>
<p>위성사진으로 차량기지에서 김포 방향으로 날아가며 노선이 지날 동네를 훑어봤다. 실제 드론 촬영이 아니라 Mapbox 위성사진을 기울여 이어 붙인 영상이다.</p>
<figure class="rf"><video src="{IMG}drone-flyover.mp4" poster="{IMG}drone-sinwol.jpg" controls muted playsinline preload="none" style="width:100%;display:block;"></video><figcaption>영상: 브동산 제작 — Mapbox 위성사진 비행 영상(드론 시점 재현, 약 15초). © Mapbox © OpenStreetMap © Maxar</figcaption></figure>
<figure class="rf"><img src="{IMG}drone-depot.jpg" alt="신정차량기지 일대 위성 조감" loading="lazy" style="width:100%;display:block;"><figcaption>신정차량기지(양천구 신정동) 일대. 1992년 준공, 면적 23만4,286㎡. © Mapbox © OpenStreetMap © Maxar</figcaption></figure><figure class="rf"><img src="{IMG}drone-sinwol.jpg" alt="신월사거리 일대 위성 조감" loading="lazy" style="width:100%;display:block;"><figcaption>신월사거리 일대. 양천구는 지하철이 없는 신월동에 신월사거리역이 필요하다는 입장이다. © Mapbox © OpenStreetMap © Maxar</figcaption></figure><figure class="rf"><img src="{IMG}drone-gochon.jpg" alt="김포 고촌 일대 위성 조감" loading="lazy" style="width:100%;display:block;"><figcaption>김포 고촌 일대. 김포 안 노선과 역 위치는 아직 정해지지 않았다. © Mapbox © OpenStreetMap © Maxar</figcaption></figure>
</section>

<section id="s5"><h2>6. 동네 사진 — 출발점 까치산역과 지금의 김포골드라인</h2>
<p>까치산역은 2호선 신정지선의 끝이자 5호선 환승역이다. 연장이 되면 이 승강장의 열차가 신월동을 지나 김포까지 가게 된다.</p>
<figure class="rf"><img src="{IMG}photo-kkachisan-platform.jpg" alt="2호선 까치산역 승강장" loading="lazy" style="width:100%;display:block;"><figcaption>2호선 까치산역 승강장(2025.4). 사진: Striker9498, Wikimedia Commons, CC0</figcaption></figure>
<p>지금 김포에서 서울로 가는 도시철도는 김포골드라인 하나다. 2량 1편성 경전철이라 출퇴근 혼잡도가 200%를 넘는다는 보도가 이어졌다.</p>
<figure class="rf"><img src="{IMG}photo-goldline-train.jpg" alt="김포골드라인 전동차" loading="lazy" style="width:100%;display:block;"><figcaption>김포골드라인 전동차. 사진: Wikiwater2020, Wikimedia Commons, CC BY-SA 3.0</figcaption></figure>
</section>

<section id="s6"><h2>7. 김포 철도망 큰 그림 — 5호선·GTX-D와 함께 보기</h2>
<div class="tablewrap"><table class="rt"><thead><tr><th>노선</th><th>현재 단계</th></tr></thead><tbody>
<tr><td><b>서울 2호선 신정지선 김포 연장</b><br><span class="rn">까치산~신월~김포 · 약 2.6조원</span></td><td>5차 국가철도망 공청회안 신규 반영(2026.12)</td></tr>
<tr><td><b>서울 5호선 김포·검단 연장</b><br><span class="rn">방화차량기지~고촌~풍무~검단~김포한강2 · 25.8km · 정거장 9 · 3조5,587억원</span></td><td>예비타당성조사 통과(2026.3)</td></tr>
<tr><td><b>GTX-D</b><br><span class="rn">김포~강남~하남~원주</span></td><td>5차 국가철도망 공청회안 신규 반영(2026.12)</td></tr>
<tr><td><b>김포골드라인 학운 연장</b><br><span class="rn">양촌~검단오류 · 7.04km · 7,395억원</span></td><td>경기도 도시철도망 구축계획 반영(별개 사업)</td></tr>
</tbody></table></div>
<p>김포시는 장기역에서 강남역까지 기존 철도로 70여 분, 삼성역까지 90여 분이 걸린다고 설명했다. GTX-D가 개통하면 환승 없이 30~40분대에 갈 수 있다는 것이 김포시 전망이다. 2호선 연장은 강남보다 목동 등 서울 서남권 접근성을 높이는 역할이다.</p>
<p class="note">출처: 한국경제(2026.3.26, 5호선 예타), 경기일보·문화일보(2026.12.4, GTX-D·이동시간), 김포시 홈페이지(골드라인 학운 연장).</p>
</section>

<section id="s7"><h2>8. 신정차량기지 — 이전과 복합개발이 핵심 변수</h2>
<p>신정차량기지는 1992년 6월 준공된 양천구 신정동 일원의 차량기지로, 면적은 23만4,286㎡다. 서울시 용역 결과 이 부지의 토지이용가치는 약 1조9,254억원으로 추산됐다. 양천구는 이전 후 부지를 업무·상업·문화·녹지 복합공간으로 바꾸겠다는 구상을 밝혀 왔다.</p>
<p>차량기지를 어디로 옮길지는 아직 정해지지 않았다. 2024년에는 이전 후보지에 김포 고촌읍이 포함됐다는 보도가 나오며 고촌 주민들이 역 신설을 요구하기도 했다.</p>
</section>

<section id="s8"><h2>9. 남은 절차와 주민 요구 — 확정까지 무엇이 남았나</h2>
<ul>
<li><b>확정 고시.</b> 공청회 의견과 관계기관 협의, 철도산업위원회 심의를 거쳐 이달 중 고시 예정이다.</li>
<li><b>예비타당성조사.</b> 이기재 양천구청장은 국가계획 반영 다음 과제로 예타 통과를 꼽았다.</li>
<li><b>신정차량기지 이전 협의.</b> 서울시·양천구·김포시 사이 협의가 필요하다.</li>
<li><b>역 위치.</b> 양천구는 신월사거리역, 고촌 교통특위는 보름초 사거리역 신설을 요구했다. 둘 다 요구안이며 확정 역이 아니다.</li>
</ul>
<p class="note">개통 연도는 공식으로 발표되지 않았다. 전문가들은 4차 계획의 실행률이 절반에 못 미쳤다며 재원 마련이 관건이라고 지적했다(MTN, 2026.12.4).</p>
</section>

<section id="s9"><h2>10. 결론 — 계획 반영이지 확정이 아니다</h2>
<p>서울 2호선 신정지선 김포 연장은 국가계획안에 이름을 올렸다는 점에서 중요한 단계를 넘었다. 다만 확정 고시, 예비타당성조사, 차량기지 이전 협의가 모두 끝나야 실제 사업이 된다. 김포 쪽 역 위치가 정해지지 않은 지금은 특정 단지의 호재로 단정하기 어렵다.</p>
<p>12월 8일 광역교통시행계획안에도 들어가 두 법정계획안에 모두 이름을 올렸다. 공청회 지도로 추정하면 김포 쪽은 고촌을 지나 풍무·사우 남측까지 가는 그림이지만, 역 위치는 아직 발표되지 않았다. 고시 이후 노선과 역 위치가 공개되면 이 글을 다시 업데이트한다.</p>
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
