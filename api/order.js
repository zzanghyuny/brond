// 브동산 3D 집들이 — 신청 접수 (Vercel 서버 함수)
// POST /api/order  { name, email, area, styles:[스타일명…], image(base64 JPEG/PNG), mime, agree:true }
// → 평면도를 첨부한 신청 메일을 ORDER_TO(기본 seodangdog81@gmail.com)로 보낸다. 고객에게는 메일을 보내지 않는다.
// 필요한 환경 변수: RESEND_API_KEY(필수), ORDER_FROM(필수, 인증한 도메인 주소 예: "브동산 3D 집들이 <order@brandongsan.com>"),
//                  ORDER_TO(선택, 기본 seodangdog81@gmail.com)

const STYLES = ['화이트톤', '브라운톤', '내추럴 우드', '모던 그레이', '호텔식'];
// 가격(2026.12.3 Paul): 빈 집 4,900원 + 스타일 1번째 5,000 · 2번째 3,000 · 3번째 2,000 · 4번째부터 1,000
const BASE = 4900, ADD = [5000, 3000, 2000, 1000, 1000];
const priceOf = n => BASE + ADD.slice(0, n).reduce((a, b) => a + b, 0);
const MAX_BYTES = 3 * 1024 * 1024;
const hits = new Map(); // IP당 1시간에 5건

function bad(res, code, msg) { res.status(code).json({ error: msg }); }
const clean = (v, n) => String(v == null ? '' : v).replace(/[\r\n\t]+/g, ' ').trim().slice(0, n);
const won = n => n.toLocaleString('ko-KR') + '원';

function orderId() {
  const d = new Date(Date.now() + 9 * 3600 * 1000); // 한국 시간
  const ymd = d.toISOString().slice(2, 10).replace(/-/g, '');
  const chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  let r = ''; for (let i = 0; i < 4; i++) r += chars[Math.floor(Math.random() * chars.length)];
  return '3D' + ymd + '-' + r;
}

module.exports = async function handler(req, res) {
  if (req.method !== 'POST') return bad(res, 405, 'POST만 받습니다');
  if (!process.env.RESEND_API_KEY || !process.env.ORDER_FROM) return bad(res, 503, '접수 서버가 아직 준비되지 않았습니다');

  const ip = (req.headers['x-forwarded-for'] || '').split(',')[0] || 'x', now = Date.now();
  const list = (hits.get(ip) || []).filter(t => now - t < 3600 * 1000);
  if (list.length >= 5) return bad(res, 429, '잠시 뒤 다시 신청해 주세요');

  const b = req.body || {};
  const name = clean(b.name, 20), email = clean(b.email, 80), area = parseFloat(b.area);
  let styles = Array.isArray(b.styles) ? b.styles : (b.style && +b.plan !== 1 ? [b.style] : []);
  styles = STYLES.filter(s => styles.includes(s)); // 정해진 순서로, 중복·이상한 값 제거
  const total = priceOf(styles.length);
  if (!name) return bad(res, 400, '이름을 적어 주세요');
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return bad(res, 400, '이메일을 확인해 주세요');
  if (!(area > 10 && area < 400)) return bad(res, 400, '전용면적을 확인해 주세요');
  if (b.agree !== true) return bad(res, 400, '확인 항목에 동의해 주세요');
  if (typeof b.image !== 'string' || !/^image\/(jpeg|png)$/.test(b.mime || '')) return bad(res, 400, '평면도 이미지를 올려 주세요');
  if (b.image.length * 0.75 > MAX_BYTES) return bad(res, 413, '평면도 이미지가 너무 큽니다');
  if (b.image.length < 2000) return bad(res, 400, '평면도 이미지를 다시 올려 주세요');

  const id = orderId();
  const subject = '3D 집들이 신청 - ' + name + ' · ' + area + '㎡ [' + id + ']';
  const text = [
    '신청번호: ' + id,
    '이름(입금자명): ' + name,
    '결과물 받을 이메일: ' + email,
    '전용면적: ' + area + '㎡',
    '구성: 빈 집' + (styles.length ? ' + 스타일 ' + styles.length + '가지 (' + styles.join(', ') + ')' : ' 3D만'),
    '입금 금액: ' + won(total),
    '접수 시각(한국): ' + new Date(now + 9 * 3600 * 1000).toISOString().slice(0, 16).replace('T', ' '),
    '',
    '※ 평면도 이미지는 첨부 파일로 들어 있습니다(사이트 신청서에서 필수로 받음).'
  ].join('\n');

  try {
    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { 'content-type': 'application/json', authorization: 'Bearer ' + process.env.RESEND_API_KEY },
      body: JSON.stringify({
        from: process.env.ORDER_FROM,
        to: [process.env.ORDER_TO || 'seodangdog81@gmail.com'],
        reply_to: email,
        subject, text,
        attachments: [{ filename: id + '-floorplan.' + (b.mime === 'image/png' ? 'png' : 'jpg'), content: b.image }]
      })
    });
    if (!r.ok) return bad(res, 502, '접수 메일을 보내지 못했습니다. 잠시 뒤 다시 시도해 주세요');
  } catch (e) {
    return bad(res, 502, '접수 메일을 보내지 못했습니다. 잠시 뒤 다시 시도해 주세요');
  }
  hits.set(ip, list.concat(now));
  res.status(200).json({ id, total, name, styles });
};
