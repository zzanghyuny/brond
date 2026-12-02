# -*- coding: utf-8 -*-
"""오버레이 그림 모음 (전체 화면 RGBA 레이어를 돌려준다)."""
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import gfx
from gfx import F
from vid import layer, draw_text, wrap, INK, SOFT, FAINT, BRASS, BRASS_INK, PAPER, ease

def panel_box(im, box, alpha=175, r=18):
    d = ImageDraw.Draw(im); d.rounded_rectangle(box, radius=r, fill=(8, 8, 9, alpha))

def title(W, H, big, sub=None, y=None, size=96, kicker=None, align='center', x=None, box=False):
    im = layer(W, H); cx = W / 2 if align == 'center' else (x or 120)
    y = y if y is not None else H * 0.36
    anc = 'ma' if align == 'center' else 'la'
    d = ImageDraw.Draw(im)
    lines = wrap(d, big, F('xb', size), W - 240)
    if box:
        h = int(size * 1.18 * len(lines) + (70 if sub else 0) + (60 if kicker else 0) + 60)
        tw = max(d.textlength(l, font=F('xb', size)) for l in lines)
        x0 = cx - tw / 2 - 50 if align == 'center' else cx - 40
        panel_box(im, (x0, y - 40 - (60 if kicker else 0), x0 + tw + 100 if align == 'center' else cx + tw + 50, y - 40 - (60 if kicker else 0) + h), 150)
    if kicker:
        draw_text(im, (cx, y - 60), kicker, 30, BRASS, 'b', anc, shadow=False)
    yy = draw_text(im, (cx, y), big, size, INK, 'xb', anc, maxw=W - 240, lh=1.18)
    if sub: draw_text(im, (cx, yy + 16), sub, int(size * 0.42), SOFT, 'm', anc, maxw=W - 240, lh=1.35)
    return im

def stat(W, H, items, x=None, y=None, box=True, vertical=False):
    """items=[(큰 숫자, 설명)] 세로로 쌓는다."""
    im = layer(W, H); d = ImageDraw.Draw(im)
    bs, ss = (110, 34) if not vertical else (120, 38)
    x = x if x is not None else (120 if not vertical else 80); y = y if y is not None else (H * 0.25)
    rows = len(items); h = rows * (bs + 70) + 40
    if box:
        wmax = max(max(d.textlength(a, font=F('xb', bs)), d.textlength(b, font=F('m', ss))) for a, b in items)
        panel_box(im, (x - 40, y - 40, x + wmax + 60, y + h - 20), 160)
    for a, b in items:
        d.text((x, y), a, font=F('xb', bs), fill=BRASS, anchor='lt')
        d.text((x + 4, y + bs + 12), b, font=F('m', ss), fill=INK, anchor='lt')
        y += bs + 70
    return im

def chip(W, H, ko, en, x=None, y=None, vertical=False):
    im = layer(W, H); d = ImageDraw.Draw(im)
    fk, fe = F('xb', 44 if not vertical else 50), F('m', 30 if not vertical else 34)
    s1 = ko; s2 = en
    w1, w2 = d.textlength(s1, font=fk), d.textlength(s2, font=fe)
    tw = max(w1, w2)
    if x is None: x = (W - tw) / 2 - 36
    y = y if y is not None else 140
    d.rounded_rectangle((x, y, x + tw + 72, y + 140 if not vertical else y + 156), radius=16, fill=(8, 8, 9, 190), outline=BRASS, width=3)
    d.text((x + 36, y + 30), s1, font=fk, fill=INK, anchor='lt')
    d.text((x + 36, y + 88 if not vertical else y + 98), s2, font=fe, fill=BRASS_INK, anchor='lt')
    return im

def picture(W, H, path, box, caption=None, frame=True):
    im = layer(W, H); x0, y0, x1, y1 = box
    p = Image.open(path).convert('RGB'); s = min((x1 - x0) / p.width, (y1 - y0) / p.height)
    p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
    px = int(x0 + (x1 - x0 - p.width) / 2); py = int(y0 + (y1 - y0 - p.height) / 2)
    sh = layer(W, H); ImageDraw.Draw(sh).rectangle((px + 8, py + 12, px + p.width + 8, py + p.height + 12), fill=(0, 0, 0, 160)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    im.paste(p, (px, py))
    if frame: ImageDraw.Draw(im).rectangle((px, py, px + p.width, py + p.height), outline=(255, 255, 255, 60), width=2)
    if caption: draw_text(im, (px + p.width / 2, py + p.height + 18), caption, 24, FAINT, 'r', 'ma', shadow=False)
    return im

def quote(W, H, q, who, y=None, vertical=False):
    im = layer(W, H); d = ImageDraw.Draw(im)
    size = 64 if not vertical else 62
    lines = wrap(d, q, F('xb', size), W - (360 if not vertical else 160))
    y = y if y is not None else H * 0.3
    h = len(lines) * int(size * 1.25) + 110
    tw = max(d.textlength(l, font=F('xb', size)) for l in lines)
    panel_box(im, (W / 2 - tw / 2 - 60, y - 50, W / 2 + tw / 2 + 60, y + h), 165)
    d.line((W / 2 - 40, y - 20, W / 2 + 40, y - 20), fill=BRASS, width=4)
    yy = y + 10
    for l in lines:
        d.text((W / 2, yy), l, font=F('xb', size), fill=INK, anchor='ma'); yy += int(size * 1.25)
    d.text((W / 2, yy + 14), who, font=F('m', 30 if not vertical else 32), fill=BRASS_INK, anchor='ma')
    return im

def exp(W, H, kind, cx=None, y0=None, scale=1.35):
    im = layer(W, H)
    pw, ph = int(440 * scale), int(640 * scale); hc = int(565 * scale)
    p = gfx.exp_panel(kind, 'dark', pw, ph, 'pt', scale, bg=False).crop((0, 0, pw, hc))
    cx = cx if cx is not None else W / 2; y0 = y0 if y0 is not None else 110
    box = layer(W, H); ImageDraw.Draw(box).rounded_rectangle((cx - pw / 2 - 30, y0 - 10, cx + pw / 2 + 30, y0 + hc + 6), radius=22, fill=(8, 8, 9, 205))
    im.alpha_composite(box)
    im.alpha_composite(p, (int(cx - pw / 2), int(y0)))
    return im

def tags(W, H, a, b, vertical=False):
    """같은 와인, 다른 가격표: $10 vs $90"""
    im = layer(W, H); d = ImageDraw.Draw(im)
    cy = H * (0.4 if not vertical else 0.36)
    for i, (txt, col) in enumerate([(a, SOFT), (b, BRASS)]):
        cx = W / 2 + (-300 if i == 0 else 300) * (1 if not vertical else 0.72)
        d.rounded_rectangle((cx - 190, cy - 110, cx + 190, cy + 110), radius=20, fill=(8, 8, 9, 200), outline=col, width=4)
        d.text((cx, cy - 10), txt, font=F('xb', 110), fill=col, anchor='mm')
        d.text((cx, cy + 74), '같은 와인', font=F('m', 30), fill=INK, anchor='mm')
    return im

def hermes(W, H, vertical=False):
    def fn(t):
        prog = ease(t / 3.2)
        if not vertical:
            ch = gfx.hermes_chart('dark', 1500, 860, prog=prog, fam='pt', title=True, scale=1.0, bg=False, src=False)
            im = layer(W, H); box = layer(W, H); ImageDraw.Draw(box).rounded_rectangle((190, 70, 1730, 900), radius=24, fill=(8, 8, 9, 215)); im.alpha_composite(box)
            im.alpha_composite(ch, (210, 60)); return im
        ch = gfx.hermes_chart('dark', 1000, 760, prog=prog, fam='pt', title=True, scale=0.78, bg=False, src=False)
        im = layer(W, H); box = layer(W, H); ImageDraw.Draw(box).rounded_rectangle((30, 420, 1050, 1210), radius=24, fill=(8, 8, 9, 215)); im.alpha_composite(box)
        im.alpha_composite(ch, (40, 430)); return im
    return fn

def counter(W, H, a, b, label, vertical=False, dur=2.2):
    """가격 카운트업: a → b (만원 단위 정수)."""
    def fn(t):
        im = layer(W, H); d = ImageDraw.Draw(im)
        k = ease((t - 0.6) / dur); v = int(round(a + (b - a) * k))
        cy = H * (0.36 if not vertical else 0.30)
        big = F('xb', 150 if not vertical else 150)
        s = f'{v:,}만원'
        tw = d.textlength(s, font=big)
        panel_box(im, (W / 2 - tw / 2 - 70, cy - 150, W / 2 + tw / 2 + 70, cy + 150), 165)
        d.text((W / 2, cy - 95), label, font=F('m', 34), fill=SOFT, anchor='mm')
        d.text((W / 2, cy + 20), s, font=big, fill=BRASS if k >= 1 else INK, anchor='mm')
        if k >= 1: d.text((W / 2, cy + 115), f'{a:,}만원에서 약 +7.5%', font=F('b', 34), fill=BRASS_INK, anchor='mm')
        return im
    return fn

def endcard(W, H, vertical=False):
    im = Image.new('RGBA', (W, H), PAPER + (255,)); d = ImageDraw.Draw(im)
    cy = H * (0.36 if not vertical else 0.38)
    d.text((W / 2, cy - 120), 'BRAND INSIGHT', font=F('b', 40), fill=BRASS, anchor='mm')
    d.text((W / 2, cy - 30), '세상의 모든 브랜드에는 이유가 있다', font=F('xb', 64 if not vertical else 58), fill=INK, anchor='mm')
    d.text((W / 2, cy + 40), 'Behind Every Brand, There Is a Reason.', font=F('m', 32), fill=SOFT, anchor='mm')
    fb, fr = F('xb', 92), F('r', 92)
    tw = d.textlength('브', font=fb) + d.textlength('동산', font=fr)
    x = W / 2 - tw / 2; y = cy + 190
    d.text((x, y), '브', font=fb, fill=INK, anchor='lm'); d.text((x + d.textlength('브', font=fb) + 2, y), '동산', font=fr, fill=SOFT, anchor='lm')
    d.text((W / 2, y + 100), '전체 분석 · brandongsan.com', font=F('m', 32), fill=FAINT, anchor='mm')
    d.text((W / 2, y + 150), 'A suenai Company.', font=F('l', 26), fill=FAINT, anchor='mm')
    return im
