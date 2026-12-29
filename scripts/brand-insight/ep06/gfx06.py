# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.06 그래픽 — 흑백 + 황동 #C8A45C. 사이트(light)·영상/카드(dark).
share: 영업이익 중 멤버십 수수료 비중(단일 막대) / korea_fee: 한국 연회비 인상 전후 / tariff: 이중요금 개념도."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from PIL import Image, ImageDraw
from gfx import F, ease

TH = {
    'light': dict(bg='#FFFFFF', ink='#111111', soft='#555555', faint='#6E6E6E', hair='#E3E3E3', bar='#5E5E5E', accent='#C8A45C', accent_ink='#8C6E2E', fill='#F6F3EC'),
    'dark': dict(bg='#080809', ink='#F4F1EA', soft='#B9B5AC', faint='#96948E', hair='#2A2A2D', bar='#6E6B64', accent='#C8A45C', accent_ink='#D9BC7E', fill='#141416'),
}
# 코스트코 FY2026(2026.8.30 종료) — 10-K 요약 보도 기준, 단위 억 달러
OP = 116.85
FEE = 59.07
KR = [('골드스타', 38500, 43000), ('비즈니스', 33000, 38000), ('이그제큐티브', 80000, 86000)]


def _canvas(theme, W, H, bg):
    T = TH[theme]
    im = Image.new('RGBA', (W, H), T['bg'] if bg else (0, 0, 0, 0))
    return T, im, ImageDraw.Draw(im)


def share(theme='light', W=1400, H=700, prog=1.0, fam='pt', s=1.0, bg=True, title=True, src=True):
    """영업이익 한 줄 막대 — 멤버십 수수료 수익(황동)과 나머지."""
    T, im, d = _canvas(theme, W, H, bg)
    L = int(60 * s)
    if title:
        d.text((L, int(40 * s)), '코스트코 영업이익의 절반쯤이 회비', font=F('xb', int(46 * s), fam), fill=T['ink'])
        d.text((L, int(106 * s)), 'FY2026(2026.8.30 종료) · 단위: 억 달러 · 막대 하나 = 영업이익 116.85', font=F('r', int(27 * s), fam), fill=T['soft'])
    top = int(250 * s if title else 90 * s); bh = int(150 * s); pw = W - 2 * L
    p = ease(prog)
    wfee = pw * FEE / OP * p; wrest = pw * (OP - FEE) / OP * p
    d.rounded_rectangle((L, top, L + max(wfee, 2), top + bh), radius=int(10 * s), fill=T['accent'])
    d.rectangle((L + wfee - int(10 * s), top, L + wfee, top + bh), fill=T['accent']) if wfee > 20 else None
    d.rectangle((L + wfee, top, L + wfee + wrest, top + bh), fill=T['bar'])
    if p > 0.95:
        d.text((L + wfee / 2, top + bh / 2), '멤버십 수수료 59.07', font=F('xb', int(40 * s), fam), fill='#111111', anchor='mm')
        d.text((L + wfee + wrest / 2, top + bh / 2), '나머지 57.78', font=F('b', int(38 * s), fam), fill='#F4F1EA', anchor='mm')
        d.text((L + wfee / 2, top + bh + int(50 * s)), '약 50.6%', font=F('xb', int(64 * s), fam), fill=T['accent_ink'], anchor='mm')
        d.text((L, top + bh + int(120 * s)), '수수료 수익 ÷ 영업이익의 단순 비율이다. 수수료가 전부 이익이라는 뜻은 아니다.', font=F('r', int(25 * s), fam), fill=T['soft'])
    if src:
        d.text((L, H - int(50 * s)), '출처: 코스트코 FY2026 연차보고서(10-K) 요약 보도 · 비율은 브동산 계산', font=F('r', int(23 * s), fam), fill=T['faint'])
    return im


def korea_fee(theme="light", W=1400, H=880, prog=1.0, fam='pt', s=1.0, bg=True, title=True, src=True):
    """한국 연회비 인상 전후 — 원 단위 단일 축. 2025.5.1 인상."""
    T, im, d = _canvas(theme, W, H, bg)
    L = int(70 * s)
    if title:
        d.text((L, int(40 * s)), '한국 연회비, 2025년 5월 올랐다', font=F('xb', int(46 * s), fam), fill=T['ink'])
        d.text((L, int(106 * s)), '코스트코코리아 · 단위: 원 · 회색 = 인상 전, 황동 = 인상 후', font=F('r', int(27 * s), fam), fill=T['soft'])
    top = int(200 * s if title else 60 * s); bot = int(165 * s)
    ph = H - top - bot; pw = W - 2 * L; vmax = 90000
    n = len(KR); slot = pw / n; bw = slot * 0.30
    for g in (0, 30000, 60000, 90000):
        y = top + ph - ph * g / vmax
        d.line((L, y, W - L, y), fill=T['hair'], width=max(1, int(2 * s)))
    for i, (nm, a, b) in enumerate(KR):
        pp = ease(prog * n - i * 0.7) if prog < 1 else 1.0
        cx = L + slot * i + slot / 2
        for j, (v, col) in enumerate(((a, T['bar']), (b, T['accent']))):
            x0 = cx - bw - 8 * s + j * (bw + 16 * s); x1 = x0 + bw
            h = ph * v / vmax * pp; y0 = top + ph - h
            if h > 2: d.rectangle((x0, y0, x1, top + ph), fill=col)
            if pp > 0.95:
                d.text(((x0 + x1) / 2, y0 - int(10 * s)), f'{v:,}', font=F('xb' if j else 'b', int(26 * s), fam), fill=T['accent_ink'] if j else T['ink'], anchor='md')
        d.text((cx, top + ph + int(38 * s)), nm, font=F('b', int(30 * s), fam), fill=T['ink'], anchor='mm')
        if pp > 0.95:
            d.text((cx, top + ph + int(80 * s)), f'+{(b - a) / a * 100:.1f}%', font=F('xb', int(30 * s), fam), fill=T['accent_ink'], anchor='mm')
    if src:
        d.text((L, H - int(30 * s)), '출처: SBS Biz 2025.2.3·2025.4.25 · 인상률은 브동산 계산(소수 둘째 자리 반올림)', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im


def tariff(theme='light', W=1400, H=720, prog=1.0, fam='pt', s=1.0, bg=True, title=True, src=True):
    """이중요금 개념도 — 입장료(고정) + 물건값(변동, 낮은 마진) → 수익."""
    T, im, d = _canvas(theme, W, H, bg)
    L = int(70 * s)
    if title:
        d.text((L, int(40 * s)), '이중요금: 입장료 + 사용 요금', font=F('xb', int(46 * s), fam), fill=T['ink'])
        d.text((L, int(106 * s)), 'Two-part tariff · Oi(1971) — 고정 요금과 사용량 요금을 함께 받는 가격 구조', font=F('r', int(27 * s), fam), fill=T['soft'])
    top = int(220 * s if title else 70 * s); bw = int(520 * s); bh = int(150 * s); gap = int(36 * s)
    items = [('① 고정 요금', '연회비 · 쓰든 안 쓰든 먼저 낸다', True), ('② 사용 요금', '물건값 · 마진을 낮게 눌러 둔다', False)]
    for i, (a, b, hi) in enumerate(items):
        pp = ease(prog * 3 - i * 0.8) if prog < 1 else 1.0
        if pp <= 0: continue
        y = top + i * (bh + gap)
        d.rounded_rectangle((L, y, L + bw, y + bh), radius=int(18 * s), fill=T['accent'] if hi else T['fill'], outline=T['accent'], width=max(2, int(3 * s)))
        fg = '#111111' if hi else T['ink']
        d.text((L + int(30 * s), y + int(48 * s)), a, font=F('xb', int(40 * s), fam), fill=fg, anchor='lm')
        d.text((L + int(30 * s), y + int(102 * s)), b, font=F('r', int(27 * s), fam), fill=fg, anchor='lm')
    mx0 = L + bw + int(40 * s); mx1 = W - L - int(460 * s)
    cy = top + bh + gap / 2; p2 = ease(prog * 2 - 0.9) if prog < 1 else 1.0
    if p2 > 0:
        d.line((mx0, cy, mx0 + (mx1 - mx0) * p2, cy), fill=T['accent'], width=max(4, int(8 * s)))
        if p2 > 0.95: d.polygon([(mx1, cy), (mx1 - int(34 * s), cy - int(26 * s)), (mx1 - int(34 * s), cy + int(26 * s))], fill=T['accent'])
    p3 = ease(prog * 3 - 1.8) if prog < 1 else 1.0
    if p3 > 0:
        rx = W - L - int(420 * s); ry = cy - int(110 * s)
        d.rounded_rectangle((rx, ry, rx + int(420 * s), ry + int(220 * s)), radius=int(18 * s), fill=T['fill'], outline=T['accent'], width=max(2, int(3 * s)))
        d.text((rx + int(210 * s), ry + int(70 * s)), '회원이 늘면', font=F('b', int(32 * s), fam), fill=T['ink'], anchor='mm')
        d.text((rx + int(210 * s), ry + int(130 * s)), '수익이 쌓인다', font=F('xb', int(40 * s), fam), fill=T['accent_ink'], anchor='mm')
        d.text((rx + int(210 * s), ry + int(184 * s)), '단, 갱신이 이어져야', font=F('r', int(24 * s), fam), fill=T['soft'], anchor='mm')
    if src:
        d.text((L, H - int(50 * s)), '근거: Oi(1971) Quarterly Journal of Economics 85(1) · 코스트코 적용은 브동산 해석 · 브동산 자체 제작', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ep06g'
    os.makedirs(out, exist_ok=True)
    for th in ('light', 'dark'):
        for nm, fn in (('share', share), ('korea', korea_fee), ('tariff', tariff)):
            fn(th).convert('RGB').save(f'{out}/{nm}-{th}.png')
    print('ok', out)
