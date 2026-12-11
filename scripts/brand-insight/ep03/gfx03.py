# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.03 그래픽 — 흑백 + 황동 #C8A45C. 사이트(light)·영상/카드(dark).
그래프는 단일 축, 회색(맥락) + 황동(강조), 직접 라벨."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from PIL import Image, ImageDraw
from gfx import F, ease, _bag

TH = {
    'light': dict(bg='#FFFFFF', ink='#111111', soft='#555555', faint='#8A8A8A', hair='#E3E3E3', bar='#5E5E5E', bar2='#D9D9D9', accent='#C8A45C', accent_ink='#8C6E2E', on_bar='#FFFFFF'),
    'dark': dict(bg='#080809', ink='#F4F1EA', soft='#B9B5AC', faint='#96948E', hair='#2A2A2D', bar='#6E6B64', bar2='#2C2B29', accent='#C8A45C', accent_ink='#D9BC7E', on_bar='#080809'),
}
# Berger & Ward(2010) 선글라스 — 가격대별 로고·브랜드명 표시 비율(ScienceDaily 2010.6.21)
SUN = [('50달러 미만', 21), ('100~300달러', 84), ('500달러 초과', 30)]
# 2022 = 100 지수. 구찌(Kering 연간 발표), 브루넬로 쿠치넬리(회사 발표). 단위 백만 유로
GUCCI = [10487, 9873, 7650, 5992]
BC = [919.7, 1139.4, 1278.5, 1408.0]
YEARS = ['2022', '2023', '2024', '2025']


def _canvas(theme, W, H, bg):
    T = TH[theme]
    im = Image.new('RGBA', (W, H), T['bg'] if bg else (0, 0, 0, 0))
    return T, im, ImageDraw.Draw(im)


def sunglasses(theme='light', W=1400, H=860, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    """가격대별 로고 표시 비율 막대 3개(역U자). 0~100% 축 하나."""
    T, im, d = _canvas(theme, W, H, bg)
    L, R = int(110 * s), int(60 * s)
    top = int(210 * s if title else 80 * s); bot = int(170 * s if src else 120 * s)
    if title:
        d.text((L - int(40 * s), int(50 * s)), '가장 비싼 선글라스는 로고를 줄였다', font=F('xb', int(46 * s), fam), fill=T['ink'])
        d.text((L - int(40 * s), int(118 * s)), '가격대별 로고·브랜드명이 보이는 선글라스 비율', font=F('r', int(28 * s), fam), fill=T['soft'])
    ph = H - top - bot; pw = W - L - R
    for g in (0, 25, 50, 75, 100):
        yy = top + ph - ph * g / 100
        d.line((L, yy, W - R, yy), fill=T['hair'], width=max(1, int(2 * s)))
        d.text((L - int(14 * s), yy), f'{g}%', font=F('r', int(23 * s), fam), fill=T['faint'], anchor='rm')
    n = len(SUN); slot = pw / n; bw = slot * 0.5
    for i, (lab, v) in enumerate(SUN):
        p = ease(prog * n - i * 0.7) if prog < 1 else 1.0
        x0 = L + slot * i + (slot - bw) / 2; x1 = x0 + bw
        hgt = ph * v / 100 * p; y0 = top + ph - hgt
        hi = i == n - 1
        col = T['accent'] if hi else T['bar']
        if hgt > 2:
            r = int(8 * s)
            d.rounded_rectangle((x0, y0, x1, top + ph), radius=r, fill=col)
            d.rectangle((x0, top + ph - r, x1, top + ph), fill=col)
        if p > 0.95:
            d.text(((x0 + x1) / 2, y0 - int(14 * s)), f'{v}%', font=F('xb', int(40 * s), fam), fill=T['accent_ink'] if hi else T['ink'], anchor='md')
        d.text(((x0 + x1) / 2, top + ph + int(40 * s)), lab, font=F('b', int(30 * s), fam), fill=T['ink'], anchor='mm')
    if src:
        d.text((L - int(40 * s), H - int(70 * s)), '출처: Berger & Ward(2010), Journal of Consumer Research 37(4) — 대학 보도자료(ScienceDaily 2010.6.21) 수치', font=F('r', int(22 * s), fam), fill=T['faint'])
        d.text((L - int(40 * s), H - int(38 * s)), '브동산 자체 제작', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im


def index_chart(theme='light', W=1400, H=860, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    """2022=100 매출 지수 선 2개(구찌 회색, 쿠치넬리 황동). 축 하나(지수)."""
    T, im, d = _canvas(theme, W, H, bg)
    L, R = int(110 * s), int(300 * s)
    top = int(210 * s if title else 80 * s); bot = int(180 * s if src else 120 * s)
    if title:
        d.text((L - int(40 * s), int(50 * s)), '조용해진다고 다 잘 팔리지는 않는다', font=F('xb', int(46 * s), fam), fill=T['ink'])
        d.text((L - int(40 * s), int(118 * s)), '연 매출 지수(2022년 = 100)', font=F('r', int(28 * s), fam), fill=T['soft'])
    ph = H - top - bot; pw = W - L - R; vmin, vmax = 40, 160
    Y = lambda v: top + ph - ph * (v - vmin) / (vmax - vmin)
    for g in (40, 70, 100, 130, 160):
        d.line((L, Y(g), L + pw, Y(g)), fill=T['hair'], width=max(1, int(2 * s)))
        d.text((L - int(14 * s), Y(g)), str(g), font=F('r', int(23 * s), fam), fill=T['faint'], anchor='rm')
    X = lambda i: L + pw * i / 3
    for i, yr in enumerate(YEARS):
        d.text((X(i), top + ph + int(36 * s)), yr, font=F('b', int(28 * s), fam), fill=T['ink'], anchor='mm')
    series = [('구찌', [v / GUCCI[0] * 100 for v in GUCCI], T['bar'], T['soft'], GUCCI),
              ('브루넬로 쿠치넬리', [v / BC[0] * 100 for v in BC], T['accent'], T['accent_ink'], BC)]
    for name, vals, col, ink, raw in series:
        pts = [(X(i), Y(v)) for i, v in enumerate(vals)]
        tot = prog * 3
        seg = [pts[0]]
        for i in range(1, 4):
            f = max(0.0, min(1.0, tot - (i - 1)))
            if f <= 0: break
            a, b = pts[i - 1], pts[i]
            seg.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
        if len(seg) > 1:
            d.line(seg, fill=col, width=max(3, int(7 * s)), joint='curve')
        for k, (x, y) in enumerate(seg):
            if k < len(seg) and (k == 0 or tot >= k):
                r = int(10 * s)
                d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline=T['bg'], width=max(2, int(3 * s)))
        if prog >= 0.98:
            x, y = pts[-1]
            d.text((x + int(24 * s), y - int(18 * s)), name, font=F('b', int(28 * s), fam), fill=T['ink'], anchor='lm')
            d.text((x + int(24 * s), y + int(20 * s)), f'{round(vals[-1])}', font=F('xb', int(36 * s), fam), fill=ink, anchor='lm')
    if src:
        d.text((L - int(40 * s), H - int(96 * s)), '규모·고객·지역이 달라 직접 비교가 아니라 방향만 보여 준다. 구찌 2022년 104억8,700만 → 2025년 59억9,200만 유로,', font=F('r', int(21 * s), fam), fill=T['faint'])
        d.text((L - int(40 * s), H - int(66 * s)), '쿠치넬리 9억1,970만 → 14억800만 유로. 출처: Kering 연간 실적 발표(2023·2024·2026), Brunello Cucinelli 실적 발표', font=F('r', int(21 * s), fam), fill=T['faint'])
        d.text((L - int(40 * s), H - int(36 * s)), '브동산 자체 제작', font=F('r', int(21 * s), fam), fill=T['faint'])
    return im


def signal(theme='light', W=1400, H=900, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    """누가 알아보나 — 큰 로고(모두가 읽는 신호) vs 작은 표지(아는 사람만 읽는 신호). Berger & Ward(2010)."""
    T, im, d = _canvas(theme, W, H, bg)
    L = int(70 * s)
    if title:
        d.text((L, int(50 * s)), '신호를 끈 게 아니라, 받는 사람을 바꿨다', font=F('xb', int(46 * s), fam), fill=T['ink'])
        d.text((L, int(118 * s)), '미묘한 신호(Subtle Signals) — 버거·워드(2010)', font=F('r', int(28 * s), fam), fill=T['soft'])
    top = int(220 * s if title else 60 * s)
    cols = [(True, '큰 로고', '모두가 읽는 신호', ['누구나 바로 알아본다', '주류가 좋아한다', '많이 퍼질수록 흔해진다']),
            (False, '작은 표지·직조·소재', '아는 사람만 읽는 신호', ['남들은 싼 것으로 착각', '아는 사람끼리 알아본다', '문화자본이 많은 내부자가 좋아한다'])]
    cw = (W - 2 * L - int(60 * s)) / 2
    for i, (loud, a, b, items) in enumerate(cols):
        p = ease(prog * 2 - i * 0.6) if prog < 1 else 1.0
        if p <= 0: continue
        x0 = L + i * (cw + int(60 * s)); x1 = x0 + cw
        hi = not loud
        d.rounded_rectangle((x0, top, x1, H - int(110 * s if src else 50 * s)), radius=int(22 * s), outline=T['accent'] if hi else T['hair'], width=max(2, int(4 * s)))
        cx = (x0 + x1) / 2
        _bag(d, cx, top + int(240 * s), int(200 * s), int(150 * s), T, s, loud)
        d.text((cx, top + int(290 * s)), a, font=F('b', int(30 * s), fam), fill=T['soft'], anchor='mm')
        d.text((cx, top + int(342 * s)), b, font=F('xb', int(38 * s), fam), fill=T['accent_ink'] if hi else T['ink'], anchor='mm')
        for k, it in enumerate(items):
            d.text((x0 + int(40 * s), top + int(405 * s) + k * int(46 * s)), '· ' + it, font=F('r', int(27 * s), fam), fill=T['ink'])
    if src:
        d.text((L, H - int(60 * s)), '근거: Berger, J. & Ward, M.(2010) Journal of Consumer Research 37(4): 555–569 · 브동산 자체 제작', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ep03g'
    os.makedirs(out, exist_ok=True)
    for th in ('light', 'dark'):
        sunglasses(th).convert('RGB').save(f'{out}/sun-{th}.png')
        index_chart(th).convert('RGB').save(f'{out}/index-{th}.png')
        signal(th).convert('RGB').save(f'{out}/signal-{th}.png')
    print('ok', out)
