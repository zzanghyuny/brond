#!/usr/bin/env python3
"""'예상 프리미엄 공개' 쇼츠 (2026.12.15 Paul 기획, 첫 편 남한산성입구역 한신더휴 아르크엘).

구성(약 42초): 훅 → 점수 대결(교통·생활교육·상품·브랜드, 항목별 위성지도·공식 이미지) → 연식 → 비교단지 A·B 보정(막대가 줄었다 늘어남)
              → 평균·적정가 → 카운트다운(화면 두 번 터치 3·2·1) → 암전 → 결과보고서 한 장 위 예상 프리미엄(1.2초, 끝나면 처음으로 이어짐).
데이터는 청약 언박싱 분석 값(평점·KB 일반가·보정 배율)을 reveal/<키>.json에 그대로 옮겨 쓴다. 새로 계산하지 않는다.
나레이션 edge-tts InJoon +39%. 안전 영역: 본문 x 70~880, y 200~1500(유튜브 쇼츠 버튼·제목에 안 가림).

  python3 make_reveal.py reveal/<키>.json tts
  python3 make_reveal.py reveal/<키>.json stills 1.0 5.0 ...
  python3 make_reveal.py reveal/<키>.json            # 렌더 → $REVEAL_OUT/<out>.mp4 + 썸네일 3종
  python3 make_reveal.py reveal/<키>.json thumb      # 썸네일 3종만
글꼴: /tmp/fonts/Pretendard-{Medium,SemiBold,Bold,ExtraBold,Black}.otf
"""
import os, sys, json, wave, subprocess, asyncio, ssl, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audio_orig, sfx

C = json.load(open(sys.argv[1], encoding='utf8'))
IMG = C['img']
OUT = os.environ.get('REVEAL_OUT', '/tmp/reveal-out/')
TTS = os.path.join(os.environ.get('REVEAL_TTS', '/tmp/reveal-tts/'), C['out']) + '/'
FONTS = os.environ.get('BRIEF_FONTS', '/tmp/fonts/')
VOICE = C['voice']
W, H, FPS, SR = 1080, 1920, 30, 44100
L, R = 70, 880
CX = (L + R) // 2
BG = (8, 8, 9); INK = (246, 244, 238); SOFT = (178, 175, 168); FAINT = (128, 126, 120)
CARD = (18, 18, 20); HAIR = (48, 47, 46); BR = (200, 164, 92); BR_INK = (222, 194, 132)
MINUS = (240, 138, 102)
SX0, SY0, SX1, SY1 = 70, 340, 880, 1090          # 무대(항목별 시각 자료)
BY0, BY1 = 1130, 1480                            # 점수판

# ------------------------------------------------------------------ 나레이션
def wav_len(p):
    with wave.open(p) as w: return w.getnframes() / w.getframerate()

def make_tts():
    import edge_tts, edge_tts.communicate as EC
    ca = '/root/.ccr/ca-bundle.crt'
    if os.path.exists(ca): EC._SSL_CTX = ssl.create_default_context(cafile=ca)
    os.makedirs(TTS, exist_ok=True)
    for k, text in C['narration'].items():
        mp3 = TTS + f'{k}.mp3'
        asyncio.run(edge_tts.Communicate(text, VOICE[0], rate=VOICE[1], pitch=VOICE[2], proxy=os.environ.get('HTTPS_PROXY') or None).save(mp3))
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', mp3, '-af',
                        'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse',
                        '-ar', str(SR), '-ac', '1', TTS + f'{k}.wav'], check=True)

# ------------------------------------------------------------------ 시간표
T0 = {}; DURS = {}; _t = 0.0
for k, d in C['timeline']:
    T0[k] = _t; DURS[k] = d; _t += d
DUR = _t
ORDER = [k for k, _ in C['timeline']]
NAR_AT = {'hook': 0.35, 'traffic': 0.55, 'life': 0.5, 'prod': 0.4, 'brand': 0.5, 'age': 0.4, 'count': 0.25}
EX_AT = C['ex_at']
CD0 = T0['count'] + C['cd_at']            # 3·2·1 시작(3이 뜨는 시각)
CD_STEP = 0.95
REVEAL = T0['result']              # 결과 공개 시각

if len(sys.argv) > 2 and sys.argv[2] == 'tts':
    make_tts()
    for k in C['narration']:
        n = wav_len(TTS + f'{k}.wav'); lim = DURS.get(k)
        print(k, round(n, 2), '/', lim, '' if (lim is None or n + NAR_AT.get(k, 0) <= lim + 0.05) else '  ← 길다')
    sys.exit(0)

# ------------------------------------------------------------------ 도구
_f = {}
WN = {'M': 'Medium', 'S': 'SemiBold', 'B': 'Bold', 'X': 'ExtraBold', 'K': 'Black'}
def F(px, w='B'):
    k = (int(px), w)
    if k not in _f: _f[k] = ImageFont.truetype(FONTS + f'Pretendard-{WN[w]}.otf', int(px))
    return _f[k]
def clamp(x): return max(0.0, min(1.0, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def lerp(a, b, t): return a + (b - a) * t

def text(img, xy, s, px, color=INK, w='B', anchor='l', alpha=1.0, maxw=None, track=0):
    if alpha <= 0.01 or not s: return 0
    while maxw and px > 18 and F(px, w).getlength(s) + track * len(s) > maxw: px -= 2
    f = F(px, w); tw = f.getlength(s) + track * max(0, len(s) - 1)
    x, y = xy
    if anchor == 'c': x -= tw / 2
    elif anchor == 'r': x -= tw
    pad = int(px * 0.35)
    m = Image.new('L', (int(tw) + 2 * pad, int(px * 1.45) + pad), 0); d = ImageDraw.Draw(m)
    if track:
        cx = pad
        for ch in s: d.text((cx, 0), ch, font=f, fill=int(255 * alpha)); cx += f.getlength(ch) + track
    else: d.text((pad, 0), s, font=f, fill=int(255 * alpha))
    img.paste(Image.new('RGB', m.size, color), (int(x) - pad, int(y)), m)
    return tw

def rrect(img, box, fill=None, alpha=1.0, radius=0, outline=None, width=2, oalpha=None):
    if alpha <= 0.01: return
    x0, y0, x1, y1 = [int(v) for v in box]
    if x1 <= x0 or y1 <= y0: return
    lay = Image.new('RGBA', (x1 - x0, y1 - y0), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), radius=radius,
                        fill=(fill + (int(255 * alpha),)) if fill else None,
                        outline=(outline + (int(255 * (oalpha if oalpha is not None else alpha)),)) if outline else None, width=width)
    img.paste(lay, (x0, y0), lay)

def ring(img, c, r, color, width, alpha):
    if alpha <= 0.01 or r <= 0: return
    x, y = c; rr = int(r) + width
    lay = Image.new('RGBA', (2 * rr + 2, 2 * rr + 2), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse((rr - r, rr - r, rr + r, rr + r), outline=color + (int(255 * alpha),), width=width)
    img.paste(lay, (int(x - rr), int(y - rr)), lay)

def dot(img, c, r, color, alpha=1.0, outline=(255, 255, 255), ow=5):
    x, y = c; rr = int(r) + ow
    lay = Image.new('RGBA', (2 * rr + 2, 2 * rr + 2), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse((rr - r, rr - r, rr + r, rr + r), fill=color + (int(255 * alpha),), outline=outline + (int(255 * alpha),), width=ow)
    img.paste(lay, (int(x - rr), int(y - rr)), lay)

def pulse(img, c, t, a=1.0, scale=1.0):
    for k in range(3):
        ph = (t * 0.8 + k / 3) % 1.0
        ring(img, c, (28 + 150 * ph) * scale, BR, 5, a * (1 - ph) * 0.9)
    dot(img, c, 22 * scale, BR, a)

def line(img, pts, color, width, alpha, dash=None):
    if alpha <= 0.01 or len(pts) < 2: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if dash:
        (x0, y0), (x1, y1) = pts[0], pts[-1]
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / (dash * 2)))
        for i in range(n):
            a0, a1 = i / n, (i + 0.5) / n
            d.line([(lerp(x0, x1, a0), lerp(y0, y1, a0)), (lerp(x0, x1, a1), lerp(y0, y1, a1))], fill=color + (int(255 * alpha),), width=width)
    else:
        d.line(pts, fill=color + (int(255 * alpha),), width=width, joint='curve')
    img.paste(lay, (0, 0), lay)

def merc(lon, lat, z):
    ws = 512 * 2 ** z
    return (lon + 180) / 360 * ws, (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * ws

def P(ll, view):
    """경위도 → 위성 이미지(1080×1920) 위 픽셀."""
    lon0, lat0, z = C['views'][view]
    (cx, cy), (x, y) = merc(lon0, lat0, z), merc(ll[0], ll[1], z)
    return [(x - cx) * 2 + 540, (y - cy) * 2 + 960]

_im = {}
def load(name):
    if name not in _im: _im[name] = Image.open(IMG + name).convert('RGB')
    return _im[name]

def kb(src, t, z0, z1, cx0, cy0, cx1, cy1, ow, oh):
    sw, sh = src.size; k = ease(t)
    z = lerp(z0, z1, k); cx = lerp(cx0, cx1, k) * sw; cy = lerp(cy0, cy1, k) * sh
    ar = ow / oh
    bw = min(sw, sh * ar) / z; bh = bw / ar
    x0 = min(max(0, cx - bw / 2), sw - bw); y0 = min(max(0, cy - bh / 2), sh - bh)
    out = src.resize((ow, oh), Image.BILINEAR, box=(x0, y0, x0 + bw, y0 + bh))
    s = ow / bw
    return out, (lambda p: ((p[0] - x0) * s, (p[1] - y0) * s))

rng = np.random.default_rng(7)
GRAIN = [np.repeat(np.repeat(rng.normal(0, 1, (H // 2, W // 2, 1)).astype(np.float32), 2, 0), 2, 1) for _ in range(6)]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.38 * np.clip(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2, 0, 1) ** 1.2)[..., None]
def finish(img, fi):
    a = np.asarray(img).astype(np.float32) * VIG + GRAIN[fi % 6] * 2.2
    return np.clip(a, 0, 255).astype(np.uint8)

def darken(im, amount):
    return ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.85)).enhance(amount)

def shade_tb(im, top=0.30, bot=0.62, ka=0.88, kb_=0.92):
    a = np.asarray(im).astype(np.float32)
    y = np.linspace(0, 1, im.size[1])[:, None]
    s = np.maximum(np.clip(1 - y / top, 0, 1) ** 1.4 * ka, np.clip((y - bot) / (1 - bot), 0, 1) ** 1.2 * kb_)[..., None]
    return Image.fromarray((a * (1 - s) + np.array(BG) * s).astype(np.uint8))

def fullbg(name, amount=0.5, blur=0):
    key = f'bg:{name}:{amount}:{blur}'
    if key not in _im:
        im = load(name)
        if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
        _im[key] = darken(im, amount)
    return _im[key].copy()

_mask = {}
def rmask(w, h, r=26):
    k = (w, h, r)
    if k not in _mask:
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=r, fill=255); _mask[k] = m
    return _mask[k]

def stage_paste(img, pic, a=1.0):
    """무대 영역에 이미지를 둥근 모서리로 붙이고 테두리."""
    w, h = SX1 - SX0, SY1 - SY0
    m = rmask(w, h)
    if a < 1: m = m.point(lambda v: int(v * a))
    img.paste(pic, (SX0, SY0), m)
    rrect(img, (SX0, SY0, SX1, SY1), None, a, 26, HAIR, 3)

def fit_kb(pts, margin=110):
    """점들이 모두 무대 안에 들어오도록 켄 번스 확대·중심을 정한다."""
    ow, oh = SX1 - SX0, SY1 - SY0
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    bw, bh = max(xs) - min(xs) + 2 * margin, max(ys) - min(ys) + 2 * margin
    z = max(1.0, min(1080 / bw, (1080 / (ow / oh)) / bh))
    return (max(1.0, z * 0.9), z, (min(xs) + max(xs)) / 2 / W, (min(ys) + max(ys)) / 2 / H, (min(xs) + max(xs)) / 2 / W, (min(ys) + max(ys)) / 2 / H)

def stage_sat(img, name, t, kbp, dark=0.92):
    z0, z1, cx0, cy0, cx1, cy1 = kbp
    pic, tf = kb(load(name), t, z0, z1, cx0, cy0, cx1, cy1, SX1 - SX0, SY1 - SY0)
    pic = darken(pic, dark)
    a = np.asarray(pic).astype(np.float32); yv = np.linspace(0, 1, pic.size[1])[:, None, None]
    sh = np.clip((yv - 0.68) / 0.32, 0, 1) ** 1.1 * 0.78
    pic = Image.fromarray((a * (1 - sh) + np.array(BG, np.float32) * sh).astype(np.uint8))
    stage_paste(img, pic)
    return lambda p: (tf(p)[0] + SX0, tf(p)[1] + SY0)

def pin(img, c, label, a, color=INK, sub=None, side='r', dotc=None, px=36):
    if a <= 0.01: return
    x, y = c
    dot(img, (x, y), 15, dotc or color, a, (10, 10, 10), 4)
    lw = F(px, 'K').getlength(label)
    chip_w = lw + 34; bx = x + 26 if side == 'r' else x - 26 - chip_w
    rrect(img, (bx, y - 30, bx + chip_w, y + 30), (10, 10, 11), 0.88 * a, 18, color, 2, 0.8 * a)
    text(img, (bx + 17, y - px * 0.58), label, px, color, 'K', 'l', a)
    if sub:
        sw = F(26, 'B').getlength(sub) + 28
        rrect(img, (bx, y + 36, bx + sw, y + 76), BR, a, 14)
        text(img, (bx + 14, y + 41), sub, 26, BG, 'K', 'l', a)

# ------------------------------------------------------------------ 점수 상태
AX = C['axes']
AX_SCENES = ['traffic', 'life', 'prod', 'brand']
RV = 1.55                                   # 항목 점수가 올라가는 시점(장면 안, 초)
def board_state(t):
    """각 열의 누적 점수(애니메이션 중간값)와 지금 항목 +점수."""
    tot = [0.0, 0.0, 0.0]; gain = [0.0, 0.0, 0.0]; cur = -1; gk = 0.0
    for i, k in enumerate(AX_SCENES):
        s = T0[k]; p = ease((t - s - RV) / 0.9)
        for c in range(3):
            tot[c] += AX[i]['v'][c] * p
        if s <= t < s + DURS[k] + 0.001:
            cur = i; gk = p
            for c in range(3): gain[c] = AX[i]['v'][c]
    return tot, gain, cur, gk

def sum_cols():
    return [sum(a['v'][c] for a in AX) for c in range(3)]

def board(img, t, a=1.0):
    tot, gain, cur, gk = board_state(t)
    geo = [(L, 340), (L + 360, 215), (L + 595, 215)]
    for c in range(3):
        x0, cw = geo[c]; site = c == 0
        top = BY0 - 34 if site else BY0
        if site:
            rrect(img, (x0 - 4, top - 4, x0 + cw + 4, BY1 + 4), (36, 30, 18), a, 30, BR, 6, a)
        else:
            rrect(img, (x0, top, x0 + cw, BY1), CARD, 0.92 * a, 24, HAIR, 2, a)
        col = C['cols'][c]
        text(img, (x0 + 22, top + 16), '해당 단지 · ' + col['tag'] if site else col['tag'], 28 if site else 24, BR if site else FAINT, 'K' if site else 'B', 'l', a, maxw=cw - 30)
        text(img, (x0 + 22, top + 54), col['name'], 46 if site else 28, INK, 'K', 'l', a, maxw=cw - 36)
        v = int(round(tot[c])); sp = 150 if site else 96
        text(img, (x0 + 20, top + (104 if site else 98)), str(v), sp, BR_INK if site else SOFT, 'K', 'l', a)
        tw = F(sp, 'K').getlength(str(v))
        text(img, (x0 + 26 + tw, top + (104 if site else 98) + sp * 0.72), '/100', 28 if site else 22, FAINT, 'B', 'l', a)
        rrect(img, (x0 + 22, BY0 + 276, x0 + cw - 22, BY0 + 288), HAIR, a, 6)
        rrect(img, (x0 + 22, BY0 + 276, x0 + 22 + (cw - 44) * clamp(tot[c] / 100), BY0 + 288), BR if site else SOFT, a, 6)
        if cur >= 0 and gk > 0.02:
            g = gain[c]
            win = g == max(AX[cur]['v']) and AX[cur]['v'].count(g) < 3
            chip = f"{AX[cur]['k']} +{g}" if site else f"+{g}"
            ca = a * ease(gk * 3)
            rrect(img, (x0 + 22, BY0 + 304, x0 + cw - 22, BY0 + 342), BR if (win or site) else (30, 30, 32), ca, 18, None)
            text(img, (x0 + cw / 2, BY0 + 307), chip, 28, BG if (win or site) else INK, 'K', 'c', ca, maxw=cw - 50)

# ------------------------------------------------------------------ 공통 화면 요소
CHAPS = ['교통', '생활·교육', '상품', '브랜드', '연식', '공개', '근거']
CH_AT = {'traffic': 0, 'life': 1, 'prod': 2, 'brand': 3, 'age': 4, 'count': 5, 'result': 5, 'explain': 6, 'hook': -1}
def header(img, key, lt, a=1.0):
    ci = CH_AT.get(key, -1)
    text(img, (L, 62), '브동산', 30, BR, 'K', 'l', a)
    text(img, (L + 98, 64), '예상 프리미엄 분석 · ' + C['name2'], 27, SOFT, 'M', 'l', a, maxw=R - L - 100)
    n = len(CHAPS); gap = 10; sw = (R - L - gap * (n - 1)) / n; y = 124
    for i, name in enumerate(CHAPS):
        x0 = L + i * (sw + gap)
        rrect(img, (x0, y, x0 + sw, y + 7), HAIR, a, 3)
        fill = 1.0 if i < ci else (clamp(lt / DURS[key]) if i == ci else 0.0)
        if fill > 0: rrect(img, (x0, y, x0 + sw * fill, y + 7), BR, a, 3)
        text(img, (x0, y + 16), name, 21, BR if i == ci else (SOFT if i < ci else FAINT), 'B' if i == ci else 'M', 'l', a, maxw=sw)

def title(img, lt, num, name, sub=None, mx=None, y=206):
    a = ease((lt - 0.05) / 0.3); k = eo((lt - 0.05) / 0.45)
    text(img, (L, y + 6 + (1 - k) * 16), num, 44, BR, 'K', 'l', a)
    tw = text(img, (L + 78, y - 8 + (1 - k) * 28), name, 92, INK, 'K', 'l', a, maxw=520)
    if mx: text(img, (R, y + 36), f'만점 {mx}', 32, FAINT, 'B', 'r', a)
    if sub: text(img, (L + 2, y + 104), sub, 30, SOFT, 'M', 'l', ease((lt - 0.3) / 0.3), maxw=R - L)

def footer(img, a=1.0):
    text(img, (L, 1512), C['src'], 21, FAINT, 'M', 'l', a, maxw=R - L)

def base(img_name=None, amount=0.34, blur=24):
    return fullbg(img_name or 'open.jpg', amount, blur)

# ------------------------------------------------------------------ 장면
def sc_hook(t):
    d = DURS['hook']
    im = load('open.jpg')
    sp0 = P(C['pts']['site'], 'open')
    pic, tf = kb(shade_tb(darken(im, 0.7), 0.30, 0.50), t / d, 1.0, 1.3, sp0[0] / W, sp0[1] / H, sp0[0] / W, sp0[1] / H, W, H)
    img = pic; sp = tf(sp0)
    pulse(img, sp, t, ease((t - 0.2) / 0.5), 1.1)
    text(img, (CX, 168), '새 청약 단지', 56, BR, 'B', 'c', ease((t - 0.05) / 0.3))
    k = eo((t - 0.15) / 0.6)
    text(img, (CX, 252 + (1 - k) * 36), C['name1'], 112, INK, 'K', 'c', ease((t - 0.15) / 0.4), maxw=860, track=-2)
    text(img, (CX, 390 + (1 - k) * 36), C['name2'], 112, INK, 'K', 'c', ease((t - 0.3) / 0.4), maxw=860, track=-2)
    text(img, (CX, 540), C['region'], 36, SOFT, 'M', 'c', ease((t - 0.7) / 0.4))
    pa = ease((t - 1.1) / 0.35); pk = eo((t - 1.1) / 0.5)
    w = 372 * pk
    rrect(img, (CX - w, 1150, CX + w, 1262), BR, pa, 56)
    text(img, (CX, 1167), '예상 프리미엄 분석', 66, BG, 'K', 'c', pa, maxw=700)
    pa2 = ease((t - 1.9) / 0.4)
    text(img, (CX, 1292), f"84㎡ 평균 분양가 {C['price']:.2f}억", 44, INK, 'X', 'c', pa2)
    text(img, (CX, 1352), '→ 적정가는 얼마일까?', 36, BR_INK, 'B', 'c', pa2)
    text(img, (24, 1888), '© Mapbox © Maxar', 20, FAINT, 'M', 'l', 1)
    return img

def axis_bg():
    return Image.new('RGB', (W, H), BG)

def sc_traffic(t, key='traffic'):
    img = axis_bg(); lt = t
    sa = stage_sat(img, 'tr.jpg', lt / DURS[key], fit_kb([P(C['pts']['site'], 'tr'), P(C['pts']['station'], 'tr')]))
    site, st = sa(P(C['pts']['site'], 'tr')), sa(P(C['pts']['station'], 'tr'))
    la = ease((lt - 0.5) / 0.6)
    ex = lerp(site[0], st[0], eo((lt - 0.5) / 0.7)); ey = lerp(site[1], st[1], eo((lt - 0.5) / 0.7))
    line(img, [site, (ex, ey)], BR, 7, la)
    pulse(img, site, lt, ease((lt - 0.1) / 0.4), 0.75)
    pin(img, st, '남한산성입구역', ease((lt - 1.0) / 0.3), INK, '8호선', 'r')
    mx, my = (site[0] + st[0]) / 2, (site[1] + st[1]) / 2
    text(img, (SX0 + 24, SY1 - 150), '직선 250m 이내', 62, BR_INK, 'K', 'l', ease((lt - 1.1) / 0.3), maxw=700)
    text(img, (SX0 + 26, SY1 - 78), '공고 기준 · 300m 이내 16점 · 500m 이내 12점', 28, SOFT, 'B', 'l', ease((lt - 1.2) / 0.3), maxw=770)
    pin(img, site, '아르크엘', ease((lt - 0.3) / 0.3), BR, None, 'l', BR, 32)
    title(img, lt, '01', '교통', '역까지 가까울수록 고득점', 20)
    header(img, key, lt); board(img, T0[key] + lt); footer(img)
    return img

def sc_life(t, key='life'):
    img = axis_bg(); lt = t
    sa = stage_sat(img, 'life.jpg', lt / DURS[key], fit_kb([P(C['pts'][n], 'life') for n in ('site', 'market', 'school')], 130))
    site = sa(P(C['pts']['site'], 'life')); sch = sa(P(C['pts']['school'], 'life')); mk = sa(P(C['pts']['market'], 'life'))
    pulse(img, site, lt, ease((lt - 0.1) / 0.4), 0.75)
    for j, (p, lab, sub, at) in enumerate([(mk, '금광시장', '재래시장', 0.5), (sch, '성남동초', '직선 250m 이내', 0.95)]):
        k = eo((lt - at) / 0.6)
        line(img, [site, (lerp(site[0], p[0], k), lerp(site[1], p[1], k))], BR, 6, ease((lt - at) / 0.4))
        pin(img, p, lab, ease((lt - at - 0.35) / 0.3), INK, sub, 'r' if j == 0 else 'l')
    pin(img, site, '아르크엘', ease((lt - 0.2) / 0.3), BR, None, 'l', BR, 32)
    text(img, (SX0 + 26, SY1 - 76), '주거 8 + 교육 8 = 16점 → 입지 합계 32/40', 30, BR_INK, 'B', 'l', ease((lt - 1.5) / 0.3), maxw=770)
    title(img, lt, '02', '생활·교육', '시장·학교·상권 접근성', 20)
    header(img, key, lt); board(img, T0[key] + lt); footer(img)
    return img

def doc_crop(name, box):
    k = 'doc:' + name
    if k not in _im:
        im = load(name); w, h = im.size
        _im[k] = im.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)))
    return _im[k]

def sc_prod(t, key='prod'):
    img = axis_bg(); lt = t
    shots = [('aerial.jpg', None, '236세대', '비교단지 1,000세대급 대비 소규모'), ('siteplan.jpg', None, '주차 328대', '세대당 약 1.39대'),
             ('unit-84b.jpg', (0.02, 0.10, 0.78, 0.62), '84㎡ 2개 타입', '84A 7세대 · 84B 38세대'), ('community.jpg', (0.0, 0.02, 1.0, 0.80), '커뮤니티', '북클럽·피트니스·실내골프')]
    seg = 1.1; i = min(len(shots) - 1, int(lt / seg)); st = lt - i * seg
    name, box, chip, sub = shots[i]
    src = doc_crop(name, box) if box else load(name)
    if name == 'community.jpg':
        ow, oh = SX1 - SX0, SY1 - SY0
        sc_ = min(ow / src.width, oh / src.height) * (1 + 0.05 * ease(st / seg))
        pic = Image.new('RGB', (ow, oh), (236, 230, 220))
        rs = src.resize((int(src.width * sc_), int(src.height * sc_)), Image.LANCZOS)
        pic.paste(rs, ((ow - rs.width) // 2, (oh - rs.height) // 2))
    else:
        pic, _ = kb(src, st / seg, 1.0, 1.08, 0.5, 0.5, 0.5, 0.5, SX1 - SX0, SY1 - SY0)
    pic = darken(pic, 0.95)
    stage_paste(img, pic)
    rrect(img, (SX0, SY1 - 150, SX1, SY1), (8, 8, 9), 0.78, 26)
    ka = ease(st / 0.25)
    text(img, (SX0 + 28, SY1 - 134), chip, 64, BR_INK, 'K', 'l', ka, maxw=760)
    text(img, (SX0 + 30, SY1 - 62), sub, 30, SOFT, 'B', 'l', ka, maxw=770)
    title(img, lt, '03', '상품', '세대수·주차·조망·평면', 40)
    header(img, key, lt); board(img, T0[key] + lt); footer(img)
    return img

def sc_brand(t, key='brand'):
    img = axis_bg(); lt = t
    stage_paste(img, Image.new('RGB', (SX1 - SX0, SY1 - SY0), (14, 14, 15)))
    rows = [('한신더휴', '중견 건설사 브랜드', 12), ('푸르지오', '대형 건설사 상위 브랜드', 20), ('e편한세상', '대형 건설사 상위 브랜드', 20)]
    for i, (nm, sub, v) in enumerate(rows):
        y = SY0 + 36 + i * 236; at = 0.25 + i * 0.35
        a = ease((lt - at) / 0.3); k = eo((lt - at) / 0.5)
        yo = (1 - k) * 36
        site = i == 0
        text(img, (SX0 + 36, y + yo), C['cols'][i]['tag'], 26, BR if site else FAINT, 'B', 'l', a)
        text(img, (SX0 + 36, y + 34 + yo), nm, 76, INK, 'K', 'l', a, maxw=520)
        text(img, (SX0 + 38, y + 126 + yo), sub, 28, SOFT, 'M', 'l', a, maxw=520)
        gx = eo((lt - at - 0.3) / 0.8)
        bx0, bx1 = SX0 + 36, SX1 - 36
        rrect(img, (bx0, y + 176 + yo, bx1, y + 196 + yo), HAIR, a, 10)
        rrect(img, (bx0, y + 176 + yo, bx0 + (bx1 - bx0) * v / 20 * gx, y + 196 + yo), BR if site else SOFT, a, 10)
        text(img, (SX1 - 36, y + 20 + yo), f'{int(round(v * gx))}', 100, BR_INK if site else INK, 'K', 'r', a)
        text(img, (SX1 - 36, y + 126 + yo), '/ 20점', 26, FAINT, 'B', 'r', a)
    title(img, lt, '04', '브랜드', '건설사 등급', 20)
    header(img, key, lt); board(img, T0[key] + lt); footer(img)
    return img

def sc_age(t, key='age'):
    img = axis_bg(); lt = t
    stage_paste(img, Image.new('RGB', (SX1 - SX0, SY1 - SY0), (14, 14, 15)))
    x0, x1, ty = SX0 + 135, SX1 - 120, SY0 + 230
    ga = ease((lt - 0.2) / 0.4)
    rrect(img, (x0, ty - 3, x0 + (x1 - x0) * eo((lt - 0.2) / 0.9), ty + 3), SOFT, ga, 3)
    marks = [(0.00, '2012.09', '단대푸르지오', '15년차 구축', 0.5, 1.172), (0.62, '2023.06', '금빛그랑메종1', '3년차', 1.05, 1.055), (1.00, '신축', '아르크엘', '입주 예정', 1.6, None)]
    for i, (px_, yr, nm, sub, at, mult) in enumerate(marks):
        mxp = x0 + (x1 - x0) * px_; a = ease((lt - at) / 0.3); k = eo((lt - at) / 0.5)
        site = i == 2
        dot(img, (mxp, ty), 20 if not site else 26, BR if site else SOFT, a, (10, 10, 10), 5)
        text(img, (mxp, ty - 120 - (1 - k) * 20), yr, 52, BR_INK if site else INK, 'K', 'c', a, maxw=200)
        text(img, (mxp, ty - 62), nm, 28, SOFT, 'B', 'c', a, maxw=230)
        text(img, (mxp, ty + 40), sub, 28, FAINT, 'M', 'c', a, maxw=230)
        if mult:
            ga2 = ease((lt - at - 0.5) / 0.4); gk = eo((lt - at - 0.5) / 0.8)
            cy = ty + 210
            rrect(img, (mxp - 118, cy - 24, mxp + 118, cy + 120), (24, 24, 26), ga2, 20, BR, 3)
            text(img, (mxp, cy - 8), '연식 가산', 28, SOFT, 'B', 'c', ga2)
            text(img, (mxp, cy + 28), f'×{1 + (mult - 1) * gk:.3f}', 64, BR_INK, 'K', 'c', ga2, maxw=220)
            line(img, [(mxp, ty + 90), (mxp, cy - 26)], BR, 3, ga2 * 0.9, dash=10)
    text(img, (SX0 + 40, SY1 - 150), '오래된 단지일수록 신축 대비 가산', 40, INK, 'X', 'l', ease((lt - 2.3) / 0.4), maxw=740)
    text(img, (SX0 + 42, SY1 - 84), '준공 연차 차이로 계산 · 서울·수도권 상한 ×1.2', 27, FAINT, 'M', 'l', ease((lt - 2.5) / 0.4), maxw=740)
    title(img, lt, '05', '연식', '신축 프리미엄 반영', None)
    header(img, key, lt); footer(img)
    # 점수판 대신 연식 요약 패널
    rrect(img, (L, BY0, R, BY1), CARD, 0.92, 24, HAIR, 2)
    text(img, (L + 30, BY0 + 26), '지금까지 평점 합계', 30, SOFT, 'B', 'l', 1)
    tt = sum_cols()
    for c in range(3):
        cx = L + 30 + c * 262
        text(img, (cx, BY0 + 84), C['cols'][c]['name'], 30, INK, 'K', 'l', 1, maxw=240)
        text(img, (cx, BY0 + 132), str(tt[c]), 104, BR_INK if c == 0 else INK, 'K', 'l', 1)
    text(img, (L + 30, BY0 + 268), f'SITE {tt[0]}점 → 비교단지보다 낮은 점수만큼 시세를 깎고, 연식으로 올립니다', 27, SOFT, 'M', 'l', ease((lt - 0.8) / 0.4), maxw=760)
    return img

def bar_px(v, vmax=16.0, w=770):
    return w * v / vmax

def sc_comp(t, idx):
    key = 'compA' if idx == 0 else 'compB'; d = DURS[key]
    cp = C['comps'][idx]
    img = axis_bg()
    sp = 1.0 if idx == 0 else 1.45            # B는 더 빠르게
    stage_paste(img, Image.new('RGB', (SX1 - SX0, SY1 - SY0), (14, 14, 15)))
    text(img, (L, 206), '06', 44, BR, 'K', 'l', ease(t / 0.3))
    text(img, (L + 78, 198), '보정', 92, INK, 'K', 'l', ease(t / 0.3), maxw=520)
    text(img, (L + 2, 310), f"{cp['name']} · {cp['meta']}", 30, SOFT, 'M', 'l', ease((t - 0.2) / 0.3), maxw=R - L)
    bx0 = SX0 + 40; bw = SX1 - SX0 - 80
    def row(y, label, val, vtxt, color, a, ghost=False):
        text(img, (bx0, y), label, 30, SOFT, 'B', 'l', a)
        rrect(img, (bx0, y + 52, bx0 + bw, y + 112), (26, 26, 28), a, 14)
        rrect(img, (bx0, y + 52, bx0 + bw * val / 16.0, y + 112), color, a * (0.45 if ghost else 1.0), 14)
        text(img, (bx0 + bw, y - 6), vtxt, 66, INK if not ghost else SOFT, 'K', 'r', a, maxw=360)
    # 1) KB 일반가
    t1 = 0.35 / sp; a1 = ease((t - t1) / 0.3); n1 = eo((t - t1) / (0.6 / sp))
    kbv = cp['kb']
    row(SY0 + 40, '현재 시세 · KB 일반가', kbv * n1, f'{kbv * n1:.2f}억', SOFT, a1)
    # 2) 평점 보정
    t2 = 1.45 / sp; a2 = ease((t - t2) / 0.3); n2 = eo((t - t2 - 0.25) / (0.7 / sp))
    v2 = kbv * lerp(1.0, cp['mult1'], n2)
    row(SY0 + 230, f"평점 {sum_cols()[idx + 1]}점 vs 아르크엘 {sum_cols()[0]}점 → ×{lerp(1, cp['mult1'], n2):.2f}", v2, f'{v2:.2f}억', MINUS, a2)
    # 3) 연식 가산
    t3 = 2.65 / sp; a3 = ease((t - t3) / 0.3); n3 = eo((t - t3 - 0.25) / (0.8 / sp))
    v3 = kbv * cp['mult1'] * lerp(1.0, cp['mult2'], n3)
    row(SY0 + 420, f"연식 가산 → ×{lerp(1, cp['mult2'], n3):.3f}", v3, f'{v3:.2f}억', BR, a3)
    # 결과
    t4 = 3.7 / sp; a4 = ease((t - t4) / 0.3)
    rrect(img, (SX0 + 30, SY0 + 590, SX1 - 30, SY1 - 24), (30, 26, 18), a4, 22, BR, 3)
    text(img, (SX0 + 60, SY0 + 606), '보정가', 40, BR_INK, 'B', 'l', a4)
    text(img, (SX1 - 60, SY0 + 596), f"{cp['adj']:.2f}억", 96, BR_INK, 'K', 'r', a4)
    header(img, key, t)
    # 하단 패널: 보정가 두 개 자리
    rrect(img, (L, BY0, R, BY1), CARD, 0.92, 24, HAIR, 2)
    text(img, (L + 30, BY0 + 24), '비교단지 보정가', 32, SOFT, 'B', 'l', 1)
    for j in range(2):
        x = L + 30 + j * 390
        done = (j < idx) or (j == idx and t > t4 + 0.2)
        text(img, (x, BY0 + 82), C['comps'][j]['name'], 30, INK if done else FAINT, 'B', 'l', 1, maxw=360)
        text(img, (x, BY0 + 128), f"{C['comps'][j]['adj']:.2f}억" if done else '?', 100, BR_INK if done else FAINT, 'K', 'l', 1)
    text(img, (L + 30, BY0 + 276), '두 보정가의 평균 = 브동산 적정가', 30, SOFT, 'M', 'l', 1)
    footer(img)
    return img

def sc_avg(t):
    key = 'avg'; img = axis_bg()
    stage_paste(img, Image.new('RGB', (SX1 - SX0, SY1 - SY0), (14, 14, 15)))
    text(img, (L, 206), '06', 44, BR, 'K', 'l', ease(t / 0.3))
    text(img, (L + 78, 198), '평균', 92, INK, 'K', 'l', ease(t / 0.3))
    a, b = C['comps'][0]['adj'], C['comps'][1]['adj']
    k = eo((t - 0.2) / 0.5)
    # 두 보정가 → 가운데로 합쳐짐
    for j, (v, nm) in enumerate([(a, C['comps'][0]['name']), (b, C['comps'][1]['name'])]):
        y = SY0 + 70 + j * 150
        x = lerp(SX0 + 40, CX - 150, eo((t - 0.8) / 0.5)); al = 1 - 0.7 * ease((t - 1.0) / 0.5)
        text(img, (x, y), nm, 30, SOFT, 'B', 'l', ease((t - 0.1) / 0.3) * al)
        text(img, (x, y + 40), f'{v:.2f}억', 70, INK, 'K', 'l', ease((t - 0.1) / 0.3) * al)
    fa = ease((t - 1.1) / 0.35)
    rrect(img, (SX0 + 30, SY0 + 370, SX1 - 30, SY0 + 590), (30, 26, 18), fa, 24, BR, 3)
    text(img, (SX0 + 60, SY0 + 392), '브동산 적정가', 40, BR_INK, 'B', 'l', fa)
    text(img, (SX1 - 60, SY0 + 384), f"{C['fair'] * eo((t - 1.1) / 0.6):.2f}억", 110, BR_INK, 'K', 'r', fa)
    text(img, (SX0 + 60, SY0 + 520), '(두 보정가 평균)', 28, SOFT, 'M', 'l', fa)
    pa = ease((t - 1.9) / 0.35)
    rrect(img, (SX0 + 30, SY0 + 620, SX1 - 30, SY0 + 730), (24, 24, 26), pa, 22, HAIR, 2)
    text(img, (SX0 + 60, SY0 + 650), '실제 분양가', 36, SOFT, 'B', 'l', pa)
    text(img, (SX1 - 60, SY0 + 630), f"{C['price']:.2f}억", 80, INK, 'K', 'r', pa)
    header(img, key, t)
    rrect(img, (L, BY0, R, BY1), CARD, 0.92, 24, HAIR, 2)
    text(img, (CX, BY0 + 70), '적정가와 분양가의 차이는?', 56, INK, 'K', 'c', ease((t - 2.2) / 0.3), maxw=760)
    text(img, (CX, BY0 + 170), '= 예상 프리미엄', 58, BR_INK, 'K', 'c', ease((t - 2.4) / 0.3))
    footer(img)
    return img

def hand(img, c, a, press):
    """더블탭 손가락: 원 + 눌림 파동."""
    x, y = c
    ring(img, (x, y), 36 + 60 * press, BR, 6, a * (1 - press))
    dot(img, (x, y), 30 - 6 * (1 - press) * 0, (240, 236, 226), a * 0.95, BR, 5)

def sc_count(t):
    key = 'count'; img = axis_bg()
    img.paste(fullbg('open.jpg', 0.18, 18))
    img = Image.blend(img, Image.new('RGB', (W, H), BG), 0.4)
    ta = ease((t - 0.1) / 0.3)
    text(img, (CX, 330), '화면을 두 번 터치하면', 80, INK, 'K', 'c', ta, maxw=860)
    text(img, (CX, 450), '예상 프리미엄 공개!', 96, BR_INK, 'K', 'c', ta, maxw=860)
    # 화면 두 번 터치 안내
    ha = ease((t - 0.5) / 0.3)
    rrect(img, (CX - 360, 640, CX + 360, 760), (24, 24, 26), 0.92 * ha, 60, BR, 3)
    text(img, (CX, 664), '화면 두 번 터치!', 62, INK, 'K', 'c', ha)
    # 3·2·1
    n = None; lt = t - C['cd_at']
    if lt >= 0:
        idx = int(lt / CD_STEP)
        if idx < 3: n = 3 - idx; ph = (lt - idx * CD_STEP) / CD_STEP
    if n:
        sc = 1.25 - 0.25 * eo(ph * 2.2) ; a = 1 - 0.8 * ease((ph - 0.78) / 0.22)
        txt = str(n)
        f = F(int(520 * sc), 'K'); tw = f.getlength(txt)
        text(img, (CX, 860 + (1 - sc) * 100), txt, int(520 * sc), BR_INK, 'K', 'c', a)
        ring(img, (CX, 1130), 150 + 140 * ph, BR, 6, (1 - ph) * 0.8)
    # 더블탭 손가락(3→2→1 사이 두 번)
    if t >= 0.6:
        for j, tp in enumerate((0.95, 1.25)):
            if 0 <= t - tp < 0.55:
                press = (t - tp) / 0.55; hand(img, (CX, 1330), 0.9, press)
        if t < 1.25 or t >= 2.05:
            pass
    text(img, (CX, 1400), '화면을 빠르게 두 번 터치하세요', 36, SOFT, 'M', 'c', ease((t - 0.8) / 0.3) * 0.9)
    header(img, key, t); footer(img)
    return img

def sc_blank(t):
    return Image.new('RGB', (W, H), BG)

PAPER = (244, 240, 230); PINK = (24, 22, 20)
def sc_result(t):
    img = Image.new('RGB', (W, H), (10, 10, 11))
    # 종이 한 장(결과보고서) — 배경
    px0, py0, px1, py1 = 120, 250, 960, 1500
    sh = Image.new('RGBA', (px1 - px0 + 80, py1 - py0 + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((40, 40, px1 - px0 + 40, py1 - py0 + 40), fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(22)); img.paste(sh, (px0 - 40, py0 - 30), sh)
    d = ImageDraw.Draw(img); d.rectangle((px0, py0, px1, py1), fill=PAPER)
    d.rectangle((px0, py0, px1, py0 + 150), fill=(20, 20, 22))
    text(img, (px0 + 44, py0 + 30), '브동산 청약 분석 결과보고서', 40, BR_INK, 'K', 'l', 1)
    text(img, (px0 + 44, py0 + 84), '입주자모집공고(2026.12.11) · KB 일반가 기준', 26, (190, 186, 177), 'M', 'l', 1)
    text(img, (px0 + 44, py0 + 190), C['name1'] + ' ' + C['name2'], 50, PINK, 'K', 'l', 1, maxw=px1 - px0 - 88)
    # 표
    rows = [('84㎡ 평균 분양가', f"{C['price']:.2f}억"), ('브동산 적정가', f"{C['fair']:.2f}억")]
    for i, (a, b) in enumerate(rows):
        y = py0 + 300 + i * 92
        d.line((px0 + 44, y + 80, px1 - 44, y + 80), fill=(200, 194, 180), width=3)
        text(img, (px0 + 44, y + 12), a, 38, (90, 86, 78), 'B', 'l', 1)
        text(img, (px1 - 44, y + 4), b, 54, PINK, 'K', 'r', 1)
    text(img, (px0 + 44, py0 + 520), '예상 프리미엄', 54, (90, 86, 78), 'B', 'l', 1)
    k = eo(t / 0.18)
    v = C['prem_txt'].replace('-', '−')
    text(img, ((px0 + px1) / 2 - 10, py0 + 610 - (1 - k) * 30), v, 250, (176, 70, 40), 'K', 'c', ease(t / 0.15), maxw=px1 - px0 - 60)
    # 판정 도장 — 마지막 0.5초에
    sa = ease((t - 0.42) / 0.1); ss = 1.5 - 0.5 * eo((t - 0.42) / 0.12)
    if sa > 0:
        sx, sy = px1 - 250, py0 + 1010
        R_ = int(125 * ss)
        ring(img, (sx, sy), R_, (176, 40, 40), 12, sa)
        ring(img, (sx, sy), R_ - 20, (176, 40, 40), 4, sa)
        text(img, (sx, sy - 88 * ss), C['judge'], int(120 * ss), (176, 40, 40), 'K', 'c', sa)
        text(img, (sx, sy + 52 * ss), '브동산 판정', int(28 * ss), (176, 40, 40), 'B', 'c', sa)
    text(img, (px0 + 44, py0 + 1040), f"분양가 대비 {C['pct'].replace('-', '−')}", 40, (90, 86, 78), 'B', 'l', ease((t - 0.5) / 0.15))
    text(img, (px0 + 44, py0 + 1150), '※ 브동산 모형 추정치 · 투자 권유 아님', 28, (120, 116, 108), 'M', 'l', 1)
    return img


def sc_explain(t):
    """결과 공개 뒤 한 화면 근거: 현재가 → 평점 보정 → 연령 보정 → 평균(적정가) vs 분양가, 세로 막대."""
    key = 'explain'; img = axis_bg(); P1, P2, P3, P4 = EX_AT
    text(img, (L, 206), '06', 44, BR, 'K', 'l', ease(t / 0.3))
    text(img, (L + 78, 198), '근거', 92, INK, 'K', 'l', ease(t / 0.3))
    text(img, (R, 242), '막대는 10억부터 표시', 26, FAINT, 'M', 'r', ease(t / 0.3))
    header(img, key, t)
    caps = [(P1, '① 비교단지 현재 시세 · KB 일반가'), (P2, '② 평점 보정 · 점수가 낮은 만큼 깎는다'),
            (P3, '③ 연식 가산 · 구축이라 신축 대비 올린다'), (P4, '④ 평균 = 적정가  vs  분양가')]
    for i, (pt, cap) in enumerate(caps):
        nxt = caps[i + 1][0] if i + 1 < len(caps) else 1e9
        if pt <= t < nxt:
            text(img, (L, 330), cap, 44, BR_INK, 'K', 'l', ease((t - pt) / 0.25), maxw=R - L)
    yb, vlo, vhi, hmax = 1215, 10.0, 14.2, 640
    def hh(v): return (v - vlo) / (vhi - vlo) * hmax
    d = ImageDraw.Draw(img); d.line((L, yb, R, yb), fill=HAIR, width=3)
    cw = 70; gx = [L, L + 318, L + 636]
    def col(x, v, color, a, label, lab2=None, lt=INK):
        if a <= 0.01: return
        h = hh(v) * eo(a)
        rrect(img, (x, yb - h, x + cw, yb), color, 1.0, 10)
        text(img, (x + cw / 2, yb - h - 46), f'{v:.2f}', 34, lt, 'K', 'c', ease(a * 1.6), maxw=110)
        text(img, (x + cw / 2, yb + 12), label, 22, SOFT, 'B', 'c', 1, maxw=100)
        if lab2: text(img, (x + cw / 2, yb - h - 88), lab2, 26, MINUS if lab2.startswith('×0') else BR_INK, 'K', 'c', ease(a * 1.6), maxw=120)
    for j, cp in enumerate(C['comps']):
        x = gx[j]; kbv = cp['kb']; v2 = kbv * cp['mult1']; v3 = v2 * cp['mult2']
        text(img, (x + 118, yb + 52), cp['name'][:7] if len(cp['name']) > 7 else cp['name'], 28, INK, 'K', 'c', 1, maxw=250)
        col(x, kbv, SOFT, (t - P1 - 0.2 * j) / 0.9, '현재가')
        col(x + 84, v2, MINUS, (t - P2 - 0.25 * j) / 0.9, '평점', f"×{cp['mult1']:.2f}")
        col(x + 168, v3, BR, (t - P3 - 0.25 * j) / 0.9, '연식', f"×{cp['mult2']:.3f}")
    # 평균·분양가
    x3 = gx[2] + 70
    a4 = (t - P4) / 0.9
    text(img, (x3 + 77, yb + 52), '아르크엘', 28, BR_INK, 'K', 'c', ease(a4 * 2), maxw=200)
    col(x3, C['fair'], BR_INK, a4, '적정가', None, BR_INK)
    col(x3 + 84, C['price'], (190, 188, 182), (t - P4 - 0.5) / 0.9, '분양가')
    if t > P4:
        ly = yb - hh(C['fair']); la = ease((t - P4 - 0.3) / 0.4)
        line(img, [(L, ly), (R, ly)], BR, 3, la * 0.8, dash=12)
    # 하단 결론 패널
    pa = ease((t - P4 - 1.5) / 0.35)
    rrect(img, (L, 1330, R, 1490), (30, 26, 18), pa, 26, BR, 4)
    text(img, (L + 36, 1352), '예상 프리미엄', 34, SOFT, 'B', 'l', pa)
    text(img, (L + 36, 1394), C['prem_txt'].replace('-', '−'), 84, (240, 138, 102), 'K', 'l', pa, maxw=480)
    sa = ease((t - P4 - 2.4) / 0.2)
    rrect(img, (R - 250, 1364, R - 30, 1456), (176, 40, 40), sa, 18, None)
    text(img, (R - 140, 1376), f"판정 {C['judge']}", 52, INK, 'K', 'c', sa, maxw=200)
    footer(img)
    return img

SCENES = {'hook': sc_hook, 'traffic': sc_traffic, 'life': sc_life, 'prod': sc_prod, 'brand': sc_brand, 'age': sc_age,
          'count': sc_count, 'result': sc_result, 'explain': sc_explain}
XF = 0.22
def frame(t):
    t = min(max(t, 0), DUR - 1e-3)
    i = max(j for j, k in enumerate(ORDER) if T0[k] <= t)
    k = ORDER[i]; img = SCENES[k](t - T0[k])
    if i + 1 < len(ORDER) and ORDER[i + 1] not in ('blank', 'result') and k != 'count' and t > T0[k] + DURS[k] - XF:
        nk = ORDER[i + 1]; nxt = SCENES[nk](0.0 + (t - T0[nk]) * 0 + 0.0001 + max(0, t - T0[nk]))
        img = Image.blend(img, nxt, ease((t - (T0[k] + DURS[k] - XF)) / XF))
    if k == 'count' and t > T0[k] + DURS[k] - 0.18:          # 공개 직전 하얀 번쩍
        a = ease((t - (T0[k] + DURS[k] - 0.18)) / 0.18)
        img = Image.blend(img, Image.new('RGB', (W, H), (255, 252, 244)), a * 0.9)
    if k == 'blank' and t < T0[k] + 0.12:
        pass
    return img

# ------------------------------------------------------------------ 소리
def build_audio(path):
    n = int(DUR * SR) + SR
    starts = [T0[k] for k in ORDER[1:]]
    tmp = OUT + '_music.wav'
    audio_orig.make_audio(tmp, DUR + 1.0, RISE=tuple(T0[k] for k in ORDER[1:] if k in ('traffic', 'life', 'prod', 'brand', 'age')), BOOM=((REVEAL, 0.6),))
    with wave.open(tmp) as w:
        m = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768
    mus = np.zeros((n, 2)); Lm = min(n, len(m)); mus[:Lm] = m[:Lm]
    tt = np.arange(n) / SR
    gate = np.ones(n)                                   # 공개 직전 0.15초 음악 끊김 → 공개와 함께 복귀
    g0, g1 = REVEAL - 0.15, REVEAL
    gate *= np.where((tt > g0) & (tt < g1), 0.0, 1.0)
    mus *= gate[:, None]
    nar = np.zeros(n)
    clips = {k: NAR_AT.get(k, 0) + T0[k] for k in NAR_AT}
    clips.update({'c3': CD0, 'c2': CD0 + CD_STEP, 'c1': CD0 + 2 * CD_STEP})
    clips.update({f'ex{i + 1}': T0['explain'] + EX_AT[i] for i in range(4)})
    for k, s in clips.items():
        with wave.open(TTS + f'{k}.wav') as w:
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        i = int(s * SR); nar[i:i + len(x)] += x[:max(0, n - i)]
    nar /= max(1e-6, np.abs(nar).max()); nar *= 0.85
    env = np.convolve(np.abs(nar), np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
    duck = 1.0 - 0.6 * np.clip(env / 0.08, 0, 1)
    out = mus * 0.17 * duck[:, None] + nar[:, None]
    lib = {'whoosh': sfx.whoosh(), 'lowhit': sfx.lowhit(), 'tick': sfx.tick(), 'shimmer': sfx.shimmer(), 'ping': sfx.ping()}
    ev = [(T0[k] - 0.3, 'whoosh', 0.16) for k in ORDER[1:] if k not in ('blank', 'result')]
    for i, k in enumerate(AX_SCENES): ev.append((T0[k] + RV + 0.1, 'tick', 0.3))
    for pt in EX_AT: ev.append((T0['explain'] + pt, 'tick', 0.25))
    ev.append((T0['explain'] + EX_AT[3] + 1.5, 'ping', 0.25))
    for j in range(3): ev.append((CD0 + j * CD_STEP, 'lowhit', 0.3))
    ev += [(REVEAL - 0.02, 'lowhit', 0.6), (REVEAL, 'ping', 0.3), (REVEAL + 0.42, 'lowhit', 0.35)]
    for t0, name, g in ev:
        i = int(max(0, t0) * SR); x = lib[name] * g; Lx = min(len(x), n - i)
        if Lx > 0: out[i:i + Lx] += x[:Lx, None]
    out = out[:int(DUR * SR)]
    fade = int(0.25 * SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    out = np.tanh(out * 1.05); out /= max(1e-6, np.abs(out).max()) / 0.89
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

# ------------------------------------------------------------------ 썸네일 3종 (쇼츠 안전 영역: x 90~900, y 260~1400, 하단·우측 UI 피함)
def _tbase(photo='open.jpg', bright=0.5, focus=(0.5, 0.5)):
    im = Image.new('RGB', (W, H), BG)
    ph = load(photo); r = max(W / ph.width, H / ph.height); ph = ph.resize((int(ph.width * r + 1), int(ph.height * r + 1)), Image.LANCZOS)
    l = int((ph.width - W) * focus[0]); t = int((ph.height - H) * focus[1])
    im.paste(ImageEnhance.Brightness(ph.crop((l, t, l + W, t + H))).enhance(bright), (0, 0))
    return im

def _tfit(txt, px, w, mx):
    while px > 24 and F(px, w).getlength(txt) > mx: px -= 2
    return px

def _tt(im, xy, s, px, color, w='K', anchor='c', stroke=8):
    d = ImageDraw.Draw(im)
    px = _tfit(s, px, w, 800)
    d.text(xy, s, font=F(px, w), fill=color, anchor={'c': 'mm', 'l': 'lm', 'r': 'rm'}[anchor], stroke_width=stroke, stroke_fill=(8, 8, 9))

def thumb_a(path):
    """A: 단지명 + '예상 프리미엄 알려줄게' + 흐린 숫자 박스."""
    im = _tbase('open.jpg', 0.42, (0.5, 0.45)); d = ImageDraw.Draw(im)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for y in range(H): od.line([(0, y), (W, y)], fill=BG + (int(150 * max(0, 1 - abs(y - 800) / 800)),))
    im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'); d = ImageDraw.Draw(im)
    _tt(im, (W / 2 - 20, 340), '새 청약 단지', 60, BR_INK, 'B', 'c', 5)
    _tt(im, (W / 2 - 20, 470), C['name1'], 120, INK, 'K', 'c', 9)
    _tt(im, (W / 2 - 20, 610), C['name2'], 120, INK, 'K', 'c', 9)
    _tt(im, (W / 2 - 20, 820), '예상 프리미엄', 112, BR_INK, 'K', 'c', 9)
    _tt(im, (W / 2 - 20, 950), '알려줄게', 112, INK, 'K', 'c', 9)
    # 흐린 숫자 박스
    bx = Image.new('RGBA', (700, 220), (0, 0, 0, 0)); bd = ImageDraw.Draw(bx)
    bd.rounded_rectangle((0, 0, 699, 219), radius=60, fill=BR + (255,))
    bd.text((350, 112), '? , ? ? ? 만', font=F(110, 'K'), fill=BG + (255,), anchor='mm')
    bx = bx.filter(ImageFilter.GaussianBlur(7))
    im.paste(bx, (W // 2 - 20 - 350, 1100), bx)
    im.save(path)

def thumb_b(path):
    """B: 결과보고서 종이에 금액을 검게 가린 '비공개' 문서."""
    im = Image.new('RGB', (W, H), (12, 12, 13)); d = ImageDraw.Draw(im)
    px0, py0, px1, py1 = 110, 330, 910, 1390
    sh = Image.new('RGBA', (px1 - px0 + 80, py1 - py0 + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((40, 40, px1 - px0 + 40, py1 - py0 + 40), fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(22)); im.paste(sh, (px0 - 40, py0 - 30), sh)
    d.rectangle((px0, py0, px1, py1), fill=PAPER); d.rectangle((px0, py0, px1, py0 + 120), fill=(20, 20, 22))
    d.text((px0 + 40, py0 + 60), '청약 분석 결과보고서', font=F(48, 'K'), fill=BR_INK, anchor='lm')
    d.text((px0 + 40, py0 + 190), C['name1'], font=F(_tfit(C['name1'], 84, 'K', 700), 'K'), fill=PINK, anchor='lm')
    d.text((px0 + 40, py0 + 290), C['name2'], font=F(_tfit(C['name2'], 84, 'K', 700), 'K'), fill=PINK, anchor='lm')
    d.line((px0 + 40, py0 + 360, px1 - 40, py0 + 360), fill=(200, 194, 180), width=4)
    d.text((px0 + 40, py0 + 450), '예상 프리미엄', font=F(70, 'K'), fill=(90, 86, 78), anchor='lm')
    d.rectangle((px0 + 40, py0 + 520, px1 - 40, py0 + 700), fill=(14, 14, 15))
    d.text(((px0 + px1) / 2, py0 + 610), '? ? ?', font=F(130, 'K'), fill=BR, anchor='mm')
    d.text((px0 + 40, py0 + 800), '분석 중 · 공개 전', font=F(54, 'K'), fill=(176, 70, 40), anchor='lm')
    d.text((px0 + 40, py0 + 900), '브동산이 알려줄게', font=F(54, 'K'), fill=PINK, anchor='lm')
    im.save(path)

def thumb_c(path):
    """C: 3·2·1 카운트다운 + 단지명."""
    im = _tbase('life.jpg', 0.32, (0.5, 0.5)); d = ImageDraw.Draw(im)
    _tt(im, (W / 2 - 20, 330), C['name2'], 108, INK, 'K', 'c', 8)
    _tt(im, (W / 2 - 20, 450), '예상 프리미엄 공개', 82, BR_INK, 'K', 'c', 7)
    d.text((W / 2 - 20, 800), '3 2 1', font=F(400, 'K'), fill=BR_INK, anchor='mm', stroke_width=12, stroke_fill=BG)
    d.rounded_rectangle((W / 2 - 20 - 330, 1130, W / 2 - 20 + 330, 1250), radius=60, fill=INK)
    d.text((W / 2 - 20, 1190), '화면 두 번 터치!', font=F(64, 'K'), fill=BG, anchor='mm')
    im.save(path)

def _aerial_bg(cx=0.48, bright=0.80):
    im = load('aerial.jpg'); w, h = im.size
    sc = H / h; im = im.resize((int(w * sc), H), Image.LANCZOS)
    x0 = int(max(0, min(im.size[0] - W, im.size[0] * cx - W / 2)))
    im = im.crop((x0, 0, x0 + W, H))
    im = ImageEnhance.Brightness(im).enhance(bright)
    a = np.asarray(im).astype(np.float32); y = np.linspace(0, 1, H)[:, None]
    sh = np.maximum(np.clip(1 - y / 0.36, 0, 1) ** 1.3 * 0.78, np.clip((y - 0.60) / 0.40, 0, 1) ** 1.2 * 0.82)[..., None]
    return Image.fromarray((a * (1 - sh) + np.array((8, 8, 9)) * sh).astype(np.uint8))

def _pill(im, cx, cy, s, px, fill, fg, padx=46, pady=22):
    tw = F(px, 'K').getlength(s); w = int(tw + 2 * padx); h = int(px * 1.25 + 2 * pady - 20)
    d = ImageDraw.Draw(im); d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), radius=h // 2, fill=fill)
    d.text((cx, cy + 2), s, font=F(px, 'K'), fill=fg, anchor='mm')

def thumb_d(path):
    """D: 조감도 배경 · 지역 → 단지명 → 청약접수일 → 예상 프리미엄 분석."""
    im = _aerial_bg(); cx = W / 2 - 20
    _tt(im, (cx, 330), '경기 성남 중원구', 58, BR_INK, 'B', 'c', 5)
    _tt(im, (cx, 450), C['name1'], 112, INK, 'K', 'c', 9)
    _tt(im, (cx, 580), C['name2'], 112, INK, 'K', 'c', 9)
    _pill(im, cx, 760, '12월 21일 청약접수', 62, BR, BG)
    _tt(im, (cx, 960), '예상 프리미엄', 104, BR_INK, 'K', 'c', 9)
    _tt(im, (cx, 1085), '분석 알려줄게', 104, INK, 'K', 'c', 9)
    im.save(path)

def thumb_e(path):
    """E: 날짜 먼저 — 12/21 청약접수, 지역·단지명, 분석 예고."""
    im = _aerial_bg(0.42, 0.85); cx = W / 2 - 20
    _tt(im, (cx, 330), '12/21 청약접수', 92, BR_INK, 'K', 'c', 8)
    _tt(im, (cx, 470), '성남 중원구 · 금광동', 54, INK, 'B', 'c', 5)
    _tt(im, (cx, 600), C['name1'], 108, INK, 'K', 'c', 9)
    _tt(im, (cx, 725), C['name2'], 108, INK, 'K', 'c', 9)
    d = ImageDraw.Draw(im); d.line((cx - 260, 840, cx + 260, 840), fill=BR, width=5)
    _tt(im, (cx, 960), '예상 프리미엄', 96, INK, 'K', 'c', 8)
    _tt(im, (cx, 1075), '분석해 드립니다', 96, BR_INK, 'K', 'c', 8)
    im.save(path)

def thumb_f(path):
    """F: 지역 칩 + 단지명, 가려진 금액 박스와 접수일 칩."""
    im = _aerial_bg(0.55, 0.82); cx = W / 2 - 20
    _pill(im, cx, 330, '성남 중원구', 52, (20, 20, 22), BR_INK, 40, 18)
    _tt(im, (cx, 470), C['name1'], 112, INK, 'K', 'c', 9)
    _tt(im, (cx, 600), C['name2'], 112, INK, 'K', 'c', 9)
    _tt(im, (cx, 800), '12월 21일 청약접수', 66, BR_INK, 'K', 'c', 6)
    bx = Image.new('RGBA', (720, 210), (0, 0, 0, 0)); bd = ImageDraw.Draw(bx)
    bd.rounded_rectangle((0, 0, 719, 209), radius=56, fill=BR + (255,))
    bd.text((360, 106), '? , ? ? ? 만', font=F(104, 'K'), fill=BG + (255,), anchor='mm')
    bx = bx.filter(ImageFilter.GaussianBlur(6)); im.paste(bx, (int(cx - 360), 930), bx)
    _tt(im, (cx, 1230), '예상 프리미엄 분석', 74, INK, 'K', 'c', 7)
    im.save(path)

def _cine_bg(cx=0.5, zoom=1.0, dark=0.55, spot=(0.5, 0.45)):
    im = load('aerial.jpg'); w, h = im.size
    sc = H / h * zoom; im = im.resize((int(w * sc), int(h * sc)), Image.LANCZOS)
    x0 = int(max(0, min(im.size[0] - W, im.size[0] * cx - W / 2))); y0 = max(0, (im.size[1] - H) // 2)
    im = im.crop((x0, y0, x0 + W, y0 + H))
    a = np.asarray(im).astype(np.float32) / 255.0
    lum = a.mean(2, keepdims=True)
    teal = np.array([0.55, 0.85, 1.0], np.float32); warm = np.array([1.15, 0.98, 0.78], np.float32)
    a = a * (teal * (1 - lum) + warm * lum)                      # 틸-오렌지 그레이딩
    a = np.clip((a - 0.5) * 1.25 + 0.5 - (1 - dark) * 0.45, 0, 1)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - spot[0] * W) / (W * 0.75)) ** 2 + ((yy - spot[1] * H) / (H * 0.55)) ** 2)
    a *= (1 - np.clip(r, 0, 1) ** 1.6 * 0.85)[..., None]
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))

def _bars(im, top=190, bot=330):
    d = ImageDraw.Draw(im); d.rectangle((0, 0, W, top), fill=(0, 0, 0)); d.rectangle((0, H - bot, W, H), fill=(0, 0, 0))

def thumb_g(path):
    """G: 시네마틱 · 큰 '예상 프리미엄 공개'."""
    im = _cine_bg(0.5, 1.05, 0.55, (0.5, 0.5)); cx = W / 2 - 20
    text(im, (cx, 300), '경기 성남 중원구  ·  12월 21일 청약접수', 36, BR_INK, 'M', 'c', track=3)
    d = ImageDraw.Draw(im); d.line((cx - 40, 375, cx + 40, 375), fill=BR, width=3)
    text(im, (cx, 410), C['name1'], 92, INK, 'X', 'c', track=2)
    text(im, (cx, 520), C['name2'], 92, INK, 'X', 'c', track=2)
    _tt(im, (cx, 880), '예상 프리미엄', 128, INK, 'K', 'c', 6)
    _tt(im, (cx, 1040), '공개', 200, BR_INK, 'K', 'c', 8)
    im.save(path)

def thumb_h(path):
    """H: 영화 포스터식 · 하단 타이틀, 가려진 금액."""
    im = _cine_bg(0.46, 1.25, 0.5, (0.5, 0.38)); cx = W / 2 - 20
    text(im, (cx, 285), 'B R O N D   P R E M I U M   R E P O R T', 30, BR_INK, 'M', 'c', track=2)
    text(im, (cx, 790), '경기 성남 중원구 · 12월 21일 청약접수', 38, INK, 'M', 'c', track=2)
    _tt(im, (cx, 900), C['name1'], 96, INK, 'K', 'c', 8)
    _tt(im, (cx, 1015), C['name2'], 96, INK, 'K', 'c', 8)
    d = ImageDraw.Draw(im); d.line((cx - 300, 1100, cx + 300, 1100), fill=BR, width=3)
    _tt(im, (cx, 1215), '예상 프리미엄 공개', 108, BR_INK, 'K', 'c', 8)
    im.save(path)

def thumb_i(path):
    """I: 와이드스크린 레터박스 띠 + 위·아래 타이틀."""
    im = _cine_bg(0.5, 1.0, 0.7, (0.5, 0.5)); cx = W / 2 - 20
    a = np.asarray(im).copy(); a[:470] = (a[:470] * 0.12).astype(np.uint8); a[1250:] = (a[1250:] * 0.12).astype(np.uint8)
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    d.line((0, 470, W, 470), fill=BR, width=3); d.line((0, 1250, W, 1250), fill=BR, width=3)
    text(im, (cx, 165), '경기 성남 중원구 · 12월 21일 청약접수', 38, BR_INK, 'M', 'c', track=2)
    _tt(im, (cx, 292), C['name1'], 90, INK, 'K', 'c', 7)
    _tt(im, (cx, 398), C['name2'], 90, INK, 'K', 'c', 7)
    _tt(im, (cx, 1330), '예상 프리미엄 공개', 112, INK, 'K', 'c', 8)
    bx = Image.new('RGBA', (560, 130), (0, 0, 0, 0)); bd = ImageDraw.Draw(bx)
    bd.rounded_rectangle((0, 0, 559, 129), radius=36, fill=BR + (255,)); bd.text((280, 66), '? , ? ? ? 만', font=F(78, 'K'), fill=BG + (255,), anchor='mm')
    bx = bx.filter(ImageFilter.GaussianBlur(5)); im.paste(bx, (int(cx - 280), 825), bx)
    im.save(path)

def _bk_thumb(path, big, bigpx, caption):
    """도시이야기 썸네일 문법: 검정 바탕 · 상단 작은 라벨 · 큰 흰 제목 2줄 · 풀폭 사진 띠 · 하단 큰 황동 숫자 + 작은 캡션."""
    im = Image.new('RGB', (W, H), (8, 8, 9)); cx = W / 2
    ph = load('aerial.jpg'); pw0, ph0 = ph.size; sc = max(W / pw0, 700 / ph0)
    ph = ph.resize((int(pw0 * sc) + 1, int(ph0 * sc) + 1), Image.LANCZOS)
    x0 = max(0, int(ph.size[0] * 0.47 - W / 2)); y0 = max(0, (ph.size[1] - 700) // 2)
    im.paste(ph.crop((x0, y0, x0 + W, y0 + 700)), (0, 640))
    text(im, (cx, 300), '경기 성남 · 12월 21일 청약접수', 38, SOFT, 'B', 'c', track=1)
    _tt(im, (cx, 405), C['name1'], 100, INK, 'K', 'c', 0)
    _tt(im, (cx, 525), C['name2'], 100, INK, 'K', 'c', 0)
    _tt(im, (cx, 1490), big, bigpx, BR_INK, 'K', 'c', 0)
    text(im, (cx, 1690), caption, 40, SOFT, 'B', 'c', track=1)
    im.save(path)

def thumb_j(path): _bk_thumb(path, '?,???만', 230, '남한산성입구역 · 예상 프리미엄 공개')
def thumb_l(path): _bk_thumb(path, '예상 프리미엄 공개', 132, '84㎡ 분양가 13.78억, 적정할까?')
def thumb_k(path): _bk_thumb(path, '얼마일까?', 190, '예상 프리미엄 · 화면 두 번 터치하면 공개')

def thumbs():
    os.makedirs(OUT, exist_ok=True)
    for tag, fn in (('A', thumb_a), ('B', thumb_b), ('C', thumb_c), ('D', thumb_d), ('E', thumb_e), ('F', thumb_f), ('G', thumb_g), ('H', thumb_h), ('I', thumb_i), ('J', thumb_j), ('K', thumb_k), ('L', thumb_l)):
        fn(OUT + f"{C['out']}-thumbnail-{tag}.png")

def render():
    name = C['out']; os.makedirs(OUT, exist_ok=True)
    vtmp = OUT + f'_{name}_v.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', vtmp], stdin=subprocess.PIPE)
    nf = int(round(DUR * FPS))
    for fi in range(nf):
        p.stdin.write(finish(frame(fi / FPS), fi).tobytes())
        if fi % 150 == 0: print('frame', fi, '/', nf, flush=True)
    p.stdin.close(); assert p.wait() == 0
    build_audio(OUT + f'_{name}.wav')
    tmp = OUT + f'_{name}.tmp.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vtmp, '-i', OUT + f'_{name}.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, OUT + f'{name}.mp4'); os.remove(vtmp)
    thumbs()
    print('done', OUT + f'{name}.mp4', round(DUR, 2))

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    cmd = sys.argv[2] if len(sys.argv) > 2 else 'render'
    if cmd == 'stills':
        print([(k, round(T0[k], 2), DURS[k]) for k in ORDER], round(DUR, 2))
        for a in sys.argv[3:]:
            Image.fromarray(finish(frame(float(a)), 0)).save(OUT + f'still_{float(a):06.2f}.png')
    elif cmd == 'thumb':
        thumbs()
    else:
        render()
