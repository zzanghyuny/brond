# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.04 그래픽 — 흑백 + 황동. 모든 막대는 0 기준 단일 축. 수치: Interbrand BGB 2026, Apple·NIKE FY2026 Form 10-K."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from PIL import Image, ImageDraw
from gfx import F, ease
TH = {
 'light': dict(bg='#FFFFFF', ink='#111111', soft='#555555', faint='#8A8A8A', hair='#E3E3E3', bar='#5E5E5E', accent='#C8A45C', accent_ink='#8C6E2E', fill='#F6F3EC'),
 'dark': dict(bg='#080809', ink='#F4F1EA', soft='#B9B5AC', faint='#96948E', hair='#2A2A2D', bar='#6E6B64', accent='#C8A45C', accent_ink='#D9BC7E', fill='#141416'),
}
def _c(theme, W, H, bg):
    T = TH[theme]; im = Image.new('RGBA', (W, H), T['bg'] if bg else (0, 0, 0, 0)); return T, im, ImageDraw.Draw(im)

def _head(d, T, s, fam, t, sub):
    L = int(70 * s)
    d.text((L, int(50 * s)), t, font=F('xb', int(46 * s), fam), fill=T['ink'])
    d.text((L, int(118 * s)), sub, font=F('r', int(28 * s), fam), fill=T['soft'])

def hbars(theme, W, H, prog, fam, s, bg, title, src, t, sub, rows, vmax, note, fmt, srctxt, hi=0):
    """rows=[(라벨, 값, 우측문구)] 가로 막대(0 기준). hi=강조 행."""
    T, im, d = _c(theme, W, H, bg); L = int(70 * s)
    if title: _head(d, T, s, fam, t, sub)
    top = int(230 * s if title else 40 * s); lw = int(250 * s); bh = int(86 * s); gap = int(40 * s)
    x0 = L + lw; x1 = W - L - int(190 * s)
    for i, (lab, v, r) in enumerate(rows):
        y = top + i * (bh + gap); p = ease(prog * len(rows) - i * 0.6) if prog < 1 else 1.0
        d.text((L, y + bh / 2), lab, font=F('xb', int(40 * s), fam), fill=T['ink'], anchor='lm')
        w = (x1 - x0) * (v / vmax) * max(p, 0)
        d.rounded_rectangle((x0, y, x0 + max(w, 6), y + bh), radius=int(10 * s), fill=T['accent'] if i == hi else T['bar'])
        if p > 0.5: d.text((x0 + w + int(18 * s), y + bh / 2), fmt(v), font=F('xb', int(40 * s), fam), fill=T['accent_ink'] if i == hi else T['ink'], anchor='lm')
    y = top + len(rows) * (bh + gap)
    for k, ln in enumerate(note.split('\n')): d.text((L, y + k * int(40 * s)), ln, font=F('r', int(27 * s), fam), fill=T['soft'])
    if src: d.text((L, H - int(56 * s)), srctxt, font=F('r', int(22 * s), fam), fill=T['faint'])
    return im

def interbrand(theme='light', W=1400, H=860, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    """같은 해, 엇갈린 브랜드 가치 — 전년 대비 평가액 변화(%). 막대는 0 기준 두 방향."""
    T, im, d = _c(theme, W, H, bg); L = int(70 * s)
    if title: _head(d, T, s, fam, '같은 해, 엇갈린 브랜드 가치', 'Interbrand 2026 · 전년 대비 평가액 변화(매출 변화율 아님)')
    cx = W // 2; top = int(270 * s if title else 60 * s); bh = int(110 * s)
    rows = [('애플', 9.3, '514.6B달러', True), ('나이키', -35.0, '21.7B달러', False)]
    scale = (W / 2 - L - int(40 * s)) / 36.0
    d.line((cx, top - int(20 * s), cx, top + 2 * (bh + int(70 * s))), fill=T['hair'], width=3)
    for i, (n, v, val, up) in enumerate(rows):
        y = top + i * (bh + int(70 * s)); p = ease(prog * 2 - i * 0.8) if prog < 1 else 1.0
        w = abs(v) * scale * max(p, 0)
        x0, x1 = (cx, cx + w) if v > 0 else (cx - w, cx)
        d.rounded_rectangle((x0, y, x1, y + bh), radius=int(10 * s), fill=T['accent'] if up else T['bar'])
        if p > 0.5:
            lab = f'{n}  +9.3%' if v > 0 else f'{n}  약 35% 하락'
            tx = cx + int(24 * s) if v < 0 else x1 + int(24 * s)
            d.text((tx, y + bh / 2 - int(24 * s)), lab, font=F('xb', int(42 * s), fam), fill=T['ink'], anchor='lm')
            d.text((tx, y + bh / 2 + int(28 * s)), val, font=F('r', int(30 * s), fam), fill=T['soft'], anchor='lm')
    if src: d.text((L, H - int(56 * s)), '출처: Interbrand Best Global Brands 2026(2026.10 공개) · 브동산 자체 제작', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im

def margins(theme='light', W=1400, H=860, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    return hbars(theme, W, H, prog, fam, s, bg, title, src, '애플, 제품과 서비스의 수익성', '매출총이익률(%) · FY2026 · 0 기준 단일 축',
                 [('서비스', 76.2, ''), ('제품', 39.3, '')], 80, '두 사업의 원가 구조가 달라\n격차를 브랜드 효과로 읽을 수는 없다.', lambda v: f'{v:.1f}%', '출처: Apple FY2026 Form 10-K(2026.9.26 마감) · 브동산 자체 제작')

def nike(theme='light', W=1400, H=860, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    """나이키: 왼쪽 수요 창출 비용(십억 달러), 오른쪽 매출총이익률(%). 서로 다른 두 그림, 축 공유 없음."""
    T, im, d = _c(theme, W, H, bg); L = int(70 * s)
    if title: _head(d, T, s, fam, '이름값을 지키는 비용과 남는 이익', '나이키 FY2024~FY2026 · 두 그림은 각각 0 기준')
    top = int(240 * s if title else 40 * s); ph = int(430 * s); pw = (W - 3 * L) // 2
    sets = [('수요 창출 비용(십억 달러)', [('FY24', 4.285), ('FY25', 4.689), ('FY26', 4.754)], 5.2, lambda v: f'{v:.3f}', L),
            ('매출총이익률(%)', [('FY24', 44.6), ('FY25', 42.7), ('FY26', 42.9)], 50, lambda v: f'{v:.1f}', L * 2 + pw)]
    for k, (cap, vals, vm, fm, x0) in enumerate(sets):
        d.text((x0, top), cap, font=F('b', int(32 * s), fam), fill=T['ink'])
        base = top + ph + int(50 * s); bw = int(pw / 4.2)
        d.line((x0, base, x0 + pw, base), fill=T['hair'], width=3)
        for i, (lab, v) in enumerate(vals):
            p = ease(prog * 3 - i * 0.5) if prog < 1 else 1.0
            h = (ph - int(40 * s)) * (v / vm) * max(p, 0); x = x0 + int(i * (pw / 3.0)) + int(20 * s)
            d.rounded_rectangle((x, base - h, x + bw, base), radius=int(8 * s), fill=T['accent'] if i == 2 else T['bar'])
            if p > 0.5: d.text((x + bw / 2, base - h - int(26 * s)), fm(v), font=F('xb', int(34 * s), fam), fill=T['ink'], anchor='mm')
            d.text((x + bw / 2, base + int(30 * s)), lab, font=F('r', int(28 * s), fam), fill=T['soft'], anchor='mm')
    if src: d.text((L, H - int(56 * s)), '출처: NIKE FY2026 Form 10-K(회계연도 5.31 마감) · 이익률 변화에는 원가·할인·환율 등 복수 요인 · 브동산 자체 제작', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im

def fifth(theme='light', W=1400, H=860, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    """뉴욕 5번가 개략도 — 축척·블록 위치 비례 아님."""
    T, im, d = _c(theme, W, H, bg); L = int(70 * s)
    if title: _head(d, T, s, fam, '뉴욕 5번가의 두 브랜드', '같은 거리, 다른 방식으로 이름을 기억시킨다')
    cx = W // 2; top = int(250 * s if title else 40 * s); bot = H - int(110 * s)
    d.rounded_rectangle((cx - int(330 * s), top, cx + int(330 * s), top + int(70 * s)), radius=int(14 * s), fill=T['fill'], outline=T['hair'], width=3)
    d.text((cx, top + int(35 * s)), 'Central Park 남쪽', font=F('b', int(30 * s), fam), fill=T['soft'], anchor='mm')
    d.line((cx, top + int(80 * s), cx, bot), fill=T['bar'], width=max(8, int(14 * s)))
    d.text((cx + int(30 * s), bot - int(10 * s)), 'Fifth Avenue', font=F('r', int(26 * s), fam), fill=T['faint'], anchor='lm')
    pins = [('APPLE', '767 Fifth Avenue', 0.25, True, '디지털 생태계와 접점'), ('NIKE', '650 Fifth Avenue', 0.68, False, '스포츠·자기 표현의 의미')]
    for i, (n, a, f, hi, tx) in enumerate(pins):
        p = ease(prog * 2 - i * 0.9) if prog < 1 else 1.0
        if p <= 0: continue
        y = top + int(80 * s) + (bot - top - int(160 * s)) * f; r = int(22 * s)
        d.ellipse((cx - r, y - r, cx + r, y + r), fill=T['accent'] if hi else T['ink'])
        d.text((cx + int(60 * s), y - int(22 * s)), n, font=F('xb', int(50 * s), fam), fill=T['accent_ink'] if hi else T['ink'], anchor='lm')
        d.text((cx + int(60 * s), y + int(24 * s)), a + ' · ' + tx, font=F('r', int(28 * s), fam), fill=T['soft'], anchor='lm')
    if src: d.text((L, H - int(56 * s)), '브동산 자체 제작 개략도 · 축척·블록 위치 비례 아님 · 실제 위성 캡처 아님 · 주소: Apple, Nike 공식 매장 안내', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im

def five(theme='light', W=1400, H=860, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    T, im, d = _c(theme, W, H, bg); L = int(70 * s)
    if title: _head(d, T, s, fam, '브랜드 자산을 만드는 다섯 가지', 'Aaker(1996)의 측정 범주 — 인과관계·가중치 도표가 아니다')
    items = ['인지도', '지각된 품질', '브랜드 연상', '충성도', '시장 행동']
    if H > W * 0.85:
        top = int(150 * s if title else 20); rh = int(84 * s)
        for i, t in enumerate(items):
            p = ease(prog * 5 - i * 0.6) if prog < 1 else 1.0
            if p <= 0: continue
            y = top + i * (rh + int(14 * s))
            d.rounded_rectangle((L, y, W - L, y + rh), radius=int(14 * s), fill=T['fill'], outline=T['hair'], width=3)
            d.text((L + int(30 * s), y + rh / 2), f'0{i+1}', font=F('xb', int(38 * s), fam), fill=T['accent_ink'], anchor='lm')
            d.text((L + int(120 * s), y + rh / 2), t, font=F('b', int(38 * s), fam), fill=T['ink'], anchor='lm')
        y = top + 5 * (rh + int(14 * s)) + int(10 * s)
        if (ease(prog * 2 - 1.0) if prog < 1 else 1.0) > 0:
            d.text((W / 2, y + int(20 * s)), '▼', font=F('b', int(36 * s), fam), fill=T['accent'], anchor='mm')
            d.rounded_rectangle((L, y + int(50 * s), W - L, y + int(50 * s) + rh + 20), radius=int(14 * s), fill=T['accent'])
            d.text((W / 2, y + int(50 * s) + (rh + 20) / 2), '소비자의 선택과 지불의향', font=F('xb', int(42 * s), fam), fill='#111111', anchor='mm')
        return im
    top = int(260 * s if title else 40 * s); bw = int((W - 2 * L - 4 * int(24 * s)) / 5); bh = int(170 * s)
    for i, t in enumerate(items):
        p = ease(prog * 5 - i * 0.6) if prog < 1 else 1.0
        if p <= 0: continue
        x = L + i * (bw + int(24 * s))
        d.rounded_rectangle((x, top, x + bw, top + bh), radius=int(16 * s), fill=T['fill'], outline=T['hair'], width=3)
        d.text((x + bw / 2, top + int(48 * s)), f'0{i+1}', font=F('xb', int(36 * s), fam), fill=T['accent_ink'], anchor='mm')
        d.text((x + bw / 2, top + int(112 * s)), t, font=F('b', int(32 * s), fam), fill=T['ink'], anchor='mm')
    p2 = ease(prog * 2 - 1.0) if prog < 1 else 1.0
    if p2 > 0:
        y = top + bh + int(80 * s); d.text((W / 2, y), '▼', font=F('b', int(40 * s), fam), fill=T['accent'], anchor='mm')
        d.rounded_rectangle((L, y + int(50 * s), W - L, y + int(190 * s)), radius=int(18 * s), fill=T['accent'])
        d.text((W / 2, y + int(120 * s)), '소비자의 선택과 지불의향', font=F('xb', int(48 * s), fam), fill='#111111', anchor='mm')
    if src: d.text((L, H - int(56 * s)), 'Aaker(1996) California Management Review 38(3) · 브동산이 재구성', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im

def price(theme='light', W=1400, H=860, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    return hbars(theme, W, H, prog, fam, s, bg, title, src, '같은 조건이라면, 이름값은 얼마일까?', '브동산 설명용 가정 · 단위: 원 · 0 기준',
                 [('비교 제품', 100000, ''), ('브랜드 제품', 150000, '')], 160000, '가격 차이 50,000원(+50%)은 관찰할 수 있어도\n브랜드만의 효과는 별도 실험·모형이 필요하다.', lambda v: f'{int(v):,}', '브동산 자체 제작 · 실측 아님', hi=1)

def apt(theme='light', W=1400, H=860, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    T, im, d = _c(theme, W, H, bg); L = int(70 * s)
    if title: _head(d, T, s, fam, '아파트의 이름값을 분리해서 생각하자', '가격 차이는 여러 요인이 겹친 결과다')
    items = [('01', '입지'), ('02', '평면·시설'), ('03', '시공·관리'), ('04', '브랜드 신뢰')]
    top = int(260 * s if title else 40 * s); bw = int((W - 2 * L - 3 * int(24 * s)) / 4); bh = int(170 * s)
    for i, (n, t) in enumerate(items):
        p = ease(prog * 4 - i * 0.6) if prog < 1 else 1.0
        if p <= 0: continue
        x = L + i * (bw + int(24 * s))
        d.rounded_rectangle((x, top, x + bw, top + bh), radius=int(16 * s), fill=T['accent'] if i == 3 else T['fill'], outline=T['accent'] if i == 3 else T['hair'], width=3)
        fg = '#111111' if i == 3 else T['ink']
        d.text((x + bw / 2, top + int(48 * s)), n, font=F('xb', int(36 * s), fam), fill=fg, anchor='mm')
        d.text((x + bw / 2, top + int(112 * s)), t, font=F('b', int(34 * s), fam), fill=fg, anchor='mm')
    p2 = ease(prog * 2 - 1.0) if prog < 1 else 1.0
    if p2 > 0:
        y = top + bh + int(80 * s); d.text((W / 2, y), '▼', font=F('b', int(40 * s), fam), fill=T['accent'], anchor='mm')
        d.rounded_rectangle((L, y + int(50 * s), W - L, y + int(190 * s)), radius=int(18 * s), fill=T['fill'], outline=T['accent'], width=3)
        d.text((W / 2, y + int(120 * s)), '소비자의 선택과 지불의향', font=F('xb', int(48 * s), fam), fill=T['ink'], anchor='mm')
    if src: d.text((L, H - int(56 * s)), '브동산 자체 제작 · 설명용 개념도', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ep04g'; os.makedirs(out, exist_ok=True)
    for n in ('interbrand', 'margins', 'nike', 'fifth', 'five', 'price', 'apt'):
        globals()[n]('dark').convert('RGB').save(f'{out}/{n}.png')
    print('ok')
