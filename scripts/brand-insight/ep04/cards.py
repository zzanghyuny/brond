# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.04 카드뉴스 8장 — '물건값일까, 이름값일까'. cardkit(1080×1350, dark)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK, SCRIPTS
sys.path.insert(0, os.path.join(SCRIPTS, 'cardnews'))
import cardkit as K, gfx04
from PIL import Image, ImageDraw, ImageEnhance
W, H, M, C = K.W, K.H, K.M, K.C
SRC = WK + '/src/commons/'; OUT = WK + '/cards/'
LABEL = 'BRAND INSIGHT EP.04'; N = 8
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
def chart(im, fn, y, h, s):
    ch = fn('dark', W, h, fam='pt', s=s, bg=False, title=False, src=False); im.paste(ch, (0, y), ch)

# 1 표지
im, d = K.new(); p = K.fit(SRC + 'apple_mbs.jpg', W, H, 0.5, 0.5); p = ImageEnhance.Brightness(p).enhance(0.6); im.paste(p)
K.band(im, 760, 1260, 0.82)
t = Image.new('L', (1, 150)); [t.putpixel((0, i), int(200 * (1 - i / 149) ** 1.5)) for i in range(150)]
im.paste(Image.new('RGB', (W, 150), C['paper']), (0, 0), t.resize((W, 150))); d = ImageDraw.Draw(im)
d.text((M, 820), 'BRAND INSIGHT · 브랜드의 비밀', font=f('sb', 30), fill=C['brass'], anchor='lm')
K.text(d, (M, 880), '물건값일까,\n이름값일까?', f('xb', 100), C['ink'], lh=1.18)
d.text((M, 1130), '애플 · 나이키로 보는 브랜드 자산', font=f('m', 30), fill=C['ink_soft'], anchor='lm')
d.text((M, 1185), '넘겨 보세요 →', font=f('b', 30), fill=C['brass_ink'], anchor='lm')
K.chrome(im, d, 1, N, LABEL, '사진: Diego Delso (delso.photo), Wikimedia Commons, CC BY-SA 4.0'); save(im, 1)

# 2 이름값이란
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '핵심 질문')
K.text(d, (M, 190), '우리가 내는 돈에는\n무엇이 들어 있을까', f('xb', 64), C['ink'], lh=1.2)
for i, (a, b) in enumerate([('기능', '성능·품질·내구성'), ('믿음', '이 브랜드라면 괜찮을 것이라는 기대'), ('익숙함', '써 본 경험과 바꾸기 번거로운 습관'), ('상징', '나를 표현하고 소속을 보여 주는 의미')]):
    y = 480 + i * 150
    d.text((M, y), a, font=f('xb', 54), fill=C['brass'], anchor='lm')
    K.text(d, (M + 250, y - 20), b, f('m', 30), C['ink_soft'], maxw=W - 2 * M - 250, lh=1.35)
K.hline(d, 1120)
K.text(d, (M, 1160), '이 전체를 묶어 이름값, 브랜드 자산이라고 부른다.', f('m', 30), C['ink_soft'], lh=1.5)
K.chrome(im, d, 2, N, LABEL, '개념: Keller(1993), Aaker(1996) · 브동산 정리'); save(im, 2)

# 3 인터브랜드
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '같은 해, 엇갈린 브랜드 가치')
K.text(d, (M, 190), '애플은 올랐고\n나이키는 약 35% 내렸다', f('xb', 60), C['ink'], lh=1.2)
chart(im, gfx04.interbrand, 440, 620, 1.0)
K.text(d, (M, 1120), '유명하다고 가격과 가치가 저절로 지켜지지 않는다.\n전년 대비 평가액 변화이며 매출 변화율이 아니다.', f('m', 30), C['ink_soft'], lh=1.5)
K.chrome(im, d, 3, N, LABEL, '출처: Interbrand Best Global Brands 2026 (2026.10 공개)'); save(im, 3)

# 4 애플
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, 'CASE A · 애플 — 전환비용')
K.text(d, (M, 190), '일상 전체가 이어지면\n옮기기 어려워진다', f('xb', 60), C['ink'], lh=1.2)
chart(im, gfx04.margins, 440, 520, 1.0)
K.text(d, (M, 1010), '맥·아이패드·워치로 이어진 사용 경험은\n사진, 파일, 사용 습관의 전환비용을 만든다.', f('m', 30), C['ink_soft'], lh=1.5)
K.text(d, (M, 1130), '다만 서비스·제품의 원가 구조가 달라\n이익률 격차를 브랜드 효과로 읽을 수는 없다.', f('m', 28), C['faint'], lh=1.5)
K.chrome(im, d, 4, N, LABEL, '출처: Apple FY2026 Form 10-K (2026.9.26 마감)'); save(im, 4)

# 5 나이키
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, 'CASE B · 나이키 — 이름값의 유지비')
K.text(d, (M, 190), '쓰는 돈은 늘었는데\n이익률은 내려갔다', f('xb', 60), C['ink'], lh=1.2)
chart(im, gfx04.nike, 420, 640, 0.92)
K.text(d, (M, 1130), '이름값은 한 번 만들고 끝나는 자산이 아니다.\n이익률에는 원가·할인·환율도 섞여 있다.', f('m', 30), C['ink_soft'], lh=1.5)
K.chrome(im, d, 5, N, LABEL, '출처: NIKE FY2026 Form 10-K (회계연도 5.31 마감)'); save(im, 5)

# 6 이론
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '이론 · Keller(1993) · Aaker(1996)')
K.text(d, (M, 190), '브랜드 자산은\n다섯 범주로 잰다', f('xb', 64), C['ink'], lh=1.2)
chart(im, gfx04.five, 430, 760, 1.0)
K.chrome(im, d, 6, N, LABEL, 'Aaker(1996) California Management Review 38(3) · 인과관계·가중치 도표가 아님'); save(im, 6)

# 7 아파트
im, d = K.new(); photo_top(im, SRC + 'manhattan.jpg', 380, 0.5, 0.4, 0.55); d = ImageDraw.Draw(im)
kicker(d, 420, '아파트라면?')
K.text(d, (M, 470), '이름값만 따로\n떼기 어렵다', f('xb', 60), C['ink'], lh=1.2)
chart(im, gfx04.apt, 700, 540, 0.82)
K.chrome(im, d, 7, N, LABEL, '브동산 설명용 개념도 · 이미지: Pexels 영상 캡처(자료 화면)'); save(im, 7)

# 8 결론
im, d = K.new(); d = ImageDraw.Draw(im)
d.text((W / 2, 300), '결론', font=f('b', 34), fill=C['brass'], anchor='mm')
K.text(d, (W / 2, 380), '이름값은 가격표가 아니라\n다시 선택할 이유다.', f('xb', 66), C['ink'], lh=1.32, anchor='ma')
K.hline(d, 700, 300, W - 300, C['hair'])
K.text(d, (W / 2, 740), '분양할 때는 브랜드가 기대를 만들지만,\n다음 분양의 신뢰는 살아 본 사람의 경험이 정한다.', f('m', 32), C['ink_soft'], lh=1.5, anchor='ma')
d.rounded_rectangle((M, 960, W - M, 1110), radius=18, outline=C['brass'], width=3)
d.text((W / 2, 1010), '사례·이론·출처 전체 분석은', font=f('m', 32), fill=C['ink_soft'], anchor='mm')
d.text((W / 2, 1062), '브동산 웹사이트 · BRAND INSIGHT EP.04', font=f('xb', 38), fill=C['ink'], anchor='mm')
d.text((W / 2, 1170), '투자·구매 권유가 아닙니다', font=f('r', 24), fill=C['faint'], anchor='mm')
K.chrome(im, d, 8, N, LABEL); save(im, 8)
print('ok')
