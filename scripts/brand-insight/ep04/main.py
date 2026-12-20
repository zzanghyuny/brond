# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.04 메인 영상(16:9) — 우리는 물건값을 내는 걸까, 이름값을 내는 걸까?"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK
from PIL import ImageDraw
import vid, ov, gfx04
from vid import layer, ease

W, H = 1920, 1080
C = WK + '/src/commons/'; P = WK + '/src/pexels/'
I = lambda fn, **k: dict(k='img', fn=fn, **k)
A = lambda fn, **k: dict(k='anim', fn=fn, **k)
LABEL = 'BRAND INSIGHT  EP.04'
SRC_IB = '출처: Interbrand Best Global Brands 2026'


def chart(fn, box=(150, 70, 1770, 960), dur=3.0, s=1.05):
    x0, y0, x1, y1 = box
    def f(t):
        im = layer(W, H)
        ImageDraw.Draw(im).rounded_rectangle(box, radius=24, fill=(8, 8, 9, 220))
        ch = fn('dark', int(x1 - x0 - 40), int(y1 - y0 - 30), prog=ease(t / dur), fam='pt', s=s, bg=False, title=True, src=False)
        im.alpha_composite(ch, (int(x0 + 20), int(y0 + 15)))
        return im
    return f


def L2(a, b=None): return (a, b or a)

S = [
 dict(bg=('image', C + 'apple_mbs.jpg', (1.0, 1.1), 0.5, 0.5), grade=0.55, credit='사진: Diego Delso (delso.photo), Wikimedia Commons (CC BY-SA 4.0)',
      lines=[L2('싱가포르 바다 위에 떠 있는 유리 돔은, 스마트폰을 파는 가게입니다.'), L2('기기를 팔려고 이런 건물까지 지어야 할까요?')],
      ov=[I(lambda: ov.title(W, H, '물건값일까,\n이름값일까?', 'BRAND INSIGHT EP.04', y=330, size=110, box=True), at=1)], tail=1.0),
 dict(bg=('video', P + 'mall_a.mp4', 3.0), grade=0.55, credit='영상: Pexels (자료 화면)',
      lines=[L2('우리가 내는 돈에는 기능뿐 아니라 믿음, 익숙함, 기대, 상징도 들어 있습니다.'), L2('이걸 묶어 이름값, 브랜드 자산이라고 부릅니다.')],
      ov=[I(lambda: ov.chip(W, H, '이름값', 'Brand Equity · 브랜드 자산', y=300), at=1)]),
 dict(bg=('color',), credit=SRC_IB + ' · 전년 대비 평가액 변화이며 매출 변화율이 아님 · 브동산 자체 제작',
      lines=[L2('2026년 인터브랜드 평가에서 애플은 9.3% 올라 5,146억 달러, 나이키는 약 35% 내려 217억 달러였습니다.', '이천이십육 년 인터브랜드 평가에서 애플은 구 점 삼 퍼센트 올라 오천백사십육억 달러, 나이키는 약 삼십오 퍼센트 내려 이백십칠억 달러였습니다.'),
             L2('유명하다고 해서 가격과 가치가 저절로 지켜지지는 않습니다.')],
      ov=[A(chart(gfx04.interbrand, box=(150, 80, 1770, 900), dur=3.0, s=1.1), at=0.2)], chrome=True),
 dict(bg=('color',), credit='근거: McClure et al.(2004) Neuron 44(2) · 브동산 자체 제작',
      lines=[L2('2004년 코카콜라와 펩시 연구에서는, 브랜드 정보를 알려 주자 선호와 뇌 반응이 달라졌습니다.', '이천사 년 코카콜라와 펩시 연구에서는, 브랜드 정보를 알려 주자 선호와 뇌 반응이 달라졌습니다.'),
             L2('코카콜라가 더 맛있다는 뜻은 아닙니다. 같은 맛도 기억과 문화에 따라 다르게 읽힌다는 이야기입니다.')],
      ov=[I(lambda: ov.title(W, H, '이름을 보여 주자\n평가가 달라졌다', 'McClure 외(2004) · 코카콜라·펩시', y=330, size=92, kicker='이론 1'), at=0)], chrome=True),
 dict(bg=('video', P + 'online_a.mp4', 1.0), grade=0.55, credit='영상: Pexels (자료 화면 · 애플 제품 아님)',
      lines=[L2('애플은 아이폰만이 아니라 맥, 아이패드, 워치로 이어진 일상 전체를 팝니다.'),
             L2('다른 브랜드로 옮기면 사진, 파일, 사용 습관까지 바꿔야 할 수 있죠. 이걸 전환비용이라고 합니다.')],
      ov=[I(lambda: ov.chip(W, H, '전환비용', 'Switching Cost · 시간과 적응의 부담', y=300), at=1)]),
 dict(bg=('color',), credit='출처: Apple FY2026 Form 10-K · 브동산 자체 제작',
      lines=[L2('애플의 2026 회계연도 매출총이익률은 서비스가 76.2%, 제품이 39.3%였습니다.', '애플의 이천이십육 회계연도 매출총이익률은 서비스가 칠십육 점 이 퍼센트, 제품이 삼십구 점 삼 퍼센트였습니다.'),
             L2('다만 두 사업의 원가 구조가 달라서, 이 격차를 브랜드 효과로 읽으면 안 됩니다.')],
      ov=[A(chart(gfx04.margins, box=(150, 120, 1770, 900), dur=3.0, s=1.1), at=0.2)], chrome=True),
 dict(bg=('image', C + 'manhattan.jpg', (1.0, 1.08), 0.5, 0.5), grade=0.35, credit='영상 캡처: Pexels (자료 화면) · 개략도: 브동산 자체 제작(축척 비례 아님)',
      lines=[L2('뉴욕 5번가에는 애플 767번지 매장과 나이키 650번지 매장이 있습니다.', '뉴욕 오번가에는 애플 칠백육십칠 번지 매장과 나이키 육백오십 번지 매장이 있습니다.'),
             L2('애플은 디지털 생태계와의 접점을, 나이키는 스포츠와 자기 표현의 의미를 이어 줍니다.')],
      ov=[A(chart(gfx04.fifth, box=(350, 60, 1570, 1000), dur=3.0, s=1.0), at=0.2)], chrome=True),
 dict(bg=('color',), credit='출처: NIKE FY2026 Form 10-K · 브동산 자체 제작',
      lines=[L2('나이키는 2026 회계연도에 수요 창출 비용으로 47억 5,400만 달러를 썼지만, 매출총이익률은 44.6%에서 42.7%, 42.9%로 움직였습니다.', '나이키는 이천이십육 회계연도에 수요 창출 비용으로 사십칠억 오천사백만 달러를 썼지만, 매출총이익률은 사십사 점 육 퍼센트에서 사십이 점 칠 퍼센트, 사십이 점 구 퍼센트로 움직였습니다.'),
             L2('이름값은 한 번 만들고 끝나는 자산이 아닙니다. 이익률에는 원가와 할인, 환율도 섞여 있죠.')],
      ov=[A(chart(gfx04.nike, box=(150, 50, 1770, 850), dur=3.4, s=0.98), at=0.2)], chrome=True),
 dict(bg=('color',), credit='근거: Keller(1993) J. Marketing 57(1) · Aaker(1996) California Management Review 38(3)',
      lines=[L2('켈러는 소비자의 브랜드 지식이 마케팅 반응을 바꾼다고 설명했습니다.'),
             L2('아커는 인지도, 지각된 품질, 연상, 충성도, 시장 행동의 다섯 범주로 측정하자고 했습니다.')],
      ov=[A(chart(gfx04.five, box=(150, 120, 1770, 900), dur=3.4, s=1.1), at=0.2)], chrome=True),
 dict(bg=('color',), credit='브동산 설명용 가정 · 실측 아님',
      lines=[L2('가격이 50% 비싸다고 해서 브랜드 효과가 50%인 건 아닙니다.'),
             L2('소재, 보증, 유통, 희소성이 다를 수 있어서, 브랜드만의 효과는 실험이나 통계 모형으로 따로 추정해야 합니다.')],
      ov=[A(chart(gfx04.price, box=(150, 120, 1770, 900), dur=3.0, s=1.1), at=0.2)], chrome=True),
 dict(bg=('video', P + 'showroom_a.mp4', 4.0), grade=0.5, credit='영상: Pexels (자료 화면 · 실제 견본주택 아님)',
      lines=[L2('아파트는 이름값의 실체를 더 확인하기 어렵습니다.'),
             L2('입지, 평면, 시공과 관리, 브랜드 신뢰가 한꺼번에 가격에 들어가 있기 때문입니다. 브랜드 신호 이론은 완제품을 미리 볼 수 없는 선분양 시장에서 믿음이 판단 부담을 줄인다고 봅니다.')],
      ov=[A(chart(gfx04.apt, box=(150, 90, 1770, 700), dur=3.0, s=1.1), at=0.2)], chrome=True),
 dict(bg=('color',), credit='브동산 인사이트',
      lines=[L2('이름값은 로고에 붙이는 가격표가 아니라, 다시 선택할 이유를 만든 결과입니다.'),
             L2('다음 분양의 신뢰는 결국, 이전 단지에 살아 본 사람의 경험이 결정합니다.')],
      ov=[I(lambda: ov.title(W, H, '이름값은 가격표가 아니라\n다시 선택할 이유다', '브동산 인사이트', y=300, size=86, kicker='브동산 인사이트'), at=0)], chrome=True),
 dict(bg=('video', P + 'mall_a.mp4', 12.0), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[L2('여러분이 최근 산 것 중에, 물건값보다 이름값을 더 냈다고 느낀 건 무엇인가요?')],
      ov=[I(lambda: ov.title(W, H, '물건값일까,\n이름값일까?', None, y=330, size=100), at=0)], tail=1.0),
 dict(bg=('color',), lines=[], min=4.5, chrome=False, vig=False, ov=[I(lambda: ov.endcard(W, H), at=0.0, rise=0)]),
]

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'tts'
    tot = vid.prepare(S, WK + '/tts/main', rate='+8%')
    T = vid.build_timeline(S)
    print(f'narration {tot:.1f}s  total {T:.1f}s')
    for i, s in enumerate(S): print(i, f"{s['start']:.1f}+{s['dur']:.1f}", [round(l['dur'], 1) for l in s['lines_meta']])
    if mode == 'preview':
        pv = {int(a): [float(b)] for a, b in (x.split(':') for x in sys.argv[2:])}
        vid.render(S, W, H, WK + '/work/pv_main', LABEL, preview=pv)
    elif mode == 'render':
        ev = [(S[0]['start'] + 1.6, 'lowhit', 0.35), (S[2]['start'] + 3.0, 'ping', 0.25), (S[-1]['start'] - 0.5, 'shimmer', 0.3)]
        vid.render(S, W, H, WK + '/out/EP04_main.mp4', LABEL, sfx_events=ev)
