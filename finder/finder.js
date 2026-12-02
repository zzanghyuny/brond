/* 브동산 맞춤단지 찾기 (시범) — 점수 계산은 모두 이 브라우저에서 한다.
   데이터: /finder/data.json (scripts/finder/score.py --web). 각 단지·평형의 세부 점수(sub, 0~100)는 미리 계산돼 있고,
   여기서는 ① 조건으로 거르고 ② 아이 단계에 따라 학교·육아 점수를 묶고 ③ 우선순위 가중치로 합친다. */
(function () {
  'use strict';

  var ITEMS = [
    ['price', '가격 매력'],
    ['school', '학교·육아'],
    ['transit', '교통·인프라'],
    ['life', '생활']
  ];
  var RANK_W = [0.45, 0.30, 0.15];   // 1·2·3순위
  var REST_W = 0.10;                 // 고르지 않은 항목
  // 학교·육아 안에서 아이 단계별 비중(초등학교 거리 · 학급당 학생 수 · 중학교 거리 · 학원 수)
  var SCHOOL_W = {
    none: { elem: 0.35, cls: 0.15, mid: 0.25, acad: 0.25 },
    pre:  { elem: 0.50, cls: 0.20, mid: 0.10, acad: 0.20 },
    elem: { elem: 0.45, cls: 0.15, mid: 0.15, acad: 0.25 },
    teen: { elem: 0.05, cls: 0.05, mid: 0.40, acad: 0.50 }
  };
  var DEF_PRI = ['school', 'transit', 'price'];

  var $ = function (id) { return document.getElementById(id); };
  var DATA = null;

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function eok(man) {                       // 만원 → '12.3억'
    if (man == null) return '—';
    var e = man / 10000;
    return (e >= 10 ? e.toFixed(1) : e.toFixed(2)).replace(/\.?0+$/, '') + '억';
  }
  function ym(s) { return s ? s.slice(0, 4) + '.' + s.slice(4, 6) : ''; }
  function dist(m) {
    if (m == null) return '—';
    return m >= 1000 ? (m / 1000).toFixed(1) + 'km' : Math.round(m / 10) * 10 + 'm';
  }
  function pct(x, sign) {
    if (x == null) return '—';
    return (sign && x > 0 ? '+' : '') + x.toFixed(1) + '%';
  }
  function shortRegion(r) { return r.replace(/^서울특별시 |^경기도 /, ''); }
  function place(r) {                       // 동 이름이 있으면 동, 없으면 도로명('서울특별시 강동구 풍성로' → '풍성로')
    if (r.dong) return r.dong;
    var t = String(r.addr || '').replace(/^\S+\s+\S+\s*/, '').trim();
    return t.split(/\s+/)[0] || '';
  }

  // 세부 점수 묶기 — 값이 없는 세부 항목은 빼고 남은 비중으로 다시 나눈다(지어내지 않는다)
  function blend(parts) {
    var s = 0, w = 0;
    parts.forEach(function (p) { if (p[0] != null) { s += p[0] * p[1]; w += p[1]; } });
    return w ? s / w : null;
  }
  function itemScores(r, kid) {
    var u = r.sub || {};
    var sw = SCHOOL_W[kid] || SCHOOL_W.elem;
    return {
      price: u.under == null ? null : blend([[u.under, 0.7], [u.turn, 0.3]]),
      school: blend([[u.elem, sw.elem], [u['class'], sw.cls], [u.mid, sw.mid], [u.acad, sw.acad]]),
      transit: blend([[u.station, 0.7], [u.lines, 0.3]]),
      life: blend([[u.hosp, 1]])
    };
  }
  function weights(pri) {
    var w = {};
    ITEMS.forEach(function (it) { w[it[0]] = REST_W; });
    pri.forEach(function (k, i) { if (k) w[k] = RANK_W[i]; });
    return w;
  }
  function total(sc, w) {
    var s = 0, tw = 0;
    ITEMS.forEach(function (it) {
      var k = it[0];
      if (sc[k] != null) { s += sc[k] * w[k]; tw += w[k]; }
    });
    return tw ? s / tw : null;
  }

  function readForm() {
    var rg = [].slice.call(document.querySelectorAll('input[name=rg]:checked')).map(function (x) { return x.value; });
    var v = function (n) { var x = document.querySelector('input[name=' + n + ']:checked'); return x ? x.value : null; };
    var pri = [$('p1').value, $('p2').value, $('p3').value];
    var seen = {};
    pri = pri.map(function (k) { if (!k || seen[k]) return ''; seen[k] = 1; return k; });
    return {
      regions: rg, band: v('band'), age: +v('age'), kid: v('kid'),
      budget: parseFloat($('budget').value), pri: pri
    };
  }

  function run() {
    if (!DATA) return;
    var q = readForm();
    var out = $('out');
    if (!q.regions.length) { out.innerHTML = '<div class="fd-empty">지역을 한 곳 이상 골라 주세요.</div>'; return; }
    if (!(q.budget > 0)) { out.innerHTML = '<div class="fd-empty">예산을 억 원 단위로 넣어 주세요.</div>'; return; }
    var thisYear = +DATA.as_of.slice(0, 4);
    var cap = q.budget * 10000;
    var pool = DATA.rows.filter(function (r) {
      return q.regions.indexOf(r.region) >= 0 && r.band === q.band &&
        (q.age >= 99 || (r.built_year && thisYear - r.built_year <= q.age));
    });
    var inBudget = pool.filter(function (r) { return r.kb_man != null && r.kb_man <= cap; });
    var w = weights(q.pri);
    inBudget.forEach(function (r) {
      r._sc = itemScores(r, q.kid);
      r._t = total(r._sc, w);
    });
    inBudget.sort(function (a, b) { return (b._t - a._t) || (a.kb_man - b.kb_man); });
    var top = inBudget.slice(0, 5);

    var html = '';
    html += '<div class="fd-sum"><b>' + inBudget.length + '곳</b>이 조건에 맞습니다' +
      (inBudget.length > 5 ? ' — 그중 점수가 높은 5곳' : '') + '. ' +
      '<span class="fd-mute">' + q.regions.map(shortRegion).join('·') + ' · 전용 ' + q.band + '㎡ · KB시세 ' + q.budget + '억 이하' +
      (q.age < 99 ? ' · 준공 ' + q.age + '년 이내' : '') + '</span></div>';
    if (!top.length) {
      var cheapest = pool.filter(function (r) { return r.kb_man != null; }).sort(function (a, b) { return a.kb_man - b.kb_man; })[0];
      html += '<div class="fd-empty">예산 안에 맞는 단지가 없습니다.' +
        (cheapest ? ' 같은 조건에서 KB시세가 가장 낮은 곳은 ' + esc(cheapest.name) + ' ' + eok(cheapest.kb_man) + '입니다.' : '') +
        ' 예산이나 연식 조건을 넓혀 보세요.</div>';
    }
    top.forEach(function (r, i) { html += card(r, i + 1, q); });
    html += noPriceBox(q);
    out.innerHTML = html;
    out.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function bar(label, v, note) {
    var on = v != null;
    return '<div class="bar"><div class="b-top">' + label + '<em>' + (on ? Math.round(v) + '점' : '판단 보류') + '</em></div>' +
      '<div class="b-track"><div class="b-fill" style="width:' + (on ? Math.max(2, Math.round(v)) : 0) + '%"></div></div>' +
      (note ? '<div class="b-note">' + note + '</div>' : '') + '</div>';
  }

  function card(r, n, q) {
    var f = r.features || {}, sc = r._sc;
    var st = f.station, el = f.elem, md = f.mid, hg = f.hospital_general;
    var lines = (f.lines_1km || []).map(function (l) { return l.replace(/^서울-/, ''); });
    var priceNote;
    if (r.underrise == null) {
      priceNote = r.price_flag === '판단 이력 부족' ? 'KB시세 이력이 1년이 안 돼 가격 매력은 빼고 비교했어요.' : '';
    } else {
      var bits = [];
      if (r.yoy_pct != null) bits.push('1년 ' + pct(r.yoy_pct, true));
      if (r.recovery_pct != null) bits.push('2021~22 고점의 ' + r.recovery_pct.toFixed(0) + '%');
      priceNote = bits.join(' · ') + ' → 주변보다 ' + (r.underrise > 0 ? Math.abs(r.underrise).toFixed(1) + '%p 덜 올랐어요' :
        r.underrise < 0 ? Math.abs(r.underrise).toFixed(1) + '%p 더 올랐어요' : '비슷해요') +
        (r.active != null ? (r.active ? ', 거래는 활발한 편' : ', 거래는 뜸한 편') : '');
      if (r.price_flag) priceNote += ' <span class="fd-flag">' + esc(r.price_flag) + '</span>';
    }
    var schoolNote = [];
    if (el) schoolNote.push(esc(el.name.replace(/^서울/, '')) + ' ' + dist(el.m) + (el.by_zone ? '(학구 안)' : '(가장 가까운 곳)') +
      (el.class_size ? ', 학급당 ' + Math.round(el.class_size) + '명' : ''));
    if (md) schoolNote.push('중학교 ' + esc(md.name.replace(/^서울/, '')) + ' ' + dist(md.m));
    if (f.academies_1km != null) schoolNote.push('1km 안 학원 ' + f.academies_1km + '곳');
    var transitNote = st ? esc(st.name) + '역 ' + dist(st.m) + (lines.length ? ' · 1km 안 ' + lines.join('·') : ' · 1km 안 노선 없음') : '';
    var lifeNote = hg ? '종합병원 ' + esc(hg.name) + ' ' + dist(hg.m) + ' <span class="fd-mute">(대형마트·공원은 다음 단계에 반영)</span>' : '';

    return '<article class="fd-card">' +
      '<div class="fd-head"><span class="fd-rank">' + n + '</span><div class="fd-title">' +
      '<h3>' + esc(r.name) + '</h3>' +
      '<p class="fd-meta">' + shortRegion(r.region) + (place(r) ? ' ' + esc(place(r)) : '') + ' · ' + (r.built_year ? r.built_year + '년 준공' : '준공연도 확인 필요') +
      ' · ' + (r.households ? r.households.toLocaleString() + '세대' : '') + '</p></div>' +
      '<div class="fd-score"><b>' + (r._t == null ? '—' : Math.round(r._t)) + '</b><span>맞춤 점수</span></div></div>' +
      '<div class="fd-price"><span class="k">KB시세</span><b>' + eok(r.kb_man) + '</b>' +
      '<span class="fd-mute">전용 ' + (r.type_excl ? r.type_excl.toFixed(2).replace(/\.?0+$/, '') : r.band) + '㎡ · ' + ym(r.kb_ym) + ' 기준</span></div>' +
      '<div class="bars">' +
      bar('가격 매력', sc.price, priceNote) +
      bar('학교·육아', sc.school, schoolNote.join(' · ')) +
      bar('교통·인프라', sc.transit, transitNote) +
      bar('생활', sc.life, lifeNote) +
      '</div></article>';
  }

  function noPriceBox(q) {
    var list = (DATA.no_kb_price || []).filter(function (g) { return q.regions.indexOf(g.region) >= 0; });
    if (!list.length) return '';
    list.sort(function (a, b) { return String(b.built || '').localeCompare(String(a.built || '')); });
    return '<details class="fd-nokb"><summary>아직 KB시세가 없는 단지 ' + list.length + '곳 — 순위에서 뺐어요</summary>' +
      '<p class="fd-mute">시세를 확인할 수 없어 예산 안인지 판단하지 못한 단지입니다. KB시세가 생기면 다음 갱신 때 자동으로 순위에 들어갑니다.</p><ul>' +
      list.map(function (g) {
        var b = String(g.built || '');
        return '<li><b>' + esc(g.name) + '</b> <span class="fd-mute">' + shortRegion(g.region) +
          (b ? ' · ' + b.slice(0, 4) + '.' + b.slice(4, 6) + ' 준공' : '') +
          (g.households ? ' · ' + g.households.toLocaleString() + '세대' : '') + ' · ' + esc(g.reason) + '</span></li>';
      }).join('') + '</ul></details>';
  }

  function fillPri() {
    ['p1', 'p2', 'p3'].forEach(function (id, i) {
      var s = $(id);
      s.innerHTML = '<option value="">' + (i + 1) + '순위 — 고르지 않음</option>' +
        ITEMS.map(function (it) { return '<option value="' + it[0] + '">' + (i + 1) + '순위 · ' + it[1] + '</option>'; }).join('');
      s.value = DEF_PRI[i];
    });
  }

  function init() {
    fillPri();
    $('go').addEventListener('click', run);
    fetch('/finder/data.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (d) {
      DATA = d;
      $('asof').textContent = 'KB시세 ' + ym(d.kb_ym) + ' 기준 · 거래량 ' + ym(d.turnover_months[0]) + '~' + ym(d.turnover_months[1]) +
        ' · ' + d.rows.length + '개 단지·평형';
      var osm = d.rows.some(function (r) { return r.features && r.features.station && r.features.station.src === 'OSM'; });
      if (osm) $('src').textContent += ' · 일부 역 위치 © OpenStreetMap contributors';
    }).catch(function () {
      $('asof').textContent = '자료를 불러오지 못했습니다. 잠시 뒤 다시 열어 주세요.';
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
