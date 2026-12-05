# -*- coding: utf-8 -*-
"""5차 국가철도망 신규 노선 정보 글(사이트) — posts/rail-plan-5th-new-lines.html 생성.
  python3 build_post.py   (이미지는 posts/images/rail-plan-5th-new-lines/ 에 미리 둔다)
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lines import LINES, CAT_NAME
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SLUG = 'rail-plan-5th-new-lines'
TITLE = '전국 - 우리 동네에 철도가? 5차 국가철도망 신규 75개 노선 총정리'
DESC = '제5차 국가철도망 구축계획(2026~2035) 공청회 안(12월 4일)에 담긴 신규 철도사업 75개(103.6조원)를 권역별로 정리. 수도권 GTX-D·E·F와 지하철 연장, 지방 광역철도·고속철도, 이월 사업, 확정까지 남은 절차. 확정 전 계획이다.'
IMG = f'images/{SLUG}/'

def img(f, alt, cap):
    return (f'<figure class="rf"><img src="{IMG}{f}" alt="{alt}" loading="lazy" style="width:100%;display:block;">'
            f'<figcaption>{cap}</figcaption></figure>')

def table(region):
    rows = [l for l in LINES if l[2] == region]
    new = [l for l in rows if l[3] == 'new']; carry = [l for l in rows if l[3] == 'carry']
    h = '<div class="tablewrap"><table class="rt"><thead><tr><th>사업</th><th>분류</th></tr></thead><tbody>'
    for nm, cat, reg, st, pts, note in new:
        h += f'<tr><td><b>{nm}</b><br><span class="rn">{note}</span></td><td>{CAT_NAME[cat]}</td></tr>'
    h += '</tbody></table></div>'
    if carry:
        h += '<p class="note">이월 사업(4차 계획에서 넘어옴): ' + ' · '.join(l[0] for l in carry) + '</p>'
    return h, len(new), len(carry)

def build():
    src = open(os.path.join(ROOT, 'posts', 'unsold-stats-2026-10.html'), encoding='utf8').read()
    head = src[:src.find('<body')]
    head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="https://www.brandongsan.com/posts/{SLUG}.html">', head)
    head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, flags=re.S)
    head = re.sub(r'<!-- brand-icons -->.*?(?=\n)', '', head)
    head = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{DESC}">', head)
    css = ('<style>.rf{margin:22px 0}.rf figcaption{font-size:12.5px;color:#8A8A8A;margin-top:7px;line-height:1.6}'
           '.rt{width:100%;border-collapse:collapse;font-size:14px;line-height:1.55}.rt th{text-align:left;border-bottom:2px solid #111;padding:8px 6px;font-size:13px;white-space:nowrap}'
           '.rt td{border-bottom:1px solid #E3E3E3;padding:9px 6px;vertical-align:top;word-break:keep-all}.rt td:nth-child(2){color:#555;font-size:13px;width:34%}.rt .rn{font-size:13px;color:#8A8A8A}'
           '.warn{border:1px solid #111;padding:14px 16px;margin:18px 0;font-size:14.5px;line-height:1.7}.warn b{color:#111}'
           '.subline{font-size:14px;color:#555;margin:10px 0 0}.sec-reg{font-size:13px;color:#8A8A8A;font-weight:400}'
           '@media(max-width:600px){.rt{font-size:13px}}</style>\n')
    head = head.replace('</head>', css + '</head>')

    T = {r: table(r) for r in ['수도권', '충청', '호남', '영남', '강원']}
    n_new = sum(1 for l in LINES if l[3] == 'new')

    body = f'''<body>
<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/realestate.html">☰ 목록</a></div></div>
<div class="wrap">
<div class="titleblock"><h1>{TITLE}</h1><p class="subline">제5차 국가철도망 구축계획(2026~2035) 공청회 안 · 12월 4일 · 확정 전</p></div>
<div class="byline"><span class="avatar">브</span><span class="who">브동산</span><span class="dot">·</span><span class="when">2026. 12. 5</span><span class="tag">철도 리포트 No.002</span></div>
</div>
<div class="hairline"></div>
<div class="wrap content">
<div class="cover"><img src="{IMG}map-korea.png" alt="5차 국가철도망 신규 노선 전국 개략 지도" style="width:100%;display:block;"></div>
<div class="cover-cap">지도: 브동산 제작 개략도 — 공청회 신규 사업 중 이름에 끝점이 나온 사업을 직선으로 이었다. 실제 노선이 아니며, 경계 통계청·물 © Mapbox © OpenStreetMap</div>

<section id="s1"><h2>1. 핵심 요약 — 10년 철도 지도, 무엇이 새로 들어갔나</h2>
<p class="lede">국토교통부와 한국교통연구원은 12월 4일 대전 국가철도공단에서 제5차 국가철도망 구축계획(2026~2035) 공청회를 열고 신규 철도사업 75개를 공개했다. 신규 사업비는 103.6조원이다. 아직 공청회 안이고, 철도산업위원회 심의를 거쳐 연내 확정·고시할 예정이다.</p>
<dl class="summary-brief" aria-label="핵심 정보">
<div><dt>01 · 무엇</dt><dd>앞으로 10년 동안 국가가 깔 철도 노선을 정하는 <strong>법정 계획</strong>(철도건설법). 여기 들어가야 예비타당성조사·기본계획 같은 다음 절차를 밟을 수 있다.</dd></div>
<div><dt>02 · 규모</dt><dd>신규 사업 <strong>75개 · 103.6조원</strong>. 4차 계획 신규 사업비(약 43조원)의 2.4배다. 4차에서 넘어온 이월 사업도 함께 실렸다.</dd></div>
<div><dt>03 · 수도권</dt><dd><strong>GTX-D·E·F</strong>, 경기남부광역철도, 서울 6호선 남양주·2호선 신정지선 김포·위례신사선 하남·8호선 의정부 연장 등.</dd></div>
<div><dt>04 · 지방</dt><dd>신규 사업비의 <strong>약 60%를 비수도권</strong>에 배정했다고 발표됐다. 중부권 동서횡단철도, 원주~춘천, 전주~김천, 대전~전주, 가덕도신공항 연결선 등.</dd></div>
<div><dt>05 · 남은 절차</dt><dd>공청회 의견 반영 → 철도산업위원회 심의 → <strong>연내 확정·고시</strong>. 계획에 들어간 뒤에도 예타·설계·착공까지 수년이 걸린다.</dd></div>
</dl>
<div class="stat-pair"><div class="stat-box"><div class="sk">신규 철도사업</div><div class="sv">75<span style="font-size:15px;font-weight:400;"> 개</span></div><div class="sbar"><div style="width:100%"></div></div></div><div class="stat-box"><div class="sk">신규 사업비</div><div class="sv">103.6<span style="font-size:15px;font-weight:400;"> 조원</span></div><div class="sbar"><div style="width:100%"></div></div></div></div>
<div class="warn"><b>확정 전 계획이다.</b> 이 글의 노선·숫자는 12월 4일 공청회 발표(보도 기준)이며, 확정·고시 과정에서 바뀔 수 있다. 지도의 선은 사업 이름의 두 끝점을 이은 개략선이고 실제 노선·역 위치가 아니다. 권역별 표는 공청회 발표 목록을 정리한 보도(철도경제신문) 기준으로 브동산이 나눈 것이며(GTX-D·E·F는 한 건), 75개 전체 세부 목록은 확정 고시 때 다시 확인이 필요하다.</div>
</section>

<section id="s2"><h2>2. 보도자료로 본 5차 계획의 방향</h2>
<p>국토교통부는 공청회 이틀 전인 12월 2일 「앞으로 10년, 대한민국 철도지도 어떻게 달라질까?」라는 보도자료를 냈다. 핵심은 두 가지다. 신규 철도사업 투자를 크게 늘리고, 5극3특 지방 주도 성장과 3대 메가프로젝트를 받쳐 전국 어디서나 철도 혜택을 고르게 누리게 한다는 것이다.</p>
{img('molit-release-p1.jpg', '국토교통부 12월 2일 보도자료 1쪽', '자료: 국토교통부 보도자료(2026.12.2) 1쪽 화면 갈무리 — 공공누리 제1유형')}
<p>보도자료에 따르면 계획(안)은 지방정부의 철도사업 건의, 사업별 타당성 검토, 전문가 자문과 국민 의견수렴을 거쳐 만들었다. 11월에는 약 11.4만 명이 참여한 국민 설문조사와 11월 13일 의견수렴 행사가 있었다. 인구 감소와 수도권 집중 같은 국토 구조 변화를 고려해 지역별 철도 수요뿐 아니라 국토균형발전과 미래 성장 잠재력까지 반영했다고 밝혔다.</p>
<p>공청회에서는 경제적 파급효과 362.1조원, 고용 약 90만 명 효과도 함께 제시됐다. 고속철도망은 지금의 4×4 격자에서 5×5 격자로 넓히는 방향이다.</p>
</section>

<section id="s3"><h2>3. 수도권 — 새로 들어간 노선 {T['수도권'][1]}개 <span class="sec-reg">(이월 {T['수도권'][2]}개 별도)</span></h2>
<p>수도권 신규 사업은 크게 세 갈래다. GTX를 D·E·F로 넓히는 광역급행, 새 주택단지로 서울 지하철을 끌어오는 연장선, 그리고 수서~평택·의왕~천안처럼 열차가 몰리는 구간을 넓히는 병목 해소다.</p>
{img('map-metro.png', '수도권 신규 노선 개략 지도', '지도: 브동산 제작 개략도 — GTX-D는 보도된 동서축(인천공항·김포 → 부천 → 강남 → 팔당 방면)을 개략으로 그렸다. GTX-E·F와 경기남부광역철도는 경로가 공개되지 않아 표에만 실었다.')}
{img('molit-p42-map.jpg', '공청회 자료 42쪽 수도권 노선도', '자료: 국토교통부·한국교통연구원 「제5차 국가철도망 구축계획(2026~2035) 공청회」 발표자료(2026.12.4) 42쪽 수도권 노선도 일부 — 빨간 선이 신규사업이다.')}
{T['수도권'][0]}
<p class="note">경기남부광역철도(잠실~판교~광교~봉담 방면)는 <a href="https://www.brandongsan.com/posts/gyeonggi-nambu-railway-5th-plan.html">철도 리포트 No.001</a>에서 따로 자세히 정리했다.</p>
<h3>GTX-D·E·F — 부천이 환승 거점으로</h3>
<p>GTX-D는 인천공항·김포에서 부천을 지나 강남권, 팔당·원주 방면으로 가는 동서축으로 보도됐다. 경기도는 GTX-D·E·F 세 노선 사업비를 모두 21.6조원으로 제시했다. 부천종합운동장역은 7호선·서해선·GTX-B에 GTX-D·F가 더해지는 환승역으로, 부천 대장역은 GTX-D·E와 대장홍대선이 만나는 역으로 거론된다.</p>
{img('aerial-bucheon.jpg', '부천종합운동장역 일대 위성사진', '위성: © Mapbox © OpenStreetMap — 부천종합운동장 일대')}
<h3>서울 지하철 연장 — 새 집이 들어서는 곳으로</h3>
<p>'신규 주택공급 대응'으로 분류된 신규 사업은 서울 6호선 남양주 연장, 2호선 신정지선 김포 연장, 위례신사선 하남 연장 세 개다. 고양신사선·제2경인선·신구로선·위례삼동선 등 9개는 4차에서 넘어온 이월 사업이다. 'GTX 확대' 분류에는 서울 8호선 의정부 연장, 고양은평선 일산 연장, 위례과천선 의왕 연장, 광명시흥선이 들어갔다.</p>
{img('aerial-namyangju.jpg', '남양주 덕소 일대 위성사진', '위성: © Mapbox © OpenStreetMap — 6호선 남양주 연장 방면(역 위치는 미정)')}
{img('aerial-gimpo.jpg', '김포 고촌 일대 위성사진', '위성: © Mapbox © OpenStreetMap — 2호선 신정지선 김포 연장 방면(역 위치는 미정)')}
{img('aerial-uijeongbu.jpg', '의정부역 일대 위성사진', '위성: © Mapbox © OpenStreetMap — 8호선 의정부 연장 방면(역 위치는 미정)')}
<h3>병목 해소 — 이미 다니는 열차를 더 많이</h3>
<p>수서고속선 수서~평택 2복선화, 경부일반선 의왕~천안 3복선화, 경강선 삼동~부발 2복선화가 신규로 들어갔다. 공청회에서는 의왕~수원 구간 혼잡도가 120%에서 60%로, 수서분기~평택분기는 86%에서 43%로 낮아진다는 분석이 나왔다.</p>
{img('molit-p47-time.jpg', '공청회 자료 47쪽 수도권 통행시간 단축', '자료: 국토교통부·한국교통연구원 「제5차 국가철도망 구축계획(2026~2035) 공청회」 발표자료(2026.12.4) 47쪽 — 수도권 지역별 통행시간 단축 예시')}
<p>공청회 자료에는 송파~화성 66분→36분, 김포~강동 78분→35분, 양재~의왕 33분→24분도 함께 실렸다. 아래는 가장 많이 줄어드는 두 구간과 혼잡도를 다시 그린 그래프다.</p>
{img('chart-time.png', '개통 전후 이동시간과 혼잡도 그래프', '그래프: 브동산 제작 — 수치는 국토교통부·한국교통연구원 공청회 발표(보도 기준)')}
<p>경기도는 도내 사업 29개(고속 2·일반 6·광역 21)가 반영됐다고 집계했다. 이 숫자는 이월 사업과 경기도가 함께 걸친 사업을 포함한 경기도 기준이라 위 표의 개수와 다를 수 있다.</p>
</section>

<section id="s4"><h2>4. 충청 — 동서로 잇고 세종으로 <span class="sec-reg">(신규 {T['충청'][1]}개)</span></h2>
<p>충청권의 대표 사업은 서산에서 천안·청주를 지나 울진까지 잇자고 지자체들이 건의해 온 중부권 동서횡단철도다. 대전 정부청사와 청주공항을 잇는 충청권 광역급행철도(CTX)는 서대전까지 늘리는 안이 들어갔다. 고속철도 세종 연결선과 중부내륙선 감곡~충북혁신도시 지선은 행정기관 이전 수요에 대응한 사업으로 분류됐다.</p>
{T['충청'][0]}
<p class="note">'CTX~진해선'은 공청회 발표 목록을 정리한 보도의 표기를 그대로 옮겼다. 정확한 구간은 확정 고시에서 확인이 필요하다.</p>
</section>

<section id="s5"><h2>5. 호남 — 전주를 사방으로 <span class="sec-reg">(신규 {T['호남'][1]}개)</span></h2>
<p>전주는 대전~전주, 전주~김천 두 신규 사업의 끝점이다. 광주는 화순과 잇는 광역철도와 광주 신산업선이, 전북은 전북권 광역철도와 익산 국가식품클러스터 인입선이 들어갔다. 고흥 우주선은 나로우주센터가 있는 고흥으로 가는 산업 철도다.</p>
{T['호남'][0]}
</section>

<section id="s6"><h2>6. 영남 — 두 신공항을 잇는 철도 <span class="sec-reg">(신규 {T['영남'][1]}개)</span></h2>
<p>영남은 신규 사업 수가 수도권 다음으로 많다. 가덕도신공항은 울산(태화강)과 잇는 광역철도, 동대구~창원~가덕도신공항 고속화, 녹산~진해 광역철도로 둘러싸인다. 대구경북신공항 쪽은 김천구미~신공항~의성, 신공항 광역철도 안동 연장, 통합신공항 순환 광역철도가 들어갔다.</p>
{T['영남'][0]}
{img('aerial-gadeok.jpg', '가덕도 위성사진', '위성: © Mapbox © OpenStreetMap — 가덕도')}
</section>

<section id="s7"><h2>7. 강원·제주 — 원주~춘천이 들어갔다 <span class="sec-reg">(강원 신규 {T['강원'][1]}개)</span></h2>
<p>강원은 원주~춘천, 평창정선선, 태백영동선 세 개가 신규다. 원주~춘천은 강원 남북을 잇는 사업으로 강원도가 가장 공을 들여 온 노선이다. 공청회 신규 목록에서 제주 노선은 보이지 않았다.</p>
{T['강원'][0]}
{img('aerial-wonju.jpg', '원주 혁신도시 일대 위성사진', '위성: © Mapbox © OpenStreetMap — 원주 혁신도시 일대')}
</section>

<section id="s8"><h2>8. 이번에 빠진 노선 — 추가검토 35개</h2>
<p>신규 75개 밖에 '추가검토사업' 35개가 따로 공개됐다. 장래에 추진할 대상이라는 뜻이고, 이번 10년 계획의 신규 사업은 아니다. 보도에 따르면 신천신림선, 대장홍대선 청라 연장, 의성~영덕선, KTX 파주 연장, 서울 3호선 양주 연장 등이 여기에 들어갔다. 우리 동네 노선이 신규 목록에 없다면 이 추가검토 목록에 있는지 확인해 볼 만하다.</p>
<p>4차 계획에서 넘어온 이월 사업은 이번에도 다시 실렸다. 계획에 들어갔다고 바로 착공하는 것은 아니라는 뜻이기도 하다.</p>
</section>

<section id="s9"><h2>9. 확정까지 — 우리 동네 노선, 이렇게 읽자</h2>
<ul>
<li><b>지금은 '안'이다.</b> 공청회 의견을 반영한 뒤 철도산업위원회 심의를 거쳐 연내 확정·고시된다. 노선이 빠지거나 더해질 수 있다.</li>
<li><b>계획 반영 = 개통이 아니다.</b> 국가철도망 계획에 들어간 뒤에도 예비타당성조사, 기본계획, 설계, 착공을 거친다. 이월 사업이 많다는 것이 그 시간을 보여 준다.</li>
<li><b>역 위치는 아직 없다.</b> 이 단계에서는 '어디와 어디를 잇는다'까지다. 집을 고를 때 '역 예정지' 홍보 문구는 고시 내용과 꼭 대조하자.</li>
</ul>
<p>확정 고시가 나오면 바뀐 점을 같은 방식으로 다시 정리한다. 관심 지역의 청약·미분양 단지는 <a href="https://www.brandongsan.com/realestate.html">부동산이야기</a>에서 브동산 적정가와 함께 볼 수 있다.</p>
</section>
<section id="related"><h2>부동산이야기의 다른 포스팅</h2><div class="related-list"><a class="related-item" href="https://www.brandongsan.com/posts/gyeonggi-nambu-railway-5th-plan.html"><span class="r-tag">철도 리포트 No.001</span><span class="r-title">경기남부광역철도, 5차 철도망 들어갔다… 그럼 언제 타나?</span></a><a class="related-item" href="https://www.brandongsan.com/posts/unsold-stats-2026-10.html"><span class="r-tag">미분양 통계 No.001</span><span class="r-title">10월 미분양 통계 — 천안 6,847호로 1위</span></a><a class="related-item" href="https://www.brandongsan.com/jupjup/"><span class="r-tag">줍줍찬스</span><span class="r-title">전국 미분양 줍줍 현황 — 선착순 동·호 지정 단지 모아 보기</span></a></div><div class="list-more"><a class="btn-list" href="https://brandongsan.com/realestate.html">부동산이야기 목록 전체보기</a></div></section>
</div>

<footer>
  <div class="wrap">
    <div class="hairline" style="margin-bottom:20px;"></div>
    <p>
      본 콘텐츠는 <b>브동산</b>이 국토교통부 보도자료(2026.12.2)와 제5차 국가철도망 구축계획 공청회(2026.12.4, 국토교통부·한국교통연구원) 발표 내용을 보도를 통해 정리한 정보성 콘텐츠이며, 확정 고시 전 계획(안)이다. 투자 권유가 아니다. 지도는 브동산이 사업 이름의 끝점을 이어 그린 개략도로 실제 노선이 아니다(경계 통계청, 물·위성 © Mapbox © OpenStreetMap). 보도자료·공청회 자료 화면은 출처 국토교통부·한국교통연구원(공공누리 제1유형).
    </p>
  </div>
</footer>
</body>
</html>
'''
    out = os.path.join(ROOT, 'posts', SLUG + '.html')
    open(out, 'w', encoding='utf8').write(head + body)
    print(out, n_new)

if __name__ == '__main__':
    build()
