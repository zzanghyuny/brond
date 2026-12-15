# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.05 카드뉴스 8장 — '상자가 더 비싸 보이는 이유'. cardkit(1080×1350, dark)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK, SCRIPTS
sys.path.insert(0, os.path.join(SCRIPTS, 'cardnews'))
import cardkit as K, gfx05
from PIL import Image, ImageDraw, ImageEnhance
W, H, M, C = K.W, K.H, K.M, K.C
SRC = WK + '/src/commons/'; ST = WK + '/work/stills_hi/'; OUT = WK + '/cards/'
LABEL = 'BRAND INSIGHT EP.05'; N = 8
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
im, d = K.new(); p = K.fit(ST + 'ribbon_a.jpg', W, H, 0.5, 0.4); p = ImageEnhance.Brightness(p).enhance(0.6); im.paste(p)
K.band(im, 760, 1260, 0.82)
t = Image.new('L', (1, 150)); [t.putpixel((0, i), int(200 * (1 - i / 149) ** 1.5)) for i in range(150)]
im.paste(Image.new('RGB', (W, 150), C['paper']), (0, 0), t.resize((W, 150))); d = ImageDraw.Draw(im)
d.text((M, 820), 'BRAND INSIGHT · 브랜드의 비밀', font=f('sb', 30), fill=C['brass'], anchor='lm')
K.text(d, (M, 880), '상자가 더 비싸\n보이는 이유', f('xb', 92), C['ink'], lh=1.18)
d.text((M, 1130), '언박싱은 설계된 경험이다 · 애플 · 티파니 · 에르메스', font=f('m', 30), fill=C['ink_soft'], anchor='lm')
d.text((M, 1185), '넘겨 보세요 →', font=f('b', 30), fill=C['brass_ink'], anchor='lm')
K.chrome(im, d, 1, N, LABEL, '영상 정지 화면: Pexels(자료 화면)'); save(im, 1)

# 2 감각 전이
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '감각 전이 Sensation Transference')
K.text(d, (M, 190), '상자의 감각이\n제품의 인상이 된다', f('xb', 64), C['ink'], lh=1.2)
ch = gfx05.transfer_v('dark', W, 800, fam='pt', s=1.0, bg=False, title=False, src=False); im.paste(ch, (0, 420), ch)
K.chrome(im, d, 2, N, LABEL, '근거: Krishna(2012) · Piqueras-Fiszman & Spence(2012) · 브동산 자체 제작'); save(im, 2)

# 3 와인 병 실험
im, d = K.new(); d = ImageDraw.Draw(im)
kicker(d, 140, '무게도 가격 신호다')
K.text(d, (M, 190), '병이 무거울수록\n비싸고 좋은 와인?', f('xb', 64), C['ink'], lh=1.2)
y = rows(d, 520, [('150명', '스페인 소비자 설문(2012) — 병이 무거울수록 비싸고 좋다고 믿는 경향'), ('현장', '현장 조사로 병 무게와 가격·품질의 관계를 확인'), ('주의', '식품·와인 위주의 소규모 연구 — 경향으로만 읽는다')], x2=270, step=190, big=56)
K.hline(d, 1130)
K.text(d, (M, 1170), '출처: Piqueras-Fiszman & Spence(2012)', f('m', 28), C['ink_soft'], lh=1.5)
K.chrome(im, d, 3, N, LABEL, 'Food Quality and Preference 25(1): 41–45'); save(im, 3)

# 4 애플
im, d = K.new(); photo_top(im, ST + 'open_a.jpg', 560, 0.5, 0.5, 0.8); d = ImageDraw.Draw(im)
kicker(d, 600, 'CASE A · 애플 — 천천히 열리는 뚜껑')
K.text(d, (M, 660), '기다림이 기대를\n키운다는 해석', f('xb', 60), C['ink'], lh=1.25)
K.hline(d, 840)
K.text(d, (M, 880), '뚜껑과 아래 상자가 거의 맞물려\n잠깐 기다려야 열린다.\n포장 풀기를 의식으로 봤다는 전언은\n재인용이라 원문 미확인.', f('m', 34), C['ink_soft'], lh=1.5)
K.chrome(im, d, 4, N, LABEL, '출처: RetailBrew 2023.3.16 · 영상 정지 화면: Pexels(자료 화면, 애플 제품 아님)'); save(im, 4)

# 5 티파니
im, d = K.new(); photo_top(im, SRC + 'tiffany_boxes.jpg', 560, 0.4, 0.5, 0.85); d = ImageDraw.Draw(im)
kicker(d, 600, 'CASE B · 티파니 — 색이 자산이 되기까지')
y = rows(d, 690, [('1845', '연간 카탈로그 표지에 처음 사용'), ('1998', '색 상표로 등록'), ('2001', '팬톤 전용색 ‘1837 Blue’로 표준화')], x2=250, step=140, big=60)
K.chrome(im, d, 5, N, LABEL, '출처: Tiffany & Co. 공식 설명 · 사진: Ajay Suresh (New York), CC BY 2.0'); save(im, 5)

# 6 에르메스
im, d = K.new(); photo_top(im, ST + 'ribbon_a.jpg', 560, 0.5, 0.5, 0.85); d = ImageDraw.Draw(im)
kicker(d, 600, 'CASE C · 에르메스 — 우연이 규칙이 된 주황')
K.text(d, (M, 660), '전쟁 중 공급난에서\n시작됐다고 전해진다', f('xb', 58), C['ink'], lh=1.25)
K.hline(d, 840)
K.text(d, (M, 880), '크림색·겨자색 판지를 구하기 어려워\n남아 있던 주황 상자를 썼다는 이야기.\n연도는 매체마다 달라 ‘1940년대 전쟁 중’,\n공식 확인은 못 했다.', f('m', 34), C['ink_soft'], lh=1.5)
K.chrome(im, d, 6, N, LABEL, '출처: The Fashion Law 2020.5.22 · 영상 정지 화면: Pexels(자료 화면, 에르메스 제품 아님)'); save(im, 6)

# 7 체크리스트
im, d = K.new(); photo_top(im, ST + 'tie_a.jpg', 500, 0.5, 0.5, 0.8); d = ImageDraw.Draw(im)
kicker(d, 540, '상자를 설계하기 전에 물을 것')
yy = 620
for i, q in enumerate(['열 때 처음 느낄 감각(무게·촉감·속도) 하나를 정했나', '한눈에 알아볼 색이나 형태를 몇 년째 같게 쓰나', '상자가 올린 기대를 제품이 채워 주나', '경험을 지키며 포장량·환경 비용을 줄였나'], 1):
    d.text((M, yy), f'{i}', font=f('xb', 40), fill=C['brass'], anchor='lm')
    K.text(d, (M + 55, yy - 22), q, f('sb', 32), C['ink'], maxw=W - M - (M + 55), lh=1.35); yy += 130
K.chrome(im, d, 7, N, LABEL, '영상 정지 화면: Pexels(자료 화면)'); save(im, 7)

# 8 결론
im, d = K.new(); d = ImageDraw.Draw(im)
d.text((W / 2, 300), '결론', font=f('b', 34), fill=C['brass'], anchor='mm')
K.text(d, (W / 2, 380), '상자는 첫 만남의 문,\n방 안은 제품이\n책임진다.', f('xb', 70), C['ink'], lh=1.32, anchor='ma')
K.hline(d, 700, 300, W - 300, C['hair'])
K.text(d, (W / 2, 740), '모델하우스 동선, 마감의 촉감, 키 인도도 언박싱이다.\n분양가는 포장이 아니라 비교단지와 시세로 확인한다.', f('m', 32), C['ink_soft'], lh=1.5, anchor='ma')
d.rounded_rectangle((M, 960, W - M, 1110), radius=18, outline=C['brass'], width=3)
d.text((W / 2, 1010), '사례·이론·출처 전체 분석은', font=f('m', 32), fill=C['ink_soft'], anchor='mm')
d.text((W / 2, 1062), '브동산 웹사이트 · BRAND INSIGHT EP.05', font=f('xb', 38), fill=C['ink'], anchor='mm')
d.text((W / 2, 1170), '투자·구매 권유가 아닙니다', font=f('r', 24), fill=C['faint'], anchor='mm')
K.chrome(im, d, 8, N, LABEL); save(im, 8)
print('ok')
