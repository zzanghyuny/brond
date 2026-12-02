#!/usr/bin/env python3
"""3D 집들이 홍보 이미지(청약 글 하단·네이버 하단용) 만들기 (2026.12.3).
입력: 예시 3D 캡처 2장(위에서 보기 / 걸어 보기). 출력: 1000px 폭 세로 이미지 1장.
사용: python3 scripts/3d/make_promo_img.py <top.png> <walk.png> <out.jpg>
"""
import sys
from PIL import Image, ImageDraw, ImageFont

FB = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
FR = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
INK, SOFT, BRASS, BG = (17, 17, 17), (95, 95, 95), (200, 164, 92), (255, 255, 255)
W = 1000


def fit(im, w, h):
    k = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def main(top, walk, out):
    a, b = Image.open(top).convert('RGB'), Image.open(walk).convert('RGB')
    PH = 520
    H = 240 + PH + 20 + PH + 190
    c = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(c)
    f = lambda p, s: ImageFont.truetype(p, s)
    d.text((48, 46), '브동산 3D 집들이', font=f(FB, 30), fill=BRASS)
    d.text((48, 90), '평면도 한 장으로, 우리 집을', font=f(FB, 48), fill=INK)
    d.text((48, 148), '3D로 미리 걸어 보세요', font=f(FB, 48), fill=INK)
    y = 240
    for im, tag in ((a, '위에서 보기'), (b, '걸어 보기 · 평면 지도로 위치 표시')):
        c.paste(fit(im, W - 96, PH), (48, y))
        tw = d.textlength(tag, font=f(FB, 28))
        d.rounded_rectangle((64, y + 16, 64 + tw + 36, y + 66), radius=24, fill=INK)
        d.text((82, y + 22), tag, font=f(FB, 28), fill=(255, 255, 255))
        y += PH + 20
    y += 14
    d.text((48, y), '빈 집 4,900원부터 · 스타일 5종 비교 · 입금 확인 후 24시간', font=f(FR, 30), fill=SOFT)
    d.rounded_rectangle((48, y + 62, W - 48, y + 140), radius=40, fill=INK)
    t = '3D로 평면 확인하기  →'; tw = d.textlength(t, font=f(FB, 34))
    d.text(((W - tw) / 2, y + 79), t, font=f(FB, 34), fill=(255, 255, 255))
    c.save(out, quality=86, optimize=True, progressive=True)


if __name__ == '__main__':
    main(*sys.argv[1:4])
