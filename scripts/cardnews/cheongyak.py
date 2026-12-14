# -*- coding: utf-8 -*-
"""청약 언박싱 카드뉴스 8장 — 1분 총정리 쇼츠(brief/<키>.json)와 같은 데이터·순서 (docs/cardnews-plan.md ①).
사용: python3 scripts/cardnews/cheongyak.py scripts/shorts/brief/<키>.json <출력폴더>
이미지는 brief JSON의 img 폴더(위성·공식 이미지)를 그대로 쓴다. 표지에 Google Earth 금지.
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from cardkit import *

B = json.load(open(sys.argv[1], encoding='utf8')); OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
IMG = B['img']; TOTAL = 8; LABEL = '청약 언박싱 · 1분 총정리'
SRC = B['src']; NAME = B['name']


def base(page, kicker, title, credit=None):
    im, d = new()
    chrome(im, d, page, TOTAL, LABEL, credit)
    d.text((M, 120), kicker, font=font('b', 30), fill=C['brass'], anchor='lt')
    y = text(d, (M, 170), title, font('xb', 62), C['ink'], maxw=W - 2 * M, lh=1.2)
    return im, d, y


def save(im, n): im.save(f'{OUT}/{n:02d}.png')


# 1 표지
im, d = new()
im.paste(fit(IMG + B['thumb']['photo'], W, H, 0.5, 0.5), (0, 0)); band(im, 0, H, 0.55); d = ImageDraw.Draw(im)
chrome(im, d, 1, TOTAL, LABEL, None)
d.text((M, 150), B['region'], font=font('b', 32), fill=C['brass_ink'], anchor='lt')
y = text(d, (M, 200), NAME, font('xb', 84), C['ink'], maxw=W - 2 * M, lh=1.15)
d.text((M, y + 40), '이 단지, 적정가는 얼마?', font=font('xb', 72), fill=C['brass'], anchor='lt')
d.text((M, y + 150), '청약 전 이것만 보세요 — 1분 총정리', font=font('m', 34), fill=C['ink_soft'], anchor='lt')
yy = 760
for i, s in enumerate(B['checklist']):
    d.rounded_rectangle((M, yy, W - M, yy + 86), radius=10, fill=C['paper'], outline=C['brass'], width=2)
    d.text((M + 28, yy + 43), f'{i + 1:02d}', font=font('xb', 30), fill=C['brass'], anchor='lm')
    d.text((M + 100, yy + 43), s, font=font('b', 38), fill=C['ink'], anchor='lm'); yy += 102
save(im, 1)

# 2 현금
cs = B['cash']
im, d, y = base(2, '01 · 현금', '당첨되면 현금 얼마?', SRC)
d.text((M, y + 20), cs['price'], font=font('xb', 44), fill=C['ink'], anchor='lt')
x = M; wtot = W - 2 * M; yb = y + 90
cols = [C['brass'], '#4A4944', '#E8E4DA']
for (lab, pct), col in zip(cs['segs'], cols):
    w = round(wtot * pct / 100); d.rectangle((x, yb, x + w - 3, yb + 46), fill=col)
    d.text((x, yb - 36 if pct < 10 else yb + 60), lab, font=font('sb', 26), fill=C['brass_ink'] if pct < 10 else C['ink_soft'], anchor='lt'); x += w
yy = yb + 130
for c in cs['cards']:
    d.rectangle((M, yy, W - M, yy + 190), fill=C['soft_bg']); d.rectangle((M, yy, M + 8, yy + 190), fill=C['brass'])
    d.text((M + 36, yy + 26), c['k'], font=font('xb', 40), fill=C['ink'], anchor='lt')
    d.text((M + 36, yy + 82), c['d'], font=font('m', 28), fill=C['faint'], anchor='lt')
    val = f"{c['v']:,}{c['unit']}" if 'v' in c else c['vtxt']
    d.text((W - M - 30, yy + 40), val, font=font('xb', 64), fill=C['brass'], anchor='rt')
    if 'strike' in c: d.text((W - M - 30, yy + 14), c['strike'], font=font('m', 28), fill=C['faint'], anchor='rt')
    text(d, (M + 36, yy + 130), c['sub'], font('m', 26), C['ink_soft'], maxw=W - 2 * M - 70, lh=1.3); yy += 212
d.text((M, yy + 10), cs['note'], font=font('sb', 30), fill=C['brass_ink'], anchor='lt')
d.text((M, yy + 56), cs['foot'], font=font('r', 24), fill=C['faint'], anchor='lt')
save(im, 2)

# 3 예상프리미엄
br = B['bridge']
im, d, y = base(3, '02 · 예상프리미엄', '예상프리미엄 얼마?', SRC)
yy = y + 40
for c in br['comps']:
    d.text((M, yy), c['name'], font=font('xb', 38), fill=C['ink'], anchor='lt')
    d.text((M, yy + 52), c['meta'], font=font('m', 24), fill=C['faint'], anchor='lt')
    wmax = W - 2 * M; d.rectangle((M, yy + 92, M + wmax, yy + 132), fill=C['soft_bg'])
    d.rectangle((M, yy + 92, M + round(wmax * c['kb'] / br['vmax']), yy + 132), fill='#6A6862')
    d.rectangle((M, yy + 92, M + round(wmax * c['adj'] / br['vmax']), yy + 132), outline=C['brass'], width=3)
    d.text((W - M, yy + 4), f"{c['adj']:.2f}억", font=font('xb', 46), fill=C['brass'], anchor='rt')
    d.text((W - M, yy + 140), f"KB {c['kb']:.2f}억 → 보정 ×{c['mult']:.3f}", font=font('m', 26), fill=C['ink_soft'], anchor='rt')
    yy += 210
d.line((M, yy, W - M, yy), fill=C['hair'], width=2); yy += 30
for lab, v, col in [(br['fair_label'], f"{br['fair']:.2f}억", C['brass']), (br['price_label'], f"{br['price']:.2f}억", C['ink'])]:
    d.text((M, yy + 12), lab, font=font('sb', 30), fill=C['ink_soft'], anchor='lt')
    d.text((W - M, yy), v, font=font('xb', 60), fill=col, anchor='rt'); yy += 84
d.rectangle((M, yy + 20, W - M, yy + 230), fill=C['brass_tint'], outline=C['brass'], width=3)
d.text((M + 40, yy + 52), '예상 프리미엄', font=font('b', 34), fill=C['brass_ink'], anchor='lt')
d.text((W - M - 40, yy + 38), br['prem'], font=font('xb', 100), fill='#F08A66' if br['kind'] == 'minus' else C['brass'], anchor='rt')
d.text((M + 40, yy + 130), '브동산 판정은 ' + br['judge'].strip('()') + '다', font=font('xb', 44), fill=C['ink'], anchor='lt')
save(im, 3)

# 4 입지
im, d, y = base(4, '03 · 입지', '어떤 동네인가?', '© Mapbox © Maxar · 거리는 직선')
ph = fit(IMG + 'dist.jpg', W - 2 * M, 720, 0.5, 0.5); im.paste(ph, (M, y + 30)); d = ImageDraw.Draw(im)
yy = y + 780
for s in ['KTX울산역 직선 0.4km', '비교단지 동문디이스트 약 0.9km (같은 삼남읍)', '울주군 삼남읍 신화리 · 436세대 전부 분양']:
    d.ellipse((M, yy + 14, M + 14, yy + 28), fill=C['brass']); d.text((M + 34, yy), s, font=font('b', 38), fill=C['ink'], anchor='lt'); yy += 62
save(im, 4)

# 5 단지·평면
pr = B['prod']
im, d, y = base(5, '04 · 단지·평면', '단지·평면은 어떤가?', '이미지: 공식 조감도(CG, 실제와 다를 수 있음)')
im.paste(fit(IMG + 'cover.jpg', W - 2 * M, 520, 0.5, 0.5), (M, y + 30)); d = ImageDraw.Draw(im)
yy = y + 590
d.text((M, yy), '35~40층 3개 동 436세대', font=font('xb', 50), fill=C['ink'], anchor='lt'); yy += 80
d.text((M, yy), '84A 148 · 84B 74 · 84C 148 · 84D 66세대', font=font('b', 34), fill=C['brass_ink'], anchor='lt'); yy += 70
for s in ['세대당 주차 약 1.3대 · 입주 2030.04', '배치도·평면도·커뮤니티는 공식 홈페이지 미공개 (2026.12.15 확인)']:
    d.text((M, yy), s, font=font('m', 32), fill=C['ink_soft'], anchor='lt'); yy += 52
save(im, 5)

# 6·7 유의사항
Q = B['trap']['quotes']
for n, qq in zip((6, 7), Q):
    im, d, y = base(n, '05 · 모집공고 속 유의사항', f"유의사항 {n - 5}", '출처: 입주자모집공고(2026.12.11)')
    d.rectangle((M, y + 40, W - M, y + 640), fill=C['soft_bg']); d.rectangle((M, y + 40, M + 8, y + 640), fill=C['brass'])
    yq = text(d, (M + 40, y + 76), '“' + qq['q'] + '”', font('b', 38), C['ink'], maxw=W - 2 * M - 80, lh=1.5)
    d.text((M + 40, y + 580), '— 입주자모집공고', font=font('r', 24), fill=C['faint'], anchor='lt')
    d.text((M, y + 700), '→ ' + qq['r'], font=font('xb', 44), fill=C['brass'], anchor='lt')
    if n == 7:
        for i, it in enumerate(B['trap']['site']['items']):
            d.text((M, y + 800 + i * 110), '· ' + it['k'], font=font('b', 36), fill=C['ink'], anchor='lt')
            d.text((M + 28, y + 846 + i * 110), it['v'], font=font('m', 28), fill=C['ink_soft'], anchor='lt')
    save(im, n)

# 8 요약
E_ = B['end']
im, d, y = base(8, '요약', '5줄 요약', SRC)
yy = y + 40
for num, k, v in E_['rows']:
    d.rectangle((M, yy, W - M, yy + 120), fill=C['soft_bg'])
    d.text((M + 28, yy + 60), num, font=font('xb', 32), fill=C['brass'], anchor='lm')
    d.text((M + 110, yy + 36), k, font=font('xb', 36), fill=C['ink'], anchor='lm')
    d.text((M + 110, yy + 84), v, font=font('m', 28), fill=C['ink_soft'], anchor='lm'); yy += 136
d.text((M, yy + 20), '청약 일정  ' + E_['sched'], font=font('b', 34), fill=C['brass_ink'], anchor='lt')
d.text((M, yy + 80), '당첨되면 필요한 돈 → 브동산 계산기', font=font('xb', 38), fill=C['ink'], anchor='lt')
d.text((M, yy + 134), 'brandongsan.com/calc/cash-plan.html', font=font('m', 28), fill=C['ink_soft'], anchor='lt')
d.text((M, yy + 184), '투자 권유 아님', font=font('r', 24), fill=C['faint'], anchor='lt')
save(im, 8)
print('ok', OUT)
