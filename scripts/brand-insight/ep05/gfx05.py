# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.05 그래픽 — 흑백 + 황동 #C8A45C. 사이트(light)·영상/카드(dark).
숫자 없는 개념도 1개(감각 전이)와 연표 1개(티파니 블루). 날짜는 티파니 공식 설명 기준."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from PIL import Image, ImageDraw
from gfx import F, ease

TH = {
    'light': dict(bg='#FFFFFF', ink='#111111', soft='#555555', faint='#8A8A8A', hair='#E3E3E3', bar='#5E5E5E', accent='#C8A45C', accent_ink='#8C6E2E', fill='#F6F3EC'),
    'dark': dict(bg='#080809', ink='#F4F1EA', soft='#B9B5AC', faint='#96948E', hair='#2A2A2D', bar='#6E6B64', accent='#C8A45C', accent_ink='#D9BC7E', fill='#141416'),
}


def _canvas(theme, W, H, bg):
    T = TH[theme]
    im = Image.new('RGBA', (W, H), T['bg'] if bg else (0, 0, 0, 0))
    return T, im, ImageDraw.Draw(im)


def transfer(theme='light', W=1400, H=860, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    """감각 전이 — 포장이 주는 네 가지 감각 신호가 '안에 든 것'의 인식으로 옮겨 간다."""
    T, im, d = _canvas(theme, W, H, bg)
    L = int(70 * s)
    if title:
        d.text((L, int(50 * s)), '상자의 감각이 제품의 인상이 된다', font=F('xb', int(46 * s), fam), fill=T['ink'])
        d.text((L, int(118 * s)), '감각 전이(Sensation Transference) — 포장이 내용물의 인식에 옮겨 간다', font=F('r', int(28 * s), fam), fill=T['soft'])
    top = int(210 * s if title else 70 * s)
    left = [('무게', '묵직한 뚜껑·병'), ('색', '정해진 한 가지 색'), ('속도', '천천히 열리는 뚜껑'), ('촉감', '매끈한 표면')]
    right = [('품질', '좋아 보인다'), ('가격', '비싸도 된다'), ('기억', '그 브랜드다')]
    bh = int(100 * s); gap = int(26 * s); bw = int(480 * s)
    ys = [top + i * (bh + gap) for i in range(4)]
    for i, (a, b) in enumerate(left):
        p = ease(prog * 4 - i * 0.55) if prog < 1 else 1.0
        if p <= 0: continue
        d.rounded_rectangle((L, ys[i], L + bw, ys[i] + bh), radius=int(18 * s), fill=T['fill'], outline=T['hair'], width=max(2, int(3 * s)))
        d.text((L + int(34 * s), ys[i] + bh / 2), a, font=F('xb', int(38 * s), fam), fill=T['accent_ink'], anchor='lm')
        d.text((L + int(150 * s), ys[i] + bh / 2), b, font=F('r', int(28 * s), fam), fill=T['ink'], anchor='lm')
    # 가운데 화살표
    mx0 = L + bw + int(40 * s); mx1 = W - L - bw - int(40 * s)
    p2 = ease(prog * 2 - 0.9) if prog < 1 else 1.0
    if p2 > 0:
        cy = top + (4 * bh + 3 * gap) / 2
        d.line((mx0, cy, mx0 + (mx1 - mx0) * p2, cy), fill=T['accent'], width=max(4, int(8 * s)))
        if p2 > 0.95:
            d.polygon([(mx1, cy), (mx1 - int(34 * s), cy - int(26 * s)), (mx1 - int(34 * s), cy + int(26 * s))], fill=T['accent'])
        d.text(((mx0 + mx1) / 2, cy - int(44 * s)), '전이', font=F('xb', int(34 * s), fam), fill=T['accent_ink'], anchor='mm')
    rx = W - L - bw
    rh = int(140 * s); rgap = int(30 * s)
    rtop = top + ((4 * bh + 3 * gap) - (3 * rh + 2 * rgap)) / 2
    for i, (a, b) in enumerate(right):
        p = ease(prog * 4 - 1.6 - i * 0.5) if prog < 1 else 1.0
        if p <= 0: continue
        y = rtop + i * (rh + rgap)
        d.rounded_rectangle((rx, y, rx + bw, y + rh), radius=int(18 * s), fill=T['accent'] if i == 0 else T['fill'], outline=T['accent'], width=max(2, int(3 * s)))
        fg = '#111111' if i == 0 else T['ink']
        d.text((rx + int(34 * s), y + rh / 2), a, font=F('xb', int(40 * s), fam), fill=fg, anchor='lm')
        d.text((rx + int(170 * s), y + rh / 2), b, font=F('r', int(30 * s), fam), fill=fg, anchor='lm')
    if src:
        d.text((L, H - int(60 * s)), '근거: Krishna(2012) JCP 22(3) · Piqueras-Fiszman & Spence(2012) Food Quality and Preference 25(1) · 브동산 자체 제작', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im


EVENTS = [('1837', '티파니 창립', False), ('1845', '카탈로그 표지에\n처음 쓴 파란색', False),
          ('1998', '색 상표로\n등록', True), ('2001', '팬톤 전용색\n‘1837 Blue’ 표준화', True)]


def timeline(theme='light', W=1400, H=760, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    """티파니 블루 연표 — 색이 상자를 거쳐 법적 자산이 된 순서. 공식 설명(Tiffany & Co.) 기준."""
    T, im, d = _canvas(theme, W, H, bg)
    L = int(190 * s); R = int(190 * s)
    if title:
        d.text((int(70 * s), int(50 * s)), '파란 상자는 색이 자산이 된 이야기다', font=F('xb', int(46 * s), fam), fill=T['ink'])
        d.text((int(70 * s), int(118 * s)), '티파니 블루 연표 — 공식 설명 기준', font=F('r', int(28 * s), fam), fill=T['soft'])
    cy = int(H * 0.50 + (30 * s if title else 0))
    n = len(EVENTS); span = W - L - R
    X = lambda i: L + span * i / (n - 1)
    d.line((L, cy, W - R, cy), fill=T['hair'], width=max(3, int(6 * s)))
    tot = prog * (n - 1)
    d.line((L, cy, L + span * min(1.0, tot / (n - 1)), cy), fill=T['accent'], width=max(4, int(8 * s)))
    for i, (yr, txt, legal) in enumerate(EVENTS):
        if prog < 1 and tot < i - 0.05: continue
        x = X(i); r = int(20 * s)
        d.ellipse((x - r, cy - r, x + r, cy + r), fill=T['accent'] if legal else T['bg'], outline=T['accent'], width=max(3, int(6 * s)))
        d.text((x, cy - int(78 * s)), yr, font=F('xb', int(52 * s), fam), fill=T['accent_ink'] if legal else T['ink'], anchor='mm')
        for k, line in enumerate(txt.split('\n')):
            d.text((x, cy + int(66 * s) + k * int(40 * s)), line, font=F('b', int(28 * s), fam), fill=T['ink'], anchor='mm')
    if src:
        d.text((int(70 * s), H - int(88 * s)), '황동 점 = 법적·표준 자산이 된 시점. 1845년 표지는 지금보다 초록빛이 강했다는 설명이 있다.', font=F('r', int(22 * s), fam), fill=T['faint'])
        d.text((int(70 * s), H - int(54 * s)), '출처: Tiffany & Co.(press.tiffany.com) · CNN Style · 브동산 자체 제작', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im


def transfer_v(theme='dark', W=1000, H=880, prog=1.0, fam='pt', s=1.0, bg=True, title=True, src=False):
    """세로형 감각 전이도(쇼츠용) — 왼쪽 네 감각 → 오른쪽 세 인식을 위아래로 쌓는다."""
    T, im, d = _canvas(theme, W, H, bg)
    L = 40
    if title: d.text((L, 20), '상자의 감각이 제품의 인상이 된다', font=F('xb', 44, fam), fill=T['ink'])
    y = 100 if title else 10; bh = 80
    for i, (a, b) in enumerate([('무게', '묵직한 뚜껑·병'), ('색', '정해진 한 가지 색'), ('속도', '천천히 열리는 뚜껑'), ('촉감', '매끈한 표면')]):
        p = ease(prog * 4 - i * 0.5) if prog < 1 else 1.0
        if p > 0:
            d.rounded_rectangle((L, y, W - L, y + bh), radius=16, fill=T['fill'], outline=T['hair'], width=3)
            d.text((L + 30, y + bh / 2), a, font=F('xb', 38, fam), fill=T['accent_ink'], anchor='lm')
            d.text((L + 170, y + bh / 2), b, font=F('r', 34, fam), fill=T['ink'], anchor='lm')
        y += bh + 16
    p2 = ease(prog * 2 - 0.9) if prog < 1 else 1.0
    if p2 > 0:
        d.text((W / 2, y + 28), '▼  안에 든 제품으로 옮겨 간다', font=F('b', 34, fam), fill=T['accent_ink'], anchor='mm')
    y += 70
    for i, (a, b) in enumerate([('품질', '좋아 보인다'), ('가격', '비싸도 된다'), ('기억', '그 브랜드다')]):
        p = ease(prog * 4 - 1.8 - i * 0.5) if prog < 1 else 1.0
        if p > 0:
            d.rounded_rectangle((L, y, W - L, y + bh), radius=16, fill=T['accent'] if i == 0 else T['fill'], outline=T['accent'], width=3)
            fg = '#111111' if i == 0 else T['ink']
            d.text((L + 30, y + bh / 2), a, font=F('xb', 38, fam), fill=fg, anchor='lm')
            d.text((L + 170, y + bh / 2), b, font=F('r', 34, fam), fill=fg, anchor='lm')
        y += bh + 16
    return im


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ep05g'
    os.makedirs(out, exist_ok=True)
    for th in ('light', 'dark'):
        transfer(th).convert('RGB').save(f'{out}/transfer-{th}.png')
        timeline(th).convert('RGB').save(f'{out}/timeline-{th}.png')
    print('ok', out)
