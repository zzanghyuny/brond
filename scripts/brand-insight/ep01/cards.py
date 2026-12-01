# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.01 카드뉴스 8장 — '비싼 물건에 끌리는 인간의 심리'. cardkit(1080×1350, dark) 사용."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from paths import WORK as WK, SCRIPTS

import sys
sys.path.insert(0, os.path.join(SCRIPTS, 'cardnews'))
import cardkit as K, gfx
from PIL import Image, ImageDraw, ImageEnhance
W, H, M, C = K.W, K.H, K.M, K.C
SRC = WK + '/src/commons/'; OUT = WK + '/cards/'
LABEL = 'BRAND INSIGHT EP.01'; N = 8
f = K.font

def photo_top(im, path, h, cx=0.5, cy=0.5, dim=0.85):
    p = K.fit(path, W, h, cx, cy); p = ImageEnhance.Brightness(p).enhance(dim); im.paste(p, (0, 0))
    g = Image.new('L', (1, 260)); [g.putpixel((0, i), int(255 * (i / 259) ** 1.4)) for i in range(260)]
    g = g.resize((W, 260)); blk = Image.new('RGB', (W, 260), C['paper']); im.paste(blk, (0, h - 260), g)
    t = Image.new('L', (1, 150)); [t.putpixel((0, i), int(200 * (1 - i / 149) ** 1.5)) for i in range(150)]
    im.paste(Image.new('RGB', (W, 150), C['paper']), (0, 0), t.resize((W, 150)))

def kicker(d, y, s):
    d.text((M, y), s, font=f('b', 30), fill=C['brass'], anchor='lm')

def save(im, i): im.save(f'{OUT}{i:02d}.png')

# 1 표지
im, d = K.new(); p = K.fit(SRC + 'birkin_croc.jpg', W, H, 0.5, 0.45); p = ImageEnhance.Brightness(p).enhance(0.55); im.paste(p)
K.band(im, 760, 1260, 0.82)
t = Image.new('L', (1, 150)); [t.putpixel((0, i), int(200 * (1 - i / 149) ** 1.5)) for i in range(150)]
im.paste(Image.new('RGB', (W, 150), C['paper']), (0, 0), t.resize((W, 150))); d = ImageDraw.Draw(im)
d.text((M, 820), 'BRAND INSIGHT · 브랜드의 비밀', font=f('sb', 30), fill=C['brass'], anchor='lm')
K.text(d, (M, 880), '비싼 물건에\n끌리는 인간의 심리', f('xb', 92), C['ink'], lh=1.18)
d.text((M, 1130), '왜 비싸야 더 잘 팔릴까? — 에르메스·샤넬·롤렉스·버버리', font=f('m', 32), fill=C['ink_soft'], anchor='lm')
d.text((M, 1185), '넘겨 보세요 →', font=f('b', 30), fill=C['brass_ink'], anchor='lm')
K.chrome(im, d, 1, N, LABEL, '사진: Ohconfucius, Wikimedia Commons (CC BY 3.0)'); save(im, 1)

# 2 핵심 질문·현상
im, d = K.new(); photo_top(im, SRC + 'chanel_cambon09.jpg', 620, 0.6, 0.5, 0.8); d = ImageDraw.Draw(im)
kicker(d, 660, '값이 오르면 덜 팔린다?')
d.text((M, 740), '샤넬 클래식 맥시 핸드백 (국내가)', font=f('m', 34), fill=C['ink_soft'], anchor='lm')
d.text((M, 830), '1,892만원', font=f('b', 64), fill=C['faint'], anchor='lm'); w = d.textlength('1,892만원', font=f('b', 64))
d.text((M + w + 30, 830), '→', font=f('b', 64), fill=C['faint'], anchor='lm')
d.text((M + w + 110, 830), '2,033만원', font=f('xb', 76), fill=C['brass'], anchor='lm')
d.text((M, 905), '2026년 1월 13일 인상, 약 +7.5% · 같은 달 롤렉스·에르메스도 인상', font=f('r', 28), fill=C['faint'], anchor='lm')
K.hline(d, 960)
K.text(d, (M, 1000), '교과서대로면 덜 팔려야 한다.\n그런데 어떤 브랜드는 비쌀수록\n더 갖고 싶어진다. 왜일까?', f('b', 50), C['ink'], lh=1.4)
K.chrome(im, d, 2, N, LABEL, '출처: SBS Biz·경향신문(2026.1.13) · 사진: ashton (CC BY 2.0)'); save(im, 2)

# 3 사례 A 에르메스
im, d = K.new(); photo_top(im, SRC + 'birkin_pd.jpg', 600, 0.45, 0.5, 0.85); d = ImageDraw.Draw(im)
kicker(d, 640, 'CASE A · 에르메스')
K.text(d, (M, 690), '살 수는 있어도\n쉽게는 못 산다', f('xb', 64), C['ink'], lh=1.2)
y = 930
for big, small in [('17시간+', '버킨 하나에 드는 장인의 시간 · 한 명이 처음부터 끝까지'), ('41%', '2025년 영업이익률 · 매출 160억 유로')]:
    d.text((M, y), big, font=f('xb', 66), fill=C['brass'], anchor='lm')
    d.text((M + 310, y), small, font=f('m', 28), fill=C['ink_soft'], anchor='lm'); y += 100
K.hline(d, y - 20)
K.text(d, (M, y + 20), '“희소성은 우리의 목표가 아니다”\n— 기욤 드 세느, 에르메스 부사장', f('sb', 34), C['ink'], lh=1.5)
K.chrome(im, d, 3, N, LABEL, '출처: 에르메스 실적·소송 서면, The National · 사진: Theorb (PD)'); save(im, 3)

# 4 사례 B 롤렉스
im, d = K.new(); photo_top(im, SRC + 'rolex_store_hel.jpg', 600, 0.5, 0.5, 0.85); d = ImageDraw.Draw(im)
kicker(d, 640, 'CASE B · 롤렉스')
K.text(d, (M, 690), '덜 만들고\n더 번다', f('xb', 64), C['ink'], lh=1.2)
y = 930
for big, small in [('2년 연속', '생산량 감소 · 약 110만~115만 개 (2025)'), ('110억+', '스위스프랑 도매 매출 · 점유율 약 3분의 1')]:
    d.text((M, y), big, font=f('xb', 62), fill=C['brass'], anchor='lm')
    d.text((M + 330, y), small, font=f('m', 28), fill=C['ink_soft'], anchor='lm'); y += 100
K.hline(d, y - 20)
K.text(d, (M, y + 20), '롤렉스는 실적을 공개하지 않는다.\n위 숫자는 모건스탠리·LuxeConsult 추정치다.', f('m', 32), C['faint'], lh=1.5)
K.chrome(im, d, 4, N, LABEL, '사진: Arto Alanenpää (CC BY-SA 4.0)'); save(im, 4)

# 5 핵심 이론 — 세 가지 실험
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '핵심 이론')
K.text(d, (M, 190), '비싼 것에 끌리는 이유,\n실험이 보여 줬다', f('xb', 60), C['ink'], lh=1.2)
y = 380
for k, nm in [('cookie', '희소성 효과'), ('wine', '가격이 경험을 바꾼다'), ('logo', '지위 신호')]:
    e = gfx.EXP[k]
    pan = gfx.exp_panel(k, 'dark', 440, 520, 'pt', 1.0, bg=False).crop((0, 170, 440, 450)).resize((330, 210))
    im.paste(pan, (M - 30, y - 10), pan)
    d.text((M + 330, y + 10), f"{e['year']} · {nm}", font=f('b', 28), fill=C['brass'], anchor='lt')
    K.text(d, (M + 330, y + 56), e['res'].replace('\n', ' '), f('sb', 33), C['ink'], maxw=W - M - (M + 330), lh=1.35)
    y += 250
K.hline(d, 1130)
K.text(d, (M, 1160), '베블런 효과: 값이 높다는 사실 자체가 수요가 되는 경우 (Veblen 1899 · Leibenstein 1950)', f('m', 27), C['ink_soft'], maxw=W - 2 * M, lh=1.4)
K.chrome(im, d, 5, N, LABEL, 'Worchel 외 1975 · Plassmann 외 2008 · Han 외 2010'); save(im, 5)

# 6 데이터 — 에르메스
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '데이터')
K.text(d, (M, 190), '많이 팔면서\n남는 몫도 커졌다', f('xb', 60), C['ink'], lh=1.2)
ch = gfx.hermes_chart('dark', 1080, 760, fam='pt', title=False, scale=0.82, src=False)
im.paste(ch, (0, 390))
K.text(d, (M, 1160), '에르메스 연 매출(십억 유로)과 경상영업이익률. 2019년 34% → 2025년 41%', f('m', 28), C['ink_soft'], maxw=W - 2 * M, lh=1.4)
K.chrome(im, d, 6, N, LABEL, '출처: 에르메스 연간 실적 발표'); save(im, 6)

# 7 실무 인사이트 — 버버리
im, d = K.new(); photo_top(im, SRC + 'burberry_chi.jpg', 520, 0.5, 0.55, 0.8); d = ImageDraw.Draw(im)
kicker(d, 560, '실무 인사이트 · 버버리의 교훈')
K.text(d, (M, 605), '더 비싸지려다\n분기 매출 −22%', f('xb', 60), C['ink'], lh=1.2)
d.text((M, 785), '2024년 7월 CEO 교체 · 이유가 쌓이기 전에 가격표가 먼저 움직였다', font=f('m', 27), fill=C['faint'], anchor='lm')
K.hline(d, 830)
d.text((M, 880), '값을 올리기 전에 물을 세 가지', font=f('b', 34), fill=C['brass'], anchor='lm')
y = 945
for i, q in enumerate(['고객이 이 가격의 이유를 한 문장으로 말할 수 있나', '공급을 우리가 통제하나, 수요를 쫓기 바쁜가', '값을 올리면 떠날 고객을 감당할 수 있나'], 1):
    d.text((M, y), f'{i}', font=f('xb', 40), fill=C['brass'], anchor='lm')
    d.text((M + 50, y), q, font=f('sb', 34), fill=C['ink'], anchor='lm'); y += 70
K.chrome(im, d, 7, N, LABEL, '출처: Irish Times 2024.7.15 · 사진: Lacrossewi (CC BY-SA 4.0)'); save(im, 7)

# 8 결론
im, d = K.new(); d = ImageDraw.Draw(im)
d.text((W / 2, 300), '결론', font=f('b', 34), fill=C['brass'], anchor='mm')
K.text(d, (W / 2, 380), '비싸서 팔리는 게 아니다.\n팔릴 이유가 있어서\n비싸도 팔린다.', f('xb', 70), C['ink'], lh=1.32, anchor='ma')
K.hline(d, 720, 300, W - 300, C['hair'])
K.text(d, (W / 2, 770), '아파트도 마찬가지. 분양가가 높다고\n하이엔드가 되지는 않는다.', f('m', 36), C['ink_soft'], lh=1.5, anchor='ma')
d.rounded_rectangle((M, 960, W - M, 1110), radius=18, outline=C['brass'], width=3)
d.text((W / 2, 1010), '사례·이론·데이터 전체 분석은', font=f('m', 32), fill=C['ink_soft'], anchor='mm')
d.text((W / 2, 1062), '브동산 웹사이트 · BRAND INSIGHT EP.01', font=f('xb', 38), fill=C['ink'], anchor='mm')
d.text((W / 2, 1170), '투자·구매 권유가 아닙니다', font=f('r', 24), fill=C['faint'], anchor='mm')
K.chrome(im, d, 8, N, LABEL); save(im, 8)
print('ok')
