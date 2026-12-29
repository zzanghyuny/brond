# -*- coding: utf-8 -*-
"""EP.06 네이버판 이미지: 폰 폭 1000px, 사진 ≤400KB, 그래프는 1000px 폭으로 새로 그림."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK, REPO
from PIL import Image
import gfx06
SLUG = 'brand-insight-06-costco-membership'
SRC = os.path.join(REPO, 'posts', 'images', SLUG)
OUT = os.path.join(WK, 'naver', '01_네이버원고-이미지'); os.makedirs(OUT, exist_ok=True)
def photo(src, out):
    im = Image.open(os.path.join(SRC, src)).convert('RGB')
    if im.width > 1000: im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
    q = 84; p = os.path.join(OUT, out); im.save(p, quality=q, optimize=True)
    while os.path.getsize(p) > 400 * 1024 and q > 60: q -= 6; im.save(p, quality=q, optimize=True)
def chart(fn, out, H, s):
    im = fn('light', 1000, H, fam='ng', s=s).convert('RGB'); im.save(os.path.join(OUT, out))
photo('cover.jpg', '01_대표사진.jpg')
chart(gfx06.korea_fee, '02_한국연회비.png', 1000, 0.8)
chart(gfx06.share, '03_수수료비중.png', 590, 0.95)
chart(gfx06.tariff, '04_이중요금.png', 520, 0.85)
photo('food.jpg', '05_푸드코너.jpg')
for f in sorted(os.listdir(OUT)): print(f, os.path.getsize(os.path.join(OUT, f)) // 1024, 'KB')
