# -*- coding: utf-8 -*-
"""EP.06 사이트 글 본문 + 조립. 이미지는 posts/images/<slug>/ 로 저장한다."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK, SCRIPTS, REPO
from PIL import Image
import gfx06

SL = 'brand-insight-06-costco-membership'
PREV = 'brand-insight-05-luxury-box'
TITLE = '코스트코 멤버십, 왜 입장료를 낼까? 이중요금과 고객 충성도 분석 | 브동산 BRAND INSIGHT'
H1 = '코스트코 멤버십, 왜 입장료를 낼까? — 이중요금과 고객 충성도 분석'
DESC = '코스트코 영업이익의 절반쯤은 멤버십 수수료 수익이다. 2025년 한국 연회비 인상, 유료 회원 8,410만 명과 갱신율 92.3%를 이중요금(Oi 1971)과 지불의 고통·매몰비용 이론으로 따져 봤다.'
DATE = '2026. 12. 30'
IMG = os.path.join(REPO, 'posts', 'images', SL)
os.makedirs(IMG, exist_ok=True)


def photo(src, dst, w=1400, q=82):
    im = Image.open(os.path.join(WK, 'src', 'commons', src)).convert('RGB')
    if im.width > w: im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    im.save(os.path.join(IMG, dst), quality=q, optimize=True)


photo('costco_ssf.jpg', 'cover.jpg'); photo('costco_neihu.jpg', 'food.jpg')
gfx06.share('light', 1400, 700, fam='pt').convert('RGB').save(os.path.join(IMG, 'chart-share.png'), optimize=True)
gfx06.korea_fee('light', 1400, 880, fam='pt').convert('RGB').save(os.path.join(IMG, 'chart-korea.png'), optimize=True)
gfx06.tariff('light', 1400, 720, fam='pt').convert('RGB').save(os.path.join(IMG, 'chart-tariff.png'), optimize=True)

A = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t} ↗</a>'
BODY = f'''<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/brand.html">☰ 목록</a></div></div>

<div class="wrap">
  <div class="titleblock">
    <p class="series-kicker">BRAND INSIGHT · 브랜드의 비밀</p>
    <h1>{H1}</h1>
  </div>
  <div class="byline">
    <span class="avatar">브</span>
    <span class="who">브동산</span>
    <span class="dot">·</span>
    <span class="when">{DATE}</span>
    <span class="tag">BRAND INSIGHT EP.06</span>
  </div>
</div>
<div class="hairline"></div>

<div class="content">
  <div class="wrap">

    <section>
      <div class="photo-block"><img src="images/{SL}/cover.jpg" alt="천장이 높은 창고형 매장 안, 의류가 쌓인 매대가 길게 이어진 모습" style="width:100%;display:block;"><div class="cover-cap">사진: BrokenSphere, Wikimedia Commons(CC BY-SA 3.0) · 미국 코스트코 창고형 매장 내부</div></div>
      <p class="lede">물건을 사기도 전에 돈부터 내고 들어가는 가게가 있다. 코스트코는 연회비를 낸 회원만 들여보내는데, 2026회계연도(2026년 8월 30일 종료) 기준 유료 회원이 8,410만 명이고 갱신율은 미국·캐나다에서 92.3%였다. 입장료를 내고도 매년 다시 낸다는 뜻이다.</p>
      <p>더 눈에 띄는 숫자는 수익 구조다. 멤버십 수수료 수익은 59.07억 달러로 영업이익 116.85억 달러의 절반쯤을 차지했다. 코스트코가 '물건을 파는 회사'이면서 동시에 '회원권을 파는 회사'라는 뜻이다. 이 글은 왜 이런 구조가 가능한지를 이중요금 이론과 행동경제학 연구로 풀고, 2025년 한국 연회비 인상까지 이어서 본다.</p>
      <div class="summary">
        <ul>
          <li><b>회비가 이익의 큰 몫이다.</b> 수수료 수익 59.07억 달러는 영업이익 116.85억 달러의 약 50.6%다(수수료 수익 ÷ 영업이익의 단순 비율이며, 수수료가 전부 이익이라는 뜻은 아니다).</li>
          <li><b>핵심 이론은 이중요금이다.</b> 고정 요금(회비)과 사용 요금(물건값)을 함께 받는 구조로, 월터 오이(Walter Oi, 1971)가 디즈니랜드 사례로 분석했다.</li>
          <li><b>회비는 심리에도 작용한다.</b> 미리 낸 돈은 소비할 때 덜 아프게 느껴지고(Prelec &amp; Loewenstein, 1998), 이미 낸 비용은 계속 쓰게 만드는 경향이 있다(Arkes &amp; Blumer, 1985). 코스트코에 적용한 설명은 브동산의 해석이다.</li>
          <li><b>한국에서도 올랐다.</b> 2025년 5월 골드스타 회원 연회비는 38,500원에서 43,000원(+11.7%)으로 올랐다.</li>
        </ul>
      </div>
    </section>

    <section>
      <h2>1. 입장료를 받는 가게, 어떻게 돌아가나</h2>
      <p>코스트코는 창고형 회원제 매장이다. 연회비를 내야 입장할 수 있고, 매장은 상품 수를 줄이고 대량 포장을 파는 방식으로 운영된다. 이코노미스트(2025년 2월 26일)는 코스트코코리아의 매장당 상품이 약 4,000개로, 일반 대형마트의 10분의 1 수준이라고 보도했다. 같은 보도는 상품 마진율을 코스트코 15.1%, 이마트 26.9%로 비교했다.</p>
      <p>마진을 낮게 눌러 두면 가격은 싸지만 상품 판매만으로는 이익이 얇다. 그 빈틈을 회비가 메운다. 회사 입장에서 회비는 물건 값과 달리 재고가 없고, 매장을 찾는 횟수와 무관하게 먼저 들어오는 돈이다. 소비자 입장에서는 '입장료를 냈으니 싸게 사야 본전'이라는 계산이 생긴다.</p>
      <div class="photo-block"><img src="images/{SL}/food.jpg" alt="카트를 밀며 푸드 코너 앞을 지나는 사람들로 붐비는 창고형 매장" style="width:100%;display:block;"><div class="cover-cap">사진: 玄史生, Wikimedia Commons(CC0) · 대만 내후 코스트코 매장 1층 식품 코너</div></div>
    </section>

    <section>
      <h2>2. 숫자로 보는 멤버십 — 회원 8,410만 명, 수수료 59억 달러</h2>
      <p>코스트코 2026회계연도 연차보고서(10-K)를 요약한 보도들에 따르면 순매출은 2,972.47억 달러, 멤버십 수수료 수익은 59.07억 달러로 전년(53.23억 달러)보다 약 11% 늘었다. 영업이익은 116.85억 달러였다. 수수료 수익을 영업이익으로 나누면 약 50.6%다. 이 글에서는 10-K 원문을 직접 열어 대조하지 못하고 요약 보도를 근거로 썼다.</p>
      <div class="photo-block"><img src="images/{SL}/chart-share.png" alt="코스트코 영업이익 116.85억 달러 중 멤버십 수수료 수익 59.07억 달러가 약 50.6%를 차지하는 막대 그래프" style="width:100%;display:block;"><div class="cover-cap">브동산 자체 제작 · 출처: 코스트코 FY2026 10-K 요약 보도, 비율은 브동산 계산</div></div>
      <p>회원 수도 같이 늘었다. 유료 회원은 전년 8,100만 명에서 8,410만 명으로 늘었고, 갱신율은 미국·캐나다 92.3%, 전 세계 89.8%였다(후행 7~18개월 기준). 갱신율은 '이미 가입했던 회원이 다시 낸 비율'이라, 가격이 싸서 갱신한다는 인과는 이 숫자만으로 증명되지 않는다. 이그제큐티브 회원이 4,230만 명으로 순매출의 약 75.2%를 차지한다는 요약도 있어, 회원 등급별 쏠림이 크다고 읽을 수 있다. 이 부분은 요약 보도 기준이다.</p>
    </section>

    <section>
      <h2>3. 이론 ① 이중요금 — 입장료와 물건값을 따로 받는다</h2>
      <p>이중요금(two-part tariff)은 소비자가 상품을 살 권리에 대해 고정 요금을 내고, 산 만큼 사용 요금을 따로 내는 가격 구조다. 경제학자 월터 오이(Walter Oi)는 1971년 『쿼털리 저널 오브 이코노믹스』 85권 1호에 실린 논문 「디즈니랜드의 딜레마(A Disneyland Dilemma)」에서 이 구조를 분석했다. 놀이공원의 입장권(고정 요금)과 놀이기구 이용권(사용 요금)이 대표 예다.</p>
      <div class="photo-block"><img src="images/{SL}/chart-tariff.png" alt="고정 요금인 연회비와 사용 요금인 물건값이 합쳐져 회원이 늘수록 수익이 쌓이는 구조를 보여 주는 도식" style="width:100%;display:block;"><div class="cover-cap">브동산 자체 제작 · 근거: Oi(1971), 코스트코 적용은 브동산 해석</div></div>
      <p>이 틀을 코스트코에 겹쳐 보면 연회비는 입장권, 상품 구매는 놀이기구 이용권에 해당한다. 사용 요금(물건값)을 원가에 가깝게 눌러 두는 대신 고정 요금으로 수익을 확보하는 구성이다. 다만 오이의 논문은 독점 기업을 가정한 이론이고, 실제 소매 시장은 경쟁이 있어 그대로 들어맞는다고 보기는 어렵다. 이론은 구조를 이해하는 틀이지, 코스트코가 이 논문을 따라 설계했다는 증거가 아니다.</p>
    </section>

    <section>
      <h2>4. 이론 ② 지불의 고통과 매몰비용 — 먼저 낸 돈이 행동을 바꾼다</h2>
      <p>드라젠 프렐렉과 조지 로웬스타인(Drazen Prelec &amp; George Loewenstein)은 1998년 『마케팅 사이언스』 17권 1호의 「빨강과 검정(The Red and the Black)」에서 이중장부식 심리 회계를 제안했다. 핵심은 이미 값을 치른 소비는 공짜처럼 즐길 수 있다는 것이다. 이들은 소비자가 쓴 만큼 내는 방식보다 정액 요금제를 더 편하게 느끼는 경향도 예측했다.</p>
      <p>할 아크스와 캐서린 블러머(Hal Arkes &amp; Catherine Blumer)는 1985년 『조직 행동과 인간 의사결정 과정』 35권에 실린 논문에서 매몰비용 효과를 보였다. 이미 투자한 것이 있으면 그 일을 계속하려는 경향이 커진다는 것이다. 이들은 낭비하는 사람으로 보이기 싫다는 마음이 이 행동의 심리적 근거라는 증거를 제시했다.</p>
      <p>두 연구를 코스트코에 옮기면 이런 설명이 가능하다. 회비를 먼저 낸 회원은 장을 볼 때 입장료를 따로 느끼지 않고, 낸 돈이 아깝지 않으려면 자주 와서 써야 한다고 생각하기 쉽다. 다만 이 설명은 브동산의 해석이다. 두 연구는 코스트코 회원을 직접 조사한 것이 아니고, 갱신율을 이 심리 효과로만 설명할 근거도 없다.</p>
    </section>

    <section>
      <h2>5. 사례 — 한국의 연회비 인상과 코스트코코리아</h2>
      <p>한국에서는 2025년 5월 1일 연회비가 올랐다. SBS Biz 보도(2025년 2월 3일·4월 25일)에 따르면 골드스타 회원은 38,500원에서 43,000원으로 약 11.7%, 비즈니스 회원은 33,000원에서 38,000원으로 약 15.2%, 이그제큐티브 회원은 80,000원에서 86,000원으로 올랐다. 미국은 이보다 앞선 2024년 9월 1일 일반 회원 60달러에서 65달러, 이그제큐티브 회원 120달러에서 130달러로 올렸고, 이는 2017년 이후 7년 만의 인상이었다(CBS News·Axios·Kiplinger).</p>
      <div class="photo-block"><img src="images/{SL}/chart-korea.png" alt="코스트코코리아 연회비 인상 전후 비교 막대 그래프: 골드스타 38,500원에서 43,000원, 비즈니스 33,000원에서 38,000원, 이그제큐티브 80,000원에서 86,000원" style="width:100%;display:block;"><div class="cover-cap">브동산 자체 제작 · 출처: SBS Biz 2025.2.3·2025.4.25, 인상률은 브동산 계산</div></div>
      <p>올린 뒤에도 실적은 이어졌다. 세계일보(2026년 11월 19일)는 감사보고서를 인용해 코스트코코리아의 2026회계연도 매출이 8조179억 원(+9.5%), 영업이익이 3,149억 원(+23.7%)이라고 보도했다. 연회비 등이 포함되는 기타영업수익은 1,871억 원으로 12.9% 늘었다. 2024회계연도 매출 6조5,301억 원, 영업이익 2,186억 원(이코노미스트 보도, 전자공시 인용)과 비교하면 규모가 커졌다.</p>
      <p>이 숫자가 '회비를 올려도 회원이 떠나지 않는다'는 직접 증거는 아니다. 한국 갱신율이 90%에 육박한다는 보도가 있지만 회사가 공식 확인한 숫자가 아니라 추정이다. 확인할 수 있는 것은 인상 뒤에도 매출과 이익이 늘었다는 결과까지다.</p>
    </section>

    <section>
      <h2>6. 한계와 리스크 — 회비는 믿음 위에 서 있다</h2>
      <p>첫째, 수수료 수익이 영업이익의 절반이라는 숫자는 단순한 나눗셈이다. 회사는 회원 관리 비용을 따로 공개하지 않으므로 '회비가 거의 전부 이익'이라고 말할 수 없다. 둘째, 갱신율은 높지만 회비를 올릴 때마다 가격에 대한 기대치가 같이 올라간다. 회비가 오른 만큼 '싸다'는 느낌이 유지되는지는 매장 가격이 약속을 지키는 데 달려 있다.</p>
      <p>셋째, 회원 구성이 한쪽으로 쏠려 있다. 상위 등급 회원이 매출의 큰 몫을 차지한다면, 그 회원의 이탈이 실적에 주는 영향도 크다. 넷째, 이중요금 이론은 소비자가 구조를 이해하고 계산한다고 가정하지만, 실제로는 '본전 생각'이 소비를 늘리는 쪽으로 작용할 수도 있어 결과가 소비자에게 이득인지는 사람마다 다르다. 필요한 만큼만 사는 사람에게는 회비가 순비용이 된다.</p>
    </section>

    <section>
      <h2>7. 브동산 인사이트 — 부동산에서 '입장료'는 무엇일까</h2>
      <p>부동산에도 비슷한 구조가 있다. 분양가는 한 번 내는 큰 고정 요금이고, 입주 뒤에는 관리비·취득세·대출 이자 같은 사용 요금이 따라온다. 분양가만 비교하면 싸 보여도 입주 뒤 고정비가 쌓이는 구조일 수 있다. 이 연결은 브동산의 해석이고, 부동산 분야에서 코스트코식 이중요금 연구가 확인된 것은 아니다.</p>
      <p>그래서 청약을 볼 때는 분양가에 더해 '입주해서 계속 내는 돈'을 같이 적어 두는 게 좋다. 회비를 냈다는 이유로 계속 쓰는 매몰비용 심리도 조심해야 한다. 이미 계약금을 냈다는 이유로 조건이 나빠져도 밀고 가려는 마음이 생기기 쉽다. 분양가가 적정한지는 비교단지와 시세로 다시 확인하는 쪽이 안전하다.</p>
    </section>

    <section>
      <h2>참고문헌 · 데이터 출처</h2>
      <ul class="plain src-list">
        <li>이론: {A('https://ideas.repec.org/a/oup/qjecon/v85y1971i1p77-96..html', 'Oi(1971), A Disneyland Dilemma, Quarterly Journal of Economics 85(1), 77–96')} · {A('https://doi.org/10.1287/mksc.17.1.4', 'Prelec &amp; Loewenstein(1998), The Red and the Black, Marketing Science 17(1), 4–28')} · {A('https://doi.org/10.1016/0749-5978(85)90049-4', 'Arkes &amp; Blumer(1985), The Psychology of Sunk Cost, OBHDP 35(1), 124–140')}</li>
        <li>코스트코 실적(요약 보도): 코스트코 FY2026 연차보고서(10-K) 요약 · 영업이익 대비 수수료 비율은 브동산 계산</li>
        <li>미국 연회비 인상: CBS News · Axios · Kiplinger (2024.7~9)</li>
        <li>한국 연회비·실적: SBS Biz 2025.2.3·2025.4.25 · 이코노미스트 2025.2.26(전자공시 인용) · 세계일보 2026.11.19(감사보고서 인용)</li>
        <li>사진: 위키미디어 공용 — BrokenSphere(CC BY-SA 3.0), 玄史生(CC0) · 그래프·그림: 브동산 자체 제작</li>
      </ul>
    </section>

    <section id="related">
      <h2>브랜드이야기의 다른 포스팅</h2>
      <div class="related-list">
        <a class="related-item" href="brand-insight-05-luxury-box.html">
          <span class="r-tag">BRAND INSIGHT EP.05</span>
          <span class="r-title">상자가 더 비싸 보이는 이유? 언박싱은 설계된 경험이다 — 감각 브랜딩과 패키지 전략 분석</span>
        </a>
        <a class="related-item" href="brand-insight-04-ten-times-price.html">
          <span class="r-tag">BRAND INSIGHT EP.04</span>
          <span class="r-title">우리는 물건값을 내는 걸까, 이름값을 내는 걸까?</span>
        </a>
        <a class="related-item" href="brand-insight-03-quiet-logo.html">
          <span class="r-tag">BRAND INSIGHT EP.03</span>
          <span class="r-title">진짜 부자는 왜 로고를 숨길까? 조용한 럭셔리의 비밀 — 브랜드 정체성과 지위 신호 분석</span>
        </a>
      </div>
      <div class="list-more"><a class="btn-list" href="https://brandongsan.com/brand.html">브랜드이야기 목록 전체보기</a></div>
    </section>

  </div>
</div>

<footer>
  <div class="wrap">
    <div class="hairline" style="margin-bottom:20px;"></div>
    <p>본 콘텐츠는 <b>브동산</b>이 브랜드 마케팅을 공부하며 공개된 연구·보도를 정리한 분석 글이다. 언급된 브랜드와는 어떠한 제휴·협찬 관계도 없고, 브랜드명과 상표는 각 소유자의 것이다. 특정 상품의 구매나 투자를 권하지 않는다.</p>
  </div>
</footer>

</body></html>
'''

if __name__ == '__main__':
    src = open(os.path.join(REPO, 'posts', PREV + '.html'), encoding='utf-8').read()
    head = src[:src.find('<div class="top-eyebrow">')].replace(PREV, SL)
    head = re.sub(r'<title>.*?</title>', '<title>' + TITLE + '</title>', head, count=1)
    head = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), head, count=1)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + TITLE.replace(' | 브동산 BRAND INSIGHT', '') + m.group(2), head)
    for bad in ('상자', '언박싱', 'luxury-box', '티파니'):
        assert bad not in head, bad
    html = head + BODY
    for tag in ['div', 'section', 'table', 'ul', 'ol', 'p', 'a']:
        a = html.count('<' + tag + ' ') + html.count('<' + tag + '>'); b = html.count('</' + tag + '>')
        assert a == b, (tag, a, b)
    out = os.path.join(REPO, 'posts', SL + '.html')
    open(out, 'w', encoding='utf-8').write(html)
    txt = re.sub(r'<[^>]+>', '', BODY); txt = re.sub(r'\s+', '', txt)
    print('ok', len(html), 'chars(no space)', len(txt))
