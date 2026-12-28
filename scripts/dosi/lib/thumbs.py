# -*- coding: utf-8 -*-
"""도시이야기 썸네일 3장: 본편 1280×720 + 쇼츠 1080×1920 ×2. 사용: python3 thumbs.py <에피소드 폴더>
규칙: 구글 어스 화면 금지, 건물 하나를 크게 잡은 사진 금지, 그라데이션 금지(단색 띠), 황동 숫자는 하나.
설정: script.EP['thumbs'] = {LONG(+LONG_B·LONG_C): {clip, t | img, credit, lines[3], sub, accent}, S1/S2(/S3): {kind: 'photo'|'overlay', clip, t | img, big, small, cx, cy}}
"""
import os, sys, json, subprocess, importlib.util
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dosi_gfx as G
from shapely.geometry import shape
EPD = sys.argv[1]
spec = importlib.util.spec_from_file_location('script', os.path.join(EPD, 'script.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
EP = S.EP; T = EP['thumbs']; GEO = json.load(open(EP['geo'])); O = EP['work'] + 'thumb/'; os.makedirs(O, exist_ok=True)
FP = '/tmp/fonts/'; NX = '/tmp/nanum/NanumGothic-ExtraBold.ttf'; NR = '/tmp/nanum/NanumGothic-Regular.ttf'
XB, B, M = FP + 'Pretendard-ExtraBold.otf', FP + 'Pretendard-Bold.otf', FP + 'Pretendard-Medium.otf'
BG = (8, 8, 9); CREAM = (244, 241, 234); SOFT = (185, 181, 172); FAINT = (150, 148, 142); BRASS = (200, 164, 92)
F = lambda p, s: ImageFont.truetype(p, s)
def wordmark(d, x, y, size, anchor='l'):
    fb, fr = F(NX, size), F(NR, size); wb = d.textlength('브', font=fb); wr = d.textlength('동산', font=fr)
    x0 = x if anchor == 'l' else x - (wb + wr) / 2
    d.text((x0, y), '브', font=fb, fill=CREAM, anchor='lm'); d.text((x0 + wb + size * 0.04, y), '동산', font=fr, fill=SOFT, anchor='lm')
def frame(clip, t):
    p = O + f'f_{clip}_{t}.jpg'
    if not os.path.exists(p): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', EP['px'] + f'px_{clip}.mp4', '-frames:v', '1', '-q:v', '2', p], check=True)
    return Image.open(p).convert('RGB')
def crop(im, w, h, cx=0.5, cy=0.5):
    r = w / h
    if im.width / im.height > r: nw = int(im.height * r); x = int((im.width - nw) * cx); im = im.crop((x, 0, x + nw, im.height))
    else: nh = int(im.width / r); y = int((im.height - nh) * cy); im = im.crop((0, y, im.width, y + nh))
    return im.resize((w, h), Image.LANCZOS)
def fit_font(d, text, path, size, maxw):
    while size > 40 and d.textlength(text, font=F(path, size)) > maxw: size -= 2
    return F(path, size)
N = EP['names']

# 1) 본편 1280×720: 사진 왼쪽 + 오른쪽 단색 띠. 세계 도시 이야기(2026.12~)는 3안(LONG·LONG_B·LONG_C → -thumbnail.jpg / -thumbnail-B / -thumbnail-C)
LABEL = EP['series_label'] if EP.get('series_label') else f"세계 도시 이야기 No.{EP['no']:03d}" if EP.get('series_id') else f"도시이야기 {EP['no']}"
LONGS = [k for k in ('LONG', 'LONG_B', 'LONG_C') if k in T]
for key in LONGS:
    c = T[key]; suf = '' if key == 'LONG' else '-' + key[-1]
    src = Image.open(c['img']).convert('RGB') if c.get('img') else frame(c['clip'], c['t'])
    im = crop(src, 1280, 720, c.get('cx', 0.3), c.get('cy', 0.5))
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.08)).enhance(1.05)
    X = 610; band = Image.new('RGBA', (1280, 720), (0, 0, 0, 0)); ImageDraw.Draw(band).rectangle((X, 0, 1280, 720), fill=BG + (238,))
    if c.get('left'):   # (cx, cy, zoom) — 왼쪽 610px에 보일 자리를 직접 고른다(원본에서 610:720 비율로 잘라 붙임)
        lx, ly, z = c['left']; h = src.height / z; w = min(h * X / 720, src.width); h = w * 720 / X
        x0 = min(max(lx * src.width - w / 2, 0), src.width - w); y0 = min(max(ly * src.height - h / 2, 0), src.height - h)
        im.paste(ImageEnhance.Contrast(src.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((X, 720), Image.LANCZOS)).enhance(1.06), (0, 0))
        band = Image.new('RGBA', (1280, 720), (0, 0, 0, 0)); ImageDraw.Draw(band).rectangle((X, 0, 1280, 720), fill=BG + (255,))
    im = Image.alpha_composite(im.convert('RGBA'), band); d = ImageDraw.Draw(im); L = X + 50
    wordmark(d, L, 70, 34); d.text((L, 150), LABEL, font=F(M, 30), fill=FAINT, anchor='lm')
    PLACE = EP['city'] if EP.get('country') in (None, '', EP['city']) else f"{EP['country']} · {EP['city']}"   # 도시국가(싱가포르)는 한 번만
    if EP.get('country'):   # 나라 이름(2026.11.29 Paul: 도시 이름만으론 어느 나라인지 모른다)
        tw = d.textlength(LABEL, font=F(M, 30)); d.text((L + tw + 24, 150), PLACE, font=fit_font(d, PLACE, B, 30, 1280 - L - tw - 40), fill=BRASS, anchor='lm')
    for k, ln in enumerate(c['lines']): d.text((L - 4, 250 + k * 100), ln, font=fit_font(d, ln, XB, 84, 1280 - L - 30), fill=CREAM, anchor='lm')
    f = F(B, 40); a = c['sub']; wa = d.textlength(a, font=f)
    d.text((L, 560), a, font=f, fill=SOFT, anchor='lm'); d.text((L + wa, 560), c['accent'], font=F(XB, 40), fill=BRASS, anchor='lm')
    cred = c.get('credit', '영상 Pexels'); fw = d.textlength(cred, font=F(M, 18))
    d.rectangle((14, 684, 30 + fw, 708), fill=(0, 0, 0)); d.text((22, 696), cred, font=F(M, 18), fill=(230, 230, 230), anchor='lm')
    im.convert('RGB').save(O + f"{N['LONG']}-thumbnail{suf}.jpg", quality=92); im.convert('RGB').save(O + f"{N['LONG']}-thumbnail{suf}.png")

# 2·3) 쇼츠 1080×1920 — 2026.11.30 Paul 확정 배치(v2): 폰 앱 쇼츠 목록은 아래 1/4을 제목·조회수가 덮고 PC 목록은 위아래를 잘라 내므로
#   제목(크게)·사진·황동 숫자를 위 200~1600 안에 모으고 맨 아래 1/4은 비워 둔다.
PH_Y, PH_H = 660, 640
SHORTS = [k for k in ('S1', 'S2', 'S3') if k in EP['shorts']]
for which in SHORTS:
    c = T[which]; t1, t2 = EP['shorts'][which]
    cv = Image.new('RGB', (1080, 1920), BG); d = ImageDraw.Draw(cv); wordmark(d, 540, 200, 44, 'm')
    if EP.get('country'): d.text((540, 300), PLACE, font=F(B, 46), fill=BRASS, anchor='mm')
    ft = min(fit_font(d, t1, XB, 124, 1010).size, fit_font(d, t2, XB, 124, 1010).size)
    d.text((540, 425), t1, font=F(XB, ft), fill=CREAM, anchor='mm')
    d.text((540, 565), t2, font=F(XB, ft), fill=CREAM, anchor='mm')
    if c['kind'] == 'overlay':
        Wm, Hm = 1080, PH_H; surf, cr = G.new_frame(Wm, Hm); city = shape(GEO[c['city']]); pj = G.Proj.fit(city.bounds, (0, 0, Wm, Hm), pad=0.06)
        cr.set_source_rgba(*G.rgb(G.LAND)); G.path_geom(cr, G.land_frame(pj, Wm, Hm), pj); cr.fill()
        G.stroke_geom(cr, city, pj, G.BRASS, 1.0, 4.0, fill_alpha=0.18)
        se = shape(GEO['seoul']); at = c['seoul_at']
        cr.set_source_rgba(*G.rgb(G.INK, 0.95)); G.path_km(cr, se, (se.centroid.x, se.centroid.y), pj, at); cr.fill()
        x, y = pj(*at); G.label(cr, '서울', x + 22, y - 30, 40, G.INK, 1.0, 'lm'); G.label(cr, c.get('city_label', EP['city']), *pj(*(c.get('city_label_at') or (city.bounds[2] - 1.0, city.bounds[3] - 0.3))), 44, G.BRASS, 1.0, 'rm')
        cv.paste(Image.frombytes('RGB', (Wm, Hm), G.to_bytes(surf, Wm, Hm)), (0, PH_Y)); d = ImageDraw.Draw(cv)
    else:
        src = Image.open(c['img']).convert('RGB') if c.get('img') else frame(c['clip'], c['t'])   # img: 정지 사진(출처는 credit)
        ph = crop(src, 1080, PH_H, c.get('cx', 0.5), c.get('cy', 0.5))
        ph = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(ph).enhance(1.15)).enhance(1.08)).enhance(1.06)
        cv.paste(ph, (0, PH_Y)); d = ImageDraw.Draw(cv)
        d.text((1050, PH_Y + PH_H - 22), c.get('credit', '영상 Pexels'), font=F(M, 22), fill=(230, 230, 230), anchor='rd', stroke_width=2, stroke_fill=(0, 0, 0))
    d.text((540, 1430), c['big'], font=fit_font(d, c['big'], XB, 210, 1000), fill=BRASS, anchor='mm')
    d.text((540, 1590), c['small'], font=F(B, 44), fill=SOFT, anchor='mm')
    cv.save(O + f"{N[which]}-thumbnail.jpg", quality=92); cv.save(O + f"{N[which]}-thumbnail.png")

ims = [Image.open(O + f"{N['LONG']}-thumbnail{'' if k == 'LONG' else '-' + k[-1]}.jpg").resize((640, 360)) for k in LONGS]
sh = [Image.open(O + f"{N[w]}-thumbnail.jpg").resize((304, 540)) for w in SHORTS]
s = Image.new('RGB', (max(640 * len(ims), 314 * len(sh)), 360 + 10 + 540), 'white')
for i, im in enumerate(ims): s.paste(im, (i * 640, 0))
for i, im in enumerate(sh): s.paste(im, (i * 314, 370))
s.save(O + 'thumbs_prev.jpg', quality=85)
print('ok')
