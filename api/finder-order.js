// 브동산 맞춤단지 찾기 — 유료 리포트 신청 접수 (Vercel 서버 함수, 2026.12.3 Paul: 4,900원, 3D 집들이와 같은 방식)
// POST /api/finder-order  { name, email, cond:{regions[], band, budget, age, kid, pri[]}, agree:true }
// → 신청 메일을 ORDER_TO(기본 seodangdog81@gmail.com)로 보낸다. 고객에게는 메일을 보내지 않는다(입금 확인 뒤 리포트만 보낸다).
// 환경 변수는 3D 집들이(api/order.js)와 같다: RESEND_API_KEY, ORDER_FROM, ORDER_TO(선택)

const PRICE = 4900;
const SEOUL_GU = ['강남구', '강동구', '강북구', '강서구', '관악구', '광진구', '구로구', '금천구', '노원구', '도봉구', '동대문구', '동작구', '마포구',
  '서대문구', '서초구', '성동구', '성북구', '송파구', '양천구', '영등포구', '용산구', '은평구', '종로구', '중구', '중랑구'];
const REGIONS = [...SEOUL_GU.map(g => '서울특별시 ' + g), '경기도 하남시'];   // 이용 가능 지역 — 넓히면 같이 늘린다(2026.12.3 서울 전체)
const KIDS = { none: '아이 없음·계획 중', pre: '미취학', elem: '초등학생', teen: '중·고등학생' };
const ITEMS = { price: '가격 매력', school: '학교·육아', transit: '교통·인프라', life: '생활' };
const AGES = [99, 20, 10, 5];
const hits = new Map(); // IP당 1시간에 5건

function bad(res, code, msg) { res.status(code).json({ error: msg }); }
const clean = (v, n) => String(v == null ? '' : v).replace(/[\r\n\t]+/g, ' ').trim().slice(0, n);
const won = n => n.toLocaleString('ko-KR') + '원';

function orderId() {
  const d = new Date(Date.now() + 9 * 3600 * 1000); // 한국 시간
  const ymd = d.toISOString().slice(2, 10).replace(/-/g, '');
  const chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  let r = ''; for (let i = 0; i < 4; i++) r += chars[Math.floor(Math.random() * chars.length)];
  return 'FD' + ymd + '-' + r;
}

function cleanCond(c) {
  if (!c || typeof c !== 'object') return null;
  const regions = REGIONS.filter(r => Array.isArray(c.regions) && c.regions.includes(r));
  const band = ['59', '84'].includes(String(c.band)) ? String(c.band) : null;
  const budget = Math.round(parseFloat(c.budget) * 10) / 10;
  const age = AGES.includes(+c.age) ? +c.age : null;
  const kid = Object.prototype.hasOwnProperty.call(KIDS, c.kid) ? c.kid : null;
  const seen = {};
  const pri = (Array.isArray(c.pri) ? c.pri : []).slice(0, 3).map(k => (ITEMS[k] && !seen[k] && (seen[k] = 1)) ? k : '');
  while (pri.length < 3) pri.push('');
  if (!regions.length || !band || !(budget >= 1 && budget <= 60) || age == null || !kid) return null;
  return { regions, band, budget, age, kid, pri };
}

module.exports = async function handler(req, res) {
  if (req.method !== 'POST') return bad(res, 405, 'POST만 받습니다');
  if (!process.env.RESEND_API_KEY || !process.env.ORDER_FROM) return bad(res, 503, '접수 서버가 아직 준비되지 않았습니다');

  const ip = (req.headers['x-forwarded-for'] || '').split(',')[0] || 'x', now = Date.now();
  const list = (hits.get(ip) || []).filter(t => now - t < 3600 * 1000);
  if (list.length >= 5) return bad(res, 429, '잠시 뒤 다시 신청해 주세요');

  const b = req.body || {};
  const name = clean(b.name, 20), email = clean(b.email, 80), cond = cleanCond(b.cond);
  if (!name) return bad(res, 400, '이름을 적어 주세요');
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return bad(res, 400, '이메일을 확인해 주세요');
  if (!cond) return bad(res, 400, '검색 조건을 다시 확인해 주세요');
  if (b.agree !== true) return bad(res, 400, '안내 항목에 동의해 주세요');

  const id = orderId();
  const short = r => r.replace(/^서울특별시 |^경기도 /, '');
  const seoulN = cond.regions.filter(r => r.startsWith('서울특별시')).length;
  const label = seoulN >= 25 ? '서울 전체' + (cond.regions.length > seoulN ? ' 외' : '') : (cond.regions.length > 4 ? cond.regions.slice(0, 3).map(short).join('·') + ' 외 ' + (cond.regions.length - 3) + '곳' : cond.regions.map(short).join('·'));
  const subject = '맞춤단지 리포트 신청 - ' + name + ' · ' + label + ' ' + cond.band + '㎡ [' + id + ']';
  const text = [
    '신청번호: ' + id,
    '이름(입금자명): ' + name,
    '리포트 받을 이메일: ' + email,
    '입금 금액: ' + won(PRICE),
    '',
    '[검색 조건]',
    '지역: ' + cond.regions.map(short).join(', '),
    '평형: 전용 ' + cond.band + '㎡',
    '예산: KB시세 ' + cond.budget + '억 이하',
    '연식: ' + (cond.age >= 99 ? '상관없음' : cond.age + '년 이내'),
    '아이: ' + KIDS[cond.kid],
    '우선순위: ' + cond.pri.map((k, i) => (i + 1) + '순위 ' + (ITEMS[k] || '고르지 않음')).join(' · '),
    '조건(JSON): ' + JSON.stringify(cond),
    '',
    '접수 시각(한국): ' + new Date(now + 9 * 3600 * 1000).toISOString().slice(0, 16).replace('T', ' ')
  ].join('\n');

  try {
    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { 'content-type': 'application/json', authorization: 'Bearer ' + process.env.RESEND_API_KEY },
      body: JSON.stringify({ from: process.env.ORDER_FROM, to: [process.env.ORDER_TO || 'seodangdog81@gmail.com'], reply_to: email, subject, text })
    });
    if (!r.ok) return bad(res, 502, '접수 메일을 보내지 못했습니다. 잠시 뒤 다시 시도해 주세요');
  } catch (e) {
    return bad(res, 502, '접수 메일을 보내지 못했습니다. 잠시 뒤 다시 시도해 주세요');
  }
  hits.set(ip, list.concat(now));
  res.status(200).json({ id, total: PRICE, name });
};
