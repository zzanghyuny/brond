# -*- coding: utf-8 -*-
"""분양가상한제 가격 역사 정보 글(사이트) — posts/bunsangje-price-history.html 생성."""
import os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SLUG = 'bunsangje-price-history'
TITLE = '서울 - 분양가상한제 가격 역사 | 원베일리 5,669만에서 디에이치 반포124 9,768만까지, 약 6년 만에 72% 올랐다'
DESC = '2021년 래미안 원베일리(3.3㎡당 5,669만원)부터 2026년 12월 디에이치 반포124(9,768만원)까지, 분양가상한제 역대 최고가가 어떻게 바뀌어 왔는지 계보와 제도 연표, 가격이 오르는 구조를 정리했다.'
IMG = f'images/{SLUG}/'

def img(f, alt, cap):
    return (f'<figure class="rf"><img src="{IMG}{f}" alt="{alt}" loading="lazy" style="width:100%;display:block;">'
            f'<figcaption>{cap}</figcaption></figure>')

def build():
    src = open(os.path.join(ROOT, 'posts', 'unsold-stats-2026-10.html'), encoding='utf8').read()
    head = src[:src.find('<body')]
    head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="https://www.brandongsan.com/posts/{SLUG}.html">', head)
    head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, flags=re.S)
    head = re.sub(r'<!-- brand-icons -->.*?(?=\n)', '', head)
    head = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{DESC}">', head)
    css = ('<style>.rf{margin:22px 0}.rf figcaption{font-size:12.5px;color:#8A8A8A;margin-top:7px;line-height:1.6}'
           '.rt{width:100%;border-collapse:collapse;font-size:14px;line-height:1.55}.rt th{text-align:left;border-bottom:2px solid #111;padding:8px 6px;font-size:13px;white-space:nowrap}'
           '.rt td{border-bottom:1px solid #E3E3E3;padding:9px 6px;vertical-align:top;word-break:keep-all}.rt .rn{font-size:13px;color:#8A8A8A}'
           '.warn{border:1px solid #111;padding:14px 16px;margin:18px 0;font-size:14.5px;line-height:1.7}'
           '.subline{font-size:14px;color:#555;margin:10px 0 0}@media(max-width:600px){.rt{font-size:13px}}</style>\n')
    head = head.replace('</head>', css + '</head>')

    body = f'''<body>
<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/realestate.html">☰ 목록</a></div></div>
<div class="wrap">
<div class="titleblock"><h1>{TITLE}</h1><p class="subline">디에이치 반포124 3.3㎡당 9,768만원 확정(2026.12.4) · 분상제 역대 최고가 계보</p></div>
<div class="byline"><span class="avatar">브</span><span class="who">브동산</span><span class="dot">·</span><span class="when">2026. 12. 5</span><span class="tag">정보 리포트 No.001</span></div>
</div>
<div class="hairline"></div>
<div class="wrap content">
<div class="cover"><img src="{IMG}chart-record-history.png" alt="분양가상한제 역대 최고가 계보 그래프" style="width:100%;display:block;"></div>
<div class="cover-cap">그래프: 브동산 작성 — 언론 보도의 분양가 결정액 기준(3.3㎡당). 날짜는 결정·확정 시점이다.</div>

<section id="s1"><h2>1. 핵심 요약 — 약 6년 동안 최고가 기록이 다섯 번 경신됐다</h2>
<p class="lede">12월 4일 서초구 분양가심사위원회가 디에이치 반포124의 일반분양가를 3.3㎡당 9,768만원으로 확정했다. 분양가상한제 적용 단지 가운데 역대 최고가다. 직전 기록인 래미안 트리니원(8,484만원)보다 1,284만원, 15.1% 높다.</p>
<dl class="summary-brief" aria-label="핵심 정보">
<div><dt>01 · 계보</dt><dd>2021년 1월 래미안 원베일리 <strong>5,669만원</strong> → 메이플자이 6,705만원 → 래미안 원펜타스 6,737만원 → 청담르엘 7,209만원 → 래미안 트리니원 8,484만원 → 디에이치 반포124 <strong>9,768만원</strong>.</dd></div>
<div><dt>02 · 속도</dt><dd>약 6년(5년 11개월) 동안 72.3% 올랐다. 기록을 쓴 여섯 단지 중 다섯이 반포·잠원, 한 곳이 청담이다.</dd></div>
<div><dt>03 · 왜 높나</dt><dd>상한제 가격은 택지비(감정평가)와 기본형건축비, 가산비를 더해 정한다. 시세가 오르면 감정평가 택지비가 따라 오르고, 건축비는 연 2회 고시로 오른다.</dd></div>
<div><dt>04 · 84㎡로 보면</dt><dd>원펜타스 최고 23.3억원 → 트리니원 평균 26.64억원 → 반포124 약 33.2억원(추정)이다.</dd></div>
<div><dt>05 · 유의</dt><dd>상한제 가격은 시세 이하로 묶는 제도의 결과지만, 반포에서는 시세와의 간격이 20~30억원으로 거론돼 현금 동원력이 청약의 조건이 됐다.</dd></div>
</dl>
<div class="warn"><b>3.3㎡당 가격을 쓴 이유.</b> 브동산은 단지 비교에 같은 크기 총액을 쓴다. 이 글은 상한제 최고가가 3.3㎡당 금액으로 발표·보도돼 왔기 때문에 3.3㎡당 가격을 계보의 기준으로 삼고, 84㎡ 총액은 따로 덧붙였다. 평당가는 층·타입 평균이라 개별 세대 가격과 다르다.</div>
</section>

<section id="s2"><h2>2. 분양가상한제는 어떻게 가격을 정하나</h2>
<p>분양가상한제 적용 단지의 분양가는 택지비, 기본형건축비, 가산비를 합산해 정한다. 사업주체가 구청 분양가심사위원회에 심사를 신청하면 택지비와 건축비 등을 검증해 심의로 결정된다. 이번 반포124 심의에서도 쟁점은 학교용지 확보·조성 비용 등 가산비를 어디까지 인정하느냐였다고 보도됐다.</p>
<ul>
<li><b>택지비.</b> 감정평가로 정한다. 래미안 원펜타스는 3년 전(2021년) 조합이 받은 택지비 감정(3.3㎡당 4,169만원)이 적용돼, 조합이 신청한 약 7,500만원보다 크게 낮은 6,737만원에 결정됐다. 택지비를 언제 평가했느냐가 최고가의 간격을 바꾼 사례다.</li>
<li><b>기본형건축비.</b> 국토교통부가 정기 고시하는 표준 건축비다. 연 2회 정기 고시하고 물가 변동이 크면 추가로 고시한다.</li>
<li><b>가산비.</b> 기본형에 포함되지 않는 추가 비용이다. 심의 때 어디까지 인정하느냐가 쟁점이 된다.</li>
</ul>
</section>

<section id="s3"><h2>3. 제도 연표 — 만들고, 풀고, 되살렸다</h2>
<div class="tablewrap"><table class="rt"><thead><tr><th>시기</th><th>일</th></tr></thead><tbody>
<tr><td><b>1977</b></td><td>정부가 처음 분양가를 규제했다(분양상한가). 이후 침체·과열에 따라 규제를 풀고 조이기를 반복했다.</td></tr>
<tr><td><b>2007.9</b></td><td>민간택지의 모든 공동주택으로 분양가상한제를 확대했다.</td></tr>
<tr><td><b>2015.4</b></td><td>공공택지를 뺀 민간택지의 상한제를 사실상 폐지(적용 기준 대폭 완화)했다.</td></tr>
<tr><td><b>2019.11</b></td><td>서울 일부 지역을 대상으로 지정하며 민간택지 상한제를 부활시켰다.</td></tr>
<tr><td><b>2020.7</b></td><td>유예 기간이 끝나 민간택지 상한제가 본격 시행됐다.</td></tr>
<tr><td><b>2021.1</b></td><td>래미안 원베일리가 3.3㎡당 5,669만원으로 결정됐다. 당시 상한제 역대 최고가였다.</td></tr>
</tbody></table></div>
<p class="note">출처: 경향신문(2020.8), YTN(2019.8), 한국경제 용어사전, 비즈워치(2020.7). 시행일은 보도마다 7월 29일 또는 30일로 달라 '2020년 7월'로 적었다.</p>
</section>

<section id="s4"><h2>4. 최고가 계보 — 기록 여섯 개, 경신 다섯 번</h2>
<div class="tablewrap"><table class="rt"><thead><tr><th>시점·단지</th><th>3.3㎡당</th></tr></thead><tbody>
<tr><td><b>2021.1 · 래미안 원베일리</b><br><span class="rn">서초 반포 · 신반포3차·경남. 직전 HUG 분양가 4,891만원보다 778만원 높았다</span></td><td>5,669만원</td></tr>
<tr><td><b>2023.12 · 메이플자이</b><br><span class="rn">서초 잠원 · 신반포4지구. 상한제 단지로 처음 6,000만원을 넘었다</span></td><td>6,705만원<br><span class="rn">+18.3%</span></td></tr>
<tr><td><b>2024.6 · 래미안 원펜타스</b><br><span class="rn">서초 반포 · 신반포15차. 메이플자이보다 32만원 높았다. 84㎡ 최고 23.3억원</span></td><td>6,737만원<br><span class="rn">+0.5%</span></td></tr>
<tr><td><b>2024.8 · 청담르엘</b><br><span class="rn">강남 청담</span></td><td>7,209만원<br><span class="rn">+7.0%</span></td></tr>
<tr><td><b>2025.9 · 래미안 트리니원</b><br><span class="rn">서초 반포 · 반포주공1단지 3주구. 직전 청담르엘보다 1,275만원 높았다</span></td><td>8,484만원<br><span class="rn">+17.7%</span></td></tr>
<tr><td><b>2026.12 · 디에이치 반포124</b><br><span class="rn">서초 반포 · 반포주공1단지 1·2·4주구. 조합 요구는 1억 100만원, 심의위원 의견은 8,000만원대였다</span></td><td><b>9,768만원</b><br><span class="rn">+15.1%</span></td></tr>
</tbody></table></div>
<p class="note">증가율은 직전 최고가 대비다. 출처: 한경 매거진·서울경제(원펜타스), 비즈한국(트리니원·청담르엘), 경향신문·파이낸셜뉴스(원베일리), SBS Biz(메이플자이), 뉴스핌·MTN·뉴스1·서울경제(반포124). 청담르엘 결정일은 '지난해 8월'로 보도된 시점이다.</p>
{img('chart-record-history.png', '분양가상한제 역대 최고가 계보 그래프', '그래프: 브동산 작성 — 3.3㎡당 결정액, 직전 최고가 대비 증가율 표시')}
<p>흐름에서 눈에 띄는 것은 두 가지다. 첫째, 2023년 12월에서 2024년 6월까지는 6,705만원과 6,737만원으로 제자리였다. 원펜타스가 3년 전 택지비 감정을 적용받았기 때문이다. 둘째, 청담르엘 이후 트리니원과 반포124는 13~15개월 간격으로 1,280만원 안팎씩 뛰었다. 기록이 바뀌는 간격은 원베일리→메이플자이가 약 3년이었지만 이후에는 2개월에서 15개월 사이로 짧아졌다.</p>
</section>

<section id="s5"><h2>5. 지도로 보면 — 기록 네 개가 반포 한 지도에 들어온다</h2>
<p>여섯 번의 경신 가운데 반포 세 곳(원베일리·원펜타스·트리니원)과 이번 반포124가 한 지도에 들어온다. 반포124는 한강변 공사 현장이고, 바로 남쪽에 먼저 입주하는 트리니원이 있다. 같은 반포주공1단지에서 3주구가 8,484만원, 1·2·4주구가 9,768만원으로 1년 사이 15% 차이가 난 셈이다.</p>
{img('map-banpo-sat.jpg', '반포 일대 위성사진과 상한제 최고가 단지 위치', '지도: Mapbox 위성사진에 브동산이 단지 위치를 표시했다. 표시는 개략이며 공사 구역 윤곽이 아니다. © Mapbox © OpenStreetMap')}
<p class="note">구글어스 화면은 이번 글에 쓰지 못했다. 작업 중 구글어스 화면 불러오기가 응답하지 않아 Mapbox 위성사진으로 대체했다.</p>
</section>

<section id="s6"><h2>6. 84㎡ 총액으로 바꿔 보면</h2>
<div class="tablewrap"><table class="rt"><thead><tr><th>단지</th><th>84㎡ 분양가</th></tr></thead><tbody>
<tr><td><b>래미안 원펜타스</b> (2024.6)</td><td>최고 23.3억원</td></tr>
<tr><td><b>래미안 트리니원</b> (2025.9)</td><td>평균 26.64억원<br><span class="rn">입주자모집공고 기준</span></td></tr>
<tr><td><b>디에이치 반포124</b> (2026.12)</td><td>약 33.2억원<br><span class="rn">3.3㎡당 9,768만원 × 약 34평 가정, 공고 전 추정</span></td></tr>
</tbody></table></div>
<p class="note">세 값의 기준(최고가·평균·추정)이 서로 달라 직접 비교는 어렵다. 원펜타스는 asiae 보도, 트리니원은 브동산 청약 글의 공고 기준값, 반포124는 보도와 브동산의 가정이다.</p>
<p>84㎡ 분양가가 25억원을 넘으면 잔금 시점 주택담보대출이 크게 제한된다는 보도가 있다. 가격 기록이 바뀔수록 청약의 문턱이 점수보다 현금으로 옮겨 간다는 뜻이다. 반포124의 시세 대비 위치는 <a href="https://www.brandongsan.com/posts/banpo-dh-classtre.html">디에이치 반포124 적정가 분석</a>에서 브동산 모형으로 계산했고, 직전 단지는 <a href="https://www.brandongsan.com/posts/raemian-trinion.html">래미안 트리니원</a> 글에서 볼 수 있다.</p>
</section>

<section id="s7"><h2>7. 결론 — 상한제 가격도 '시세의 그림자'다</h2>
<p>분양가상한제는 가격을 묶는 제도지만, 최고가 계보는 반대로 움직였다. 택지비는 시세를 반영한 감정평가로, 건축비는 정기 고시로 오르기 때문이다. 같은 제도 안에서도 택지비 감정 시점(원펜타스)이나 가산비 인정 범위(반포124)가 가격의 간격을 바꿨다.</p>
<p>다음 기록은 서울에서 상한제가 적용되는 어느 단지가 쓸지 아직 알 수 없다. 분양가가 확정되면 이 글의 계보와 표를 이어서 업데이트한다.</p>
</section>
<section id="related"><h2>부동산이야기의 다른 포스팅</h2><div class="related-list">
<a class="related-item" href="https://www.brandongsan.com/posts/banpo-dh-classtre.html"><span class="r-tag">청약 언박싱 No.055</span><span class="r-title">서울 - 디에이치 반포124 | 분양가 3.3㎡당 9,768만원 확정, 84㎡ 약 33.2억, 예상 프리미엄 +24.07억</span></a>
<a class="related-item" href="https://www.brandongsan.com/posts/raemian-trinion.html"><span class="r-tag">청약 언박싱 No.078</span><span class="r-title">서울 - 래미안 트리니원 | 반포주공1단지 3주구, 상한제 3.3㎡당 8,484만원</span></a>
</div></section>
</div>

<footer>
  <div class="wrap">
    <div class="hairline" style="margin-bottom:20px;"></div>
    <p>
      본 콘텐츠는 <b>브동산</b>이 언론 보도(분양가 심의 결과)와 분양가상한제 관련 보도·용어사전을 종합해 정리한 정보성 콘텐츠이며, 투자 권유나 청약·매수 대행이 아니다. 3.3㎡당 가격은 결정·확정 시점의 보도 금액이며 타입별·세대별 분양가와 다를 수 있다. 84㎡ 총액은 보도·공고 기준값과 브동산의 가정을 섞어 정리한 참고값이다. 실제 청약 전에는 반드시 청약홈(applyhome.co.kr)과 입주자모집공고문 원문을 확인하기 바란다.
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
