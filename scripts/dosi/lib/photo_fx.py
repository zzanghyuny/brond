# -*- coding: utf-8 -*-
"""시각자료 위 애니메이션(2026.12.28 Paul: 사진·지도 위에 애니메이션을 얹어 달라 — 잠실 편부터).
flowmap : 위성지도 위에 옛 지도를 겹치고 물길이 흐르고, 막히고, 메워진다.
cut     : 사진 아래 땅이 열리며 땅속 단면이 보인다(kind='lake' 새는 호수 / 'ash' 연탄재로 메운 강).
fx      : 사진·드론 영상 위 숫자 세기, 따라붙는 이름표, 빛나는 선, 원 강조, 물 높이 선.
years   : 같은 자리의 사진 여러 장을 황동 선이 밀며 바꾸고 연도가 굴러간다.
좌표는 모두 원본 그림 기준(0~1) 또는 지도 바탕(px)."""
import math, subprocess, functools
import numpy as np, cv2, cairo
import dosi_gfx as g
from dosi_gfx import ease, eout, c01, fade, cue, col, rgb, put_text, label, dot, polyline, BRASS, INK, SOFT, BG
FPS = 30; WATER = (0x5C, 0xA9, 0xD6)

def _surf(bgr):
    a = np.empty(bgr.shape[:2] + (4,), np.uint8); a[..., :3] = bgr; a[..., 3] = 255
    s = cairo.ImageSurface.create_for_data(memoryview(a), cairo.FORMAT_RGB24, a.shape[1], a.shape[0], a.shape[1] * 4)
    cr = cairo.Context(s); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND); return s, cr, a
def _rgb(a): return cv2.cvtColor(a, cv2.COLOR_BGRA2RGB).tobytes()
def _at(cues, v):
    if v is None: return 1e9
    return cue(cues, v[0]) + v[1] if isinstance(v, (tuple, list)) else cue(cues, v)
def _side(cr, o, t, cues, W, H, s, short):
    if not o.get('side'): return
    if short: g.side_text(cr, o['side'], t, cues, W / 2, H * 0.09, s * 0.86, True)
    else:
        gr = cairo.LinearGradient(W * 0.60, 0, W * 0.72, 0); gr.add_color_stop_rgba(0, .03, .03, .035, 0); gr.add_color_stop_rgba(1, .03, .03, .035, .84)
        cr.set_source(gr); cr.rectangle(W * 0.60, 0, W * 0.4, H); cr.fill(); g.side_text(cr, o['side'], t, cues, W * 0.725, H * 0.24, s * 0.9)
def _cover(im, W, H, cx=0.5, cy=0.5, z=1.0):
    h, w = im.shape[:2]; k = max(W / w, H / h) * z; ox = (w * k - W) * cx; oy = (h * k - H) * cy
    return np.float32([[k, 0, -ox], [0, k, -oy]])

# ------------------------------------------------------------------ 물길 지도
def _resample(p, step=3.0):
    p = np.asarray(p, float); 
    for _ in range(3):   # 모서리를 둥글게
        q = p[:-1] * .75 + p[1:] * .25; r = p[:-1] * .25 + p[1:] * .75; p = np.vstack([p[:1], np.stack([q, r], 1).reshape(-1, 2), p[-1:]])
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; s = np.arange(0, d[-1], step)
    return np.stack([np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])], 1)
@functools.lru_cache(maxsize=2)
def _flow_layers(key):
    import json; c = json.loads(key)
    sat = cv2.imread(c['sat']); H, W = sat.shape[:2]; sat = np.clip(sat * 0.80, 0, 255).astype(np.uint8)
    old = cv2.imread(c['old']); A = np.float32([[c['k'], 0, c['dx']], [0, c['k'], c['dy']]])
    ow = cv2.warpAffine(old, A, (W, H), flags=cv2.INTER_CUBIC); m = np.full(old.shape[:2], 255, np.uint8); m[:24] = 0; m[-24:] = 0; m[:, :24] = 0; m[:, -24:] = 0
    om = cv2.GaussianBlur(cv2.warpAffine(m, A, (W, H)), (0, 0), 22)
    def poly(ps):
        z = np.zeros((H, W), np.uint8)
        for p in ps: cv2.fillPoly(z, [np.round(np.asarray(p) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        return z
    f = lambda p: (np.asarray(p, float) * c['s'] + (c['dx'], c['dy']))
    south, north = poly([f(c['south'])]), poly([f(c['north'])])
    lake, han = poly(c['lake']), poly(c['han']); cs, cn = _resample(f(c['south_cl'])), _resample(f(c['north_cl']))
    q = 4; yy, xx = np.mgrid[0:H // q, 0:W // q]; sm = cs[::4]
    best = np.full(yy.shape, 1e9, np.float32); idx = np.zeros(yy.shape, np.float32)
    for i, (x, y) in enumerate(sm):
        d = (xx * q - x) ** 2 + (yy * q - y) ** 2; k = d < best; best[k] = d[k]; idx[k] = i / len(sm)
    arc = cv2.GaussianBlur(cv2.resize(idx, (W, H), interpolation=cv2.INTER_LINEAR), (0, 0), 6)
    rnd = np.random.RandomState(2); n = cv2.GaussianBlur(rnd.randint(0, 255, (H, W), np.uint8), (0, 0), 1.3); n = cv2.normalize(n, None, 0, 255, cv2.NORM_MINMAX)
    ash = np.stack([np.clip(70 + n * .42 + a, 0, 255) for a in (0, 6, 16)], -1).astype(np.uint8)
    return sat, ow, om, south, north, lake, han, cs, cn, arc, ash
def anim_flowmap(W, H, D, cues, o, geo, short=False):
    import json; sat, ow, om, south, north, lake, han, cs, cn, arc, ash = _flow_layers(json.dumps(o['map'])); s = W / 1080 if short else H / 803
    cams = o.get('cam_v' if short else 'cam'); ST = o.get('steps', {}); BH, BW = sat.shape[:2]
    rnd = np.random.RandomState(5); hw = {0: 34, 1: 24}
    parts = [(k, rnd.uniform(0, 1), rnd.uniform(-1, 1), rnd.uniform(.8, 1.3)) for k in (0, 1) for _ in range(110 if k == 0 else 70)]
    nr = [np.gradient(c, axis=0) for c in (cs, cn)]; nr = [np.stack([-v[:, 1], v[:, 0]], 1) / np.hypot(v[:, 0], v[:, 1])[:, None] for v in nr]
    dam = o['map'].get('dam', .30); di = int(dam * len(cs))
    def f(key, t, d=.8): return ease((t - _at(cues, ST.get(key))) / d) if key in ST else 0.0
    for fi in range(int(round(D * FPS))):
        t = fi / FPS
        cx, cy, w = cams[0][2:]
        for c in cams[1:]: e = ease((t - _at(cues, c[0])) / c[1]); cx, cy, w = cx + (c[2] - cx) * e, cy + (c[3] - cy) * e, w + (c[4] - w) * e
        w *= 1 - 0.0035 * t; k = W / w; cx = min(max(cx, w / 2), BW - w / 2); hh = H / k; cy = min(max(cy, hh / 2), BH - hh / 2)
        M = np.float32([[k, 0, W / 2 - cx * k], [0, k, H / 2 - cy * k]])
        wp = lambda im, fl=cv2.INTER_LINEAR: cv2.warpAffine(im, M, (W, H), flags=fl)
        fr = wp(sat, cv2.INTER_CUBIC); ko = f('old', t, 1.6) * (1 - f('now', t, 1.4)); kw = f('water', t); kd = f('dam', t, 1.0); kr = f('drain', t, o.get('drain_d', 2.4)); kf = f('fill', t, 3.0); kl = f('lake', t, .7); kh = f('han', t, .8); kn = f('north', t, .8)
        if ko > 0:   # 황동 선이 쓸고 지나가며 옛 지도가 나타난다
            on, mk = wp(ow), wp(om); e = ko if t < _at(cues, ST.get('now')) else 1.0; X = int(W * 1.1 * e)
            a = mk.astype(np.float32) / 255 * (0.90 if t < _at(cues, ST.get('now')) else 0.90 * ko); a[:, X:] = 0; a *= 1 - .62 * f('ghost', t, 1.4)
            fr = (fr + (on.astype(np.float32) * 0.86 - fr) * a[..., None]).astype(np.uint8)
        def tint(mask, color, al):
            nonlocal fr
            if al <= 0: return
            mk = mask if mask.dtype == np.float32 else mask.astype(np.float32) / 255
            fr = (fr + (np.float32(color[::-1]) - fr) * (mk * al)[..., None]).astype(np.uint8)
        ar = wp(arc) if (kr > 0 or kf > 0) else None; sm = wp(south).astype(np.float32) / 255 if kw > 0 or kf > 0 else None
        if kw > 0:
            pulse = .60 + .05 * math.sin(t * 2.2); keep = sm
            if kr > 0: keep = sm * np.clip((dam - ar) * 60, 0, 1) + sm * np.clip((ar - (dam + kr * (1.05 - dam))) * 14, 0, 1)
            tint(keep, WATER, pulse * kw); tint(wp(north), WATER, pulse * kw * (1 - kh))
        if kf > 0:
            m = sm * np.clip(((dam + kf * (1.04 - dam)) - ar) * 22, 0, 1) * np.clip((ar - dam) * 60, 0, 1)
            fr = (fr + (wp(ash).astype(np.float32) - fr) * (m * .86)[..., None]).astype(np.uint8)
        if kh > 0: tint(wp(han), WATER, .55 * kh)
        if kl > 0 or kr > 0: tint(wp(lake), (0x1B, 0x62, 0x96) if kw > 0 and kr <= 0 else WATER, max(.85 * kl, .7 * kr))
        sf, cr, buf = _surf(fr); P = lambda p: (p[0] * k + M[0, 2], p[1] * k + M[1, 2])
        if 0 < ko < 1 and t < _at(cues, ST.get('now')): cr.set_source_rgba(*rgb(BRASS)); cr.rectangle(W * 1.1 * ko - 3 * s, 0, 5 * s, H); cr.fill()
        if kw > 0:   # 물결 줄기
            for (c, u, q, v) in parts:
                cl, nn = (cs, nr[0]) if c == 0 else (cn, nr[1]); uu = (u + t * .045 * v * (1.0 if c == 0 else 1.25)) % 1.0
                if c == 0 and kr > 0 and uu > dam - .01: continue
                if c == 1 and kh > .5: continue
                i = int(uu * (len(cl) - 1)); j = max(0, i - 11); al = min(1, uu * 14, (1 - uu) * 14) * kw
                polyline(cr, [P(cl[z] + nn[z] * q * hw[c]) for z in range(j, i + 1, 3)], INK, .55 * al, 2.3 * s)
        if kd > 0:
            c, n = cs[di], nr[0][di]; L = o['map'].get('dam_half', 62); a, b = c - n * L, c + n * L; e = a + (b - a) * kd
            polyline(cr, [P(a), P(e)], (0x20, 0x18, 0x10), 1.0, 20 * s); polyline(cr, [P(a), P(e)], BRASS, 1.0, 12 * s)
            if kd < 1 or t - _at(cues, ST['dam']) < 2:
                r = (t - _at(cues, ST['dam']) - 1.0) / .9
                if 0 < r < 1: x, y = P(c); cr.arc(x, y, (30 + 120 * r) * s, 0, 7); cr.set_source_rgba(*rgb(BRASS, 1 - r)); cr.set_line_width(4 * s); cr.stroke()
        if kl > 0:
            for p in o['map']['lake']:
                for z, q in enumerate(p): (cr.move_to if z == 0 else cr.line_to)(*P(q))
                cr.close_path()
            cr.set_source_rgba(*rgb((0x14, 0x10, 0x08), .75 * kl)); cr.set_line_width(11 * s); cr.stroke_preserve(); cr.set_source_rgba(*rgb((0xF2, 0xC9, 0x6B), kl)); cr.set_line_width((5 + 1.4 * math.sin(t * 4)) * s); cr.stroke()
        if 'pump' in ST:
            e = f('pump', t, 1.4)
            if e > 0:
                pts = _resample(o['map']['pump'], 4); n = max(2, int(len(pts) * e)); q = [P(x) for x in pts[:n]]
                polyline(cr, q, (0x10, 0x18, 0x20), .9, 17 * s); polyline(cr, q, WATER, 1.0, 11 * s)
                for z in range(9):
                    i = int(((t * .30 + z / 9) % 1.0) * len(pts))
                    if i < n: dot(cr, *P(pts[i]), 6 * s, 'ink')
        for L in o.get('labels', []):
            if L.get('only') and L['only'] != ('v' if short else 'h'): continue
            a = fade(t, _at(cues, L.get('at', 0)), .4) * (1 - fade(t, _at(cues, L.get('until')), .4)); x, y = P(L['xy_v'] if short and 'xy_v' in L else L['xy'])
            label(cr, L['t'], x, y, L.get('size', 32) * s, col(L.get('color', 'ink')), a, 'mm', font='b')
        _side(cr, o, t, cues, W, H, s, short); sf.flush(); yield _rgb(buf)

# ------------------------------------------------------------------ 땅속 단면
@functools.lru_cache(maxsize=8)
def _tex(W, H, base, amp, sig, seed, speck=0):
    r = np.random.RandomState(seed); n = cv2.GaussianBlur(r.randint(0, 255, (H, W), np.uint8), (0, 0), sig); n = cv2.normalize(n, None, -1, 1, cv2.NORM_MINMAX, cv2.CV_32F)
    im = np.clip(np.float32(base[::-1])[None, None] + n[..., None] * amp, 0, 255).astype(np.uint8)
    for _ in range(speck):
        x, y, q = r.randint(0, W), r.randint(0, H), r.randint(2, 6); v = r.randint(-26, 34); cv2.circle(im, (x, y), q, tuple(int(np.clip(c + v, 0, 255)) for c in base[::-1]), -1, cv2.LINE_AA)
    return im
def anim_cut(W, H, D, cues, o, geo, short=False):
    """kind='lake': steps drip, level, build, pump / kind='ash': steps water, ash, soil, city. photo, open(기본 0)"""
    s = W / 1080 if short else H / 803; ST = o.get('steps', {}); kind = o['kind']; LB = o.get('labels', {})
    ph = cv2.imread(o['photo']); G0 = int(H * (.44 if short else .47)); RW = W if short or not o.get('side') else int(W * .70)
    sand = _tex(W, H, (0xB0, 0x92, 0x62), 20, 2.2, 1, 5200); rock = _tex(W, H, (0x4A, 0x45, 0x42), 16, 9, 2, 300); soil = _tex(W, H, (0x63, 0x4C, 0x36), 16, 4, 3, 900); ashT = _tex(W, H, (0x9C, 0x90, 0x88), 24, 2.0, 4, 2600)
    HT = H - G0
    if short: HT = int(H * .36)
    lx0, lx1 = RW * (.46 if short else .52), RW * (.97 if short else .94); hx1 = RW * (.23 if short else .22)
    yL = G0 + HT * .10; yB = G0 + HT * .36; yH = G0 + HT * .36; yHB = G0 + HT * .52; rk = G0 + HT * .80
    m = lambda key, t, d=.8: ease((t - _at(cues, ST.get(key))) / d) if key in ST else 0.0
    # 지형 마스크
    X = np.arange(W, dtype=np.float32)
    def bowl(x0, x1, yt, yb):
        u = np.clip((X - x0) / max(1, x1 - x0), 0, 1); z = np.clip(np.minimum(u, 1 - u) * 5.5, 0, 1); z = z * z * (3 - 2 * z); y = yt + (yb - yt) * z; y[(X < x0) | (X > x1)] = G0; return y
    Y = np.arange(H, dtype=np.float32)[:, None]
    if kind == 'lake':
        bl = bowl(lx0, lx1, G0, yB); hb = np.where(X < hx1, yHB - np.clip((X - hx1 * .72) / (hx1 * .28), 0, 1) ** 1.5 * (yHB - G0), G0); gnd = np.maximum(bl, hb)
        sec = np.where((Y < G0 + HT * .055)[..., None], soil, sand); sec = np.where((Y > rk + 9 * np.sin(X / 60 * 1.0))[..., None], rock, sec)
        near = np.clip((Y - gnd) / (26 * s), 0, 1)[..., None]; sec = (sec * (0.55 + .45 * near)).astype(np.uint8)
        lm = ((Y < bl) & (Y >= yL) & (X > lx0) & (X < lx1)); hm = ((Y < hb) & (Y >= yH) & (X < hx1)); air = (Y < gnd)
    else:
        rv = bowl(RW * .05, RW * .95, G0, G0 + HT * .66); gnd = rv; sec = np.where((Y > G0 + HT * .84 + 8 * np.sin(X / 70))[..., None], rock, sand); near = np.clip((Y - gnd) / (26 * s), 0, 1)[..., None]; sec = (sec * (.55 + .45 * near)).astype(np.uint8); air = Y < gnd
    dark = np.where(air[..., None], (sec * .16).astype(np.uint8), sec); water = np.float32(WATER[::-1])
    wimg = np.repeat(np.clip(water * (1 - .5 * np.clip((Y - G0 - HT * .1) / (HT * .45), 0, 1)), 0, 255).astype(np.uint8)[:, None, :], W, 1)
    def lay(dst, tex, x0, x1, top, bot):   # top~bot 사이(열마다)를 tex로 채운다
        q = np.arange(int(max(0, x0)), int(min(W, x1)), 3); q = q[bot[q] > top[q]]
        if len(q) < 2: return
        k = np.zeros((H, W), np.uint8); pg = np.r_[np.c_[q, top[q]], np.c_[q, bot[q]][::-1]]; cv2.fillPoly(k, [np.round(pg * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); cv2.copyTo(tex, k, dst)
    rnd = np.random.RandomState(9); drops = [(rnd.uniform(.08, .92), rnd.uniform(0, 1), rnd.uniform(.75, 1.25), rnd.uniform(.0, 1)) for _ in range(54)]
    chunks = [(rnd.uniform(.12, .88), rnd.uniform(0, 1), rnd.uniform(.8, 1.3), rnd.uniform(-1, 1)) for _ in range(46)]
    ko0 = _at(cues, o.get('open', 0))
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; op = ease((t - ko0 - .1) / 1.1); z = 1.06 + .006 * t
        # 사진: 처음엔 화면 전체, 땅이 열리며 위로 밀린다
        full = cv2.warpAffine(ph, _cover(ph, W, H, o.get('cx', .5), o.get('cy', .5), z), (W, H)); fr = full
        if op > 0:
            top = cv2.warpAffine(ph, _cover(ph, W, G0, o.get('cx', .5), o.get('cy2', o.get('cy', .6)), z), (W, G0)); edge = int(H - (H - G0) * op)
            fr = np.empty((H, W, 3), np.uint8); full = full if op < 1 else None
            if full is not None: b = cv2.addWeighted(full, 1 - op, cv2.copyMakeBorder(top, 0, H - G0, 0, 0, cv2.BORDER_REPLICATE), op, 0); fr[:] = b
            else: fr[:G0] = top
            sd = dark.copy(); wv = 2.6 * s * np.sin(X / (34 * s) + t * 2.4)
            if kind == 'lake':
                dn = m('build', t, 3.0) * HT * .045 * (1 - m('pump', t, 3.0))
                for (x0, x1, bt, yt) in ((lx0, lx1, bl, yL + dn), (0, hx1, hb, yH)): lay(sd, wimg, x0, x1, yt + wv, bt)
            else:
                ka, ks = m('ash', t, 3.4), m('soil', t, 1.3); dy = HT * .66; yA = G0 + dy * (1 - .74 * ka); yS = yA - dy * .27 * ks; yW = G0 + dy * .16
                wl = yW + (yA - yW) * m('drain', t, 1.6) if 'drain' in ST else yW; bump = 7 * s * np.sin(X / (41 * s)) + 5 * s * np.sin(X / (17 * s) + 1)
                if wl < yA - 2: lay(sd, wimg, 0, RW, wl + wv, rv)
                if ka > 0: lay(sd, ashT, 0, RW, yA + bump, rv)
                if ks > 0: lay(sd, soil, 0, RW, np.minimum(yS + bump * (1 - ks), 1e9), np.minimum(yA + bump, rv))
            fr[edge:] = sd[G0:G0 + H - edge] if H - edge > 0 else fr[edge:]
            off = edge - G0
            if off > 0: fr[edge:] = sd[G0:G0 + (H - edge)]
        sf, cr, buf = _surf(fr)
        if op > 0:
            yy = H - (H - G0) * op; cr.set_source_rgba(*rgb(BRASS)); cr.rectangle(0, yy - 2.5 * s, W, 5 * s); cr.fill()
        if op >= .98 and kind == 'lake':
            kd, kv, kb, kp = m('drip', t), m('level', t, 1.0), m('build', t, 1.2), m('pump', t, 1.4)
            tx, sx = lx0 - RW * .045, RW * (.335 if short else .36)
            if kb > 0:   # 타워 기초와 지하철 터널
                fw = RW * .055; fy = G0 + (rk + HT * .06 - G0) * kb
                cr.rectangle(tx - fw / 2, G0 - 2, fw, fy - G0); cr.set_source_rgba(*rgb((0xC9, 0xC6, 0xC0), .96)); cr.fill()
                for q in range(1, 6):
                    yq = G0 + (rk - G0) * q / 6
                    if yq < fy: cr.move_to(tx - fw / 2, yq); cr.line_to(tx + fw / 2, yq)
                cr.set_source_rgba(*rgb((0x55, 0x52, 0x4E))); cr.set_line_width(2 * s); cr.stroke()
                ty = G0 + HT * .60; cr.arc(sx, ty, 30 * s * eout(kb), 0, 7); cr.set_source_rgba(*rgb((0x1C, 0x1C, 0x1E))); cr.fill_preserve(); cr.set_source_rgba(*rgb((0xC9, 0xC6, 0xC0))); cr.set_line_width(7 * s); cr.stroke()
                label(cr, LB.get('tower', '타워 공사'), tx, rk + HT * .115, 25 * s, INK, kb, 'mm', font='b'); label(cr, LB.get('metro', '9호선 공사'), sx, ty + 62 * s, 25 * s, INK, kb, 'mm', font='b')
            if kd > 0:   # 모래 사이로 빠지는 물
                for (u, p, v, q) in drops:
                    x0 = lx0 + (lx1 - lx0) * u; y0 = min(np.interp(x0, X, bl), yB); uu = (p + t * .16 * v * (1 + .6 * kb)) % 1.0
                    if kb > .5 and q < .72: gx, gy = ((tx + RW * .03, G0 + HT * (.35 + .4 * q)) if q < .36 else (sx + 30 * s, G0 + HT * .60)); by = G0 + HT * (.62 + .1 * q)
                    else: gx, gy = hx1 * (.80 + .16 * q), yHB - HT * .10 * q; by = G0 + HT * (.52 + .34 * q)
                    def pos(a): return ((1 - a) ** 2 * x0 + 2 * a * (1 - a) * (x0 - RW * .06) + a * a * gx, (1 - a) ** 2 * y0 + 2 * a * (1 - a) * by * 1.06 + a * a * gy)
                    al = kd * min(1, uu * 8, (1 - uu) * 8); polyline(cr, [pos(max(0, uu - w)) for w in (.05, .025, 0)], WATER, .95 * al, 5 * s); dot(cr, *pos(uu), 4.2 * s, (0xBF, 0xE4, 0xF7), al)
            label(cr, LB.get('han', '한강'), hx1 * .42, yH - 34 * s, 28 * s, INK, op, 'mm', font='b')
            label(cr, LB.get('lake', '석촌호수'), (lx0 + lx1) / 2, (yL + yB) / 2 + 6 * s, 30 * s, INK, op, 'mm', font='b')
            label(cr, LB.get('sand', '모래층'), (lx0 + lx1) / 2 + RW * .08, G0 + HT * .70, 27 * s, (0xF0, 0xDC, 0xB4), max(kd, .0), 'mm', font='b')
            if kv > 0:
                xv = hx1 + RW * (.055 if short else .07); a = 1 - .75 * kb
                
                for y_, xa, xb in ((yL, lx0, lx0 + (hx1 * .5 - lx0) * kv), (yH, hx1 * .9, hx1 * .9 + (xv + 30 * s - hx1 * .9) * kv)): polyline(cr, [(xa, y_), (xb, y_)], (0x22, 0x1A, 0x10), .8 * a, 9 * s)
                polyline(cr, [(xv, yH), (xv, yH + (yL - yH) * kv)], (0x22, 0x1A, 0x10), .8 * a, 11 * s)
                cr.set_dash([12 * s, 9 * s]); cr.set_source_rgba(*rgb((0xFF, 0xF2, 0xCF), a)); cr.set_line_width(4 * s)
                cr.move_to(lx0, yL); cr.line_to(lx0 + (hx1 * .5 - lx0) * kv, yL); cr.stroke(); cr.move_to(hx1 * .9, yH); cr.line_to(hx1 * .9 + (xv + 30 * s - hx1 * .9) * kv, yH); cr.stroke(); cr.set_dash([])
                cr.move_to(xv, yH); cr.line_to(xv, yH + (yL - yH) * kv); cr.set_line_width(5 * s); cr.stroke()
                label(cr, LB.get('level', '최대 5.1m'), xv + 14 * s, (yL + yH) / 2, 34 * s, BRASS, kv * a, 'lm', font='xb')
            if kp > 0:
                p0, p1 = (hx1 * .6, yH + 10 * s), (lx0 + (lx1 - lx0) * .22, yL); yt = G0 - 62 * s
                pts = _resample([p0, (p0[0], yt), (p1[0], yt), p1], 4); n = max(2, int(len(pts) * kp)); polyline(cr, pts[:n], (0x14, 0x14, 0x16), 1, 20 * s); polyline(cr, pts[:n], BRASS, 1, 13 * s)
                for q in range(10):
                    i = int(((t * .32 + q / 10) % 1) * len(pts))
                    if i < n: dot(cr, *pts[i], 5 * s, 'ink')
        if op >= .98 and kind == 'ash':
            ka, ks, kc = m('ash', t, 3.4), m('soil', t, 1.3), m('city', t, 1.8); dy = HT * .66; yA = G0 + dy * (1 - .74 * ka)
            if 0 < ka < 1:   # 떨어지는 연탄
                for (u, p, v, q) in chunks:
                    uu = (p + (t - _at(cues, ST['ash'])) * .75 * v) % 1.0; x = RW * u; y = -40 * s + (yA + 30 * s) * uu * uu + G0 * .25 * uu; y = min(y, yA)
                    r = 19 * s; cr.save(); cr.translate(x, y); cr.rotate(q * t * 2); cr.rectangle(-r, -r * .8, 2 * r, 1.6 * r); cr.set_source_rgba(*rgb((0xB9, 0xA8, 0x9C))); cr.fill_preserve(); cr.set_source_rgba(*rgb((0x5E, 0x54, 0x4E))); cr.set_line_width(2 * s); cr.stroke()
                    for a in (-.5, 0, .5): cr.arc(a * r, -r * .1, 2.6 * s, 0, 7); cr.fill()
                    cr.restore()
            label(cr, LB.get('river', '막은 강'), RW / 2, G0 + dy * .52, 32 * s, INK, op * (1 - c01(ka * 3)), 'mm', font='b')
            label(cr, LB.get('ash', '연탄재와 쓰레기'), RW / 2, G0 + dy * .66, 36 * s, BRASS, c01(ka * 3 - 1.2), 'mm', font='xb')
            label(cr, LB.get('soil', '공사장에서 나온 흙'), RW / 2, G0 + dy * .125, 25 * s, INK, ks, 'mm', font='b')
            if kc > 0:
                for j in range(9):
                    k = eout(kc * 2.2 - j * .13); bw = RW * .066; bx = RW * (.09 + j * .093); bh = HT * (.20 + .10 * ((j * 7) % 4) / 3) * k
                    if k <= 0: continue
                    cr.rectangle(bx, G0 - bh, bw, bh); cr.set_source_rgba(*rgb((0xE4, 0xDF, 0xD4), .95)); cr.fill()
                    for r_ in range(int(bh // (17 * s))): cr.rectangle(bx + 6 * s, G0 - bh + 8 * s + r_ * 17 * s, bw - 12 * s, 6 * s)
                    cr.set_source_rgba(*rgb((0x6B, 0x74, 0x7C), .95)); cr.fill()
        _side(cr, o, t, cues, W, H, s, short); sf.flush(); yield _rgb(buf)

# ------------------------------------------------------------------ 사진·드론 위 효과
def _clip(path, t0, W, H, n, D):
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path])); f = max(1.0, D / max(.5, dur - t0 - .15))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(t0), '-i', path, '-vf', f'setpts=(PTS-STARTPTS)*{f:.4f},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=bicubic,crop={W}:{H}', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    last = None
    for _ in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        yield last
    p.stdout.close(); p.wait()
def _fmt(v, f): return f(v) if callable(f) else f.format(v)
def anim_fx(W, H, D, cues, o, geo, short=False):
    """base: ('img', 경로) | ('clip', 경로, 시작초). items: count, pin, ring, trace, level, dim"""
    s = W / 1080 if short else H / 803; N = int(round(D * FPS)); b = o['base']; it = [i for i in o.get('items', []) if i.get('only', 'v' if short else 'h') == ('v' if short else 'h')]
    img = cv2.imread(b[1]) if b[0] == 'img' else None; gen = _clip(b[1], b[2], W, H, N, D) if b[0] == 'clip' else None
    z0, z1 = o.get('zoom', (1.0, 1.12)); cx, cy = (o.get('cx_v', .5) if short else o.get('cx', .5)), o.get('cy_v' if short else 'cy', .5); prev = None; T = np.eye(3)
    for fi in range(N):
        t = fi / FPS
        if img is not None:
            e = ease(t / D) if o.get('ease') else t / D; M = _cover(img, W, H, cx, cy, z0 + (z1 - z0) * e); fr = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC if M[0, 0] > 1 else cv2.INTER_AREA)
            P = lambda x, y: (x * img.shape[1] * M[0, 0] + M[0, 2], y * img.shape[0] * M[1, 1] + M[1, 2])
        else:
            fr = next(gen).copy()
            if any(i['k'] in ('pin', 'ring') for i in it):   # 드론이 움직여도 이름표가 건물을 따라간다
                gy = cv2.cvtColor(cv2.resize(fr, (W // 3, H // 3)), cv2.COLOR_BGR2GRAY)
                if prev is not None:
                    q0 = cv2.goodFeaturesToTrack(prev, 260, .01, 9)
                    if q0 is not None:
                        q1, st, _ = cv2.calcOpticalFlowPyrLK(prev, gy, q0, None, winSize=(21, 21)); ok = st.ravel() == 1
                        if ok.sum() > 12:
                            A, _ = cv2.estimateAffinePartial2D(q0[ok], q1[ok], ransacReprojThreshold=1.5)
                            if A is not None: T = np.vstack([A, [0, 0, 1]]) @ T
                prev = gy
            def P(x, y): v = T @ (x * W / 3, y * H / 3, 1); return v[0] * 3, v[1] * 3
        if o.get('dim'): fr = (fr * (1 - o['dim'] * fade(t, _at(cues, o.get('dim_at', 0)), .8))).astype(np.uint8)
        for i in it:
            if i['k'] == 'ring' and i.get('spot'):
                a = fade(t, _at(cues, i['at']), .8) * i['spot'] * (1 - fade(t, _at(cues, i.get('until')), .5)); 
                if a > 0:
                    x, y = P(*i['xy']); k = np.zeros((H // 4, W // 4), np.uint8); cv2.ellipse(k, (int(x / 4), int(y / 4)), (int(i['r'][0] * s / 4), int(i['r'][1] * s / 4)), i.get('ang', 0), 0, 360, 255, -1); k = cv2.resize(cv2.GaussianBlur(k, (0, 0), 9), (W, H)).astype(np.float32) / 255
                    fr = (fr * (1 - a * (1 - k))[..., None]).astype(np.uint8)
        sf, cr, buf = _surf(fr)
        for i in it:
            t0 = _at(cues, i.get('at', 0)); a = fade(t, t0, .4) * (1 - fade(t, _at(cues, i.get('until')), .4))
            if a <= 0: continue
            if i['k'] == 'count':
                x, y = i['pos'][0] * W, i['pos'][1] * H; v = i['a'] + (i['b'] - i['a']) * eout((t - t0) / i.get('dur', 1.6)); an = i.get('anchor', 'l'); sz = i.get('size', 118) * s; tx = _fmt(v, i['f'])
                w = max(g.text_w(tx, 'xb', sz), g.text_w(i.get('t', ''), 'b', 34 * s)); bx = x - (w / 2 if an == 'm' else 0) - 30 * s
                g.rrect(cr, bx, y - sz * .72, w + 60 * s, sz * 1.36 + 56 * s, 16 * s); cr.set_source_rgba(*rgb(BG, .66 * a)); cr.fill()
                put_text(cr, i.get('t', ''), x, y - sz * .45, 'b', 34 * s, INK, a, an + 'm'); put_text(cr, tx, x, y + sz * .38, 'xb', sz, BRASS, a, an + 'm')
            elif i['k'] == 'pin':
                x, y = P(*i['xy']); L = i.get('len', 120) * s; e = eout((t - t0) / .5); dx = i.get('dx', 0) * s
                polyline(cr, [(x, y), (x + dx * e, y - L * e)], BRASS, a, 4 * s); r = (t * .9) % 1; cr.arc(x, y, (8 + 26 * r) * s, 0, 7); cr.set_source_rgba(*rgb(BRASS, a * (1 - r))); cr.set_line_width(3 * s); cr.stroke()
                dot(cr, x, y, 7 * s, 'brass', a); label(cr, i['t'], x + dx, y - L, i.get('size', 34) * s, col(i.get('color', 'ink')), a * fade(t, t0 + .3, .3), 'mm', font='b', box_alpha=.86)
            elif i['k'] == 'ring':
                x, y = P(*i['xy']); e = eout((t - t0) / .9); cr.save(); cr.translate(x, y); cr.rotate(math.radians(i.get('ang', 0))); cr.scale(i['r'][0] * s, i['r'][1] * s); cr.arc(0, 0, 1, -math.pi / 2, -math.pi / 2 + 2 * math.pi * e); cr.restore(); cr.set_source_rgba(*rgb(BRASS, a)); cr.set_line_width(5.5 * s); cr.stroke()
                if i.get('t'): label(cr, i['t'], x + i.get('off', (0, -1))[0] * (i['r'][0] + 30) * s, y + i.get('off', (0, -1))[1] * (i['r'][1] + 42) * s, 36 * s, BRASS, a * fade(t, t0 + .6, .3), 'mm', font='b', box_alpha=.86)
            elif i['k'] == 'trace':   # 빛나는 선이 지나가며 형태를 드러낸다
                pts = _resample([P(*q) for q in i['pts']], 5); n = max(2, int(len(pts) * ease((t - t0) / i.get('dur', 1.6)))); c = col(i.get('color', 'brass'))
                for w, al in ((22, .16), (12, .28), (5, 1.0)): polyline(cr, pts[:n], c, a * al, w * s)
                if n < len(pts): dot(cr, *pts[n - 1], 9 * s, 'ink', a)
                if i.get('flow') and n >= len(pts):
                    for q in range(8): dot(cr, *pts[int(((t * .22 + q / 8) % 1) * len(pts))], 5 * s, 'ink', a)
                if i.get('t'): x, y = P(*i['tp']); label(cr, i['t'], x, y, 34 * s, c, a * fade(t, t0 + i.get('dur', 1.6) * .7, .3), 'mm', font='b', box_alpha=.86)
            elif i['k'] == 'level':   # 물 높이 점선이 내려간다
                x0, x1 = P(i['x'][0], i['y'])[0], P(i['x'][1], i['y'])[0]; y0 = P(0, i['y'])[1]; dy = i.get('drop', 60) * s * ease((t - t0 - .4) / i.get('dur', 2.6))
                for y, c, al in ((y0, INK, .8), (y0 + dy, BRASS, 1.0)): polyline(cr, [(x0, y), (x1, y)], c, al * a, 4 * s, [14 * s, 11 * s])
                for q in range(4):
                    x = x0 + (x1 - x0) * (.2 + .2 * q); 
                    if dy > 22 * s: polyline(cr, [(x, y0 + 7 * s), (x, y0 + dy - 7 * s)], BRASS, a, 3.5 * s); cr.move_to(x - 9 * s, y0 + dy - 18 * s); cr.line_to(x, y0 + dy - 5 * s); cr.line_to(x + 9 * s, y0 + dy - 18 * s); cr.set_source_rgba(*rgb(BRASS, a)); cr.stroke()
        _side(cr, o, t, cues, W, H, s, short); sf.flush(); yield _rgb(buf)

def anim_years(W, H, D, cues, o, geo, short=False):
    """shots: [(경로, 연도 글자, 한 줄, cue, cx)] — 황동 선이 밀고 지나가며 다음 사진으로"""
    s = W / 1080 if short else H / 803; L = [(cv2.imread(p), y, c, _at(cues, a), cx) for p, y, c, a, cx in o['shots']]
    for fi in range(int(round(D * FPS))):
        t = fi / FPS; fr = None; line = None; cur = 0
        for j, (im, y, c, a, cx) in enumerate(L):
            e = 1.0 if j == 0 else ease((t - a) / .9)
            if e <= 0: break
            cur = j; M = _cover(im, W, H, cx, .5, 1.02 + .012 * max(0, t - (a if j else 0))); nx = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR if M[0, 0] > 1 else cv2.INTER_AREA)
            if e >= 1: fr = nx; line = None
            else: X = int(W * (1 - e)); fr = fr.copy(); fr[:, X:] = nx[:, X:]; line = X
        sf, cr, buf = _surf(fr)
        if line is not None: cr.set_source_rgba(*rgb(BRASS)); cr.rectangle(line - 4 * s, 0, 8 * s, H); cr.fill()
        im, y, c, a, _ = L[cur]; k = fade(t, a + (.45 if cur else .1), .35); x0, y0 = (70 * s, H * .15) if short else (80 * s, H * .16)
        w = max(g.text_w(y, 'xb', 104 * s), g.text_w(c, 'b', 36 * s)); g.rrect(cr, x0 - 28 * s, y0 - 74 * s, w + 56 * s, 206 * s, 16 * s); cr.set_source_rgba(*rgb(BG, .66 * k)); cr.fill()
        put_text(cr, y, x0, y0, 'xb', 104 * s, BRASS, k, 'lm'); put_text(cr, c, x0, y0 + 92 * s, 'b', 36 * s, INK, k, 'lm'); sf.flush(); yield _rgb(buf)

g.ANIMS.update(flowmap=anim_flowmap, cut=anim_cut, fx=anim_fx, years=anim_years)
import photo_fx2  # noqa: F401  2~5편용 plan·slope·hanok·seawall·under
