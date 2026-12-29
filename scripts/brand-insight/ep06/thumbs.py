import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from paths import WORK as WK
from PIL import Image, ImageDraw, ImageEnhance
import vid
from gfx import F
C = WK + '/src/commons/'; ST = WK + '/work/stills_hi/'
def fit(p, w, h, cx=.5, cy=.5):
    im = Image.open(p).convert('RGB'); s = max(w/im.width, h/im.height); im = im.resize((int(im.width*s)+1, int(im.height*s)+1), Image.LANCZOS)
    x = int((im.width-w)*cx); y = int((im.height-h)*cy); return im.crop((x, y, x+w, y+h))
def grad(im, x0, x1, a0, a1):
    W, H = im.size; g = Image.new('L', (W, 1))
    for x in range(W): t = min(1, max(0, (x-x0)/(x1-x0))); g.putpixel((x, 0), int(255*(a0+(a1-a0)*t)))
    im.paste(Image.new('RGB', (W, H), (8, 8, 9)), (0, 0), g.resize((W, H)))
def brand(d, x, y, s):
    fb, fr = F('xb', s), F('r', s); d.text((x, y), '브', font=fb, fill=vid.INK, anchor='lm'); d.text((x+d.textlength('브', font=fb)+1, y), '동산', font=fr, fill=vid.SOFT, anchor='lm')
def main(src, out, lines, chip, cx=.5, sub='코스트코 · 이중요금'):
    im = fit(src, 1280, 720, cx, .5); im = ImageEnhance.Brightness(im).enhance(.7); grad(im, 0, 980, .97, 0.0); d = ImageDraw.Draw(im)
    d.text((70, 90), 'BRAND INSIGHT EP.06', font=F('b', 30), fill=vid.BRASS); y = 150
    for ln in lines: d.text((66, y), ln, font=F('xb', 112), fill=vid.INK); y += 130
    d.rounded_rectangle((70, 445, 70+40*len(chip)+60, 535), radius=14, fill=vid.BRASS); d.text((70+(40*len(chip)+60)//2, 490), chip, font=F('xb', 40), fill=(8, 8, 9), anchor='mm')
    d.text((70, 600), sub, font=F('m', 32), fill=vid.SOFT); fb, fr = F('xb', 40), F('r', 40)
    brand(d, 1280-60-d.textlength('브', font=fb)-d.textlength('동산', font=fr), 660, 40); im.save(out, quality=92)
main(C+'costco_ssf.jpg', WK+'/out/EP06_main-thumbnail.jpg', ['코스트코는 왜', '입장료를 받나?'], '영업이익의 약 절반이 회비', cx=.5)
main(C+'costco_neihu.jpg', WK+'/out/EP06_main-thumbnail-B.jpg', ['회비로 버는', '가게?'], '이중요금의 구조')
main(ST+'aisle_a.jpg', WK+'/out/EP06_main-thumbnail-C.jpg', ['입장료부터', '내는 가게'], '8,410만 명이 낸다')
def vthumb(src, lines, kicker, out, cx=.5, cy=.5, sub=None):
    W, H = 1080, 1920; im = fit(src, W, H, cx, cy); im = ImageEnhance.Brightness(im).enhance(.55)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov); od.rectangle((0, 560, W, 1340), fill=(8, 8, 9, 170)); im = im.convert('RGBA'); im.alpha_composite(ov); im = im.convert('RGB')
    d = ImageDraw.Draw(im); y = 640; d.text((W/2, y), kicker, font=F('b', 40), fill=vid.BRASS, anchor='mm'); y += 90
    for ln in lines: d.text((W/2, y), ln, font=F('xb', 118), fill=vid.INK, anchor='ma'); y += 140
    if sub: d.text((W/2, y+30), sub, font=F('m', 44), fill=vid.SOFT, anchor='ma')
    tw = F('xb', 44).getlength('브') + F('r', 44).getlength('동산'); brand(d, W/2-tw/2, 1270, 44); im.save(out, quality=92)
K = 'BRAND INSIGHT EP.06'
vthumb(ST+'aisle_b.jpg', ['물건 말고', '회비로 번다?'], K, WK+'/out/EP06_shortA-thumbnail.jpg', sub='영업이익 약 50.6%')
vthumb(ST+'bulk_a.jpg', ['입장권과 회비', '같은 구조?'], K, WK+'/out/EP06_shortB-thumbnail.jpg', sub='이중요금의 비밀')
vthumb(ST+'card_a.jpg', ['회비 올렸더니', '실적은?'], K, WK+'/out/EP06_shortC-thumbnail.jpg', sub='43,000원 · +23.7%')
vthumb(ST+'receipt_a.jpg', ['분양가도', '입장료일까?'], K, WK+'/out/EP06_shortD-thumbnail.jpg', sub='계속 내는 돈까지')
print('ok')
