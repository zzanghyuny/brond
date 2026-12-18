# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.04 숏폼 A·B (9:16). 속도: docs/shorts-speed-2026-12.md"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK
from PIL import ImageDraw
import vid, ov, gfx04
from vid import layer, ease

W, H = 1080, 1920
C = WK + '/src/commons/'; P = WK + '/src/pexels/'
I = lambda fn, **k: dict(k='img', fn=fn, **k)
A = lambda fn, **k: dict(k='anim', fn=fn, **k)
V = True
LABEL = 'BRAND INSIGHT  EP.04'
L2 = lambda a, b=None: (a, b or a)


def vchart(fn, y0=430, h=900, dur=3.0, s=0.75):
    box = (30, y0, W - 30, y0 + h)
    def f(t):
        im = layer(W, H); ImageDraw.Draw(im).rounded_rectangle(box, radius=24, fill=(8, 8, 9, 220))
        ch = fn('dark', W - 80, h - 30, prog=ease(t / dur), fam='pt', s=s, bg=False, title=True, src=False)
        im.alpha_composite(ch, (40, y0 + 15)); return im
    return f


def end():
    return dict(bg=('color',), lines=[], min=2.6, chrome=False, vig=False, ov=[I(lambda: ov.endcard(W, H, vertical=True), at=0.0, rise=0)])

# A: 대중적 호기심 — 둘 다 유명한데 왜 한 곳만 35% 떨어졌을까
SA = [
 dict(bg=('image', C + 'manhattan.jpg', (1.0, 1.15), 0.5, 0.5), grade=0.5, credit='영상 캡처: Pexels (자료 화면)',
      lines=[L2('애플은 올랐는데, 나이키는 왜 약 35% 떨어졌을까요?'),
             L2('같은 해, 둘 다 세계적으로 유명한 브랜드인데도요.')],
      ov=[I(lambda: ov.title(W, H, '둘 다 유명한데\n왜 한 곳만?', 'BRAND INSIGHT EP.04', y=420, size=118), at=0.0)], lead=0.4, tail=0.4),
 dict(bg=('color',), credit='출처: Interbrand Best Global Brands 2026 · 전년 대비 평가액 변화(매출 변화율 아님)',
      lines=[L2('인터브랜드 2026 평가에서 애플은 9.3% 오른 5,146억 달러, 나이키는 약 35% 내린 217억 달러였습니다.', '인터브랜드 이천이십육 평가에서 애플은 구 점 삼 퍼센트 오른 오천백사십육억 달러, 나이키는 약 삼십오 퍼센트 내린 이백십칠억 달러였습니다.')],
      ov=[A(vchart(gfx04.interbrand, y0=330, h=700, s=0.9, dur=3.0), at=0.1)], lead=0.2, tail=0.3),
 dict(bg=('color',), credit='출처: NIKE FY2026 Form 10-K · 이익률에는 원가·할인·환율 등 복수 요인',
      lines=[L2('나이키는 2026 회계연도에 수요 창출 비용으로 47억 5,400만 달러를 썼습니다.', '나이키는 이천이십육 회계연도에 수요 창출 비용으로 사십칠억 오천사백만 달러를 썼습니다.'),
             L2('그래도 매출총이익률은 44.6%에서 42.9%로 내려갔습니다.', '그래도 매출총이익률은 사십사 점 육 퍼센트에서 사십이 점 구 퍼센트로 내려갔습니다.')],
      ov=[A(vchart(gfx04.nike, y0=330, h=900, s=0.78, dur=3.4), at=0.1)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'shoe_c.mp4', 1.0, 0.5), grade=0.55, credit='영상: Pexels (자료 화면 · 나이키 제품 아님)',
      lines=[L2('이름값은 한 번 만들면 끝나는 자산이 아닙니다.'),
             L2('유명해도 계속 선택받을 이유가 없으면 흔들립니다.'),
             L2('전체 분석은 브동산에서.')],
      ov=[I(lambda: ov.title(W, H, '이름값은\n유지해야 한다', None, y=560, size=100), at=0)], lead=0.2, tail=0.6),
 end(),
]

# B: 이론 하나를 사례로 — 가격이 50% 비싸면 이름값도 50%일까 (저장용)
SB = [
 dict(bg=('video', P + 'showroom_a.mp4', 4.0, 0.5), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[L2('가격이 50% 비싸면, 이름값도 50%일까요?'),
             L2('그렇게 계산하면 틀리는 이유가 있습니다.')],
      ov=[I(lambda: ov.title(W, H, '비싼 만큼이\n이름값일까?', 'BRAND INSIGHT EP.04', y=420, size=118), at=0.0)], lead=0.4, tail=0.4),
 dict(bg=('color',), credit='브동산 설명용 가정 · 실측 아님',
      lines=[L2('같은 용도 10만 원 제품과 15만 원 브랜드 제품이 있습니다.', '같은 용도 십만 원 제품과 십오만 원 브랜드 제품이 있습니다.'),
             L2('차이는 5만 원이지만, 소재와 보증, 유통, 희소성도 다를 수 있습니다.', '차이는 오만 원이지만, 소재와 보증, 유통, 희소성도 다를 수 있습니다.')],
      ov=[A(vchart(gfx04.price, y0=330, h=720, s=0.88, dur=3.0), at=0.1)], lead=0.2, tail=0.3),
 dict(bg=('color',), credit='근거: Aaker(1996) California Management Review 38(3)',
      lines=[L2('아커는 브랜드 자산을 인지도, 품질, 연상, 충성도, 시장 행동의 다섯 범주로 쟀습니다.'),
             L2('그래서 브랜드만의 효과는 실험이나 통계 모형으로 따로 추정해야 합니다.')],
      ov=[A(vchart(gfx04.five, y0=330, h=900, s=0.85, dur=3.4), at=0.1)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'mall_a.mp4', 5.0, 0.5), grade=0.4, credit='영상: Pexels (자료 화면)',
      lines=[L2('아파트는 더 어렵습니다. 입지, 평면, 시공, 브랜드 신뢰가 함께 가격에 들어가니까요.'),
             L2('저장해 두세요. 전체 분석은 브동산에서.')],
      ov=[I(lambda: ov.title(W, H, '이름값만\n따로 떼기 어렵다', '아파트 가격의 네 요소', y=560, size=92, kicker='저장해 두세요'), at=0.0)], lead=0.2, tail=0.8),
 end(),
]

if __name__ == '__main__':
    which = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'tts'
    S = SA if which == 'A' else SB
    vid.fast_shorts(S)
    tot = vid.prepare(S, WK + '/tts/shorts', rate=vid.SHORTS_RATE)
    T = vid.build_timeline(S, **vid.SHORTS_TL)
    print(f'{which}: narration {tot:.1f}s total {T:.1f}s')
    for i, s in enumerate(S): print(i, f"{s['start']:.1f}+{s['dur']:.1f}", [round(l['dur'], 1) for l in s['lines_meta']])
    tl = vid.SHORTS_TL
    if mode == 'preview':
        pv = {int(a): [float(b)] for a, b in (x.split(':') for x in sys.argv[3:])}
        vid.render(S, W, H, WK + f'/work/pv_short{which}', LABEL, vertical=True, preview=pv, tl=tl)
    elif mode == 'render':
        vid.render(S, W, H, WK + f'/out/EP04_short{which}.mp4', LABEL, vertical=True, sfx_events=[(S[-1]['start'] - 0.6, 'shimmer', 0.3)], tl=tl)
