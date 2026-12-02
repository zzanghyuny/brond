# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.02 그래픽 — 흑백 + 황동 #C8A45C. 사이트(light)·영상/카드(dark).
그래프는 단일 축, 회색(맥락) + 황동(강조) 두 색, 모든 막대에 직접 라벨."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from PIL import Image, ImageDraw
from gfx import F, ease
from paths import WORK

TH = {
    'light': dict(bg='#FFFFFF', ink='#111111', soft='#555555', faint='#8A8A8A', hair='#E3E3E3', bar='#5E5E5E', bar2='#D9D9D9', accent='#C8A45C', accent_ink='#8C6E2E', on_bar='#FFFFFF'),
    'dark': dict(bg='#080809', ink='#F4F1EA', soft='#B9B5AC', faint='#96948E', hair='#2A2A2D', bar='#6E6B64', bar2='#2C2B29', accent='#C8A45C', accent_ink='#D9BC7E', on_bar='#080809'),
}
SALES = [('2021', '2~12월(10개월)', 6700), ('2022', '1~12월', 9509), ('2023', '1월 1일~12월 2일', 10041)]


def _canvas(theme, W, H, bg):
    T = TH[theme]
    im = Image.new('RGBA', (W, H), T['bg'] if bg else (0, 0, 0, 0))
    return T, im, ImageDraw.Draw(im)


def floor_chart(theme='light', W=1400, H=760, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    """영업면적 중 매장 면적 비중: 더현대 서울 51% vs 현대백화점 15개 점포 평균 65% (100% 가로 막대 2개)."""
    T, im, d = _canvas(theme, W, H, bg)
    L, R = int(70 * s), int(70 * s); y = int(60 * s)
    if title:
        d.text((L, y), '팔 자리를 절반으로 줄였다', font=F('xb', int(48 * s), fam), fill=T['ink']); y += int(70 * s)
        d.text((L, y), '영업면적 가운데 매장(판매) 면적이 차지하는 비중', font=F('r', int(28 * s), fam), fill=T['soft']); y += int(90 * s)
    else:
        y += int(20 * s)
    bw = W - L - R; bh = int(96 * s)
    rows = [('더현대 서울 (2021)', 51, True), ('현대백화점 15개 점포 평균', 65, False)]
    for i, (name, pct, hi) in enumerate(rows):
        p = ease(prog * 2 - i * 0.5) if prog < 1 else 1.0
        d.text((L, y), name, font=F('b', int(32 * s), fam), fill=T['ink']); y += int(52 * s)
        d.rounded_rectangle((L, y, L + bw, y + bh), radius=int(10 * s), fill=T['bar2'])
        x1 = L + bw * pct / 100 * p
        if x1 > L + 12:
            d.rounded_rectangle((L, y, x1, y + bh), radius=int(10 * s), fill=T['accent'] if hi else T['bar'])
        if p > 0.9:
            d.text((L + int(26 * s), y + bh / 2), f'매장 {pct}%', font=F('xb', int(40 * s), fam), fill=T['on_bar'] if hi or theme == 'light' else T['ink'], anchor='lm')
            rest = '실내 정원·휴식 공간' if hi else '그 밖의 공간'
            d.text((L + bw - int(26 * s), y + bh / 2), f'{rest} {100 - pct}%', font=F('b', int(30 * s), fam), fill=T['ink'] if hi or theme == 'dark' else T['soft'], anchor='rm')
        y += bh + int(56 * s)
    if src:
        d.text((L, H - int(70 * s)), '출처: 현대백화점(2021.2) — 영업면적 89,100m² 중 매장 45,527m². 5층 실내 정원 3,300m².', font=F('r', int(23 * s), fam), fill=T['faint'])
        d.text((L, H - int(38 * s)), '브동산 자체 제작', font=F('r', int(23 * s), fam), fill=T['faint'])
    return im


def sales_chart(theme='light', W=1400, H=860, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    """더현대 서울 매출(억원) 막대 3개 + 1조원 기준선. 축 하나."""
    T, im, d = _canvas(theme, W, H, bg)
    L, R = int(110 * s), int(60 * s)
    top = int(200 * s if title else 70 * s); bot = int(190 * s)
    if title:
        d.text((L - int(40 * s), int(50 * s)), '문 연 지 33개월, 연매출 1조원', font=F('xb', int(48 * s), fam), fill=T['ink'])
        d.text((L - int(40 * s), int(118 * s)), '더현대 서울 연도별 매출(억원) · 국내 백화점 최단 기록', font=F('r', int(28 * s), fam), fill=T['soft'])
    ph = H - top - bot; pw = W - L - R; vmax = 12000
    for g in (0, 4000, 8000, 12000):
        yy = top + ph - ph * g / vmax
        d.line((L, yy, W - R, yy), fill=T['hair'], width=max(1, int(2 * s)))
        d.text((L - int(14 * s), yy), f'{g:,}', font=F('r', int(23 * s), fam), fill=T['faint'], anchor='rm')
    yy = top + ph - ph * 10000 / vmax
    x = L
    while x < W - R:
        d.line((x, yy, min(x + int(18 * s), W - R), yy), fill=T['accent'], width=max(2, int(3 * s))); x += int(30 * s)
    d.text((W - R, yy - int(12 * s)), '1조원', font=F('b', int(26 * s), fam), fill=T['accent_ink'], anchor='rd')
    n = len(SALES); slot = pw / n; bw = slot * 0.5
    for i, (yr, per, v) in enumerate(SALES):
        p = ease(prog * n - i * 0.7) if prog < 1 else 1.0
        x0 = L + slot * i + (slot - bw) / 2; x1 = x0 + bw
        hgt = ph * v / vmax * p; y0 = top + ph - hgt
        hi = i == n - 1
        col = T['accent'] if hi else T['bar']
        if hgt > 2:
            r = int(8 * s)
            d.rounded_rectangle((x0, y0, x1, top + ph), radius=r, fill=col)
            d.rectangle((x0, top + ph - r, x1, top + ph), fill=col)
        if p > 0.95:
            lab = f'{v:,}억' if v < 10000 else '1조 41억'
            d.text(((x0 + x1) / 2, y0 - int(14 * s)), lab, font=F('xb', int(34 * s), fam), fill=T['accent_ink'] if hi else T['ink'], anchor='md')
        d.text(((x0 + x1) / 2, top + ph + int(38 * s)), yr, font=F('b', int(30 * s), fam), fill=T['ink'], anchor='mm')
        d.text(((x0 + x1) / 2, top + ph + int(80 * s)), per, font=F('r', int(24 * s), fam), fill=T['soft'], anchor='mm')
    if src:
        d.text((L - int(40 * s), H - int(56 * s)), '출처: 현대백화점 발표(뉴시스·더팩트 2023.12.3). 2021년은 개점(2.26) 이후, 2023년은 12월 2일까지 누적. 브동산 자체 제작', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im


def ladder(theme='light', W=1400, H=860, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    """경험 경제의 가치 사다리(Pine & Gilmore 1998). 숫자는 확인된 앞 두 단계만."""
    T, im, d = _canvas(theme, W, H, bg)
    L = int(70 * s)
    if title:
        d.text((L, int(50 * s)), '같은 커피, 네 가지 값', font=F('xb', int(48 * s), fam), fill=T['ink'])
        d.text((L, int(118 * s)), '경험 경제(Experience Economy) — 파인·길모어(1998)', font=F('r', int(28 * s), fam), fill=T['soft'])
    steps = [('상품', 'Commodity', '원두', '한 잔에 1~2센트'), ('제품', 'Goods', '포장 원두', '한 잔에 5~25센트'),
             ('서비스', 'Services', '카페에서 내린 커피', '수고에 값을 낸다'), ('경험', 'Experiences', '머물고 기억하는 곳', '기억에 값을 낸다')]
    base = H - int(150 * s) if src else H - int(70 * s); top = int(210 * s if title else 60 * s)
    n = 4; gap = int(18 * s); sw = (W - 2 * L - gap * (n - 1)) / n
    for i, (ko, en, what, price) in enumerate(steps):
        p = ease(prog * n - i * 0.8) if prog < 1 else 1.0
        if p <= 0: continue
        h = (base - top) * (0.46 + 0.18 * i)
        x0 = L + i * (sw + gap); y0 = base - h * p
        hi = i == n - 1
        d.rounded_rectangle((x0, y0, x0 + sw, base), radius=int(12 * s), fill=T['accent'] if hi else (T['bar2'] if theme == 'light' else T['bar2']), outline=None if hi else T['bar'], width=max(1, int(2 * s)))
        tc = T['on_bar'] if hi and theme == 'light' else (T['bg'] if hi else T['ink'])
        if p > 0.9:
            d.text((x0 + int(24 * s), y0 + int(28 * s)), ko, font=F('xb', int(46 * s), fam), fill=tc)
            d.text((x0 + int(24 * s), y0 + int(88 * s)), en, font=F('b', int(24 * s), fam), fill=tc if hi else T['soft'])
            d.text((x0 + int(24 * s), y0 + int(140 * s)), what, font=F('b', int(26 * s), fam), fill=tc)
            d.text((x0 + int(24 * s), y0 + int(178 * s)), price, font=F('xb' if i < 2 else 'r', int(26 * s), fam), fill=(T['accent_ink'] if not hi else tc) if i < 2 else (tc if hi else T['soft']))
    if src:
        d.text((L, H - int(90 * s)), '출처: Pine & Gilmore, “Welcome to the Experience Economy”, HBR 1998 · 책 1장. 숫자는 원문에 있는 앞 두 단계만 적었다.', font=F('r', int(22 * s), fam), fill=T['faint'])
        d.text((L, H - int(56 * s)), '브동산 자체 제작', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im


def sor(theme='light', W=1400, H=760, prog=1.0, fam='ng', s=1.0, bg=True, title=True, src=True):
    """자극 → 감정 → 행동 (Mehrabian & Russell 1974, Donovan & Rossiter 1982)."""
    T, im, d = _canvas(theme, W, H, bg)
    L = int(70 * s)
    if title:
        d.text((L, int(50 * s)), '공간 → 감정 → 행동', font=F('xb', int(48 * s), fam), fill=T['ink'])
        d.text((L, int(118 * s)), '자극-유기체-반응(S-O-R) 모형', font=F('r', int(28 * s), fam), fill=T['soft'])
    boxes = [('자극', 'Stimulus', ['빛 · 소리 · 향', '동선 · 높은 천장', '전시 · 정원']),
             ('감정', 'Organism', ['즐거움 Pleasure', '각성 Arousal', '지배감 Dominance']),
             ('행동', 'Response', ['더 오래 머문다', '더 쓴다', '다시 온다'])]
    top = int(220 * s if title else 70 * s); bh = int(380 * s)
    n = 3; aw = int(90 * s); bw = (W - 2 * L - aw * (n - 1)) / n
    for i, (ko, en, items) in enumerate(boxes):
        p = ease(prog * n - i * 0.8) if prog < 1 else 1.0
        if p <= 0: continue
        x0 = L + i * (bw + aw); hi = i == n - 1
        a = int(255 * p)
        d.rounded_rectangle((x0, top, x0 + bw, top + bh), radius=int(16 * s), fill=T['bg'] if bg else None, outline=T['accent'] if hi else T['bar'], width=max(2, int(4 * s)))
        d.text((x0 + int(30 * s), top + int(34 * s)), ko, font=F('xb', int(54 * s), fam), fill=T['accent_ink'] if hi else T['ink'])
        d.text((x0 + int(30 * s), top + int(104 * s)), en, font=F('b', int(26 * s), fam), fill=T['soft'])
        yy = top + int(170 * s)
        for it in items:
            d.text((x0 + int(30 * s), yy), it, font=F('b', int(30 * s), fam), fill=T['ink']); yy += int(58 * s)
        if i < n - 1 and p > 0.6:
            ax = x0 + bw + int(14 * s); ay = top + bh / 2
            d.line((ax, ay, ax + aw - int(28 * s), ay), fill=T['accent'], width=max(3, int(5 * s)))
            d.polygon([(ax + aw - int(28 * s), ay - int(14 * s)), (ax + aw - int(28 * s), ay + int(14 * s)), (ax + aw - int(8 * s), ay)], fill=T['accent'])
    if src:
        d.text((L, H - int(90 * s)), '근거: Mehrabian & Russell(1974) — 환경 자극이 감정을 거쳐 접근·회피 행동을 낳는다', font=F('r', int(22 * s), fam), fill=T['faint'])
        d.text((L, H - int(56 * s)), 'Donovan & Rossiter(1982) — 매장에서 느낀 즐거움이 머문 시간·지출·재방문 의향과 이어진다 · 브동산 자체 제작', font=F('r', int(22 * s), fam), fill=T['faint'])
    return im


if __name__ == '__main__':
    out = os.path.join(WORK, 'site')
    os.makedirs(out, exist_ok=True)
    floor_chart('light', H=740).convert('RGB').save(f'{out}/chart-floor.png')
    sales_chart('light').convert('RGB').save(f'{out}/chart-sales.png')
    ladder('light').convert('RGB').save(f'{out}/diagram-ladder.png')
    sor('light').convert('RGB').save(f'{out}/diagram-sor.png')
    for nm, fn in [('floor', floor_chart), ('sales', sales_chart), ('ladder', ladder), ('sor', sor)]:
        fn('dark', 1920, 1080, fam='pt', s=1.3).convert('RGB').save(os.path.join(WORK, 'work', f'dark-{nm}.png'))
    print('ok')
