#!/usr/bin/env python3
"""도시 대표 사진(위키미디어 공용) → 쇼츠용 1080×1920 프레임.
흐린 확대 배경 + 가운데 위 사진 + 좌하단 출처(작가·라이선스). 항공사진(Mapbox)은 그대로 쓴다.
  python3 compose.py <사진.jpg> <출력.jpg> "<출처 문구>"
"""
import sys
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageEnhance
W, H = 1080, 1920
src, out, credit = sys.argv[1], sys.argv[2], sys.argv[3]
im = Image.open(src).convert('RGB'); w, h = im.size
# 배경: 화면을 덮도록 확대 → 강하게 흐림 → 어둡게
s = max(W / w, H / h); bg = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
l, t = (bg.width - W) // 2, (bg.height - H) // 2; bg = bg.crop((l, t, l + W, t + H)).filter(ImageFilter.GaussianBlur(38))
bg = ImageEnhance.Brightness(bg).enhance(0.45)
# 앞 사진: 폭 1080, 높이 600~860(너무 납작한 파노라마는 600까지 키워 가운데 자름)
fh = max(600, min(860, round(W * h / w))); s2 = max(W / w, fh / h)
fg = im.resize((round(w * s2), round(h * s2)), Image.LANCZOS)
l, t = (fg.width - W) // 2, (fg.height - fh) // 2; fg = fg.crop((l, t, l + W, t + fh))
y0 = 270 + (860 - fh) // 2
bg.paste(fg, (0, y0))
d = ImageDraw.Draw(bg); f = ImageFont.truetype('/tmp/nanum/NanumGothic-Regular.ttf', 22)
tw = d.textlength(credit, font=f)
x0 = 90; yb = y0 + fh - 60   # 켄번스 확대(최대 1.14배)에도 잘리지 않게 안쪽에
d.rectangle((x0 - 10, yb, x0 + tw + 10, yb + 34), fill=(8, 8, 9))
d.text((x0, yb + 5), credit, font=f, fill=(190, 188, 182))
bg.save(out, quality=92)
