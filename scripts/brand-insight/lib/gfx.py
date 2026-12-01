# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.01 공통 그래픽 — 흑백 + 황동 #C8A45C. 사이트(light)·영상/카드(dark)."""
import os
from PIL import Image, ImageDraw, ImageFont
NG = {'r': '/tmp/nanum/NanumGothic-Regular.ttf', 'b': '/tmp/nanum/NanumGothic-Bold.ttf', 'xb': '/tmp/nanum/NanumGothic-ExtraBold.ttf'}
PT = {k: f'/tmp/fonts/Pretendard-{v}.otf' for k, v in dict(xb='ExtraBold', b='Bold', sb='SemiBold', m='Medium', r='Regular', l='Light').items()}
_c = {}
def F(kind, size, fam='pt'):
    key = (fam, kind, size)
    if key not in _c:
        _c[key] = ImageFont.truetype((PT if fam == 'pt' else NG)[kind], size)
    return _c[key]
THEMES = {
    'light': dict(bg='#FFFFFF', ink='#111111', soft='#555555', faint='#8A8A8A', hair='#E3E3E3', bar='#BDBDBD', accent='#C8A45C', accent_ink='#8C6E2E'),
    'dark': dict(bg='#080809', ink='#F4F1EA', soft='#B9B5AC', faint='#96948E', hair='#2A2A2D', bar='#5A5852', accent='#C8A45C', accent_ink='#D9BC7E'),
}
HERMES = [(2019, 6.883, 34.0), (2020, 6.389, 31.0), (2021, 8.982, 39.3), (2022, 11.602, 40.5), (2023, 13.427, 42.1), (2024, 15.170, 40.5), (2025, 16.0, 41.0)]

def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

def hermes_chart(theme='light', W=1400, H=860, prog=1.0, fam='ng', title=True, scale=1.0, bg=True, src=True):
    """에르메스 매출(막대, 십억 유로) + 경상영업이익률(막대 아래 숫자). 축은 하나(매출)만."""
    T = THEMES[theme]; s = scale
    im = Image.new('RGBA', (W, H), T['bg'] if bg else (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    L, R, top, bot = int(90 * s), int(40 * s), int(170 * s if title else 60 * s), int(170 * s)
    if title:
        d.text((L - int(20 * s), int(40 * s)), '에르메스 매출과 영업이익률 (2019~2025)', font=F('xb', int(44 * s), fam), fill=T['ink'])
        d.text((L - int(20 * s), int(102 * s)), '막대 = 연간 매출(십억 유로) · 아래 숫자 = 경상영업이익률', font=F('r', int(27 * s), fam), fill=T['soft'])
    ph = H - top - bot; pw = W - L - R; vmax = 18.0
    for g in (0, 5, 10, 15):
        y = top + ph - ph * g / vmax
        d.line((L, y, W - R, y), fill=T['hair'], width=max(1, int(2 * s)))
        d.text((L - int(14 * s), y), f'{g}', font=F('r', int(24 * s), fam), fill=T['faint'], anchor='rm')
    n = len(HERMES); slot = pw / n; bw = slot * 0.56
    for i, (yr, rev, mg) in enumerate(HERMES):
        p = ease(prog * n - i * 0.7) if prog < 1 else 1.0
        x0 = L + slot * i + (slot - bw) / 2; x1 = x0 + bw
        hgt = ph * rev / vmax * p; y0 = top + ph - hgt
        col = T['accent'] if yr == 2025 else T['bar']
        if hgt > 2:
            r = int(6 * s)
            d.rounded_rectangle((x0, y0, x1, top + ph), radius=r, fill=col)
            d.rectangle((x0, top + ph - r, x1, top + ph), fill=col)
        if p > 0.95:
            lab = f'{rev:.1f}'
            d.text(((x0 + x1) / 2, y0 - int(14 * s)), lab, font=F('xb' if yr == 2025 else 'b', int(30 * s), fam), fill=T['accent_ink'] if yr == 2025 else T['ink'], anchor='md')
        d.text(((x0 + x1) / 2, top + ph + int(36 * s)), str(yr), font=F('b', int(27 * s), fam), fill=T['ink'], anchor='mm')
        d.text(((x0 + x1) / 2, top + ph + int(80 * s)), f'{mg:.1f}%' if yr != 2025 else '41%', font=F('xb' if yr == 2025 else 'r', int(27 * s), fam), fill=T['accent_ink'] if yr == 2025 else T['soft'], anchor='mm')
    if src: d.text((L - int(20 * s), H - int(40 * s)), '출처: 에르메스 연간 실적 발표(2019~2025). 2025년 매출은 약 160억 유로(고정환율 +9%).', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im

if __name__ == '__main__':
    hermes_chart('light').convert('RGB').save(os.path.join(__import__('paths').WORK, 'out/chart-hermes.png'))
    hermes_chart('dark', 1920, 1080, fam='pt', scale=1.15).convert('RGB').save(os.path.join(__import__('paths').WORK, 'out/chart-hermes-dark.png'))
    print('ok')

# ---------------- 세 가지 실험 그림 (직접 그린 단순 도형)
def _jar(d, cx, by, w, h, n, T, s):
    # 유리병 + 쿠키 n개
    d.rounded_rectangle((cx - w / 2, by - h, cx + w / 2, by), radius=int(26 * s), outline=T['ink'], width=max(2, int(4 * s)))
    d.rectangle((cx - w * 0.32, by - h - 22 * s, cx + w * 0.32, by - h + 4 * s), outline=T['ink'], width=max(2, int(4 * s)), fill=T['bg'])
    r = w * 0.13; cols = 3; k = 0
    for row in range(4):
        for c in range(cols):
            if k >= n: break
            x = cx - w / 2 + w * (0.22 + 0.28 * c) + (w * 0.06 if row % 2 else 0)
            y = by - r - 12 * s - row * (r * 1.75)
            d.ellipse((x - r, y - r, x + r, y + r), fill=T['accent'])
            for dx, dy in ((-0.35, -0.2), (0.25, 0.1), (-0.05, 0.35)):
                d.ellipse((x + dx * r - 4 * s, y + dy * r - 4 * s, x + dx * r + 4 * s, y + dy * r + 4 * s), fill=T['bg'])
            k += 1

def _glass(d, cx, by, h, T, s, fill):
    w = h * 0.42
    top = by - h; bowl = top + h * 0.55
    d.chord((cx - w / 2, top - h * 0.05, cx + w / 2, bowl + h * 0.05), 0, 180, outline=T['ink'], width=max(2, int(4 * s)), fill=T['bg'])
    d.line((cx - w / 2, top + h * 0.22, cx - w / 2, (top + bowl) / 2 + h * 0.02), fill=T['ink'], width=max(2, int(4 * s)))
    d.line((cx + w / 2, top + h * 0.22, cx + w / 2, (top + bowl) / 2 + h * 0.02), fill=T['ink'], width=max(2, int(4 * s)))
    d.chord((cx - w / 2 + 6 * s, top + h * 0.12, cx + w / 2 - 6 * s, bowl + h * 0.01), 0, 180, fill=fill)
    d.line((cx, bowl + h * 0.04, cx, by), fill=T['ink'], width=max(2, int(5 * s)))
    d.line((cx - w * 0.32, by, cx + w * 0.32, by), fill=T['ink'], width=max(2, int(5 * s)))

def _bag(d, cx, by, w, h, T, s, loud):
    d.arc((cx - w * 0.28, by - h - h * 0.45, cx + w * 0.28, by - h + h * 0.25), 180, 360, fill=T['ink'], width=max(2, int(5 * s)))
    d.rounded_rectangle((cx - w / 2, by - h, cx + w / 2, by), radius=int(14 * s), outline=T['ink'], width=max(2, int(4 * s)), fill=T['bg'])
    if loud:
        for yy in (0.25, 0.5, 0.75):
            for xx in (-0.3, -0.1, 0.1, 0.3):
                r = w * 0.06; x, y = cx + xx * w, by - h + yy * h
                d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=T['accent'])
    else:
        d.rectangle((cx - w * 0.08, by - h * 0.62, cx + w * 0.08, by - h * 0.52), fill=T['faint'])

EXP = {
    'cookie': dict(year='1975', title='쿠키 병 실험', who='Worchel·Lee·Adewole', a='10개 든 병', b='2개 든 병', res='같은 쿠키인데 2개 남은 병을\n더 갖고 싶어 했다', theory='희소성 효과 Scarcity'),
    'wine': dict(year='2008', title='와인 가격표 실험', who='Plassmann 외 (PNAS)', a='"10달러 와인"', b='"90달러 와인"', res='같은 와인인데 90달러라고 들으면\n더 맛있다고 했고 뇌 반응도 컸다', theory='가격이 경험을 바꾼다'),
    'logo': dict(year='2010', title='로고 크기 연구', who='Han·Nunes·Drèze', a='로고가 큰 가방', b='로고가 작은 가방', res='로고가 작게 들어간 가방이\n수백 달러 더 비쌌다', theory='지위 신호 Status Signaling'),
}

def exp_panel(kind, theme='light', W=440, H=640, fam='ng', s=1.0, bg=True):
    T = THEMES[theme]; e = EXP[kind]
    im = Image.new('RGBA', (W, H), T['bg'] if bg else (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((W / 2, 40 * s), e['year'], font=F('xb', int(30 * s), fam), fill=T['accent_ink'], anchor='mm')
    d.text((W / 2, 86 * s), e['title'], font=F('xb', int(38 * s), fam), fill=T['ink'], anchor='mm')
    d.text((W / 2, 128 * s), e['who'], font=F('r', int(22 * s), 'pt'), fill=T['faint'], anchor='mm')
    by = 400 * s; xa, xb = W * 0.28, W * 0.72
    if kind == 'cookie':
        _jar(d, xa, by, 130 * s, 190 * s, 10, T, s); _jar(d, xb, by, 130 * s, 190 * s, 2, T, s)
    elif kind == 'wine':
        _glass(d, xa, by, 210 * s, T, s, T['accent']); _glass(d, xb, by, 210 * s, T, s, T['accent'])
    else:
        _bag(d, xa, by, 150 * s, 150 * s, T, s, True); _bag(d, xb, by, 150 * s, 150 * s, T, s, False)
    d.text((xa, by + 34 * s), e['a'], font=F('b', int(24 * s), fam), fill=T['soft'], anchor='mm')
    d.text((xb, by + 34 * s), e['b'], font=F('xb', int(24 * s), fam), fill=T['accent_ink'], anchor='mm')
    y = by + 88 * s
    for ln in e['res'].split('\n'):
        d.text((W / 2, y), ln, font=F('b', int(26 * s), fam), fill=T['ink'], anchor='mm'); y += 38 * s
    d.text((W / 2, y + 18 * s), e['theory'], font=F('r', int(22 * s), fam), fill=T['faint'], anchor='mm')
    return im

def exp_all(theme='light', W=1400, H=760, fam='ng'):
    T = THEMES[theme]
    im = Image.new('RGB', (W, H), T['bg']); d = ImageDraw.Draw(im)
    pw = W // 3
    for i, k in enumerate(['cookie', 'wine', 'logo']):
        p = exp_panel(k, theme, pw, 680, fam, 1.0)
        im.paste(p, (i * pw, 20), p)
        if i: d.line((i * pw, 60, i * pw, 640), fill=T['hair'], width=2)
    d.text((40, H - 40), '브동산 자체 제작 그림 · 출처: Worchel et al.(1975) JPSP · Plassmann et al.(2008) PNAS · Han et al.(2010) Journal of Marketing', font=F('r', 20, fam), fill=T['faint'])
    return im

if __name__ == '__main__':
    exp_all('light').save(os.path.join(__import__('paths').WORK, 'out/chart-experiments.png'))
