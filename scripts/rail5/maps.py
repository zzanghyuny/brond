# -*- coding: utf-8 -*-
"""5차 철도망 신규 노선 개략 지도(브동산 흑백 + 황동).

  python3 maps.py <출력폴더>
    map-korea.png      전국(신규 황동 실선, 이월 회색 점선)
    map-metro.png      수도권 확대
    map-<권역>.png     충청·호남·영남·강원 (카드뉴스·쇼츠용, 그 권역 노선만 강조)
선 = 사업 이름의 끝점을 이은 직선(실제 노선 아님). 바탕: 통계청 경계 + © Mapbox © OpenStreetMap 물 레이어.
"""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shorts'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank_map import RegionMap, place
from lines import LINES

FONTS = os.environ.get('QUIZ_FONTS', '/tmp/nanum/')
BRASS = (200, 164, 92); INK = (244, 241, 234); SOFT = (170, 166, 158); GREY = (120, 118, 112)
def F(px, w='B'): return ImageFont.truetype(FONTS + 'NanumGothic-%s.ttf' % {'R': 'Regular', 'B': 'Bold', 'X': 'ExtraBold'}[w], px)

SHORT = {  # 지도 라벨(짧게)
    'CTX 서대전 연장': 'CTX 서대전', '대구경북신공항 광역철도 안동 연장': '신공항~안동', '광주~화순 광역철도': '광주~화순',
    '대구도시철도 1호선 영천 연장': '대구1호선 영천', '전주~김천': '전주~김천', '원주~춘천': '원주~춘천', '대전~전주': '대전~전주',
    '가덕도신공항~울산(태화강) 광역철도': '가덕도~울산', '녹산~진해 광역철도': '녹산~진해', '고속철도 세종 연결선': 'KTX 세종선',
    '중부내륙선 감곡~혁신도시 지선': '감곡~혁신도시', '서울 6호선 남양주 연장': '6호선 남양주', '서울 2호선 신정지선 김포 연장': '2호선 김포',
    '위례신사선 하남 연장': '위례신사선 하남', 'GTX-D·E·F': 'GTX-D(개략)', '위례과천선 의왕 연장': '위례과천선 의왕',
    '서울 8호선 의정부 연장': '8호선 의정부', '고양은평선 일산 연장': '고양은평선 일산', '광명시흥선': '광명시흥선',
    '동대구~창원~가덕도신공항 고속화': '동대구~창원~가덕도', '호남일반선 고속화(논산~익산)': '논산~익산 고속화',
    '중부권 동서횡단철도': '중부권 동서횡단', '인천발 KTX 인천공항 연장': '인천발KTX 공항', '수서고속선 수서~평택 2복선화': '수서~평택 2복선',
    '경부일반선 의왕~천안 3복선화': '의왕~천안 3복선', '경강선 삼동~부발 2복선화': '삼동~부발 2복선', '평창정선선': '평창정선선',
    '경부선~포승평택선 연결선': '포승 연결선', '포승평택선~서해선 연결선': '', '청주공항~김천': '청주공항~김천',
    '김천구미~신공항~의성': '김천구미~신공항', '사천 우주항공선': '사천 우주항공', '고흥 우주선': '고흥 우주선',
    '경원선 전철화(연천~백마고지)': '경원선 전철화',
}

def poly_mid(pts):
    segs = list(zip(pts, pts[1:])); tot = sum(math.dist(a, b) for a, b in segs); h = tot / 2
    for a, b in segs:
        d = math.dist(a, b)
        if h <= d: t = h / d if d else 0; return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        h -= d
    return pts[-1]

def dashed(d, pts, fill, width, dash=10, gap=8):
    for a, b in zip(pts, pts[1:]):
        L = math.dist(a, b); n = max(1, int(L // (dash + gap)) + 1)
        for i in range(n):
            s = i * (dash + gap) / L if L else 0; e = min(1, (i * (dash + gap) + dash) / L) if L else 1
            if s >= 1: break
            d.line([(a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s), (a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e)], fill=fill, width=width)

class Cropped:
    def __init__(self, m, x0, y0, k): self.m, self.x0, self.y0, self.k = m, x0, y0, k
    def xy(self, lon, lat): x, y = self.m.xy(lon, lat); return (x - self.x0) / self.k, (y - self.y0) / self.k

def base(key, w, h, crop=None, big=3200):
    """crop=(lon0, lat0, lon1, lat1): 큰 지도를 그려 그 상자만 잘라 w×h로(가로세로 비는 맞춰 넓힘)."""
    if not crop:
        m = RegionMap(key, w, h); return m.img.copy(), m
    m = RegionMap(key, big, big)
    x0, y1 = m.xy(crop[0], crop[1]); x1, y0 = m.xy(crop[2], crop[3])
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; bw, bh = x1 - x0, y1 - y0
    if bw / bh > w / h: bh = bw * h / w
    else: bw = bh * w / h
    x0, y0 = cx - bw / 2, cy - bh / 2; k = bw / w
    img = m.img.crop((int(x0), int(y0), int(x0 + bw), int(y0 + bh))).resize((w, h), Image.LANCZOS)
    return img, Cropped(m, x0, y0, k)

def draw(key, w, h, focus=None, labels=True, lab_px=22, lw=6, only=None, title=None, sub=None, progress=None, crop=None, skip_label=(), box=None):
    """focus: 강조할 권역 이름(그 외 신규 노선은 흐리게). only: 이름 목록(그것만). progress: {이름: 0~1} 선 그리기 진행."""
    img, m = base(key, w, h, crop); d = ImageDraw.Draw(img, 'RGBA')
    if box:
        (bx0, by0), (bx1, by1) = m.xy(box[0], box[3]), m.xy(box[2], box[1])
        d.rectangle([bx0, by0, bx1, by1], outline=(200, 164, 92, 200), width=2)
        d.text((bx0 + 6, by0 - 6), '수도권 확대 지도 따로', font=F(lab_px - 2), fill=BRASS + (255,), anchor='ld')
    items = [l for l in LINES if l[4] and (only is None or l[0] in only)]
    for nm, cat, reg, st, pts, _ in items:
        if st != 'carry': continue
        dashed(d, [m.xy(*p) for p in pts], GREY + (200,), max(2, lw // 2))
    labs = []
    for nm, cat, reg, st, pts, _ in items:
        if st != 'new': continue
        xy = [m.xy(*p) for p in pts]
        if progress is not None:
            pr = progress.get(nm, 1.0)
            if pr <= 0: continue
            xy = cut(xy, pr)
        dim = focus is not None and reg != focus
        col = (BRASS + (90,)) if dim else (BRASS + (255,))
        d.line(xy, fill=col, width=lw, joint='curve')
        for p in (xy[0], xy[-1]):
            r = lw * 0.9; d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=(10, 10, 11, 255), outline=col, width=max(2, lw // 3))
        if labels and not dim and reg not in skip_label and SHORT.get(nm) and (progress is None or progress.get(nm, 1) >= 1):
            labs.append((SHORT[nm], poly_mid(xy)))
    if labels and labs:
        f = F(lab_px)
        pos = place_rects([(x, y - lab_px * 0.9) for _, (x, y) in labs], [f.getlength(t) + 18 for t, _ in labs], lab_px * 1.45, w, h)
        for (t, (x0, y0)), (x, y) in zip(labs, pos):
            tw = f.getlength(t)
            x = min(max(x, tw / 2 + 8), w - tw / 2 - 8)
            if math.dist((x, y), (x0, y0)) > lab_px * 1.2: d.line([(x0, y0), (x, y)], fill=(200, 164, 92, 150), width=1)
            d.rounded_rectangle([x - tw / 2 - 7, y - lab_px * 0.68, x + tw / 2 + 7, y + lab_px * 0.68], radius=6, fill=(8, 8, 9, 215))
            d.text((x, y), t, font=f, fill=INK, anchor='mm')
    return img, m

def place_rects(pts, ws, hh, W, H, iters=3000):
    q = [list(p) for p in pts]; n = len(q)
    for _ in range(iters):
        moved = False
        for i in range(n):
            for j in range(i + 1, n):
                ox = (ws[i] + ws[j]) / 2 + 4 - abs(q[i][0] - q[j][0]); oy = hh + 4 - abs(q[i][1] - q[j][1])
                if ox > 0 and oy > 0:
                    moved = True
                    if oy <= ox:
                        s = 1 if q[j][1] >= q[i][1] else -1; q[i][1] -= s * oy / 2; q[j][1] += s * oy / 2
                    else:
                        s = 1 if q[j][0] >= q[i][0] else -1; q[i][0] -= s * ox / 2; q[j][0] += s * ox / 2
        for i in range(n):
            q[i][0] += (pts[i][0] - q[i][0]) * 0.01; q[i][1] += (pts[i][1] - q[i][1]) * 0.01
            q[i][0] = min(max(q[i][0], ws[i] / 2 + 4), W - ws[i] / 2 - 4); q[i][1] = min(max(q[i][1], hh), H - hh)
        if not moved: break
    return [tuple(p) for p in q]

def cut(xy, pr):
    segs = list(zip(xy, xy[1:])); tot = sum(math.dist(a, b) for a, b in segs); h = tot * pr; out = [xy[0]]
    for a, b in segs:
        dd = math.dist(a, b)
        if h >= dd: out.append(b); h -= dd
        else:
            t = h / dd if dd else 0; out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)); break
    return out if len(out) > 1 else [xy[0], xy[0]]

def frame_map(img, title, sub, credit=True, legend=True):
    """사이트·네이버용: 위 제목 + 아래 범례·출처 띠."""
    w, h = img.size; top, bot = 120, 140
    can = Image.new('RGB', (w, h + top + bot), (10, 10, 11)); can.paste(img.convert('RGB'), (0, top)); d = ImageDraw.Draw(can)
    d.text((36, 34), title, font=F(40, 'X'), fill=INK)
    d.text((36, 86), sub, font=F(22, 'R'), fill=SOFT)
    y = h + top + 26
    if legend:
        d.line([(36, y + 14), (96, y + 14)], fill=BRASS, width=6); d.text((108, y + 14), '신규 사업', font=F(24), fill=INK, anchor='lm')
        dashed(d, [(260, y + 14), (320, y + 14)], GREY, 3); d.text((332, y + 14), '이월 사업(4차에서 넘어옴)', font=F(24), fill=INK, anchor='lm')
    d.text((36, y + 52), '사업 이름의 끝점을 이은 개략선(실제 노선 아님) · 공청회 안, 확정 전', font=F(20, 'R'), fill=SOFT)
    d.text((w - 36, y + 82), '브동산 제작 · 경계 통계청 · © Mapbox © OpenStreetMap', font=F(18, 'R'), fill=GREY, anchor='ra')
    return can

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    img, _ = draw('korea', 1000, 1300, lab_px=21, lw=5, crop=(125.9, 34.2, 129.7, 38.4), skip_label=('수도권',), box=(126.35, 36.9, 127.7, 38.2))
    frame_map(img, '5차 국가철도망 신규 노선(개략)', '2026.12.4 공청회 발표 목록 중 끝점이 이름에 나온 사업').save(out + '/map-korea.png')
    img, _ = draw('metro', 1000, 1000, lab_px=24, lw=7, crop=(126.38, 36.88, 127.62, 38.3), only=[l[0] for l in LINES if l[2] == '수도권'])
    frame_map(img, '수도권 신규 노선(개략)', 'GTX-E·F, 경기남부광역철도 등 경로 미공개 사업은 표에만').save(out + '/map-metro.png')
    print('ok')
