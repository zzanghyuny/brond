# -*- coding: utf-8 -*-
"""우리 도시 이야기 2~5편용 애니메이션(2026.12.31) — photo_fx가 끝에서 불러온다.
plan    : 위성사진 위에 땅을 칠하고(바다·모래·아스팔트), 필지를 하나씩 켜고, 길이를 잰다.
slope   : 비탈 골목의 단면 — 단층집이 반지하와 2·3층으로 자란다.
hanok   : 큰 집터 하나가 여섯으로 나뉘고 작은 한옥이 들어선다(위에서 본 그림).
seawall : 바다 → 방파제 → 벽 → 도로 → 건물 단면. 파도가 벽을 넘고, 바닷속 방파제가 파도를 낮춘다.
under   : 사진 아래 땅이 열리며 지하 방이 드러난다.
좌표는 바탕 그림의 px."""
import math, functools
import numpy as np, cv2, cairo
import dosi_gfx as g
from dosi_gfx import ease, eout, c01, fade, rgb, col, put_text, label, dot, polyline, BRASS, INK, SOFT, BG
from photo_fx import _surf, _rgb, _at, _side, _cover, _tex, _resample, FPS, WATER
RED = (0xE0, 0x6A, 0x50)

def _cams(cams, cues, t, W, H, BW, BH):
    cx, cy, w = cams[0][2:]
    for c in cams[1:]: e = ease((t - _at(cues, c[0])) / c[1]); cx, cy, w = cx + (c[2] - cx) * e, cy + (c[3] - cy) * e, w + (c[4] - w) * e
    w *= 1 - .0045 * t; w = min(w, BW, BH * W / H); k = W / w; hh = H / k; cx = min(max(cx, w / 2), BW - w / 2); cy = min(max(cy, hh / 2), BH - hh / 2)
    return k, np.float32([[k, 0, W / 2 - cx * k], [0, k, H / 2 - cy * k]])
@functools.lru_cache(maxsize=10)
def _ptex(kind, W, H):
    if kind == 'sea':
        a = _tex(W, H, (0x08, 0x2E, 0x3E), 7, 7, 11).astype(np.float32); r = np.random.RandomState(4); n = cv2.GaussianBlur(r.randint(0, 255, (H, W), np.uint8), (0, 0), sigmaX=9, sigmaY=1.6); n = cv2.normalize(n, None, -1, 1, cv2.NORM_MINMAX, cv2.CV_32F); return np.clip(a + n[..., None] * 9, 0, 255).astype(np.uint8)
    if kind == 'sand': return _tex(W, H, (0xC2, 0xA4, 0x72), 20, 2.2, 5, 4000)
    if kind == 'asphalt': return _tex(W, H, (0x50, 0x50, 0x53), 10, 1.6, 6, 2500)
    if kind == 'grass': return _tex(W, H, (0x46, 0x66, 0x36), 22, 3.0, 7, 2500)
    return np.full((H, W, 3), 0, np.uint8)
def _pmask(pts, W, H):
    z = np.zeros((H, W), np.uint8); cv2.fillPoly(z, [np.round(np.asarray(pts) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(z, (0, 0), 1.6)
def anim_plan(W, H, D, cues, o, geo, short=False):
    """base, cam/cam_v[(at,dur,cx,cy,w)], items: poly(pts,tex|color,alpha,at,until,dir,line), grid(q,n,m,at,dur,share,color,order), line(pts), label(t,xy), dim(a,b,t), dash(pts: 활주로 점선)"""
    s = W / 1080 if short else H / 803; img = cv2.imread(o['base']); BH, BW = img.shape[:2]; img = np.clip(img * o.get('light', .92), 0, 255).astype(np.uint8)
    key = 'v' if short else 'h'; it = [i for i in o['items'] if i.get('only', key) == key]; cams = o.get('cam_v') if short and 'cam_v' in o else o['cam']
    for i in it:
        if i['k'] == 'poly':
            i['_m'] = _pmask(i['pts'], BW, BH); p = np.asarray(i['pts'], float); d = np.array(i.get('dir', (1, 0)), float); d /= np.hypot(*d); pr = p @ d; i['_r'] = (d, pr.min(), pr.max())
        if i['k'] == 'grid':
            n, m = i['n'], i['m']; r = np.random.RandomState(i.get('seed', 3)); c = [(a, b) for b in range(m) for a in range(n)]
            if i.get('order') == 'rnd': k_ = {q: v for q, v in zip(c, r.permutation(len(c)) / len(c))}
            else:
                f = i.get('focus', (n / 2, m / 2)); dd = np.array([math.hypot(a - f[0], (b - f[1])) for a, b in c]); k_ = {q: v for q, v in zip(c, dd / dd.max())}
            i['_o'] = k_; sh = i.get('share'); i['_s'] = set(q for q, v in zip(c, r.permutation(len(c)) / len(c)) if sh and v < sh)
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; k, M = _cams(cams, cues, t, W, H, BW, BH); fr = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA)
        if o.get('dim'): fr = (fr * (1 - o['dim'] * fade(t, _at(cues, o.get('dim_at', 0)), .8))).astype(np.uint8)
        P = lambda p: (p[0] * k + M[0, 2], p[1] * k + M[1, 2])
        for i in it:
            if i['k'] != 'poly': continue
            e = ease((t - _at(cues, i.get('at', 0))) / i.get('dur', 1.4)); q = ease((t - _at(cues, i.get('until'))) / i.get('udur', 1.6))
            if e <= 0 or q >= 1: continue
            m = cv2.warpAffine(i['_m'], M, (W, H)).astype(np.float32) / 255
            d, a, b = i['_r']; yy, xx = np.mgrid[0:H:4, 0:W:4]; pr = ((xx - M[0, 2]) / k * d[0] + (yy - M[1, 2]) / k * d[1] - a) / (b - a); pr = cv2.resize(pr.astype(np.float32), (W, H))
            if e < 1: m = m * np.clip((e * 1.08 - pr) * 26, 0, 1)
            if q > 0: m = m * np.clip((pr - q * 1.08 + .04) * 26, 0, 1)
            m *= i.get('alpha', .94)
            tx = np.full((H, W, 3), col(i['color'])[::-1], np.uint8) if 'color' in i else cv2.warpAffine(_ptex(i['tex'], BW, BH), M, (W, H), borderMode=cv2.BORDER_REFLECT)
            if i.get('tex') == 'sea': tx = np.clip(tx.astype(np.float32) * (1 + .05 * math.sin(t * 1.7)), 0, 255)
            fr = (fr + (tx.astype(np.float32) - fr) * m[..., None]).astype(np.uint8)
        sf, cr, buf = _surf(fr)
        for i in it:
            t0 = _at(cues, i.get('at', 0)); a = fade(t, t0, .4) * (1 - fade(t, _at(cues, i.get('until')), .5))
            if a <= 0: continue
            if i['k'] == 'poly' and i.get('line'):
                for z, p in enumerate(i['pts']): (cr.move_to if z == 0 else cr.line_to)(*P(p))
                cr.close_path(); cr.set_source_rgba(*rgb((0x14, 0x10, 0x08), .7 * a)); cr.set_line_width(9 * s); cr.stroke_preserve(); cr.set_source_rgba(*rgb(col(i['line']), a)); cr.set_line_width(4.5 * s); cr.stroke()
            elif i['k'] == 'grid':
                q0, q1, q2, q3 = [np.array(v, float) for v in i['q']]; n, m = i['n'], i['m']; e = c01((t - t0) / i.get('dur', 2.4)); c = col(i.get('color', 'brass'))
                f = lambda u, v: P((q0 * (1 - u) + q1 * u) * (1 - v) + (q3 * (1 - u) + q2 * u) * v); gp = i.get('gap', .10); ks = ease((t - _at(cues, i.get('share_at'))) / 1.6) if 'share_at' in i else 0
                for (x, y), r in i['_o'].items():
                    z = eout(c01((e * 1.25 - r) * 5))
                    if z <= 0: continue
                    if i.get('skip') and (x, y) in i['skip']: continue
                    w = gp + (1 - z) * .3; pg = [f((x + u) / n, (y + v) / m) for u, v in ((w, w), (1 - w, w), (1 - w, 1 - w), (w, 1 - w))]
                    if max(p[0] for p in pg) < 0 or min(p[0] for p in pg) > W or max(p[1] for p in pg) < 0 or min(p[1] for p in pg) > H: continue
                    hot = (x, y) in i['_s']; cc = c if not (hot and ks > c01(r)) else RED; fl = i.get('fill', .30) + (.30 if hot and ks > c01(r) else 0) + .5 * max(0, 1 - abs(e * 1.25 - r - .1) * 8)
                    if i['_s'] and ks > 0 and not hot: fl *= 1 - .8 * ks
                    for j, p in enumerate(pg): (cr.move_to if j == 0 else cr.line_to)(*p)
                    cr.close_path(); cr.set_source_rgba(*rgb(cc, min(.85, fl) * a * z)); cr.fill_preserve(); cr.set_source_rgba(*rgb(cc, a * z)); cr.set_line_width(i.get('lw', 2.6) * s); cr.stroke()
            elif i['k'] == 'line':
                pts = _resample([P(q) for q in i['pts']], 5); n = max(2, int(len(pts) * ease((t - t0) / i.get('dur', 1.6)))); c = col(i.get('color', 'brass'))
                for w, al in ((20, .16), (11, .3), (i.get('w', 5), 1.0)): polyline(cr, pts[:n], c, a * al, w * s)
                if i.get('arrow') and n > 6:
                    q1, q0 = pts[n - 1], pts[max(0, n - 7)]; th = math.atan2(q1[1] - q0[1], q1[0] - q0[0]); R = 30 * s
                    cr.move_to(q1[0] + R * math.cos(th), q1[1] + R * math.sin(th)); [cr.line_to(q1[0] + R * .8 * math.cos(th + d), q1[1] + R * .8 * math.sin(th + d)) for d in (2.3, -2.3)]; cr.close_path(); cr.set_source_rgba(*rgb(c, a)); cr.fill()
                elif n < len(pts): dot(cr, *pts[n - 1], 9 * s, 'ink', a)
            elif i['k'] == 'dash':
                p, q = P(i['pts'][0]), P(i['pts'][1]); e = ease((t - t0) / i.get('dur', 1.4)); L = math.hypot(q[0] - p[0], q[1] - p[1]); st = i.get('step', 70) * k; n = int(L / st)
                for z in range(n):
                    if z / n > e: break
                    u0, u1 = z / n, (z + .5) / n; polyline(cr, [(p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u) for u in (u0, u1)], i.get('color', (0xF2, 0xF0, 0xE8)), a, i.get('w', 8) * k)
            elif i['k'] == 'dim':
                p, q = np.array(P(i['a'])), np.array(P(i['b'])); e = ease((t - t0) / i.get('dur', 1.2)); r = p + (q - p) * e; d = (q - p) / max(1, np.hypot(*(q - p))); nn = np.array([-d[1], d[0]]) * 16 * s
                polyline(cr, [p, r], (0x14, 0x10, 0x08), .7 * a, 10 * s); polyline(cr, [p, r], BRASS, a, 5 * s)
                for z in (p, r): polyline(cr, [z - nn, z + nn], BRASS, a, 5 * s)
                mp = (p + q) / 2; lo = i.get('off', (0, -46)); label(cr, i['t'], mp[0] + lo[0] * s, mp[1] + lo[1] * s, i.get('size', 44) * s, BRASS, a * fade(t, t0 + .5, .4), 'mm', font='xb', box_alpha=.86)
            elif i['k'] == 'label':
                x, y = P(i['xy_v'] if short and 'xy_v' in i else i['xy']); label(cr, i['t'], x, y, i.get('size', 36) * s, col(i.get('color', 'ink')), a, 'mm', font='b', box_alpha=.86)
            elif i['k'] == 'dot':
                x, y = P(i['xy']); r = (t * .9) % 1; cr.arc(x, y, (10 + 34 * r) * s, 0, 7); cr.set_source_rgba(*rgb(BRASS, a * (1 - r))); cr.set_line_width(4 * s); cr.stroke(); dot(cr, x, y, 9 * s, 'brass', a)
            elif i['k'] == 'sq':   # 마당처럼 작은 네모를 켠다
                x, y = P(i['xy']); r = i.get('r', 22) * k; e = eout((t - t0) / .4); th = math.radians(i.get('ang', -12)); pg = [(x + r * e * (u * math.cos(th) - v * math.sin(th)), y + r * e * (u * math.sin(th) + v * math.cos(th))) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
                for j, q in enumerate(pg): (cr.move_to if j == 0 else cr.line_to)(*q)
                cr.close_path(); cr.set_source_rgba(*rgb(BRASS, .55 * a)); cr.fill_preserve(); cr.set_source_rgba(*rgb((0xF6, 0xD9, 0x8C), a)); cr.set_line_width(3.4 * s); cr.stroke()
            elif i['k'] == 'count':
                x, y = i['pos'][0] * W, i['pos'][1] * H; v = i['a'] + (i['b'] - i['a']) * eout((t - t0) / i.get('dur', 1.6)); an = i.get('anchor', 'l'); sz = i.get('size', 104) * s; tx = i['f'].format(v)
                w = max(g.text_w(tx, 'xb', sz), g.text_w(i.get('t', ''), 'b', 34 * s)); bx = x - (w / 2 if an == 'm' else 0) - 30 * s; g.rrect(cr, bx, y - sz * .76, w + 60 * s, sz * 1.36 + 60 * s, 16 * s); cr.set_source_rgba(*rgb(BG, .74 * a)); cr.fill()
                put_text(cr, i.get('t', ''), x, y - sz * .45, 'b', 34 * s, INK, a, an + 'm'); put_text(cr, tx, x, y + sz * .40, 'xb', sz, BRASS, a, an + 'm')
        _side(cr, o, t, cues, W, H, s, short); sf.flush(); yield _rgb(buf)

# ------------------------------------------------------------------ 비탈 골목 단면
@functools.lru_cache(maxsize=4)
def _brick(w, h, base, seed):
    im = _tex(w, h, base, 9, 2, seed); m = tuple(int(c * .72) for c in base[::-1]); 
    for y in range(0, h, 13):
        cv2.line(im, (0, y), (w, y), m, 1)
        for x in range((y // 13 % 2) * 14, w, 28): cv2.line(im, (x, y), (x, y + 13), m, 1)
    return im
def _blit(cr, im, x, y, w, h, a=1.0):
    b = np.empty(im.shape[:2] + (4,), np.uint8); b[..., :3] = im; b[..., 3] = 255; sf = cairo.ImageSurface.create_for_data(memoryview(b), cairo.FORMAT_RGB24, b.shape[1], b.shape[0], b.shape[1] * 4)
    cr.save(); cr.rectangle(x, y, w, h); cr.clip(); cr.set_source_surface(sf, x, y); cr.paint_with_alpha(a); cr.restore()
def anim_slope(W, H, D, cues, o, geo, short=False):
    """steps: house(단층), base(반지하), up(2·3층), limit(옆으로는 못 늘린다). photo: 하늘에 깔 사진"""
    s = W / 1080 if short else H / 803; ST = o.get('steps', {}); n = 4 if short else 6; soil = _tex(W, H, (0x5E, 0x49, 0x36), 16, 4, 3, 1500); bg = cv2.imread(o['photo'])
    bg = cv2.GaussianBlur(cv2.warpAffine(bg, _cover(bg, W, H, .5, .1, 1.05), (W, H)), (0, 0), 5); bg = (bg * .42).astype(np.uint8)
    y0, dy = (H * .66, H * .035) if short else (H * .80, H * .052); bw = W / (n + .4); X0 = W * .02; gy = [y0 - j * dy for j in range(n)]; fh = (62 if short else 78) * s; hw = bw * .80
    rnd = np.random.RandomState(5); C = [(0x9A, 0x4E, 0x3C), (0xA8, 0x5C, 0x44), (0x8E, 0x4A, 0x3A), (0xB2, 0x9A, 0x82), (0xA2, 0x54, 0x40), (0x96, 0x50, 0x3E)]; BR = [_brick(int(hw) + 2, int(fh * 4) + 4, c, j) for j, c in enumerate(C)]
    prof = np.zeros(W)
    for j in range(n): prof[int(X0 + j * bw):int(X0 + (j + 1) * bw) + 1] = gy[j]
    prof[:int(X0) + 1] = gy[0]; prof[int(X0 + n * bw):] = gy[-1]; Y = np.arange(H)[:, None]; gm = (Y >= prof)[..., None]
    m = lambda key, t, d=.8: ease((t - _at(cues, ST.get(key))) / d) if key in ST else 0.0
    base = np.where(gm, soil, bg)
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; sf, cr, buf = _surf(base.copy()); 
        for j in range(n):
            x, y = X0 + j * bw + (bw - hw) / 2, gy[j]; d = j * .10; kh = eout(c01((t - _at(cues, ST.get('house', 0)) - d) / .6)); kb = eout(c01((t - _at(cues, ST.get('base')) - d) / .7)) if 'base' in ST else 0
            fl = 1 + 2 * c01((t - _at(cues, ST.get('up')) - d * 1.6) / 1.5) if 'up' in ST else 1; 
            if kh <= 0: continue
            hh = fh * fl * kh; top = y - hh
            if kb > 0:
                bh = fh * .82 * kb; cr.rectangle(x, y, hw, bh); cr.set_source_rgba(*rgb((0x2C, 0x28, 0x26))); cr.fill_preserve(); cr.set_source_rgba(*rgb((0xB8, 0xAE, 0xA0))); cr.set_line_width(5 * s); cr.stroke()
                for q in range(2): cr.rectangle(x + hw * (.16 + .42 * q), y + 7 * s, hw * .26, fh * .20 * kb); cr.set_source_rgba(*rgb((0xFF, 0xD9, 0x8A), .9 * kb)); cr.fill()
            _blit(cr, BR[j], x, top, hw, hh)
            for f in range(int(math.ceil(fl - .02))):
                yy = y - fh * (f + 1) + fh * .28
                if yy < top + 4 * s: continue
                for q in range(2):
                    if f == 0 and q == 1: cr.rectangle(x + hw * .62, y - fh * .66, hw * .20, fh * .66); cr.set_source_rgba(*rgb((0x3A, 0x2E, 0x28))); cr.fill(); continue
                    cr.rectangle(x + hw * (.16 + .42 * q), yy, hw * .26, fh * .40); cr.set_source_rgba(*rgb((0xFF, 0xE3, 0xA6), .92)); cr.fill_preserve(); cr.set_source_rgba(*rgb((0x4A, 0x40, 0x38))); cr.set_line_width(3 * s); cr.stroke()
                if f: polyline(cr, [(x, y - fh * f), (x + hw, y - fh * f)], (0xD8, 0xCE, 0xBE), 1, 4 * s)
            cr.rectangle(x - 5 * s, top - 9 * s, hw + 10 * s, 10 * s); cr.set_source_rgba(*rgb((0x5E, 0x8A, 0x66) if j % 3 else (0x4C, 0x6E, 0x9C))); cr.fill()
        kl = m('limit', t)
        if kl > 0:
            for j in range(n + 1):
                x = X0 + j * bw; y = gy[min(j, n - 1)]; polyline(cr, [(x, y - fh * 3.4 * kl), (x, y + fh * 1.0)], BRASS, kl, 4 * s, [13 * s, 9 * s])
        j = 1 if short else 2; x = X0 + j * bw; y = gy[j]
        if 'width' in o:
            a = fade(t, _at(cues, o['width']), .4) * (1 - fade(t, _at(cues, o.get('width_until')), .4)); yy = y + fh * (1.25 if 'base' in ST else .5); p, q = (x, yy), (x + bw, yy)
            polyline(cr, [p, q], BRASS, a, 5 * s); [polyline(cr, [(z[0], z[1] - 13 * s), (z[0], z[1] + 13 * s)], BRASS, a, 5 * s) for z in (p, q)]; label(cr, o.get('width_t', '스무 평'), x + bw / 2, yy + 40 * s, 36 * s, BRASS, a, 'mm', font='xb')
        for L in o.get('labels', []):
            a = fade(t, _at(cues, L['at']), .4) * (1 - fade(t, _at(cues, L.get('until')), .4)); jj = min(L.get('j', 2), n - 1); label(cr, L['t'], X0 + (jj + .5) * bw, gy[jj] + L['dy'] * fh, L.get('size', 34) * s, col(L.get('color', 'ink')), a, 'mm', font='b', box_alpha=.86)
        _side(cr, o, t, cues, W, H, s, short); sf.flush(); yield _rgb(buf)

# ------------------------------------------------------------------ 큰 집터 → 여섯 채
def _roof(cr, x, y, w, h, s, a=1.0, base=(0x4A, 0x4C, 0x50), vert=None):
    """위에서 본 기와지붕 한 동"""
    vert = (h > w) if vert is None else vert; cr.save(); cr.rectangle(x, y, w, h); cr.clip()
    for q in (0, 1):
        c = tuple(int(v * (1.16 if q == 0 else .80)) for v in base); cr.set_source_rgba(*rgb(c, a))
        if vert: cr.rectangle(x + q * w / 2, y, w / 2, h)
        else: cr.rectangle(x, y + q * h / 2, w, h / 2)
        cr.fill()
    cr.set_source_rgba(*rgb((0x26, 0x27, 0x2A), .55 * a)); cr.set_line_width(1.6 * s); st = 9 * s
    L = h if vert else w
    for z in range(int(L / st) + 1):
        if vert: cr.move_to(x, y + z * st); cr.line_to(x + w, y + z * st)
        else: cr.move_to(x + z * st, y); cr.line_to(x + z * st, y + h)
    cr.stroke(); cr.set_source_rgba(*rgb((0xD8, 0xD2, 0xC6), a)); cr.set_line_width(5 * s)
    if vert: cr.move_to(x + w / 2, y); cr.line_to(x + w / 2, y + h)
    else: cr.move_to(x, y + h / 2); cr.line_to(x + w, y + h / 2)
    cr.stroke(); cr.restore(); cr.rectangle(x, y, w, h); cr.set_source_rgba(*rgb((0x1C, 0x1C, 0x1E), a)); cr.set_line_width(2.5 * s); cr.stroke()
def _small(cr, x, y, w, h, s, a, flip):
    """ㄷ자 안채 + 대문채 = 마당을 품은 작은 한옥"""
    p = w * .07; x += p; y += p; w -= 2 * p; h -= 2 * p; b = min(w, h) * .30; cr.rectangle(x, y, w, h); cr.set_source_rgba(*rgb((0xC9, 0xB4, 0x8C), a)); cr.fill()
    yb = y if not flip else y + h - b; yg = y + h - b * .62 if not flip else y
    _roof(cr, x, y, b, h, s, a); _roof(cr, x + w - b, y, b, h, s, a); _roof(cr, x, yg, w, b * .62, s, a); _roof(cr, x, yb, w, b, s, a)
def anim_hanok(W, H, D, cues, o, geo, short=False):
    """steps: big(큰 집), cut(여섯으로 나누기), small(작은 한옥), street(온 동네로 넓어진다)"""
    s = W / 1080 if short else H / 803; ST = o.get('steps', {}); ground = _tex(W, H, (0x8C, 0x7C, 0x64), 12, 6, 8, 1500); ground = (ground * .55).astype(np.uint8)
    m = lambda key, t, d=.8: ease((t - _at(cues, ST.get(key))) / d) if key in ST else 0.0
    cx, cy = W / 2, H * (.47 if short else .50); LW, LH = (W * .84, W * .84 * 1.18) if short else (H * .98, H * .66); nc, nr = (2, 3) if short else (3, 2); al = H * .035 if not short else W * .05
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; sf, cr, buf = _surf(ground.copy()); kb, kc, ks, kt = m('big', t, .9), m('cut', t, 1.6), m('small', t, 1.8), m('street', t, 2.4); z = 1.04 + .006 * t; z = z * (1 - kt) + kt * (.40 if not short else .42)
        cr.save(); cr.translate(cx, cy); cr.scale(z, z); cr.translate(-cx, -cy); L, T = cx - LW / 2, cy - LH / 2; cw, ch = LW / nc, LH / nr
        rng = [(0, 0)] if kt <= 0 else [(a, b) for a in range(-2, 3) for b in range(-2, 3)]
        for (a, b) in rng:
            al_ = 1.0 if (a, b) == (0, 0) else c01(kt * 1.8 - .25 * (abs(a) + abs(b)))
            if al_ <= 0: continue
            ox, oy = a * (LW + al), b * (LH + al)
            cr.rectangle(L + ox, T + oy, LW, LH); cr.set_source_rgba(*rgb((0xA8, 0x94, 0x72), al_ * max(kb, ks, .001 if kt <= 0 else 1))); cr.fill()
            if (a, b) == (0, 0) and ks < 1:   # 큰 집: 사랑채·안채·행랑채와 넓은 마당
                q = kb * (1 - c01(ks * 1.6)); 
                if q > 0:
                    for (u, v, w_, h_) in ((.05, .07, .52, .15), (.05, .07, .11, .52), (.46, .07, .11, .42), (.66, .42, .28, .15), (.66, .42, .09, .40), (.05, .82, .90, .10), (.70, .10, .22, .14)): _roof(cr, L + LW * u, T + LH * v, LW * w_, LH * h_, s, q)
                    for (u, v, r) in ((.62, .25, 20), (.88, .70, 26), (.30, .70, 18), (.58, .70, 15)): dot(cr, L + LW * u, T + LH * v, r * s, (0x4E, 0x6E, 0x42), q)
            for i in range(nc):
                for j in range(nr):
                    e = eout(c01((ks * 1.7 - .13 * (j * nc + i)) * 1.6)) if (a, b) == (0, 0) else al_
                    if e > 0: gx, gy_ = L + ox + (i + .5) * cw, T + oy + (j + .5) * ch; w_, h_ = cw * (.6 + .4 * e), ch * (.6 + .4 * e); _small(cr, gx - w_ / 2, gy_ - h_ / 2, w_, h_, s, e, j % 2 == 1)
            cr.rectangle(L + ox, T + oy, LW, LH); cr.set_source_rgba(*rgb((0xE8, 0xE0, 0xD0), al_ * max(kb, ks))); cr.set_line_width(6 * s); cr.stroke()
        if kc > 0:
            a = 1 - .6 * kt; ln = [((L + cw * i, T), (L + cw * i, T + LH)) for i in range(1, nc)] + [((L, T + ch * j), (L + LW, T + ch * j)) for j in range(1, nr)]
            for q, (p0, p1) in enumerate(ln): e = ease(kc * 1.6 - q * .3); polyline(cr, [p0, (p0[0] + (p1[0] - p0[0]) * e, p0[1] + (p1[1] - p0[1]) * e)], BRASS, a, 9 * s)
        cr.restore()
        for Lb in o.get('labels', []):
            if Lb.get('only') and Lb['only'] != ('v' if short else 'h'): continue
            a = fade(t, _at(cues, Lb['at']), .4) * (1 - fade(t, _at(cues, Lb.get('until')), .4)); u, v = Lb.get('uv_v', Lb['uv']) if short else Lb['uv']; label(cr, Lb['t'], W * u, H * v, Lb.get('size', 40) * s, col(Lb.get('color', 'ink')), a, 'mm', font='b', box_alpha=.88)
        _side(cr, o, t, cues, W, H, s, short); sf.flush(); yield _rgb(buf)

# ------------------------------------------------------------------ 바다 벽 단면
def anim_seawall(W, H, D, cues, o, geo, short=False):
    """steps: storm(파도), wall(지금 벽), need(필요한 높이), bw(바닷속 방파제), calm(파도가 낮아짐). photo: 하늘"""
    s = W / 1080 if short else H / 803; ST = o.get('steps', {}); m = lambda key, t, d=.8: ease((t - _at(cues, ST.get(key))) / d) if key in ST else 0.0
    bg = cv2.imread(o['photo']); bg = cv2.GaussianBlur(cv2.warpAffine(bg, _cover(bg, W, H, .5, o.get('cy', .1), 1.1), (W, H)), (0, 0), 7); bg = (bg * .62).astype(np.uint8); rk = _tex(W, H, (0x5A, 0x55, 0x50), 14, 6, 3, 900)
    X = np.arange(W, dtype=np.float32); yS = H * (.58 if short else .64); xW = W * (.60 if short else .655); G = yS - 74 * s; bed = np.minimum(H * (.72 if short else .90) - np.clip((X - W * .28) / (xW - W * .28), 0, 1) ** 2 * 60 * s, H); xB = W * (.20 if short else .27)
    wx0, ww = xW - 4 * s, 26 * s; drops = np.random.RandomState(3).rand(190, 5)
    land = ((np.arange(H)[:, None] >= np.where(X >= xW, G, bed)))[..., None]; base = np.where(land, rk, bg); sea_c = np.float32((0x14, 0x4C, 0x6C)[::-1]); Yg = np.arange(H, dtype=np.float32)[:, None]
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; st, kw, kn, kb, kc = m('storm', t, 1.4), m('wall', t, .9), m('need', t, .9), m('bw', t, 1.6), m('calm', t, 1.8)
        amp = (12 + 62 * st) * s; per = 330 * s; ph = t * (1.5 + .3 * st); damp = 1 - (.62 * kc) * np.clip((X - xB) / (60 * s), 0, 1); u = X / per * 2 * math.pi - ph * 2.2
        w = np.sin(u) + .32 * np.sin(2 * u + .6) + .12 * np.sin(X / (47 * s) - t * 3); y = yS - amp * damp * w - np.clip((X - xW + 240 * s) / (240 * s), 0, 1) * 34 * s * st * (1 - .8 * kc)
        fr = base.copy(); sm = (Yg >= y) & (X < xW) & (Yg < bed); d = np.clip((Yg - y) / (H * .32), 0, 1)[..., None]; sc = sea_c * (1.35 - .8 * d); fr = np.where(sm[..., None], fr * .22 + sc * .78, fr).astype(np.uint8)
        crest = np.clip(w - .72, 0, 1); 
        sf, cr, buf = _surf(fr)
        polyline(cr, [(x, y[int(x)]) for x in range(0, int(xW), 5)], (0xE8, 0xF4, 0xF8), .85, 4 * s)
        # 바닷속 방파제(테트라포드 더미)
        if kb > 0:
            top = yS - 40 * s; b0 = bed[int(xB)]; r = np.random.RandomState(6); hw0 = 150 * s
            for q in range(90):
                v = r.rand(); hy = b0 - (b0 - top) * v; hw = hw0 * (1 - .72 * v); x = xB + (r.rand() * 2 - 1) * hw
                if v > kb * 1.05: continue
                R = 17 * s; ang = r.rand() * 6
                for z in range(3): polyline(cr, [(x, hy), (x + R * math.cos(ang + z * 2.09), hy + R * math.sin(ang + z * 2.09))], (0x9C, 0x99, 0x92) if q % 3 else (0xC2, 0xBE, 0xB6), 1, 12 * s)
        # 도로와 건물
        cr.rectangle(xW, G, W - xW, 14 * s); cr.set_source_rgba(*rgb((0x3C, 0x3C, 0x40))); cr.fill()
        tw = W * (.20 if short else .15); tx = W - tw - 30 * s; cr.rectangle(tx, -10, tw, G + 10); cr.set_source_rgba(*rgb((0x26, 0x3A, 0x4C))); cr.fill()
        for r_ in range(int(G / (30 * s)) + 1):
            for c_ in range(5): cr.rectangle(tx + tw * (.08 + .18 * c_), G - 34 * s - r_ * 30 * s, tw * .12, 17 * s); cr.set_source_rgba(*rgb((0xFF, 0xE2, 0xA0), .85 if (r_ * 7 + c_ * 3) % 5 < 2 else .22)); cr.fill()
        px = 40 * s   # 1m = px (개략)
        wh = 1.2 * px * (kw if 'wall' in ST else 1); cr.rectangle(wx0, G - wh, ww, wh + 60 * s); cr.set_source_rgba(*rgb((0xD6, 0xCF, 0xC2))); cr.fill()
        if kn > 0:
            hN = 3.4 * px * kn; cr.rectangle(wx0, G - hN, ww, hN - 1.2 * px if hN > 1.2 * px else 0); cr.set_dash([10 * s, 7 * s]); cr.set_source_rgba(*rgb(BRASS)); cr.set_line_width(4 * s); cr.stroke(); cr.set_dash([])
        # 넘치는 물
        ov = st * (1 - .92 * kc) * max(0, float(w[int(xW) - 8]) - .1)
        for a_, b_, c_, d_, e_ in drops:
            q = (t * (.55 + .4 * a_) + b_) % 1; k_ = st * (1 - .95 * kc) * (0.35 + .65 * c01(ov)); 
            if c_ > .25 + .75 * k_: continue
            x = xW - 20 * s + q * (150 + 260 * d_) * s; yy = G - 40 * s - (190 + 170 * e_) * s * 4 * q * (1 - q) * (.5 + .5 * k_) + 40 * s * q
            if yy < G: cr.arc(x, yy, (2 + 8 * a_) * s, 0, 7); cr.set_source_rgba(*rgb((0xEE, 0xF6, 0xFA), (.35 + .5 * b_) * k_)); cr.fill()
        if st > 0 and kc < 1: cr.rectangle(xW + ww, G - 8 * s * st * (1 - kc), (tx - xW - ww), 8 * s * st * (1 - kc)); cr.set_source_rgba(*rgb((0x8C, 0xC4, 0xDC), .8)); cr.fill()
        if kw > 0: label(cr, o.get('t_wall', '벽 1.2m'), wx0 - 12 * s, G - 1.2 * px / 2 - (8 if kn <= 0 else -8) * s, 34 * s, INK, kw, 'rm', font='b', box_alpha=.86)
        if kn > 0: label(cr, o.get('t_need', '적정 높이 3.4m'), wx0 - 12 * s, G - 3.4 * px, 36 * s, BRASS, kn, 'rm', font='xb', box_alpha=.86)
        if kb > 0:
            label(cr, o.get('t_bw', '바다 위 3m만 나오는 방파제'), xB, yS - 40 * s - 62 * s, 32 * s, BRASS, kb, 'mm', font='b', box_alpha=.86)
            yy = H * (.74 if short else .945); p, q = (xB, yy), (xW, yy); polyline(cr, [p, q], INK, kb, 4 * s); [polyline(cr, [(z[0], yy - 12 * s), (z[0], yy + 12 * s)], INK, kb, 4 * s) for z in (p, q)]; label(cr, '150m', (xB + xW) / 2, yy, 32 * s, INK, kb, 'mm', font='xb', box_alpha=.95)
        _side(cr, o, t, cues, W, H, s, short); sf.flush(); yield _rgb(buf)

# ------------------------------------------------------------------ 사진 아래 지하 방
def anim_under(W, H, D, cues, o, geo, short=False):
    """photo 아래 땅이 열리고(open) 지하 방(room)이 불을 켠다. depth 글자, labels"""
    s = W / 1080 if short else H / 803; ph = cv2.imread(o['photo']); G0 = int(H * (.46 if short else .52)); soil = _tex(W, H, (0x6A, 0x54, 0x3E), 16, 4, 3, 1500); asp = _tex(W, H, (0x46, 0x46, 0x4A), 9, 2, 5, 700); m = lambda key, t, d=.8: ease((t - _at(cues, o.get(key))) / d) if key in o else 0.0
    sec = soil.copy(); sec[G0:G0 + int(22 * s)] = asp[G0:G0 + int(22 * s)]
    rx, ry, rw, rh = W * o.get('rx', .30), G0 + (120 if not short else 170) * s, W * (.42 if not short else .70), (150 if not short else 190) * s
    if short: rx = W * .15
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; op = ease((t - _at(cues, o.get('open', 0))) / 1.2); kr = m('room', t, 1.0); z = 1.04 + .008 * t; edge = int(H - (H - G0) * op); fr = cv2.warpAffine(ph, _cover(ph, W, H, o.get('cx', .5), o.get('cy', .5), z), (W, H))
        if op > 0: top = cv2.warpAffine(ph, _cover(ph, W, G0, o.get('cx', .5), o.get('cy2', .6), z), (W, G0)); fr = cv2.addWeighted(fr, 1 - op, cv2.copyMakeBorder(top, 0, H - G0, 0, 0, cv2.BORDER_REPLICATE), op, 0); fr[edge:] = sec[G0:G0 + H - edge]
        sf, cr, buf = _surf(fr)
        if op > 0: cr.set_source_rgba(*rgb(BRASS)); cr.rectangle(0, edge - 2.5 * s, W, 5 * s); cr.fill()
        if op >= .98 and kr > 0:
            cr.rectangle(rx, ry, rw, rh); cr.set_source_rgba(*rgb((0x1A, 0x18, 0x16), kr)); cr.fill_preserve(); cr.set_source_rgba(*rgb((0xB4, 0xAE, 0xA4), kr)); cr.set_line_width(13 * s); cr.stroke()
            for q in range(4):
                lx = rx + rw * (.14 + .24 * q); f = c01(kr * 3 - q * .5); gr = cairo.RadialGradient(lx, ry + 8 * s, 2, lx, ry + 8 * s, rh * 1.05); gr.add_color_stop_rgba(0, 1, .85, .5, .62 * f); gr.add_color_stop_rgba(1, 1, .8, .4, 0); cr.save(); cr.rectangle(rx + 7 * s, ry + 7 * s, rw - 14 * s, rh - 14 * s); cr.clip(); cr.set_source(gr); cr.paint(); cr.restore(); dot(cr, lx, ry + 12 * s, 6 * s, (0xFF, 0xEE, 0xC0), f)
            sx = rx + rw * .80   # 계단
            cr.move_to(rx + rw, ry + rh * .3)
            for q in range(8): x_ = rx + rw + q * 17 * s; y_ = ry + rh - q * (ry + rh - G0) / 8; cr.rectangle(x_, y_ - 10 * s, 19 * s, 10 * s)
            cr.set_source_rgba(*rgb((0xB4, 0xAE, 0xA4), kr)); cr.fill()
            for q in range(3): bx = rx + rw * (.12 + .17 * q); cr.rectangle(bx, ry + rh - 40 * s, rw * .13, 26 * s); cr.rectangle(bx, ry + rh - 58 * s, rw * .13, 20 * s); cr.set_source_rgba(*rgb((0x9C, 0x7A, 0x4A), kr)); cr.fill()
            xx = rx - 46 * s; polyline(cr, [(xx, G0), (xx, G0 + (ry + rh / 2 - G0) * kr)], BRASS, kr, 5 * s); [polyline(cr, [(xx - 12 * s, y_), (xx + 12 * s, y_)], BRASS, kr, 5 * s) for y_ in (G0, G0 + (ry + rh / 2 - G0) * kr)]; label(cr, o.get('depth', '땅속 7~8m'), (xx - 16 * s) if not short else W * .5, (G0 + ry) / 2 + 14 * s if not short else ry - 60 * s, 34 * s, BRASS, kr, 'rm' if not short else 'mm', font='xb', box_alpha=.86)
        for L in o.get('labels', []):
            a = fade(t, _at(cues, L['at']), .4) * (1 - fade(t, _at(cues, L.get('until')), .4)); u, v = L.get('uv_v', L['uv']) if short else L['uv']; label(cr, L['t'], W * u, H * v, L.get('size', 34) * s, col(L.get('color', 'ink')), a, 'mm', font='b', box_alpha=.86)
        _side(cr, o, t, cues, W, H, s, short); sf.flush(); yield _rgb(buf)

g.ANIMS.update(plan=anim_plan, slope=anim_slope, hanok=anim_hanok, seawall=anim_seawall, under=anim_under)
