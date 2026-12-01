# -*- coding: utf-8 -*-
"""EP.01 네이버판 이미지 묶음: 사이트 이미지를 본문 순서대로 번호를 붙여 가로 1000px 이하로 줄이고,
그래프는 폰 폭(1000x1000)으로 다시 그린다. 결과: $BI_WORK/naver/01_네이버원고-이미지/NN_<이름>
사용: BI_WORK=/home/claude/bi/ep01 python3 scripts/brand-insight/ep01/naver_assets.py
"""
import os, sys, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from paths import WORK as WK, REPO
from PIL import Image, ImageDraw
from gfx import hermes_chart, F, THEMES

SLUG = 'brand-insight-01-why-expensive-sells'
SRC = os.path.join(REPO, 'posts', 'images', SLUG)
OUT = os.path.join(WK, 'naver', '01_네이버원고-이미지')
# 네이버판 본문 순서(사이트와 다르게: 버버리 → 에르메스 → 샤넬 → 롤렉스 → 실험 → 개념 → 부동산)
ORDER = [('01_대표사진.jpg', 'cover-birkin.jpg'), ('02_버버리.jpg', 'burberry-chicago.jpg'),
         ('03_에르메스본점.jpg', 'hermes-faubourg.jpg'), ('04_버킨.jpg', 'birkin-croc.jpg'),
         ('05_에르메스실적.png', None), ('06_샤넬.jpg', 'chanel-cambon.jpg'), ('07_롤렉스.jpg', 'rolex-helsinki.jpg'),
         ('08_와인실험.png', 'exp-wine.png'), ('09_쿠키실험.png', 'exp-cookie.png'), ('10_로고실험.png', 'exp-logo.png'),
         ('11_베블런.jpg', 'veblen.jpg'), ('12_서울아파트.jpg', 'seoul-apartments.jpg')]


def mobile_chart(path):
    T = THEMES['light']
    im = hermes_chart('light', W=1000, H=1000, scale=1.05, src=False).convert('RGB')
    d = ImageDraw.Draw(im)
    d.text((60, 935), '출처: 에르메스 연간 실적 발표(2019~2025)', font=F('r', 26, 'ng'), fill=T['faint'])
    d.text((60, 968), '2025년 매출 약 160억 유로(고정환율 +9%) · 브동산 자체 제작', font=F('r', 26, 'ng'), fill=T['faint'])
    im.save(path)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for out, src in ORDER:
        dst = os.path.join(OUT, out)
        if src is None:
            mobile_chart(dst)
        elif out.endswith('.png'):
            shutil.copy(os.path.join(SRC, src), dst)
        else:
            im = Image.open(os.path.join(SRC, src)).convert('RGB')
            if im.width > 1000:
                im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
            im.save(dst, quality=84, optimize=True)
        print(out, os.path.getsize(dst) // 1024, 'KB')
