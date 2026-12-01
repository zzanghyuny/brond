# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.01 숏폼 A·B (9:16)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from paths import WORK as WK, SCRIPTS

import sys
import vid, ov
W, H = 1080, 1920
C = WK + '/src/commons/'; P = WK + '/src/pexels/'
I = lambda fn, **k: dict(k='img', fn=fn, **k)
A = lambda fn, **k: dict(k='anim', fn=fn, **k)
V = True

def end(text1, text2):
    def f():
        im = ov.endcard(W, H, vertical=True)
        return im
    return dict(bg=('color',), lines=[], min=2.6, chrome=False, vig=False, ov=[I(f, at=0.0, rise=0)])

SA = [
 dict(bg=('video', P + 'p_bout_a.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[('돈이 있어도 쉽게 살 수 없는 가방이 있습니다.', '돈이 있어도 쉽게 살 수 없는 가방이 있습니다.')],
      ov=[I(lambda: ov.title(W, H, '돈이 있어도\n쉽게 살 수 없는\n가방의 비밀', 'BRAND INSIGHT EP.01', y=420, size=104), at=0.0)], lead=0.4, tail=0.5),
 dict(bg=('image', C + 'birkin_pd.jpg', (1.0, 1.08), 0.5, 0.5), grade=0.75, credit='사진: Theorb, Wikimedia Commons (퍼블릭 도메인) · 출처: The Fashion Law 2025.9',
      lines=[('에르메스 버킨입니다.', '에르메스 버킨입니다.'),
             ('미국에선 ‘다른 제품을 먼저 많이 사야 살 수 있다’는 소송까지 났는데, 법원은 지난해 기각했습니다.', '미국에선 다른 제품을 먼저 많이 사야 살 수 있다는 소송까지 났는데, 법원은 지난해 기각했습니다.')],
      ov=[I(lambda: ov.chip(W, H, '끼워팔기 소송', '2024년 제기 → 2025년 9월 기각', y=250, vertical=V), at=1)], lead=0.2, tail=0.4),
 dict(bg=('video', P + 'p_craft_a.mp4', 2.0), grade=0.6, credit='영상: Pexels (자료 화면 · 에르메스 공방 아님)',
      lines=[('비밀은 만드는 방식에 있습니다.', '비밀은 만드는 방식에 있습니다.'),
             ('장인 한 명이 처음부터 끝까지, 가방 하나에 17시간 넘게.', '장인 한 명이 처음부터 끝까지, 가방 하나에 열일곱 시간 넘게.')],
      ov=[I(lambda: ov.stat(W, H, [('17시간+', '버킨 1개 · 장인 1명이 처음부터 끝까지')], x=100, y=330, vertical=V), at=1)], lead=0.2, tail=0.4),
 dict(bg=('color',), credit='출처: 에르메스 연간 실적 발표 · 인용: The National 2025.10',
      lines=[('회사는 희소성이 목표가 아니라고 말하지만,', '회사는 희소성이 목표가 아니라고 말하지만,'),
             ('작년 매출 160억 유로, 영업이익률 41%였습니다.', '작년 매출 백육십억 유로, 영업이익률 사십일 퍼센트였습니다.')],
      ov=[I(lambda: ov.title(W, H, '“희소성은 목표가 아니다”', '에르메스 부사장 기욤 드 세느', y=250, size=60), at=0), A(ov.hermes(W, H, vertical=V), at=1)], lead=0.2, tail=0.6),
 dict(bg=('image', C + 'birkin_croc.jpg', (1.0, 1.1), 0.5, 0.45), grade=0.6, credit='사진: Ohconfucius, Wikimedia Commons (CC BY 3.0)',
      lines=[('쉽게 살 수 없을수록 더 갖고 싶어지는 것. 희소성 효과입니다.', '쉽게 살 수 없을수록 더 갖고 싶어지는 것. 희소성 효과입니다.'),
             ('자세한 분석은 브동산에서 확인하세요.', '자세한 분석은 브동산에서 확인하세요.')],
      ov=[I(lambda: ov.chip(W, H, '희소성 효과', 'Scarcity Effect', y=250, vertical=V), at=0)], lead=0.2, tail=0.6),
 end('', ''),
]

SB = [
 dict(bg=('video', P + 'p_wine_a.mp4', 3.0), grade=0.55, credit='영상: Pexels (자료 화면)',
      lines=[('가격을 올렸는데, 더 사고 싶어진다고요?', '가격을 올렸는데, 더 사고 싶어진다고요?')],
      ov=[I(lambda: ov.title(W, H, '가격을 올렸는데\n더 사고 싶어진다고?', 'BRAND INSIGHT EP.01', y=420, size=100), at=0.0)], lead=0.4, tail=0.5),
 dict(bg=('video', P + 'p_wine_b.mp4', 2.0), grade=0.55, credit='Plassmann 외 (2008) PNAS · 영상: Pexels (자료 화면)',
      lines=[('같은 와인에 90달러, 10달러 가격표를 붙였더니,', '같은 와인에 구십 달러, 십 달러 가격표를 붙였더니,'),
             ('90달러라고 들은 쪽을 더 맛있다고 했습니다. 뇌의 쾌감 영역도 더 크게 반응했죠.', '구십 달러라고 들은 쪽을 더 맛있다고 했습니다. 뇌의 쾌감 영역도 더 크게 반응했죠.')],
      ov=[I(lambda: ov.tags(W, H, '$10', '$90', vertical=V), at=0)], lead=0.2, tail=0.4),
 dict(bg=('color',), credit='사진: 소스타인 베블런 초상, Wikimedia Commons (퍼블릭 도메인)',
      lines=[('1899년 베블런은 이걸 과시적 소비라고 불렀습니다.', '천팔백구십구 년 베블런은 이걸 과시적 소비라고 불렀습니다.'),
             ('비싸다는 사실 자체가 가치가 되는 것, 베블런 효과입니다.', '비싸다는 사실 자체가 가치가 되는 것, 베블런 효과입니다.')],
      ov=[I(lambda: ov.picture(W, H, C + 'veblen.jpg', (240, 470, 840, 1230), '소스타인 베블런(1857~1929) · 『유한계급론』 1899'), at=0),
          I(lambda: ov.chip(W, H, '베블런 효과', 'Veblen Effect', y=250, vertical=V), at=1)], lead=0.2, tail=0.4),
 dict(bg=('image', C + 'burberry_chi.jpg', (1.0, 1.08), 0.5, 0.55), grade=0.65, credit='사진: Lacrossewi, Wikimedia Commons (CC BY-SA 4.0) · 출처: Irish Times 2024.7.15',
      lines=[('단, 조건이 있습니다. 버버리는 더 비싼 브랜드가 되려다 분기 매출이 22% 줄었습니다.', '단, 조건이 있습니다. 버버리는 더 비싼 브랜드가 되려다 분기 매출이 이십이 퍼센트 줄었습니다.'),
             ('비싼 가격엔 이유가 먼저 있어야 합니다.', '비싼 가격엔 이유가 먼저 있어야 합니다.')],
      ov=[I(lambda: ov.stat(W, H, [('−22%', '버버리 분기 소매 매출 (2024)')], x=100, y=250, vertical=V), at=0)], lead=0.2, tail=0.4),
 dict(bg=('color',), credit='전체 분석 · brandongsan.com',
      lines=[('베블런 효과, 저장해 두세요. 전체 분석은 브동산에서.', '베블런 효과, 저장해 두세요. 전체 분석은 브동산에서.')],
      ov=[I(lambda: ov.title(W, H, '베블런 효과', '비싸다는 사실 자체가 수요가 되는 것.\n단, 가격보다 이유가 먼저다.', y=560, size=110, kicker='저장해 두세요'), at=0.0)], lead=0.2, tail=0.8),
 end('', ''),
]

if __name__ == '__main__':
    which = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'tts'
    S = SA if which == 'A' else SB
    tot = vid.prepare(S, WK + '/tts/shorts', rate='+16%')
    T = vid.build_timeline(S, lead=0.3, gap=0.25, tail=0.4)
    print(f'{which}: narration {tot:.1f}s total {T:.1f}s')
    for i, s in enumerate(S): print(i, f"{s['start']:.1f}+{s['dur']:.1f}", [round(l['dur'], 1) for l in s['lines_meta']])
    if mode == 'preview':
        pv = {int(a): [float(b)] for a, b in (x.split(':') for x in sys.argv[3:])}
        vid.render(S, W, H, WK + f'/work/pv_short{which}', 'BRAND INSIGHT  EP.01', vertical=True, preview=pv, tl=dict(lead=0.3, gap=0.25, tail=0.4))
    elif mode == 'render':
        out = WK + '/out/EP01_shortA.mp4' if which == 'A' else WK + '/out/EP01_shortB.mp4'
        vid.render(S, W, H, out, 'BRAND INSIGHT  EP.01', vertical=True, sfx_events=[(S[-1]['start'] - 0.6, 'shimmer', 0.3)], tl=dict(lead=0.3, gap=0.25, tail=0.4))
