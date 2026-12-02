# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.02 카드뉴스 8장 — '매장이 미술관이 되는 이유'. cardkit(1080×1350, dark)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK, SCRIPTS
sys.path.insert(0, os.path.join(SCRIPTS, 'cardnews'))
import cardkit as K, gfx02
from PIL import Image, ImageDraw, ImageEnhance
W, H, M, C = K.W, K.H, K.M, K.C
SRC = WK + '/src/commons/'; ST = WK + '/work/stills/'; OUT = WK + '/cards/'
LABEL = 'BRAND INSIGHT EP.02'; N = 8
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

# 1 표지
im, d = K.new(); p = K.fit(SRC + 'apple_mbs.jpg', W, H, 0.4, 0.5); p = ImageEnhance.Brightness(p).enhance(0.6); im.paste(p)
K.band(im, 760, 1260, 0.82)
t = Image.new('L', (1, 150)); [t.putpixel((0, i), int(200 * (1 - i / 149) ** 1.5)) for i in range(150)]
im.paste(Image.new('RGB', (W, 150), C['paper']), (0, 0), t.resize((W, 150))); d = ImageDraw.Draw(im)
d.text((M, 820), 'BRAND INSIGHT · 브랜드의 비밀', font=f('sb', 30), fill=C['brass'], anchor='lm')
K.text(d, (M, 880), '브랜드는 왜 매장을\n미술관처럼 만들까?', f('xb', 88), C['ink'], lh=1.18)
d.text((M, 1130), '더현대 서울 · 프라다 · 애플 · 젠틀몬스터 · b8ta', font=f('m', 32), fill=C['ink_soft'], anchor='lm')
d.text((M, 1185), '넘겨 보세요 →', font=f('b', 30), fill=C['brass_ink'], anchor='lm')
K.chrome(im, d, 1, N, LABEL, '사진: Diego Delso(delso.photo), Wikimedia Commons (CC BY-SA 4.0)'); save(im, 1)

# 2 질문
im, d = K.new(); photo_top(im, ST + 'online_a.jpg', 560, 0.5, 0.5, 0.8); d = ImageDraw.Draw(im)
kicker(d, 600, '물건은 화면에서 산다')
d.text((M, 690), '272조원', font=f('xb', 96), fill=C['brass'], anchor='lm')
d.text((M, 780), '2025 국내 온라인쇼핑 거래액 · 증가율 4.9%는 역대 최저', font=f('m', 30), fill=C['ink_soft'], anchor='lm')
K.hline(d, 850)
K.text(d, (M, 900), '그런데 브랜드는 매장을\n미술관처럼, 공원처럼, 광장처럼\n만든다. 팔 자리를 줄여 가면서.', f('b', 50), C['ink'], lh=1.4)
K.chrome(im, d, 2, N, LABEL, '출처: 국가데이터처(2026.2.2) · 영상 정지 화면: Pexels(자료 화면)'); save(im, 2)

# 3 더현대 서울 — 면적
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, 'CASE A · 더현대 서울')
K.text(d, (M, 190), '팔 자리를\n절반으로 줄였다', f('xb', 64), C['ink'], lh=1.2)
chart(im, gfx02.floor_chart, 400, 560, s=0.95)
K.text(d, (M, 1000), '영업면적 89,100㎡ 중 매장 45,527㎡.\n5층엔 나무 30여 그루, 3,300㎡ 실내 정원.', f('m', 34), C['ink_soft'], lh=1.5)
K.chrome(im, d, 3, N, LABEL, '출처: 현대백화점(2021.2) · 브동산 자체 제작'); save(im, 3)

# 4 더현대 서울 — 결과
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, 'CASE A · 결과')
K.text(d, (M, 190), '33개월 만에\n연매출 1조원', f('xb', 64), C['ink'], lh=1.2)
chart(im, gfx02.sales_chart, 380, 640, s=0.85)
K.text(d, (M, 1060), '국내 백화점 최단 기록 · 이틀에 한 번꼴 팝업 · 2년 반 만에 방문 1억 명', f('m', 28), C['ink_soft'], maxw=W - 2 * M, lh=1.45)
K.chrome(im, d, 4, N, LABEL, '출처: 현대백화점 발표(뉴시스·더팩트 2023.12.3) · 2023년은 12월 2일까지'); save(im, 4)

# 5 프라다 · 애플
im, d = K.new(); photo_top(im, SRC + 'prada_aoyama.jpg', 560, 1.0, 0.3, 0.85); d = ImageDraw.Draw(im)
kicker(d, 600, 'CASE B·C · 프라다와 애플')
y = 680
for big, small in [('2001', '프라다 뉴욕 에피센터 · 옛 구겐하임 미술관 자리, 펼치면 무대'), ('2003', '프라다 도쿄 아오야마 · 건물 전체가 유리 조각'), ('495개', '애플 매장 전체 무료 수업(2017) · “현대판 타운 스퀘어”')]:
    d.text((M, y), big, font=f('xb', 60), fill=C['brass'], anchor='lm')
    K.text(d, (M + 250, y - 20), small, f('m', 28), C['ink_soft'], maxw=W - M - (M + 250), lh=1.35); y += 130
K.hline(d, y)
K.text(d, (M, y + 40), '“쇼핑은 아마도 마지막 남은 공공 활동” — 렘 콜하스', f('sb', 32), C['ink'], maxw=W - 2 * M, lh=1.45)
K.chrome(im, d, 5, N, LABEL, '출처: Prada·OMA·Apple Newsroom · 사진: Facial expression (CC BY-SA 4.0)'); save(im, 5)

# 6 이론
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '핵심 이론')
K.text(d, (M, 190), '공간이 지갑을\n여는 순서', f('xb', 64), C['ink'], lh=1.2)
y = 430
for big, small in [('① 자극', '빛 · 소리 · 향 · 높은 천장 · 정원'), ('② 감정', '즐거움 · 각성 — Mehrabian & Russell(1974)'), ('③ 행동', '더 머물고, 더 쓰고, 다시 온다 — Donovan & Rossiter(1982)')]:
    d.text((M, y), big, font=f('xb', 56), fill=C['brass'], anchor='lm')
    K.text(d, (M + 260, y - 18), small, f('m', 28), C['ink_soft'], maxw=W - M - (M + 260), lh=1.35); y += 140
K.hline(d, 880)
K.text(d, (M, 920), '경험 경제(Pine & Gilmore 1998)\n원두 한 잔 1~2센트 → 포장 원두 5~25센트\n→ 카페 서비스 → 기억에 남는 경험', f('m', 32), C['ink'], lh=1.5)
K.chrome(im, d, 6, N, LABEL, 'Kotler(1973) 점포 분위기 · Bitner(1992) 서비스스케이프'); save(im, 6)

# 7 한계
im, d = K.new(); photo_top(im, ST + 'neon_a.jpg', 500, 0.5, 0.5, 0.8); d = ImageDraw.Draw(im)
kicker(d, 540, '한계 · 공간이 매출을 보장하진 않는다')
y = 620
for big, small in [('−24.3%', '젠틀몬스터 운영사 2025 영업이익 (매출 −2.1%)'), ('2022', 'b8ta 미국 매장 전부 폐점 · 방문객 최대 −98%')]:
    d.text((M, y), big, font=f('xb', 60), fill=C['brass'], anchor='lm')
    K.text(d, (M + 270, y - 18), small, f('m', 28), C['ink_soft'], maxw=W - M - (M + 270), lh=1.35); y += 120
K.hline(d, y)
d.text((M, y + 50), '공간에 돈 쓰기 전에 물을 것', font=f('b', 32), fill=C['brass'], anchor='lm')
yy = y + 110
for i, q in enumerate(['사러 말고 하러 올 일이 있나', '다시 올 이유를 계속 바꿀 수 있나', '방문이 줄어도 버틸 비용 구조인가'], 1):
    d.text((M, yy), f'{i}', font=f('xb', 38), fill=C['brass'], anchor='lm')
    d.text((M + 50, yy), q, font=f('sb', 33), fill=C['ink'], anchor='lm'); yy += 66
K.chrome(im, d, 7, N, LABEL, '출처: 딜사이트 2026.7 · Modern Retail 2022.3 · 영상: Pexels(자료 화면, 젠틀몬스터 아님)'); save(im, 7)

# 8 결론
im, d = K.new(); d = ImageDraw.Draw(im)
d.text((W / 2, 300), '결론', font=f('b', 34), fill=C['brass'], anchor='mm')
K.text(d, (W / 2, 380), '물건이 아니라\n머물 이유를 판다.', f('xb', 74), C['ink'], lh=1.32, anchor='ma')
K.hline(d, 640, 300, W - 300, C['hair'])
K.text(d, (W / 2, 690), '견본주택도 같은 원리.\n연출을 걷어 내고 기본형 평면과\n실제 마감재를 따로 볼 것.', f('m', 36), C['ink_soft'], lh=1.5, anchor='ma')
d.rounded_rectangle((M, 960, W - M, 1110), radius=18, outline=C['brass'], width=3)
d.text((W / 2, 1010), '사례·이론·데이터 전체 분석은', font=f('m', 32), fill=C['ink_soft'], anchor='mm')
d.text((W / 2, 1062), '브동산 웹사이트 · BRAND INSIGHT EP.02', font=f('xb', 38), fill=C['ink'], anchor='mm')
d.text((W / 2, 1170), '투자·구매 권유가 아닙니다', font=f('r', 24), fill=C['faint'], anchor='mm')
K.chrome(im, d, 8, N, LABEL); save(im, 8)
print('ok')
