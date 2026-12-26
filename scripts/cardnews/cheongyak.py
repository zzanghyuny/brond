# -*- coding: utf-8 -*-
"""청약 언박싱 카드뉴스 8장 (2026.12.18 개정) — 브동산 모형 '예상프리미엄 분석방법'을 지도·비교표로 따라가는 구성.
사용: MAPBOX_TOKEN=pk.. python3 scripts/cardnews/cheongyak.py scripts/shorts/brief/<키>.json <출력폴더>
JSON: brief 공통 + 'cn' {map{center,zoom,pts[{n,name,ll,k(site|comp|poi),d}]}, cols, loc_rows, prod_rows, adj}.
1 표지(예상프리미엄 분석방법) 2 지도(단지·비교단지 위치) 3 입지·교통 비교 4 상품 비교 5 계산→예상프리미엄 6 현금 7 유의사항 8 요약."""
import os, sys, json, math, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from cardkit import *

B = json.load(open(sys.argv[1], encoding='utf8')); OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
IMG = B['img']; TOTAL = 8; LABEL = '청약 언박싱 · 예상프리미엄 분석'
SRC = B['src']; NAME = B['name']; CN = B['cn']; BR = B['bridge']


def base(page, kicker, title, credit=None):
    im, d = new(); chrome(im, d, page, TOTAL, LABEL, credit)
    d.text((M, 120), kicker, font=font('b', 30), fill=C['brass'], anchor='lt')
    y = text(d, (M, 170), title, font('xb', 62), C['ink'], maxw=W - 2 * M, lh=1.2)
    return im, d, y


def save(im, n): im.save(f'{OUT}/{n:02d}.png')


def table(d, y, head, rows, x0=M, wcols=(300, 240, 240, 236), h=88, hi_last=False):
    x = x0
    for w, t in zip(wcols, head):
        d.rectangle((x, y, x + w - 2, y + 70), fill=C['brass_tint'])
        d.text((x + w / 2, y + 35), t, font=font('xb', 30), fill=C['brass_ink'], anchor='mm'); x += w
    y += 78
    for ri, r in enumerate(rows):
        last = hi_last and ri == len(rows) - 1
        x = x0
        for ci, (w, t) in enumerate(zip(wcols, r)):
            d.rectangle((x, y, x + w - 2, y + h - 6), fill=C['brass_tint'] if last else C['soft_bg'])
            fw = 'xb' if ci == 1 else 'b'; fs = 32 if ci else 30
            while ci and fs > 20 and font(fw, fs).getlength(t) > w - 24: fs -= 1   # 칸보다 긴 글자는 줄여서 옆 칸과 겹치지 않게
            d.text((x + (24 if ci == 0 else w / 2), y + (h - 6) / 2), t, font=font(fw, fs),
                   fill=(C['ink_soft'] if ci == 0 else (C['brass'] if ci == 1 else C['ink'])), anchor='lm' if ci == 0 else 'mm'); x += w
        y += h
    return y


# ---- Mapbox 지도 (위치 카드용)
def mercator(lon, lat, z):
    s = 512 * 2 ** z
    return (lon + 180) / 360 * s, (0.5 - math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) / (2 * math.pi)) * s


MW, MH = 952, 760
mp = IMG + 'cnmap.jpg'
cx, cy = CN['map']['center']; z = CN['map']['zoom']
if not os.path.exists(mp):
    subprocess.run(['curl', '-s', '-f', '-o', mp, f"https://api.mapbox.com/styles/v1/mapbox/satellite-v9/static/{cx},{cy},{z}/{MW}x{MH}?access_token={os.environ['MAPBOX_TOKEN']}"], check=True)

# 1 표지
im, d = new()
im.paste(fit(IMG + 'sat.jpg', W, H, 0.5, 0.5), (0, 0)); band(im, 0, H, 0.72); d = ImageDraw.Draw(im)
chrome(im, d, 1, TOTAL, LABEL, '© Mapbox © Maxar')
d.text((M, 150), '예상프리미엄 분석방법', font=font('xb', 64), fill=C['brass'], anchor='lt')
d.text((M, 236), B['region'], font=font('b', 32), fill=C['brass_ink'], anchor='lt')
y = text(d, (M, 300), NAME, font('xb', 84), C['ink'], maxw=W - 2 * M, lh=1.15)
d.text((M, y + 30), '이 단지, 적정가는 얼마?', font=font('xb', 66), fill=C['ink'], anchor='lt')
yy = 760
for i, s in enumerate(['비교단지 2곳은 어디?', '위치·교통은 얼마나 다를까?', '상품은 어떻게 다를까?', '시세를 보정하면 적정가는?', '그래서 예상프리미엄은?']):
    d.rounded_rectangle((M, yy, W - M, yy + 86), radius=10, fill=C['paper'], outline=C['brass'], width=2)
    d.text((M + 28, yy + 43), f'{i + 1:02d}', font=font('xb', 30), fill=C['brass'], anchor='lm')
    d.text((M + 100, yy + 43), s, font=font('b', 38), fill=C['ink'], anchor='lm'); yy += 102
save(im, 1)

# 2 지도
im, d, y = base(2, '01 · 비교단지 고르기', '같은 동네 신축 2곳과 비교해요', '© Mapbox © Maxar · 거리는 직선 · 개략')
m = Image.open(mp).convert('RGB'); ox, oy = mercator(cx, cy, z)
md = ImageDraw.Draw(m); LABELS = []; names = []
PTS = [(q[0] - ox + MW / 2, q[1] - oy + MH / 2) for q in (mercator(p_['ll'][0], p_['ll'][1], z) for p_ in CN['map']['pts'] if p_['k'] != 'poi')]
for p_ in CN['map']['pts']:
    px, py = mercator(p_['ll'][0], p_['ll'][1], z); px = px - ox + MW / 2; py = py - oy + MH / 2
    if p_['k'] == 'poi':
        md.ellipse((px - 9, py - 9, px + 9, py + 9), fill='#EDEDED', outline='#111', width=3)
        md.text((px + 16, py), p_['name'], font=font('b', 26), fill='#FFFFFF', anchor='lm', stroke_width=4, stroke_fill='#111')
    else:
        site = p_['k'] == 'site'; r = 24 if site else 20
        md.ellipse((px - r, py - r, px + r, py + r), fill='#C8A45C' if site else '#F4F1EA', outline='#111', width=4)
        md.text((px, py), '★' if site else p_['n'], font=font('xb', 24), fill='#111', anchor='mm')
        f28 = font('xb', 28); hw = f28.getlength(p_['name']) / 2; lx = min(max(px, hw + 10), MW - hw - 10); ly = py - r - 14
        if any(abs(lx - bx) < hw + bw + 8 and abs(ly - by) < 40 for bx, by, bw in LABELS) or any(abs(lx - qx) < hw + 24 and ly - 40 < qy + 24 and ly > qy - 24 for qx, qy in PTS if (qx, qy) != (px, py)): ly = py + r + 14 + 28   # 이름표가 겹치면 점 아래로
        LABELS.append((lx, ly, hw)); names.append((lx, ly, p_['name'], f28))
for lx, ly, s_, f_ in names: md.text((lx, ly), s_, font=f_, fill='#FFFFFF', anchor='mb', stroke_width=5, stroke_fill='#111')
im.paste(m, (M, y + 24)); d = ImageDraw.Draw(im)
yy = y + 24 + MH + 30
for s in CN.get('map_notes', ['★ SITE 도안동 · 도솔초 바로 옆', 'A 트리풀시티 레이크포레 · 같은 도안동 · 1,762세대 · 2021.10', 'B 도안우미린 트리쉐이드 · 용계동 신축 · 1,754세대 · 2026.06']):
    d.text((M, yy), s, font=font('b', 31), fill=C['ink'], anchor='lt'); yy += 50
d.text((M, yy + 6), '기준: 2016년 이후 준공 · 500세대 이상 · 연식·규모·브랜드가 가까운 순 (가격으로 고르지 않음)', font=font('r', 24), fill=C['faint'], anchor='lt')
save(im, 2)

# 3 입지·교통 비교
im, d, y = base(3, '02 · 위치·교통 비교', '위치·교통은 이렇게 달라요', SRC)
yy = table(d, y + 30, ['항목'] + CN['cols'], CN['loc_rows'], wcols=(280, 270, 200, 200), hi_last=True)
for s in CN.get('loc_notes', ['세 단지 모두 개통한 지하철역은 없어요 (도시철도 2호선 트램 예정)', 'SITE는 도솔초가 바로 옆(약 0.2km), 관저중 0.85km', '입지 점수 SITE 15 · A 13 · B 14 (40점 만점)']):
    yy += 14; d.ellipse((M, yy + 14, M + 14, yy + 28), fill=C['brass']); yy = text(d, (M + 34, yy), s, font('b', 33), C['ink'], maxw=W - 2 * M - 40, lh=1.3)
save(im, 3)

# 4 상품 비교
im, d, y = base(4, '03 · 상품 비교', '상품은 이렇게 달라요', SRC)
yy = table(d, y + 30, ['항목'] + CN['cols'], CN['prod_rows'], wcols=(280, 270, 200, 200), h=80, hi_last=True)
ph1 = fit(IMG + 'overview.jpg', 470, 240, 0.5, 0.5); ph2 = fit(IMG + 'sizeup.jpg', 470, 240, 0.5, 0.5)
im.paste(ph1, (M, yy + 26)); im.paste(ph2, (M + 482, yy + 26)); d = ImageDraw.Draw(im)
d.text((M, yy + 280), CN.get('prod_caption','이미지: 공식 분양 홈페이지(단지 개요·실사용면적). 조감도·배치도·평면은 공개 전(2026.12.18 확인)'), font=font('r', 23), fill=C['faint'], anchor='lt')
save(im, 4)

# 5 계산 → 예상프리미엄
im, d, y = base(5, '04 · 시세 보정 → 적정가', '보정하면 적정가는 얼마?', SRC)
yy = y + 34
for i_, c in enumerate(BR['comps']):
    a = (None, CN['adj'][0][i_ + 1], CN['adj'][1][i_ + 1])
    d.text((M, yy), c['name'], font=font('xb', 36), fill=C['ink'], anchor='lt')
    d.text((W - M, yy), f"{c['adj']:.2f}억", font=font('xb', 46), fill=C['brass'], anchor='rt')
    d.text((M, yy + 52), f"KB {c['kb']:.2f}억 → 평점 {a[1]} · 연령 {a[2]} = ×{c['mult']:.3f}", font=font('m', 28), fill=C['ink_soft'], anchor='lt')
    wmax = W - 2 * M; d.rectangle((M, yy + 100, M + wmax, yy + 136), fill=C['soft_bg'])
    d.rectangle((M, yy + 100, M + round(wmax * c['adj'] / BR['vmax']), yy + 136), outline=C['brass'], width=3); yy += 190
d.line((M, yy, W - M, yy), fill=C['hair'], width=2); yy += 26
for lab, v, col in [(BR['fair_label'], f"{BR['fair']:.2f}억", C['brass']), (BR['price_label'], f"{BR['price']:.2f}억", C['ink'])]:
    d.text((M, yy + 12), lab, font=font('sb', 30), fill=C['ink_soft'], anchor='lt'); d.text((W - M, yy), v, font=font('xb', 60), fill=col, anchor='rt'); yy += 84
d.rectangle((M, yy + 16, W - M, yy + 236), fill=C['brass_tint'], outline=C['brass'], width=3)
d.text((M + 40, yy + 46), '예상 프리미엄', font=font('b', 34), fill=C['brass_ink'], anchor='lt')
d.text((W - M - 40, yy + 30), BR['prem'], font=font('xb', 100), fill='#F08A66' if BR['kind'] == 'minus' else C['brass'], anchor='rt')
d.text((M + 40, yy + 132), '브동산 판정은 ' + BR['judge'].strip('()') + ('예요' if BR['judge'].strip('()')[-1] in '가다나' else '이에요'), font=font('xb', 44), fill=C['ink'], anchor='lt')
d.text((M, yy + 262), '평점·연식 차이만큼 비교단지 시세를 보정한 뒤 평균', font=font('r', 25), fill=C['faint'], anchor='lt')
save(im, 5)

# 6 현금
cs = B['cash']
im, d, y = base(6, '05 · 당첨되면 현금', '현금은 언제 얼마나?', SRC)
d.text((M, y + 20), cs['price'], font=font('xb', 44), fill=C['ink'], anchor='lt')
x = M; wtot = W - 2 * M; yb = y + 130; cols = [C['brass'], '#4A4944', '#E8E4DA']
for (lab, pct), col in zip(cs['segs'], cols):
    w = round(wtot * pct / 100); d.rectangle((x, yb, x + w - 3, yb + 46), fill=col)
    d.text((x, yb - 36 if pct < 10 else yb + 60), lab, font=font('sb', 26), fill=C['brass_ink'] if pct < 10 else C['ink_soft'], anchor='lt'); x += w
yy = yb + 130
for c in cs['cards']:
    d.rectangle((M, yy, W - M, yy + 190), fill=C['soft_bg']); d.rectangle((M, yy, M + 8, yy + 190), fill=C['brass'])
    d.text((M + 36, yy + 26), c['k'], font=font('xb', 40), fill=C['ink'], anchor='lt'); d.text((M + 36, yy + 82), c['d'], font=font('m', 28), fill=C['faint'], anchor='lt')
    val = f"{c['v']:,}{c['unit']}" if 'v' in c else c['vtxt']
    d.text((W - M - 30, yy + 40), val, font=font('xb', 56), fill=C['brass'], anchor='rt')
    if 'strike' in c: d.text((W - M - 30, yy + 14), c['strike'], font=font('m', 26), fill=C['faint'], anchor='rt')
    text(d, (M + 36, yy + 130), c['sub'], font('m', 26), C['ink_soft'], maxw=W - 2 * M - 70, lh=1.3); yy += 212
d.text((M, yy + 10), cs['note'], font=font('sb', 28), fill=C['brass_ink'], anchor='lt'); d.text((M, yy + 54), cs['foot'], font=font('r', 24), fill=C['faint'], anchor='lt')
save(im, 6)

# 7 유의사항
T = B['trap']
im, d, y = base(7, '06 · 모집공고 속 유의사항', '공고문에서 눈여겨볼 것', CN.get('trap_src','출처: 입주자모집공고(2026.12.17)'))
q = T['quotes'][0]
d.rectangle((M, y + 30, W - M, y + 230), fill=C['soft_bg']); d.rectangle((M, y + 30, M + 8, y + 230), fill=C['brass'])
text(d, (M + 40, y + 60), '“' + q['q'] + '”', font('b', 32), C['ink'], maxw=W - 2 * M - 80, lh=1.45)
d.text((M, y + 256), '→ ' + q['r'], font=font('xb', 40), fill=C['brass'], anchor='lt')
yy = y + 350
for s in T['shots']:
    d.rectangle((M, yy, W - M, yy + 170), fill=C['soft_bg'])
    d.text((M + 28, yy + 26), s['chip'], font=font('xb', 28), fill=C['brass'], anchor='lt')
    text(d, (M + 28, yy + 70), s['cap'], font('b', 33), C['ink'], maxw=W - 2 * M - 56, lh=1.3)
    d.text((M + 28, yy + 128), s['sub'], font=font('m', 25), fill=C['ink_soft'], anchor='lt'); yy += 190
save(im, 7)

# 8 요약
E_ = B['end']
im, d, y = base(8, '요약', '5줄 요약', SRC)
yy = y + 40
for num, k, v in E_['rows']:
    d.rectangle((M, yy, W - M, yy + 120), fill=C['soft_bg'])
    d.text((M + 28, yy + 60), num, font=font('xb', 32), fill=C['brass'], anchor='lm'); d.text((M + 110, yy + 36), k, font=font('xb', 36), fill=C['ink'], anchor='lm')
    d.text((M + 110, yy + 84), v, font=font('m', 27), fill=C['ink_soft'], anchor='lm'); yy += 136
d.text((M, yy + 20), '청약 일정  ' + E_['sched'], font=font('b', 34), fill=C['brass_ink'], anchor='lt')
if not B.get('no_link'):  # 사이트 잠금 모드(2026.12.18~): 사이트 링크 문구 없음
    d.text((M, yy + 80), '당첨되면 필요한 돈 → 브동산 계산기', font=font('xb', 38), fill=C['ink'], anchor='lt')
    d.text((M, yy + 134), 'brandongsan.com/calc/cash-plan.html', font=font('m', 28), fill=C['ink_soft'], anchor='lt')
d.text((M, yy + 184), '투자 권유 아님', font=font('r', 24), fill=C['faint'], anchor='lt')
save(im, 8)
print('ok', OUT)
