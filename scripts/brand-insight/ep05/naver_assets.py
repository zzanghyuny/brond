# -*- coding: utf-8 -*-
"""EP.05 네이버판 이미지 묶음: 본문 순서대로 번호, 사진 가로 1000px 이하·400KB 이하, 그래프는 폰 폭(1000px, 나눔고딕)으로 새로 그림.
사용: BI_WORK=/home/claude/bi/ep05 python3 scripts/brand-insight/ep05/naver_assets.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK, REPO
from PIL import Image, ImageDraw
from gfx import F
import gfx05

SLUG = 'brand-insight-05-luxury-box'
SRC = os.path.join(REPO, 'posts', 'images', SLUG)
OUT = os.path.join(WK, 'naver', '01_네이버원고-이미지')
T = gfx05.TH['light']
ORDER = [('01_대표사진.jpg', 'tiffany.jpg'), ('02_감각전이.png', 'transfer'), ('03_티파니연표.png', 'timeline'),
         ('04_상자열기.jpg', 'open.jpg'), ('05_붉은상자.jpg', 'box.jpg'), ('06_포장작업대.jpg', 'pack.jpg')]


def transfer(path):
    im = Image.new('RGB', (1000, 1130), 'white'); d = ImageDraw.Draw(im)
    d.text((60, 50), '상자의 감각이 제품의 인상이 돼요', font=F('xb', 42, 'ng'), fill=T['ink'])
    d.text((60, 112), '감각 전이(Sensation Transference)', font=F('r', 28, 'ng'), fill=T['soft'])
    y = 180
    for a, b in [('무게', '묵직한 뚜껑·병'), ('색', '정해진 한 가지 색'), ('속도', '천천히 열리는 뚜껑'), ('촉감', '매끈한 표면')]:
        d.rounded_rectangle((60, y, 940, y + 90), radius=18, fill=T['fill'], outline=T['hair'], width=3)
        d.text((100, y + 45), a, font=F('xb', 38, 'ng'), fill=T['accent_ink'], anchor='lm')
        d.text((230, y + 45), b, font=F('r', 32, 'ng'), fill=T['ink'], anchor='lm'); y += 108
    d.polygon([(500, y + 4), (450, y - 6), (550, y - 6)], fill=T['accent'])
    d.text((500, y + 50), '▼ 안에 든 제품으로 옮겨 가요', font=F('b', 32, 'ng'), fill=T['accent_ink'], anchor='mm'); y += 100
    for i, (a, b) in enumerate([('품질', '좋아 보여요'), ('가격', '비싸도 된다고 느껴요'), ('기억', '그 브랜드로 기억해요')]):
        d.rounded_rectangle((60, y, 940, y + 90), radius=18, fill=T['accent'] if i == 0 else T['fill'], outline=T['accent'], width=3)
        fg = '#111111' if i == 0 else T['ink']
        d.text((100, y + 45), a, font=F('xb', 38, 'ng'), fill=fg, anchor='lm')
        d.text((230, y + 45), b, font=F('r', 32, 'ng'), fill=fg, anchor='lm'); y += 108
    d.text((60, y + 12), '근거: Krishna(2012), Piqueras-Fiszman & Spence(2012) · 브동산 자체 제작', font=F('r', 24, 'ng'), fill=T['faint'])
    im.crop((0, 0, 1000, y + 60)).save(path)


def timeline(path):
    ev = [('1837', '티파니 창립', False), ('1845', '카탈로그 표지에 처음 쓴 파란색', False),
          ('1998', '색 상표로 등록', True), ('2001', '팬톤이 전용색 ‘1837 Blue’로 표준화', True)]
    im = Image.new('RGB', (1000, 960), 'white'); d = ImageDraw.Draw(im)
    d.text((60, 50), '파란 상자는 색이 자산이 된 이야기예요', font=F('xb', 40, 'ng'), fill=T['ink'])
    d.text((60, 112), '티파니 블루 연표 — 공식 설명 기준', font=F('r', 28, 'ng'), fill=T['soft'])
    x = 150; y0 = 250; step = 150
    d.line((x, y0, x, y0 + step * 3), fill=T['accent'], width=8)
    for i, (yr, txt, legal) in enumerate(ev):
        y = y0 + i * step; r = 22
        d.ellipse((x - r, y - r, x + r, y + r), fill=T['accent'] if legal else 'white', outline=T['accent'], width=6)
        d.text((x + 60, y - 22), yr, font=F('xb', 50, 'ng'), fill=T['accent_ink'] if legal else T['ink'], anchor='lm')
        d.text((x + 60, y + 28), txt, font=F('b', 30, 'ng'), fill=T['ink'], anchor='lm')
    d.text((60, 820), '황동 점 = 법적·표준 자산이 된 시점', font=F('r', 26, 'ng'), fill=T['faint'])
    d.text((60, 860), '출처: Tiffany & Co.(press.tiffany.com) · 브동산 자체 제작', font=F('r', 26, 'ng'), fill=T['faint'])
    im.save(path)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for out, src in ORDER:
        dst = os.path.join(OUT, out)
        if src == 'transfer': transfer(dst)
        elif src == 'timeline': timeline(dst)
        else:
            im = Image.open(os.path.join(SRC, src)).convert('RGB')
            if im.width > 1000: im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
            q = 84; im.save(dst, quality=q, optimize=True)
            while os.path.getsize(dst) > 400 * 1024 and q > 60:
                q -= 6; im.save(dst, quality=q, optimize=True)
        print(out, os.path.getsize(dst) // 1024, 'KB')
