# -*- coding: utf-8 -*-
"""위성 이동 장면(스카이캠) — 2026.12.17 Paul 요청으로 새로 만든 교통 쇼츠 표준.

  · 위성지도를 한 장의 큰 모자이크로 받아 두고, 영상 매 프레임마다 카메라 위치·확대를 연속 곡선(Catmull-Rom)으로
    계산해 잘라 낸다 → 프레임을 건너뛰는 끊김 없이 30fps로 부드럽게 이동. 정거장마다 속도가 느려지고, 구간 사이에서는
    살짝 줌아웃해 주변 맥락을 보여 준다.
  · 화면 위에 위치 표기: 역(흰 칩) · 신도시·지구(민트 점선+글자) · 대단지(금색 칩) · 마트·백화점(하늘색 칩),
    상단 "지금 보는 곳", 하단 출발→도착 진행 막대(현재 위치 점).
  · 좌표는 Mapbox Search(공개 POI)에서 확인한 실제 위치만 쓴다. 노선(빨간 선)은 브동산 추정이며 '실제 노선 아님'을 항상 표기.

spec = dict(
  keys=[(lon, lat, scale, '지금 보는 곳 문구', '진행막대 짧은 이름'), ...],   # scale: 모자이크 1px당 화면 px (0.5=넓게 ~ 0.95=가깝게)
  route=[(lon, lat), ...] | None, route_note='빨간 선 = 브동산 추정 경로 · 실제 노선 아님',
  landmarks=[dict(name='구리역', at=(lon, lat), kind='station'|'town'|'apt'|'mart'|'poi', sub='경의중앙선'), ...],
)
사용: cam = SkyCam(spec, 'slug'); img = cam.frame(u, t)   # u: 0~1 경로 진행, t: 초(점선 흐름용) → PIL 1080×1080
"""
import os, math, subprocess, concurrent.futures as cf
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

TOKEN = open(os.environ.get('MAPBOX_TOKEN_FILE', '/home/claude/hub/token')).read().strip()
Z = int(os.environ.get('SKYCAM_Z', '15')); TS = 1024; WORLD = TS * 2 ** Z          # 기본 z15 타일(@2x 1024px) 기준 세계 픽셀. 60km급 넓은 노선은 SKYCAM_Z=14(+키 scale 2배)로 모자이크 크기를 줄인다
FONTS = '/tmp/nanum/'
_NOTO = '/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'
def FB(s):
    try: return ImageFont.truetype(FONTS + 'NanumGothic-ExtraBold.ttf', s)
    except OSError: return ImageFont.truetype(_NOTO % 'Black', s)
def FR(s):
    try: return ImageFont.truetype(FONTS + 'NanumGothic-Bold.ttf', s)
    except OSError: return ImageFont.truetype(_NOTO % 'Bold', s)

def wpx(lon, lat):
    la = math.radians(lat)
    return (lon + 180) / 360 * WORLD, (1 - math.log(math.tan(la) + 1 / math.cos(la)) / math.pi) / 2 * WORLD

def _cr(P, i, f):
    """균일 Catmull-Rom (P: ndarray n×d)"""
    n = len(P); g = lambda k: P[min(n - 1, max(0, k))]
    p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
    return 0.5 * ((2 * p1) + (-p0 + p2) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (-p0 + 3 * p1 - 3 * p2 + p3) * f ** 3)

def _fetch(x, y, path):
    if os.path.exists(path) and os.path.getsize(path) > 20000: return
    u = f'https://api.mapbox.com/styles/v1/mapbox/satellite-v9/tiles/512/{Z}/{x}/{y}@2x?access_token={TOKEN}'
    for _ in range(4):
        subprocess.run(['curl', '-s', '-m', '60', '-o', path, u])
        if os.path.exists(path) and os.path.getsize(path) > 20000: return

class SkyCam:
    def __init__(s, spec, slug, margin_px=900):
        s.spec = spec; keys = spec['keys']
        pts = [wpx(k[0], k[1]) for k in keys] + [wpx(*l['at']) for l in spec.get('landmarks', [])] + [wpx(*p) for p in (spec.get('route') or [])]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        x0, x1 = int((min(xs) - margin_px) // TS), int((max(xs) + margin_px) // TS)
        y0, y1 = int((min(ys) - margin_px) // TS), int((max(ys) + margin_px) // TS)
        s.ox, s.oy = x0 * TS, y0 * TS
        cache = f'/tmp/skycam-{slug}'; os.makedirs(cache + '/t', exist_ok=True); mp = f'{cache}/mosaic-{x0}-{y0}-{x1}-{y1}.jpg'
        if not os.path.exists(mp):
            jobs = [(x, y, f'{cache}/t/{x}_{y}.jpg') for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)]
            with cf.ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: _fetch(*a), jobs))
            mos = np.zeros(((y1 - y0 + 1) * TS, (x1 - x0 + 1) * TS, 3), np.uint8)
            for x, y, p in jobs:
                im = cv2.imread(p)
                if im is not None: mos[(y - y0) * TS:(y - y0 + 1) * TS, (x - x0) * TS:(x - x0 + 1) * TS] = im
            cv2.imwrite(mp, mos, [cv2.IMWRITE_JPEG_QUALITY, 92])
        mos = cv2.imread(mp)
        hsv = cv2.cvtColor(mos, cv2.COLOR_BGR2HSV)       # 글자가 잘 보이도록 살짝 어둡게·채도 낮춤
        hsv[..., 1] = cv2.convertScaleAbs(hsv[..., 1], alpha=0.78); hsv[..., 2] = cv2.convertScaleAbs(hsv[..., 2], alpha=0.74)
        s.mos = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        yy, xx = np.mgrid[0:1080, 0:1080]
        s.vig = np.clip(1 - 0.45 * (((xx - 540) / 760.0) ** 2 + ((yy - 540) / 760.0) ** 2), .55, 1).astype(np.float32)[..., None]
        s.K = np.array([[p[0] - s.ox, p[1] - s.oy] for p in pts[:len(keys)]], np.float64)
        s.logS = np.log(np.array([[k[2]] for k in keys], np.float64))
        s.n = len(keys)
        # 노선(모자이크 좌표, 촘촘히 보간)
        s.route = None
        if spec.get('route'):
            R = np.array([[a - s.ox, b - s.oy] for a, b in (wpx(*p) for p in spec['route'])], np.float64); out = []
            for i in range(len(R) - 1):
                for f in np.linspace(0, 1, max(2, int(np.linalg.norm(R[i + 1] - R[i]) / 8)), endpoint=False): out.append(_cr(R, i, f))
            out.append(R[-1]); s.route = np.array(out, np.float32)
        s.lm = []
        for l in spec.get('landmarks', []):
            x, y = wpx(*l['at']); s.lm.append(dict(l, wx=x - s.ox, wy=y - s.oy))
        s.prio = {'station': 0, 'town': 1, 'apt': 2, 'mart': 3, 'poi': 3}

    # ---- 카메라 ----
    def cam(s, u):
        v = min(max(u, 0.0), 1.0) * (s.n - 1); i = min(int(v), s.n - 2); f = v - i
        f2 = f - 0.55 * math.sin(2 * math.pi * f) / (2 * math.pi)        # 정거장에서 느려지고 구간 중간에서 빨라짐(연속 속도)
        c = _cr(s.K, i, f2); sc = math.exp(float(_cr(s.logS, i, f2)[0])) * (1 - 0.20 * math.sin(math.pi * f2))   # 구간 중간 줌아웃
        return c[0], c[1], sc, i + f2

    # ---- 그리기 ----
    def frame(s, u, t=0.0):
        cx, cy, sc, v = s.cam(u)
        M = np.float32([[sc, 0, 540 - sc * cx], [0, sc, 540 - sc * cy]])
        img = cv2.warpAffine(s.mos, M, (1080, 1080), flags=cv2.INTER_LINEAR)
        img = (img * s.vig).astype(np.uint8)
        P = lambda x, y: (540 + sc * (x - cx), 540 + sc * (y - cy))
        if s.route is not None: img = s._route(img, sc, cx, cy, t)
        im = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).convert('RGBA')
        im.alpha_composite(s._labels(P, sc)); im.alpha_composite(s._hud(v))
        return im.convert('RGB')

    def _route(s, img, sc, cx, cy, t):
        pts = np.stack([540 + sc * (s.route[:, 0] - cx), 540 + sc * (s.route[:, 1] - cy)], 1)
        vis = (pts[:, 0] > -60) & (pts[:, 0] < 1140) & (pts[:, 1] > -60) & (pts[:, 1] < 1140)
        if not vis.any(): return img
        idx = np.where(vis)[0]; groups = np.split(idx, np.where(np.diff(idx) > 1)[0] + 1)
        glow = np.zeros((270, 270, 3), np.uint8); line = img.copy()
        for g in groups:
            if len(g) < 2: continue
            q = pts[g]; cv2.polylines(glow, [(q / 4).astype(np.int32)], False, (70, 40, 255), 9, cv2.LINE_AA)
            cv2.polylines(line, [q.astype(np.int32)], False, (70, 41, 238), 13, cv2.LINE_AA)
        glow = cv2.GaussianBlur(glow, (0, 0), 5); img = cv2.add(line, cv2.resize(glow, (1080, 1080), interpolation=cv2.INTER_LINEAR))
        # 흐르는 흰 점선
        ph = int(t * 14) % 7
        for g in groups:
            q = pts[g]
            for a in range(ph, len(q) - 3, 7): cv2.polylines(img, [q[a:a + 4].astype(np.int32)], False, (255, 255, 255), 4, cv2.LINE_AA)
        return img

    def _labels(s, P, sc):
        im = Image.new('RGBA', (1080, 1080)); d = ImageDraw.Draw(im); placed = []
        wide = sc < 0.6
        for l in sorted(s.lm, key=lambda l: s.prio.get(l.get('kind', 'poi'), 3)):
            x, y = P(l['wx'], l['wy']); k = l.get('kind', 'poi')
            if wide and k in ('mart', 'poi'): continue                   # 넓게 볼 때는 역·신도시·대단지만(글자 겹침 방지)
            edge = min(x, y, 1080 - x, 1080 - y)
            if edge < -20: continue
            a = int(255 * min(1, max(0, (edge + 20) / 110)))
            if k == 'town':
                f = FB(44); n = l['name']; tw = d.textlength(n, font=f)
                r = l.get('r', 190) * sc / 0.8
                self_dash(d, x, y, r, a)
                box = [x - tw / 2 - 8, y - 30, x + tw / 2 + 8, y + 30]
                if _hit(box, placed): continue
                d.text((x, y), n, font=f, fill=(120, 255, 215, a), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, a)); placed.append(box)
                if l.get('sub'): d.text((x, y + 40), l['sub'], font=FR(28), fill=(255, 255, 255, a), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, a))
                continue
            fs = 40 if k == 'station' else 32; f1 = FB(fs); f2 = FR(int(fs * .62)); n, sub = l['name'], l.get('sub', '')
            tw = max(d.textlength(n, font=f1), d.textlength(sub, font=f2) if sub else 0) + 30; hh = fs + 18 + (int(fs * .62) + 6 if sub else 0)
            for dx, dy in ((26, 0), (-26 - tw, 0), (-tw / 2, -hh - 30), (-tw / 2, 30)):
                box = [x + dx, y - hh / 2 + dy, x + dx + tw, y + hh / 2 + dy]
                if not _hit(box, placed) and box[0] > 8 and box[2] < 1072 and box[1] > 90 and box[3] < 960: break
            else: continue
            placed.append(box)
            if k == 'station':
                d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=(255, 255, 255, a), outline=(225, 40, 70, a), width=6); bg, fc, sc2 = (255, 255, 255, a), (17, 17, 17, a), (110, 110, 110, a)
            elif k == 'apt':
                d.rectangle([x - 11, y - 11, x + 11, y + 11], fill=(240, 196, 106, a), outline=(60, 40, 10, a), width=3); bg, fc, sc2 = (240, 196, 106, a), (24, 16, 6, a), (90, 62, 20, a)
            else:
                d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(150, 205, 215, a), outline=(10, 50, 60, a), width=3); bg, fc, sc2 = (163, 200, 204, a), (10, 40, 48, a), (40, 80, 90, a)
            d.rounded_rectangle(box, 9, fill=bg); d.text((box[0] + 15, box[1] + 8), n, font=f1, fill=fc)
            if sub: d.text((box[0] + 15, box[1] + 8 + fs + 4), sub, font=f2, fill=sc2)
        return im

    def _hud(s, v):
        im = Image.new('RGBA', (1080, 1080)); d = ImageDraw.Draw(im); keys = s.spec['keys']
        i = min(s.n - 1, int(round(v))); lab = keys[i][3]
        f = FB(40); tw = d.textlength(lab, font=f); w = tw + 150
        d.rectangle([0, 0, 1080, 96], fill=(8, 8, 9, 150))
        d.rectangle([34, 20, 42, 76], fill=(200, 164, 92, 255)); d.text((58, 26), '지금 보는 곳', font=FR(24), fill=(200, 164, 92, 255)); d.text((58, 48), lab, font=f, fill=(255, 255, 255, 255), anchor='lm') if False else d.text((58, 46), lab, font=f, fill=(255, 255, 255, 255))
        # 하단 진행 막대(출발 → 도착)
        y = 1018; x0, x1 = 90, 990
        d.rectangle([0, 962, 1080, 1080], fill=(8, 8, 9, 170))
        if s.spec.get('route_note'): d.text((540, 975), s.spec['route_note'], font=FR(24), fill=(255, 120, 135, 255), anchor='mt')
        d.line([x0, y, x1, y], fill=(120, 120, 120, 255), width=5)
        fx = x0 + (x1 - x0) * v / (s.n - 1); d.line([x0, y, fx, y], fill=(255, 255, 255, 255), width=5)
        for j, k in enumerate(keys):
            px = x0 + (x1 - x0) * j / (s.n - 1); on = j <= v + 0.01
            d.ellipse([px - 9, y - 9, px + 9, y + 9], fill=(255, 255, 255, 255) if on else (50, 50, 52, 255), outline=(225, 40, 70, 255), width=3)
            d.text((px, y + 16), k[4], font=FR(24), fill=(255, 255, 255, 255) if on else (170, 170, 170, 255), anchor='mt')
        d.ellipse([fx - 13, y - 13, fx + 13, y + 13], fill=(225, 40, 70, 255), outline=(255, 255, 255, 255), width=4)
        return im

def self_dash(d, x, y, r, a):
    """민트 점선 원(신도시·지구 범위 개략)"""
    n = 36
    for i in range(0, n, 2):
        a0, a1 = 360 * i / n, 360 * (i + 1) / n
        d.arc([x - r, y - r * .62, x + r, y + r * .62], a0, a1, fill=(46, 235, 178, a), width=5)

def _hit(b, placed):
    return any(not (b[2] < p[0] or b[0] > p[2] or b[3] < p[1] or b[1] > p[3]) for p in placed)
