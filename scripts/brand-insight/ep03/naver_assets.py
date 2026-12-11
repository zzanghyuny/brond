# -*- coding: utf-8 -*-
"""EP.03 네이버판 이미지 묶음: 네이버판 본문 순서대로 번호, 사진 가로 1000px 이하·400KB 이하, 그래프는 폰 폭(1000px, 나눔고딕)으로 다시 그림.
사용: BI_WORK=/home/claude/bi/ep03 python3 scripts/brand-insight/ep03/naver_assets.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK, REPO
from PIL import Image, ImageDraw
from gfx import F
import gfx03

SLUG = 'brand-insight-03-quiet-logo'
SRC = os.path.join(REPO, 'posts', 'images', SLUG)
OUT = os.path.join(WK, 'naver', '01_네이버원고-이미지')
SRCLINE = {
    'sun': ['출처: Berger & Ward(2010) Journal of Consumer Research 37(4)', '대학 보도자료(ScienceDaily 2010.6.21) 수치 · 브동산 자체 제작'],
    'signal': ['근거: Berger & Ward(2010) Journal of Consumer Research 37(4)', '브동산 자체 제작'],
    'index': ['출처: Kering 연간 실적 발표, Brunello Cucinelli 실적 발표', '규모·고객이 달라 방향만 비교 · 브동산 자체 제작'],
}
ORDER = [('01_대표사진.jpg', 'vicuna.jpg'), ('02_선글라스그래프.png', 'sun'), ('03_거리.jpg', 'street.jpg'),
         ('04_두가지신호.png', 'signal'), ('05_비쿠냐털.jpg', 'vicuna-wool.jpg'), ('06_엮은결.jpg', 'weave.jpg'),
         ('07_솔로메오.jpg', 'solomeo.jpg'), ('08_매출지수.png', 'index'), ('09_재단사.jpg', 'tailor.jpg')]


def mobile(key, path):
    T = gfx03.TH['light']
    if key in ('sun', 'index'):
        ch = (gfx03.sunglasses('light', 1000, 900, fam='ng', s=0.9, src=False) if key == 'sun'
              else gfx03.index_chart('light', 1000, 900, fam='ng', s=0.82, src=False)).convert('RGB')
        im = Image.new('RGB', (1000, 1010), 'white'); im.paste(ch, (0, 0))
    else:  # 두 칸을 위아래로 쌓아 폰에서 읽히게
        im = Image.new('RGB', (1000, 1160), 'white'); d = ImageDraw.Draw(im)
        d.text((60, 50), '로고를 끈 게 아니라, 받는 사람을 바꿨다', font=F('xb', 42, 'ng'), fill=T['ink'])
        d.text((60, 112), '미묘한 신호(Subtle Signals) — 버거·워드(2010)', font=F('r', 28, 'ng'), fill=T['soft'])
        rows = [(False, '큰 로고 · 모두가 읽는 신호', ['누구나 바로 알아본다', '주류가 좋아하고, 퍼질수록 흔해진다']),
                (True, '작은 표지·직조·소재 · 아는 사람만 읽는 신호', ['남들은 싼 물건으로 착각하기 쉽다', '문화자본이 많은 내부자가 더 좋아한다'])]
        y = 190
        for hi, head, items in rows:
            d.rounded_rectangle((60, y, 940, y + 300), radius=18, outline=T['accent'] if hi else T['bar'], width=4)
            d.text((100, y + 36), head, font=F('xb', 34, 'ng'), fill=T['accent_ink'] if hi else T['ink'])
            for k, it in enumerate(items):
                d.text((100, y + 120 + k * 64), '· ' + it, font=F('b', 32, 'ng'), fill=T['ink'])
            y += 340
        im = im.crop((0, 0, 1000, 960))
        d = ImageDraw.Draw(im)
        for j, ln in enumerate(SRCLINE[key]):
            d.text((60, 880 + 36 * j), ln, font=F('r', 26, 'ng'), fill=T['faint'])
        im.save(path); return
    d = ImageDraw.Draw(im)
    for j, ln in enumerate(SRCLINE[key]):
        d.text((60, 930 + 36 * j), ln, font=F('r', 26, 'ng'), fill=T['faint'])
    im.save(path)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for out, src in ORDER:
        dst = os.path.join(OUT, out)
        if src in SRCLINE:
            mobile(src, dst)
        else:
            im = Image.open(os.path.join(SRC, src)).convert('RGB')
            if im.width > 1000: im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
            q = 84
            im.save(dst, quality=q, optimize=True)
            while os.path.getsize(dst) > 400 * 1024 and q > 60:
                q -= 6; im.save(dst, quality=q, optimize=True)
        print(out, os.path.getsize(dst) // 1024, 'KB')
