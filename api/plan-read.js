// 브동산 3D 집들이 — 평면도 자동 읽기 (Vercel 서버 함수)
// POST /api/plan-read  { image: base64(JPEG/PNG, 1600px 이하), mime, area(전용면적 ㎡), ext(확장 여부), memo }
// → { plan: { rooms, openings, furniture, ... }, check: {...} }
// 필요한 환경 변수: ANTHROPIC_API_KEY (필수), PLAN_MODEL (선택, 기본 claude-sonnet-5-5)

const MODEL = process.env.PLAN_MODEL || 'claude-sonnet-5-5';
const MAX_BYTES = 3.5 * 1024 * 1024;
const hits = new Map(); // 아주 단순한 남용 방지(인스턴스 메모리 기준): IP당 10분에 5회

const SYSTEM = `당신은 한국 아파트·오피스텔 평면도를 읽어 3D 모델용 데이터로 바꾸는 도구입니다.
JSON 하나만 출력합니다. 설명 문장, 코드 블록 표시는 쓰지 않습니다.

좌표: 미터 단위. 평면도 그림의 왼쪽 위가 (0,0), x는 오른쪽, z는 아래쪽으로 커집니다. 소수 둘째 자리까지.

출력 형식:
{
 "name": "단지명·타입 또는 '내 평면도'",
 "dims": true 또는 false,            // 그림에 치수(mm)가 적혀 있어 그걸로 크기를 정했으면 true
 "wallHeight": 2.35,
 "rooms": [ {"name":"거실","type":"room|bath|entry|utility|balcony","rect":[x,z,가로,세로],"label":true,"view":[x,z,바라보는각도]} ],
 "openings": [ {"t":"door|window|open","a":"h|v","at":선의좌표,"s":시작,"e":끝,"sill":창턱높이} ],
 "furniture": [ {"t":"종류","x":중심x,"z":중심z,"r":회전각,"w":폭} ],
 "walkStart": [x,z,각도],
 "notes": "읽기 어려웠던 부분, 추정한 부분"
}

규칙:
1. 방은 축에 나란한 사각형으로만 씁니다. ㄱ자·ㄴ자 공간은 사각형 여러 개로 나누고, 두 번째부터 "label": false.
   이웃한 방은 경계 좌표를 정확히 같게 맞춥니다(틈·겹침 없음). 벽 두께는 무시하고 벽 중심선 기준으로 씁니다.
2. 방 이름은 평면도에 적힌 한국어 그대로(침실1, 안방, 거실, 주방/식당, 욕실1, 드레스룸, 알파룸, 현관, 다용도실, 실외기실, 발코니 등).
   욕실·화장실은 type "bath", 현관은 "entry", 다용도실·실외기실은 "utility", 확장하지 않은 발코니는 "balcony", 나머지는 "room".
3. openings: 문은 "door"(보통 폭 0.8~0.9, 현관 0.9~1.0), 창은 "window", 거실·주방처럼 벽 없이 트인 경계는 "open".
   가로선(z가 일정)은 a:"h", at=z, s~e는 x 범위. 세로선(x가 일정)은 a:"v", at=x, s~e는 z 범위.
   반드시 실제 방 경계선 위에 놓습니다. 거실 큰 창은 sill 0.05, 침실 창 0.6~0.9, 주방 창 1.1, 욕실 창 1.4.
4. 크기: 치수가 있으면 치수대로. 없으면 사용자가 준 전용면적에 맞춥니다.
   확장형이면 (발코니를 뺀) 방 면적 합이 전용면적의 약 1.15~1.3배, 비확장이면 약 1.0~1.05배가 되게 전체 비율을 잡습니다.
5. 가구 종류(t): sofa, coffee, tv, rug, dining, counter(주방 하부장, w=길이, sink/hob=중심에서의 x 위치, upper=상부장 길이),
   fridge, island, bed(w=1.6 퀸/1.1 싱글, stands=true면 협탁), closet(w), desk(w), dresser(w), shoes(현관 신발장 w),
   shelf(w), vanity, toilet, shower(w,d), tub(w), washer, plant, lamp.
   회전 r(도): 가구의 '앞'이 +z(아래)를 보면 0, +x(오른쪽) 90, -z(위) 180, -x(왼쪽) -90. 등받이·머리판·뒷면은 벽에 붙입니다.
   문 앞과 동선을 막지 않게 놓고, 평면도에 그려진 가구·설비(변기, 세면대, 욕조, 싱크대)가 있으면 그 위치를 따릅니다.
6. view: 그 방 문 근처에서 방 안쪽(창 쪽)을 바라보는 위치. 각도는 0=위(-z) 방향, 180=아래(+z), 90=왼쪽(-x), -90=오른쪽(+x).
7. walkStart: 현관 안쪽에서 집 안을 바라보는 위치.
8. 평면도가 아니거나 읽을 수 없으면 {"error":"이유"}만 출력합니다.`;

function bad(res, code, msg) { res.status(code).json({ error: msg }); }

function snap(v) { return Math.round(v * 20) / 20; } // 5cm 단위

function check(plan, area, ext) {
  const rooms = (plan.rooms || []).filter(r => Array.isArray(r.rect) && r.rect.length === 4 && r.rect.every(Number.isFinite) && r.rect[2] > 0.3 && r.rect[3] > 0.3);
  if (rooms.length < 2) return { ok: false, why: '방을 2개 이상 읽지 못했습니다' };
  rooms.forEach(r => { r.rect = r.rect.map(snap); });
  plan.rooms = rooms;
  plan.openings = (plan.openings || []).filter(o => ['door', 'window', 'open'].includes(o.t) && ['h', 'v'].includes(o.a) && [o.at, o.s, o.e].every(Number.isFinite) && o.e > o.s)
    .map(o => Object.assign(o, { at: snap(o.at), s: snap(o.s), e: snap(o.e) }));
  plan.furniture = (plan.furniture || []).filter(f => typeof f.t === 'string' && Number.isFinite(f.x) && Number.isFinite(f.z));
  // 치수가 없을 때만 전용면적으로 전체 비율 보정
  const inside = rooms.filter(r => r.type !== 'balcony').reduce((s, r) => s + r.rect[2] * r.rect[3], 0);
  let scale = 1;
  if (!plan.dims && area > 10) {
    const target = area * (ext === '비확장' ? 1.03 : ext === '일부 확장' ? 1.12 : ext === '모름' ? 1.12 : 1.22);
    scale = Math.sqrt(target / inside);
    if (scale < 0.6 || scale > 1.6) return { ok: false, why: '평면도에서 읽은 크기와 전용면적 차이가 너무 큽니다' };
    if (Math.abs(scale - 1) > 0.02) {
      rooms.forEach(r => { const [x, z, w, d] = r.rect, x1 = snap(x * scale), z1 = snap(z * scale); r.rect = [x1, z1, +(snap((x + w) * scale) - x1).toFixed(2), +(snap((z + d) * scale) - z1).toFixed(2)]; if (r.view) r.view = [snap(r.view[0] * scale), snap(r.view[1] * scale), r.view[2]]; });
      plan.openings.forEach(o => { o.at = snap(o.at * scale); const mid = (o.s + o.e) / 2 * scale, half = (o.e - o.s) / 2; o.s = snap(mid - half); o.e = snap(mid + half); });
      plan.furniture.forEach(f => { f.x = snap(f.x * scale); f.z = snap(f.z * scale); });
      if (plan.walkStart) plan.walkStart = [snap(plan.walkStart[0] * scale), snap(plan.walkStart[1] * scale), plan.walkStart[2]];
    }
  }
  // 겹치는 방 검사(5cm 넘게 겹치면 경고)
  let overlaps = 0;
  for (let i = 0; i < rooms.length; i++) for (let j = i + 1; j < rooms.length; j++) {
    const a = rooms[i].rect, b = rooms[j].rect;
    const ox = Math.min(a[0] + a[2], b[0] + b[2]) - Math.max(a[0], b[0]), oz = Math.min(a[1] + a[3], b[1] + b[3]) - Math.max(a[1], b[1]);
    if (ox > 0.05 && oz > 0.05) overlaps++;
  }
  const total = rooms.filter(r => r.type !== 'balcony').reduce((s, r) => s + r.rect[2] * r.rect[3], 0);
  return { ok: true, scale: Math.round(scale * 100) / 100, overlaps, insideArea: Math.round(total * 10) / 10, rooms: rooms.length, doors: plan.openings.filter(o => o.t === 'door').length };
}

module.exports = async function handler(req, res) {
  if (req.method !== 'POST') return bad(res, 405, 'POST만 받습니다');
  if (!process.env.ANTHROPIC_API_KEY) return bad(res, 503, '자동 읽기 서버가 아직 준비되지 않았습니다');
  const ip = (req.headers['x-forwarded-for'] || '').split(',')[0] || 'x', now = Date.now();
  const list = (hits.get(ip) || []).filter(t => now - t < 10 * 60 * 1000);
  if (list.length >= 5) return bad(res, 429, '잠시 뒤 다시 시도해 주세요(10분에 5번까지)');
  hits.set(ip, list.concat(now));

  const { image, mime, area, ext, memo } = req.body || {};
  if (typeof image !== 'string' || !/^image\/(jpeg|png|webp)$/.test(mime || '')) return bad(res, 400, '이미지를 다시 올려 주세요');
  if (image.length * 0.75 > MAX_BYTES) return bad(res, 413, '이미지가 너무 큽니다');
  const a = Number(area);

  const userText = `전용면적: ${Number.isFinite(a) ? a + '㎡' : '모름'}\n발코니 확장: ${ext || '모름'}\n요청: ${(memo || '').slice(0, 300) || '없음'}\n이 평면도를 규칙대로 JSON으로 바꿔 주세요.`;
  let out;
  try {
    const r = await fetch('https://api.anthropic.com/v1/messages', {
      method: 'POST',
      headers: { 'content-type': 'application/json', 'x-api-key': process.env.ANTHROPIC_API_KEY, 'anthropic-version': '2023-06-01' },
      body: JSON.stringify({
        model: MODEL, max_tokens: 8000, system: SYSTEM,
        messages: [{ role: 'user', content: [{ type: 'image', source: { type: 'base64', media_type: mime, data: image } }, { type: 'text', text: userText }] }]
      })
    });
    const j = await r.json();
    if (!r.ok) return bad(res, 502, '자동 읽기에 실패했습니다');
    const text = (j.content || []).filter(c => c.type === 'text').map(c => c.text).join('');
    const m = text.match(/\{[\s\S]*\}/);
    out = JSON.parse(m ? m[0] : text);
  } catch (e) {
    return bad(res, 502, '자동 읽기 결과를 해석하지 못했습니다');
  }
  if (out.error) return bad(res, 422, out.error);
  const c = check(out, a, ext);
  if (!c.ok) return bad(res, 422, c.why);
  out.wallHeight = out.wallHeight || 2.35;
  res.status(200).json({ plan: out, check: c });
};
