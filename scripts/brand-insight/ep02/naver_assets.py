# -*- coding: utf-8 -*-
"""EP.02 네이버판 이미지 묶음: 네이버판 본문 순서대로 번호, 사진 가로 1000px 이하, 그래프는 폰 폭(1000x1000, 나눔고딕)으로 다시 그림.
사용: BI_WORK=/home/claude/bi/ep02 python3 scripts/brand-insight/ep02/naver_assets.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK, REPO
from PIL import Image, ImageDraw
from gfx import F
import gfx02

SLUG = 'brand-insight-02-store-as-museum'
SRC = os.path.join(REPO, 'posts', 'images', SLUG)
OUT = os.path.join(WK, 'naver', '01_네이버원고-이미지')
SRCLINE = {
    'floor': ['출처: 현대백화점(2021.2) — 영업면적 89,100m² 중 매장 45,527m²', '브동산 자체 제작'],
    'sales': ['출처: 현대백화점 발표(뉴시스·더팩트 2023.12.3)', '2021년은 개점 후 10개월, 2023년은 12월 2일까지 · 브동산 자체 제작'],
    'sor': ['근거: Mehrabian & Russell(1974), Donovan & Rossiter(1982)', '브동산 자체 제작'],
    'ladder': ['출처: Pine & Gilmore(1998) HBR — 숫자는 원문에 있는 앞 두 단계만', '브동산 자체 제작'],
}
FN = {'floor': gfx02.floor_chart, 'sales': gfx02.sales_chart, 'sor': gfx02.sor, 'ladder': gfx02.ladder}
ORDER = [('01_대표사진.jpg', 'cover-apple-mbs.jpg'), ('02_온라인쇼핑.jpg', 'online-shopping.jpg'),
         ('03_프라다아오야마.jpg', 'prada-aoyama.jpg'), ('04_쇼핑몰중앙홀.jpg', 'mall-atrium.jpg'),
         ('05_매장면적.png', 'floor'), ('06_매출.png', 'sales'), ('07_공간감정행동.png', 'sor'),
         ('08_경험경제.png', 'ladder'), ('09_설치작품.jpg', 'light-installation.jpg'),
         ('10_한산한상점가.jpg', 'quiet-street.jpg'), ('11_전시장.jpg', 'showroom.jpg')]


def mobile(key, path):
    T = gfx02.TH['light']
    if key == 'sor':  # 세로로 쌓아 폰에서 읽히게
        im = Image.new('RGB', (1000, 1000), 'white'); d = ImageDraw.Draw(im)
        d.text((60, 50), '공간 → 감정 → 행동', font=F('xb', 50, 'ng'), fill=T['ink'])
        d.text((60, 120), '자극-유기체-반응(S-O-R) 모형', font=F('r', 28, 'ng'), fill=T['soft'])
        rows = [('자극', 'Stimulus', '빛 · 소리 · 향 · 높은 천장 · 정원'), ('감정', 'Organism', '즐거움 · 각성 · 지배감'), ('행동', 'Response', '더 오래 머문다 · 더 쓴다 · 다시 온다')]
        y = 200
        for i, (ko, en, t) in enumerate(rows):
            hi = i == 2
            d.rounded_rectangle((60, y, 940, y + 180), radius=16, outline=T['accent'] if hi else T['bar'], width=4)
            d.text((100, y + 30), ko, font=F('xb', 48, 'ng'), fill=T['accent_ink'] if hi else T['ink'])
            d.text((240, y + 44), en, font=F('b', 28, 'ng'), fill=T['soft'])
            d.text((100, y + 112), t, font=F('b', 32, 'ng'), fill=T['ink'])
            y += 180
            if i < 2:
                d.polygon([(480, y + 12), (520, y + 12), (500, y + 42)], fill=T['accent']); y += 54
    elif key == 'ladder':  # 계단을 가로 막대로 쌓아 폰에서 읽히게
        im = Image.new('RGB', (1000, 1000), 'white'); d = ImageDraw.Draw(im)
        d.text((60, 50), '같은 커피, 네 가지 값', font=F('xb', 50, 'ng'), fill=T['ink'])
        d.text((60, 120), '경험 경제(Experience Economy) — 파인·길모어(1998)', font=F('r', 28, 'ng'), fill=T['soft'])
        rows = [('상품', '원두', '한 잔에 1~2센트'), ('제품', '포장 원두', '한 잔에 5~25센트'), ('서비스', '카페에서 내린 커피', '수고에 값을 낸다'), ('경험', '머물고 기억하는 곳', '기억에 값을 낸다')]
        y = 200
        for i, (ko, what, price) in enumerate(rows):
            hi = i == 3; w = 520 + 120 * i
            d.rounded_rectangle((60, y, 60 + w, y + 150), radius=14, fill=T['accent'] if hi else T['bar2'])
            d.text((90, y + 22), ko, font=F('xb', 44, 'ng'), fill='#FFFFFF' if hi else T['ink'])
            d.text((90, y + 88), what + ' · ' + price, font=F('b', 30, 'ng'), fill='#FFFFFF' if hi else (T['accent_ink'] if i < 2 else T['ink']))
            y += 172
    else:
        im = FN[key]('light', 1000, 1000, fam='ng', s=0.95, src=False).convert('RGB')
        d = ImageDraw.Draw(im)
    for j, ln in enumerate(SRCLINE[key]):
        d.text((60, 920 + 36 * j), ln, font=F('r', 26, 'ng'), fill=T['faint'])
    im.save(path)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for out, src in ORDER:
        dst = os.path.join(OUT, out)
        if src in FN:
            mobile(src, dst)
        else:
            im = Image.open(os.path.join(SRC, src)).convert('RGB')
            if im.width > 1000: im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
            q = 84
            im.save(dst, quality=q, optimize=True)
            while os.path.getsize(dst) > 400 * 1024 and q > 60:
                q -= 6; im.save(dst, quality=q, optimize=True)
        print(out, os.path.getsize(dst) // 1024, 'KB')
