# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.05 숏폼 A·B (9:16). 속도: docs/shorts-speed-2026-12.md (vid.SHORTS_RATE · fast_shorts · SHORTS_TL)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK
from PIL import ImageDraw
import vid, ov, gfx05
from vid import layer, ease

W, H = 1080, 1920
C = WK + '/src/commons/'; P = WK + '/src/pexels/'
I = lambda fn, **k: dict(k='img', fn=fn, **k)
A = lambda fn, **k: dict(k='anim', fn=fn, **k)
V = True
LABEL = 'BRAND INSIGHT  EP.05'


def vchart(fn, y0=430, h=900, dur=3.0, s=0.82):
    box = (30, y0, W - 30, y0 + h)
    def f(t):
        im = layer(W, H); ImageDraw.Draw(im).rounded_rectangle(box, radius=24, fill=(8, 8, 9, 220))
        ch = fn('dark', W - 80, h - 30, prog=ease(t / dur), fam='pt', s=s, bg=False, title=True, src=False)
        im.alpha_composite(ch, (40, y0 + 15)); return im
    return f


def end():
    return dict(bg=('color',), lines=[], min=2.6, chrome=False, vig=False, ov=[I(lambda: ov.endcard(W, H, vertical=True), at=0.0, rise=0)])


# A: 대중적 호기심 — 아이폰 상자는 왜 천천히 열릴까
SA = [
 dict(bg=('video', P + 'open_a.mp4', 8.0, 0.5), grade=0.5, credit='영상: Pexels (자료 화면 · 특정 브랜드 제품 아님)',
      lines=[('아이폰 상자는 왜 뚜껑이 천천히 열릴까요?', '아이폰 상자는 왜 뚜껑이 천천히 열릴까요?'),
             ('리테일브루는 뚜껑과 아래 상자가 거의 맞물려, 잠깐 기다려야 열린다고 설명했습니다.', '리테일브루는 뚜껑과 아래 상자가 거의 맞물려, 잠깐 기다려야 열린다고 설명했습니다.')],
      ov=[I(lambda: ov.title(W, H, '상자는 왜\n천천히 열릴까?', 'BRAND INSIGHT EP.05', y=420, size=118), at=0.0)], lead=0.4, tail=0.4),
 dict(bg=('video', P + 'redbox_a.mp4', 5.0, 0.5), grade=0.55, credit='영상: Pexels (자료 화면) · 출처: RetailBrew 2023.3.16 (아이작슨 전기 재인용)',
      lines=[('그 기다림이 개봉의 기대감을 키우려는 의도라는 해석이 있습니다.', '그 기다림이 개봉의 기대감을 키우려는 의도라는 해석이 있습니다.'),
             ('포장 푸는 과정을 하나의 의식으로 봤다는 전언도 있죠.', '포장 푸는 과정을 하나의 의식으로 봤다는 전언도 있죠.')],
      ov=[I(lambda: ov.chip(W, H, '포장 풀기의 의식', '재인용 · 원문 미확인', y=330, vertical=V), at=0)], lead=0.2, tail=0.3),
 dict(bg=('color',), credit='근거: Krishna(2012) · Piqueras-Fiszman & Spence(2012) Food Quality and Preference 25(1)',
      lines=[('상자의 무게, 색, 속도는 안에 든 제품의 인상으로 옮겨 갑니다.', '상자의 무게, 색, 속도는 안에 든 제품의 인상으로 옮겨 갑니다.'),
             ('감각 전이라고 부릅니다.', '감각 전이라고 부릅니다.'),
             ('와인 병이 무거울수록 비싸고 좋다고 믿는 경향도 확인됐죠.', '와인 병이 무거울수록 비싸고 좋다고 믿는 경향도 확인됐죠.')],
      ov=[A(vchart(gfx05.transfer_v, y0=330, h=940, s=1.0, dur=4.0), at=0.1)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'ribbon_a.mp4', 5.0, 0.5), grade=0.55, credit='영상: Pexels (자료 화면)',
      lines=[('다만 상자가 제품을 대신하진 못합니다. 연구도 대부분 식품과 와인 실험이죠.', '다만 상자가 제품을 대신하진 못합니다. 연구도 대부분 식품과 와인 실험이죠.'),
             ('상자는 첫 만남의 문, 방 안은 제품이 책임집니다.', '상자는 첫 만남의 문, 방 안은 제품이 책임집니다.'),
             ('전체 분석은 브동산에서.', '전체 분석은 브동산에서.')],
      ov=[I(lambda: ov.title(W, H, '상자는 문이고\n방은 제품이다', None, y=560, size=86), at=0)], lead=0.2, tail=0.6),
 end(),
]

# B: 이론 하나를 사례로 — 티파니 블루가 자산이 된 순서 (저장용)
SB = [
 dict(bg=('image', C + 'tiffany_boxes.jpg', (1.0, 1.15), 0.3, 0.5), grade=0.6, credit='사진: Ajay Suresh (New York), Wikimedia Commons (CC BY 2.0)',
      lines=[('이 파란색을 보면 어떤 브랜드가 떠오르나요?', '이 파란색을 보면 어떤 브랜드가 떠오르나요?'),
             ('로고를 가려도 알아보는 색, 티파니 블루입니다.', '로고를 가려도 알아보는 색, 티파니 블루입니다.'),
             ('이 색이 자산이 된 순서를 세 단계로 보겠습니다.', '이 색이 자산이 된 순서를 세 단계로 보겠습니다.')],
      ov=[I(lambda: ov.title(W, H, '이 파란색은\n누구 걸까?', 'BRAND INSIGHT EP.05', y=400, size=116), at=0.0)], lead=0.4, tail=0.4),
 dict(bg=('video', P + 'ribbon_a.mp4', 8.0, 0.5), grade=0.6, credit='영상: Pexels (자료 화면) · 출처: Tiffany & Co. 공식 설명',
      lines=[('처음 쓰인 곳은 상자가 아니라, 1845년 카탈로그 표지였다고 전해집니다.', '처음 쓰인 곳은 상자가 아니라, 천팔백사십오 년 카탈로그 표지였다고 전해집니다.')],
      ov=[I(lambda: ov.stat(W, H, [('① 1845', '연간 카탈로그 표지에 처음 사용')], x=90, y=320, vertical=V), at=0)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'tie_a.mp4', 5.0, 0.5), grade=0.6, credit='영상: Pexels (자료 화면) · 출처: Tiffany & Co. 공식 설명',
      lines=[('1998년, 이 색이 색 상표로 등록됐습니다.', '천구백구십팔 년, 이 색이 색 상표로 등록됐습니다.')],
      ov=[I(lambda: ov.stat(W, H, [('② 1998', '색 상표로 등록')], x=90, y=320, vertical=V), at=0)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'hands_a.mp4', 4.0, 0.5), grade=0.6, credit='영상: Pexels (자료 화면) · 출처: Tiffany & Co. 공식 설명',
      lines=[('2001년엔 팬톤이 전용색 1837 블루로 표준화했고, 시중에 팔지 않습니다.', '이천일 년엔 팬톤이 전용색 천팔백삼십칠 블루로 표준화했고, 시중에 팔지 않습니다.')],
      ov=[I(lambda: ov.stat(W, H, [('③ 2001', '팬톤 전용색 1837 Blue로 표준화')], x=90, y=320, vertical=V), at=0)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'choc_a.mp4', 2.0, 0.5), grade=0.55, credit='영상: Pexels (자료 화면) · 출처: The Fashion Law 2020.5.22',
      lines=[('에르메스 주황도 전쟁 중 공급난에서 시작됐다고 전해집니다.', '에르메스 주황도 전쟁 중 공급난에서 시작됐다고 전해집니다.'),
             ('시작이 우연이어도, 같은 색을 오래 쓰면 자산이 됩니다.', '시작이 우연이어도, 같은 색을 오래 쓰면 자산이 됩니다.'),
             ('저장해 두세요. 전체 분석은 브동산에서.', '저장해 두세요. 전체 분석은 브동산에서.')],
      ov=[I(lambda: ov.title(W, H, '색 하나가\n자산이 되기까지', '일관성이 쌓이면 색이 브랜드가 된다.', y=560, size=92, kicker='저장해 두세요'), at=0.0)], lead=0.2, tail=0.8),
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
        vid.render(S, W, H, WK + f'/out/EP05_short{which}.mp4', LABEL, vertical=True, sfx_events=[(S[-1]['start'] - 0.6, 'shimmer', 0.3)], tl=tl)
