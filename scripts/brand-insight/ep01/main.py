# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.01 메인 영상(16:9) — 왜 비싸야 더 잘 팔릴까?"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from paths import WORK as WK, SCRIPTS

import sys, os
import vid, ov
W, H = 1920, 1080
C = WK + '/src/commons/'; P = WK + '/src/pexels/'
I = lambda fn, **k: dict(k='img', fn=fn, **k)
A = lambda fn, **k: dict(k='anim', fn=fn, **k)

S = [
 # Hook
 dict(bg=('image', C + 'chanel_cambon09.jpg', (1.0, 1.1), 0.55), grade=0.55, credit='사진: ashton, Wikimedia Commons (CC BY 2.0) · 가격: 샤넬코리아 홈페이지(경향신문·SBS Biz 2026.1.13)',
      lines=[('샤넬 가방 하나가 2,033만 원이 됐습니다.', '샤넬 가방 하나가 이천삼십삼만 원이 됐습니다.')],
      ov=[A(ov.counter(W, H, 1892, 2033, '샤넬 클래식 맥시 핸드백 · 국내가 · 2026.1.13'), at=0.0)], tail=1.2),
 dict(bg=('image', C + 'birkin_croc.jpg', (1.0, 1.12), 0.5, 0.45), grade=0.45, credit='사진: Ohconfucius, Wikimedia Commons (CC BY 3.0)',
      lines=[('값이 오르면 덜 팔려야 하는데, 왜 어떤 브랜드는 비쌀수록 더 갖고 싶어질까요?', '값이 오르면 덜 팔려야 하는데, 왜 어떤 브랜드는 비쌀수록 더 갖고 싶어질까요?')],
      ov=[I(lambda: ov.title(W, H, '왜 비싸야 더 잘 팔릴까?', 'BRAND INSIGHT EP.01 · 브랜드의 비밀', y=360, size=110), at=0, delay=0.3)], tail=1.0),
 # Background
 dict(bg=('video', P + 'tag_a.mp4', 0.5), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[('경제학의 수요 법칙은 단순합니다. 값이 오르면 덜 삽니다.', '경제학의 수요 법칙은 단순합니다. 값이 오르면 덜 삽니다.')],
      ov=[I(lambda: ov.chip(W, H, '가격 ↑  →  수요 ↓', '수요의 법칙 · Law of Demand', y=330), at=0)]),
 dict(bg=('color',), credit='사진: 소스타인 베블런 초상, Wikimedia Commons (퍼블릭 도메인)',
      lines=[('그런데 1899년, 경제학자 소스타인 베블런은 남에게 보이기 위한 소비를 ‘과시적 소비’라고 불렀습니다.', '그런데 천팔백구십구 년, 경제학자 소스타인 베블런은 남에게 보이기 위한 소비를 과시적 소비라고 불렀습니다.'),
             ('비싸다는 사실 자체가 가치가 되는 소비죠.', '비싸다는 사실 자체가 가치가 되는 소비죠.')],
      ov=[I(lambda: ov.picture(W, H, C + 'veblen.jpg', (180, 120, 700, 840), '소스타인 베블런(1857~1929)'), at=0),
          I(lambda: ov.title(W, H, '과시적 소비', 'Conspicuous Consumption\n『유한계급론(The Theory of the Leisure Class)』 1899', y=330, size=100, align='left', x=820, kicker='베블런 효과 · Veblen Effect'), at=0, delay=0.6)]),
 # Case Hermès
 dict(bg=('video', P + 'craft_a.mp4', 0.5), grade=0.6, credit='영상: Pexels (자료 화면 · 에르메스 공방 아님)',
      lines=[('에르메스 버킨은 장인 한 명이 처음부터 끝까지 만듭니다.', '에르메스 버킨은 장인 한 명이 처음부터 끝까지 만듭니다.'),
             ('회사 설명으로는 가방 하나에 17시간이 넘게 걸립니다.', '회사 설명으로는 가방 하나에 열일곱 시간이 넘게 걸립니다.'),
             ('빨리, 많이 만들 수 없는 구조죠.', '빨리, 많이 만들 수 없는 구조죠.')],
      ov=[I(lambda: ov.title(W, H, 'CASE A · 에르메스', None, y=130, size=44, align='left', x=110), at=0),
          I(lambda: ov.stat(W, H, [('17시간+', '버킨 1개 · 장인 1명이 처음부터 끝까지')], x=120, y=300), at=1)]),
 dict(bg=('color',), credit='출처: 에르메스 연간 실적 발표(2019~2025)',
      lines=[('그런데 지난해 에르메스는 매출 160억 유로, 영업이익률 41%를 냈습니다.', '그런데 지난해 에르메스는 매출 백육십억 유로, 영업이익률 사십일 퍼센트를 냈습니다.'),
             ('6년 사이 매출은 두 배 넘게 늘었고, 남는 몫도 커졌습니다.', '육 년 사이 매출은 두 배 넘게 늘었고, 남는 몫도 커졌습니다.')],
      ov=[A(ov.hermes(W, H), at=0.15)], chrome=True),
 dict(bg=('image', C + 'hermes_fsh_31.jpg', (1.0, 1.1), 0.5, 0.4), grade=0.5, credit='사진: Polymagou, Wikimedia Commons (CC BY 4.0) · 인용: The National 2025.10',
      lines=[('회사는 희소성이 목표가 아니라고 말합니다.', '회사는 희소성이 목표가 아니라고 말합니다.'),
             ('하지만 시장은 이것을 희소성의 힘으로 읽습니다.', '하지만 시장은 이것을 희소성의 힘으로 읽습니다.')],
      ov=[I(lambda: ov.quote(W, H, '“희소성은 우리의 목표가 아니다”', '기욤 드 세느 · 에르메스 부사장', y=300), at=0)]),
 # Case Rolex
 dict(bg=('image', C + 'rolex_watches_hel.jpg', (1.0, 1.1), 0.5, 0.5), grade=0.5, credit='사진: Arto Alanenpää, Wikimedia Commons (CC BY-SA 4.0) · 숫자: 모건스탠리·LuxeConsult 추정',
      lines=[('롤렉스도 비슷합니다. 모건스탠리 추정으로 롤렉스는 2년 연속 생산을 줄였는데,', '롤렉스도 비슷합니다. 모건스탠리 추정으로 롤렉스는 이 년 연속 생산을 줄였는데,'),
             ('매출은 110억 스위스프랑을 넘겼습니다. 덜 만들고, 더 번 겁니다.', '매출은 백십억 스위스 프랑을 넘겼습니다. 덜 만들고, 더 번 겁니다.')],
      ov=[I(lambda: ov.title(W, H, 'CASE B · 롤렉스', None, y=130, size=44, align='left', x=110), at=0),
          I(lambda: ov.stat(W, H, [('생산 ↓', '2년 연속 감소 · 약 110만~115만 개(2025)')], x=120, y=290), at=0, delay=1.0),
          I(lambda: ov.stat(W, H, [('110억+', '스위스프랑 도매 매출(2025, 추정)')], x=1080, y=290), at=1)]),
 # Theory
 dict(bg=('color',), credit='Worchel·Lee·Adewole (1975) Journal of Personality and Social Psychology',
      lines=[('심리학 실험도 있습니다. 1975년, 같은 쿠키를 10개 든 병과 2개 든 병에 담았더니,', '심리학 실험도 있습니다. 천구백칠십오 년, 같은 쿠키를 열 개 든 병과 두 개 든 병에 담았더니,'),
             ('사람들은 2개 남은 쪽을 더 원했습니다. 희소성 효과입니다.', '사람들은 두 개 남은 쪽을 더 원했습니다. 희소성 효과입니다.')],
      ov=[I(lambda: ov.exp(W, H, 'cookie', cx=W / 2), at=0),
          I(lambda: ov.chip(W, H, '희소성 효과', 'Scarcity Effect', x=1370, y=180), at=1)]),
 dict(bg=('video', P + 'wine_a.mp4', 0.0), grade=0.55, credit='Plassmann 외 (2008) PNAS · 영상: Pexels (자료 화면)',
      lines=[('2008년에는 같은 와인에 90달러, 10달러 가격표를 붙였습니다.', '이천팔 년에는 같은 와인에 구십 달러, 십 달러 가격표를 붙였습니다.'),
             ('90달러라고 들은 쪽이 더 맛있다고 했고, 뇌의 쾌감 영역도 더 크게 반응했습니다.', '구십 달러라고 들은 쪽이 더 맛있다고 했고, 뇌의 쾌감 영역도 더 크게 반응했습니다.'),
             ('가격이 경험 자체를 바꾼 거죠.', '가격이 경험 자체를 바꾼 거죠.')],
      ov=[I(lambda: ov.tags(W, H, '$10', '$90'), at=0, until=1),
          I(lambda: ov.chip(W, H, '가격이 경험을 바꾼다', 'Marketing Placebo Effect', y=330), at=2)]),
 dict(bg=('video', P + 'bags_a.mp4', 1.0), grade=0.55, credit='Han·Nunes·Drèze (2010) Journal of Marketing · 영상: Pexels (자료 화면)',
      lines=[('그리고 과시할 필요가 없는 부자는 로고를 숨깁니다.', '그리고 과시할 필요가 없는 부자는 로고를 숨깁니다.'),
             ('로고가 작게 들어간 가방이 오히려 수백 달러 더 비쌌다는 연구도 있습니다.', '로고가 작게 들어간 가방이 오히려 수백 달러 더 비쌌다는 연구도 있습니다.')],
      ov=[I(lambda: ov.exp(W, H, 'logo', cx=W / 2), at=1),
          I(lambda: ov.chip(W, H, '지위 신호', 'Status Signaling', x=1370, y=180), at=0)]),
 # Insight
 dict(bg=('image', C + 'burberry_chi.jpg', (1.0, 1.1), 0.5, 0.55), grade=0.5, credit='사진: Lacrossewi, Wikimedia Commons (CC BY-SA 4.0) · 출처: Irish Times 2024.7.15',
      lines=[('하지만 값만 올린다고 되는 건 아닙니다.', '하지만 값만 올린다고 되는 건 아닙니다.'),
             ('버버리는 더 비싼 브랜드가 되려다 분기 매출이 22% 줄었고, CEO가 바뀌었습니다.', '버버리는 더 비싼 브랜드가 되려다 분기 매출이 이십이 퍼센트 줄었고, 씨이오가 바뀌었습니다.')],
      ov=[I(lambda: ov.title(W, H, 'CASE C · 버버리', None, y=130, size=44, align='left', x=110), at=0),
          I(lambda: ov.stat(W, H, [('−22%', '분기 소매 매출 · 2024년 7월 CEO 교체')], x=120, y=300), at=1)]),
 dict(bg=('image', C + 'chanel_display11.jpg', (1.0, 1.1), 0.5, 0.4), grade=0.48, credit='사진: Chris Waits, Wikimedia Commons (CC BY 2.0) · 출처: 로이터 2026.5',
      lines=[('샤넬도 큰 폭의 가격 인상 뒤 2024년 매출이 줄었고, 새 디자이너의 컬렉션으로 다시 성장했습니다.', '샤넬도 큰 폭의 가격 인상 뒤 이천이십사 년 매출이 줄었고, 새 디자이너의 컬렉션으로 다시 성장했습니다.'),
             ('비싼 가격은 결과입니다. 이유가 먼저죠.', '비싼 가격은 결과입니다. 이유가 먼저죠.')],
      ov=[I(lambda: ov.stat(W, H, [('2024 −4.3%', '샤넬 매출 · 큰 폭 가격 인상 뒤'), ('2025 +2%', '새 디렉터 컬렉션으로 회복')], x=120, y=200), at=0, until=0),
          I(lambda: ov.title(W, H, '가격은 결과,\n이유가 먼저', None, y=300, size=120), at=1)]),
 # Ending
 dict(bg=('video', P + 'seoul_b.mp4', 2.0), grade=0.55, credit='영상: Pexels · 하이엔드 공급: 부동산114',
      lines=[('아파트도 마찬가지 아닐까요? 분양가가 높다고 하이엔드가 되지는 않습니다.', '아파트도 마찬가지 아닐까요? 분양가가 높다고 하이엔드가 되지는 않습니다.'),
             ('여러분이 기꺼이 더 내는 브랜드, 그 이유는 무엇인가요?', '여러분이 기꺼이 더 내는 브랜드, 그 이유는 무엇인가요?')],
      ov=[I(lambda: ov.title(W, H, '비싸서 팔리는 게 아니라\n팔릴 이유가 있어서 비싸도 팔린다', None, y=320, size=78), at=0)], tail=1.0),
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
        vid.render(S, W, H, WK + '/work/pv_main', 'BRAND INSIGHT  EP.01', preview=pv)
    elif mode == 'render':
        ev = [(S[0]['start'] + 2.9, 'lowhit', 0.35), (S[5]['start'] + 3.5, 'ping', 0.25), (S[-1]['start'] - 0.5, 'shimmer', 0.3)]
        vid.render(S, W, H, WK + '/out/EP01_main.mp4', 'BRAND INSIGHT  EP.01', sfx_events=ev)
