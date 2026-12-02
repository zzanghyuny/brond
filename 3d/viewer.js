/* 브동산 3D 집들이 뷰어 v1
   평면 데이터(#plan JSON: 방 사각형 + 문·창·개방 구간 + 가구)를 받아
   벽·바닥·창·가구를 자동으로 세우고, 스타일 재질 세트를 바꿔 끼운다. */
(function () {
  'use strict';
  const T = THREE;
  // 부모 창(미리보기 화면)이 넘긴 평면이 있으면 그것을, 없으면 페이지 안의 예시 평면을 쓴다
  let fromParent = null; try { if (window.parent !== window && window.parent.__PLAN__) fromParent = window.parent.__PLAN__; } catch (e) { /* 다른 출처면 무시 */ }
  const plan = fromParent || JSON.parse(document.getElementById('plan').textContent);
  const H = plan.wallHeight || 2.35;   // 천장 높이
  const WT = 0.16;                     // 벽 두께
  const DOOR_H = 2.1;                  // 문·창 윗선
  const EYE = 1.55;                    // 걷기 눈높이

  /* ---------- 스타일(재질 세트) ---------- */
  const STYLES = {
    empty: { name: '빈 집', wall: '#e5e2dc', floor: { k: 'concrete', c: '#b8b3aa' }, wet: { k: 'concrete', c: '#c6c2ba' }, furniture: false, bg: '#f2f1ee' },
    white: { name: '화이트톤', wall: '#f8f7f4', floor: { k: 'wood', c: '#e6dcc8', l: '#d3c6ac' }, wet: { k: 'tile', c: '#f2f1ed', l: '#d6d3cc', s: [0.3, 0.6] },
      fab: '#e8e4dc', fab2: '#d3cdc2', wood: '#e6dfd3', dark: '#b9b2a6', cab: '#f7f6f3', top: '#e3e1dc', acc: '#c8a45c', rug: '#ddd7cb', closet: '#f3f2ee', bg: '#f4f3f0' },
    brown: { name: '브라운톤', wall: '#f7f5f1', floor: { k: 'wood', c: '#36200f', l: '#22130a' }, wet: { k: 'tile', c: '#e9e4db', l: '#cfc6b8', s: [0.3, 0.6] },
      fab: '#d8cfc2', fab2: '#8a6a4f', wood: '#6b4630', dark: '#2f241c', cab: '#efebe4', top: '#e8e3da', acc: '#b58a52', rug: '#c9b9a2', closet: '#f1eee8', bg: '#f3f1ed' },
    wood: { name: '내추럴 우드', wall: '#f7f5f1', floor: { k: 'wood', c: '#b68a5c', l: '#94704a' }, wet: { k: 'tile', c: '#e4ddd1', l: '#cbc2b3', s: [0.3, 0.6] },
      fab: '#d9ccb6', fab2: '#a88d6c', wood: '#a7774b', dark: '#4b3c2d', cab: '#c39a6d', top: '#efe9df', acc: '#6f7d5c', rug: '#cdbb9b', closet: '#d8c3a3', bg: '#f3efe8' },
    grey: { name: '모던 그레이', wall: '#cfcfcd', floor: { k: 'tile', c: '#9a9a97', l: '#7f7f7c', s: [0.8, 0.8] }, wet: { k: 'tile', c: '#8d8d8a', l: '#737370', s: [0.6, 0.6] },
      fab: '#5d5f62', fab2: '#3f4145', wood: '#3b3936', dark: '#1e1e1e', cab: '#4b4c4e', top: '#dad8d3', acc: '#c8a45c', rug: '#78787b', closet: '#c9c9c7', bg: '#e9e9e8' },
    hotel: { name: '호텔식', wall: '#cbc3b8', floor: { k: 'tile', c: '#cfc7bb', l: '#b3aa9c', s: [0.9, 0.9] }, wet: { k: 'tile', c: '#b9b0a3', l: '#998f81', s: [0.6, 1.2] },
      fab: '#3d3733', fab2: '#8c7b6a', wood: '#3a2c22', dark: '#151515', cab: '#2c2724', top: '#ebe7e1', acc: '#c8a45c', rug: '#6d635a', closet: '#3a2c22', bg: '#ece8e2', tallHead: true }
  };
  const STYLE_KEYS = Object.keys(STYLES).filter(k => !plan.lockStyles || plan.lockStyles.includes(k));
  const WET = { bath: 1, entry: 1, utility: 1, balcony: 1 };

  /* ---------- 렌더러·장면 ---------- */
  const stage = document.getElementById('stage');
  const labelsEl = document.getElementById('labels');
  const renderer = new T.WebGLRenderer({ antialias: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = T.PCFSoftShadowMap;
  renderer.outputEncoding = T.sRGBEncoding;
  renderer.toneMapping = T.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  stage.appendChild(renderer.domElement);

  const scene = new T.Scene();
  const camera = new T.PerspectiveCamera(50, 1, 0.05, 200);
  camera.rotation.order = 'YXZ';

  let minX = 1e9, maxX = -1e9, minZ = 1e9, maxZ = -1e9;
  plan.rooms.forEach(r => { const [x, z, w, d] = r.rect; minX = Math.min(minX, x); maxX = Math.max(maxX, x + w); minZ = Math.min(minZ, z); maxZ = Math.max(maxZ, z + d); });
  const CX = (minX + maxX) / 2, CZ = (minZ + maxZ) / 2, SPAN = Math.max(maxX - minX, maxZ - minZ);

  const hemi = new T.HemisphereLight(0xffffff, 0xcfc5b6, 0.6); scene.add(hemi);
  const sun = new T.DirectionalLight(0xfff3e2, 1.15);
  sun.position.set(CX + 4, 22, CZ + 8); sun.target.position.set(CX, 0, CZ);
  sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  const sc = sun.shadow.camera; sc.left = -SPAN; sc.right = SPAN; sc.top = SPAN; sc.bottom = -SPAN; sc.near = 1; sc.far = 50;
  sun.shadow.bias = -0.0012; sun.shadow.normalBias = 0.05;
  scene.add(sun, sun.target);
  const fill = new T.PointLight(0xfff0dc, 0.0, 30); scene.add(fill);

  /* ---------- 재질·텍스처 ---------- */
  const matCache = {};
  function mat(color, opt) {
    const key = color + JSON.stringify(opt || {});
    if (!matCache[key]) matCache[key] = new T.MeshStandardMaterial(Object.assign({ color: new T.Color(color), roughness: 0.82, metalness: 0 }, opt || {}));
    return matCache[key];
  }
  function shade(hex, f) { const c = new T.Color(hex); c.offsetHSL(0, 0, f); return '#' + c.getHexString(); }
  function seeded(n) { let s = n; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
  const texCache = {};
  function floorTex(spec) {
    const key = JSON.stringify(spec);
    if (texCache[key]) return texCache[key];
    const N = 512, cv = document.createElement('canvas'); cv.width = cv.height = N;
    const g = cv.getContext('2d'), rnd = seeded(7);
    g.fillStyle = spec.c; g.fillRect(0, 0, N, N);
    let size = 1.2; // 텍스처 한 장이 덮는 실제 길이(m)
    if (spec.k === 'wood') {
      size = 1.6; const rows = 8, ph = N / rows;
      for (let i = 0; i < rows; i++) {
        let x = -rnd() * N;
        while (x < N) {
          const len = N * (0.45 + rnd() * 0.5);
          g.fillStyle = shade(spec.c, (rnd() - 0.5) * 0.07); g.fillRect(x, i * ph, len, ph);
          g.globalAlpha = 0.12; g.strokeStyle = shade(spec.c, -0.12);
          for (let k = 0; k < 5; k++) { g.beginPath(); const yy = i * ph + rnd() * ph; g.moveTo(x, yy); g.bezierCurveTo(x + len * 0.3, yy + 3, x + len * 0.6, yy - 3, x + len, yy); g.stroke(); }
          g.globalAlpha = 1; g.fillStyle = spec.l; g.fillRect(x, i * ph, 2, ph);
          x += len;
        }
        g.fillStyle = spec.l; g.fillRect(0, i * ph, N, 1.5);
      }
    } else if (spec.k === 'tile') {
      const [tw, td] = spec.s; size = Math.max(tw, td) * 2;
      const cols = Math.round(size / tw), rows = Math.round(size / td);
      for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) {
        g.fillStyle = shade(spec.c, (rnd() - 0.5) * 0.025); g.fillRect(i * N / cols, j * N / rows, N / cols, N / rows);
      }
      g.fillStyle = spec.l;
      for (let i = 0; i <= cols; i++) g.fillRect(i * N / cols - 1, 0, 2, N);
      for (let j = 0; j <= rows; j++) g.fillRect(0, j * N / rows - 1, N, 2);
    } else {
      size = 2;
      for (let i = 0; i < 2600; i++) { g.fillStyle = shade(spec.c, (rnd() - 0.5) * 0.09); g.globalAlpha = 0.35; g.fillRect(rnd() * N, rnd() * N, 3 + rnd() * 6, 3 + rnd() * 6); }
      g.globalAlpha = 1;
    }
    const tex = new T.CanvasTexture(cv);
    tex.wrapS = tex.wrapT = T.RepeatWrapping; tex.encoding = T.sRGBEncoding;
    tex.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy());
    return (texCache[key] = { tex, size });
  }

  /* ---------- 벽 계산: 방 둘레를 합치고 문·창·개방 구간을 뺀다 ---------- */
  const R2 = v => Math.round(v * 100) / 100;
  function unionIntervals(arr) {
    arr.sort((a, b) => a[0] - b[0]); const out = [];
    arr.forEach(iv => { const last = out[out.length - 1]; if (last && iv[0] <= last[1] + 1e-6) last[1] = Math.max(last[1], iv[1]); else out.push([iv[0], iv[1]]); });
    return out;
  }
  function wallLines() {
    const Hs = {}, Vs = {};
    const add = (m, k, a, b) => { (m[k] = m[k] || []).push([R2(a), R2(b)]); };
    plan.rooms.forEach(r => { const [x, z, w, d] = r.rect; add(Hs, R2(z), x, x + w); add(Hs, R2(z + d), x, x + w); add(Vs, R2(x), z, z + d); add(Vs, R2(x + w), z, z + d); });
    const lines = [];
    for (const k in Hs) unionIntervals(Hs[k]).forEach(iv => lines.push({ a: 'h', at: +k, s: iv[0], e: iv[1] }));
    for (const k in Vs) unionIntervals(Vs[k]).forEach(iv => lines.push({ a: 'v', at: +k, s: iv[0], e: iv[1] }));
    // 선마다 구간(piece)을 만든다: 각 구간은 세로로 막힌 높이 범위 목록을 가진다
    const pieces = [];
    lines.forEach(L => {
      const ops = plan.openings.filter(o => o.a === L.a && Math.abs(o.at - L.at) < 0.011 && o.e > L.s && o.s < L.e)
        .map(o => Object.assign({}, o, { s: Math.max(o.s, L.s), e: Math.min(o.e, L.e) })).sort((p, q) => p.s - q.s);
      let cur = L.s;
      ops.forEach(o => {
        if (o.s > cur + 1e-6) pieces.push({ a: L.a, at: L.at, s: cur, e: o.s, ys: [[0, H]], solid: true });
        let ys = [];
        if (o.t === 'door') ys = [[DOOR_H, H]];
        else if (o.t === 'window') ys = [[0, o.sill || 0.9], [o.head || DOOR_H, H]];
        pieces.push({ a: L.a, at: L.at, s: o.s, e: o.e, ys, op: o });
        cur = Math.max(cur, o.e);
      });
      if (L.e > cur + 1e-6) pieces.push({ a: L.a, at: L.at, s: cur, e: L.e, ys: [[0, H]], solid: true });
    });
    return pieces;
  }
  const PIECES = wallLines();
  const seg = p => p.a === 'h' ? [p.s, p.at, p.e, p.at] : [p.at, p.s, p.at, p.e];
  const wallSegs = PIECES.filter(p => p.solid).map(seg), winSegs = PIECES.filter(p => p.op && p.op.t === 'window').map(seg);

  /* ---------- 장면 짓기 ---------- */
  let root = null, floors = [], colliders = [], ceiling = null;
  function box(w, h, d, color, x, y, z, parent, opt) {
    const m = new T.Mesh(new T.BoxGeometry(w, h, d), typeof color === 'string' ? mat(color, opt) : color);
    m.position.set(x, y + h / 2, z); m.castShadow = true; m.receiveShadow = true; parent.add(m); return m;
  }
  function cyl(r1, r2, h, color, x, y, z, parent, seg) {
    const m = new T.Mesh(new T.CylinderGeometry(r1, r2, h, seg || 20), mat(color));
    m.position.set(x, y + h / 2, z); m.castShadow = true; m.receiveShadow = true; parent.add(m); return m;
  }

  const FURN = {
    sofa(s, o, g) { const w = o.w || 2.3, d = 0.92;
      box(w, 0.24, d, s.fab, 0, 0.1, 0, g); box(w - 0.36, 0.13, d - 0.32, shade(s.fab, 0.03), 0, 0.34, 0.1, g);
      box(w, 0.5, 0.22, s.fab, 0, 0.1, -d / 2 + 0.11, g);
      [-1, 1].forEach(k => { box(0.18, 0.3, d, s.fab, k * (w / 2 - 0.09), 0.1, 0, g); box(0.42, 0.36, 0.12, s.acc, k * (w / 2 - 0.45), 0.42, -d / 2 + 0.3, g); });
      [-1, 1].forEach(a => [-1, 1].forEach(b => box(0.05, 0.1, 0.05, s.dark, a * (w / 2 - 0.08), 0, b * (d / 2 - 0.08), g))); },
    coffee(s, o, g) { const w = o.w || 1.1, d = o.d || 0.6; box(w, 0.04, d, s.wood, 0, 0.36, 0, g);
      [-1, 1].forEach(a => [-1, 1].forEach(b => box(0.04, 0.36, 0.04, s.dark, a * (w / 2 - 0.05), 0, b * (d / 2 - 0.05), g))); },
    tv(s, o, g) { const w = o.w || 2.0; box(w, 0.42, 0.42, s.wood, 0, 0.06, 0, g); box(w * 0.98, 0.06, 0.4, s.dark, 0, 0, 0, g);
      box(1.45, 0.84, 0.05, '#111111', 0, 0.78, -0.12, g); box(1.39, 0.78, 0.01, mat('#1d2228', { roughness: 0.25, metalness: 0.3 }), 0, 0.81, -0.09, g); },
    rug(s, o, g) { const m = box(o.w || 2.2, 0.012, o.d || 1.6, s.rug, 0, 0, 0, g); m.castShadow = false; },
    dining(s, o, g) { const w = o.w || 1.6, d = o.d || 0.85; box(w, 0.04, d, s.wood, 0, 0.71, 0, g);
      [-1, 1].forEach(a => [-1, 1].forEach(b => box(0.05, 0.71, 0.05, s.dark, a * (w / 2 - 0.07), 0, b * (d / 2 - 0.07), g)));
      [-0.4, 0.4].forEach(cx => [-1, 1].forEach(side => { const c = new T.Group(); c.position.set(cx, 0, side * (d / 2 + 0.22)); c.rotation.y = side > 0 ? Math.PI : 0;
        box(0.44, 0.05, 0.44, s.fab2, 0, 0.43, 0, c); box(0.44, 0.42, 0.04, s.fab2, 0, 0.48, -0.2, c);
        [-1, 1].forEach(a => [-1, 1].forEach(b => box(0.03, 0.43, 0.03, s.dark, a * 0.19, 0, b * 0.19, c))); g.add(c); })); },
    counter(s, o, g) { const w = o.w || 2.4, d = 0.6; box(w, 0.1, d - 0.06, s.dark, 0, 0, -0.03, g); box(w, 0.76, d - 0.02, s.cab, 0, 0.1, -0.01, g);
      box(w + 0.02, 0.04, d + 0.02, mat(s.top, { roughness: 0.4 }), 0, 0.86, 0, g);
      for (let i = 1; i < Math.round(w / 0.6); i++) box(0.006, 0.7, 0.005, shade(s.cab, -0.15), -w / 2 + i * w / Math.round(w / 0.6), 0.13, d / 2 - 0.01, g);
      if (o.sink) box(0.7, 0.02, 0.42, mat('#c9ccce', { roughness: 0.3, metalness: 0.6 }), o.sink, 0.895, 0, g);
      if (o.hob) box(0.6, 0.015, 0.5, '#151515', o.hob, 0.895, 0, g);
      if (o.upper) box(o.upper, 0.72, 0.35, s.cab, o.upperX || 0, 1.5, -0.12, g); },
    fridge(s, o, g) { box(0.9, 1.85, 0.72, mat(s.cab === '#fbfbfa' || s.cab === '#f7f6f3' ? '#e9e9e7' : '#cfd1d2', { roughness: 0.35, metalness: 0.4 }), 0, 0, 0, g);
      box(0.004, 1.2, 0.01, '#8d8f91', 0, 0.55, 0.365, g); },
    bed(s, o, g) { const w = o.w || 1.6, L = 2.1;
      box(w + 0.1, 0.3, L, s.wood, 0, 0, 0, g); box(w, 0.24, L - 0.06, '#f6f5f2', 0, 0.3, 0.03, g);
      box(w + 0.04, 0.06, L * 0.62, s.fab2, 0, 0.53, L * 0.19 - 0.0, g);
      const hh = s.tallHead ? 1.3 : 1.0; box(w + 0.16, hh, 0.08, s.tallHead ? s.fab : s.wood, 0, 0, -L / 2 - 0.04, g);
      const n = w > 1.3 ? 2 : 1; for (let i = 0; i < n; i++) box(0.55, 0.12, 0.34, '#ffffff', n === 1 ? 0 : (i ? 0.33 : -0.33) * w / 1.6 * 1.2, 0.54, -L / 2 + 0.3, g);
      if (o.stands) [-1, 1].forEach(k => { box(0.45, 0.5, 0.4, s.wood, k * (w / 2 + 0.35), 0, -L / 2 + 0.25, g); cyl(0.09, 0.12, 0.28, s.acc, k * (w / 2 + 0.35), 0.5, -L / 2 + 0.25, g); }); },
    closet(s, o, g) { const w = o.w || 1.2, h = o.h || 2.2; box(w, h, 0.6, s.closet, 0, 0, 0, g);
      for (let i = 1; i < Math.round(w / 0.5); i++) box(0.006, h - 0.1, 0.005, shade(s.closet, -0.12), -w / 2 + i * w / Math.round(w / 0.5), 0.05, 0.302, g); },
    desk(s, o, g) { const w = o.w || 1.2; box(w, 0.035, 0.6, s.wood, 0, 0.72, 0, g); [-1, 1].forEach(k => box(0.04, 0.72, 0.56, s.dark, k * (w / 2 - 0.03), 0, 0, g));
      const c = new T.Group(); c.position.set(0, 0, 0.55); c.rotation.y = Math.PI; box(0.46, 0.06, 0.44, s.fab2, 0, 0.44, 0, c); box(0.46, 0.45, 0.05, s.fab2, 0, 0.5, -0.2, c); cyl(0.03, 0.03, 0.44, s.dark, 0, 0, 0, c); g.add(c); },
    dresser(s, o, g) { const w = o.w || 1.2; box(w, 0.8, 0.45, s.wood, 0, 0, 0, g); box(0.6, 0.8, 0.02, mat('#dfe5e8', { roughness: 0.1, metalness: 0.6 }), 0, 1.05, -0.21, g); },
    shoes(s, o, g) { const w = o.w || 1.6; box(w, 2.1, 0.38, s.closet, 0, 0, 0, g); box(w, 0.25, 0.39, shade(s.closet, -0.08), 0, 0.95, 0.005, g); },
    shelf(s, o, g) { const w = o.w || 2.0; box(w, 2.0, 0.4, s.closet, 0, 0, 0, g); },
    vanity(s, o, g) { const w = o.w || 0.8; box(w, 0.55, 0.48, s.wood, 0, 0.3, 0, g); box(w, 0.05, 0.5, '#f4f4f2', 0, 0.85, 0, g);
      box(w * 0.8, 0.7, 0.02, mat('#dfe5e8', { roughness: 0.08, metalness: 0.7 }), 0, 1.2, -0.24, g); },
    toilet(s, o, g) { box(0.38, 0.4, 0.5, '#f7f7f5', 0, 0, 0.05, g); box(0.38, 0.35, 0.18, '#f7f7f5', 0, 0.4, -0.18, g); },
    shower(s, o, g) { const w = o.w || 1.0, d = o.d || 0.9; box(w, 0.04, d, '#e9e9e6', 0, 0, 0, g);
      const glass = mat('#cfe3ea', { transparent: true, opacity: 0.28, roughness: 0.05 }); const m = box(w, 1.9, 0.012, glass, 0, 0.04, d / 2, g); m.castShadow = false;
      cyl(0.012, 0.012, 1.95, '#9aa0a3', w / 2 - 0.15, 0, -d / 2 + 0.05, g); },
    tub(s, o, g) { const w = o.w || 1.5, d = 0.75; box(w, 0.55, d, '#f8f8f6', 0, 0, 0, g); box(w - 0.14, 0.02, d - 0.14, '#e4ecef', 0, 0.54, 0, g); },
    washer(s, o, g) { box(0.6, 0.85, 0.6, '#eeeeec', 0, 0, 0, g); cyl(0.2, 0.2, 0.02, '#5d6970', 0, 0.45, 0.3, g).rotation.x = Math.PI / 2; },
    plant(s, o, g) { cyl(0.16, 0.12, 0.32, s.cab === '#2c2724' ? '#3a3330' : '#d9d3c8', 0, 0, 0, g);
      const lm = mat('#5f7a52'); [[0, 0.75, 0, 0.32], [0.12, 0.95, 0.05, 0.22], [-0.1, 1.05, -0.04, 0.2]].forEach(p => { const m = new T.Mesh(new T.SphereGeometry(p[3], 12, 10), lm); m.position.set(p[0], p[1], p[2]); m.castShadow = true; g.add(m); });
      cyl(0.015, 0.015, 0.5, '#5b4a35', 0, 0.3, 0, g); },
    lamp(s, o, g) { cyl(0.14, 0.14, 0.03, s.dark, 0, 0, 0, g); cyl(0.012, 0.012, 1.4, s.dark, 0, 0.03, 0, g);
      const sh = cyl(0.12, 0.2, 0.26, s.acc === '#c8a45c' ? '#efe6d3' : '#f1ece2', 0, 1.36, 0, g); sh.material = mat('#f3ebdc', { emissive: new T.Color('#3a3020') }); },
    island(s, o, g) { const w = o.w || 1.6; box(w, 0.86, 0.9, s.cab, 0, 0, 0, g); box(w + 0.04, 0.04, 0.94, mat(s.top, { roughness: 0.4 }), 0, 0.86, 0, g); }
  };

  function build(styleKey, wallCap) {
    const s = STYLES[styleKey];
    if (root) { scene.remove(root); root.traverse(o => { if (o.geometry) o.geometry.dispose(); }); }
    root = new T.Group(); scene.add(root); floors = []; colliders = [];
    scene.background = new T.Color(s.bg);
    renderer.toneMappingExposure = styleKey === 'hotel' || styleKey === 'grey' ? 1.08 : (styleKey === 'white' || styleKey === 'empty' ? 0.9 : 0.98);

    // 바닥 판(건물 밑) — 그림자 받기
    const base = new T.Mesh(new T.PlaneGeometry(SPAN * 4, SPAN * 4), mat(shade(s.bg, -0.03)));
    base.rotation.x = -Math.PI / 2; base.position.set(CX, -0.02, CZ); base.receiveShadow = true; root.add(base);

    // 방 바닥
    plan.rooms.forEach(r => {
      const [x, z, w, d] = r.rect; const spec = WET[r.type] ? s.wet : s.floor; const ft = floorTex(spec);
      const geo = new T.PlaneGeometry(w, d); const uv = geo.attributes.uv;
      for (let i = 0; i < uv.count; i++) uv.setXY(i, (x + uv.getX(i) * w) / ft.size, (z + (1 - uv.getY(i)) * d) / ft.size);
      const m = new T.Mesh(geo, new T.MeshStandardMaterial({ map: ft.tex, roughness: spec.k === 'tile' ? 0.45 : 0.72 }));
      m.rotation.x = -Math.PI / 2; m.position.set(x + w / 2, 0.002, z + d / 2); m.receiveShadow = true; m.userData.room = r; root.add(m); floors.push(m);
    });

    // 벽
    const wallMat = mat(s.wall, { roughness: 0.92 });
    const cap = wallCap || H;
    PIECES.forEach(p => {
      const len = p.e - p.s; const extend = p.solid ? WT : 0; // 이어지는 모서리 메우기
      p.ys.forEach(([y0, y1]) => {
        const a = Math.min(y0, cap), b = Math.min(y1, cap); if (b - a < 0.005) return;
        const L = len + extend; const mid = (p.s + p.e) / 2;
        const m = p.a === 'h' ? box(L, b - a, WT, wallMat, mid, a, p.at, root) : box(WT, b - a, L, wallMat, p.at, a, mid, root);
        if (a < 1.0) colliders.push(p.a === 'h' ? [p.s - WT / 2, p.e + WT / 2, p.at - WT / 2, p.at + WT / 2] : [p.at - WT / 2, p.at + WT / 2, p.s - WT / 2, p.e + WT / 2]);
        if (b >= cap - 0.001 && mode === 'orbit') { // 벽 윗면을 진하게: 평면이 한눈에 읽힌다
          const t = p.a === 'h' ? box(L, 0.012, WT + 0.004, '#4a4846', mid, b, p.at, root) : box(WT + 0.004, 0.012, L, '#4a4846', p.at, b, mid, root);
          t.castShadow = false;
        }
        void m;
      });
      if (p.op && p.op.t === 'window') {
        const sill = p.op.sill || 0.9, top = Math.min(p.op.head || DOOR_H, cap); if (top - sill > 0.05) {
          const glass = mat('#bcd6e0', { transparent: true, opacity: 0.22, roughness: 0.05, metalness: 0.1 });
          const g = p.a === 'h' ? box(len, top - sill, 0.02, glass, (p.s + p.e) / 2, sill, p.at, root) : box(0.02, top - sill, len, glass, p.at, sill, (p.s + p.e) / 2, root);
          g.castShadow = false;
          const fr = shade(s.wall, -0.25); // 창틀
          if (p.a === 'h') { box(len, 0.04, WT + 0.02, fr, (p.s + p.e) / 2, sill - 0.02, p.at, root); box(0.04, top - sill, WT * 0.6, fr, (p.s + p.e) / 2, sill, p.at, root).castShadow = false; }
          else { box(WT + 0.02, 0.04, len, fr, p.at, sill - 0.02, (p.s + p.e) / 2, root); box(WT * 0.6, top - sill, 0.04, fr, p.at, sill, (p.s + p.e) / 2, root).castShadow = false; }
        }
      }
      if (p.op && p.op.t === 'door' && cap >= DOOR_H) { // 문틀
        const fr = shade(s.wall, -0.18);
        if (p.a === 'h') { [p.s, p.e].forEach(v => box(0.05, DOOR_H, WT + 0.03, fr, v, 0, p.at, root)); }
        else { [p.s, p.e].forEach(v => box(WT + 0.03, DOOR_H, 0.05, fr, p.at, 0, v, root)); }
      }
    });

    // 걸레받이 느낌의 바닥 테두리는 생략(가벼움 유지). 가구
    if (s.furniture !== false) (plan.furniture || []).forEach(f => {
      const fn = FURN[f.t]; if (!fn) return; const g = new T.Group(); fn(s, f, g);
      g.position.set(f.x, 0, f.z); g.rotation.y = (f.r || 0) * Math.PI / 180; root.add(g);
    });

    ceiling = new T.Mesh(new T.PlaneGeometry(maxX - minX + 1, maxZ - minZ + 1), mat('#fbfaf8', { side: T.DoubleSide }));
    ceiling.rotation.x = Math.PI / 2; ceiling.position.set(CX, H, CZ); ceiling.visible = mode === 'walk'; root.add(ceiling);
  }

  /* ---------- 라벨 ---------- */
  const labels = plan.rooms.filter(r => r.label !== false).map(r => {
    const el = document.createElement('div'); el.className = 'lab';
    const [x, z, w, d] = r.rect;
    el.innerHTML = '<b></b><span></span>'; el.firstChild.textContent = r.name;
    el.lastChild.textContent = r.size || (w.toFixed(1) + '×' + d.toFixed(1) + 'm');
    labelsEl.appendChild(el); return { el, p: new T.Vector3(x + w / 2, 0.1, z + d / 2) };
  });

  /* ---------- 시점 ---------- */
  let mode = 'orbit';
  const orbit = { th: -0.55, ph: 0.62, dist: SPAN * 1.25, tx: CX, tz: CZ, fit: true };
  const walk = { x: 0, z: 0, yaw: Math.PI, pitch: -0.05, tx: null, tz: null };
  const ws = plan.walkStart || [CX, CZ, 180]; walk.x = ws[0]; walk.z = ws[1]; walk.yaw = ws[2] * Math.PI / 180;
  let styleKey = 'white', lowWalls = false, idle = true;

  function applyCamera() {
    if (mode === 'orbit') {
      const { th, ph, dist, tx, tz } = orbit;
      camera.position.set(tx + dist * Math.sin(ph) * Math.sin(th), dist * Math.cos(ph), tz + dist * Math.sin(ph) * Math.cos(th));
      camera.lookAt(tx, 0.6, tz); camera.fov = 45;
    } else {
      camera.position.set(walk.x, EYE, walk.z); camera.rotation.set(walk.pitch, walk.yaw, 0); camera.fov = 68;
    }
    camera.updateProjectionMatrix();
  }
  function blocked(x, z) {
    const r = 0.22;
    for (const c of colliders) if (x > c[0] - r && x < c[1] + r && z > c[2] - r && z < c[3] + r) return true;
    return x < minX - 0.5 || x > maxX + 0.5 || z < minZ - 0.5 || z > maxZ + 0.5;
  }
  function tryMove(dx, dz) {
    if (!blocked(walk.x + dx, walk.z)) walk.x += dx;
    if (!blocked(walk.x, walk.z + dz)) walk.z += dz;
  }
  function roomAt(x, z) { return plan.rooms.find(r => x >= r.rect[0] && x <= r.rect[0] + r.rect[2] && z >= r.rect[1] && z <= r.rect[1] + r.rect[3]); }

  const LIMIT = !!plan.preview; // 미리보기: 위에서 보기만, 걷기·방 이동·확대 막음
  function setMode(m) {
    if (LIMIT) m = 'orbit';
    mode = m; document.body.dataset.mode = m;
    build(styleKey, m === 'orbit' && lowWalls ? 1.1 : 0);
    document.querySelectorAll('[data-mode-btn]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.modeBtn === m)));
    updateHud(); applyCamera();
  }
  function setStyle(k) {
    if (!STYLES[k]) return; styleKey = k;
    build(k, mode === 'orbit' && lowWalls ? 1.1 : 0);
    document.querySelectorAll('[data-style]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.style === k)));
    try { history.replaceState(null, '', '#' + k); } catch (e) { /* 미리보기 창에서는 무시 */ }
  }
  function updateHud() {
    const r = roomAt(walk.x, walk.z); const el = document.getElementById('here');
    if (el) el.textContent = mode === 'walk' ? (r ? r.name : '') : '';
  }
  /* ---------- 걸어 보기 미니맵: 지금 위치와 보는 방향 ---------- */
  const mini = document.createElement('canvas'); mini.id = 'mini'; mini.setAttribute('aria-label', '평면 지도: 지금 위치와 보는 방향');
  document.body.appendChild(mini);
  const MP = 10, MW = 300, MS = (MW - MP * 2) / (maxX - minX), MH = Math.round((maxZ - minZ) * MS + MP * 2);
  mini.width = MW; mini.height = MH; const mc = mini.getContext('2d');
  const mx = x => MP + (x - minX) * MS, mz = z => MP + (z - minZ) * MS;
  function drawMini() {
    mc.clearRect(0, 0, MW, MH);
    const here = roomAt(walk.x, walk.z);
    plan.rooms.forEach(r => { const [x, z, w, d] = r.rect;
      mc.fillStyle = (here && here.name === r.name) ? 'rgba(200,164,92,.30)' : (WET[r.type] ? '#e7e5e0' : '#f4f2ee');
      mc.fillRect(mx(x), mz(z), w * MS, d * MS); });
    mc.strokeStyle = '#2b2b2b'; mc.lineWidth = 3; mc.lineCap = 'square';
    wallSegs.forEach(g => { mc.beginPath(); mc.moveTo(mx(g[0]), mz(g[1])); mc.lineTo(mx(g[2]), mz(g[3])); mc.stroke(); });
    mc.strokeStyle = '#8fb3c9'; mc.lineWidth = 2; mc.lineCap = 'butt';
    winSegs.forEach(g => { mc.beginPath(); mc.moveTo(mx(g[0]), mz(g[1])); mc.lineTo(mx(g[2]), mz(g[3])); mc.stroke(); });
    mc.fillStyle = '#6b6b6b'; mc.font = '600 15px Pretendard, "Apple SD Gothic Neo", "Malgun Gothic", sans-serif'; mc.textAlign = 'center'; mc.textBaseline = 'middle';
    plan.rooms.forEach(r => { if (r.label === false) return; const [x, z, w, d] = r.rect; if (w * MS < 34 || d * MS < 18) return;
      mc.fillText(r.name, mx(x + w / 2), mz(z + d / 2)); });
    const px = mx(walk.x), pz = mz(walk.z), a = Math.atan2(-Math.cos(walk.yaw), -Math.sin(walk.yaw)), half = 0.62, L = 2.8 * MS;
    const g = mc.createRadialGradient(px, pz, 2, px, pz, L); g.addColorStop(0, 'rgba(200,164,92,.75)'); g.addColorStop(1, 'rgba(200,164,92,0)');
    mc.fillStyle = g; mc.beginPath(); mc.moveTo(px, pz); mc.arc(px, pz, L, a - half, a + half); mc.closePath(); mc.fill();
    mc.beginPath(); mc.arc(px, pz, 8, 0, Math.PI * 2); mc.fillStyle = '#c8a45c'; mc.fill(); mc.lineWidth = 3; mc.strokeStyle = '#111'; mc.stroke();
    mc.beginPath(); mc.moveTo(px + Math.cos(a) * 15, pz + Math.sin(a) * 15); mc.lineTo(px + Math.cos(a + 2.5) * 7, pz + Math.sin(a + 2.5) * 7); mc.lineTo(px + Math.cos(a - 2.5) * 7, pz + Math.sin(a - 2.5) * 7); mc.closePath(); mc.fillStyle = '#111'; mc.fill();
  }
  mini.addEventListener('click', e => { // 지도를 누르면 그 자리로 걸어간다
    const b = mini.getBoundingClientRect(), k = mini.width / b.width;
    const x = minX + ((e.clientX - b.left) * k - MP) / MS, z = minZ + ((e.clientY - b.top) * k - MP) / MS;
    if (!blocked(x, z)) { walk.tx = x; walk.tz = z; }
  });
  function goRoom(r) {
    if (LIMIT) return;
    const [x, z, w, d] = r.rect; const t = r.view || [x + w / 2, z + d * 0.35, 180];
    walk.x = t[0]; walk.z = t[1]; walk.yaw = t[2] * Math.PI / 180; walk.pitch = -0.08; walk.tx = null;
    if (mode !== 'walk') setMode('walk'); else { applyCamera(); updateHud(); }
  }

  /* ---------- 조작 ---------- */
  const el = renderer.domElement; const pts = new Map(); let downAt = null, moved = 0, pinch0 = 0;
  const ray = new T.Raycaster(), ndc = new T.Vector2();
  el.addEventListener('pointerdown', e => { el.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); downAt = [e.clientX, e.clientY]; moved = 0; idle = false;
    if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch0 = Math.hypot(a[0] - b[0], a[1] - b[1]); } });
  el.addEventListener('pointermove', e => {
    if (!pts.has(e.pointerId)) return; const prev = pts.get(e.pointerId); const dx = e.clientX - prev[0], dy = e.clientY - prev[1];
    pts.set(e.pointerId, [e.clientX, e.clientY]); moved += Math.abs(dx) + Math.abs(dy);
    if (pts.size === 2) { const [a, b] = [...pts.values()]; const dd = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch0) { zoom(pinch0 / dd); } pinch0 = dd; return; }
    if (mode === 'orbit') { orbit.th -= dx * 0.006; orbit.ph = Math.min(1.35, Math.max(0.12, orbit.ph - dy * 0.005)); }
    else { walk.yaw += dx * 0.005; walk.pitch = Math.min(0.9, Math.max(-0.9, walk.pitch + dy * 0.004)); }
  });
  const up = e => {
    pts.delete(e.pointerId); if (pts.size < 2) pinch0 = 0;
    if (downAt && moved < 8 && pts.size === 0) tap(e.clientX, e.clientY); downAt = null;
  };
  el.addEventListener('pointerup', up); el.addEventListener('pointercancel', e => { pts.delete(e.pointerId); downAt = null; });
  el.addEventListener('wheel', e => { e.preventDefault(); idle = false; zoom(e.deltaY > 0 ? 1.1 : 0.9); }, { passive: false });
  function zoom(f) { orbit.fit = false; if (mode === 'orbit') orbit.dist = Math.min(SPAN * 2.6, Math.max(SPAN * (LIMIT ? 1.0 : 0.45), orbit.dist * f)); else { camera.fov = Math.min(80, Math.max(40, camera.fov * f)); } }
  function tap(cx, cy) {
    if (LIMIT) return;
    const rc = el.getBoundingClientRect(); ndc.set(((cx - rc.left) / rc.width) * 2 - 1, -((cy - rc.top) / rc.height) * 2 + 1);
    ray.setFromCamera(ndc, camera); const hit = ray.intersectObjects(floors, false)[0]; if (!hit) return;
    if (mode === 'orbit') { const r = hit.object.userData.room; goRoomAt(hit.point.x, hit.point.z, r); }
    else { walk.tx = hit.point.x; walk.tz = hit.point.z; }
  }
  function goRoomAt(x, z, r) { goRoom(r); }
  const keys = {}; window.addEventListener('keydown', e => { keys[e.key.toLowerCase()] = true; if (mode === 'walk' && ['arrowup', 'arrowdown', 'arrowleft', 'arrowright'].includes(e.key.toLowerCase())) e.preventDefault(); });
  window.addEventListener('keyup', e => { keys[e.key.toLowerCase()] = false; });
  document.querySelectorAll('[data-move]').forEach(b => {
    const k = b.dataset.move; const on = e => { e.preventDefault(); keys['btn-' + k] = true; }, off = () => { keys['btn-' + k] = false; };
    b.addEventListener('pointerdown', on); b.addEventListener('pointerup', off); b.addEventListener('pointerleave', off); b.addEventListener('pointercancel', off);
  });

  /* ---------- 화면 요소 연결 ---------- */
  const chips = document.getElementById('styles');
  chips.innerHTML = STYLE_KEYS.map(k => '<button type="button" data-style="' + k + '" aria-pressed="false">' + STYLES[k].name + '</button>').join('');
  chips.addEventListener('click', e => { const b = e.target.closest('[data-style]'); if (b) setStyle(b.dataset.style); });
  document.querySelectorAll('[data-mode-btn]').forEach(b => b.addEventListener('click', () => setMode(b.dataset.modeBtn)));
  const low = document.getElementById('low'); if (low) low.addEventListener('click', () => { lowWalls = !lowWalls; low.setAttribute('aria-pressed', String(lowWalls)); setMode('orbit'); });
  const sel = document.getElementById('rooms');
  sel.innerHTML = '<option value="">방으로 이동</option>' + plan.rooms.filter(r => r.label !== false).map((r, i) => '<option value="' + i + '"></option>').join('');
  plan.rooms.filter(r => r.label !== false).forEach((r, i) => { sel.options[i + 1].textContent = r.name; });
  sel.addEventListener('change', () => { const r = plan.rooms.filter(q => q.label !== false)[+sel.value]; if (r) goRoom(r); sel.value = ''; });
  const title = document.getElementById('planTitle'); if (title) title.textContent = plan.name;
  const note = document.getElementById('planNote'); if (note) note.textContent = plan.note || '';
  const made = document.getElementById('made'); if (made && plan.delivered) { made.hidden = false; document.body.classList.add('has-made'); } // 고객 결과물: 공유 줄

  /* ---------- 크기·반복 ---------- */
  function resize() { const w = stage.clientWidth, h = stage.clientHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
    if (orbit.fit) orbit.dist = SPAN * (camera.aspect < 1 ? Math.min(3, 1.45 / camera.aspect) : 1.2); }
  new ResizeObserver(resize).observe(stage);
  const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let last = performance.now(); const v3 = new T.Vector3();
  function loop(now) {
    const dt = Math.min(0.05, (now - last) / 1000); last = now;
    if (mode === 'orbit' && idle && !reduce) orbit.th += dt * 0.08;
    if (mode === 'walk') {
      const sp = 1.6 * dt, f = (keys.w || keys.arrowup || keys['btn-f'] ? 1 : 0) - (keys.s || keys.arrowdown || keys['btn-b'] ? 1 : 0);
      const turn = (keys.a || keys.arrowleft || keys['btn-l'] ? 1 : 0) - (keys.d || keys.arrowright || keys['btn-r'] ? 1 : 0);
      if (turn) walk.yaw += turn * 1.6 * dt;
      if (f) { walk.tx = null; tryMove(-Math.sin(walk.yaw) * sp * f, -Math.cos(walk.yaw) * sp * f); }
      if (walk.tx !== null) {
        const dx = walk.tx - walk.x, dz = walk.tz - walk.z, dist = Math.hypot(dx, dz);
        if (dist < 0.05) walk.tx = null; else {
          const st = Math.min(dist, 2.2 * dt); const ox = walk.x, oz = walk.z; tryMove(dx / dist * st, dz / dist * st);
          if (Math.hypot(walk.x - ox, walk.z - oz) < st * 0.3) { if (!blocked(walk.tx, walk.tz)) { walk.x = walk.tx; walk.z = walk.tz; } walk.tx = null; }
        }
      }
      updateHud(); drawMini();
    }
    applyCamera();
    renderer.render(scene, camera);
    const w = stage.clientWidth, h = stage.clientHeight;
    labels.forEach(L => {
      if (mode !== 'orbit') { L.el.style.display = 'none'; return; }
      v3.copy(L.p).project(camera); if (v3.z > 1) { L.el.style.display = 'none'; return; }
      L.el.style.display = ''; L.el.style.transform = 'translate(' + ((v3.x + 1) / 2 * w) + 'px,' + ((1 - v3.y) / 2 * h) + 'px) translate(-50%,-50%)';
    });
    requestAnimationFrame(loop);
  }

  const start = (location.hash || '').slice(1);
  styleKey = STYLE_KEYS.includes(start) ? start : (STYLE_KEYS.includes(plan.defaultStyle) ? plan.defaultStyle : STYLE_KEYS[0]);
  if (LIMIT) document.body.dataset.preview = '1';
  if (plan.preview) { const wm = document.createElement('div'); wm.className = 'wm'; wm.textContent = plan.preview; document.body.appendChild(wm); }
  resize(); setStyle(styleKey); setMode('orbit');
  requestAnimationFrame(loop);
  window.__viewer = { setStyle, setMode, goRoom: n => goRoom(plan.rooms.find(r => r.name === n)), orbit, walk };
})();
