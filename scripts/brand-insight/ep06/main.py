# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.06 메인 영상(16:9) — 코스트코 멤버십, 왜 입장료를 낼까? (나레이션 vid.MAIN_RATE)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK
from PIL import ImageDraw
import vid, ov, gfx06
from vid import layer, ease

W, H = 1920, 1080
C = WK + '/src/commons/'; P = WK + '/src/pexels/'
I = lambda fn, **k: dict(k='img', fn=fn, **k)
A = lambda fn, **k: dict(k='anim', fn=fn, **k)
LABEL = 'BRAND INSIGHT  EP.06'
ST = '영상: Pexels (자료 화면 · 코스트코 매장 아님)'


def chart(fn, box=(150, 70, 1770, 960), dur=3.0, s=1.05):
    x0, y0, x1, y1 = box
    def f(t):
        im = layer(W, H)
        ImageDraw.Draw(im).rounded_rectangle(box, radius=24, fill=(8, 8, 9, 220))
        ch = fn('dark', int(x1 - x0 - 40), int(y1 - y0 - 30), prog=ease(t / dur), fam='pt', s=s, bg=False, title=True, src=False)
        im.alpha_composite(ch, (int(x0 + 20), int(y0 + 15)))
        return im
    return f


def L2(a, b=None, ta=None, tb=None):
    r = [(a, ta or a)]
    if b: r.append((b, tb or b))
    return r


S = [
 dict(bg=('video', P + 'cart_b.mp4', 0.5), grade=0.5, credit=ST,
      lines=L2('물건을 사기도 전에 입장료부터 내는 가게가 있습니다.', '그런데 사람들은 매년 그 돈을 다시 냅니다.'),
      ov=[I(lambda: ov.title(W, H, '입장료부터\n내는 가게', 'BRAND INSIGHT EP.06 · 코스트코 멤버십', y=330, size=110, box=True), at=1)], tail=1.0),
 dict(bg=('video', P + 'aisle_a.mp4', 1.0), grade=0.55, credit=ST + ' · 출처: 코스트코 FY2026 10-K 요약 보도',
      lines=L2('코스트코의 유료 회원은 8,410만 명이고, 갱신율은 미국과 캐나다에서 92.3%입니다.', None,
               '코스트코의 유료 회원은 팔천사백십만 명이고, 갱신율은 미국과 캐나다에서 구십이 점 삼 퍼센트입니다.'),
      ov=[I(lambda: ov.stat(W, H, [('8,410만 명', '유료 회원 · FY2026'), ('92.3%', '미국·캐나다 갱신율')], x=120, y=300), at=0, delay=1.0)]),
 dict(bg=('color',), credit='출처: 코스트코 FY2026 10-K 요약 보도 · 비율은 브동산 계산',
      lines=L2('더 놀라운 건 수익 구조입니다.', '멤버십 수수료 수익이 영업이익의 약 절반입니다.'),
      ov=[A(chart(gfx06.share, box=(150, 120, 1770, 900), dur=3.0, s=1.1), at=0.15)], chrome=True),
 dict(bg=('image', C + 'costco_ssf.jpg', (1.0, 1.1), 0.5, 0.5), grade=0.6, credit='사진: BrokenSphere, Wikimedia Commons (CC BY-SA 3.0)',
      lines=L2('다만 수수료 수익을 영업이익으로 나눈 단순 비율입니다.', '10-K 원문은 직접 확인하지 못하고 요약 보도로 확인했습니다.'),
      ov=[I(lambda: ov.chip(W, H, '단순 비율', '수수료가 전부 이익이라는 뜻은 아님', y=300), at=1)]),
 dict(bg=('video', P + 'bulk_a.mp4', 1.0), grade=0.55, credit=ST,
      lines=L2('이 구조를 설명하는 이론이 이중요금입니다.', '고정 요금과 사용 요금을 함께 받는 방식이죠.'),
      ov=[I(lambda: ov.title(W, H, '이중요금', 'Two-part tariff', y=330, size=110), at=1)]),
 dict(bg=('color',), credit='근거: Oi(1971) Quarterly Journal of Economics 85(1) · 코스트코 적용은 브동산 해석',
      lines=L2('월터 오이가 1971년 디즈니랜드의 입장권과 놀이기구 이용권을 예로 분석했습니다.', '코스트코에서는 연회비가 입장권, 물건값이 이용권입니다.',
               '월터 오이가 천구백칠십일 년 디즈니랜드의 입장권과 놀이기구 이용권을 예로 분석했습니다.'),
      ov=[A(chart(gfx06.tariff, box=(150, 100, 1770, 920), dur=3.2, s=1.1), at=0.15)], chrome=True),
 dict(bg=('image', C + 'costco_neihu.jpg', (1.0, 1.12), 0.5, 0.55), grade=0.6, credit='사진: 玄史生, Wikimedia Commons (CC0) · 출처: 이코노미스트 2025.2.26',
      lines=L2('그래서 마진을 낮게 눌러도 버틸 수 있습니다.', '이코노미스트는 한국 매장의 상품 마진율을 코스트코 15.1%, 이마트 26.9%로 비교했습니다.',
               None, '이코노미스트는 한국 매장의 상품 마진율을 코스트코 십오 점 일 퍼센트, 이마트 이십육 점 구 퍼센트로 비교했습니다.'),
      ov=[I(lambda: ov.stat(W, H, [('15.1%', '코스트코 상품 마진율'), ('26.9%', '이마트 상품 마진율')], x=1000, y=300), at=1, delay=0.4)]),
 dict(bg=('video', P + 'card_a.mp4', 0.5), grade=0.55, credit=ST,
      lines=L2('회비는 사람의 행동도 바꿉니다.', '프렐렉과 로웬스타인은 미리 값을 치른 소비는 공짜처럼 즐길 수 있다고 봤습니다.'),
      ov=[I(lambda: ov.chip(W, H, '지불의 고통', 'Prelec & Loewenstein(1998)', y=300), at=1)]),
 dict(bg=('video', P + 'receipt_a.mp4', 1.0), grade=0.55, credit=ST + ' · 출처: Arkes & Blumer(1985) OBHDP 35(1)',
      lines=L2('아크스와 블러머는 이미 투자한 것이 있으면 계속하려는 매몰비용 효과를 보였습니다.', '다만 코스트코 회원을 직접 조사한 연구는 아니고, 브동산의 해석입니다.'),
      ov=[I(lambda: ov.chip(W, H, '매몰비용 효과', 'Arkes & Blumer(1985)', y=300), at=1)]),
 dict(bg=('color',), credit='출처: SBS Biz 2025.2.3·2025.4.25 · 인상률은 브동산 계산',
      lines=L2('한국에서도 2025년 5월 연회비가 올랐습니다.', '골드스타는 3만 8천5백 원에서 4만 3천 원으로, 11.7% 올랐습니다.',
               '한국에서도 이천이십오 년 오월 연회비가 올랐습니다.', '골드스타는 삼만 팔천오백 원에서 사만 삼천 원으로, 십일 점 칠 퍼센트 올랐습니다.'),
      ov=[A(chart(gfx06.korea_fee, box=(150, 60, 1770, 1000), dur=3.2, s=1.1), at=0.15)], chrome=True),
 dict(bg=('video', P + 'aisle_b.mp4', 1.0), grade=0.55, credit=ST + ' · 출처: 세계일보 2026.11.19(감사보고서 인용)',
      lines=L2('코스트코코리아의 2026회계연도 매출은 8조179억 원, 영업이익은 3,149억 원이라고 보도됐습니다.', '다만 갱신율 90%는 회사가 확인한 숫자가 아니라 추정입니다.',
               '코스트코코리아의 이천이십육 회계연도 매출은 팔 조 백칠십구 억 원, 영업이익은 삼천백사십구 억 원이라고 보도됐습니다.', '다만 갱신율 구십 퍼센트는 회사가 확인한 숫자가 아니라 추정입니다.'),
      ov=[I(lambda: ov.stat(W, H, [('3,149억 원', '코스트코코리아 영업이익 · +23.7%')], x=120, y=300), at=1, delay=0.4)]),
 dict(bg=('video', P + 'cart_b.mp4', 5.0), grade=0.6, credit=ST,
      lines=L2('한계도 있습니다. 절반이라는 숫자는 단순한 나눗셈입니다.', '필요한 만큼만 사는 사람에게 회비는 순비용입니다.'),
      ov=[I(lambda: ov.chip(W, H, '회비는 누구에게나 이득?', '쓰는 만큼 달라진다', y=300), at=1)]),
 dict(bg=('color',), credit='브동산 해석 · 부동산 분야 이중요금 연구는 확인되지 않음',
      lines=L2('부동산에도 입장료 구조가 있습니다.', '분양가는 큰 고정 요금이고, 입주 뒤에는 관리비와 대출 이자가 따라옵니다.'),
      ov=[I(lambda: ov.title(W, H, '분양가는\n입장료일까?', '브동산 인사이트', y=300, size=100, kicker='브동산 인사이트'), at=0)], chrome=True),
 dict(bg=('video', P + 'bulk_b.mp4', 1.0), grade=0.6, credit=ST,
      lines=L2('그래서 분양가만 보지 말고, 입주해서 계속 내는 돈을 같이 적어 보세요.', '이미 냈다는 이유로 밀고 가는 마음도 조심해야 합니다.'),
      ov=[I(lambda: ov.chip(W, H, '계속 내는 돈까지', '분양가는 비교단지와 시세로 확인', y=300), at=1)]),
 dict(bg=('video', P + 'aisle_a.mp4', 6.0), grade=0.5, credit=ST,
      lines=L2('회비는 싸게 판다는 약속을 믿고 먼저 내는 돈이라는 해석이 있습니다.', '여러분은 입장료를 내고 다니는 곳이 있나요?'),
      ov=[I(lambda: ov.title(W, H, '입장료는\n약속의 값일까?', None, y=320, size=96), at=0)], tail=1.0),
 dict(bg=('color',), lines=[], min=4.5, chrome=False, vig=False, ov=[I(lambda: ov.endcard(W, H), at=0.0, rise=0)]),
]

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'tts'
    # (자막, tts) 튜플 4개짜리(자막1, 자막2, tts1, tts2)를 (자막, tts)쌍으로 정규화
    for s in S:
        ls = s['lines']
        if ls and len(ls[0]) == 2: pass
    tot = vid.prepare(S, WK + '/tts/main', rate=vid.MAIN_RATE)
    T = vid.build_timeline(S)
    print(f'narration {tot:.1f}s  total {T:.1f}s')
    for i, s in enumerate(S): print(i, f"{s['start']:.1f}+{s['dur']:.1f}", [round(l['dur'], 1) for l in s['lines_meta']])
    if mode == 'preview':
        pv = {int(a): [float(b)] for a, b in (x.split(':') for x in sys.argv[2:])}
        vid.render(S, W, H, WK + '/work/pv_main', LABEL, preview=pv)
    elif mode == 'render':
        ev = [(S[0]['start'] + 1.6, 'lowhit', 0.35), (S[2]['start'] + 3.0, 'ping', 0.25), (S[-1]['start'] - 0.5, 'shimmer', 0.3)]
        vid.render(S, W, H, WK + '/out/EP06_main.mp4', LABEL, sfx_events=ev)
