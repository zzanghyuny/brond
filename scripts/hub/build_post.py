# -*- coding: utf-8 -*-
"""수도권 신규 환승센터 9곳(제5차 광역교통시행계획안) 정보 글 생성. 수치는 보도·공식 자료 기준, 위치는 역·나들목 기준 개략."""
import os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SLUG = 'transfer-centers-5th-plan'
TITLE = '경기 - 판교에만 복합환승센터가 2곳? 수도권 신규 환승센터 9곳 위치 총정리 | 제5차 광역교통시행계획안'
DESC = '제5차 대도시권 광역교통시행계획안(2026~2030)에 들어간 수도권 신규 환승센터 9곳의 위치와 역할을 공식 지도, 위성사진, 비행 영상으로 정리했다. 성남역과 대왕판교IC가 1.5km 거리에 함께 들어선 이유도 짚었다.'
IMG = 'images/transfer-centers-5th-plan/'

def fig(f, alt, cap):
    return f'<figure class="rf"><img src="{IMG}{f}" alt="{alt}" loading="lazy" style="width:100%;display:block;"><figcaption>{cap}</figcaption></figure>'

def build():
    src = open(os.path.join(ROOT, 'posts', 'kimpo-2-line-extension.html'), encoding='utf8').read()
    head = src[:src.find('<body')]
    head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="https://www.brandongsan.com/posts/{SLUG}.html">', head)
    head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, flags=re.S)
    head = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{DESC}">', head)
    head = re.sub(r'<meta property="og:[^>]*>\s*', '', head)
    body = f'''<body>
<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/realestate.html">☰ 목록</a></div></div>
<div class="wrap">
<div class="titleblock"><h1>{TITLE}</h1><p class="subline">성남역·대왕판교IC 직선 약 1.5km · 복합환승센터 4곳 + 환승센터 5곳 · 2026.12.8 공청회안 기준, 확정 전</p></div>
<div class="byline"><span class="avatar">브</span><span class="who">브동산</span><span class="dot">·</span><span class="when">2026. 12. 9</span><span class="tag">교통 리포트 No.004</span></div>
</div>
<div class="hairline"></div>
<div class="wrap content">
<div class="cover"><img src="{IMG}map-pangyo.jpg" alt="판교 일대 위성사진, 성남역과 대왕판교IC 표시" style="width:100%;display:block;"></div>
<div class="cover-cap">판교 한복판, 직선 약 1.5km 거리에 복합환승센터 두 곳이 계획됐다. 위성사진: Mapbox(© Mapbox © OpenStreetMap © Maxar), 위치 표시는 역·나들목 기준 개략이며 브동산이 그렸다.</div>

<section id="s1"><h2>1. 핵심 요약 — 왜 판교에 두 곳이나?</h2>
<p class="lede">12월 8일 공개된 「제5차 대도시권 광역교통시행계획(2026~2030)안」에 수도권 신규 환승센터 9곳이 들어갔다. 그중 복합환승센터 4곳 가운데 2곳이 판교에 몰렸다. 성남역과 대왕판교IC다. 같은 동네에 두 곳을 짓는 이유는 둘이 잇는 교통수단이 다르기 때문이다.</p>
<dl class="summary-brief" aria-label="핵심 정보">
<div><dt>01 · 무엇</dt><dd>수도권 신규 환승센터 <strong>9곳</strong>: 복합환승센터 4곳(성남역·대왕판교IC·죽전휴게소·하남드림) + 환승센터 5곳(구일역·용산역·의왕역·송산그린시티·평택역).</dd></div>
<div><dt>02 · 판교 2곳</dt><dd>성남역은 <strong>철도(GTX-A·경강선)</strong>와 버스를, 대왕판교IC는 <strong>경부고속도로</strong>와 광역버스를 잇는다. 두 곳은 직선 약 1.5km 거리다.</dd></div>
<div><dt>03 · 예상 사업비</dt><dd>성남역 856억원, 대왕판교IC 878억원, 죽전휴게소 982억원, 하남드림 1,297억원(4차 환승센터 기본계획 반영 당시 보도 기준).</dd></div>
<div><dt>04 · 국비</dt><dd>정부는 환승센터 국고 지원 비율을 30%에서 50%로 높일 계획이다.</dd></div>
<div><dt>05 · 유의</dt><dd>공청회안이다. 관계기관 협의와 심의를 거쳐 확정·고시된다. 정확한 부지는 대부분 아직 정해지지 않았다.</dd></div>
</dl>
</section>

<section id="s2"><h2>2. 공식 지도로 보기 — 파란 점 9개가 새로 생긴다</h2>
<p>국토교통부가 8월 31일 고시한 「제4차 환승센터 및 복합환승센터 구축 기본계획(2026~2030)」의 수도권 위치도다. 초록 점은 계속사업, 파란 점은 신규사업이다. 이번 광역교통시행계획안에 들어간 9곳이 바로 이 파란 점들이다. 노란 화살표는 서울로 들어오는 광역교통축과 도로 혼잡도(V/C)를 나타낸다.</p>
''' + fig('molit-map35-annotated.jpg', '국토교통부 수도권 환승센터·복합환승센터 35곳 위치도', '자료: 국토교통부 「제4차 환승센터 및 복합환승센터 구축 기본계획」 수도권 사업 35곳 위치도(대한민국 정책브리핑, 2026.8.31, 공공누리). 황동색 원과 설명은 브동산 표시.') + '''
<p>판교·분당 쪽을 보면 대왕판교IC, 성남역, 죽전휴게소 세 개의 파란 점이 한 줄로 붙어 있다. 경부고속도로와 신분당선·GTX-A가 지나는 성남축이다. 하남축의 하남드림까지 더하면 신규 복합환승센터 4곳이 모두 수도권 동남부에 있다.</p>
''' + fig('molit-infographic.jpg', '제4차 환승센터 기본계획 인포그래픽', '자료: 국토교통부 「제4차 환승센터 및 복합환승센터 구축 기본계획」 인포그래픽(대한민국 정책브리핑, 2026.8.31, 공공누리)') + '''
<p class="note">환승센터 기본계획(8월)에 먼저 담긴 사업이 이번 광역교통시행계획안(12월)에도 들어가면서 국비 지원 근거가 하나 더 생겼다. 시행계획은 광역교통시설의 5년 실행계획이다.</p>
</section>

<section id="s3"><h2>3. 위성으로 본 9곳 — 서울 도심부터 평택까지</h2>
''' + fig('map-9sites.jpg', '수도권 신규 환승센터 9곳 위성 지도', '지도: 브동산 작성(Mapbox 위성사진 © Mapbox © OpenStreetMap © Maxar). 위치는 역·나들목·지구 기준 개략이며 실제 부지와 다를 수 있다.') + '''
<div class="tablewrap"><table class="rt"><thead><tr><th>이름</th><th>구분</th><th>잇는 것</th></tr></thead><tbody>
<tr><td><b>성남역</b><br><span class="rn">성남 분당구</span></td><td>복합</td><td>GTX-A·경강선 + 버스</td></tr>
<tr><td><b>대왕판교IC</b><br><span class="rn">성남 분당구</span></td><td>복합</td><td>경부고속도로 + 광역버스</td></tr>
<tr><td><b>죽전휴게소</b><br><span class="rn">용인 수지구</span></td><td>복합</td><td>경부고속도로 + 광역버스</td></tr>
<tr><td><b>하남드림</b><br><span class="rn">하남 천현동</span></td><td>복합</td><td>중부고속도로 휴게소 + 지하철 3호선 연장 + 버스</td></tr>
<tr><td><b>용산역</b></td><td>환승</td><td>철도역 연계</td></tr>
<tr><td><b>구일역</b></td><td>환승</td><td>1호선 + 광명 철산 방면 보행통로</td></tr>
<tr><td><b>의왕역</b></td><td>환승</td><td>철도역 연계</td></tr>
<tr><td><b>송산그린시티</b></td><td>환승</td><td>신도시 광역 연계</td></tr>
<tr><td><b>평택역</b></td><td>환승</td><td>철도역 연계</td></tr>
</tbody></table></div>
<p class="note">복합 = 복합환승센터(상업·업무 기능을 함께 넣는 거점). 출처: 한국경제·비즈워치·재경일보(2026.12.8~9), 세계환경신문(하남드림), 더팩트(구일역).</p>
</section>

<section id="s4"><h2>4. 판교에 왜 두 곳이나? — 철도 허브와 고속도로 허브</h2>
<p>두 센터는 이름만 비슷하고 하는 일이 다르다. 성남역은 철도에서 버스로, 대왕판교IC는 고속도로 버스에서 판교 업무지구로 갈아타는 곳이다.</p>
''' + fig('drone-seongnam.jpg', '성남역 일대 위성 조감', '성남역(GTX-A·경강선) 일대. 위성사진 비행 영상의 한 장면(드론 시점 재현). © Mapbox © OpenStreetMap © Maxar') + '''
<p><b>성남역 복합환승센터</b>는 GTX-A와 경강선이 서는 역에 버스를 붙이는 사업이다. 성남시의회 쪽 설명으로는 앞으로 월곶판교선(2030년 예정)과 8호선 연장(2036년 예정)까지 지나게 된다. 부지 후보로는 성남시 용역에서 나들이공원 환승주차장과 역 주변 재건축 부지의 공공기여를 활용하는 방안이 거론됐다.</p>
''' + fig('drone-pangyoic.jpg', '대왕판교IC 일대 위성 조감', '경부고속도로 판교 나들목(대왕판교로 접속부) 일대. 위성사진 비행 영상의 한 장면(드론 시점 재현). © Mapbox © OpenStreetMap © Maxar') + '''
<p><b>대왕판교IC 복합환승센터</b>는 경부고속도로로 오가는 광역버스를 판교테크노밸리와 제2·3판교로 바로 잇는 사업이다. 출퇴근 버스를 고속도로 가까이에서 갈아타게 해 판교 안 도로 정체를 줄이겠다는 구상이다.</p>
<p><b>죽전휴게소 복합환승센터</b>는 그보다 남쪽 약 7km, 경부고속도로 서울 방향 길목이다. 서울 진입 정체 구간 앞에서 광역버스 환승을 받아 주는 역할로, 미래 도심항공교통(UAM) 정류장 연계도 함께 언급됐다.</p>
<figure class="rf"><video src="{IMG}drone-flyover.mp4" poster="{IMG}drone-seongnam.jpg" controls muted playsinline preload="none" style="width:100%;display:block;"></video><figcaption>영상: 브동산 제작 — 판교테크노밸리 → 대왕판교IC → 성남역 → 죽전휴게소 위성사진 비행 영상(드론 시점 재현, 약 12초). © Mapbox © OpenStreetMap © Maxar</figcaption></figure>
''' + fig('drone-bundang.jpg', '분당 경부고속도로 남쪽 방향 위성 조감', '경부고속도로를 따라 죽전휴게소 쪽으로 내려가는 구간. © Mapbox © OpenStreetMap © Maxar') + '''
</section>

<section id="s5"><h2>5. 돈은 얼마나 드나 — 4곳 합쳐 약 4,000억원</h2>
''' + fig('chart-cost.png', '수도권 신규 복합환승센터 4곳 예상 사업비', '예상 사업비는 8월 환승센터 기본계획 반영 당시 보도·지자체 발표 기준이며 확정 금액이 아니다. 브동산 작성.') + '''
<p>보도된 예상 사업비를 더하면 네 곳 합계는 약 4,013억원이다. 지금은 환승센터 사업비의 30%를 국비로 지원하는데, 정부는 이를 광역도로·광역BRT와 같은 50%로 높이겠다고 했다. 국비 비율이 오르면 지자체가 사업을 시작할 여력이 커진다.</p>
</section>

<section id="s6"><h2>6. 큰 그림 — 149조6천억원짜리 5년 계획의 일부</h2>
''' + fig('chart-plan.png', '제5차 광역교통시행계획안 사업비 구성', '자료: 대광위 공청회 발표(2026.12.8) 보도 기준. 브동산 작성.') + '''
<p>시행계획안 전체는 180개 사업, 149조6천억원이다. 광역철도가 65개 122조원으로 대부분이고, 환승센터는 50개 21조1천억원이다. 정부는 계획이 이뤄지면 수도권 광역 대중교통 출퇴근 시간이 지난해 72분에서 2030년 64.8분으로 줄어든다고 봤다.</p>
<p>환승센터 기본계획의 목표도 함께 볼 만하다. 서울로 들어오는 광역버스를 거점에서 돌려보내는 비율(회차율)을 2025년 37.1%에서 2030년 52.4%로 높이고, 주요 철도역 20곳의 평균 환승거리를 303m에서 174m로 줄이는 것이다.</p>
</section>

<section id="s7"><h2>7. 남은 절차 — 계획안에서 착공까지</h2>
<ul>
<li><b>확정·고시.</b> 공청회 의견과 관계기관 협의, 심의를 거쳐 확정된다. 보도마다 연내 또는 내년 확정으로 시점이 다르게 나온다.</li>
<li><b>부지와 사업 방식.</b> 성남역처럼 부지 후보만 거론된 곳이 많다. 재건축 공공기여나 도로공사 휴게소 개발처럼 다른 사업과 엮인 곳은 그 일정에 따라 움직인다.</li>
<li><b>국비 비율.</b> 30%→50% 상향은 시행령 개정이 필요하다.</li>
</ul>
<p class="note">국가계획에 반영됐다고 해서 사업비와 착공 시기가 확정되는 것은 아니다. 타당성과 재원, 개발계획을 구체화해야 공사로 이어진다.</p>
</section>

<section id="s8"><h2>8. 결론 — 판교는 '철도 허브 + 고속도로 허브'를 같이 받는다</h2>
<p>판교에 복합환승센터가 두 곳인 건 중복이 아니라 역할 분담이다. 성남역은 GTX-A·경강선을 중심으로 한 철도 환승, 대왕판교IC는 경부고속도로 광역버스 환승을 맡는다. 남쪽 죽전휴게소까지 더하면 성남축에만 세 곳이 몰린다.</p>
<p>다만 아직 공청회안이고, 부지와 일정은 대부분 정해지지 않았다. 확정 고시와 부지 결정이 나오면 이 글을 업데이트한다.</p>
</section>
<section id="related"><h2>부동산이야기의 다른 포스팅</h2><div class="related-list">
<a class="related-item" href="https://www.brandongsan.com/posts/kimpo-2-line-extension.html"><span class="r-tag">철도 리포트 No.003</span><span class="r-title">서울 2호선 신정지선 김포 연장 총정리 | 대광위 지도로 본 예상 노선</span></a>
<a class="related-item" href="https://www.brandongsan.com/posts/rail-plan-5th-new-lines.html"><span class="r-tag">철도 리포트 No.002</span><span class="r-title">전국 - 우리 동네에 철도가? 5차 국가철도망 신규 노선 총정리</span></a>
</div></section>
</div>
<footer>
  <div class="wrap">
    <div class="hairline" style="margin-bottom:20px;"></div>
    <p>
      본 콘텐츠는 <b>브동산</b>이 정부 발표 자료와 언론 보도를 모아 정리한 정보성 콘텐츠이며, 부동산 투자 권유가 아니다. 환승센터 위치는 역·나들목 기준 개략이고, 사업비·일정은 계획안 기준으로 확정 고시와 이후 절차에 따라 달라질 수 있다.
    </p>
  </div>
</footer>
</body>
</html>
'''
    body = body.replace('{IMG}', IMG)
    out = os.path.join(ROOT, 'posts', SLUG + '.html')
    open(out, 'w', encoding='utf8').write(head + body)
    print(out)

if __name__ == '__main__':
    build()
