# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.05 메인 영상(16:9) — 상자가 더 비싸 보이는 이유, 언박싱은 설계된 경험이다"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK
from PIL import ImageDraw
import vid, ov, gfx05
from vid import layer, ease

W, H = 1920, 1080
C = WK + '/src/commons/'; P = WK + '/src/pexels/'
I = lambda fn, **k: dict(k='img', fn=fn, **k)
A = lambda fn, **k: dict(k='anim', fn=fn, **k)
LABEL = 'BRAND INSIGHT  EP.05'


def chart(fn, box=(150, 70, 1770, 960), dur=3.0, s=1.05):
    """gfx05 그림을 어두운 판 위에 그리며 자라나게."""
    x0, y0, x1, y1 = box
    def f(t):
        im = layer(W, H)
        ImageDraw.Draw(im).rounded_rectangle(box, radius=24, fill=(8, 8, 9, 220))
        ch = fn('dark', int(x1 - x0 - 40), int(y1 - y0 - 30), prog=ease(t / dur), fam='pt', s=s, bg=False, title=True, src=False)
        im.alpha_composite(ch, (int(x0 + 20), int(y0 + 15)))
        return im
    return f


S = [
 # Hook
 dict(bg=('video', P + 'ribbon_a.mp4', 3.0), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[('선물 상자를 열기도 전에, 이미 좋은 물건일 것 같다는 기분이 들 때가 있죠.', '선물 상자를 열기도 전에, 이미 좋은 물건일 것 같다는 기분이 들 때가 있죠.'),
             ('그 기분은 우연이 아닙니다. 브랜드가 설계한 겁니다.', '그 기분은 우연이 아닙니다. 브랜드가 설계한 겁니다.')],
      ov=[I(lambda: ov.title(W, H, '상자가 더 비싸\n보이는 이유', 'BRAND INSIGHT EP.05 · 언박싱은 설계된 경험이다', y=330, size=104, box=True), at=1)], tail=1.0),
 dict(bg=('video', P + 'blue_a.mp4', 0.5), grade=0.55, credit='영상: Pexels (자료 화면) · 출처: Think with Google',
      lines=[('언박싱은 제품의 포장을 처음 푸는 순간입니다.', '언박싱은 제품의 포장을 처음 푸는 순간입니다.'),
             ('구글은 이 장면이 유튜브에서 하나의 영상 장르가 됐다고 설명합니다.', '구글은 이 장면이 유튜브에서 하나의 영상 장르가 됐다고 설명합니다.')],
      ov=[I(lambda: ov.chip(W, H, '언박싱', 'Unboxing · 첫 번째 사용 경험', y=300), at=1)]),
 # Theory
 dict(bg=('color',), credit='근거: Krishna(2012) JCP 22(3) · Piqueras-Fiszman & Spence(2012) · 브동산 자체 제작',
      lines=[('상자의 무게, 색, 촉감, 열리는 속도는 안에 든 제품의 인상으로 옮겨 갑니다.', '상자의 무게, 색, 촉감, 열리는 속도는 안에 든 제품의 인상으로 옮겨 갑니다.'),
             ('이걸 감각 전이라고 부릅니다.', '이걸 감각 전이라고 부릅니다.')],
      ov=[A(chart(gfx05.transfer, box=(150, 60, 1770, 930), dur=3.4, s=1.12), at=0.15)], chrome=True),
 dict(bg=('video', P + 'redbox_a.mp4', 5.0), grade=0.55, credit='영상: Pexels (자료 화면) · 출처: Piqueras-Fiszman & Spence(2012) Food Quality and Preference 25(1)',
      lines=[('와인 병이 무거울수록 비싸고 좋은 와인이라고 믿는 경향이 확인됐습니다.', '와인 병이 무거울수록 비싸고 좋은 와인이라고 믿는 경향이 확인됐습니다.'),
             ('2012년 현장 조사와 스페인 소비자 150명 설문이었죠.', '이천십이 년 현장 조사와 스페인 소비자 백오십 명 설문이었죠.')],
      ov=[I(lambda: ov.stat(W, H, [('150명', '스페인 소비자 설문 · 병이 무거울수록 비싸고 좋다고 믿는 경향')], x=120, y=300), at=1, delay=0.4)]),
 dict(bg=('video', P + 'open_a.mp4', 6.0), grade=0.55, credit='영상: Pexels (자료 화면)',
      lines=[('그렇다면 브랜드는 이 순간을 어떻게 설계할까요?', '그렇다면 브랜드는 이 순간을 어떻게 설계할까요?'),
             ('세 가지 사례를 보겠습니다.', '세 가지 사례를 보겠습니다.')],
      ov=[I(lambda: ov.title(W, H, '세 가지 사례', '애플 · 티파니 · 에르메스', y=330, size=100), at=1)]),
 # Case A
 dict(bg=('video', P + 'hands_a.mp4', 2.0), grade=0.55, credit='영상: Pexels (자료 화면 · 애플 제품 아님) · 출처: RetailBrew 2023.3.16',
      lines=[('애플 상자는 뚜껑을 잡아당겨도 곧바로 열리지 않고 잠시 버팁니다.', '애플 상자는 뚜껑을 잡아당겨도 곧바로 열리지 않고 잠시 버팁니다.'),
             ('리테일브루는 뚜껑과 아래 상자가 거의 맞물려 잠깐 기다려야 열린다고 설명했습니다.', '리테일브루는 뚜껑과 아래 상자가 거의 맞물려 잠깐 기다려야 열린다고 설명했습니다.')],
      ov=[I(lambda: ov.title(W, H, 'CASE A · 애플', None, y=130, size=44, align='left', x=110), at=0)]),
 dict(bg=('video', P + 'open_a.mp4', 10.0), grade=0.6, credit='영상: Pexels (자료 화면) · 출처: 아이작슨 전기를 인용한 BGR·RetailBrew(재인용)',
      lines=[('스티브 잡스와 조너선 아이브는 포장을 푸는 과정을 하나의 의식으로 봤다고 전해집니다.', '스티브 잡스와 조너선 아이브는 포장을 푸는 과정을 하나의 의식으로 봤다고 전해집니다.'),
             ('다만 재인용이라 원문은 직접 확인하지 못했습니다.', '다만 재인용이라 원문은 직접 확인하지 못했습니다.')],
      ov=[I(lambda: ov.chip(W, H, '포장 풀기의 의식', '전기 인용 기사 · 재인용', y=300), at=1)]),
 # Case B
 dict(bg=('image', C + 'tiffany_boxes.jpg', (1.0, 1.1), 0.5, 0.5), grade=0.6, credit='사진: Ajay Suresh (New York), Wikimedia Commons (CC BY 2.0) · 출처: Tiffany & Co.',
      lines=[('티파니 블루는 1998년부터 색 상표로 등록됐습니다.', '티파니 블루는 천구백구십팔 년부터 색 상표로 등록됐습니다.'),
             ('2001년에는 팬톤이 전용색 1837 블루로 표준화했고, 시중에 팔지 않습니다.', '이천일 년에는 팬톤이 전용색 천팔백삼십칠 블루로 표준화했고, 시중에 팔지 않습니다.')],
      ov=[I(lambda: ov.title(W, H, 'CASE B · 티파니', None, y=130, size=44, align='left', x=110), at=0),
          I(lambda: ov.stat(W, H, [('1998', '티파니 블루 · 색 상표 등록')], x=1000, y=300), at=1, delay=0.5)]),
 dict(bg=('color',), credit='출처: Tiffany & Co. 공식 설명 · 브동산 자체 제작',
      lines=[('이 색이 처음 쓰인 곳은 1845년 카탈로그 표지였다고 전해집니다.', '이 색이 처음 쓰인 곳은 천팔백사십오 년 카탈로그 표지였다고 전해집니다.'),
             ('책 표지의 색이 상자와 쇼핑백으로 번져, 법이 지켜 주는 자산이 됐습니다.', '책 표지의 색이 상자와 쇼핑백으로 번져, 법이 지켜 주는 자산이 됐습니다.')],
      ov=[A(chart(gfx05.timeline, box=(150, 120, 1770, 900), dur=3.4, s=1.1), at=0.15)], chrome=True),
 # Case C
 dict(bg=('video', P + 'ribbon_a.mp4', 6.0), grade=0.55, credit='영상: Pexels (자료 화면 · 에르메스 제품 아님) · 출처: The Fashion Law 2020.5.22',
      lines=[('에르메스의 주황 상자는 전쟁 중 공급난에서 시작됐다고 전해집니다.', '에르메스의 주황 상자는 전쟁 중 공급난에서 시작됐다고 전해집니다.'),
             ('크림색 판지를 구하기 어려워 남아 있던 주황 상자를 썼다는 이야기죠.', '크림색 판지를 구하기 어려워 남아 있던 주황 상자를 썼다는 이야기죠.')],
      ov=[I(lambda: ov.title(W, H, 'CASE C · 에르메스', None, y=130, size=44, align='left', x=110), at=0)]),
 dict(bg=('video', P + 'redbox_a.mp4', 25.0), grade=0.6, credit='영상: Pexels (자료 화면 · 에르메스 제품 아님)',
      lines=[('연도는 매체마다 달라 1940년대 전쟁 중이라고만 말씀드립니다.', '연도는 매체마다 달라 천구백사십 년대 전쟁 중이라고만 말씀드립니다.'),
             ('중요한 건, 같은 색을 오래 쓰자 그 색이 브랜드가 됐다는 점입니다.', '중요한 건, 같은 색을 오래 쓰자 그 색이 브랜드가 됐다는 점입니다.')],
      ov=[I(lambda: ov.chip(W, H, '일관성이 자산이 된다', '시작이 우연이어도 쌓이면 자산', y=300), at=1)]),
 # Limits
 dict(bg=('video', P + 'hands_a.mp4', 8.0), grade=0.6, credit='영상: Pexels (자료 화면)',
      lines=[('하지만 상자가 제품을 대신하진 못합니다.', '하지만 상자가 제품을 대신하진 못합니다.'),
             ('이 연구들은 대부분 식품과 와인 실험이라, 명품이나 집으로 넓히면 유추입니다.', '이 연구들은 대부분 식품과 와인 실험이라, 명품이나 집으로 넓히면 유추입니다.')],
      ov=[I(lambda: ov.chip(W, H, '설계는 첫 만남의 문', '방 안은 제품이 책임진다', y=300), at=1)]),
 # Real estate
 dict(bg=('color',), credit='브동산 해석 · 부동산 분야 별도 연구는 확인되지 않음',
      lines=[('집도 비슷합니다. 모델하우스 동선, 마감의 촉감, 입주 첫날의 키 인도.', '집도 비슷합니다. 모델하우스 동선, 마감의 촉감, 입주 첫날의 키 인도.'),
             ('가격표에 없는 값이 아니라, 가격을 받아들이게 만드는 장치입니다.', '가격표에 없는 값이 아니라, 가격을 받아들이게 만드는 장치입니다.')],
      ov=[I(lambda: ov.title(W, H, '모델하우스도\n언박싱이다', '브동산 인사이트', y=300, size=96, kicker='브동산 인사이트'), at=0)], chrome=True),
 dict(bg=('video', P + 'tie_a.mp4', 3.0), grade=0.6, credit='영상: Pexels (자료 화면)',
      lines=[('그래서 견본주택에서 본 마감과 입주한 단지의 마감이 같은지 따져 보세요.', '그래서 견본주택에서 본 마감과 입주한 단지의 마감이 같은지 따져 보세요.'),
             ('분양가가 적정한지는 포장이 아니라 비교단지와 시세로 확인해야 합니다.', '분양가가 적정한지는 포장이 아니라 비교단지와 시세로 확인해야 합니다.')],
      ov=[I(lambda: ov.chip(W, H, '포장이 아니라 비교단지', '분양가는 시세로 확인', y=300), at=1)]),
 # Ending
 dict(bg=('video', P + 'ribbon_a.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[('상자는 첫 만남의 문입니다. 방 안은 제품이 책임집니다.', '상자는 첫 만남의 문입니다. 방 안은 제품이 책임집니다.'),
             ('여러분이 최근 산 물건 가운데, 상자를 열던 순간이 기억나는 건 무엇인가요?', '여러분이 최근 산 물건 가운데, 상자를 열던 순간이 기억나는 건 무엇인가요?')],
      ov=[I(lambda: ov.title(W, H, '상자는 문이고\n방은 제품이다', None, y=320, size=92), at=0)], tail=1.0),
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
        vid.render(S, W, H, WK + '/out/EP05_main.mp4', LABEL, sfx_events=ev)
