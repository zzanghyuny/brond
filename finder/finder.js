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

  function rank(q, cap) {
    var thisYear = +DATA.as_of.slice(0, 4);
    var pool = DATA.rows.filter(function (r) {
      return q.regions.indexOf(r.region) >= 0 && r.band === q.band &&
        (q.age >= 99 || (r.built_year && thisYear - r.built_year <= q.age));
    });
    var w = weights(q.pri);
    var list = pool.filter(function (r) { return r.kb_man != null && r.kb_man <= cap; }).map(function (r) {
      var sc = itemScores(r, q.kid);
      return { r: r, sc: sc, t: total(sc, w) };
    });
    list.sort(function (a, b) { return (b.t - a.t) || (a.r.kb_man - b.r.kb_man); });
    return { pool: pool, list: list, w: w };
  }

  function run() {
    if (!DATA) return;
    var q = readForm();
    var out = $('out');
    if (!q.regions.length) { out.innerHTML = '<div class="fd-empty">지역을 한 곳 이상 골라 주세요.</div>'; return; }
    if (!(q.budget > 0)) { out.innerHTML = '<div class="fd-empty">예산을 억 원 단위로 넣어 주세요.</div>'; return; }
    var res = rank(q, q.budget * 10000);
    var top = res.list.slice(0, 5);

    var html = '';
    html += '<div class="fd-sum"><b>' + res.list.length + '곳</b>이 조건에 맞습니다' +
      (res.list.length > 5 ? ' — 그중 점수가 높은 5곳' : '') + '. ' +
      '<span class="fd-mute">' + q.regions.map(shortRegion).join('·') + ' · 전용 ' + q.band + '㎡ · KB시세 ' + q.budget + '억 이하' +
      (q.age < 99 ? ' · 준공 ' + q.age + '년 이내' : '') + '</span></div>';
    if (!top.length) {
      var cheapest = res.pool.filter(function (r) { return r.kb_man != null; }).sort(function (a, b) { return a.kb_man - b.kb_man; })[0];
      html += '<div class="fd-empty">예산 안에 맞는 단지가 없습니다.' +
        (cheapest ? ' 같은 조건에서 KB시세가 가장 낮은 곳은 ' + esc(cheapest.name) + ' ' + eok(cheapest.kb_man) + '입니다.' : '') +
        ' 예산이나 연식 조건을 넓혀 보세요.</div>';
    }
    top.forEach(function (x, i) { html += card(x, i + 1); });
    html += noPriceBox(q);
    html += report(q, res, top);
    out.innerHTML = html;
    var more = $('fdMore');
    if (more) more.addEventListener('click', function () {
      $('fdReport').classList.remove('locked');
      more.parentNode.removeChild(more);
    });
    maps(top);
    out.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function bar(label, v, note) {
    var on = v != null;
    return '<div class="bar"><div class="b-top">' + label + '<em>' + (on ? Math.round(v) + '점' : '판단 보류') + '</em></div>' +
      '<div class="b-track"><div class="b-fill" style="width:' + (on ? Math.max(2, Math.round(v)) : 0) + '%"></div></div>' +
      (note ? '<div class="b-note">' + note + '</div>' : '') + '</div>';
  }

  function card(x, n) {
    var r = x.r, f = r.features || {}, sc = x.sc;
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
      '<div class="fd-score"><b>' + (x.t == null ? '—' : Math.round(x.t)) + '</b><span>맞춤 점수</span></div></div>' +
      '<div class="fd-price"><span class="k">KB시세</span><b>' + eok(r.kb_man) + '</b>' +
      '<span class="fd-mute">전용 ' + (r.type_excl ? r.type_excl.toFixed(2).replace(/\.?0+$/, '') : r.band) + '㎡ · ' + ym(r.kb_ym) + ' 기준</span></div>' +
      mapBlock(r, n) +
      '<div class="bars">' +
      bar('가격 매력', sc.price, priceNote) +
      bar('학교·육아', sc.school, schoolNote.join(' · ')) +
      bar('교통·인프라', sc.transit, transitNote) +
      bar('생활', sc.life, lifeNote) +
      '</div></article>';
  }


  // ---------------------------------------------------------------- 지도(무료: OpenFreeMap 타일 + MapLibre, 키 없음)
  var ML = 'https://cdn.jsdelivr.net/npm/maplibre-gl@5/dist/maplibre-gl';
  var MAP_STYLE = 'https://tiles.openfreemap.org/styles/positron';

  function mapBlock(r, n) {
    if (!r.pos) return '';
    var lat = r.pos[0], lng = r.pos[1];
    var f = r.features || {};
    return '<div class="fd-mapwrap"><div class="fd-map" id="fdMap' + n + '" role="img" aria-label="' + esc(r.name) + ' 위치 지도"></div>' +
      '<div class="fd-maplinks"><span class="fd-legend"><i class="pin s"></i>단지' +
      (f.station && f.station.ll ? '<i class="pin t"></i>역' : '') +
      (f.elem && f.elem.ll ? '<i class="pin e"></i>초등학교' : '') + '</span>' +
      '<a href="https://map.kakao.com/link/roadview/' + lat + ',' + lng + '" target="_blank" rel="noopener">로드뷰로 외관 보기 ↗</a>' +
      '<a href="https://map.kakao.com/link/map/' + encodeURIComponent(r.name) + ',' + lat + ',' + lng + '" target="_blank" rel="noopener">카카오맵 ↗</a>' +
      '</div></div>';
  }

  function loadML(cb) {
    if (window.maplibregl) return cb();
    if (loadML.q) { loadML.q.push(cb); return; }
    loadML.q = [cb];
    var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = ML + '.css'; document.head.appendChild(l);
    var sc = document.createElement('script'); sc.src = ML + '.js'; sc.async = true;
    sc.onload = function () { var q = loadML.q; loadML.q = null; q.forEach(function (f) { f(); }); };
    sc.onerror = function () {
      [].forEach.call(document.querySelectorAll('.fd-map'), function (el) { el.textContent = '지도를 불러오지 못했어요.'; el.className += ' off'; });
    };
    document.head.appendChild(sc);
  }

  function maps(top) {
    if (!top.length) return;
    loadML(function () {
      var draw = function (el) {
        var x = top[+el.getAttribute('data-i')];
        if (x && !el.getAttribute('data-done')) { el.setAttribute('data-done', '1'); drawMap(el, x.r); }
      };
      top.forEach(function (x, i) { var el = $('fdMap' + (i + 1)); if (el) el.setAttribute('data-i', i); });
      var els = [].slice.call(document.querySelectorAll('.fd-map[data-i]'));
      if ('IntersectionObserver' in window) {
        var io = new IntersectionObserver(function (es) {
          es.forEach(function (e) { if (e.isIntersecting) { draw(e.target); io.unobserve(e.target); } });
        }, { rootMargin: '200px' });
        els.forEach(function (el) { io.observe(el); });
      } else els.forEach(draw);
    });
  }

  function drawMap(el, r) {
    var f = r.features || {};
    var here = [r.pos[1], r.pos[0]];
    var map = new maplibregl.Map({
      container: el, style: MAP_STYLE, center: here, zoom: 15.2, attributionControl: { compact: true },
      cooperativeGestures: true, dragRotate: false, pitchWithRotate: false,
      localIdeographFontFamily: "'Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',sans-serif",
      locale: {
        'CooperativeGesturesHandler.WindowsHelpText': 'Ctrl 키를 누른 채 스크롤하면 확대돼요',
        'CooperativeGesturesHandler.MacHelpText': '⌘ 키를 누른 채 스크롤하면 확대돼요',
        'CooperativeGesturesHandler.MobileHelpText': '두 손가락으로 움직여 주세요'
      }
    });
    var b = new maplibregl.LngLatBounds(here, here);
    var pin = function (ll, cls, title, label) {
      var d = document.createElement('div');
      d.className = 'fd-mk ' + cls; d.title = title;
      d.innerHTML = '<i class="pin ' + cls + '"></i>' + (label ? '<span>' + esc(label) + '</span>' : '');
      new maplibregl.Marker({ element: d, anchor: 'left', offset: [-7, 0] }).setLngLat([ll[1], ll[0]]).addTo(map);
    };
    if (f.elem && f.elem.ll) { pin(f.elem.ll, 'e', f.elem.name, f.elem.name.replace(/^서울/, '').replace(/등학교$/, '')); if (f.elem.m <= 1600) b.extend([f.elem.ll[1], f.elem.ll[0]]); }
    if (f.station && f.station.ll) { pin(f.station.ll, 't', f.station.name + '역', f.station.name + '역'); if (f.station.m <= 1800) b.extend([f.station.ll[1], f.station.ll[0]]); }
    pin(r.pos, 's', r.name, r.name);
    map.fitBounds(b, { padding: { top: 34, bottom: 34, left: 28, right: 120 }, maxZoom: 15.8, duration: 0 });
    map.on('load', function () {
      var at = el.querySelector('.maplibregl-ctrl-attrib');
      if (at) at.classList.remove('maplibregl-compact-show');
      // 지도 글자를 한국어 이름으로
      (map.getStyle().layers || []).forEach(function (l) {
        if (l.type === 'symbol' && l.layout && l.layout['text-field']) {
          try { map.setLayoutProperty(l.id, 'text-field', ['coalesce', ['get', 'name:ko'], ['get', 'name']]); } catch (e) { /* 그대로 둔다 */ }
        }
      });
    });
  }

  // ---------------------------------------------------------------- 약식 리포트(아래쪽은 흐리게, '전체 보기'로 펼침)
  var SUB = {
    station: ['역', function (f) { return f.station ? f.station.name + '역 ' + dist(f.station.m) : ''; }],
    lines: ['노선', function (f) { return '1km 안 노선 ' + (f.lines_1km || []).length + '개'; }],
    elem: ['초등학교', function (f) { return f.elem ? f.elem.name.replace(/^서울/, '') + ' ' + dist(f.elem.m) + (f.elem.by_zone ? '(학구 안)' : '') : ''; }],
    'class': ['학급 규모', function (f) { return f.elem && f.elem.class_size ? '학급당 ' + Math.round(f.elem.class_size) + '명' : ''; }],
    mid: ['중학교', function (f) { return f.mid ? f.mid.name.replace(/^서울/, '') + ' ' + dist(f.mid.m) : ''; }],
    acad: ['학원가', function (f) { return f.academies_1km != null ? '1km 안 학원 ' + f.academies_1km + '곳' : ''; }],
    hosp: ['종합병원', function (f) { return f.hospital_general ? f.hospital_general.name + ' ' + dist(f.hospital_general.m) : ''; }],
    under: ['가격 흐름', function (f, r) { return r.underrise == null ? '' : '주변보다 ' + Math.abs(r.underrise).toFixed(1) + '%p ' + (r.underrise >= 0 ? '덜 오름' : '더 오름'); }],
    turn: ['거래', function (f, r) { return r.turnover_6m_pct != null ? '6개월 회전율 ' + r.turnover_6m_pct.toFixed(1) + '%' : ''; }]
  };
  var ITEM_NAME = { price: '가격 매력', school: '학교·육아', transit: '교통·인프라', life: '생활' };
  var KID_NAME = { none: '아이 없음·계획 중', pre: '미취학', elem: '초등학생', teen: '중·고등학생' };

  function pros(r) {
    var u = r.sub || {}, f = r.features || {};
    var arr = Object.keys(SUB).filter(function (k) { return u[k] != null; })
      .map(function (k) { return { k: k, v: u[k], txt: SUB[k][1](f, r) }; })
      .filter(function (o) { return o.txt; });
    arr.sort(function (a, b) { return b.v - a.v; });
    var good = arr.filter(function (o) { return o.v >= 70; }).slice(0, 2);
    var bad = arr.filter(function (o) { return o.v <= 45; }).slice(-1);
    return { good: good, bad: bad };
  }

  function report(q, res, top) {
    if (!top.length) return '';
    var w = res.w, h = '';
    var pri = q.pri.filter(Boolean).map(function (k, i) { return (i + 1) + '순위 ' + ITEM_NAME[k] + ' ' + Math.round(w[k] * 100) + '%'; });
    h += '<div class="fd-report locked" id="fdReport"><div class="rp-head"><span class="rp-k">맞춤 분석 리포트 · 약식</span>' +
      '<h2>' + q.regions.map(shortRegion).join('·') + ' <span class="nw">전용 ' + q.band + '㎡,</span> <span class="nw">' + q.budget + '억 이하</span>에서 고른 ' + top.length + '곳</h2>' +
      '<p class="fd-mute">' + KID_NAME[q.kid] + ' 가족 기준 · KB시세 ' + ym(DATA.kb_ym) + ' · 만든 날 ' + DATA.as_of + '</p></div>';

    // 1. 한눈에
    h += '<h3>1. 한눈에 보기</h3><div class="rp-tbl"><table class="tbl"><thead><tr><th>순위·단지</th><th class="n">맞춤</th>' +
      '<th class="n">가격</th><th class="n">학교</th><th class="n">교통</th><th class="n">생활</th></tr></thead><tbody>' +
      top.map(function (x, i) {
        var s = x.sc, c = function (v) { return '<td class="n">' + (v == null ? '—' : Math.round(v)) + '</td>'; };
        return '<tr><td>' + (i + 1) + '. ' + esc(x.r.name) + '<br><span class="fd-mute">KB ' + eok(x.r.kb_man) + '</span></td><td class="n"><b>' + Math.round(x.t) + '</b></td>' +
          c(s.price) + c(s.school) + c(s.transit) + c(s.life) + '</tr>';
      }).join('') + '</tbody></table></div>';

    // 2. 이렇게 골랐어요
    h += '<h3>2. 이렇게 골랐어요</h3><p>' + res.pool.length + '개 단지·평형 가운데 KB시세가 예산 안인 ' + res.list.length + '곳을 비교했습니다. ' +
      '점수 비중은 ' + (pri.length ? pri.join(', ') : '네 항목 같은 비중') + ', 고르지 않은 항목은 각 10%입니다. ' +
      '학교·육아 점수는 ' + KID_NAME[q.kid] + ' 기준으로 ' +
      ({ none: '초등학교·중학교·학원을 고르게', pre: '집 가까운 초등학교와 학급 규모를 무겁게', elem: '초등학교 거리와 학원가를 무겁게', teen: '중학교 거리와 학원가를 무겁게' })[q.kid] +
      ' 봤습니다.</p>';

    // 3. 1위는 왜 1위인가
    if (top.length > 1) {
      var a = top[0], b2 = top[1], diffs = [];
      ITEMS.forEach(function (it) {
        var k = it[0];
        if (a.sc[k] != null && b2.sc[k] != null) diffs.push({ k: k, d: a.sc[k] - b2.sc[k], c: w[k] * (a.sc[k] - b2.sc[k]) });
      });
      diffs.sort(function (x, y) { return y.c - x.c; });
      var win = diffs[0], lose = diffs.slice().sort(function (x, y) { return x.d - y.d; })[0];
      h += '<h3>3. 1위는 왜 1위인가</h3><p><b>' + esc(a.r.name) + '</b>(' + Math.round(a.t) + '점)는 <b>' + esc(b2.r.name) + '</b>(' + Math.round(b2.t) + '점)보다 ' +
        (win && win.d > 0 ? '<b>' + ITEM_NAME[win.k] + '</b>에서 ' + Math.round(a.sc[win.k]) + '점 대 ' + Math.round(b2.sc[win.k]) + '점으로 앞섰습니다. ' : '여러 항목에서 조금씩 앞섰습니다. ') +
        (lose && lose.d < 0 ? ITEM_NAME[lose.k] + '은 ' + esc(b2.r.name) + '가 ' + Math.round(b2.sc[lose.k]) + '점으로 더 높지만, 우선순위 비중이 ' + Math.round(w[lose.k] * 100) + '%라 순위를 바꾸지는 못했습니다.' : '') +
        '</p>';
    }

    // 4. 단지별 한 줄 평
    h += '<h3>4. 단지별 강점과 아쉬운 점</h3><ul class="rp-list">' + top.map(function (x, i) {
      var p = pros(x.r);
      return '<li><b>' + (i + 1) + '. ' + esc(x.r.name) + '</b> — ' +
        (p.good.length ? '강점: ' + p.good.map(function (o) { return o.txt; }).join(', ') : '뚜렷하게 앞서는 항목은 없음') +
        (p.bad.length ? ' / 아쉬운 점: ' + p.bad.map(function (o) { return o.txt; }).join(', ') : ' / 크게 아쉬운 항목 없음') + '</li>';
    }).join('') + '</ul>';

    // 5. 가격 흐름
    h += '<h3>5. 가격 흐름 — 주변 비슷한 단지와 비교</h3><div class="rp-tbl"><table class="tbl"><thead><tr><th>단지</th><th class="n">1년</th><th class="n">주변 1년</th>' +
      '<th class="n">고점 대비</th><th class="n">회전율</th></tr></thead><tbody>' +
      top.map(function (x) {
        var r = x.r;
        return '<tr><td>' + esc(r.name) + (r.price_flag ? ' <span class="fd-flag">' + esc(r.price_flag) + '</span>' : '') + '</td>' +
          '<td class="n">' + pct(r.yoy_pct, true) + '</td><td class="n">' + pct(r.yoy_pct_peer_avg, true) + '</td>' +
          '<td class="n">' + (r.recovery_pct != null ? r.recovery_pct.toFixed(0) + '%' : '—') + '</td>' +
          '<td class="n">' + (r.turnover_6m_pct != null ? r.turnover_6m_pct.toFixed(1) + '%' : '—') + '</td></tr>';
      }).join('') + '</tbody></table></div>' +
      '<p class="fd-mute">1년은 KB시세 1년 상승률, 고점 대비는 2021~22년 최고 KB시세 대비 지금 시세입니다. 주변은 같은 평형·연식 ±7년·1.2km 안 단지(3곳이 안 되면 같은 구·시) 평균, 회전율은 최근 6개월 거래량 ÷ 세대수입니다.</p>';

    // 6. 예산을 1억 바꾸면
    var up = rank(q, (q.budget + 1) * 10000).list.slice(0, 5), down = rank(q, Math.max(0, q.budget - 1) * 10000).list.slice(0, 5);
    var names = top.map(function (x) { return x.r.kb_no + x.r.band; });
    var newIn = up.filter(function (x) { return names.indexOf(x.r.kb_no + x.r.band) < 0; });
    var stay = down.filter(function (x) { return names.indexOf(x.r.kb_no + x.r.band) >= 0; });
    h += '<h3>6. 예산을 1억 바꾸면</h3><ul class="rp-list">' +
      '<li><b>' + (q.budget + 1) + '억</b>으로 늘리면 ' + (newIn.length ? '새로 들어오는 단지: ' + newIn.map(function (x) { return esc(x.r.name) + '(' + Math.round(x.t) + '점, ' + eok(x.r.kb_man) + ')'; }).join(', ') : '상위 5곳은 그대로입니다.') + '</li>' +
      '<li><b>' + Math.max(0, q.budget - 1) + '억</b>으로 줄여도 남는 단지: ' + (stay.length ? stay.map(function (x) { return esc(x.r.name); }).join(', ') : '없습니다.') + '</li></ul>';

    // 7. 확인하세요
    h += '<h3>7. 계약 전에 꼭 확인하세요</h3><ul class="rp-list">' +
      '<li>거리는 직선거리라 실제 걷는 길은 1.2~1.4배쯤 깁니다. 지도와 로드뷰로 길을 한 번 따라가 보세요.</li>' +
      '<li>초등학교는 학구도 기준 추정입니다. 실제 배정은 관할 교육지원청에 확인하세요.</li>' +
      '<li>KB시세는 ' + ym(DATA.kb_ym) + ' 기준 일반거래가입니다. 층·향·동에 따라 실제 가격은 다릅니다.</li>' +
      '<li>점수는 브동산 기준으로 낸 참고값이며 투자 권유가 아닙니다.</li></ul>';
    h += '</div><button type="button" class="fd-more" id="fdMore">리포트 전체 보기</button>';
    return h;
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
    (window.FINDER_DATA ? Promise.resolve(window.FINDER_DATA) : fetch('/finder/data.json', { cache: 'no-cache' }).then(function (r) { return r.json(); })).then(function (d) {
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
