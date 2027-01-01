# -*- coding: utf-8 -*-
"""도시이야기 공용 지도·카드 애니메이션 (cairo + PIL 글자).
frames(name, W, H, D, cues, opts, geo, short=False) -> RGB bytes 프레임 생성기.
A안(본편) 톤: 어두운 바탕, 가는 금색 선, 명조 숫자. 쇼츠도 같은 그림을 세로로 쓴다.
그래픽 장면은 짧게(본편 12초 이하) — 모든 요소가 1초 안에 다 뜨도록 빠르게 등장시킨다.
"""
import os, json, math, functools
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import shape, box
from shapely.ops import unary_union
from shapely.affinity import translate

FPS = 30
UI = 1.0   # 글자 크기 배율(네이버 모바일 이미지 1.3)
BG = (0x08, 0x08, 0x09); LAND = (0x15, 0x15, 0x17); HAIR = (0x2A, 0x2A, 0x2D); TRACK = (0x22, 0x22, 0x25)
INK = (0xF4, 0xF1, 0xEA); SOFT = (0xB9, 0xB5, 0xAC); FAINT = (0x96, 0x94, 0x8E); DIM = (0x5A, 0x58, 0x54); BRASS = (0xC8, 0xA4, 0x5C)
GOLD = (0xD6, 0xBC, 0x80); RIVER = (0x3A, 0x45, 0x52)
COL = dict(ink=INK, soft=SOFT, faint=FAINT, dim=DIM, brass=BRASS, gold=GOLD, river=RIVER, hair=HAIR)
FP = '/tmp/fonts/'
FONTS = {'sb': FP + 'Pretendard-SemiBold.otf', 'b': FP + 'Pretendard-Bold.otf', 'xb': FP + 'Pretendard-ExtraBold.otf',
         'm': FP + 'Pretendard-Medium.otf', 'r': FP + 'Pretendard-Regular.otf', 'se': FP + 'NotoSerifKR.ttf'}
LAND10 = '/home/claude/media/geo/ne_land10.geojson'

def c01(x): return max(0.0, min(1.0, x))
def ease(x): x = c01(x); return x * x * (3 - 2 * x)
def eout(x): x = c01(x); return 1 - (1 - x) ** 3
def rgb(c, a=1.0): return (c[0] / 255, c[1] / 255, c[2] / 255, a)
def fade(t, t0, d=0.45): return ease((t - t0) / d)
def cue(cues, i):
    if isinstance(i, tuple): return cues[min(i[0], len(cues) - 1)] + i[1]   # (문장, 초) — photo_fx와 같은 표기
    return cues[i] if i < len(cues) else (cues[-1] + 1.5 * (i - len(cues) + 1) if cues else 0.0)
def col(c): return COL[c] if isinstance(c, str) else c

# ---------- 글자
@functools.lru_cache(maxsize=1024)
def _font(font, size):
    if font.startswith('se'):
        st = FP + f'NotoSerifKR-{int(font[2:] or 5) * 100}.ttf'   # 가변 글꼴을 못 받으면 굵기별 정적 파일(Google Fonts)
        if os.path.exists(st): return ImageFont.truetype(st, size)
        f = ImageFont.truetype(FONTS['se'], size)
        try: f.set_variation_by_axes([int(font[2:] or 5) * 100])
        except Exception: pass
        return f
    return ImageFont.truetype(FONTS[font], size)

@functools.lru_cache(maxsize=1024)
def text_surface(s, font='sb', size=40, color=INK, stroke=0):
    f = _font(font, size)
    d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    l, t, r, b = d0.textbbox((0, 0), s, font=f, stroke_width=stroke)
    w, h = r - l + 8, b - t + 8
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((4 - l, 4 - t), s, font=f, fill=color + (255,), stroke_width=stroke, stroke_fill=(8, 8, 9, 255))
    a = np.asarray(im).astype(np.float32); al = a[..., 3:4] / 255.0
    pre = np.ascontiguousarray(np.concatenate([a[..., 2:3] * al, a[..., 1:2] * al, a[..., 0:1] * al, a[..., 3:4]], axis=2).astype(np.uint8))
    surf = cairo.ImageSurface.create_for_data(memoryview(bytearray(pre.tobytes())), cairo.FORMAT_ARGB32, w, h, w * 4)
    return surf, w - 8, h - 8

def put_text(cr, s, x, y, font='sb', size=40, color=INK, alpha=1.0, anchor='lt', stroke=0):
    if alpha <= 0.001 or not s: return 0
    surf, w, h = text_surface(s, font, int(size * UI), tuple(col(color)), stroke)
    ax = {'l': 0, 'm': 0.5, 'r': 1}[anchor[0]]; ay = {'t': 0, 'm': 0.5, 'b': 1}[anchor[1]]
    cr.save(); cr.set_source_surface(surf, x - ax * w - 4, y - ay * h - 4); cr.paint_with_alpha(alpha); cr.restore()
    return w

def text_w(s, font='sb', size=40): return text_surface(s, font, int(size * UI), INK, 0)[1]

# ---------- 투영
class Proj:
    def __init__(self, lon0, lat0, spk, cx, cy):
        self.lon0, self.lat0, self.spk, self.cx, self.cy = lon0, lat0, spk, cx, cy
        self.kx = 111.32 * math.cos(math.radians(lat0)); self.ky = 110.57
    def __call__(self, lon, lat):
        return self.cx + (lon - self.lon0) * self.kx * self.spk, self.cy - (lat - self.lat0) * self.ky * self.spk
    @staticmethod
    def fit(bounds, rect, pad=0.06):
        x0, y0, x1, y1 = bounds; lat0 = (y0 + y1) / 2; lon0 = (x0 + x1) / 2
        kx = 111.32 * math.cos(math.radians(lat0)); wk = (x1 - x0) * kx; hk = (y1 - y0) * 110.57
        rw, rh = rect[2] - rect[0], rect[3] - rect[1]
        spk = min(rw * (1 - 2 * pad) / wk, rh * (1 - 2 * pad) / hk)
        return Proj(lon0, lat0, spk, (rect[0] + rect[2]) / 2, (rect[1] + rect[3]) / 2)

def path_geom(cr, g, pj):
    t = g.geom_type
    if t in ('LineString', 'MultiLineString'):
        for ln in ([g] if t == 'LineString' else g.geoms):
            for i, (x, y) in enumerate(ln.coords):
                px, py = pj(x, y); (cr.move_to if i == 0 else cr.line_to)(px, py)
        return
    polys = [g] if t == 'Polygon' else list(getattr(g, 'geoms', []))
    for p in polys:
        if p.geom_type != 'Polygon': continue
        for ring in [p.exterior] + list(p.interiors):
            for i, (x, y) in enumerate(ring.coords):
                px, py = pj(x, y); (cr.move_to if i == 0 else cr.line_to)(px, py)
            cr.close_path()

def path_km(cr, g, origin, pj, at):
    """g(경위도)를 origin 기준 km 모양으로 바꿔 pj 화면의 at 위치에 같은 축척으로 그린다."""
    lon0, lat0 = origin; kx0 = 111.32 * math.cos(math.radians(lat0)); ky = 110.57
    ax, ay = pj(*at); s = pj.spk
    polys = [g] if g.geom_type == 'Polygon' else list(g.geoms)
    for p in polys:
        for i, (x, y) in enumerate(p.exterior.coords):
            (cr.move_to if i == 0 else cr.line_to)(ax + (x - lon0) * kx0 * s, ay - (y - lat0) * ky * s)
        cr.close_path()

_land = {}
def land_for(bounds):
    k = tuple(round(b, 2) for b in bounds)
    if k not in _land:
        win = box(bounds[0] - 3, bounds[1] - 3, bounds[2] + 3, bounds[3] + 3)
        feats = json.load(open(LAND10))['features']
        _land[k] = unary_union([shape(f['geometry']).intersection(win) for f in feats if shape(f['geometry']).intersects(win)])
    return _land[k]

def land_frame(pj, W, H, pad=0.5):
    """화면 전체를 덮는 육지(경위도 창을 화면 크기에서 거꾸로 계산)."""
    lon0 = pj.lon0 + (0 - pj.cx) / (pj.kx * pj.spk); lon1 = pj.lon0 + (W - pj.cx) / (pj.kx * pj.spk)
    lat1 = pj.lat0 + (pj.cy - 0) / (pj.ky * pj.spk); lat0 = pj.lat0 + (pj.cy - H) / (pj.ky * pj.spk)
    k = (round(lon0 - pad, 1), round(lat0 - pad, 1), round(lon1 + pad, 1), round(lat1 + pad, 1))
    if k not in _land:
        feats = [shape(f['geometry']) for f in json.load(open(LAND10))['features']]
        parts = []
        for sh in (0, 360, -360):   # 태평양을 건너는 지도(경도 180° 넘김)는 육지를 ±360° 옮겨 함께 그린다
            win = box(k[0] - sh, k[1], k[2] - sh, k[3])
            if win.bounds[2] < -180 or win.bounds[0] > 180: continue
            got = [g.intersection(win) for g in feats if g.intersects(win)]
            if got: parts.append(translate(unary_union(got), xoff=sh) if sh else unary_union(got))
        _land[k] = unary_union(parts) if parts else box(0, 0, 0, 0)
    return _land[k]

def new_frame(W, H):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(surf)
    cr.set_source_rgb(*rgb(BG)[:3]); cr.paint(); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    return surf, cr
def to_bytes(surf, W, H):
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data()); return np.ascontiguousarray(a[..., [2, 1, 0]]).tobytes()

def stroke_geom(cr, g, pj, color, alpha, width, fill_alpha=0.0, dash=None):
    if alpha <= 0.001: return
    color = col(color)
    if fill_alpha > 0 and g.geom_type not in ('LineString', 'MultiLineString'):
        cr.set_source_rgba(*rgb(color, fill_alpha * alpha)); path_geom(cr, g, pj); cr.fill()
    cr.set_source_rgba(*rgb(color, alpha)); cr.set_line_width(width)
    if dash: cr.set_dash(dash)
    path_geom(cr, g, pj); cr.stroke(); cr.set_dash([])

def rrect(cr, x, y, w, h, r):
    cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()

def label(cr, s, x, y, size, color=INK, alpha=1.0, anchor='lm', font='sb', box_alpha=0.8):
    if alpha <= 0.001: return
    w = text_w(s, font, size); h = size * UI * 1.35; padx = size * UI * 0.42
    ax = {'l': 0, 'm': 0.5, 'r': 1}[anchor[0]]; ay = {'t': 0, 'm': 0.5, 'b': 1}[anchor[1]]
    bx = x - ax * (w + 2 * padx); by = y - ay * h
    rrect(cr, bx, by, w + 2 * padx, h, size * UI * 0.22); cr.set_source_rgba(*rgb(BG, box_alpha * alpha)); cr.fill()
    put_text(cr, s, bx + padx, by + h / 2, font, size, color, alpha, 'lm')

def dot(cr, x, y, r, color, alpha=1.0):
    if alpha <= 0.001: return
    cr.arc(x, y, r + max(2, r * 0.45), 0, 2 * math.pi); cr.set_source_rgba(*rgb(BG, alpha)); cr.fill()
    cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgba(*rgb(col(color), alpha)); cr.fill()

def bezier_pts(p0, p1, bend=0.2, n=60, prog=1.0):
    (x0, y0), (x1, y1) = p0, p1; mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    cx, cy = mx - (y1 - y0) * bend, my + (x1 - x0) * bend; pts = []
    for i in range(n + 1):
        t = i / n * prog; a = (1 - t) ** 2; b = 2 * (1 - t) * t; c = t * t
        pts.append((a * x0 + b * cx + c * x1, a * y0 + b * cy + c * y1))
    return pts

def polyline(cr, pts, color, alpha, width, dash=None):
    if alpha <= 0.001 or len(pts) < 2: return
    cr.set_source_rgba(*rgb(col(color), alpha)); cr.set_line_width(width)
    if dash: cr.set_dash(dash)
    for i, (x, y) in enumerate(pts): (cr.move_to if i == 0 else cr.line_to)(x, y)
    cr.stroke(); cr.set_dash([])

def side_text(cr, side, t, cues, x, y, s, short=False):
    """오른쪽(세로면 아래) 큰 숫자 블록: title(작게) / big(명조 황동) / sub(작게). 각 항목 at=cue 번호."""
    if not side: return
    yy = y
    for key, font, size, color in (('title', 'b', 34, INK), ('big', 'se7', 112, BRASS), ('sub', 'm', 30, SOFT), ('sub2', 'm', 26, FAINT)):
        if key not in side: continue
        txt, at = side[key] if isinstance(side[key], (list, tuple)) else (side[key], 0)
        a = fade(t, cue(cues, at) + (0.25 if key != 'title' else 0.0), 0.45)
        put_text(cr, txt, x, yy, font, size * s, color, a, 'mt' if short else 'lt')
        yy += (size * UI * 1.32 + (10 if key == 'big' else 6)) * s

# =====================================================================
# 1) 같은 축척으로 겹쳐 보기: 도시 경계 + 서울 + (선택) 비교 영역(남한 등)
def anim_overlay(W, H, D, cues, o, geo, short=False):
    city = shape(geo[o['city']]); seoul = shape(geo['seoul']); comp = shape(geo[o['compare']]) if o.get('compare') else None
    s = min(W, H) / 803 if not short else W / 1080
    rect = (0, 0, W, H * 0.62) if short else (40, 20, W * 0.62, H - 20)
    b = city.bounds; pj = Proj.fit(b, rect, pad=0.07)
    at = o.get('seoul_at') or (city.centroid.x, city.centroid.y)
    sc = (seoul.centroid.x, seoul.centroid.y)
    comp_at = o.get('compare_at') or (city.centroid.x, city.centroid.y)
    cc = (comp.centroid.x, comp.centroid.y) if comp else None
    c0, c1 = cue(cues, 0), cue(cues, 1)
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        cr.set_source_rgba(*rgb(LAND)); path_geom(cr, land_frame(pj, W, H), pj); cr.fill()
        a_c = fade(t, 0.05, 0.5)
        stroke_geom(cr, city, pj, BRASS, a_c, 3.2 * s, fill_alpha=0.16)
        a_k = fade(t, c1 + 0.1, 0.6) if comp else 0
        if a_k > 0:
            cr.set_source_rgba(*rgb(INK, 0.06 * a_k)); path_km(cr, comp, cc, pj, comp_at); cr.fill()
            cr.set_source_rgba(*rgb(INK, 0.85 * a_k)); cr.set_line_width(2.2 * s); cr.set_dash([9 * s, 7 * s]); path_km(cr, comp, cc, pj, comp_at); cr.stroke(); cr.set_dash([])
        a_s = fade(t, c0 + 0.6, 0.5)
        cr.set_source_rgba(*rgb(INK, 0.9 * a_s)); path_km(cr, seoul, sc, pj, at); cr.fill()
        x, y = pj(*at); label(cr, o.get('seoul_label', '서울 605㎢'), x + 18 * s, y - 24 * s, 28 * s, INK, a_s, 'lm')
        if comp:
            kx, ky = pj(*o['compare_label_at']) if o.get('compare_label_at') else pj(comp_at[0] - 1.8, comp_at[1] + 1.6)   # 작은 비교 영역은 이름표 자리를 직접 준다
            label(cr, o.get('compare_label', ''), kx, ky, 28 * s, INK, a_k, 'mm')
        label(cr, o.get('city_label', ''), *pj(*(o.get('city_label_at') or (b[2] - 0.8, b[3] - 0.2))), 30 * s, BRASS, a_c, 'rm')
        if short: side_text(cr, o.get('side'), t, cues, W / 2, H * 0.66, s, True)
        else: side_text(cr, o.get('side'), t, cues, W * 0.66, H * 0.22, s)
        yield to_bytes(surf, W, H)

# 2) 숫자 표 (빠르게: 모든 줄이 1초 안에 뜬다)
def anim_numbers(W, H, D, cues, o, geo, short=False):
    rows = o['rows']; s = (W / 1080) if short else H / 803
    if short: X0, X1, X2, Y0, RH, W2 = 60 * s, 60 * s, 60 * s, 380 * s, 150 * s, W - 120 * s
    else: X0, X1, X2, Y0, RH = 150 * s, 640 * s, 1250 * s, 210 * s, 76 * s
    head = o.get('head', ('', ''))
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        put_text(cr, o['title'], X0, (220 if short else 90) * s, 'se7', (64 if short else 52) * s, INK, fade(t, 0.0, 0.35), 'lt')
        hk = fade(t, 0.15, 0.35)
        if not short:
            put_text(cr, head[0], X1, Y0 - 36 * s, 'b', 26 * s, BRASS, hk, 'lm'); put_text(cr, head[1], X2, Y0 - 36 * s, 'b', 26 * s, SOFT, hk, 'lm')
            cr.set_source_rgba(*rgb(INK, hk)); cr.rectangle(X0, Y0 - 14 * s, W - X0 - 150 * s, 2 * s); cr.fill()
        for i, r in enumerate(rows):
            a = fade(t, 0.25 + 0.12 * i, 0.3); y = Y0 + i * RH
            if short:
                put_text(cr, r[0], X0, y, 'm', 34 * s, SOFT, a, 'lt')
                put_text(cr, r[1], X0, y + 44 * s, 'se7', 60 * s, BRASS if r[3] else INK, a, 'lt')
                if r[2]: put_text(cr, '서울 ' + r[2], W - 60 * s, y + 52 * s, 'm', 32 * s, FAINT, a, 'rt')
                cr.set_source_rgba(*rgb(HAIR, a)); cr.rectangle(X0, y + RH - 18 * s, W - 120 * s, 1.5 * s); cr.fill()
            else:
                put_text(cr, r[0], X0, y + RH / 2, 'm', 28 * s, SOFT, a, 'lm')
                put_text(cr, r[1], X1, y + RH / 2, 'se6', 36 * s, BRASS if r[3] else INK, a, 'lm')
                put_text(cr, r[2], X2, y + RH / 2, 'm', 28 * s, SOFT, a, 'lm')
                cr.set_source_rgba(*rgb(HAIR, a)); cr.rectangle(X0, y + RH - 1, W - X0 - 150 * s, 1.5 * s); cr.fill()
        src = o.get('src')
        if src: put_text(cr, src, X0, (Y0 + len(rows) * RH + 18 * s), 'r', (22 if short else 18) * s, FAINT, fade(t, 0.6), 'lt')
        yield to_bytes(surf, W, H)

# 3) 범용 지도: 강·구역·점·이름표가 cue에 맞춰 빠르게 등장
def anim_map(W, H, D, cues, o, geo, short=False):
    s = (W / 1080) if short else H / 803
    rect = (0, H * 0.10, W, H * 0.70) if short else ((40, 20, W * 0.64, H - 20) if o.get('side') else (60, 20, W - 60, H - 20))
    pj = Proj.fit(o['bounds'], rect, pad=0.04); P = geo['places']
    def ll(k): return (P[k]['lon'], P[k]['lat']) if isinstance(k, str) else k
    land = land_frame(pj, W, H)
    lcg = shape(geo['land_city']) if (o.get('city_land') and geo.get('land_city')) else None
    ras = None
    if o.get('raster'):   # 지형 음영 등 배경 그림: (png 경로, (서, 남, 동, 북), 불투명도) — 경위도 직사각형 그대로 펴서 깐다
        rp, (rx0, ry0, rx1, ry1), ra = o['raster']; img = cairo.ImageSurface.create_from_png(rp)
        ax0, ay0 = pj(rx0, ry1); ax1, ay1 = pj(rx1, ry0); ras = (img, ax0, ay0, (ax1 - ax0) / img.get_width(), (ay1 - ay0) / img.get_height(), ra)
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        if lcg is not None:   # 시내 해안선(OSM)으로 바다·육지를 칠한다 — 항구 도시 확대 지도(구룡성채 편, 2026.12), 색은 '다녀온 곳' 지도와 같게
            SEA, LC = (0x17, 0x1D, 0x25), (0x2A, 0x29, 0x27)
            cr.set_source_rgba(*rgb(SEA)); cr.rectangle(0, 0, W, H); cr.fill()
            bx = lcg.bounds; x0, y1 = pj(bx[0], bx[1]); x1, y0 = pj(bx[2], bx[3])
            if not (x0 <= 0 and y0 <= 0 and x1 >= W and y1 >= H):   # 시내 해안선이 화면을 다 덮지 못하면 바깥은 Natural Earth로
                cr.set_source_rgba(*rgb(LC)); path_geom(cr, land, pj); cr.fill()
                cr.set_source_rgba(*rgb(SEA)); cr.rectangle(x0, y0, x1 - x0, y1 - y0); cr.fill()
            cr.set_source_rgba(*rgb(LC)); path_geom(cr, lcg, pj); cr.fill()
            if o.get('side') and not short:   # 오른쪽 설명 자리는 어둡게 눌러 지도 가장자리가 어수선하지 않게
                g = cairo.LinearGradient(W * 0.60, 0, W * 0.70, 0); g.add_color_stop_rgba(0, *rgb(BG)[:3], 0.0); g.add_color_stop_rgba(1, *rgb(BG)[:3], 0.82)
                cr.set_source(g); cr.rectangle(W * 0.60, 0, W * 0.40, H); cr.fill()
        else:
            cr.set_source_rgba(*rgb(LAND)); path_geom(cr, land, pj); cr.fill()
        if ras:
            img, ax0, ay0, sx, sy, ra = ras; cr.save(); cr.translate(ax0, ay0); cr.scale(sx, sy); cr.set_source_surface(img, 0, 0)
            cr.get_source().set_filter(cairo.FILTER_GOOD); cr.paint_with_alpha(ra * fade(t, 0.0, 0.5)); cr.restore()
        for L in o.get('layers', []):
            g = shape(geo[L['g']]); a = fade(t, cue(cues, L.get('at', 0)) + L.get('d', 0.0), 0.45) * L.get('alpha', 1.0)
            if L.get('until') is not None: a *= 1 - 0.65 * fade(t, cue(cues, L['until']), 0.4)
            stroke_geom(cr, g, pj, L.get('color', 'river'), a, L.get('width', 2.0) * s, L.get('fill', 0.0), [L['dash'][0] * s, L['dash'][1] * s] if L.get('dash') else None)
            if L.get('label'):
                tx, lon, lat = L['label']; label(cr, tx, *pj(lon, lat), 26 * s, col(L.get('lcolor', 'soft')), a, 'mm', font='se6')
        for z in o.get('zones', []):
            a = fade(t, cue(cues, z.get('at', 0)) + z.get('d', 0.0), 0.45)
            if a <= 0: continue
            x, y = pj(*ll(z['p'])); r = z['rkm'] * pj.spk
            cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgba(*rgb(col(z.get('color', 'brass')), (0.22 if z.get('color', 'brass') == 'brass' else 0.08) * a)); cr.fill()
            cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgba(*rgb(col(z.get('color', 'brass')), a)); cr.set_line_width(2.4 * s); cr.stroke()
            if z.get('label'):
                dx, dy = z.get('off', (0, -1)); label(cr, z['label'], x + dx * (r + 14 * s), y + dy * (r + 18 * s), 26 * s, col(z.get('color', 'brass')), a, 'mm')
        for m in o.get('markers', []):
            a = fade(t, cue(cues, m.get('at', 0)) + m.get('d', 0.0), 0.4)
            x, y = pj(*ll(m['p'])); dot(cr, x, y, m.get('r', 7) * s, m.get('color', 'brass'), a)
            if m.get('label'):
                dx, dy = m.get('off', (1, 0)); label(cr, m['label'], x + dx * 16 * s, y + dy * 22 * s, m.get('size', 26) * s, col(m.get('lcolor', 'ink')), a, m.get('anchor', 'lm'))
        for tx in o.get('texts', []):
            a = fade(t, cue(cues, tx.get('at', 0)) + tx.get('d', 0.0), 0.45)
            put_text(cr, tx['s'], *pj(*ll(tx['p'])), tx.get('font', 'se6'), tx.get('size', 30) * s, col(tx.get('color', 'soft')), a * tx.get('alpha', 1.0), 'mm')
        for pl in o.get('planes', []):   # 선(LineString)을 따라 움직이는 비행기 — 구룡성채 다시 만든 판(2026.12.18)
            pts = [pj(*c) for c in geo[pl['g']]['coordinates']]; segl = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
            tot = sum(segl); t0 = cue(cues, pl.get('at', 0)) + pl.get('d', 0.0); sp = pl.get('span', 2.6)
            reps = pl.get('repeat', 2)
            for r in range(reps):
                p = (t - t0 - r * (sp + 0.6)) / sp
                if not (0 <= p <= 1): continue
                p = ease(p); dist = p * tot; i = 0
                while i < len(segl) - 1 and dist > segl[i]: dist -= segl[i]; i += 1
                f = dist / max(1e-6, segl[i]); x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
                ang = math.atan2(pts[i + 1][1] - pts[i][1], pts[i + 1][0] - pts[i][0]); a = min(1.0, p * 6, (1 - p) * 6 + 0.3)
                # 꼬리 빛(지나온 길 위 옅은 황동)
                trail = []; dd = p * tot; acc = 0
                for k in range(len(segl)):
                    if acc + segl[k] <= dd: trail.append(pts[k]); acc += segl[k]
                    else: trail.append(pts[k]); trail.append((x, y)); break
                polyline(cr, trail[-6:], BRASS, 0.35 * a, 7 * s)
                cr.save(); cr.translate(x, y); cr.rotate(ang); z = pl.get('size', 1.0) * s
                cr.move_to(26 * z, 0); cr.line_to(-14 * z, -9 * z); cr.line_to(-8 * z, 0); cr.line_to(-14 * z, 9 * z); cr.close_path()
                cr.move_to(4 * z, 0); cr.line_to(-6 * z, -24 * z); cr.line_to(-12 * z, -24 * z); cr.line_to(-6 * z, 0); cr.line_to(-12 * z, 24 * z); cr.line_to(-6 * z, 24 * z); cr.close_path()
                cr.set_source_rgba(*rgb(INK, a)); cr.fill(); cr.restore()
        if o.get('stage'):
            n, name, when = o['stage']; a = fade(t, 0.0, 0.35)
            if short: put_text(cr, f'{n}  {name}', W / 2, H * 0.075, 'b', 44 * s, INK, a, 'mm'); put_text(cr, when, W / 2, H * 0.115, 'm', 30 * s, FAINT, a, 'mm')
            else: label(cr, f'{n}  {name}', 70 * s, 70 * s, 34 * s, INK, a, 'lm', font='b'); put_text(cr, when, 80 * s, 118 * s, 'm', 24 * s, FAINT, a, 'lm')
        if short: side_text(cr, o.get('side'), t, cues, W / 2, H * 0.74, s, True)
        else: side_text(cr, o.get('side'), t, cues, W * 0.68, H * 0.24, s)
        if o.get('shrink'):   # 끝 1.1초: 도시 범위 사각형이 오른쪽 위 '지금 여기' 미니맵 자리로 줄어든다
            sb, (rx, ry, rw, rh) = o['shrink']['bounds'], o['shrink']['rect']; k = ease((t - (D - 1.25)) / 1.0)
            if k > 0:
                x0, y1 = pj(sb[0], sb[1]); x1, y0 = pj(sb[2], sb[3])
                cr.set_source_rgba(*rgb(BG, 0.75 * k)); cr.rectangle(0, 0, W, H); cr.fill()
                bx, by = x0 + (rx - x0) * k, y0 + (ry - y0) * k; bw, bh = (x1 - x0) + (rw - (x1 - x0)) * k, (y1 - y0) + (rh - (y1 - y0)) * k
                cr.set_source_rgba(*rgb(BRASS, 0.95)); cr.set_line_width(3 * s); cr.rectangle(bx, by, bw, bh); cr.stroke()
        yield to_bytes(surf, W, H)

# 4) 경로(연도와 함께 점을 차례로 잇기)
def anim_route(W, H, D, cues, o, geo, short=False):
    s = (W / 1080) if short else H / 803; P = geo['places']
    rect = (0, H * 0.10, W, H * 0.72) if short else (40, 20, W * 0.66, H - 20)
    pj = Proj.fit(o['bounds'], rect, pad=0.05); land = land_frame(pj, W, H)
    pts = [(pj(P[k]['lon'], P[k]['lat']), lab, yr) for k, lab, yr in o['stops']]
    t0 = cue(cues, o.get('start_at', 0)) + 0.2; span = max(1.0, min(o.get('span', 4.0), D - t0 - 1.2)); n = len(pts) - 1
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        cr.set_source_rgba(*rgb(LAND)); path_geom(cr, land, pj); cr.fill()
        for L in o.get('layers', []):
            stroke_geom(cr, shape(geo[L['g']]), pj, L.get('color', 'hair'), L.get('alpha', 1.0), L.get('width', 1.5) * s, L.get('fill', 0.0))
        p = c01((t - t0) / span) * n
        for i in range(n):
            seg = c01(p - i)
            if seg <= 0: break
            (a0, _, _), (a1, _, _) = pts[i], pts[i + 1]
            polyline(cr, bezier_pts(a0, a1, 0.12, 30, seg), BRASS, 0.95, 3.2 * s)
        for i, ((x, y), lab, yr) in enumerate(pts):
            a = fade(t, t0 + (i / max(1, n)) * span - 0.15, 0.3); last = i == n
            dot(cr, x, y, (9 if last else 6) * s, BRASS if last else INK, a)
            if lab:
                off = o.get('offsets', {}).get(lab, (1, 0))
                label(cr, f'{lab} {yr}' if yr else lab, x + off[0] * 16 * s, y + off[1] * 24 * s, (30 if last else 24) * s, BRASS if last else SOFT, a, 'lm' if off[0] >= 0 else 'rm')
        if short: side_text(cr, o.get('side'), t, cues, W / 2, H * 0.75, s, True)
        else: side_text(cr, o.get('side'), t, cues, W * 0.70, H * 0.24, s)
        yield to_bytes(surf, W, H)

# 5) 항로(인천 → (경유) → 도시). o['via']=['dxb', ...] 경유지(점선 원), o['via_label']='두바이 등 경유'
def anim_flight(W, H, D, cues, o, geo, short=False):
    s = (W / 1080) if short else H / 803; P = geo['places']
    rect = (0, H * 0.10, W, H * 0.70) if short else (40, 20, W * 0.64, H - 20)
    pj = Proj.fit(o['bounds'], rect, pad=0.08); land = land_frame(pj, W, H)
    keys = ['icn'] + list(o.get('via', [])) + [o['dest']]
    pts = [pj(P[k]['lon'], P[k]['lat']) for k in keys]; n = len(pts) - 1
    T0, SPAN = 0.3, o.get('span', 2.6)
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        cr.set_source_rgba(*rgb(LAND)); path_geom(cr, land, pj); cr.fill()
        for i in range(n): polyline(cr, bezier_pts(pts[i], pts[i + 1], 0.18, 80, 1.0), HAIR, 1.0, 2 * s, [6 * s, 6 * s])
        p = eout((t - T0) / SPAN) * n
        for i in range(n):
            seg = c01(p - i)
            if seg <= 0: break
            polyline(cr, bezier_pts(pts[i], pts[i + 1], 0.18, 80, max(0.001, seg)), BRASS, 0.95, 3.4 * s)
        dot(cr, *pts[0], 7 * s, INK, fade(t, 0.05)); label(cr, '인천', pts[0][0] + 14 * s, pts[0][1] + 24 * s, 28 * s, INK, fade(t, 0.05), 'lm')
        for i in range(1, n):
            a = fade(t, T0 + SPAN * i / n * 0.8, 0.3); x, y = pts[i]
            cr.arc(x, y, 11 * s, 0, 2 * math.pi); cr.set_source_rgba(*rgb(BG, a)); cr.fill()
            cr.arc(x, y, 11 * s, 0, 2 * math.pi); cr.set_source_rgba(*rgb(SOFT, a)); cr.set_line_width(2.4 * s); cr.stroke()
            if i == 1 and o.get('via_label'): label(cr, o['via_label'], x + 18 * s, y + 26 * s, 26 * s, SOFT, a, 'lm')
        a1 = fade(t, T0 + SPAN, 0.4)
        dot(cr, *pts[-1], 9 * s, BRASS, a1); label(cr, o['dest_label'], pts[-1][0] + 16 * s, pts[-1][1] - 30 * s, 30 * s, BRASS, a1, 'lm')
        if short: side_text(cr, o.get('side'), t, cues, W / 2, H * 0.74, s, True)
        else: side_text(cr, o.get('side'), t, cues, W * 0.68, H * 0.26, s)
        yield to_bytes(surf, W, H)

# 6) 숫자 카드(큰 숫자 2~4개)
def anim_card(W, H, D, cues, o, geo, short=False):
    s = (W / 1080) if short else H / 803; items = o['items']; n = len(items)
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        put_text(cr, o['title'], W / 2, (300 if short else 110) * s, 'se7', (60 if short else 46) * s, INK, fade(t, 0.0, 0.35), 'mm')
        for i, it in enumerate(items):
            big, lab, at = it[0], it[1], (it[2] if len(it) > 2 else 0)
            a = fade(t, cue(cues, at) + 0.1 + 0.12 * i, 0.35)
            if short: cx, cy = W / 2, ((520 + i * 300) if n < 3 else (470 + i * 270)) * s   # 3칸이면 자막과 겹치지 않게 위로
            else:
                cols = min(n, 4); cx = W * (i % cols + 0.5) / cols; cy = (330 + (i // cols) * 260) * s
            put_text(cr, big, cx, cy, 'se7', (92 if short else 78) * s, BRASS if i == 0 else INK, a, 'mm')
            put_text(cr, lab, cx, cy + (78 if short else 66) * s, 'm', (34 if short else 26) * s, SOFT, a, 'mm')
        if o.get('src'): put_text(cr, o['src'], W / 2, H - (90 if short else 40) * s, 'r', (22 if short else 18) * s, FAINT, fade(t, 0.5), 'mm')
        yield to_bytes(surf, W, H)

# 7) 건물 단면(층 구간)
def anim_stack(W, H, D, cues, o, geo, short=False):
    s = (W / 1080) if short else H / 803; floors = o['floors']; segs = o['segs']
    bw = (380 if short else 300) * s; fh = (42 if short else 30) * s; bx = W / 2 - bw / 2 - (150 * s if short else 260 * s)
    by = (1270 if short else 720) * s
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        put_text(cr, o['title'], W / 2, (210 if short else 70) * s, 'se7', (56 if short else 44) * s, INK, fade(t, 0.0, 0.35), 'mm')
        for k in range(floors):
            a = fade(t, 0.1 + 0.025 * k, 0.25); y = by - (k + 1) * fh
            seg = next(sg for sg in segs if sg[0] <= k + 1 <= sg[1]); c = col(seg[3])
            cr.rectangle(bx, y + 2 * s, bw, fh - 4 * s); cr.set_source_rgba(*rgb(c, (0.9 if seg[3] == 'brass' else 0.35) * a)); cr.fill()
        for i, (f0, f1, lab, c) in enumerate(segs):
            a = fade(t, cue(cues, o.get('label_at', [0] * len(segs))[i]) + 0.3 + 0.15 * i, 0.35)
            ym = by - (f0 - 1 + (f1 - f0 + 1) / 2) * fh
            cr.set_source_rgba(*rgb(INK, 0.5 * a)); cr.set_line_width(1.5 * s); cr.move_to(bx + bw + 12 * s, ym); cr.line_to(bx + bw + 60 * s, ym); cr.stroke()
            put_text(cr, f'{f0}~{f1}층' if f0 != f1 else f'{f0}층', bx + bw + 72 * s, ym - 22 * s, 'se6', 46 * s, col(c) if c == 'brass' else INK, a, 'lm')
            put_text(cr, lab, bx + bw + 72 * s, ym + 26 * s, 'm', 32 * s, SOFT, a, 'lm')
        tr = o.get('train')
        if tr:
            f = tr['floor']; y = by - (f - 0.5) * fh; p = c01((t - 0.9) / 2.2)
            cr.set_source_rgba(*rgb(SOFT, 0.7)); cr.set_line_width(3 * s); cr.move_to(bx - 260 * s, y); cr.line_to(bx + bw + 40 * s, y); cr.stroke()
            x = bx - 260 * s + (bw + 300 * s) * p - 120 * s; cr.rectangle(x, y - 16 * s, 160 * s, 32 * s); cr.set_source_rgba(*rgb(INK, 0.95 * (p > 0))); cr.fill()
        yield to_bytes(surf, W, H)

# 8) 다녀온 곳 정리 지도(마무리): 시내 해안선 위에 1→N 순서로 점과 경로가 빠르게 이어지고, 먼 곳은 가장자리 화살표로
def anim_recap(W, H, D, cues, o, geo, short=False):
    s = (W / 1080) if short else H / 803; P = geo['places']
    rect = (0, H * 0.12, W, H * 0.72) if short else (60, 30, W * 0.66, H - 30)
    pj = Proj.fit(o['bounds'], rect, pad=0.05)
    lc = shape(geo['land_city']) if geo.get('land_city') else None
    stops = o['stops']; far = set(o.get('far', []))
    pts = []
    for k, name in stops:
        x, y = pj(P[k]['lon'], P[k]['lat'])
        pts.append((min(max(x, rect[0] + 30 * s), rect[2] - 30 * s), min(max(y, rect[1] + 30 * s), rect[3] - 30 * s)))
    n = len(pts); T0, SPAN = 0.3, o.get('span', 2.6)
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        cr.set_source_rgba(*rgb((0x17, 0x1D, 0x25))); cr.rectangle(0, 0, W, H); cr.fill()
        LC = (0x2A, 0x29, 0x27)
        cr.set_source_rgba(*rgb(LC)); path_geom(cr, land_frame(pj, W, H), pj); cr.fill()
        if lc is not None:
            bx = lc.bounds; x0, y1 = pj(bx[0], bx[1]); x1, y0 = pj(bx[2], bx[3])
            cr.set_source_rgba(*rgb((0x17, 0x1D, 0x25))); cr.rectangle(x0, y0, x1 - x0, y1 - y0); cr.fill()
            cr.set_source_rgba(*rgb(LC)); path_geom(cr, lc, pj); cr.fill()
        for L in o.get('layers', []):   # 내륙 도시: 시가지·호수 윤곽(라스베이거스 편, 2026.12)
            stroke_geom(cr, shape(geo[L['g']]), pj, L.get('color', 'soft'), L.get('alpha', 0.6) * fade(t, 0.0, 0.4), L.get('width', 1.2) * s, L.get('fill', 0.0))
        p = c01((t - T0) / SPAN) * (n - 1)
        seen = {}
        for i in range(n - 1):
            seg = c01(p - i)
            if seg <= 0: break
            a0, a1 = pts[i], pts[i + 1]
            polyline(cr, [a0, (a0[0] + (a1[0] - a0[0]) * seg, a0[1] + (a1[1] - a0[1]) * seg)], BRASS, 0.85, 2.6 * s, [8 * s, 6 * s] if (i + 2) in far else None)
        for i, ((x, y), (k, name)) in enumerate(zip(pts, stops)):
            a = fade(t, T0 + SPAN * i / max(1, n - 1) - 0.1, 0.3)
            if a <= 0: continue
            key = (round(x), round(y)); dup = key in seen; seen[key] = seen.get(key, []) + [i + 1]
            if not dup: dot(cr, x, y, 13 * s, BRASS, a); put_text(cr, str(i + 1), x, y, 'xb', 18 * s, BG, a, 'mm')
            off = o.get('offsets', {}).get(i + 1, (1, 0))
            label(cr, f'{i + 1}  {name}', x + off[0] * 24 * s, y + off[1] * 30 * s, 26 * s, INK, a, 'lm' if off[0] >= 0 else 'rm')
        if o.get('sea_label'): put_text(cr, o['sea_label'][0], *pj(*o['sea_label'][1:]), 'se6', 28 * s, (0x7E, 0x8A, 0x98), fade(t, 0.1), 'mm')
        side_text(cr, o.get('side'), t, cues, W * 0.70, H * 0.26, s)
        yield to_bytes(surf, W, H)

# 9) 시리즈 여정(마무리): 세계지도 위에 1편부터 이번 편까지 순서대로 경로가 이어지고 편마다 썸네일이 뜬다 → 다음 편 도시 예고
@functools.lru_cache(maxsize=64)
def _img_surface(path, w, h):
    im = Image.open(path).convert('RGB'); r = max(w / im.width, h / im.height)
    im = im.resize((max(w, int(im.width * r + 0.5)), max(h, int(im.height * r + 0.5))), Image.LANCZOS)
    x0 = (im.width - w) // 2; y0 = (im.height - h) // 2; im = im.crop((x0, y0, x0 + w, y0 + h)).convert('RGBA')
    a = np.asarray(im)
    pre = np.ascontiguousarray(np.concatenate([a[..., 2:3], a[..., 1:2], a[..., 0:1], a[..., 3:4]], axis=2).astype(np.uint8))
    return cairo.ImageSurface.create_for_data(memoryview(bytearray(pre.tobytes())), cairo.FORMAT_ARGB32, w, h, w * 4)

def _wrap_seg(cr, pj, b, e0, e1, p0, p1, seg, s, dash=None):
    """태평양을 건너는 구간: 동쪽으로 가면(경도가 줄면) 오른쪽 끝으로 나가 왼쪽에서, 서쪽이면 반대로."""
    lm = (e0['lat'] + e1['lat']) / 2 + 8
    r = pj(b[2] + 25, lm); l = pj(b[0] - 25, lm)
    out, inn = (r, l) if e0['lon'] > e1['lon'] else (l, r)
    polyline(cr, bezier_pts(p0, out, 0.08, 60, max(0.001, c01(seg * 2))), BRASS, 0.9, 3 * s, dash)
    if seg > 0.5: polyline(cr, bezier_pts(inn, p1, 0.08, 60, max(0.001, c01(seg * 2 - 1))), BRASS, 0.9, 3 * s, dash)

def anim_series(W, H, D, cues, o, geo, short=False):
    s = H / 803
    pj = Proj.fit(o['bounds'], (0, 0, W, H), pad=0.02); land = land_frame(pj, W, H)
    eps = o['eps']; nxt = o['next']; n = len(eps)
    pts = [pj(e['lon'], e['lat']) for e in eps]; npt = pj(nxt['lon'], nxt['lat']) if 'lon' in nxt else None
    T0, SPAN = 0.6, o.get('span', 5.0); TN = T0 + SPAN + 0.4
    tw, th = int(o.get('tw', 210) * s), int(o.get('tw', 210) * 9 / 16 * s)
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        cr.set_source_rgba(*rgb((0x2A, 0x29, 0x27))); path_geom(cr, land, pj); cr.fill()
        put_text(cr, o.get('title', '브동산 도시이야기'), 44 * s, 40 * s, 'xb', 34 * s, INK, fade(t, 0.1), 'lt')
        put_text(cr, o.get('sub', ''), 44 * s, 88 * s, 'sb', 24 * s, FAINT, fade(t, 0.2), 'lt')
        p = c01((t - T0) / SPAN) * (n - 1)
        for i in range(n - 1):
            seg = c01(p - i)
            if seg <= 0: break
            if eps[i + 1].get('wrap'):   # 태평양 건너기: 지도 끝으로 나가 반대쪽 끝에서 들어온다
                _wrap_seg(cr, pj, o['bounds'], eps[i], eps[i + 1], pts[i], pts[i + 1], seg, s)
            else:
                polyline(cr, bezier_pts(pts[i], pts[i + 1], 0.16, 90, max(0.001, seg)), BRASS, 0.9, 3 * s)
        if t > TN and npt:   # 다음 편: 점선
            pr = ease((t - TN) / 0.9)
            if nxt.get('wrap'): _wrap_seg(cr, pj, o['bounds'], eps[-1], nxt, pts[-1], npt, pr, s, [9 * s, 7 * s])
            else: polyline(cr, bezier_pts(pts[-1], npt, 0.25, 60, max(0.001, pr)), BRASS, 0.9, 3 * s, [9 * s, 7 * s])
        for i, (e, (x, y)) in enumerate(zip(eps, pts)):
            ti = T0 + SPAN * i / max(1, n - 1); a = fade(t, ti - 0.1, 0.35)
            if a <= 0: continue
            dot(cr, x, y, 9 * s, BRASS, a)
            dx, dy = e.get('off', (0, -1))
            bx = x + dx * (tw * 0.5 + 14 * s) - tw / 2; by = y + dy * (th * 0.5 + 26 * s) - th / 2
            pop = 0.88 + 0.12 * eout((t - ti) / 0.4)
            cr.save(); cr.translate(bx + tw / 2, by + th / 2); cr.scale(pop, pop); cr.translate(-tw / 2, -th / 2)
            cr.set_source_rgba(*rgb((0x5A, 0x58, 0x54), a)); cr.rectangle(-2 * s, -2 * s, tw + 4 * s, th + 4 * s); cr.fill()
            cr.set_source_surface(_img_surface(e['thumb'], tw, th), 0, 0); cr.paint_with_alpha(a)
            cr.restore()
            ly = by - 20 * s if dy < 0 else by + th + 22 * s   # 썸네일이 점 위에 있으면 이름도 위에(점을 가리지 않게)
            label(cr, f"No.{e['no']}  {e['name']}", bx + tw / 2, ly, 22 * s, INK, a, 'mm')
        if t > TN + 0.6:   # 다음 편 도시: 맥박 링 + 예고 카드
            a = fade(t, TN + 0.6, 0.4); x, y = npt or (W / 2, H * 0.80)
            r = 12 * s + 22 * s * ((t - TN) % 1.2) / 1.2
            if npt:
                cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgba(*rgb(BRASS, a * (1 - ((t - TN) % 1.2) / 1.2))); cr.set_line_width(3 * s); cr.stroke()
                dot(cr, x, y, 10 * s, BRASS, a)
            dx, dy = nxt.get('off', (0, 1)) if npt else (0, 0); cw, ch = int(300 * s), int(130 * s)
            bx = x + dx * (cw * 0.5 + 16 * s) - cw / 2; by = y + dy * (ch * 0.5 + 24 * s) - ch / 2
            cr.set_source_rgba(*rgb((0x14, 0x14, 0x16), a * 0.95)); cr.rectangle(bx, by, cw, ch); cr.fill()
            cr.set_source_rgba(*rgb(BRASS, a)); cr.set_line_width(3 * s); cr.rectangle(bx, by, cw, ch); cr.stroke()
            put_text(cr, f"No.{nxt['no']} · 다음 편", bx + cw / 2, by + 34 * s, 'sb', 22 * s, BRASS, a, 'mm')
            put_text(cr, nxt['name'], bx + cw / 2, by + 74 * s, 'xb', 40 * s, INK, a, 'mm')
            put_text(cr, nxt.get('country', ''), bx + cw / 2, by + 108 * s, 'sb', 20 * s, FAINT, a, 'mm')
        yield to_bytes(surf, W, H)

# ---------- '지금 여기' 미니맵(본편 오른쪽 위에 계속 떠 있는 지도). 지나온 곳 = 회색 점, 지금 = 황동 점
def minimap_png(path, geo, bounds, stops, cur, w=400, h=262, layers=()):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); cr = cairo.Context(surf)
    cr.set_source_rgb(*rgb((0x0E, 0x0E, 0x10))[:3]); cr.paint(); HB = 46
    pj = Proj.fit(bounds, (0, HB, w, h), pad=0.04)
    cr.save(); cr.rectangle(0, HB, w, h - HB); cr.clip()
    cr.set_source_rgba(*rgb((0x17, 0x1D, 0x25))); cr.rectangle(0, HB, w, h - HB); cr.fill()            # 바다
    lc = geo.get('land_city')   # 시내 해안선(OSM coastline으로 만든 육지) — 범위 안이면 Natural Earth 대신 쓴다
    cr.set_source_rgba(*rgb((0x34, 0x33, 0x31))); path_geom(cr, land_frame(pj, w, h), pj); cr.fill()  # 육지
    if lc:
        bx = shape(lc).bounds; x0, y1 = pj(bx[0], bx[1]); x1, y0 = pj(bx[2], bx[3])
        cr.set_source_rgba(*rgb((0x17, 0x1D, 0x25))); cr.rectangle(x0, y0, x1 - x0, y1 - y0); cr.fill()
        cr.set_source_rgba(*rgb((0x34, 0x33, 0x31))); path_geom(cr, shape(lc), pj); cr.fill()
    for k in layers:
        if k in geo: stroke_geom(cr, shape(geo[k]), pj, SOFT, 0.55, 1.2)
    P = geo['places']
    def xy(k):
        x, y = pj(P[k]['lon'], P[k]['lat']); return min(max(x, 12), w - 12), min(max(y, HB + 12), h - 12)
    pts = [xy(k) for k, _ in stops[:cur + 1]]
    if len(pts) > 1: polyline(cr, pts, (0x8A, 0x87, 0x80), 0.8, 1.6, [4, 4])   # 지나온 길
    for i, (x, y) in enumerate(pts[:-1]): dot(cr, x, y, 5.5, (0x9A, 0x97, 0x90), 1.0)
    if 0 <= cur < len(stops):
        x, y = pts[-1]; cr.arc(x, y, 16, 0, 2 * math.pi); cr.set_source_rgba(*rgb(BRASS, 0.30)); cr.fill(); dot(cr, x, y, 8, BRASS, 1.0)
    if geo.get('mm_texts'):
        for tx, lon, lat in geo['mm_texts']:
            x, y = pj(lon, lat)
            if 0 < x < w and HB < y < h: put_text(cr, tx, x, y, 'm', 15, (0x7E, 0x8A, 0x98), 1.0, 'mm')
    cr.restore()
    put_text(cr, '지금 여기', 16, HB / 2, 'm', 19, FAINT, 1.0, 'lm')
    if 0 <= cur < len(stops): put_text(cr, f'{cur + 1}  {stops[cur][1]}', 104, HB / 2, 'b', 21, INK, 1.0, 'lm')
    cr.set_source_rgba(*rgb(HAIR)); cr.rectangle(0, HB - 1, w, 1); cr.fill()
    cr.set_source_rgba(*rgb((0x5A, 0x58, 0x54))); cr.set_line_width(2); cr.rectangle(1, 1, w - 2, h - 2); cr.stroke()
    a = np.ndarray((h, w, 4), np.uint8, surf.get_data()); Image.fromarray(np.ascontiguousarray(a[..., [2, 1, 0]])).save(path)


# 블록 도식(바르셀로나 새 형식, 2026.12.20): 위에서 본 에이샴플라 블록 3×3
#   mode='cut'   : 네모 블록 → 모서리를 45도로 자름 → 탈것이 모서리를 돌며 지나감
#   mode='garden': 두 면만 짓고 가운데는 정원(세르다 계획) → 네 면을 다 채운 지금
#   mode='super' : 모든 길에 차 → 가운데 십자 길에서 차를 빼고 교차로가 광장으로(슈퍼블록)
def anim_block(W, H, D, cues, o, geo, short=False):
    s = (W / 1080) if short else H / 803
    if short: ox, oy, side_px = W * 0.08, H * 0.12, W * 0.84
    else: ox, oy, side_px = (60 * s, 40 * s, H - 80 * s) if o.get('side') else ((W - (H - 80 * s)) / 2, 40 * s, H - 80 * s)
    N = 3; blk = side_px / (N + (N + 1) * 0.177); st = blk * 0.177; c = blk * 0.125
    mode = o.get('mode', 'cut'); at = o.get('at', [0, 1, 2])
    BLK = (0x3A, 0x38, 0x34); GARDEN = (0x2B, 0x40, 0x2C); ROAD = (0x12, 0x12, 0x14)
    def bx(i): return ox + st + i * (blk + st)
    def octagon(x, y, k):
        cc = c * k
        cr.move_to(x + cc, y); cr.line_to(x + blk - cc, y); cr.line_to(x + blk, y + cc); cr.line_to(x + blk, y + blk - cc)
        cr.line_to(x + blk - cc, y + blk); cr.line_to(x + cc, y + blk); cr.line_to(x, y + blk - cc); cr.line_to(x, y + cc); cr.close_path()
    def mover(t0, path, span, reps, color, size):
        segl = [math.hypot(path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1]) for i in range(len(path) - 1)]; tot = sum(segl)
        for r in range(reps):
            p = (t - t0 - r * span * 0.55) / span
            if not (0 <= p <= 1): continue
            dist = p * tot; i = 0
            while i < len(segl) - 1 and dist > segl[i]: dist -= segl[i]; i += 1
            f = dist / max(1e-6, segl[i]); x = path[i][0] + (path[i + 1][0] - path[i][0]) * f; y = path[i][1] + (path[i + 1][1] - path[i][1]) * f
            a = min(1.0, p * 8, (1 - p) * 8); ang = math.atan2(path[i + 1][1] - path[i][1], path[i + 1][0] - path[i][0])
            cr.save(); cr.translate(x, y); cr.rotate(ang); cr.rectangle(-size, -size * 0.55, size * 2, size * 1.1)
            cr.set_source_rgba(*rgb(col(color), a)); cr.fill(); cr.restore()
    def turn_path(i, j, n=16):
        yrow = bx(j) + blk + st * 0.5; xcol = bx(i) + blk + st * 0.5; R = st * 0.5 + c * 0.9; cxp, cyp = xcol - R, yrow + R
        pts = [(ox, yrow)] + [(cxp + R * math.cos(-math.pi / 2 + (math.pi / 2) * k / n), cyp + R * math.sin(-math.pi / 2 + (math.pi / 2) * k / n)) for k in range(n + 1)]
        return pts + [(xcol, ox + side_px)]
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H); cr.save(); cr.translate(0, oy - ox)
        cr.set_source_rgba(*rgb(ROAD)); cr.rectangle(ox, ox, side_px, side_px); cr.fill()
        a0 = fade(t, cue(cues, at[0]), 0.5)
        if mode == 'cut':
            k = ease((t - cue(cues, at[1])) / 1.1) if len(at) > 1 else 0
            for i in range(N):
                for j in range(N):
                    x, y = bx(i), bx(j); octagon(x, y, k); cr.set_source_rgba(*rgb(BLK, a0)); cr.fill_preserve()
                    cr.set_source_rgba(*rgb(BRASS if (i, j) == (1, 1) else FAINT, a0 * (1.0 if (i, j) == (1, 1) else 0.5))); cr.set_line_width((3 if (i, j) == (1, 1) else 1.4) * s); cr.stroke()
            if k > 0.05:   # 잘려 나간 모서리 자리를 황동 점선 삼각형으로 잠깐 보여 준다
                x, y = bx(1), bx(1); ga = k * (1 - fade(t, cue(cues, at[1]) + 2.6, 0.6))
                cr.set_source_rgba(*rgb(BRASS, 0.9 * ga)); cr.set_line_width(2 * s); cr.set_dash([6 * s, 5 * s])
                for (px, py, dx, dy) in ((x, y, 1, 1), (x + blk, y, -1, 1), (x + blk, y + blk, -1, -1), (x, y + blk, 1, -1)):
                    cr.move_to(px, py); cr.line_to(px + dx * c, py); cr.line_to(px, py + dy * c); cr.close_path(); cr.stroke()
                cr.set_dash([])
            if len(at) > 2:   # 교차로가 팔각형 광장처럼 열리고, 탈것이 모서리를 돌아 나간다
                t2 = cue(cues, at[2]); xa = bx(1) + blk + st * 0.5; ya = bx(1) + blk + st * 0.5; ra = st * 0.5 + c * 0.7
                ga = fade(t, t2, 0.5); cr.arc(xa, ya, ra * (0.6 + 0.4 * ease((t - t2) / 0.8)), 0, 2 * math.pi); cr.set_source_rgba(*rgb(BRASS, 0.30 * ga)); cr.fill()
                mover(t2 + 0.3, turn_path(1, 1), 2.4, 3, 'brass', 14 * s)
        elif mode == 'garden':
            k2 = fade(t, cue(cues, at[1]), 1.2) if len(at) > 1 else 0
            for i in range(N):
                for j in range(N):
                    x, y = bx(i), bx(j); octagon(x, y, 1.0); cr.set_source_rgba(*rgb(GARDEN, a0)); cr.fill()
                    d = blk * 0.22   # 건물 깊이
                    cr.save(); octagon(x, y, 1.0); cr.clip()
                    cr.set_source_rgba(*rgb(BLK, a0)); cr.rectangle(x, y, blk, d); cr.rectangle(x, y + blk - d, blk, d); cr.fill()
                    if k2 > 0:   # 나머지 두 면과 안뜰까지 채운 지금
                        cr.set_source_rgba(*rgb(BLK, k2)); cr.rectangle(x, y, d, blk); cr.rectangle(x + blk - d, y, d, blk); cr.fill()
                        cr.set_source_rgba(*rgb((0x23, 0x22, 0x21), k2 * 0.85)); cr.rectangle(x + d, y + d, blk - 2 * d, blk - 2 * d); cr.fill()
                    cr.restore()
                    for (tx, ty) in ((0.35, 0.42), (0.6, 0.55), (0.45, 0.62), (0.68, 0.38)):   # 안뜰 나무
                        cr.arc(x + blk * tx, y + blk * ty, blk * 0.035, 0, 2 * math.pi); cr.set_source_rgba(*rgb((0x6E, 0x86, 0x62), a0 * (1 - k2))); cr.fill()
                    octagon(x, y, 1.0); cr.set_source_rgba(*rgb(BRASS if (i, j) == (1, 1) else FAINT, a0 * (1.0 if (i, j) == (1, 1) else 0.45))); cr.set_line_width((3 if (i, j) == (1, 1) else 1.2) * s); cr.stroke()
            if o.get('sun') and len(at) > 2:   # 햇빛 줄기: 열린 안뜰로 비스듬히 들어오는 빛
                ga = fade(t, cue(cues, at[2]), 0.6) * (1 - k2); cr.save(); cr.rectangle(ox, ox, side_px, side_px); cr.clip()
                for q in range(6):
                    x0 = ox + side_px * (0.1 + q * 0.16); cr.move_to(x0, ox); cr.line_to(x0 + side_px * 0.25, ox + side_px)
                cr.set_source_rgba(*rgb(GOLD, 0.18 * ga)); cr.set_line_width(14 * s); cr.stroke(); cr.restore()
        else:   # super
            k3 = fade(t, cue(cues, at[1]), 1.0) if len(at) > 1 else 0
            for i in range(N):
                for j in range(N):
                    x, y = bx(i), bx(j); octagon(x, y, 1.0); cr.set_source_rgba(*rgb(BLK, a0)); cr.fill()
            # 가운데 십자 두 길(블록 사이 안쪽 길)을 녹색 거리로
            if k3 > 0:
                for q in (1, 2):
                    xr = bx(q) - st; cr.rectangle(xr, bx(0), st, bx(2) + blk - bx(0)); cr.rectangle(bx(0), xr, bx(2) + blk - bx(0), st)
                cr.set_source_rgba(*rgb(GARDEN, k3)); cr.fill()
                for q in (1, 2):
                    for r in (1, 2):
                        xa, ya = bx(q) - st * 0.5, bx(r) - st * 0.5; cr.arc(xa, ya, st * 0.5 + c * 0.75, 0, 2 * math.pi)
                        cr.set_source_rgba(*rgb(BRASS, 0.55 * k3)); cr.fill()
            # 차: 바깥 테두리 길은 계속, 안쪽 십자 길은 k3가 오르면 사라짐
            outer = [(ox + st * 0.5, ox + st * 0.5), (ox + side_px - st * 0.5, ox + st * 0.5), (ox + side_px - st * 0.5, ox + side_px - st * 0.5), (ox + st * 0.5, ox + side_px - st * 0.5), (ox + st * 0.5, ox + st * 0.5)]
            mover(cue(cues, at[0]) + 0.2, outer, 6.0, 6, 'soft', 7 * s)
            if k3 < 0.3:
                for q in (1, 2):
                    yy = bx(q) - st * 0.5
                    mover(cue(cues, at[0]) + 0.4 * q, [(ox, yy), (ox + side_px, yy)], 2.2, 6, 'soft', 7 * s)
                    mover(cue(cues, at[0]) + 0.7 * q, [(yy, ox), (yy, ox + side_px)], 2.2, 6, 'soft', 7 * s)
            for (xa, ya) in [(bx(q) - st * 0.5, bx(r) - st * 0.5) for q in (1, 2) for r in (1, 2)]:
                if k3 > 0.5:
                    for m in range(3):   # 광장에 모인 사람(작은 점)
                        ang = m * 2.1 + t * 0.4; dot(cr, xa + math.cos(ang) * c * 0.5, ya + math.sin(ang) * c * 0.5, 3.2 * s, 'ink', (k3 - 0.5) * 2)
        if o.get('labels'):
            pass
        if o.get('labels'):
            for (txt, (fx, fy), a_at) in o['labels']:
                label(cr, txt, ox + side_px * fx, ox + side_px * fy, 24 * s, INK, fade(t, cue(cues, a_at), 0.4), 'mm')
        cr.restore()
        if short: pass   # 쇼츠는 자막이 같은 말을 하므로 옆 글씨를 쓰지 않는다
        else: side_text(cr, o.get('side'), t, cues, W * 0.68, H * 0.24, s)
        if o.get('note'):
            put_text(cr, o['note'], (W / 2 if short else W * 0.68), (H * 0.93 if short else H - 46 * s), 'm', 20 * s, FAINT, 1.0, 'mm' if short else 'lm')
        yield to_bytes(surf, W, H)


# 건물 옆모습 도식(뉴욕 새 형식, 2026.12.20): 거리와 빌딩을 옆에서 본다
#   mode='box'    : 상자 빌딩이 솟고, 그림자가 거리와 이웃을 덮는다(에퀴터블 1915)
#   mode='wedding': 길 가운데서 올라가는 경사선 안에 층층이 물러나고, 땅의 1/4 위로만 탑(1916 조닝)
#   mode='pencil' : 이웃 낮은 건물의 남은 하늘(공중권)을 모아 가는 탑 + 앞 광장, 긴 그림자가 공원으로
#   mode='korea'  : 북쪽 땅 경계에서 10m까지 1.5m, 그 위는 높이의 1/2 — 빌라 윗층이 비스듬히 깎임
def anim_setback(W, H, D, cues, o, geo, short=False):
    s = (W / 1080) if short else H / 803
    if short: x0, x1, top, G = W * 0.06, W * 0.94, H * 0.08, H * 0.62
    elif o.get('side'): x0, x1, top, G = 50 * s, W * 0.62, 40 * s, H - 90 * s
    else: x0, x1, top, G = 80 * s, W - 80 * s, 40 * s, H - 90 * s
    mode = o.get('mode', 'box'); at = o.get('at', [0, 1, 2]); WD = x1 - x0; HT = G - top
    BLD = (0x3A, 0x38, 0x34); BLD2 = (0x2C, 0x2B, 0x29); SKY = (0x10, 0x12, 0x17); PARK = (0x2B, 0x40, 0x2C)
    def box(x, y_top, w, color, a, outline=None):
        if a <= 0: return
        cr.rectangle(x, y_top, w, G - y_top); cr.set_source_rgba(*rgb(color, a)); cr.fill()
        if outline: cr.rectangle(x, y_top, w, G - y_top); cr.set_source_rgba(*rgb(outline, a)); cr.set_line_width(2.2 * s); cr.stroke()
    def windows(x, y_top, w, a, step=18):
        if a <= 0: return
        cr.set_source_rgba(*rgb(GOLD, 0.22 * a)); yy = y_top + 10 * s
        while yy < G - 10 * s:
            xx = x + 7 * s
            while xx < x + w - 10 * s: cr.rectangle(xx, yy, 5 * s, 6 * s); xx += 13 * s
            yy += step * s
        cr.fill()
    def sunrays(a, end_x=None, right=False):
        if a <= 0: return
        sx, sy = (x1 - WD * 0.05 if right else x0 + WD * 0.05), top + HT * 0.05; cr.arc(sx, sy, 26 * s, 0, 2 * math.pi); cr.set_source_rgba(*rgb(GOLD, 0.9 * a)); cr.fill()
        for q in range(5):
            ex = (end_x if end_x else x0 + WD * 0.30) + q * 18 * s; cr.move_to(sx, sy); cr.line_to(ex, G)
        cr.set_source_rgba(*rgb(GOLD, 0.25 * a)); cr.set_line_width(3 * s); cr.stroke()
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        cr.rectangle(x0, top, WD, HT); cr.set_source_rgba(*rgb(SKY)); cr.fill()
        a0 = fade(t, cue(cues, at[0]), 0.5)
        k1 = ease((t - cue(cues, at[1])) / 1.4) if len(at) > 1 else 0
        k2 = ease((t - cue(cues, at[2])) / 1.2) if len(at) > 2 else 0
        if mode == 'box':
            bx_ = x0 + WD * 0.16; bw = WD * 0.30; sx0 = bx_ + bw; sw = WD * 0.14   # 빌딩 오른쪽이 거리
            box(x0 + WD * 0.02, G - HT * 0.14, WD * 0.12, BLD2, a0); box(sx0 + sw + WD * 0.02, G - HT * 0.16, WD * 0.18, BLD2, a0); box(sx0 + sw + WD * 0.22, G - HT * 0.12, WD * 0.14, BLD2, a0)
            h = HT * 0.86 * ease((t - cue(cues, at[0])) / 1.6)
            sunrays(a0 * (1 - k1), sx0 + sw * 0.2)
            box(bx_, G - h, bw, BLD, a0, BRASS); windows(bx_, G - h, bw, a0)
            if k1 > 0:   # 왼쪽 위 해 — 그림자가 오른쪽 거리와 이웃을 덮는다
                cr.save(); cr.rectangle(x0, top, WD, HT + 4 * s); cr.clip()
                cr.move_to(sx0, G - h); cr.line_to(sx0 + WD * 0.62 * k1, G); cr.line_to(sx0, G); cr.close_path()
                cr.set_source_rgba(0, 0, 0, 0.6 * k1); cr.fill()
                cr.rectangle(sx0, G - 3 * s, WD * 0.62 * k1, 6 * s); cr.set_source_rgba(0, 0, 0, 0.6 * k1); cr.fill(); cr.restore()
            else:
                cr.rectangle(sx0, G - 4 * s, sw, 8 * s); cr.set_source_rgba(*rgb(GOLD, 0.5 * a0)); cr.fill()
            label(cr, '거리', sx0 + sw / 2, G + 26 * s, 22 * s, SOFT, a0, 'mm')
        elif mode == 'wedding':
            sw = WD * 0.12; sxL = x0 + WD * 0.04; sxR = x1 - WD * 0.04 - sw; bx_ = sxL + sw; bw = sxR - bx_
            cL, cR = sxL + sw / 2, sxR + sw / 2; base = HT * 0.30; slope = 0.5
            ea = fade(t, cue(cues, at[0]), 0.6)
            for (cx_, sg) in ((cL, 1), (cR, -1)):   # 양쪽 길 가운데에서 올라가는 경사선
                cr.move_to(cx_, G); cr.line_to(cx_, G - base); cr.line_to(cx_ + sg * (HT * 0.68) * slope, G - base - HT * 0.68)
                cr.set_source_rgba(*rgb(BRASS, 0.9 * ea)); cr.set_line_width(2.4 * s); cr.set_dash([8 * s, 6 * s]); cr.stroke(); cr.set_dash([])
            tiers = [0.30, 0.42, 0.54, 0.66]
            for n, hh in enumerate(tiers):
                kk = ease((t - cue(cues, at[0]) - 0.5 - n * 0.45) / 0.6)
                if kk <= 0: continue
                ins = max(0.0, (hh * HT - base) * slope); xl = max(bx_, cL + ins); xr = min(bx_ + bw, cR - ins)
                yt = G - HT * hh * kk; box(xl, yt, xr - xl, BLD, 1.0, None); windows(xl, yt, xr - xl, kk)
            if k1 > 0:   # 땅의 1/4 위로만 높이 제한 없이 탑
                tw = bw * 0.25; tx = bx_ + (bw - tw) / 2; yt = G - HT * (0.66 + 0.30 * k1)
                box(tx, yt, tw, BLD, 1.0, BRASS); windows(tx, yt, tw, k1)
                label(cr, '땅의 1/4', tx + tw / 2, yt - 22 * s, 22 * s, BRASS, k1, 'mm')
            sunrays(a0, sxL + sw * 0.15)
            for sx_ in (sxL, sxR):
                cr.rectangle(sx_, G - 4 * s, sw, 8 * s); cr.set_source_rgba(*rgb(GOLD, 0.55 * a0)); cr.fill()
                label(cr, '거리', sx_ + sw / 2, G + 26 * s, 22 * s, SOFT, a0, 'mm')
        elif mode == 'pencil':
            # 왼쪽 앞 광장, 가운데 연필 탑, 오른쪽 낮은 이웃 둘(남은 하늘 점선), 맨 왼쪽 공원
            pk0, pk1 = x0, x0 + WD * 0.28; px0, px1 = x0 + WD * 0.34, x0 + WD * 0.46; tw = WD * 0.06; tx = px1
            nb = [(x0 + WD * 0.56, WD * 0.17, 0.16), (x0 + WD * 0.76, WD * 0.17, 0.12)]
            cr.rectangle(pk0, G - 6 * s, pk1 - pk0, 6 * s); cr.set_source_rgba(*rgb(PARK, a0)); cr.fill()
            label(cr, '공원', (pk0 + pk1) / 2, G + 26 * s, 22 * s, SOFT, a0, 'mm')
            for (nx, nw, nh) in nb:
                box(nx, G - HT * nh, nw, BLD2, a0); windows(nx, G - HT * nh, nw, a0)
                if 1 - k1 > 0.02:   # 남은 하늘(공중권) 점선 상자
                    hh = HT * 0.55 * (1 - k1); cr.rectangle(nx + (tx - nx) * k1 * 0.0, G - HT * nh - hh, nw, hh)
                    cr.set_source_rgba(*rgb(BRASS, 0.8 * a0 * (1 - k1))); cr.set_line_width(2 * s); cr.set_dash([6 * s, 5 * s]); cr.stroke(); cr.set_dash([])
                    if k1 > 0:   # 점선 상자에서 탑 쪽으로 흐르는 화살
                        ax = nx + nw / 2 + (tx + tw / 2 - nx - nw / 2) * k1; ay = G - HT * nh - HT * 0.2
                        dot(cr, ax, ay, 6 * s, 'brass', 1 - k1 * 0.5)
            th = HT * (0.25 + 0.72 * k1)
            box(tx, G - th, tw, BLD, a0, BRASS); windows(tx, G - th, tw, a0)
            if a0 > 0: label(cr, '남은 하늘', nb[0][0] + nb[0][1] / 2, G - HT * 0.16 - HT * 0.28, 22 * s, BRASS, a0 * (1 - k1), 'mm')
            cr.rectangle(px0, G - 6 * s, px1 - px0, 6 * s); cr.set_source_rgba(*rgb(BRASS, 0.7 * a0)); cr.fill()
            label(cr, '광장', (px0 + px1) / 2, G + 26 * s, 22 * s, BRASS, a0, 'mm')
            if k2 > 0:   # 탑 그림자가 공원 쪽으로 길게
                cr.move_to(tx, G - th); cr.line_to(tx - WD * 0.42 * k2, G); cr.line_to(tx, G); cr.close_path(); cr.set_source_rgba(0, 0, 0, 0.5 * k2); cr.fill()
                cr.rectangle(tx - WD * 0.42 * k2, G - 7 * s, WD * 0.42 * k2, 8 * s); cr.set_source_rgba(0, 0, 0, 0.6 * k2); cr.fill()
            sunrays(a0, x1 - WD * 0.12, right=True)
        else:   # korea
            bnd = x0 + WD * 0.30   # 북쪽 땅 경계
            cr.move_to(bnd, top + HT * 0.1); cr.line_to(bnd, G); cr.set_source_rgba(*rgb(SOFT, a0)); cr.set_line_width(2 * s); cr.set_dash([6 * s, 5 * s]); cr.stroke(); cr.set_dash([])
            label(cr, '북쪽 이웃 땅', (x0 + bnd) / 2, G + 26 * s, 22 * s, SOFT, a0, 'mm'); label(cr, '우리 땅', bnd + WD * 0.30, G + 26 * s, 22 * s, SOFT, a0, 'mm')
            fh = HT * 0.085; m10 = 3 * fh   # 3개 층 ≈ 10m
            px_per_m = m10 / 10.0
            lim = lambda y_h: (1.5 * px_per_m) if y_h <= m10 else (y_h / 2.0 / px_per_m) * px_per_m   # 경계에서 물러날 거리(px)
            ea = fade(t, cue(cues, at[0]) + 0.3, 0.6)
            # 사선 한계선: 10m까지 1.5m 세로선, 그 위로는 높이의 1/2
            cr.move_to(bnd + 1.5 * px_per_m, G); cr.line_to(bnd + 1.5 * px_per_m, G - m10); cr.line_to(bnd + m10 / 2, G - m10)
            cr.line_to(bnd + HT * 0.9 / 2, G - HT * 0.9); cr.set_source_rgba(*rgb(BRASS, ea)); cr.set_line_width(2.4 * s); cr.set_dash([8 * s, 6 * s]); cr.stroke(); cr.set_dash([])
            right = bnd + WD * 0.62
            for n in range(7):
                kk = ease((t - cue(cues, at[0]) - 0.4 - n * 0.35) / 0.5)
                if kk <= 0: continue
                yb = G - n * fh; yt = yb - fh * kk
                xl = bnd + max(lim(n * fh + fh), 1.5 * px_per_m) if k1 > 0 else bnd + 1.5 * px_per_m
                xl = bnd + 1.5 * px_per_m + (xl - bnd - 1.5 * px_per_m) * k1 if k1 > 0 else xl
                cr.rectangle(xl, yt, right - xl, yb - yt - 2 * s); cr.set_source_rgba(*rgb(BLD, 1.0)); cr.fill()
                windows(xl, yt, right - xl, kk, step=30)
            sunrays(a0, bnd + WD * 0.62, right=True)
            label(cr, '남', x1 - WD * 0.05, top + HT * 0.13, 22 * s, GOLD, a0, 'mm'); label(cr, '북', x0 + WD * 0.05, top + HT * 0.13, 22 * s, SOFT, a0, 'mm')
        if o.get('labels'):
            for (txt, (fx, fy), a_at) in o['labels']: label(cr, txt, x0 + WD * fx, top + HT * fy, 24 * s, INK, fade(t, cue(cues, a_at), 0.4), 'mm')
        if short: pass   # 쇼츠는 자막이 같은 말을 하므로 옆 글씨를 쓰지 않는다
        else: side_text(cr, o.get('side'), t, cues, W * 0.68, H * 0.24, s)
        yield to_bytes(surf, W, H)


# 단면 도식(모나코 새 형식, 2026.12.20): 절벽 — 좁은 평지 — 바다를 옆에서 자른 그림
#   steps = {'towers': cue, 'under': cue, 'lift': cue, 'fill': cue} 중 원하는 것만. 값은 자막 번호(cue)
def anim_section(W, H, D, cues, o, geo, short=False):
    s = (W / 1080) if short else H / 803
    if short: x0, x1, top, bot = W * 0.04, W * 0.96, H * 0.10, H * 0.64
    elif o.get('side'): x0, x1, top, bot = 40 * s, W * 0.63, 40 * s, H - 50 * s
    else: x0, x1, top, bot = 70 * s, W - 70 * s, 40 * s, H - 50 * s
    WD = x1 - x0; HT = bot - top; G = top + HT * 0.62   # 평지(땅) 높이
    ST = o.get('steps', {}); SKY = (0x10, 0x12, 0x17); ROCK = (0x34, 0x30, 0x2A); SEA = (0x17, 0x25, 0x33); EARTH = (0x2A, 0x26, 0x20)
    BLD = (0x3A, 0x38, 0x34); NEW = (0x4A, 0x40, 0x2E)
    cliff_x = x0 + WD * 0.20; shore = x0 + WD * 0.52; fill_to = x0 + WD * 0.72
    def kt(key, dur=1.3, d=0.0):
        return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        cr.rectangle(x0, top, WD, HT); cr.set_source_rgba(*rgb(SKY)); cr.fill()
        kf = kt('fill', 2.2); edge = shore + (fill_to - shore) * kf
        # 땅속(평지 아래)
        cr.rectangle(x0, G, edge - x0, bot - G); cr.set_source_rgba(*rgb(EARTH)); cr.fill()
        # 바다
        cr.rectangle(edge, G + 6 * s, x1 - edge, bot - G - 6 * s); cr.set_source_rgba(*rgb(SEA)); cr.fill()
        cr.move_to(edge, G + 6 * s); cr.line_to(x1, G + 6 * s); cr.set_source_rgba(*rgb((0x4A, 0x66, 0x80))); cr.set_line_width(2 * s); cr.stroke()
        # 절벽(왼쪽 위로 솟은 바위)
        cr.move_to(x0, top + HT * 0.08); cr.line_to(cliff_x - WD * 0.06, top + HT * 0.10); cr.line_to(cliff_x, top + HT * 0.30)
        cr.line_to(cliff_x + WD * 0.02, G); cr.line_to(x0, G); cr.close_path(); cr.set_source_rgba(*rgb(ROCK)); cr.fill()
        # 메운 땅: 케이슨(네모 상자)을 먼저 놓고 그 사이를 채운다
        if 'fill' in ST:
            kc = kt('fill', 0.9); nC = 6; cw = (fill_to - shore) / nC
            cr.rectangle(shore, G, edge - shore, bot - G); cr.set_source_rgba(*rgb(NEW, 1.0)); cr.fill()
            cr.move_to(shore, G); cr.line_to(edge, G); cr.set_source_rgba(*rgb(BRASS, kf)); cr.set_line_width(4 * s); cr.stroke()
            for q in range(5):   # 바깥 둘레 콘크리트 케이슨(먼저 놓이고, 안쪽이 채워진다)
                yy = G + 8 * s + q * (bot - G - 12 * s) / 5
                cr.rectangle(fill_to - cw * 0.6, yy, cw * 0.55, (bot - G - 12 * s) / 5 - 3 * s)
            cr.set_source_rgba(*rgb(BRASS, 0.9 * kc)); cr.set_line_width(2.2 * s); cr.stroke()
            kb = kt('fill', 1.0, 2.2)
            for q, (fx, fw, fh) in enumerate(((0.56, 0.05, 0.10), (0.62, 0.04, 0.16), (0.67, 0.035, 0.08))):
                h_ = HT * fh * kb; cr.rectangle(x0 + WD * fx, G - h_, WD * fw, h_); cr.set_source_rgba(*rgb(NEW, 1)); cr.fill()
        # 원래 평지 위 집들
        for (fx, fw, fh) in ((0.24, 0.05, 0.10), (0.30, 0.04, 0.14), (0.45, 0.05, 0.09)):
            cr.rectangle(x0 + WD * fx, G - HT * fh, WD * fw, HT * fh); cr.set_source_rgba(*rgb(BLD)); cr.fill()
        # 위로: 탑
        if 'towers' in ST:
            k = kt('towers', 1.8); tx = x0 + WD * 0.36; tw = WD * 0.07; th = HT * 0.58 * k
            cr.rectangle(tx, G - th, tw, th); cr.set_source_rgba(*rgb(BLD)); cr.fill_preserve(); cr.set_source_rgba(*rgb(BRASS)); cr.set_line_width(2.4 * s); cr.stroke()
            cr.set_source_rgba(*rgb(GOLD, 0.25)); yy = G - th + 8 * s
            while yy < G - 6 * s:
                cr.rectangle(tx + 6 * s, yy, tw - 12 * s, 3 * s); yy += 11 * s
            cr.fill()
        # 아래로: 땅속 층(10층)
        if 'under' in ST:
            k = kt('under', 1.6); tx = x0 + WD * 0.36; tw = WD * 0.07; uh = (bot - G - 8 * s) * k
            cr.rectangle(tx - WD * 0.02, G, tw + WD * 0.04, uh); cr.set_source_rgba(*rgb((0x22, 0x20, 0x1C))); cr.fill_preserve()
            cr.set_source_rgba(*rgb(BRASS, 0.9)); cr.set_line_width(2 * s); cr.set_dash([6 * s, 4 * s]); cr.stroke(); cr.set_dash([])
            for q in range(1, 10):
                yy = G + (bot - G - 8 * s) * q / 10
                if yy < G + uh: cr.move_to(tx - WD * 0.02, yy); cr.line_to(tx + tw + WD * 0.02, yy)
            cr.set_source_rgba(*rgb(BRASS, 0.45)); cr.set_line_width(1.2 * s); cr.stroke()
        # 절벽 엘리베이터: 절벽 속 세로 통로 + 오르내리는 칸
        if 'lift' in ST:
            a = kt('lift', 0.5); lx = cliff_x - WD * 0.05; ly0, ly1 = G - 8 * s, top + HT * 0.12
            cr.rectangle(lx - 9 * s, ly1, 18 * s, ly0 - ly1); cr.set_source_rgba(*rgb((0x14, 0x13, 0x12), a)); cr.fill()
            ph = (t - cue(cues, ST['lift'])) / 3.0; ph = ph - math.floor(ph); pos = ease(1 - abs(1 - 2 * ph))
            cy_ = ly0 - (ly0 - ly1) * pos; cr.rectangle(lx - 8 * s, cy_ - 16 * s, 16 * s, 16 * s); cr.set_source_rgba(*rgb(BRASS, a)); cr.fill()
            # 계단처럼 오르는 에스컬레이터(절벽 비탈)
            cr.move_to(cliff_x + WD * 0.02, G - 4 * s); cr.line_to(cliff_x - WD * 0.01, top + HT * 0.32)
            cr.set_source_rgba(*rgb(GOLD, 0.6 * a)); cr.set_line_width(3 * s); cr.set_dash([5 * s, 4 * s]); cr.stroke(); cr.set_dash([])
        if o.get('labels'):
            for (txt, (fx, fy), a_at) in o['labels']: label(cr, txt, x0 + WD * fx, top + HT * fy, 22 * s, SOFT, fade(t, cue(cues, a_at), 0.4), 'mm')
        if short: pass   # 쇼츠는 자막이 같은 말을 하므로 옆 글씨를 쓰지 않는다
        else: side_text(cr, o.get('side'), t, cues, W * 0.68, H * 0.24, s)
        yield to_bytes(surf, W, H)

ANIMS = dict(section=anim_section, setback=anim_setback, block=anim_block, series=anim_series, recap=anim_recap, overlay=anim_overlay, numbers=anim_numbers, map=anim_map, route=anim_route, flight=anim_flight, card=anim_card, stack=anim_stack)

# ===== 2026.12.20 No.015~020용 도식 =====
def _area(W, H, s, short, o):
    if short: return W * 0.05, W * 0.95, H * 0.10, H * 0.64
    if o.get('side'): return 50 * s, W * 0.63, 50 * s, H - 60 * s
    return 80 * s, W - 80 * s, 50 * s, H - 60 * s

def _side(cr, o, t, cues, W, H, s, short):
    if not short: side_text(cr, o.get('side'), t, cues, W * 0.68, H * 0.24, s)

def anim_bars(W, H, D, cues, o, geo, short=False):
    """가로 막대 비교: items=[(이름, 값, 표시, 'brass'|'ink'|'dim', at)], title, src"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    items = o['items']; mx = o.get('max') or max(i[1] for i in items); n = len(items)
    ty = top + (90 if short else 40) * s
    gap = (bot - ty - 40 * s) / n; bh = min(gap * 0.42, (70 if short else 46) * s)
    lw = (0.0 if short else 0.30) * (x1 - x0)
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        if o.get('title'): put_text(cr, o['title'], (x0 + x1) / 2 if short else x0, top, 'se7', (54 if short else 40) * s, INK, fade(t, 0, 0.35), 'mt' if short else 'lt')
        for i, it in enumerate(items):
            name, val, disp, c = it[:4]; at = it[4] if len(it) > 4 else 0
            t0 = cue(cues, at) + 0.12 * i; a = fade(t, t0, 0.3); k = eout((t - t0 - 0.1) / 1.1)
            y = ty + gap * (i + 0.5)
            if short:
                put_text(cr, name, x0, y - bh * 0.5 - 8 * s, 'm', 34 * s, SOFT, a, 'lb'); bx = x0
            else:
                put_text(cr, name, x0, y, 'm', 26 * s, SOFT, a, 'lm'); bx = x0 + lw
            bw_full = (x1 - bx - (170 if short else 190) * s)
            cr.rectangle(bx, y - bh / 2, bw_full, bh); cr.set_source_rgba(*rgb(TRACK, a)); cr.fill()
            cr.rectangle(bx, y - bh / 2, bw_full * val / mx * k, bh); cr.set_source_rgba(*rgb(col(c), a)); cr.fill()
            put_text(cr, disp, bx + bw_full * val / mx * k + 14 * s, y, 'se7', (46 if short else 32) * s, BRASS if c == 'brass' else INK, a * c01(k * 3), 'lm')
        if o.get('src'): put_text(cr, o['src'], x0, bot + 10 * s, 'r', (22 if short else 17) * s, FAINT, fade(t, 0.5), 'lt')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

def anim_sink(W, H, D, cues, o, geo, short=False):
    """자카르타 단면: 바다 높이는 그대로, 땅(집)이 가라앉는다. steps: drop, wells, pipe, wall"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {})
    SKY = (0x10, 0x12, 0x17); SEA = (0x17, 0x25, 0x33); EARTH = (0x2A, 0x26, 0x20); AQ = (0x1E, 0x2C, 0x36); BLD = (0x3A, 0x38, 0x34)
    def kt(key, dur=1.3, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    sea_y = top + HT * 0.46; shore = x0 + WD * 0.66
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        cr.rectangle(x0, top, WD, HT); cr.set_source_rgba(*rgb(SKY)); cr.fill()
        kd = kt('drop', 3.2); g0 = sea_y - HT * 0.06; G = g0 + HT * 0.11 * kd   # 땅 높이: 바다보다 높았다가 낮아진다
        cr.rectangle(shore, sea_y, x1 - shore, bot - sea_y); cr.set_source_rgba(*rgb(SEA)); cr.fill()
        cr.move_to(x0, sea_y); cr.line_to(x1, sea_y); cr.set_source_rgba(*rgb((0x4A, 0x66, 0x80), 0.9)); cr.set_line_width(2 * s); cr.set_dash([10 * s, 7 * s]); cr.stroke(); cr.set_dash([])
        label(cr, o.get('sea_label', '바닷물 높이'), x1 - 10 * s, sea_y - 20 * s, 22 * s, SOFT, 1.0, 'rm')
        cr.rectangle(x0, G, shore - x0, bot - G); cr.set_source_rgba(*rgb(EARTH)); cr.fill()
        aq_t = G + (bot - G) * 0.45; aq_h = (bot - G) * 0.35 * (1 - 0.35 * kt('wells', 3.0, 0.6))
        cr.rectangle(x0, aq_t, shore - x0, aq_h); cr.set_source_rgba(*rgb(AQ)); cr.fill()
        for q in range(4):
            yy = aq_t + aq_h * (q + 0.5) / 4; cr.move_to(x0 + 10 * s, yy); cr.line_to(shore - 10 * s, yy)
        cr.set_source_rgba(*rgb((0x4A, 0x66, 0x80), 0.5)); cr.set_line_width(1.2 * s); cr.set_dash([4 * s, 6 * s]); cr.stroke(); cr.set_dash([])
        label(cr, o.get('aq_label', '지하수'), x0 + 18 * s, aq_t + aq_h / 2, 20 * s, SOFT, 1.0, 'lm')
        # 집들
        hs = [(0.06, 0.07, 0.10), (0.16, 0.05, 0.14), (0.25, 0.08, 0.08), (0.37, 0.05, 0.12), (0.46, 0.07, 0.09), (0.56, 0.05, 0.13)]
        npipe = int(round(len(hs) * o.get('pipe_share', 0.64)))
        kp = kt('pipe', 1.0); kw = kt('wells', 0.8)
        for j, (fx, fw, fh) in enumerate(hs):
            hx = x0 + WD * fx; hw = WD * fw; hh = HT * fh
            cr.rectangle(hx, G - hh, hw, hh); cr.set_source_rgba(*rgb(BLD)); cr.fill()
            if kw > 0 and j >= npipe if 'pipe' in ST else kw > 0:
                px = hx + hw / 2; cr.move_to(px, G); cr.line_to(px, G + (aq_t + aq_h * 0.5 - G) * kw)
                cr.set_source_rgba(*rgb(BRASS, 0.9)); cr.set_line_width(3 * s); cr.stroke()
                ph = ((t * 1.3 + j * 0.3) % 1.0); yy = aq_t + aq_h * 0.5 - (aq_t + aq_h * 0.5 - G) * ph
                if kw >= 1: dot(cr, px, yy, 4 * s, 'gold', 0.9)
        if kp > 0:   # 수도관: 앞쪽 집 일부만
            ex = x0 + WD * (hs[npipe - 1][0] + hs[npipe - 1][1]) if npipe else x0
            py = G + 18 * s; cr.move_to(x0, py); cr.line_to(x0 + (ex - x0) * kp, py)
            cr.set_source_rgba(*rgb(INK, 0.85)); cr.set_line_width(5 * s); cr.stroke()
            label(cr, o.get('pipe_label', '수도관'), x0 + 14 * s, py + 22 * s, 20 * s, INK, kp, 'lm')
        if 'wall' in ST:
            kwl = kt('wall', 1.4); wh = (sea_y - G + HT * 0.10) * kwl
            cr.rectangle(shore - 10 * s, sea_y - HT * 0.10 * kwl, 16 * s, (G - sea_y) + HT * 0.10 * kwl + 2 * s if G > sea_y else HT * 0.10 * kwl); cr.set_source_rgba(*rgb(BRASS, kwl)); cr.fill()
        if kd > 0:   # 내려간 높이 표시
            ax = x0 + WD * 0.62; cr.move_to(ax, g0); cr.line_to(ax, G); cr.set_source_rgba(*rgb(BRASS, kd)); cr.set_line_width(2 * s); cr.stroke()
            cr.move_to(ax - 8 * s, G - 12 * s); cr.line_to(ax, G); cr.line_to(ax + 8 * s, G - 12 * s); cr.stroke()
        if o.get('labels'):
            for (txt, (fx, fy), a_at) in o['labels']: label(cr, txt, x0 + WD * fx, top + HT * fy, 22 * s, SOFT, fade(t, cue(cues, a_at), 0.4), 'mm')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

def anim_dugout(W, H, D, cues, o, geo, short=False):
    """쿠버페디 단면: 언덕 속에 판 집. steps: shaft, rooms, temp, church"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {})
    SKY = (0x1A, 0x16, 0x12); EARTH = (0x4A, 0x30, 0x22); EARTH2 = (0x3A, 0x26, 0x1C); ROOM = (0x14, 0x12, 0x10)
    def kt(key, dur=1.0, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    G = top + HT * 0.36
    def hill_y(x):   # 왼쪽은 평지, 오른쪽은 언덕
        f = (x - x0) / WD; return G - HT * 0.16 * c01((f - 0.35) / 0.25) ** 0.8
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        cr.rectangle(x0, top, WD, HT); cr.set_source_rgba(*rgb(SKY)); cr.fill()
        # 해
        sx, sy = x0 + WD * 0.12, top + HT * 0.12; cr.arc(sx, sy, 24 * s, 0, 2 * math.pi); cr.set_source_rgba(*rgb(BRASS, 0.95)); cr.fill()
        for q in range(8):
            a_ = q * math.pi / 4 + t * 0.3; cr.move_to(sx + math.cos(a_) * 34 * s, sy + math.sin(a_) * 34 * s); cr.line_to(sx + math.cos(a_) * 48 * s, sy + math.sin(a_) * 48 * s)
        cr.set_source_rgba(*rgb(BRASS, 0.7)); cr.set_line_width(3 * s); cr.stroke()
        cr.move_to(x0, bot); n = 60
        for q in range(n + 1): x = x0 + WD * q / n; cr.line_to(x, hill_y(x))
        cr.line_to(x1, bot); cr.close_path(); cr.set_source_rgba(*rgb(EARTH)); cr.fill()
        for q in range(1, 4):   # 사암 층
            cr.move_to(x0, G + (bot - G) * q / 4); cr.line_to(x1, G + (bot - G) * q / 4)
        cr.set_source_rgba(*rgb(EARTH2, 0.9)); cr.set_line_width(2 * s); cr.stroke()
        # 땅 위 작은 집(뜨거움)
        hx = x0 + WD * 0.20; cr.rectangle(hx, G - HT * 0.07, WD * 0.08, HT * 0.07); cr.set_source_rgba(*rgb((0x5A, 0x50, 0x46))); cr.fill()
        if 'shaft' in ST:   # 오팔 광산 수직갱 + 버린 흙더미
            k = kt('shaft', 1.2); mx = x0 + WD * 0.40; d_ = (bot - G - 20 * s) * k
            cr.rectangle(mx - 8 * s, G, 16 * s, d_); cr.set_source_rgba(*rgb(ROOM)); cr.fill()
            cr.move_to(mx + 20 * s, G); cr.line_to(mx + 50 * s, G - 30 * s * k); cr.line_to(mx + 80 * s, G); cr.close_path(); cr.set_source_rgba(*rgb((0x8A, 0x80, 0x70), k)); cr.fill()
            if k >= 1:
                for q in range(3):
                    oy = G + d_ * (0.6 + 0.12 * q); cr.arc(mx + (q - 1) * 5 * s, oy, 4 * s, 0, 2 * math.pi)
                cr.set_source_rgba(*rgb(GOLD, 0.6 + 0.4 * math.sin(t * 4) ** 2)); cr.fill()
        if 'rooms' in ST:   # 언덕 옆구리로 판 방들
            k = kt('rooms', 1.4); ry = G + (bot - G) * 0.18
            for q, (fx, fw) in enumerate(((0.62, 0.10), (0.74, 0.09), (0.85, 0.08))):
                kk = c01(k * 3 - q); rx = x0 + WD * fx; rw = WD * fw * kk; rh = (bot - G) * 0.26
                if rw > 30 * s: rrect(cr, rx, ry, rw, rh, 14 * s); cr.set_source_rgba(*rgb(ROOM)); cr.fill()
                if kk > 0.9: cr.rectangle(rx + rw * 0.4, ry + rh * 0.3, rw * 0.2, rh * 0.4); cr.set_source_rgba(*rgb(GOLD, 0.35)); cr.fill()
            dx = x0 + WD * 0.62; cr.move_to(dx, ry + (bot - G) * 0.26); cr.line_to(dx - WD * 0.05, hill_y(dx - WD * 0.05) if False else ry + (bot - G) * 0.26)
            label(cr, o.get('room_label', '땅속 집'), x0 + WD * 0.76, ry - 26 * s, 22 * s, INK, k, 'mm')
        if 'church' in ST:
            k = kt('church', 1.0); rx = x0 + WD * 0.62; ry = G + (bot - G) * 0.56; rw = WD * 0.30; rh = (bot - G) * 0.30
            if rw * k > 42 * s: rrect(cr, rx, ry, rw * k, rh, 20 * s); cr.set_source_rgba(*rgb(ROOM, k)); cr.fill()
            cx = rx + rw * 0.5; cy = ry + rh * 0.5
            cr.rectangle(cx - 3 * s, cy - 22 * s, 6 * s, 44 * s); cr.rectangle(cx - 15 * s, cy - 10 * s, 30 * s, 6 * s); cr.set_source_rgba(*rgb(BRASS, k)); cr.fill()
            label(cr, o.get('church_label', '땅속 교회'), cx, ry + rh + 22 * s, 22 * s, INK, k, 'mm')
        if 'temp' in ST:   # 온도계 두 개
            k = kt('temp', 0.6)
            for (tx, ty, txt, c) in ((x0 + WD * 0.30, top + HT * 0.08, o.get('hot', '40℃ 넘는 날'), BRASS), (x0 + WD * 0.76, G + (bot - G) * 0.06 if 'rooms' not in ST else G + (bot - G) * 0.48, o.get('cool', '늘 23℃ 안팎'), INK)):
                label(cr, txt, tx, ty, 28 * s, c, k, 'mm', font='b')
        if o.get('labels'):
            for (txt, (fx, fy), a_at) in o['labels']: label(cr, txt, x0 + WD * fx, top + HT * fy, 22 * s, SOFT, fade(t, cue(cues, a_at), 0.4), 'mm')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

def anim_handshake(W, H, D, cues, o, geo, short=False):
    """선전 성중촌: 마을 집터 두 칸 → 층을 올림 → 틈이 손 닿을 만큼. steps: plots, rise, gap, towers"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {}); G = bot - HT * 0.08
    SKY = (0x10, 0x12, 0x17); BLD = (0x3A, 0x38, 0x34); BLD2 = (0x44, 0x40, 0x3A); WIN = (0x2A, 0x28, 0x25)
    def kt(key, dur=1.0, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        cr.rectangle(x0, top, WD, HT); cr.set_source_rgba(*rgb(SKY)); cr.fill()
        if 'towers' in ST:   # 뒤쪽 새 도심 빌딩
            k = kt('towers', 1.6)
            for (fx, fw, fh) in ((0.03, 0.06, 0.70), (0.11, 0.05, 0.86), (0.80, 0.06, 0.78), (0.88, 0.07, 0.62)):
                h_ = HT * fh * k; cr.rectangle(x0 + WD * fx, G - h_, WD * fw, h_); cr.set_source_rgba(*rgb((0x20, 0x22, 0x28))); cr.fill()
        cr.rectangle(x0, G, WD, bot - G); cr.set_source_rgba(*rgb((0x26, 0x24, 0x20))); cr.fill()
        kpl = kt('plots', 0.8); kr = kt('rise', 2.2); kg = kt('gap', 1.2)
        nf = 2 + int(round(6 * kr)) if 'rise' in ST else 2
        fh = HT * 0.085; bw = WD * 0.22
        gap0 = WD * 0.12; gap = gap0 - (gap0 - WD * 0.012) * kg
        cxm = x0 + WD * 0.5; lx = cxm - gap / 2 - bw; rx = cxm + gap / 2
        if kpl > 0:
            for bx_ in (lx - WD * 0.02, rx - WD * 0.0):
                cr.rectangle(bx_, G - 2 * s, bw + WD * 0.02, 6 * s); cr.set_source_rgba(*rgb(BRASS, kpl)); cr.fill()
            label(cr, o.get('plot_label', '마을 몫 집터'), cxm, G + 30 * s, 22 * s, BRASS, kpl, 'mm')
        for (bx_, c) in ((lx, BLD), (rx, BLD2)):
            for f in range(nf):
                y = G - (f + 1) * fh; cr.rectangle(bx_, y + 2 * s, bw, fh - 4 * s); cr.set_source_rgba(*rgb(c)); cr.fill()
                for wq in range(3): cr.rectangle(bx_ + bw * (0.12 + 0.3 * wq), y + fh * 0.28, bw * 0.16, fh * 0.42)
                cr.set_source_rgba(*rgb(GOLD, 0.30)); cr.fill()
        if kg > 0.95:   # 창문 사이로 뻗은 두 손
            yy = G - fh * (nf - 1.5); a = fade(t, cue(cues, ST['gap']) + 1.2, 0.4)
            cr.move_to(cxm - gap / 2 - 30 * s, yy); cr.line_to(cxm - 2 * s, yy); cr.move_to(cxm + gap / 2 + 30 * s, yy); cr.line_to(cxm + 2 * s, yy)
            cr.set_source_rgba(*rgb(BRASS, a)); cr.set_line_width(6 * s); cr.stroke(); dot(cr, cxm, yy, 9 * s, 'brass', a)
        if 'gap' in ST:
            a = fade(t, cue(cues, ST['gap']), 0.3); yy = G - fh * nf - 30 * s
            label(cr, o.get('gap_label', '틈 약 1m'), cxm, yy, 22 * s, INK, a, 'mm')
        if 'rise' in ST and kr > 0:
            label(cr, f'{nf}층', lx - 16 * s, G - fh * nf / 2, 26 * s, BRASS, kr, 'rm', font='b')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

def anim_lots(W, H, D, cues, o, geo, short=False):
    """디트로이트 한 블록: 집 24채 → 빈집 → 철거 → 옆집 마당·밭. steps: empty, demo, side, garden"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {})
    def kt(key, dur=1.0, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    cols, rows = (6, 4) if not short else (5, 4); rnd = np.random.RandomState(7); order = rnd.permutation(cols * rows)
    nE = int(cols * rows * o.get('empty_share', 0.55)); empt = set(order[:nE]); keep = [i for i in range(cols * rows) if i not in empt]
    garden = set(order[:max(1, nE // 3)]); side = set(order[nE // 3: nE])
    gx0, gy0 = x0 + 20 * s, top + 60 * s; cw = (WD - 40 * s) / cols; chh = (HT - 90 * s) / rows
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        for r in range(rows):   # 길
            yy = gy0 + chh * r - 6 * s; cr.rectangle(x0, yy, WD, 4 * s); cr.set_source_rgba(*rgb(HAIR)); cr.fill()
        ke = kt('empty', 2.0); kd = kt('demo', 1.8); ks = kt('side', 1.0); kgd = kt('garden', 1.2)
        for i in range(cols * rows):
            c_, r_ = i % cols, i // cols; lx_ = gx0 + c_ * cw; ly_ = gy0 + r_ * chh; rk = list(order).index(i) / max(1, nE)
            cr.rectangle(lx_ + 4 * s, ly_ + 4 * s, cw - 8 * s, chh - 18 * s); cr.set_source_rgba(*rgb(LAND)); cr.fill()
            hx, hy, hw, hh = lx_ + cw * 0.28, ly_ + chh * 0.22, cw * 0.44, chh * 0.42
            if i in empt:
                gone = c01((kd * 1.3) - rk * 0.3) if 'demo' in ST else 0.0
                emp = c01(ke * 1.4 - rk * 0.4)
                if gone < 1:
                    cr.rectangle(hx, hy, hw, hh); cr.set_source_rgba(*rgb(DIM if emp > 0.5 else (0x5A, 0x56, 0x50), 1 - gone)); cr.fill()
                    if emp > 0.5:   # 깨진 창(빈집)
                        cr.move_to(hx + hw * 0.2, hy + hh * 0.3); cr.line_to(hx + hw * 0.45, hy + hh * 0.65); cr.move_to(hx + hw * 0.45, hy + hh * 0.3); cr.line_to(hx + hw * 0.2, hy + hh * 0.65)
                        cr.set_source_rgba(*rgb(BG, 1 - gone)); cr.set_line_width(2 * s); cr.stroke()
                if i in side and ks > 0:
                    cr.rectangle(lx_ + 4 * s, ly_ + 4 * s, cw - 8 * s, chh - 18 * s); cr.set_source_rgba(*rgb(BRASS, 0.9 * ks)); cr.set_line_width(2.6 * s); cr.stroke()
                if i in garden and kgd > 0:
                    for rr in range(3):
                        for cc in range(5): dot(cr, lx_ + cw * (0.15 + 0.17 * cc), ly_ + chh * (0.22 + 0.2 * rr), 4.5 * s, 'gold', kgd)
            else:
                cr.rectangle(hx, hy, hw, hh); cr.set_source_rgba(*rgb((0x6A, 0x64, 0x5C))); cr.fill()
                cr.move_to(hx - 4 * s, hy); cr.line_to(hx + hw / 2, hy - hh * 0.4); cr.line_to(hx + hw + 4 * s, hy); cr.close_path(); cr.fill()
        if o.get('legend'):
            for j, (txt, c, at) in enumerate(o['legend']):
                a = fade(t, cue(cues, at), 0.4); lx2 = x0 + 20 * s + j * WD / max(3, len(o['legend']))
                cr.rectangle(lx2, top + 8 * s, 18 * s, 18 * s); cr.set_source_rgba(*rgb(col(c), a)); cr.fill(); label(cr, txt, lx2 + 28 * s, top + 17 * s, 20 * s, SOFT, a, 'lm')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

ANIMS.update(bars=anim_bars, sink=anim_sink, dugout=anim_dugout, handshake=anim_handshake, lots=anim_lots)

def frames(name, W, H, D, cues, opts, geo, short=False):
    return ANIMS[name](W, H, D, cues, opts, geo, short)

# ===== 2026.12.21 No.021~025용 도식 =====
def anim_canal(W, H, D, cues, o, geo, short=False):
    """암스테르담 운하 집 앞면: steps: tax(폭 강조), hoist(갈고리로 짐 올림), lean(앞으로 기울임), piles(말뚝·옆으로 기욺)"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {}); G = bot - HT * (0.30 if 'piles' in ST else 0.10)
    def kt(key, dur=1.0, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    houses = [(0.04, 0.13, 0.62), (0.19, 0.06, 0.70), (0.27, 0.16, 0.58), (0.45, 0.07, 0.74), (0.54, 0.12, 0.66), (0.68, 0.05, 0.72), (0.75, 0.21, 0.55)]
    NAR = 3; WIDE = 6; HO = 3
    BRICK = (0x4A, 0x36, 0x2C); BRICK2 = (0x3E, 0x2E, 0x26); WIN = (0x1C, 0x1A, 0x18)
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        ktax = kt('tax', 0.8); kh = kt('hoist', 2.6); kl = kt('lean', 1.4); kp = kt('piles', 1.2); kr = kt('piles', 2.0, 1.6)
        # 물(운하) 띠
        cr.rectangle(x0, G + 4 * s, WD, (bot - G) if 'piles' not in ST else 14 * s); cr.set_source_rgba(*rgb((0x17, 0x25, 0x33))); cr.fill()
        if 'piles' in ST:   # 무른 땅과 모래층
            cr.rectangle(x0, G + 18 * s, WD, bot - G - 18 * s); cr.set_source_rgba(*rgb((0x2A, 0x24, 0x1E))); cr.fill()
            sand = bot - (bot - G) * 0.22; cr.rectangle(x0, sand, WD, bot - sand); cr.set_source_rgba(*rgb((0x4A, 0x40, 0x30))); cr.fill()
            label(cr, o.get('soft_label', '무른 진흙'), x0 + 12 * s, G + 42 * s, 20 * s, SOFT, kp, 'lm'); label(cr, o.get('sand_label', '단단한 모래층'), x0 + 12 * s, sand + (bot - sand) / 2, 20 * s, SOFT, kp, 'lm')
        for j, (fx, fw, fh) in enumerate(houses):
            hx = x0 + WD * fx; hw = WD * fw; hh = HT * fh * (0.62 if 'piles' in ST else 0.80)
            tilt = 0.0
            if j == HO: tilt = -0.07 * kl   # 앞으로(위가 앞쪽): 화면에선 위가 살짝 보는 쪽으로 → 그림자처럼 오른쪽 위로
            if j == 5 and 'piles' in ST: tilt = 0.10 * kr
            cr.save(); cr.translate(hx + hw / 2, G); cr.rotate(tilt)
            cr.rectangle(-hw / 2, -hh, hw, hh); cr.set_source_rgba(*rgb(BRICK if j % 2 else BRICK2)); cr.fill()
            # 박공(종 모양 꼭대기)
            cr.move_to(-hw / 2, -hh); cr.line_to(-hw * 0.3, -hh - HT * 0.05); cr.line_to(0, -hh - HT * 0.08); cr.line_to(hw * 0.3, -hh - HT * 0.05); cr.line_to(hw / 2, -hh); cr.close_path(); cr.fill()
            nr = 4; ncol = max(1, int(hw / (34 * s)))
            for r in range(nr):
                for c in range(ncol):
                    ww = hw / ncol * 0.5; cr.rectangle(-hw / 2 + hw / ncol * (c + 0.25), -hh + hh * (0.08 + 0.22 * r), ww, hh * 0.12)
            cr.set_source_rgba(*rgb(GOLD, 0.22)); cr.fill()
            if j == HO and 'hoist' in ST:   # 지붕 갈고리 + 밧줄 + 짐
                bx = 0; by = -hh - HT * 0.05; cr.move_to(bx, by); cr.line_to(bx + hw * 0.9, by); cr.set_source_rgba(*rgb(INK, kh > 0)); cr.set_line_width(5 * s); cr.stroke()
                hx2 = bx + hw * 0.85; ly = -HT * 0.04 - (hh * 0.85) * kh
                cr.move_to(hx2, by); cr.line_to(hx2, ly); cr.set_source_rgba(*rgb(SOFT, 0.9)); cr.set_line_width(1.6 * s); cr.stroke()
                cr.rectangle(hx2 - 22 * s, ly, 44 * s, 34 * s); cr.set_source_rgba(*rgb(BRASS, min(1, kh * 4))); cr.fill()
            cr.restore()
            if 'tax' in ST and j in (NAR, WIDE, 1, 5):
                a = ktax; yb = G + 26 * s if 'piles' not in ST else G - hh - HT * 0.11
                cr.move_to(hx, yb); cr.line_to(hx + hw, yb); cr.set_source_rgba(*rgb(BRASS if j in (1, 5, NAR) else INK, a)); cr.set_line_width(3 * s); cr.stroke()
                for xx in (hx, hx + hw): cr.move_to(xx, yb - 8 * s); cr.line_to(xx, yb + 8 * s)
                cr.stroke()
            if 'piles' in ST:   # 집 아래 말뚝들
                n = 3; sand = bot - (bot - G) * 0.22
                for q in range(n):
                    px = hx + hw * (q + 0.5) / n; ph = (sand + 10 * s - G) * kp; rot = (j == 5 and q < 2)
                    cr.rectangle(px - 3 * s, G + 6 * s, 6 * s, ph); cr.set_source_rgba(*rgb((0x8A, 0x6A, 0x44) if not rot else (0x50, 0x40, 0x30), kp)); cr.fill()
        if 'tax' in ST:
            for (txt, j, c) in o.get('tax_labels', []):
                fx, fw, fh = houses[j]; yb = G + 26 * s if 'piles' not in ST else G - HT * fh * 0.62 - HT * 0.11
                label(cr, txt, x0 + WD * (fx + fw / 2), yb + (26 * s if 'piles' not in ST else -24 * s), 22 * s, BRASS if c == 'brass' else INK, ktax, 'mm')
        if 'lean' in ST and kl > 0.3:
            fx, fw, fh = houses[HO]; label(cr, o.get('lean_label', '일부러 앞으로'), x0 + WD * (fx + fw / 2), G - HT * fh * (0.62 if 'piles' in ST else 0.80) - HT * 0.16, 22 * s, BRASS, kl, 'mm')
        if 'piles' in ST and kr > 0.3:
            fx, fw, fh = houses[5]; label(cr, o.get('rot_label', '썩은 말뚝 → 옆으로 기욺'), x0 + WD * (fx + fw / 2), G - HT * fh * 0.62 - HT * 0.17, 22 * s, INK, kr, 'mm')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

def anim_gabarit(W, H, D, cues, o, geo, short=False):
    """파리 길 단면: steps: old(좁은 골목), wide(길을 넓힘), rule(높이=길 폭 + 45도 지붕), stone(땅 밑 채석장), tower(멀리 솟은 탑)"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {}); G = top + HT * (0.70 if 'stone' in ST else 0.86)
    def kt(key, dur=1.0, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    STONE = (0x6A, 0x60, 0x50); STONE2 = (0x58, 0x50, 0x44); OLD = (0x3A, 0x36, 0x30)
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        kw = kt('wide', 1.8); kr = kt('rule', 1.2); ks = kt('stone', 1.4); ktw = kt('tower', 1.8)
        cx = x0 + WD * 0.50; unit = HT * 0.50 / 20   # 20m = HT*0.5
        sw = (5 + 15 * kw) * unit if 'wide' in ST else 5 * unit   # 길 폭 5m → 20m
        bh = (20 * unit) if 'wide' in ST else 22 * unit
        bw = WD * 0.16
        cr.rectangle(x0, G, WD, bot - G); cr.set_source_rgba(*rgb((0x2A, 0x26, 0x20))); cr.fill()
        cr.rectangle(cx - sw / 2, G - 3 * s, sw, 6 * s); cr.set_source_rgba(*rgb(DIM)); cr.fill()
        for side_ in (-1, 1):
            bx = cx + side_ * sw / 2 - (bw if side_ < 0 else 0)
            c_ = OLD if kw < 0.5 else STONE
            cr.rectangle(bx, G - bh, bw, bh); cr.set_source_rgba(*rgb(c_)); cr.fill()
            # 45도 지붕(망사르)
            rh = 6 * unit; ex = bx + (bw if side_ < 0 else 0)
            cr.move_to(bx, G - bh); cr.line_to(bx + bw, G - bh)
            if side_ < 0: cr.line_to(bx + bw - rh, G - bh - rh); cr.line_to(bx, G - bh - rh)
            else: cr.line_to(bx + bw, G - bh - rh); cr.line_to(bx + rh, G - bh - rh)
            cr.close_path(); cr.set_source_rgba(*rgb((0x44, 0x48, 0x50))); cr.fill()
            for f in range(6):
                yy = G - bh + bh * (0.08 + 0.15 * f)
                for c in range(4): cr.rectangle(bx + bw * (0.1 + 0.22 * c), yy, bw * 0.1, bh * 0.08)
            cr.set_source_rgba(*rgb(GOLD, 0.25)); cr.fill()
            if kw > 0.8:   # 발코니 띠(같은 높이)
                for yy in (G - bh * 0.62, G - bh * 0.12):
                    cr.move_to(bx, yy); cr.line_to(bx + bw, yy)
                cr.set_source_rgba(*rgb(INK, 0.6)); cr.set_line_width(2 * s); cr.stroke()
        if 'old' in ST and kw < 0.4:
            label(cr, o.get('old_label', '골목 폭 5m'), cx, G + 28 * s, 22 * s, INK, fade(t, cue(cues, ST['old']), 0.4) * (1 - kw * 2.5), 'mm')
        if kw > 0.5:
            cr.move_to(cx - sw / 2, G + 22 * s); cr.line_to(cx + sw / 2, G + 22 * s); cr.set_source_rgba(*rgb(BRASS, kw)); cr.set_line_width(3 * s); cr.stroke()
            label(cr, o.get('wide_label', '길 폭 20m'), cx, G + 46 * s, 22 * s, BRASS, kw, 'mm')
        if kr > 0:   # 높이 = 길 폭
            hx = cx - sw / 2 - bw - 24 * s; cr.move_to(hx, G); cr.line_to(hx, G - bh * kr); cr.set_source_rgba(*rgb(BRASS)); cr.set_line_width(3 * s); cr.stroke()
            cr.move_to(cx - sw / 2 - bw - 40 * s, G - bh); cr.line_to(cx + sw / 2 + bw, G - bh); cr.set_source_rgba(*rgb(BRASS, 0.8 * kr)); cr.set_dash([8 * s, 6 * s]); cr.stroke(); cr.set_dash([])
            label(cr, o.get('rule_label', '처마 높이 20m'), cx, G - bh / 2, 22 * s, BRASS, kr, 'mm')
            label(cr, o.get('roof_label', '지붕은 45도 선 안'), cx, G - bh - 9 * unit, 20 * s, SOFT, kr, 'mm')
        if ks > 0:   # 땅 밑 채석장 갱도
            for q, (fx, fy, fw) in enumerate(((0.08, 0.35, 0.18), (0.30, 0.55, 0.22), (0.58, 0.32, 0.16), (0.76, 0.60, 0.18))):
                kk = c01(ks * 2 - q * 0.3); rrect(cr, x0 + WD * fx, G + (bot - G) * fy, WD * fw * kk + 1, (bot - G) * 0.16, 8 * s); cr.set_source_rgba(*rgb((0x10, 0x0E, 0x0C), kk)); cr.fill()
            label(cr, o.get('stone_label', '돌을 캐낸 옛 채석장'), cx, G + (bot - G) * 0.88, 22 * s, GOLD, ks, 'mm')
        if ktw > 0:
            tx = x0 + WD * 0.92; th = (G - top) * 0.98 * ktw; cr.rectangle(tx, G - th, WD * 0.05, th); cr.set_source_rgba(*rgb((0x20, 0x22, 0x28))); cr.fill_preserve()
            cr.set_source_rgba(*rgb(INK, 0.6)); cr.set_line_width(1.5 * s); cr.stroke()
            label(cr, o.get('tower_label', '210m'), tx + WD * 0.025, G - th - 18 * s, 22 * s, INK, ktw, 'mm')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

def anim_grid(W, H, D, cues, o, geo, short=False):
    """칸 채우기: n칸(=total) 중 불 켜진 칸 수가 stages에 따라 늘어난다. stages=[(at, 칸수, 글)], unit_label, total_label"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    n = o.get('n', 100); cols = o.get('cols', 20 if not short else 10); rows = (n + cols - 1) // cols
    gt = top + (110 if short else 70) * s; cw = (x1 - x0) / cols; chh = min(cw, (bot - gt - 60 * s) / rows)
    gx = x0 + ((x1 - x0) - cw * cols) / 2
    stages = o['stages']
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        if o.get('title'): put_text(cr, o['title'], (x0 + x1) / 2, top, 'se7', (54 if short else 40) * s, INK, fade(t, 0, 0.35), 'mt')
        lit = 0.0; cap = ''
        for (at, cnt, txt) in stages:
            t0 = cue(cues, at)
            if t >= t0: prev = lit; lit = prev + (cnt - prev) * eout((t - t0) / 1.4); cap = txt
        for i in range(n):
            r, c = i // cols, i % cols; xx = gx + c * cw; yy = gt + r * chh
            on = i < lit; part = c01(lit - i)
            rrect(cr, xx + 3 * s, yy + 3 * s, cw - 6 * s, chh - 6 * s, 3 * s); cr.set_source_rgba(*rgb(TRACK)); cr.fill()
            if part > 0: rrect(cr, xx + 3 * s, yy + 3 * s, cw - 6 * s, chh - 6 * s, 3 * s); cr.set_source_rgba(*rgb(BRASS, part)); cr.fill()
        yb = gt + rows * chh + 20 * s
        if cap: put_text(cr, cap, (x0 + x1) / 2, yb, 'se7', (48 if short else 34) * s, BRASS, 1.0, 'mt')
        if o.get('unit_label'): put_text(cr, o['unit_label'], (x0 + x1) / 2, yb + (66 if short else 48) * s, 'm', (30 if short else 22) * s, SOFT, fade(t, 0.3), 'mt')
        if o.get('src'): put_text(cr, o['src'], x0, bot + 10 * s, 'r', (22 if short else 17) * s, FAINT, fade(t, 0.5), 'lt')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

def anim_stairs(W, H, D, cues, o, geo, short=False):
    """계단식 지원 vs 집 먼저: steps: stairs(계단과 미끄러짐), first(바로 집으로), labels=[계단 이름들], home_label"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {}); labs = o.get('labels', ['거리', '쉼터', '임시 숙소', '훈련', '집'])
    def kt(key, dur=1.0, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    n = len(labs); sw = WD * 0.80 / n; sh = HT * 0.70 / n; bx = x0 + WD * 0.06; by = bot - HT * 0.06
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        ka = kt('stairs', 1.2); kf = kt('first', 1.4)
        for i in range(n):
            xx = bx + i * sw; yy = by - (i + 1) * sh
            cr.rectangle(xx, yy, sw, by - yy); cr.set_source_rgba(*rgb(TRACK if i < n - 1 else (0x3A, 0x30, 0x20), c01(ka * 3 - i * 0.4))); cr.fill()
            label(cr, labs[i], xx + sw / 2, yy - 20 * s, 22 * s, INK if i < n - 1 else BRASS, c01(ka * 3 - i * 0.4), 'mm')
        if ka > 0 and kf < 0.05:   # 계단을 오르다 미끄러지는 점
            ph = ((t - cue(cues, ST['stairs'])) / 3.0) % 1.0
            step = ph * (n - 1.3); k = int(step); fr = step - k
            if ph < 0.85: px = bx + (k + 0.5) * sw + fr * sw; py = by - (k + 1) * sh - 14 * s
            else: px = bx + sw * 0.5; py = by - sh - 14 * s
            dot(cr, px, py, 10 * s, 'gold', ka)
        if kf > 0:   # 바닥에서 곧장 집으로 휘어 가는 화살표
            sx, sy = bx + sw * 0.5, by - sh - 14 * s; ex, ey = bx + (n - 0.5) * sw, by - n * sh - 14 * s
            cxp, cyp = (sx + ex) / 2, top + HT * 0.05
            m = 40
            for q in range(int(m * kf)):
                u = q / m; xx = (1 - u) ** 2 * sx + 2 * (1 - u) * u * cxp + u * u * ex; yy = (1 - u) ** 2 * sy + 2 * (1 - u) * u * cyp + u * u * ey
                if q == 0: cr.move_to(xx, yy)
                else: cr.line_to(xx, yy)
            cr.set_source_rgba(*rgb(BRASS)); cr.set_line_width(5 * s); cr.stroke()
            if kf >= 1: dot(cr, ex, ey, 12 * s, 'brass', 1.0)
            label(cr, o.get('home_label', '집 먼저'), cxp, top + HT * 0.10, 26 * s, BRASS, kf, 'mm', font='b')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

ANIMS.update(canal=anim_canal, gabarit=anim_gabarit, grid=anim_grid, stairs=anim_stairs)

# --- 2026.12.23: 라파스 협곡 단면(canyon), 이스탄불 '하룻밤 집'이 층을 올리는 모습(grow)
def anim_canyon(W, H, D, cues, o, geo, short=False):
    """라파스 단면: steps: alt(높이 눈금), rich(아래 부자 동네), poor(비탈·고원의 집), cable(케이블카 선), labels 사전"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {}); L = o.get('labels', {})
    def kt(key, dur=1.2, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    # 고도 → y (3,100m 바닥 ~ 4,200m 위)
    def Y(a): return bot - (a - 3000) / 1300.0 * HT * 0.92
    gx = x0 + WD * 0.10; ax = x0 + WD * 0.06
    prof = [(0.10, 4080), (0.30, 4060), (0.36, 3900), (0.44, 3640), (0.55, 3450), (0.68, 3250), (0.80, 3200), (0.92, 3600), (1.00, 3900)]
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        ka = kt('alt', 1.0)
        for a in (3200, 3600, 4000):
            y = Y(a); cr.move_to(ax, y); cr.line_to(x1, y); cr.set_source_rgba(*rgb(HAIR, 0.5 * ka)); cr.set_line_width(1.2 * s); cr.stroke()
        # 땅
        cr.move_to(gx, bot)
        for fx, a in prof: cr.line_to(x0 + WD * fx, Y(a))
        cr.line_to(x1, bot); cr.close_path(); cr.set_source_rgba(*rgb((0x3A, 0x32, 0x28))); cr.fill_preserve(); cr.set_source_rgba(*rgb((0x5A, 0x4E, 0x3E))); cr.set_line_width(2 * s); cr.stroke()
        for a in (3200, 3600, 4000): label(cr, f'{a:,}m', x1 - 4 * s, Y(a) - 14 * s, 20 * s, SOFT, ka, 'rm')
        def yat(fx):
            for (a1, b1), (a2, b2) in zip(prof, prof[1:]):
                if a1 <= fx <= a2: u = (fx - a1) / (a2 - a1); return Y(b1 + (b2 - b1) * u)
            return Y(prof[-1][1])
        kp = kt('poor', 1.6)
        for i, fx in enumerate([0.12, 0.15, 0.18, 0.21, 0.24, 0.27, 0.33, 0.38, 0.41, 0.46, 0.50]):
            a_ = c01(kp * 3 - i * 0.18)
            if a_ <= 0: continue
            y = yat(fx); w = WD * 0.022; h = HT * 0.035
            cr.rectangle(x0 + WD * fx - w / 2, y - h, w, h); cr.set_source_rgba(*rgb((0x8A, 0x84, 0x7A), a_)); cr.fill()
        kr = kt('rich', 1.4)
        for i, fx in enumerate([0.66, 0.70, 0.74, 0.78]):
            a_ = c01(kr * 2.5 - i * 0.25)
            if a_ <= 0: continue
            y = yat(fx); w = WD * 0.034; h = HT * 0.06
            cr.rectangle(x0 + WD * fx - w / 2, y - h, w, h); cr.set_source_rgba(*rgb(BRASS, a_)); cr.fill()
        if 'rich' in ST: label(cr, L.get('rich', '남쪽 부자 동네'), x0 + WD * 0.72, Y(3200) + 26 * s, 24 * s, BRASS, kr, 'mm', font='b')
        if 'poor' in ST: label(cr, L.get('poor', '엘알토'), x0 + WD * 0.20, Y(4080) - 60 * s, 24 * s, INK, kp, 'mm', font='b')
        if 'center' in L: label(cr, L['center'], x0 + WD * 0.47, Y(3600) - 50 * s, 20 * s, SOFT, ka, 'mm')
        kc = kt('cable', 1.8)
        if kc > 0:
            sx, sy = x0 + WD * 0.20, Y(4080) - 30 * s; ex, ey = x0 + WD * 0.62, Y(3300) - 30 * s
            cr.move_to(sx, sy); cr.line_to(sx + (ex - sx) * kc, sy + (ey - sy) * kc); cr.set_source_rgba(*rgb(INK)); cr.set_line_width(2.5 * s); cr.stroke()
            ph = ((t - cue(cues, ST['cable'])) / 4.0) % 1.0
            if kc >= 1:
                for q in (0.0, 0.5):
                    u = (ph + q) % 1.0; px = sx + (ex - sx) * u; py = sy + (ey - sy) * u
                    cr.rectangle(px - 11 * s, py + 4 * s, 22 * s, 16 * s); cr.set_source_rgba(*rgb(BRASS)); cr.fill()
            label(cr, L.get('cable', '케이블카'), (sx + ex) / 2 + 30 * s, (sy + ey) / 2 - 30 * s, 22 * s, BRASS, kc, 'mm', font='b')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

def anim_grow(W, H, D, cues, o, geo, short=False):
    """하룻밤 집이 층을 올림: steps: night(단층 집), up(층 추가), crack(흔들림·금), labels 사전"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {}); L = o.get('labels', {}); n = o.get('floors', 5)
    def kt(key, dur=1.0, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    G = bot - HT * 0.08; cx = x0 + WD * 0.42; bw = WD * 0.26; fh = HT * 0.13
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H)
        cr.rectangle(x0, G, WD, bot - G); cr.set_source_rgba(*rgb((0x2A, 0x26, 0x20))); cr.fill()
        kn = kt('night', 1.0); ku = kt('up', 3.0); kc = kt('crack', 0.6)
        shake = (math.sin(t * 40) * 6 * s * kc) if kc > 0 and kc < 1 else 0
        floors = 1 + int(round((n - 1) * ku)) if 'up' in ST else 1
        for i in range(floors if kn > 0 else 0):
            a_ = kn if i == 0 else 1.0
            yy = G - (i + 1) * fh; xx = cx - bw / 2 + shake * (i + 1) / n
            cr.rectangle(xx, yy, bw, fh - 3 * s); cr.set_source_rgba(*rgb((0x6A, 0x5E, 0x4E) if i == 0 else (0x8A, 0x7E, 0x6A), a_)); cr.fill()
            for w_ in range(3):
                cr.rectangle(xx + bw * (0.14 + w_ * 0.28), yy + fh * 0.25, bw * 0.16, fh * 0.38); cr.set_source_rgba(*rgb((0x1A, 0x1A, 0x1C), a_)); cr.fill()
        # 얕은 기초
        cr.rectangle(cx - bw / 2 - 6 * s, G, bw + 12 * s, 10 * s); cr.set_source_rgba(*rgb(BRASS if 'up' in ST else HAIR, kn)); cr.fill()
        if kn > 0: label(cr, L.get('night', '하룻밤에 지은 단층집'), cx + bw / 2 + 24 * s, G - fh * 0.5, 24 * s, INK, kn, 'lm', font='b')
        if 'up' in ST and ku > 0: label(cr, L.get('up', '허가 없이 층을 올림'), cx + bw / 2 + 24 * s, G - fh * (floors - 0.5), 24 * s, BRASS, ku, 'lm', font='b')
        if 'up' in ST: label(cr, L.get('base', '기초는 그대로'), cx, G + 34 * s, 22 * s, SOFT, ku, 'mm')
        if kc > 0:
            for (a, b, c, d) in ((0.2, 0.1, 0.35, 0.5), (0.7, 0.2, 0.55, 0.6)):
                cr.move_to(cx - bw / 2 + bw * a, G - fh * floors * b); cr.line_to(cx - bw / 2 + bw * c, G - fh * floors * d)
            cr.set_source_rgba(*rgb((0xE0, 0x6A, 0x50), kc)); cr.set_line_width(3 * s); cr.stroke()
            label(cr, L.get('crack', '지진이 오면'), cx, top + HT * 0.04, 26 * s, (0xE0, 0x6A, 0x50), kc, 'mm', font='b')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

ANIMS.update(canyon=anim_canyon, grow=anim_grow)

# --- 2026.12.26: LA 단독주택 필지와 뒷마당 집(yards), 메데인 비탈 계단과 에스컬레이터(climb), 송도 갯벌 매립(reclaim)·쓰레기 관(vacuum)
def _tree(cr, x, y, r, a=1.0):
    cr.arc(x, y, r, 0, 6.2832); cr.set_source_rgba(*rgb((0x2E, 0x3A, 0x2C), a)); cr.fill()

def anim_yards(W, H, D, cues, o, geo, short=False):
    """필지마다 집 한 채. steps: zone(단독주택만 허용한 땅 표시), apt(아파트는 막힘), adu(뒷마당 작은 집). share=단독 전용 비율"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {}); L = o.get('labels', {})
    def kt(key, dur=1.0, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    cols, rows = (5, 5) if short else (8, 4); n = cols * rows; rnd = np.random.RandomState(4); order = list(rnd.permutation(n))
    multi = set(order[:n - int(round(n * o.get('share', 0.74)))]); single = [i for i in range(n) if i not in multi]
    adu = set(single[i] for i in range(len(single)) if i % 3 != 1)
    gy0 = top + 74 * s; cw = WD / cols; ch = (bot - gy0) / rows
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H); kz = kt('zone', 1.8); ka = kt('apt', 0.8); kd = kt('adu', 2.0)
        for i in range(n):
            c_, r_ = i % cols, i // cols; lx, ly = x0 + c_ * cw, gy0 + r_ * ch; g = 5 * s; w, h = cw - 2 * g, ch - 2 * g - 6 * s
            cr.rectangle(lx + g, ly + g, w, h); cr.set_source_rgba(*rgb(LAND)); cr.fill()
            if i in multi:
                cr.rectangle(lx + g + w * 0.12, ly + g + h * 0.14, w * 0.76, h * 0.72); cr.set_source_rgba(*rgb((0x50, 0x4E, 0x4A))); cr.fill()
                for q in range(3):
                    cr.rectangle(lx + g + w * (0.20 + q * 0.22), ly + g + h * 0.28, w * 0.13, h * 0.44); cr.set_source_rgba(*rgb((0x2C, 0x2C, 0x2C))); cr.fill()
                continue
            _tree(cr, lx + g + w * 0.16, ly + g + h * 0.20, 9 * s); _tree(cr, lx + g + w * 0.88, ly + g + h * 0.32, 7 * s)
            hx, hy, hw, hh = lx + g + w * 0.24, ly + g + h * 0.46, w * 0.52, h * 0.38
            cr.rectangle(hx, hy, hw, hh); cr.set_source_rgba(*rgb((0x8A, 0x82, 0x76))); cr.fill()
            cr.move_to(hx, hy + hh / 2); cr.line_to(hx + hw, hy + hh / 2); cr.set_source_rgba(*rgb((0x5E, 0x58, 0x50))); cr.set_line_width(2 * s); cr.stroke()
            rk = single.index(i) / len(single); az = c01(kz * 1.5 - rk * 0.5)
            if az > 0:
                cr.rectangle(lx + g, ly + g, w, h); cr.set_source_rgba(*rgb(BRASS, 0.13 * az)); cr.fill_preserve(); cr.set_source_rgba(*rgb(BRASS, 0.9 * az)); cr.set_line_width(2.2 * s); cr.stroke()
            if i in adu and kd > 0:
                ad = c01(kd * 1.6 - rk * 0.6); aw, ah = w * 0.27, h * 0.24
                cr.rectangle(lx + g + w * 0.52, ly + g + h * 0.10 + (1 - ad) * 12 * s, aw, ah); cr.set_source_rgba(*rgb(GOLD if 'GOLD' in globals() else BRASS, ad)); cr.fill()
        if 'zone' in ST: label(cr, L.get('zone', '단독주택만 지을 수 있는 땅'), x1 if short else x0, top + 26 * s, 27 * s, BRASS, kz, 'rm' if short else 'lm', font='b')   # 쇼츠는 왼쪽 위 장소표와 겹치지 않게 오른쪽
        if 'adu' in ST: label(cr, L.get('adu', '뒷마당의 작은 집'), x1, top + 26 * s, 27 * s, INK, kd, 'rm', font='b')
        if ka > 0: label(cr, L.get('apt', '아파트는 안 됨'), x1, top + 26 * s, 27 * s, (0xE0, 0x6A, 0x50), ka, 'rm', font='b')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

def anim_climb(W, H, D, cues, o, geo, short=False):
    """비탈 동네 단면. steps: slope(집), walk(계단을 걸어 오르는 점), esc(에스컬레이터 6구간). labels: walk, esc, top, base"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {}); L = o.get('labels', {})
    def kt(key, dur=1.0, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    ax, ay = x0 + WD * 0.10, bot - HT * 0.10; bx, by = x0 + WD * 0.90, top + HT * 0.24
    P = lambda u: (ax + (bx - ax) * u, ay + (by - ay) * u)
    rnd = np.random.RandomState(3); tone = [(0x8A, 0x5A, 0x44), (0x7A, 0x52, 0x40), (0x96, 0x6A, 0x50), (0x6E, 0x60, 0x54)]
    hs = [(u, rnd.uniform(.06, .10), tone[rnd.randint(4)]) for u in np.linspace(0.06, 0.96, 15)]
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H); kw = kt('walk', 0.8); ke = kt('esc', 2.2); kh = kt('slope', 1.2) if 'slope' in ST else 1.0
        cr.move_to(x0, bot); cr.line_to(x0, ay); cr.line_to(ax, ay); cr.line_to(bx, by); cr.line_to(x1, by); cr.line_to(x1, bot); cr.close_path(); cr.set_source_rgba(*rgb((0x2C, 0x28, 0x22))); cr.fill()
        for j, (u, h, c) in enumerate(hs):   # 비탈 아래쪽(앞)에 붙은 집
            a = c01(kh * 2.5 - j * 0.1); px, py = P(u); w = WD * 0.044
            cr.rectangle(px - w / 2, py + HT * 0.05, w, HT * h); cr.set_source_rgba(*rgb(c, a)); cr.fill()
            cr.rectangle(px - w * 0.2, py + HT * 0.05 + HT * h * 0.3, w * 0.3, HT * h * 0.32); cr.set_source_rgba(*rgb((0x1A, 0x1A, 0x1C), a)); cr.fill()
        n = 36; cr.move_to(*P(0))   # 계단
        for i in range(n):
            q0, q1 = P(i / n), P((i + 1) / n); cr.line_to(q0[0], q1[1]); cr.line_to(q1[0], q1[1])
        cr.set_source_rgba(*rgb(SOFT, 0.75 * (1 - 0.6 * ke))); cr.set_line_width(2.4 * s); cr.stroke()
        if kw > 0:
            for q in range(4 if ke <= 0 else 0):
                u = ((t - cue(cues, ST['walk'])) * 0.045 + q * 0.24) % 1.0; px, py = P(u); dot(cr, px, py - 16 * s, 8 * s, 'ink', kw)
            if ke < 0.3: label(cr, L.get('walk', '계단 약 350개'), *(lambda p: (p[0] - 34 * s, p[1] - 74 * s))(P(0.46)), 30 * s, INK, kw * (1 - ke * 3), 'rm', font='b')
        if ke > 0:
            for q in range(6):
                k = c01(ke * 6 - q); u0, u1 = q / 6 + 0.012, (q + 1) / 6 - 0.012
                if k <= 0: continue
                p0, p1 = P(u0), P(u0 + (u1 - u0) * k); cr.move_to(p0[0], p0[1] - 9 * s); cr.line_to(p1[0], p1[1] - 9 * s); cr.set_source_rgba(*rgb(BRASS)); cr.set_line_width(9 * s); cr.stroke()
            if ke >= 1:
                for q in range(7):
                    u = ((t - cue(cues, ST['esc'])) * 0.16 + q / 7) % 1.0; px, py = P(u); dot(cr, px, py - 26 * s, 8 * s, 'ink', 1.0)
            pm = P(0.46); label(cr, L.get('esc', '에스컬레이터 6구간'), pm[0] - 34 * s, pm[1] - 74 * s, 30 * s, BRASS, ke, 'rm', font='b')
        if 'top' in L: label(cr, L['top'], x1 - 6 * s, by - 56 * s, 24 * s, SOFT, 1.0, 'rm')
        if 'base' in L: label(cr, L['base'], x0 + 6 * s, ay - 30 * s, 24 * s, SOFT, 1.0, 'lm')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

def anim_reclaim(W, H, D, cues, o, geo, short=False):
    """갯벌 매립 단면. steps: fill(둑과 흙), pipe(관을 먼저 묻음), city(그 위에 도시)"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {}); L = o.get('labels', {})
    def kt(key, dur=1.0, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    sea = top + HT * 0.60; mud = top + HT * 0.74; lx = x0 + WD * 0.14; rx = x0 + WD * 0.80; G = top + HT * 0.52
    bld = [(0.18, .06, .20), (0.26, .05, .30), (0.33, .06, .24), (0.44, .05, .36), (0.51, .05, .28), (0.60, .06, .22), (0.68, .05, .32), (0.74, .04, .18)]
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H); kf = kt('fill', 2.6); kp = kt('pipe', 1.8); kc = kt('city', 2.0)
        cr.rectangle(x0, sea, WD, bot - sea); cr.set_source_rgba(*rgb((0x17, 0x25, 0x33))); cr.fill()
        cr.move_to(x0, sea + 3 * s)
        for q in range(41): cr.line_to(x0 + WD * q / 40, sea + math.sin(q * 0.9 + t * 1.6) * 3 * s)
        cr.set_source_rgba(*rgb((0x4A, 0x66, 0x80))); cr.set_line_width(2 * s); cr.stroke()
        cr.rectangle(x0, mud, WD, bot - mud); cr.set_source_rgba(*rgb((0x33, 0x2E, 0x28))); cr.fill()
        label(cr, L.get('mud', '갯벌'), x0 + 14 * s, mud + 30 * s, 24 * s, SOFT, 1.0, 'lm')
        if kf > 0:
            fr = lx + (rx - lx) * kf; y = mud - (mud - G) * c01(kf * 1.3)
            cr.rectangle(lx, y, fr - lx, mud - y); cr.set_source_rgba(*rgb((0x5E, 0x50, 0x3C))); cr.fill()
            for xx in (lx, rx):
                cr.move_to(xx - 26 * s, mud); cr.line_to(xx - 8 * s, G - 8 * s); cr.line_to(xx + 8 * s, G - 8 * s); cr.line_to(xx + 26 * s, mud); cr.close_path(); cr.set_source_rgba(*rgb((0x86, 0x80, 0x76), c01(kf * 4))); cr.fill()
        if kp > 0:
            y = G + (mud - G) * 0.55; cr.move_to(lx + 26 * s, y); cr.line_to(lx + 26 * s + (rx - lx - 52 * s) * kp, y); cr.set_source_rgba(*rgb(BRASS)); cr.set_line_width(9 * s); cr.stroke()
            label(cr, L.get('pipe', '쓰레기 관을 먼저 묻음'), (lx + rx) / 2, mud + 34 * s, 27 * s, BRASS, kp, 'mm', font='b')
        if kc > 0:
            for j, (fx, fw, fh) in enumerate(bld):
                k = c01(kc * 2.4 - j * 0.18); h = HT * fh * k; cr.rectangle(x0 + WD * fx, G - h, WD * fw, h); cr.set_source_rgba(*rgb((0x6E, 0x74, 0x7A))); cr.fill()
                for r in range(int(h // (16 * s))): cr.rectangle(x0 + WD * fx + 5 * s, G - h + 6 * s + r * 16 * s, WD * fw - 10 * s, 6 * s)
                cr.set_source_rgba(*rgb((0x3E, 0x44, 0x4A))); cr.fill()
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

def anim_vacuum(W, H, D, cues, o, geo, short=False):
    """쓰레기 관 단면: 아파트 투입구 → 땅속 관 → 집하장. steps: drop(투입), suck(빨려 감), rust(부식·막힘). labels: inlet, pipe, hub, rust"""
    s = (W / 1080) if short else H / 803; x0, x1, top, bot = _area(W, H, s, short, o)
    WD = x1 - x0; HT = bot - top; ST = o.get('steps', {}); L = o.get('labels', {})
    def kt(key, dur=1.0, d=0.0): return ease((t - cue(cues, ST[key]) - d) / dur) if key in ST else 0.0
    G = top + HT * 0.56; py = G + HT * 0.24; ins = [0.12, 0.30, 0.48]; hub = 0.80
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; surf, cr = new_frame(W, H); kd = kt('drop', 0.9); ks = kt('suck', 1.0); kr = kt('rust', 1.0)
        cr.rectangle(x0, G, WD, bot - G); cr.set_source_rgba(*rgb((0x2C, 0x28, 0x22))); cr.fill()
        for j, fx in enumerate(ins):
            h = HT * (0.40, 0.50, 0.44)[j]; bw = WD * 0.105; bx = x0 + WD * fx - bw / 2 - WD * 0.02
            cr.rectangle(bx, G - h, bw, h); cr.set_source_rgba(*rgb((0x5A, 0x5E, 0x62))); cr.fill()
            for r in range(8):
                for c in range(3): cr.rectangle(bx + bw * (0.14 + c * 0.27), G - h + h * (0.05 + r * 0.115), bw * 0.17, h * 0.06)
            cr.set_source_rgba(*rgb((0x30, 0x33, 0x36))); cr.fill()
        hx = x0 + WD * hub; cr.rectangle(hx - WD * 0.09, G - HT * 0.20, WD * 0.18, HT * 0.20); cr.set_source_rgba(*rgb((0x46, 0x42, 0x3A))); cr.fill()
        label(cr, L.get('hub', '집하장'), hx, G - HT * 0.10, 28 * s, INK, 1.0, 'mm', font='b')
        cr.set_line_width(15 * s); cr.set_source_rgba(*rgb((0x74, 0x6C, 0x5C)))
        for fx in ins: cr.move_to(x0 + WD * (fx + 0.055), G - 14 * s); cr.line_to(x0 + WD * (fx + 0.055), py); cr.stroke()
        cr.move_to(x0 + WD * (ins[0] + 0.055) - 7 * s, py); cr.line_to(hx, py); cr.line_to(hx, G); cr.stroke()
        for fx in ins:
            cr.rectangle(x0 + WD * (fx + 0.055) - 15 * s, G - 44 * s, 30 * s, 44 * s); cr.set_source_rgba(*rgb(BRASS)); cr.fill()
        if kd > 0: label(cr, L.get('inlet', '투입구'), x0 + WD * (ins[2] + 0.055) + 30 * s, G - 30 * s, 26 * s, BRASS, kd, 'lm', font='b')
        label(cr, L.get('pipe', '땅속 관'), x0 + WD * 0.62, py + 36 * s, 26 * s, SOFT, max(kd, ks, 0.0 if ST else 1.0), 'mm')
        if ks > 0 and kr < 0.5:   # 빨려 가는 봉투
            for j, fx in enumerate(ins):
                sx = x0 + WD * (fx + 0.055); L1, L2, L3 = py - G, hx - sx, py - G; tot = L1 + L2 + L3
                for q in range(2):
                    d = (((t - cue(cues, ST['suck'])) * 0.32 + q * 0.5 + j * 0.17) % 1.0) * tot
                    if d < L1: X, Y = sx, G + d
                    elif d < L1 + L2: X, Y = sx + d - L1, py
                    else: X, Y = hx, py - (d - L1 - L2)
                    dot(cr, X, Y, 9 * s, 'ink', ks)
        if kr > 0:
            for fx in (0.27, 0.44, 0.66):
                X = x0 + WD * fx; cr.set_source_rgba(*rgb((0xE0, 0x6A, 0x50), kr)); cr.set_line_width(4 * s)
                for a, b in ((-1, -1), (-1, 1)): cr.move_to(X + 13 * s * a, py + 13 * s * b); cr.line_to(X - 13 * s * a, py - 13 * s * b)
                cr.stroke()
            label(cr, L.get('rust', '부식 · 고장'), x0 + WD * 0.40, py - 40 * s, 28 * s, (0xE0, 0x6A, 0x50), kr, 'mm', font='b')
        _side(cr, o, t, cues, W, H, s, short)
        yield to_bytes(surf, W, H)

ANIMS.update(yards=anim_yards, climb=anim_climb, reclaim=anim_reclaim, vacuum=anim_vacuum)
