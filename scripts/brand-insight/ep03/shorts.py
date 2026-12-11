# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.03 숏폼 A·B (9:16). 속도: docs/shorts-speed-2026-12.md (vid.SHORTS_RATE · fast_shorts · SHORTS_TL)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK
from PIL import ImageDraw
import vid, ov, gfx03
from vid import layer, ease

W, H = 1080, 1920
C = WK + '/src/commons/'; P = WK + '/src/pexels/'
I = lambda fn, **k: dict(k='img', fn=fn, **k)
A = lambda fn, **k: dict(k='anim', fn=fn, **k)
V = True
LABEL = 'BRAND INSIGHT  EP.03'


def vchart(fn, y0=430, h=900, dur=3.0, s=0.82):
    box = (30, y0, W - 30, y0 + h)
    def f(t):
        im = layer(W, H); ImageDraw.Draw(im).rounded_rectangle(box, radius=24, fill=(8, 8, 9, 220))
        ch = fn('dark', W - 80, h - 30, prog=ease(t / dur), fam='pt', s=s, bg=False, title=True, src=False)
        im.alpha_composite(ch, (40, y0 + 15)); return im
    return f


def end():
    return dict(bg=('color',), lines=[], min=2.6, chrome=False, vig=False, ov=[I(lambda: ov.endcard(W, H, vertical=True), at=0.0, rise=0)])


# A: 대중적 호기심 — 비쌀수록 로고가 커지다가 꼭대기에서 꺾인다
SA = [
 dict(bg=('video', P + 'p_sun_a.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[('비싼 선글라스일수록 로고가 클까요?', '비싼 선글라스일수록 로고가 클까요?'),
             ('2010년 미국 연구진이 가격대별로 세어 봤습니다.', '이천십 년 미국 연구진이 가격대별로 세어 봤습니다.')],
      ov=[I(lambda: ov.title(W, H, '비쌀수록\n로고가 클까?', 'BRAND INSIGHT EP.03', y=420, size=118), at=0.0)], lead=0.4, tail=0.4),
 dict(bg=('color',), credit='출처: Berger & Ward(2010) Journal of Consumer Research 37(4)',
      lines=[('50달러 미만 선글라스는 로고가 보이는 게 21%.', '오십 달러 미만 선글라스는 로고가 보이는 게 이십일 퍼센트.'),
             ('100에서 300달러대는 84%로 뜁니다.', '백에서 삼백 달러대는 팔십사 퍼센트로 뜁니다.'),
             ('그런데 500달러가 넘으면? 30%로 다시 떨어집니다.', '그런데 오백 달러가 넘으면? 삼십 퍼센트로 다시 떨어집니다.')],
      ov=[A(vchart(gfx03.sunglasses, y0=360, h=900, s=0.95, dur=4.0), at=0.1)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'p_knit_b.mp4', 1.0), grade=0.55, credit='영상: Pexels (자료 화면)',
      lines=[('꼭대기 브랜드는 로고 대신 직조, 소재, 색으로 말합니다.', '꼭대기 브랜드는 로고 대신 직조, 소재, 색으로 말합니다.'),
             ('남들은 몰라봐도, 아는 사람은 알아보는 신호죠.', '남들은 몰라봐도, 아는 사람은 알아보는 신호죠.'),
             ('연구진은 이렇게 물었습니다. 남들이 싼 물건으로 착각해도, 왜 살까?', '연구진은 이렇게 물었습니다. 남들이 싼 물건으로 착각해도, 왜 살까?')],
      ov=[I(lambda: ov.chip(W, H, '아는 사람만 읽는 신호', 'Subtle Signals · Berger & Ward 2010', y=330, vertical=V), at=0)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'p_tailor_b.mp4', 1.0), grade=0.55, credit='영상: Pexels (자료 화면)',
      lines=[('그 분야를 잘 아는 사람일수록, 주류와 구별되려고 조용한 신호를 골랐습니다.', '그 분야를 잘 아는 사람일수록, 주류와 구별되려고 조용한 신호를 골랐습니다.'),
             ('신호를 끈 게 아니라, 받는 사람을 바꾼 겁니다.', '신호를 끈 게 아니라, 받는 사람을 바꾼 겁니다.'),
             ('전체 분석은 브동산에서.', '전체 분석은 브동산에서.')],
      ov=[I(lambda: ov.title(W, H, '신호를 끈 게 아니라\n받는 사람을 바꿨다', None, y=560, size=86), at=0)], lead=0.2, tail=0.6),
 end(),
]

# B: 이론 하나를 사례로 — 로고 없이 알아보게 만드는 세 가지 (저장용)
SB = [
 dict(bg=('video', P + 'p_shop_a.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[('로고 없이 알아보게 만드는 방법, 세 가지만 기억하세요.', '로고 없이 알아보게 만드는 방법, 세 가지만 기억하세요.')],
      ov=[I(lambda: ov.title(W, H, '로고 없이\n알아보게 하는\n3가지', 'BRAND INSIGHT EP.03', y=400, size=110), at=0.0)], lead=0.4, tail=0.4),
 dict(bg=('video', P + 'p_knit_a.mp4', 1.0), grade=0.6, credit='영상: Pexels (자료 화면 · 해당 브랜드 아님)',
      lines=[('하나, 다른 표지. 보테가 베네타는 가죽을 엮은 무늬가 곧 이름입니다.', '하나, 다른 표지. 보테가 베네타는 가죽을 엮은 무늬가 곧 이름입니다.')],
      ov=[I(lambda: ov.stat(W, H, [('① 다른 표지', '보테가 베네타 · 엮은 가죽 무늬')], x=90, y=320, vertical=V), at=0)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'p_wool_a.mp4', 1.0), grade=0.6, credit='영상: Pexels (자료 화면) · 출처: AP·Reuters 2013.7.8',
      lines=[('둘, 소재. 로로피아나는 비쿠냐와 캐시미어로 말합니다.', '둘, 소재. 로로피아나는 비쿠냐와 캐시미어로 말합니다.'),
             ('LVMH는 2013년 이 회사 지분 80%를 20억 유로에 샀죠.', '엘브이엠에이치는 이천십삼 년 이 회사 지분 팔십 퍼센트를 이십억 유로에 샀죠.')],
      ov=[I(lambda: ov.stat(W, H, [('② 소재', '로로피아나 · 지분 80% 20억 유로(2013)')], x=90, y=320, vertical=V), at=0)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'p_tailor_c.mp4', 1.0), grade=0.6, credit='영상: Pexels (자료 화면) · 출처: Reuters 2013.7.8',
      lines=[('셋, 유통. 인수 당시 로로피아나 매출의 85%는 직영 매장에서 나왔습니다.', '셋, 유통. 인수 당시 로로피아나 매출의 팔십오 퍼센트는 직영 매장에서 나왔습니다.')],
      ov=[I(lambda: ov.stat(W, H, [('③ 유통', '직영점·숍인숍 매출 85%(2013)')], x=90, y=320, vertical=V), at=0)], lead=0.2, tail=0.3),
 dict(bg=('video', P + 'p_sweater_a.mp4', 1.0), grade=0.55, credit='영상: Pexels (자료 화면)',
      lines=[('세 가지가 없으면, 로고를 뺀 물건은 그냥 싼 물건으로 보입니다.', '세 가지가 없으면, 로고를 뺀 물건은 그냥 싼 물건으로 보입니다.'),
             ('로고를 줄이기 전에, 이 세 가지부터 갖췄는지 보세요.', '로고를 줄이기 전에, 이 세 가지부터 갖췄는지 보세요.'),
             ('저장해 두세요. 전체 분석은 브동산에서.', '저장해 두세요. 전체 분석은 브동산에서.')],
      ov=[I(lambda: ov.title(W, H, '표지 · 소재 · 유통', '로고를 뺀 자리를 채우는 세 가지.\n없으면 싼 물건으로 보인다.', y=560, size=92, kicker='저장해 두세요'), at=0.0)], lead=0.2, tail=0.8),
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
        vid.render(S, W, H, WK + f'/out/EP03_short{which}.mp4', LABEL, vertical=True, sfx_events=[(S[-1]['start'] - 0.6, 'shimmer', 0.3)], tl=tl)
