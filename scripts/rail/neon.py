# -*- coding: utf-8 -*-
"""네온 위성지도 스타일 (2026.12.11 Paul 확정 — '예시 스타일로').
어둡게 깐 Mapbox 위성 위에
  · 예상/신규 노선 = 빨간 네온 + 흰 점선(영상에서는 흐름, 처음엔 출발역부터 그려짐)
  · 기존 노선·도로 = 흰 네온 실선
  · 개발지구·생활권 = 민트 네온 점선(영상에서 천천히 흐름)
  · 환승·주요역 = 금색 원형 핀 + 금색 이름표, 신설(예정)역 = 흰 원 + 흰 이름표
정지 지도(사이트·네이버)와 프레임 묶음(쇼츠, 1080×1080) 둘 다 여기서 만든다.

spec = dict(
  center=(lon, lat, z), size=(w, h),          # 출력 px (Mapbox 요청은 w/2×h/2 @2x, 한 변 2560 이하)
  lines=[dict(pts=[(lon,lat),...], kind='route'|'exist'|'area', smooth=True, name='메트로 2', name_at=0.5)],
  areas=[dict(center=(lon,lat), r=(rx_px, ry_px), label='개략')]  # 타원 민트 점선
  points=[dict(at=(lon,lat), name='의정부', sub='1호선', kind='hub'|'new'|'poi', dx=30, dy=-10, fs=44)],
  title=('작은 머리말', '큰 제목', '부제'), foot=['줄1', '줄2'],   # 선택(쇼츠 정지 컷·썸네일용)
  credit='© Mapbox © OpenStreetMap © Maxar',
)
"""
import os, math, subprocess, urllib.request
import numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

TOKEN = open(os.environ.get('MAPBOX_TOKEN_FILE', '/home/claude/hub/token')).read().strip()
RED = (0.93, 0.16, 0.27); WHITE = (1, 1, 1); MINT = (0.18, 0.92, 0.70); GOLD = (0.90, 0.72, 0.36)
GOLD8 = (230, 184, 92)
FONTS = '/tmp/nanum/'
_NOTO = '/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'
def FB(s):
    try: return ImageFont.truetype(FONTS + 'NanumGothic-ExtraBold.ttf', s)
    except OSError: return ImageFont.truetype(_NOTO % 'Black', s)
def FR(s):
    try: return ImageFont.truetype(FONTS + 'NanumGothic-Bold.ttf', s)
    except OSError: return ImageFont.truetype(_NOTO % 'Bold', s)


def _sat(spec, cache):
    (lon, lat, z), (w, h) = spec['center'], spec['size']
    if not (os.path.exists(cache) and os.path.getsize(cache) > 50000):
        u = (f'https://api.mapbox.com/styles/v1/mapbox/satellite-v9/static/{lon},{lat},{z},0/{w // 2}x{h // 2}@2x'
             f'?attribution=false&logo=false&access_token={TOKEN}')
        for _ in range(3):
            try: urllib.request.urlretrieve(u, cache); break
            except Exception: pass
    im = cv2.imread(cache); return cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)


def projector(spec):
    (clon, clat, z), (w, h) = spec['center'], spec['size']; s = 512 * 2 ** z
    f = lambda la: (1 - math.log(math.tan(math.radians(la)) + 1 / math.cos(math.radians(la))) / math.pi) / 2 * s
    return lambda lon, lat: ((((lon + 180) / 360 * s - (clon + 180) / 360 * s) + w / 4) * 2, ((f(lat) - f(clat)) + h / 4) * 2)


def _grade(im, title_band=0, foot_band=0):
    h, w = im.shape[:2]
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    hsv[..., 1] = cv2.convertScaleAbs(hsv[..., 1], alpha=0.6); hsv[..., 2] = cv2.convertScaleAbs(hsv[..., 2], alpha=0.52)
    im = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    yy, xx = np.mgrid[0:h, 0:w]
    v = np.clip(1 - 0.5 * (((xx - w / 2) / (w * .78)) ** 2 + ((yy - h / 2) / (h * .78)) ** 2), .4, 1).astype(np.float32)
    if title_band: v[:title_band] *= np.linspace(.3, 1, title_band, dtype=np.float32)[:, None]
    if foot_band: v[h - foot_band:] *= np.linspace(1, .35, foot_band, dtype=np.float32)[:, None]
    return (im * v[..., None]).astype(np.uint8)


def _catmull(pts, n=20):
    if len(pts) < 3: return pts
    P = [pts[0]] + pts + [pts[-1]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = map(np.array, P[i - 1:i + 3])
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(tuple(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)))
    return out + [pts[-1]]


def _cum(p):
    L = [0.0]
    for a, b in zip(p, p[1:]): L.append(L[-1] + math.dist(a, b))
    return L


def _cut(p, L, upto):
    o = [p[0]]
    for i in range(1, len(p)):
        if L[i] <= upto: o.append(p[i]); continue
        t = (upto - L[i - 1]) / max(1e-6, L[i] - L[i - 1]); a, b = p[i - 1], p[i]
        o.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)); break
    return o


class Canvas:
    def __init__(s, w, h):
        s.w, s.h = w, h; s.sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); s.c = cairo.Context(s.sf)
        s.c.set_line_cap(cairo.LINE_CAP_ROUND); s.c.set_line_join(cairo.LINE_JOIN_ROUND)
    def poly(s, pts):
        s.c.move_to(*pts[0]); [s.c.line_to(*p) for p in pts[1:]]
    def arr(s): return np.ndarray((s.h, s.w, 4), np.uint8, s.sf.get_data()).copy()


def _glow(rgba, k, w, h):
    sm = cv2.resize(rgba, (w // 4, h // 4), interpolation=cv2.INTER_AREA); sm = cv2.GaussianBlur(sm, (0, 0), k)
    return cv2.resize(sm, (w, h), interpolation=cv2.INTER_LINEAR)


def _add(base, rgba, g): return cv2.add(base, cv2.convertScaleAbs(rgba[..., :3], alpha=g))


def _over(base, rgba):
    a = rgba[..., 3:4].astype(np.uint16); return ((base.astype(np.uint16) * (255 - a)) // 255 + rgba[..., :3]).astype(np.uint8)


def _pil_over(base, im):
    a = np.asarray(im).astype(np.uint16); al = a[..., 3:4]
    return ((base.astype(np.uint16) * (255 - al) + a[..., [2, 1, 0]] * al) // 255).astype(np.uint8)


def _neon(base, draw_fn, w, h, wide=8.0, mid=2.5, g1=1.1, g2=0.7):
    """draw_fn(canvas) 로 그린 선을 빛 번짐과 함께 얹는다."""
    cv_ = Canvas(w, h); draw_fn(cv_); a = cv_.arr()
    out = _add(base, _glow(a, wide, w, h), g1); out = _add(out, _glow(a, mid, w, h), g2); return _over(out, a)


def _train_icon(d, x, y, r, col):
    d.rounded_rectangle([x - r * .45, y - r * .5, x + r * .45, y + r * .35], int(r * .15), outline=col, width=max(3, int(r * .12)))
    d.line([x - r * .45, y - r * .05, x + r * .45, y - r * .05], fill=col, width=max(2, int(r * .1)))
    d.ellipse([x - r * .3, y + r * .1, x - r * .14, y + r * .26], fill=col); d.ellipse([x + r * .14, y + r * .1, x + r * .3, y + r * .26], fill=col)


def _star(d, x, y, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * .45; pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, outline=col, width=3)


def _labels(spec, P, alphas, scale=1.0):
    w, h = spec['size']; im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im)
    for p, a in zip(spec.get('points', []), alphas):
        if a <= 0: continue
        A = int(255 * a); x, y = P(*p['at']); k = p.get('kind', 'new'); fs = int(p.get('fs', 40) * scale)
        if k in ('hub', 'poi'):
            r = int(30 * scale * (0.7 + 0.3 * a))
            d.ellipse([x - r - 8, y - r - 8, x + r + 8, y + r + 8], fill=(230, 184, 92, int(A * .28)))
            d.ellipse([x - r, y - r, x + r, y + r], fill=(38, 28, 10, A), outline=GOLD8 + (A,), width=max(3, int(5 * scale)))
            (_train_icon if k == 'hub' else _star)(d, x, y, r * .9 if k == 'hub' else r * .62, GOLD8 + (A,))
        else:
            r = int(17 * scale * (0.6 + 0.4 * a))
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, A), outline=(225, 40, 70, A), width=max(3, int(6 * scale)))
        n, s = p['name'], p.get('sub', ''); f1, f2 = FB(fs), FR(int(fs * .62))
        tw = max(d.textlength(n, font=f1), d.textlength(s, font=f2) if s else 0) + 32 * scale
        hh = fs + (fs * .62 + 12 * scale if s else 0) + 22 * scale
        dx, dy = p.get('dx', 40) * scale, p.get('dy', -20) * scale
        bx = x + dx if dx >= 0 else x + dx - tw; by = y + dy - hh / 2
        if k in ('hub', 'poi'):
            d.rounded_rectangle([bx, by, bx + tw, by + hh], int(10 * scale), fill=(240, 196, 106, A), outline=(120, 86, 30, A), width=2)
            fc, sc = (24, 16, 6, A), (80, 56, 20, A)
        else:
            d.rounded_rectangle([bx, by, bx + tw, by + hh], int(8 * scale), fill=(255, 255, 255, A))
            fc, sc = (17, 17, 17, A), (110, 110, 110, A)
        d.text((bx + 16 * scale, by + 9 * scale), n, font=f1, fill=fc)
        if s: d.text((bx + 16 * scale, by + 9 * scale + fs + 6 * scale), s, font=f2, fill=sc)
    return im


def _line_names(spec, P, paths, scale=1.0):
    """도로·노선 이름을 선 방향으로 기울여 쓴다(예시 영상처럼)."""
    w, h = spec['size']; out = Image.new('RGBA', (w, h))
    for ln, p in zip(spec.get('lines', []), paths):
        if not ln.get('name'): continue
        L = _cum(p); at = L[-1] * ln.get('name_at', 0.5); i = max(1, next(j for j in range(len(L)) if L[j] >= at))
        (x1, y1), (x2, y2) = p[i - 1], p[i]; ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        if ang > 90: ang -= 180
        if ang < -90: ang += 180
        col = ln.get('name_color') or ln.get('color') or {'route': (255, 70, 95), 'exist': (255, 255, 255), 'area': (60, 240, 180)}[ln.get('kind', 'exist')]
        f = FB(int(ln.get('fs', 34) * scale)); tw = int(f.getlength(ln['name'])) + 20
        t = Image.new('RGBA', (tw, int(60 * scale))); td = ImageDraw.Draw(t)
        td.text((10, 4), ln['name'], font=f, fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
        t = t.rotate(-ang, expand=True, resample=Image.BICUBIC)
        ox, oy = ln.get('name_off', (0, -34)); cx, cy = (x1 + x2) / 2 + ox * scale, (y1 + y2) / 2 + oy * scale
        out.alpha_composite(t, (int(cx - t.width / 2), int(cy - t.height / 2)))
    return out


def _texts(spec, scale=1.0):
    w, h = spec['size']; im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im)
    if spec.get('title'):
        a, b, c = spec['title']; x = int(60 * scale); y = int(spec.get('title_y', 60) * scale)
        d.text((x, y), a, font=FR(int(32 * scale)), fill=GOLD8 + (255,))
        d.text((x, y + 48 * scale), b, font=FB(int(84 * scale)), fill=(255, 255, 255, 255))
        if c: d.text((x, y + 152 * scale), c, font=FB(int(38 * scale)), fill=(235, 235, 235, 255))
    fl = spec.get('foot', []) + [spec.get('credit', '© Mapbox © OpenStreetMap © Maxar')]
    y = h - int(30 * scale) - len(fl) * int(46 * scale)
    for i, t in enumerate(fl):
        last = i == len(fl) - 1; f = FR(int((26 if last else 32) * scale))
        d.text((int(60 * scale), y + i * int(46 * scale)), t, font=f, fill=(170, 170, 170, 255) if last else ((255, 90, 110, 255) if '실제 노선 아님' in t else (255, 255, 255, 255)),
               stroke_width=2, stroke_fill=(0, 0, 0, 160))
    return im


class Scene:
    def __init__(s, spec, cache):
        s.spec = spec; w, h = s.w, s.h = spec['size']; s.scale = spec.get('scale', w / 1080)
        P = s.P = projector(spec)
        s.base = _grade(_sat(spec, cache), spec.get('title_band', 0), spec.get('foot_band', 0))
        s.paths = [(_catmull([P(*q) for q in ln['pts']]) if ln.get('smooth', True) else [P(*q) for q in ln['pts']]) for ln in spec.get('lines', [])]
        s.L = [_cum(p) for p in s.paths]
        # 고정 층: 기존 노선(흰 네온)
        sc = s.scale; ex = [(ln, p) for ln, p in zip(spec.get('lines', []), s.paths) if ln.get('kind') == 'exist']
        def dex(cv):  # v1.34: 기존 노선은 실제 노선 색(ln['color'] = (r,g,b) 0~255), 없으면 흰색
            for ln, p in ex:
                c = ln.get('color', (255, 255, 255)); cv.poly(p); cv.c.set_source_rgba(c[0] / 255, c[1] / 255, c[2] / 255, .95)
                cv.c.set_line_width(ln.get('width', 9) * sc); cv.c.stroke()
        s.base = _neon(s.base, dex, w, h, 6, 2, .55, .45) if ex else s.base
        s.names = _line_names(spec, P, s.paths, sc); s.texts = _texts(spec, sc)
        # 역이 노선 위 어디쯤인지(팝업 순서용)
        rp = [(i, p) for i, (ln, p) in enumerate(zip(spec.get('lines', []), s.paths)) if ln.get('kind') == 'route']
        s.pt_at = []
        for pt in spec.get('points', []):
            x, y = P(*pt['at']); best = None
            for i, p in rp:
                j = min(range(len(p)), key=lambda k: (p[k][0] - x) ** 2 + (p[k][1] - y) ** 2)
                dd = math.dist(p[j], (x, y))
                if best is None or dd < best[0]: best = (dd, i, s.L[i][j])
            s.pt_at.append(best if best and best[0] < 60 * sc else None)

    def frame(s, t=None, draw_dur=1.9, delay=0.3):
        """t=None → 정지(완성) 그림. t초 → 애니메이션 한 장."""
        sp, sc, w, h = s.spec, s.scale, s.w, s.h
        prog = 1.0 if t is None else min(1, max(0, (t - delay) / draw_dur)); prog = prog * prog * (3 - 2 * prog)
        tt = 0 if t is None else t
        cut = [(_cut(p, L, L[-1] * prog) if prog > 0 else None) for p, L in zip(s.paths, s.L)]
        lines = sp.get('lines', [])
        # 지구 경계(민트 점선, 흐름)
        ar = 1.0 if t is None else min(1, max(0, (t - 0.2) / .6))
        def darea(cv):
            for ln, p in zip(lines, s.paths):
                if ln.get('kind') != 'area': continue
                cv.poly(p + ([p[0]] if ln.get('closed', True) else [])); cv.c.set_dash([16 * sc, 12 * sc], -tt * 30 * sc)
                cv.c.set_source_rgba(MINT[0], MINT[1], MINT[2], .95 * ar); cv.c.set_line_width(6 * sc); cv.c.stroke()
            for a in sp.get('areas', []):
                x, y = s.P(*a['center']); cv.c.save(); cv.c.translate(x, y); cv.c.scale(a['r'][0] * sc, a['r'][1] * sc)
                cv.c.arc(0, 0, 1, 0, 2 * math.pi); cv.c.restore(); cv.c.set_dash([16 * sc, 12 * sc], -tt * 30 * sc)
                cv.c.set_source_rgba(MINT[0], MINT[1], MINT[2], .95 * ar); cv.c.set_line_width(6 * sc); cv.c.stroke()
            cv.c.set_dash([])
        img = _neon(s.base, darea, w, h, 5, 1.8, .7, .5) if (any(l.get('kind') == 'area' for l in lines) or sp.get('areas')) else s.base
        # 예상 노선(빨간 네온 + 흰 점선 흐름)
        def droute(cv):
            for ln, p in zip(lines, cut):
                if ln.get('kind') != 'route' or not p or len(p) < 2: continue
                cv.poly(p); cv.c.set_source_rgba(RED[0], RED[1], RED[2], 1); cv.c.set_line_width(16 * sc); cv.c.stroke()
        img = _neon(img, droute, w, h, 9, 3, 1.15, .8)
        cv = Canvas(w, h)
        for ln, p in zip(lines, cut):
            if ln.get('kind') != 'route' or not p or len(p) < 2: continue
            cv.poly(p); cv.c.set_source_rgba(.85, .85, 1, .55); cv.c.set_line_width(3 * sc); cv.c.stroke()
            cv.poly(p); cv.c.set_dash([24 * sc, 22 * sc], -tt * 80 * sc); cv.c.set_source_rgba(1, 1, 1, 1); cv.c.set_line_width(6 * sc); cv.c.stroke(); cv.c.set_dash([])
            if prog < 1:
                cv.c.arc(*p[-1], 13 * sc, 0, 2 * math.pi); cv.c.set_source_rgba(1, 1, 1, 1); cv.c.fill()
        img = _over(img, cv.arr())
        if prog >= 0.98: img = _pil_over(img, s.names)
        al = []
        for pa in s.pt_at:
            if t is None: al.append(1.0); continue
            if pa is None: a = min(1, max(0, (t - delay - draw_dur) / .4))
            else: a = min(1, max(0, (s.L[pa[1]][-1] * prog - pa[2] + 40 * sc) / (60 * sc)))
            al.append(a * a * (3 - 2 * a))
        img = _pil_over(img, _labels(sp, s.P, al, sc))
        return _pil_over(img, s.texts)


def still(spec, out, cache):
    cv2.imwrite(out, Scene(spec, cache).frame(None), [cv2.IMWRITE_JPEG_QUALITY, 88])


def frames(spec, outdir, cache, dur=5.5, fps=24, **kw):
    os.makedirs(outdir, exist_ok=True); S = Scene(spec, cache); n = int(dur * fps)
    for i in range(n): cv2.imwrite(f'{outdir}/{i + 1:04d}.jpg', S.frame(i / fps, **kw), [cv2.IMWRITE_JPEG_QUALITY, 90])
    return n


def clip(spec, out, cache, dur=5.5, fps=30, crf=21):
    import tempfile, shutil
    d = tempfile.mkdtemp(); frames(spec, d, cache, dur, fps)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', f'{d}/%04d.jpg', '-c:v', 'libx264', '-crf', str(crf),
                    '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
    shutil.rmtree(d)
