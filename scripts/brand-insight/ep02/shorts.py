# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.02 숏폼 A·B (9:16)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK
from PIL import ImageDraw
import vid, ov, gfx02
from vid import layer, ease

W, H = 1080, 1920
C = WK + '/src/commons/'; P = WK + '/src/pexels/'
I = lambda fn, **k: dict(k='img', fn=fn, **k)
A = lambda fn, **k: dict(k='anim', fn=fn, **k)
V = True
LABEL = 'BRAND INSIGHT  EP.02'


def vchart(fn, y0=430, h=900, dur=3.0, s=0.82):
    box = (30, y0, W - 30, y0 + h)
    def f(t):
        im = layer(W, H); ImageDraw.Draw(im).rounded_rectangle(box, radius=24, fill=(8, 8, 9, 220))
        ch = fn('dark', W - 80, h - 30, prog=ease(t / dur), fam='pt', s=s, bg=False, title=True, src=False)
        im.alpha_composite(ch, (40, y0 + 15)); return im
    return f


def end():
    return dict(bg=('color',), lines=[], min=2.6, chrome=False, vig=False, ov=[I(lambda: ov.endcard(W, H, vertical=True), at=0.0, rise=0)])


SA = [
 dict(bg=('video', P + 'p_mall_a.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면 · 더현대 서울 아님)',
      lines=[('백화점이 팔 자리를 절반으로 줄였습니다.', '백화점이 팔 자리를 절반으로 줄였습니다.')],
      ov=[I(lambda: ov.title(W, H, '팔 자리를\n절반으로 줄인\n백화점', 'BRAND INSIGHT EP.02', y=420, size=104), at=0.0)], lead=0.4, tail=0.4),
 dict(bg=('color',), credit='출처: 현대백화점(2021.2)',
      lines=[('더현대 서울의 매장 면적은 51%. 같은 회사 다른 점포 평균은 65%였죠.', '더현대 서울의 매장 면적은 오십일 퍼센트. 같은 회사 다른 점포 평균은 육십오 퍼센트였죠.'),
             ('나머지는 실내 정원과 쉼터로 비웠습니다.', '나머지는 실내 정원과 쉼터로 비웠습니다.')],
      ov=[A(vchart(gfx02.floor_chart, y0=380, h=860, s=1.05), at=0.1)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'p_art_b.mp4', 1.0), grade=0.55, credit='영상: Pexels (자료 화면)',
      lines=[('결과는요? 33개월 만에 연매출 1조 원. 국내 백화점 최단 기록입니다.', '결과는요? 삼십삼 개월 만에 연매출 일조 원. 국내 백화점 최단 기록입니다.')],
      ov=[I(lambda: ov.stat(W, H, [('1조원', '문 연 지 33개월 · 국내 백화점 최단')], x=90, y=330, vertical=V), at=0, delay=0.6)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'p_gal_a.mp4', 1.0), grade=0.55, credit='출처: 현대백화점(한경비즈니스·더팩트 2023)',
      lines=[('이틀에 한 번꼴로 팝업을 열고, 2년 반 만에 1억 명이 다녀갔죠.', '이틀에 한 번꼴로 팝업을 열고, 이 년 반 만에 일억 명이 다녀갔죠.'),
             ('물건보다 머물 이유를 판 겁니다. 전체 분석은 브동산에서.', '물건보다 머물 이유를 판 겁니다. 전체 분석은 브동산에서.')],
      ov=[I(lambda: ov.chip(W, H, '머물 이유를 판다', '공간 브랜딩 · Spatial Branding', y=300, vertical=V), at=1)], lead=0.2, tail=0.6),
 end(),
]

SB = [
 dict(bg=('video', P + 'p_lux_a.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[('매장이 당신의 지갑을 여는 순서, 알고 계세요?', '매장이 당신의 지갑을 여는 순서, 알고 계세요?')],
      ov=[I(lambda: ov.title(W, H, '매장이\n지갑을 여는\n3단계', 'BRAND INSIGHT EP.02', y=420, size=110), at=0.0)], lead=0.4, tail=0.4),
 dict(bg=('color',), credit='Mehrabian & Russell (1974) · Donovan & Rossiter (1982)',
      lines=[('1단계 자극. 빛, 소리, 향, 높은 천장.', '일단계 자극. 빛, 소리, 향, 높은 천장.'),
             ('2단계 감정. 즐겁고, 설렙니다.', '이단계 감정. 즐겁고, 설렙니다.'),
             ('3단계 행동. 더 오래 머물고, 더 쓰고, 다시 옵니다.', '삼단계 행동. 더 오래 머물고, 더 쓰고, 다시 옵니다.')],
      ov=[I(lambda: ov.stat(W, H, [('① 자극', '빛 · 소리 · 향 · 높은 천장')], x=90, y=300, vertical=V), at=0),
          I(lambda: ov.stat(W, H, [('② 감정', '즐겁고, 설렌다')], x=90, y=620, vertical=V), at=1),
          I(lambda: ov.stat(W, H, [('③ 행동', '더 머물고 · 더 쓰고 · 다시 온다')], x=90, y=940, vertical=V), at=2)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'p_photo_a.mp4', 1.0), grade=0.55, credit='영상: Pexels (자료 화면)',
      lines=[('심리학에선 이걸 자극, 유기체, 반응. S-O-R 모형이라고 부릅니다.', '심리학에선 이걸 자극, 유기체, 반응. 에스 오 알 모형이라고 부릅니다.')],
      ov=[I(lambda: ov.chip(W, H, 'S-O-R 모형', 'Stimulus → Organism → Response', y=300, vertical=V), at=0)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'p_art_a.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면 · 견본주택 아님)',
      lines=[('견본주택도 똑같습니다. 연출을 걷어 내고, 기본형 평면과 마감재를 따로 보세요.', '견본주택도 똑같습니다. 연출을 걷어 내고, 기본형 평면과 마감재를 따로 보세요.'),
             ('저장해 두세요. 전체 분석은 브동산에서.', '저장해 두세요. 전체 분석은 브동산에서.')],
      ov=[I(lambda: ov.title(W, H, '자극 → 감정 → 행동', '공간이 지갑을 여는 순서.\n견본주택에선 연출을 걷어 내고 볼 것.', y=560, size=92, kicker='저장해 두세요'), at=0.0)], lead=0.2, tail=0.8),
 end(),
]

if __name__ == '__main__':
    which = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'tts'
    S = SA if which == 'A' else SB
    tot = vid.prepare(S, WK + '/tts/shorts', rate='+16%')
    T = vid.build_timeline(S, lead=0.3, gap=0.25, tail=0.4)
    print(f'{which}: narration {tot:.1f}s total {T:.1f}s')
    for i, s in enumerate(S): print(i, f"{s['start']:.1f}+{s['dur']:.1f}", [round(l['dur'], 1) for l in s['lines_meta']])
    tl = dict(lead=0.3, gap=0.25, tail=0.4)
    if mode == 'preview':
        pv = {int(a): [float(b)] for a, b in (x.split(':') for x in sys.argv[3:])}
        vid.render(S, W, H, WK + f'/work/pv_short{which}', LABEL, vertical=True, preview=pv, tl=tl)
    elif mode == 'render':
        vid.render(S, W, H, WK + f'/out/EP02_short{which}.mp4', LABEL, vertical=True, sfx_events=[(S[-1]['start'] - 0.6, 'shimmer', 0.3)], tl=tl)
