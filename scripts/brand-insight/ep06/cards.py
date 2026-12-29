# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.06 카드뉴스 8장 — '코스트코 멤버십, 왜 입장료를 낼까?'."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK, SCRIPTS
sys.path.insert(0, os.path.join(SCRIPTS, 'cardnews'))
import cardkit as K, gfx06
from PIL import Image, ImageDraw, ImageEnhance
W, H, M, C = K.W, K.H, K.M, K.C
SRC = WK + '/src/commons/'; ST = WK + '/work/stills_hi/'; OUT = WK + '/cards/'
LABEL = 'BRAND INSIGHT EP.06'; N = 8
f = K.font
os.makedirs(OUT, exist_ok=True)

def photo_top(im, path, h, cx=0.5, cy=0.5, dim=0.85):
    p = K.fit(path, W, h, cx, cy); p = ImageEnhance.Brightness(p).enhance(dim); im.paste(p, (0, 0))
    g = Image.new('L', (1, 260)); [g.putpixel((0, i), int(255 * (i / 259) ** 1.4)) for i in range(260)]
    im.paste(Image.new('RGB', (W, 260), C['paper']), (0, h - 260), g.resize((W, 260)))
    t = Image.new('L', (1, 150)); [t.putpixel((0, i), int(200 * (1 - i / 149) ** 1.5)) for i in range(150)]
    im.paste(Image.new('RGB', (W, 150), C['paper']), (0, 0), t.resize((W, 150)))
def kicker(d, y, s): d.text((M, y), s, font=f('b', 30), fill=C['brass'], anchor='lm')
def save(im, i): im.save(f'{OUT}{i:02d}.png')
def chart(im, fn, y, h, s=0.78):
    ch = fn('dark', W, h, fam='pt', s=s, bg=False, title=False, src=False); im.paste(ch, (0, y), ch)
def rows(d, y, items, x2=270, step=130, big=60):
    for b, sm in items:
        d.text((M, y), b, font=f('xb', big), fill=C['brass'], anchor='lm')
        K.text(d, (M + x2, y - 18), sm, f('m', 28), C['ink_soft'], maxw=W - M - (M + x2), lh=1.35); y += step

# 1 표지
im, d = K.new(); p = K.fit(SRC + 'costco_ssf.jpg', W, H, 0.5, 0.5); p = ImageEnhance.Brightness(p).enhance(0.55); im.paste(p)
K.band(im, 760, 1260, 0.82)
t = Image.new('L', (1, 150)); [t.putpixel((0, i), int(200 * (1 - i / 149) ** 1.5)) for i in range(150)]
im.paste(Image.new('RGB', (W, 150), C['paper']), (0, 0), t.resize((W, 150))); d = ImageDraw.Draw(im)
d.text((M, 820), 'BRAND INSIGHT · 브랜드의 비밀', font=f('sb', 30), fill=C['brass'], anchor='lm')
K.text(d, (M, 880), '코스트코는 왜\n입장료를 받을까?', f('xb', 92), C['ink'], lh=1.18)
d.text((M, 1130), '멤버십 · 이중요금 · 고객 충성도', font=f('m', 30), fill=C['ink_soft'], anchor='lm')
d.text((M, 1185), '넘겨 보세요 →', font=f('b', 30), fill=C['brass_ink'], anchor='lm')
K.chrome(im, d, 1, N, LABEL, '사진: BrokenSphere, Wikimedia Commons (CC BY-SA 3.0)'); save(im, 1)

# 2 핵심 질문 + 수수료 비중
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '물건으로 벌까, 회비로 벌까')
K.text(d, (M, 190), '영업이익의\n약 절반이 회비', f('xb', 64), C['ink'], lh=1.2)
chart(im, gfx06.share, 400, 800, 0.9)
K.chrome(im, d, 2, N, LABEL, '출처: 코스트코 FY2026 10-K 요약 보도 · 비율은 브동산 계산'); save(im, 2)

# 3 숫자
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '회원이 곧 사업이다')
K.text(d, (M, 190), '8,410만 명이\n연회비를 낸다', f('xb', 64), C['ink'], lh=1.2)
rows(d, 560, [('8,410만', '유료 회원(전년 8,100만 명)'), ('92.3%', '미국·캐나다 갱신율'), ('89.8%', '전 세계 갱신율')], x2=330, step=190, big=60)
K.hline(d, 1160)
K.text(d, (M, 1200), '갱신율은 직전 7~18개월 기준, 요약 보도 인용.\n10-K 원문은 직접 열람하지 못함.', f('m', 28), C['ink_soft'], lh=1.5)
K.chrome(im, d, 3, N, LABEL, '출처: 코스트코 FY2026 실적 요약 보도'); save(im, 3)

# 4 이론
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '이론 · 이중요금 Two-part tariff')
K.text(d, (M, 190), '입장권 + 이용권,\n같은 구조', f('xb', 64), C['ink'], lh=1.2)
chart(im, gfx06.tariff, 420, 760, 0.9)
K.chrome(im, d, 4, N, LABEL, '근거: Oi(1971) QJE 85(1) · 코스트코 적용은 브동산 해석'); save(im, 4)

# 5 한국 사례
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, 'CASE · 코스트코코리아 — 연회비 인상 후')
K.text(d, (M, 190), '올렸는데\n실적은 늘었다', f('xb', 64), C['ink'], lh=1.2)
chart(im, gfx06.korea_fee, 400, 840, 0.85)
K.chrome(im, d, 5, N, LABEL, '출처: SBS Biz 2025.2.3·4.25 · 세계일보 2026.11.19'); save(im, 5)

# 6 한계
im, d = K.new(); photo_top(im, SRC + 'costco_neihu.jpg', 560, 0.5, 0.5, 0.8); d = ImageDraw.Draw(im)
kicker(d, 600, '읽을 때 조심할 것')
K.text(d, (M, 660), '이론은 틀이지\n증거가 아니다', f('xb', 60), C['ink'], lh=1.25)
K.hline(d, 840)
K.text(d, (M, 880), '오이(1971)는 독점 기업을 가정했다.\n회비가 전부 이익이라는 뜻도 아니고,\n갱신율 90%는 추정치다.\n결과와 원인은 따로 봐야 한다.', f('m', 34), C['ink_soft'], lh=1.5)
K.chrome(im, d, 6, N, LABEL, '사진: Wikimedia Commons, Costco Neihu Warehouse (CC0)'); save(im, 6)

# 7 체크리스트
im, d = K.new(); photo_top(im, ST + 'aisle_a.jpg', 500, 0.5, 0.5, 0.75); d = ImageDraw.Draw(im)
kicker(d, 540, '고정 요금을 설계하기 전에 물을 것')
yy = 620
for i, q in enumerate(['고정 요금을 내면 얻는 것이 한눈에 보이나', '사용 요금(물건값)이 약속대로 낮은가', '갱신율처럼 확인되는 숫자로 점검하나', '이미 낸 돈 때문에 계속하는 건 아닌가'], 1):
    d.text((M, yy), f'{i}', font=f('xb', 40), fill=C['brass'], anchor='lm')
    K.text(d, (M + 55, yy - 22), q, f('sb', 32), C['ink'], maxw=W - M - (M + 55), lh=1.35); yy += 130
K.chrome(im, d, 7, N, LABEL, '영상 정지 화면: Pexels(자료 화면, 코스트코 매장 아님)'); save(im, 7)

# 8 결론
im, d = K.new(); d = ImageDraw.Draw(im)
d.text((W / 2, 300), '결론', font=f('b', 34), fill=C['brass'], anchor='mm')
K.text(d, (W / 2, 380), '입장료는 가격이 아니라\n믿음을 파는 방식이다.', f('xb', 66), C['ink'], lh=1.32, anchor='ma')
K.hline(d, 700, 300, W - 300, C['hair'])
K.text(d, (W / 2, 740), '분양가도 한 번에 내는 고정 요금이다.\n입주 뒤 계속 내는 돈까지 함께 적고\n비교단지와 시세로 확인한다.', f('m', 32), C['ink_soft'], lh=1.5, anchor='ma')
d.rounded_rectangle((M, 960, W - M, 1110), radius=18, outline=C['brass'], width=3)
d.text((W / 2, 1010), '사례·이론·출처 전체 분석은', font=f('m', 32), fill=C['ink_soft'], anchor='mm')
d.text((W / 2, 1062), '브동산 웹사이트 · BRAND INSIGHT EP.06', font=f('xb', 38), fill=C['ink'], anchor='mm')
d.text((W / 2, 1170), '투자·구매 권유가 아닙니다', font=f('r', 24), fill=C['faint'], anchor='mm')
K.chrome(im, d, 8, N, LABEL); save(im, 8)
print('ok')
