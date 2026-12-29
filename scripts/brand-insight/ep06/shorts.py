# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.06 숏폼 A·B·C·D (9:16). 속도: vid.SHORTS_RATE · fast_shorts · SHORTS_TL."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK
from PIL import ImageDraw
import vid, ov, gfx06
from vid import layer, ease

W, H = 1080, 1920
C = WK + '/src/commons/'; P = WK + '/src/pexels/'
I = lambda fn, **k: dict(k='img', fn=fn, **k)
A = lambda fn, **k: dict(k='anim', fn=fn, **k)
V = True
LABEL = 'BRAND INSIGHT  EP.06'
ST = '영상: Pexels (자료 화면 · 코스트코 매장 아님)'


def vchart(fn, y0=430, h=900, dur=3.0, s=0.82):
    box = (30, y0, W - 30, y0 + h)
    def f(t):
        im = layer(W, H); ImageDraw.Draw(im).rounded_rectangle(box, radius=24, fill=(8, 8, 9, 220))
        ch = fn('dark', W - 80, h - 30, prog=ease(t / dur), fam='pt', s=s, bg=False, title=True, src=False)
        im.alpha_composite(ch, (40, y0 + 15)); return im
    return f


def end():
    return dict(bg=('color',), lines=[], min=2.6, chrome=False, vig=False, ov=[I(lambda: ov.endcard(W, H, vertical=True), at=0.0, rise=0)])


def L(*pairs):
    return [(p, p) if isinstance(p, str) else p for p in pairs]


# A: 대중적 호기심 — 물건으로 벌까, 회비로 벌까
SA = [
 dict(bg=('video', P + 'aisle_b.mp4', 1.0, 0.5), grade=0.5, credit=ST,
      lines=L('코스트코는 물건을 팔아서 돈을 벌까요, 회비로 벌까요?', '멤버십 수수료 수익이 영업이익의 약 절반입니다.', ('매장당 상품은 약 4,000개로, 일반 대형마트의 10분의 1 수준이라고 보도됐습니다.', '매장당 상품은 약 사천 개로, 일반 대형마트의 십분의 일 수준이라고 보도됐습니다.')),
      ov=[I(lambda: ov.title(W, H, '물건으로 벌까\n회비로 벌까', 'BRAND INSIGHT EP.06', y=420, size=112), at=0.0)], lead=0.4, tail=0.3),
 dict(bg=('color',), credit='출처: 코스트코 FY2026 10-K 요약 보도 · 비율은 브동산 계산',
      lines=L(('수수료 수익은 59.07억 달러, 영업이익은 116.85억 달러입니다.', '수수료 수익은 오십구 점 영 칠 억 달러, 영업이익은 백십육 점 팔오 억 달러입니다.'), '나누면 약 50.6%입니다.', '수수료 수익은 전년보다 약 11% 늘었습니다.'),
      ov=[A(vchart(gfx06.share, y0=420, h=760, s=0.75, dur=3.0), at=0.1)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'aisle_a.mp4', 1.0, 0.5), grade=0.55, credit=ST,
      lines=L(('유료 회원은 8,410만 명, 갱신율은 미국·캐나다 92.3%입니다.', '유료 회원은 팔천사백십만 명, 갱신율은 미국 캐나다 구십이 점 삼 퍼센트입니다.'), ('전년의 8,100만 명에서 늘어난 숫자입니다.', '전년의 팔천백만 명에서 늘어난 숫자입니다.')),
      ov=[I(lambda: ov.stat(W, H, [('8,410만 명', '유료 회원'), ('92.3%', '미국·캐나다 갱신율')], x=90, y=340, vertical=V), at=0)], lead=0.2, tail=0.3),
 dict(bg=('image', C + 'costco_ssf.jpg', (1.0, 1.12), 0.4, 0.5), grade=0.6, credit='사진: BrokenSphere, Wikimedia Commons (CC BY-SA 3.0)',
      lines=L('다만 단순 비율이라, 회비가 전부 이익이라는 뜻은 아닙니다.', '전체 분석은 브동산에서.'),
      ov=[I(lambda: ov.title(W, H, '단순 비율일 뿐\n전부 이익은 아니다', None, y=520, size=84), at=0)], lead=0.2, tail=0.6),
 end(),
]

# B: 이론 하나를 사례로 — 이중요금
SB = [
 dict(bg=('video', P + 'bulk_a.mp4', 0.5, 0.5), grade=0.55, credit=ST,
      lines=L('놀이공원 입장권과 코스트코 회비, 같은 구조라고요?', '이중요금이라고 부릅니다.'),
      ov=[I(lambda: ov.title(W, H, '입장권과 회비\n같은 구조?', 'Two-part tariff', y=420, size=112), at=0.0)], lead=0.4, tail=0.3),
 dict(bg=('color',), credit='근거: Oi(1971) Quarterly Journal of Economics 85(1) · 코스트코 적용은 브동산 해석',
      lines=L('고정 요금과 사용 요금을 함께 받는 방식입니다.', ('경제학자 월터 오이가 1971년 디즈니랜드를 예로 분석했습니다.', '경제학자 월터 오이가 천구백칠십일 년 디즈니랜드를 예로 분석했습니다.'), '입장권이 고정 요금, 놀이기구 이용권이 사용 요금입니다.'),
      ov=[A(vchart(gfx06.tariff, y0=400, h=800, s=0.72, dur=3.5), at=0.1)], lead=0.2, tail=0.3),
 dict(bg=('image', C + 'costco_neihu.jpg', (1.0, 1.12), 0.5, 0.5), grade=0.6, credit='사진: 玄史生, Wikimedia Commons (CC0) · 출처: 이코노미스트 2025.2.26',
      lines=L('코스트코에서는 연회비가 입장권, 물건값이 이용권입니다.', '그래서 마진을 낮게 눌러 물건값을 싸게 둡니다.', ('이코노미스트 비교로는 상품 마진율이 코스트코 15.1%, 이마트 26.9%입니다.', '이코노미스트 비교로는 상품 마진율이 코스트코 십오 점 일 퍼센트, 이마트 이십육 점 구 퍼센트입니다.')),
      ov=[I(lambda: ov.stat(W, H, [('15.1%', '코스트코 상품 마진율'), ('26.9%', '이마트 상품 마진율')], x=90, y=1180, vertical=V), at=1)], lead=0.2, tail=0.3),
 dict(bg=('color',), credit='근거: Oi(1971) · 코스트코 적용은 브동산 해석',
      lines=L('다만 오이의 이론은 독점 기업을 가정한 이론입니다.', '실제 소매 시장은 경쟁이 있어 그대로 들어맞지 않을 수 있어요.', '코스트코가 이 논문을 따랐다는 증거는 아니에요.', '저장해 두세요. 전체 분석은 브동산에서.'),
      ov=[I(lambda: ov.title(W, H, '이론은 틀이지\n증거가 아니다', '저장해 두세요', y=560, size=92, kicker='저장해 두세요'), at=0.0)], lead=0.2, tail=0.6),
 end(),
]

# C: 사례 반전 — 연회비를 올렸는데 실적은?
SC = [
 dict(bg=('color',), credit='출처: SBS Biz 2025.2.3·2025.4.25 · 인상률은 브동산 계산',
      lines=L('회비를 올리면 회원이 떠날까요?', ('코스트코코리아는 2025년 5월 연회비를 올렸습니다.', '코스트코코리아는 이천이십오 년 오월 연회비를 올렸습니다.'), ('미국도 2024년 9월에 일반 회원 60달러에서 65달러로 올렸습니다.', '미국도 이천이십사 년 구월에 일반 회원 육십 달러에서 육십오 달러로 올렸습니다.'),
              ('골드스타는 38,500원에서 43,000원, 11.7% 인상입니다.', '골드스타는 삼만 팔천오백 원에서 사만 삼천 원, 십일 점 칠 퍼센트 인상입니다.')),
      ov=[A(vchart(gfx06.korea_fee, y0=330, h=980, s=0.72, dur=4.0), at=0.3)], lead=0.3, tail=0.3),
 dict(bg=('video', P + 'aisle_b.mp4', 6.0, 0.5), grade=0.55, credit=ST + ' · 출처: 세계일보 2026.11.19(감사보고서 인용)',
      lines=L(('그런데 2026회계연도 영업이익은 3,149억 원으로 23.7% 늘었다고 보도됐습니다.', '그런데 이천이십육 회계연도 영업이익은 삼천백사십구 억 원으로 이십삼 점 칠 퍼센트 늘었다고 보도됐습니다.')),
      ov=[I(lambda: ov.stat(W, H, [('3,149억 원', '영업이익 · +23.7%')], x=90, y=340, vertical=V), at=0)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'card_a.mp4', 0.5, 0.5), grade=0.55, credit=ST,
      lines=L('반전이 있습니다. 갱신율 90%는 회사가 확인한 숫자가 아닌 추정입니다.', '확인된 건 인상 뒤에도 실적이 늘었다는 결과까지예요.', '회비가 오르면 싸다는 기대도 같이 올라갑니다.'),
      ov=[I(lambda: ov.title(W, H, '갱신율 90%는\n추정치', None, y=520, size=100), at=0)], lead=0.2, tail=0.3),
 dict(bg=('color',), credit='브동산 해석',
      lines=L('결과와 원인은 다릅니다.', '전체 분석은 브동산에서.'),
      ov=[I(lambda: ov.title(W, H, '결과와 원인은\n다르다', None, y=560, size=96), at=0)], lead=0.2, tail=0.6),
 end(),
]

# D: 부동산 연결 — 분양가는 입장료일까
SD = [
 dict(bg=('video', P + 'bulk_b.mp4', 0.3, 0.5), grade=0.55, credit=ST,
      lines=L('분양가도 입장료일까요?', '분양가는 한 번에 내는 큰 고정 요금입니다.', '코스트코 회비와 같은 구조로 볼 수 있습니다.', '입주하고 나면 다른 돈이 따라옵니다.'),
      ov=[I(lambda: ov.title(W, H, '분양가도\n입장료일까?', 'BRAND INSIGHT EP.06', y=420, size=118), at=0.0)], lead=0.4, tail=0.3),
 dict(bg=('video', P + 'receipt_a.mp4', 0.5, 0.5), grade=0.55, credit=ST + ' · 브동산 해석',
      lines=L('입주하면 관리비와 대출 이자가 사용 요금처럼 따라옵니다.', '분양가만 낮아 보여도 계속 내는 돈이 쌓이면 부담이 달라질 수 있습니다.'),
      ov=[I(lambda: ov.chip(W, H, '계속 내는 돈', '관리비 · 대출 이자', y=430, vertical=V), at=0)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'cart_b.mp4', 3.0, 0.5), grade=0.6, credit=ST,
      lines=L('그래서 분양가에 입주 뒤 계속 내는 돈을 같이 적어 보세요.', '이미 냈다는 이유로 밀고 가는 매몰비용도 조심하고요.', '이 연결은 브동산의 해석이고, 확인된 연구는 아닙니다.'),
      ov=[I(lambda: ov.title(W, H, '분양가 + 계속\n내는 돈', None, y=560, size=96), at=0)], lead=0.2, tail=0.3),
 dict(bg=('color',), credit='브동산 해석 · 부동산 분야 이중요금 연구는 확인되지 않음',
      lines=L('분양가가 적정한지는 비교단지와 시세로 확인합니다.', '브동산 청약 글마다 비교단지 시세로 적정가를 계산합니다.', '브동산 청약 글에서 확인해 보세요.'),
      ov=[I(lambda: ov.title(W, H, '적정가는\n비교단지로', '브동산 청약 글', y=540, size=100), at=0)], lead=0.2, tail=0.6),
 end(),
]
SETS = dict(A=SA, B=SB, C=SC, D=SD)

if __name__ == '__main__':
    which = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'tts'
    S = SETS[which]
    vid.fast_shorts(S)
    tot = vid.prepare(S, WK + f'/tts/shorts{which}', rate=vid.SHORTS_RATE)
    T = vid.build_timeline(S, **vid.SHORTS_TL)
    print(f'{which}: narration {tot:.1f}s total {T:.1f}s')
    for i, s in enumerate(S): print(i, f"{s['start']:.1f}+{s['dur']:.1f}", [round(l['dur'], 1) for l in s['lines_meta']])
    tl = vid.SHORTS_TL
    if mode == 'preview':
        pv = {int(a): [float(b)] for a, b in (x.split(':') for x in sys.argv[3:])}
        vid.render(S, W, H, WK + f'/work/pv_short{which}', LABEL, vertical=True, preview=pv, tl=tl)
    elif mode == 'render':
        vid.render(S, W, H, WK + f'/out/EP06_short{which}.mp4', LABEL, vertical=True, sfx_events=[(S[-1]['start'] - 0.6, 'shimmer', 0.3)], tl=tl)
