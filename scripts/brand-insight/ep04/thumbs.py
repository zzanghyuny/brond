import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from paths import WORK as WK
from PIL import Image, ImageDraw, ImageEnhance
import vid
from gfx import F
C = WK + '/src/commons/'
def fit(p, w, h, cx=.5, cy=.5):
    im = Image.open(p).convert('RGB'); s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - w) * cx); y = int((im.height - h) * cy); return im.crop((x, y, x + w, y + h))
def grad(im, x0, x1, a0, a1):
    W, H = im.size; g = Image.new('L', (W, 1))
    for x in range(W): t = min(1, max(0, (x - x0) / (x1 - x0))); g.putpixel((x, 0), int(255 * (a0 + (a1 - a0) * t)))
    im.paste(Image.new('RGB', (W, H), (8, 8, 9)), (0, 0), g.resize((W, H)))
im = fit(C + 'apple_mbs.jpg', 1280, 720, .5, .5); im = ImageEnhance.Brightness(im).enhance(.75)
grad(im, 0, 980, .97, 0.0)
d = ImageDraw.Draw(im)
d.text((70, 90), 'BRAND INSIGHT EP.04', font=F('b', 30), fill=vid.BRASS)
y = 150
for ln in ['물건값일까,', '이름값일까?']:
    d.text((66, y), ln, font=F('xb', 112), fill=vid.INK); y += 130
d.rounded_rectangle((70, 445, 640, 535), radius=14, fill=vid.BRASS)
d.text((355, 490), '애플 vs 나이키 브랜드 자산', font=F('xb', 38), fill=(8, 8, 9), anchor='mm')
d.text((70, 600), '+9.3%  vs  약 −35%', font=F('m', 32), fill=vid.SOFT)
fb, fr = F('xb', 40), F('r', 40); x = 1280 - 60 - d.textlength('브', font=fb) - d.textlength('동산', font=fr)
d.text((x, 660), '브', font=fb, fill=vid.INK, anchor='lm'); d.text((x + d.textlength('브', font=fb) + 1, 660), '동산', font=fr, fill=vid.SOFT, anchor='lm')
im.save(WK + '/out/EP04_main-thumbnail.jpg', quality=92)
def vthumb(src, lines, kicker, out, cx=.5, cy=.5, sub=None):
    W, H = 1080, 1920; im = fit(src, W, H, cx, cy); im = ImageEnhance.Brightness(im).enhance(.55)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov); od.rectangle((0, 560, W, 1340), fill=(8, 8, 9, 170)); im = im.convert('RGBA'); im.alpha_composite(ov); im = im.convert('RGB')
    d = ImageDraw.Draw(im); y = 640
    d.text((W / 2, y), kicker, font=F('b', 40), fill=vid.BRASS, anchor='mm'); y += 90
    for ln in lines: d.text((W / 2, y), ln, font=F('xb', 118), fill=vid.INK, anchor='ma'); y += 140
    if sub: d.text((W / 2, y + 30), sub, font=F('m', 44), fill=vid.SOFT, anchor='ma')
    fb, fr = F('xb', 44), F('r', 44); tw = d.textlength('브', font=fb) + d.textlength('동산', font=fr); x = W / 2 - tw / 2
    d.text((x, 1270), '브', font=fb, fill=vid.INK, anchor='lm'); d.text((x + d.textlength('브', font=fb) + 1, 1270), '동산', font=fr, fill=vid.SOFT, anchor='lm')
    im.save(out, quality=92)
vthumb(C + 'manhattan.jpg', ['둘 다 유명한데', '왜 한 곳만', '떨어졌을까?'], 'BRAND INSIGHT EP.04', WK + '/out/EP04_shortA-thumbnail.jpg', sub='애플 +9.3% · 나이키 약 −35%')
vthumb(WK + '/work/ct/showroom_hi.jpg', ['가격이 50%', '비싸면 이름값도', '50%일까?'], 'BRAND INSIGHT EP.04', WK + '/out/EP04_shortB-thumbnail.jpg', sub='브랜드 자산 다섯 범주')
print('ok')
