# -*- coding: utf-8 -*-
"""세로 사진·작은 사진을 화면 비율에 맞춰 놓는다(가장자리는 같은 사진을 흐리게 어둡게). 작업 폴더에만 만든다.
FIT  = 본편(2.39:1, 3840×1608)  /  FITS = 쇼츠(9:16, 2160×3840)"""
import sys, os
from PIL import Image, ImageFilter, ImageEnhance
import sys
K=sys.argv[1]; CM = f"/home/claude/media/photos_{K}6/cm/"; OUT = f"/home/claude/media/photos_{K}6/"
def make(name, W, H, sub, margin=0.04):
    src = CM + name; out = OUT + sub + '/' + name
    if not os.path.exists(src): print('없음', name); return
    os.makedirs(OUT + sub, exist_ok=True)
    im = Image.open(src).convert('RGB')
    k = max(W / im.width, H / im.height); bg = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(W / 40))).enhance(0.32)
    k = min(W * (1 - 2 * margin) / im.width, H * (1 - 2 * margin) / im.height); fg = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    bg.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2)); bg.save(out, quality=92); print(sub, name, fg.size)
for n in sorted(os.listdir(CM)):
    make(n, 3840, 1608, 'fit'); make(n, 2160, 3840, 'fits', 0.0)
