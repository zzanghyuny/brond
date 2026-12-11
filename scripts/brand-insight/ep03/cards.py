# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.03 카드뉴스 8장 — '로고를 숨기는 이유'. cardkit(1080×1350, dark)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK, SCRIPTS
sys.path.insert(0, os.path.join(SCRIPTS, 'cardnews'))
import cardkit as K, gfx03
from PIL import Image, ImageDraw, ImageEnhance
W, H, M, C = K.W, K.H, K.M, K.C
SRC = WK + '/src/commons/'; ST = WK + '/work/stills/'; OUT = WK + '/cards/'
LABEL = 'BRAND INSIGHT EP.03'; N = 8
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
    return y

# 1 표지
im, d = K.new(); p = K.fit(ST + 'sun_a.jpg', W, H, 0.6, 0.5); p = ImageEnhance.Brightness(p).enhance(0.6); im.paste(p)
K.band(im, 760, 1260, 0.82)
t = Image.new('L', (1, 150)); [t.putpixel((0, i), int(200 * (1 - i / 149) ** 1.5)) for i in range(150)]
im.paste(Image.new('RGB', (W, 150), C['paper']), (0, 0), t.resize((W, 150))); d = ImageDraw.Draw(im)
d.text((M, 820), 'BRAND INSIGHT · 브랜드의 비밀', font=f('sb', 30), fill=C['brass'], anchor='lm')
K.text(d, (M, 880), '진짜 부자는 왜\n로고를 숨길까?', f('xb', 92), C['ink'], lh=1.18)
d.text((M, 1130), '보테가 베네타 · 로로피아나 · 쿠치넬리 · 구찌', font=f('m', 32), fill=C['ink_soft'], anchor='lm')
d.text((M, 1185), '넘겨 보세요 →', font=f('b', 30), fill=C['brass_ink'], anchor='lm')
K.chrome(im, d, 1, N, LABEL, '영상 정지 화면: Pexels(자료 화면)'); save(im, 1)

# 2 데이터
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '가격대별 로고가 보이는 선글라스')
K.text(d, (M, 190), '비쌀수록 커지다가\n꼭대기에서 꺾였다', f('xb', 64), C['ink'], lh=1.2)
chart(im, gfx03.sunglasses, 400, 620, s=0.92)
K.text(d, (M, 1060), '50달러 미만 21% · 100~300달러 84% · 500달러 초과 30%', f('m', 30), C['ink_soft'], maxw=W - 2 * M, lh=1.45)
K.chrome(im, d, 2, N, LABEL, '출처: Berger & Ward(2010) Journal of Consumer Research 37(4) · 브동산 자체 제작'); save(im, 2)

# 3 보테가 베네타
im, d = K.new(); photo_top(im, ST + 'weave_a.jpg', 560, 0.5, 0.5, 0.85); d = ImageDraw.Draw(im)
kicker(d, 600, 'CASE A · 보테가 베네타')
K.text(d, (M, 660), '“당신의 이니셜만으로\n충분할 때”', f('xb', 60), C['ink'], lh=1.25)
K.hline(d, 860)
K.text(d, (M, 900), '가죽 끈을 엮는 인트레치아토 직조가\n로고 대신 이름이 됐다.\n로고는 안쪽에 작게.', f('m', 36), C['ink_soft'], lh=1.5)
K.chrome(im, d, 3, N, LABEL, '1970년대 광고 문구 · 영상 정지 화면: Pexels(자료 화면, 해당 브랜드 제품 아님)'); save(im, 3)

# 4 로로피아나
im, d = K.new(); photo_top(im, SRC + 'vicuna.jpg', 560, 0.5, 0.45, 0.85); d = ImageDraw.Draw(im)
kicker(d, 600, 'CASE B · 로로피아나 — 소재가 곧 이름')
y = rows(d, 690, [('20억 유로', 'LVMH가 지분 80%를 산 값(2013.7)'), ('3배+', '그해 예상 매출 7억 유로 대비 회사 가치'), ('85%', '직영점·숍인숍에서 나온 매출')], x2=300)
K.chrome(im, d, 4, N, LABEL, '출처: LVMH·AP·Reuters 2013.7.8 · 사진: Dabit100 / David Torres Costa (CC BY-SA 3.0)'); save(im, 4)

# 5 쿠치넬리 vs 구찌
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, 'CASE C·D · 조용함은 만능이 아니다')
K.text(d, (M, 190), '같은 ‘조용함’,\n다른 결과', f('xb', 64), C['ink'], lh=1.2)
chart(im, gfx03.index_chart, 400, 600, s=0.88)
K.text(d, (M, 1040), '쿠치넬리 2025 매출 14억800만 유로(+53%)\n구찌 59억9,200만 유로(−43%) · 2022년 대비', f('m', 30), C['ink_soft'], maxw=W - 2 * M, lh=1.45)
K.chrome(im, d, 5, N, LABEL, '출처: Brunello Cucinelli·Kering 실적 발표 · 규모가 달라 방향만 비교'); save(im, 5)

# 6 이론
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '핵심 이론')
K.text(d, (M, 190), '신호를 끈 게 아니라\n받는 사람을 바꿨다', f('xb', 64), C['ink'], lh=1.2)
y = rows(d, 450, [('과시', '부를 보이려는 소비 — 베블런(1899)'), ('안목', '알아보는 눈 = 문화자본 — 부르디외(1979)'), ('미묘함', '내부자는 아는 사람만 읽는 신호를 고른다 — 버거·워드(2010)')], x2=230, step=140, big=56)
K.hline(d, 900)
K.text(d, (M, 940), '대가: 남들은 싼 물건으로 착각한다.\n그 위험을 감수할 만큼 ‘아는 사람’이 있어야 한다.', f('m', 32), C['ink'], lh=1.5)
K.chrome(im, d, 6, N, LABEL, 'Veblen(1899) · Bourdieu(1979) · Berger & Ward(2010)'); save(im, 6)

# 7 체크리스트
im, d = K.new(); photo_top(im, ST + 'tailor_a.jpg', 500, 0.5, 0.5, 0.8); d = ImageDraw.Draw(im)
kicker(d, 540, '로고를 줄이기 전에 물을 것')
yy = 620
for i, q in enumerate(['고객은 알아봐 주길 원하나, 아는 사람끼리 알아보길 원하나', '로고 없이 알아볼 표지(형태·소재·색)가 있나', '싼 것으로 착각될 위험을 품질·유통이 막아 주나', '오랜 정체성과 이어지나, 유행을 따라가나'], 1):
    d.text((M, yy), f'{i}', font=f('xb', 40), fill=C['brass'], anchor='lm')
    K.text(d, (M + 55, yy - 22), q, f('sb', 32), C['ink'], maxw=W - M - (M + 55), lh=1.35); yy += 130
K.chrome(im, d, 7, N, LABEL, '영상 정지 화면: Pexels(자료 화면)'); save(im, 7)

# 8 결론
im, d = K.new(); d = ImageDraw.Draw(im)
d.text((W / 2, 300), '결론', font=f('b', 34), fill=C['brass'], anchor='mm')
K.text(d, (W / 2, 380), '로고는 눈길을 끌고,\n값은 로고를 떼고도\n남는 것이 정한다.', f('xb', 70), C['ink'], lh=1.32, anchor='ma')
K.hline(d, 700, 300, W - 300, C['hair'])
K.text(d, (W / 2, 740), '한남더힐·나인원한남엔 건설사 브랜드가 없다.\n꼭대기에선 어디에, 누가 사는지가 이름이 된다.', f('m', 32), C['ink_soft'], lh=1.5, anchor='ma')
d.rounded_rectangle((M, 960, W - M, 1110), radius=18, outline=C['brass'], width=3)
d.text((W / 2, 1010), '사례·이론·데이터 전체 분석은', font=f('m', 32), fill=C['ink_soft'], anchor='mm')
d.text((W / 2, 1062), '브동산 웹사이트 · BRAND INSIGHT EP.03', font=f('xb', 38), fill=C['ink'], anchor='mm')
d.text((W / 2, 1170), '투자·구매 권유가 아닙니다', font=f('r', 24), fill=C['faint'], anchor='mm')
K.chrome(im, d, 8, N, LABEL); save(im, 8)
print('ok')
