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
  // 유료 리포트(2026.12.3 Paul: 4,900원, 결제·발송은 3D 집들이와 같은 방식 — 계좌이체 → 입금 확인 → 메일)
  var PAY = { price: 4900, acct: '국민은행 59190101200577 (예금주 김혜인)', hours: 24, endpoint: '/api/finder-order' };
  // 샘플 리포트 조건(누구나 전체를 볼 수 있는 예시)
  var SAMPLE = { regions: ['서울특별시 강동구', '서울특별시 송파구', '경기도 하남시'], band: '84', budget: 13, age: 99, kid: 'elem', pri: ['school', 'transit', 'price'] };
  var MODE = 'free';        // free: 앞부분만 · sample: 샘플 전체 · order: 구매자용 전체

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
  function isSeoul(r) { return /^서울특별시 /.test(r); }
  function regionLabel(rs) {                // 고른 지역을 짧게: 서울 전체 / 강동구·송파구 / 강남구·서초구·송파구 외 4곳
    var seoul = rs.filter(isSeoul), etc = rs.filter(function (r) { return !isSeoul(r); });
    var parts = [];
    if (seoul.length === SEOUL_GU.length) parts.push('서울 전체(' + seoul.length + '개 구)');
    else if (seoul.length > 4) parts.push(seoul.slice(0, 3).map(shortRegion).join('·') + ' 외 ' + (seoul.length - 3) + '곳');
    else seoul.forEach(function (r) { parts.push(shortRegion(r)); });
    etc.forEach(function (r) { parts.push(shortRegion(r)); });
    return parts.join('·');
  }
  var SEOUL_GU = ['강남구', '강동구', '강북구', '강서구', '관악구', '광진구', '구로구', '금천구', '노원구', '도봉구', '동대문구', '동작구', '마포구',
    '서대문구', '서초구', '성동구', '성북구', '송파구', '양천구', '영등포구', '용산구', '은평구', '종로구', '중구', '중랑구'];
  function buildRegions(d) {                // 자료에 실제로 들어 있는 지역만 고르게 하고, 준비 중인 지역은 따로 밝힌다
    var have = {}, cnt = {};
    d.rows.forEach(function (r) { have[r.region] = 1; cnt[r.region] = (cnt[r.region] || 0) + 1; });
    var seoul = SEOUL_GU.map(function (g) { return '서울특별시 ' + g; });
    var seoulOk = seoul.filter(function (r) { return have[r]; }), seoulWait = seoul.filter(function (r) { return !have[r]; });
    var etc = Object.keys(have).filter(function (r) { return !isSeoul(r); }).sort();
    function box(r, on) { return '<label><input type="checkbox" name="rg" value="' + r + '"' + (on ? ' checked' : '') + '>' + shortRegion(r) + '</label>'; }
    var h = '';
    if (seoulOk.length) {
      h += '<div class="fd-rg-head"><b>서울특별시</b> <span class="fd-mute">' + seoulOk.length + '개 구</span>' +
        '<button type="button" class="fd-rg-btn" data-rg="all">전체 선택</button><button type="button" class="fd-rg-btn" data-rg="none">모두 해제</button></div>' +
        '<div class="seg">' + seoulOk.map(function (r) { return box(r, true); }).join('') + '</div>';
    }
    if (etc.length) h += '<div class="fd-rg-head"><b>경기도</b> <span class="fd-mute">시범</span></div><div class="seg">' + etc.map(function (r) { return box(r, false); }).join('') + '</div>';
    $('regions').innerHTML = h;
    $('regions').addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('.fd-rg-btn') : null; if (!b) return;
      var on = b.getAttribute('data-rg') === 'all';
      [].forEach.call(document.querySelectorAll('input[name=rg]'), function (x) { if (isSeoul(x.value)) x.checked = on; });
    });
    var parts = [];
    if (seoulOk.length) parts.push(seoulOk.length === 25 ? '서울특별시 전체(25개 구)' : '서울특별시 ' + seoulOk.length + '개 구(' + seoulOk.map(shortRegion).join('·') + ')');
    if (etc.length) parts.push('경기도 ' + etc.map(shortRegion).join('·'));
    var wait = (seoulWait.length ? '서울 나머지 ' + seoulWait.length + '개 구, ' : '') + '그 밖의 경기·인천·광역시 등';
    $('coverBadge').textContent = '시범 운영 · 이용 가능 지역: ' + parts.join(' + ');
    $('coverNote').textContent = '지금은 ' + parts.join(' + ') + ' 아파트만 볼 수 있어요. ' + wait + ' 지역은 준비 중이며, 전국으로 넓힐 때까지 이 안내를 계속 표시합니다.';
  }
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

  function applyCond(c) {
    [].forEach.call(document.querySelectorAll('input[name=rg]'), function (x) { x.checked = c.regions.indexOf(x.value) >= 0; });
    var set = function (n, val) { var x = document.querySelector('input[name=' + n + '][value="' + val + '"]'); if (x) x.checked = true; };
    set('band', c.band); set('age', String(c.age)); set('kid', c.kid);
    $('budget').value = c.budget;
    ['p1', 'p2', 'p3'].forEach(function (id, i) { $(id).value = c.pri[i] || ''; });
  }
  function sameCond(a, b) {
    var k = function (c) { return [c.regions.slice().sort().join(','), c.band, +c.budget, +c.age, c.kid, c.pri.join(',')].join('|'); };
    return k(a) === k(b);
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

  function run(ev) {
    if (!DATA) return;
    var q = readForm();
    if (MODE !== 'order') MODE = sameCond(q, SAMPLE) && (MODE === 'sample' || /[?&]sample=1/.test(location.search)) ? 'sample' : 'free';
    var out = $('out');
    if (!q.regions.length) { out.innerHTML = '<div class="fd-empty">지역을 한 곳 이상 골라 주세요.</div>'; return; }
    if (!(q.budget > 0)) { out.innerHTML = '<div class="fd-empty">예산을 억 원 단위로 넣어 주세요.</div>'; return; }
    var res = rank(q, q.budget * 10000);
    var top = res.list.slice(0, 5);

    var html = '';
    html += '<div class="fd-sum"><b>' + res.list.length + '곳</b>이 조건에 맞습니다' +
      (res.list.length > 5 ? ' — 그중 점수가 높은 5곳' : '') + '. ' +
      '<span class="fd-mute">' + regionLabel(q.regions) + ' · 전용 ' + q.band + '㎡ · KB시세 ' + q.budget + '억 이하' +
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
    maps(top);
    mountReport(q, res, top);
    if (MODE !== 'order') out.scrollIntoView({ behavior: 'smooth', block: 'start' });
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

  // ---------------------------------------------------------------- 맞춤 분석 리포트(앞부분만 보이고 흐려짐 → '전체 보기')
  // 시각자료는 모두 이 브라우저에서 그린다. 색은 흑백 + 황동(1위), 지도 규칙(역 검정·초등 파랑)만 예외.
  var BRASS = '#C8A45C', BRASS_D = '#7A5C22', INK = '#111', MUTE = '#8a8a8a', HAIR = '#E3E3E3', BLUE = '#2563EB';
  var ITEM_NAME = { price: '가격 매력', school: '학교·육아', transit: '교통·인프라', life: '생활' };
  var ITEM_SHORT = { price: '가격', school: '학교', transit: '교통', life: '생활' };
  var KID_NAME = { none: '아이 없음·계획 중', pre: '미취학', elem: '초등학생', teen: '중·고등학생' };
  var SERIES = null, SERIES_WAIT = [];
  var CHARTS = [];        // [{el, draw(w)}] — 실제 폭에 맞춰 다시 그린다

  function loadSeries(cb) {
    if (SERIES) return cb();
    SERIES_WAIT.push(cb);
    if (SERIES_WAIT.length > 1) return;
    (window.FINDER_SERIES ? Promise.resolve(window.FINDER_SERIES) : fetch('/finder/series.json').then(function (r) { return r.json(); }))
      .then(function (d) { SERIES = d; }).catch(function () { SERIES = {}; })
      .then(function () { var w = SERIES_WAIT; SERIES_WAIT = []; w.forEach(function (f) { f(); }); });
  }
  function chart(id, draw) { CHARTS.push({ id: id, draw: draw }); }
  function drawCharts() {
    CHARTS.forEach(function (c) {
      var el = $(c.id); if (!el) return;
      var w = el.clientWidth; if (!w) return;
      if (el.getAttribute('data-w') == w) return;
      el.setAttribute('data-w', w); el.innerHTML = c.draw(w);
    });
  }
  var RO = ('ResizeObserver' in window) ? new ResizeObserver(function () { drawCharts(); }) : null;

  function sv(w, h, body, label) {
    return '<svg width="' + w + '" height="' + h + '" viewBox="0 0 ' + w + ' ' + h + '" role="img" aria-label="' + esc(label) + '" style="display:block;overflow:visible">' + body + '</svg>';
  }
  function tx(x, y, s, o) {
    o = o || {};
    return '<text x="' + x + '" y="' + y + '" font-size="' + (o.size || 12) + '" fill="' + (o.fill || '#555') + '"' +
      (o.halo ? ' paint-order="stroke" stroke="#fff" stroke-width="3.5" stroke-linejoin="round"' : '') +
      (o.anchor ? ' text-anchor="' + o.anchor + '"' : '') + (o.weight ? ' font-weight="' + o.weight + '"' : '') + '>' + esc(s) + '</text>';
  }
  function heat(v) {                       // 점수 → 황동 단색 농도(밝음→진함)
    if (v == null) return '#f3f3f3';
    var t = Math.max(0, Math.min(1, v / 100)), a = [251, 247, 236], b = [138, 104, 40];
    return 'rgb(' + a.map(function (x, i) { return Math.round(x + (b[i] - x) * t); }).join(',') + ')';
  }
  function badge(n) { return '<span class="rp-n' + (n === 1 ? ' first' : '') + '">' + n + '</span>'; }

  // ① 점수표(열지도)
  function secScore(top) {
    var cells = function (x) {
      return ITEMS.map(function (it) {
        var v = x.sc[it[0]];
        return '<td class="hc" style="background:' + heat(v) + ';color:' + (v != null && v >= 68 ? '#fff' : '#111') + '">' + (v == null ? '—' : Math.round(v)) + '</td>';
      }).join('');
    };
    return '<section class="rp-sec"><h3>① 한눈에 보기 — 항목별 점수</h3>' +
      '<p class="rp-lede">진할수록 점수가 높습니다(100점 만점). 맞춤 점수는 고르신 우선순위 비중으로 합친 값입니다.</p>' +
      '<table class="rp-heat"><thead><tr><th>단지</th><th>맞춤</th>' + ITEMS.map(function (it) { return '<th>' + ITEM_SHORT[it[0]] + '</th>'; }).join('') + '</tr></thead><tbody>' +
      top.map(function (x, i) {
        return '<tr><td class="nm">' + badge(i + 1) + esc(x.r.name) + '<small>KB ' + eok(x.r.kb_man) + '</small></td><td class="tot">' + Math.round(x.t) + '</td>' + cells(x) + '</tr>';
      }).join('') + '</tbody></table></section>';
  }

  // ② 다섯 곳 지도
  function secMap(top) {
    return '<section class="rp-sec"><h3>② 다섯 곳은 어디에 있나</h3><div class="fd-map rp-map" id="fdMapAll"></div>' +
      '<p class="rp-cap">숫자는 순위입니다. 검정 네모는 각 단지에서 가장 가까운 역.</p></section>';
  }
  function drawOverview(top) {
    var el = $('fdMapAll'); if (!el || el.getAttribute('data-done')) return;
    el.setAttribute('data-done', '1');
    loadML(function () {
      var pts = top.filter(function (x) { return x.r.pos; });
      if (!pts.length) return;
      var map = new maplibregl.Map({ container: el, style: MAP_STYLE, center: [pts[0].r.pos[1], pts[0].r.pos[0]], zoom: 13,
        attributionControl: { compact: true }, cooperativeGestures: true, dragRotate: false,
        localIdeographFontFamily: "'Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',sans-serif",
        locale: { 'CooperativeGesturesHandler.WindowsHelpText': 'Ctrl 키를 누른 채 스크롤하면 확대돼요', 'CooperativeGesturesHandler.MacHelpText': '⌘ 키를 누른 채 스크롤하면 확대돼요', 'CooperativeGesturesHandler.MobileHelpText': '두 손가락으로 움직여 주세요' } });
      var b = new maplibregl.LngLatBounds();
      var seen = {};
      pts.forEach(function (x, i) {
        var st = (x.r.features || {}).station;
        if (st && st.ll && !seen[st.name]) {
          seen[st.name] = 1;
          var s = document.createElement('div'); s.className = 'fd-mk t'; s.innerHTML = '<i class="pin t"></i><span>' + esc(st.name) + '역</span>';
          new maplibregl.Marker({ element: s, anchor: 'left', offset: [-7, 0] }).setLngLat([st.ll[1], st.ll[0]]).addTo(map);
        }
      });
      pts.slice().reverse().forEach(function (x) {
        var n = top.indexOf(x) + 1, d = document.createElement('div');
        d.className = 'rp-mk' + (n === 1 ? ' first' : ''); d.textContent = n; d.title = x.r.name;
        new maplibregl.Marker({ element: d }).setLngLat([x.r.pos[1], x.r.pos[0]]).addTo(map);
        b.extend([x.r.pos[1], x.r.pos[0]]);
      });
      map.fitBounds(b, { padding: 50, maxZoom: 15, duration: 0 });
      map.on('load', function () {
        var at = el.querySelector('.maplibregl-ctrl-attrib'); if (at) at.classList.remove('maplibregl-compact-show');
        (map.getStyle().layers || []).forEach(function (l) {
          if (l.type === 'symbol' && l.layout && l.layout['text-field']) { try { map.setLayoutProperty(l.id, 'text-field', ['coalesce', ['get', 'name:ko'], ['get', 'name']]); } catch (e) { /* 그대로 */ } }
        });
      });
    });
  }

  // ③ 가격: 예산 대비 막대 · 5년 시세 · 덜 오름×거래 사분면
  function secPrice(q, res, top) {
    var cap = q.budget * 10000;
    chart('rpBudget', function (W) {
      var lw = Math.min(150, W * 0.38), rw = 54, bw = W - lw - rw, rh = 30, H = top.length * rh + 30;
      var mx = Math.max(cap, Math.max.apply(null, top.map(function (x) { return x.r.kb_man; }))) * 1.04;
      var X = function (v) { return lw + bw * v / mx; };
      var g = top.map(function (x, i) {
        var y = 8 + i * rh;
        return tx(lw - 8, y + 15, (i + 1) + '. ' + x.r.name, { anchor: 'end', fill: '#111', size: 12.5 }) +
          '<rect x="' + lw + '" y="' + (y + 4) + '" width="' + Math.max(2, X(x.r.kb_man) - lw) + '" height="16" rx="4" fill="' + (i === 0 ? BRASS : INK) + '"><title>' + esc(x.r.name) + ' KB시세 ' + eok(x.r.kb_man) + '</title></rect>' +
          tx(X(x.r.kb_man) + 6, y + 16, eok(x.r.kb_man), { fill: '#111', size: 12, weight: 700, halo: 1 });
      }).join('');
      var bx = X(cap);
      g = '<line x1="' + bx + '" x2="' + bx + '" y1="2" y2="' + (H - 18) + '" stroke="' + BRASS_D + '" stroke-dasharray="4 3" stroke-width="1.5"/>' +
        tx(bx, H - 4, '예산 ' + q.budget + '억', { anchor: 'middle', fill: BRASS_D, size: 12, weight: 700 }) + g;
      return sv(W, H, g, '단지별 KB시세와 예산');
    });
    chart('rpQuad', function (W) {
      var H = Math.min(340, Math.max(270, W * 0.62)), L = 34, R = 16, T = 12, B = 36;
      var ratio = function (r) { return r.turnover_region_median ? r.turnover_6m_pct / r.turnover_region_median : null; };
      var ux = [], uy = [];
      res.list.forEach(function (x) { if (x.r.underrise != null) ux.push(Math.abs(x.r.underrise)); var rt = ratio(x.r); if (rt != null) uy.push(rt); });
      var XR = Math.min(40, Math.max(10, Math.ceil((Math.max.apply(null, ux.concat([10])) + 2) / 5) * 5));
      var YM = Math.min(4, Math.max(2, Math.ceil(Math.max.apply(null, uy.concat([2])) * 2) / 2));
      var pw = W - L - R, ph = H - T - B, pad = 12;
      var X = function (v) { return L + pad + (pw - 2 * pad) * (Math.max(-XR, Math.min(XR, v)) + XR) / (2 * XR); };
      var Y = function (v) { return T + pad + (ph - 2 * pad) * (1 - Math.max(0, Math.min(YM, v)) / YM); };
      var g = '<rect x="' + X(0) + '" y="' + T + '" width="' + (L + pw - X(0)) + '" height="' + (Y(1) - T) + '" fill="#FBF7EC"/>' +
        '<line x1="' + X(0) + '" x2="' + X(0) + '" y1="' + T + '" y2="' + (T + ph) + '" stroke="#bbb"/>' +
        '<line x1="' + L + '" x2="' + (L + pw) + '" y1="' + Y(1) + '" y2="' + Y(1) + '" stroke="#bbb"/>' +
        '<rect x="' + L + '" y="' + T + '" width="' + pw + '" height="' + ph + '" fill="none" stroke="' + HAIR + '"/>' +
        tx(L + pw - 6, T + 16, '덜 올랐고 거래 활발', { anchor: 'end', fill: BRASS_D, size: 12, weight: 700 }) +
        tx(L + 6, T + 16, '더 올랐고 거래 활발', { fill: MUTE, size: 11.5 }) +
        tx(L + pw - 6, Y(1) + 16, '덜 올랐고 거래 뜸', { anchor: 'end', fill: MUTE, size: 11.5 }) +
        tx(L + 6, Y(1) + 16, '더 올랐고 거래 뜸', { fill: MUTE, size: 11.5 }) +
        tx(L + pw / 2, H - 6, '← 주변보다 더 오름 · 주변보다 덜 오름 →', { anchor: 'middle', fill: '#555', size: 11.5 }) +
        '<text transform="translate(12 ' + (T + ph / 2) + ') rotate(-90)" text-anchor="middle" font-size="11.5" fill="#555">거래 회전율(구·시 중간=1)</text>' +
        tx(L, T + ph + 14, '−' + XR + '%p', { anchor: 'start', fill: MUTE, size: 10.5 }) + tx(L + pw, T + ph + 14, '+' + XR + '%p', { anchor: 'end', fill: MUTE, size: 10.5 });
      var names = top.map(function (x) { return x.r; });
      res.list.forEach(function (x) {
        var r = x.r, rt = ratio(r);
        if (r.underrise == null || rt == null || names.indexOf(r) >= 0) return;
        g += '<circle cx="' + X(r.underrise) + '" cy="' + Y(rt) + '" r="3.5" fill="#c9c9c9"><title>' + esc(r.name) + ' · ' + (r.underrise > 0 ? '덜' : '더') + ' 오름 ' + Math.abs(r.underrise).toFixed(1) + '%p</title></circle>';
      });
      top.slice().reverse().forEach(function (x) {
        var r = x.r, rt = ratio(r), n = top.indexOf(x) + 1;
        if (r.underrise == null || rt == null) return;
        g += '<g><title>' + esc(r.name) + ' · 주변보다 ' + Math.abs(r.underrise).toFixed(1) + '%p ' + (r.underrise >= 0 ? '덜' : '더') + ' 오름 · 회전율 ' + r.turnover_6m_pct.toFixed(1) + '%</title>' +
          '<circle cx="' + X(r.underrise) + '" cy="' + Y(rt) + '" r="10" fill="' + (n === 1 ? BRASS : INK) + '" stroke="#fff" stroke-width="2"/>' +
          tx(X(r.underrise), Y(rt) + 4, String(n), { anchor: 'middle', fill: '#fff', size: 11.5, weight: 800 }) + '</g>';
      });
      return sv(W, H, g, '가격 흐름과 거래 사분면');
    });
    var trends = top.map(function (x, i) {
      return '<div class="rp-sm"><div class="rp-sm-h">' + badge(i + 1) + esc(x.r.name) + '</div><div class="rp-fig" id="rpTrend' + i + '"></div>' +
        '<div class="rp-sm-f">' + (x.r.yoy_pct != null ? '1년 ' + pct(x.r.yoy_pct, true) : '') + (x.r.recovery_pct != null ? ' · 고점의 ' + x.r.recovery_pct.toFixed(0) + '%' : '') + '</div></div>';
    }).join('');
    return '<section class="rp-sec"><h3>③ 가격 — 예산 안에서 얼마나 여유 있나</h3><div class="rp-fig" id="rpBudget"></div>' +
      '<h4>최근 KB시세 흐름 (2020년~)</h4><p class="rp-lede">회색 띠가 2021~22년 고점 시기, 점선이 예산입니다. 다섯 단지의 세로 눈금은 같습니다.</p>' +
      '<div class="rp-grid">' + trends + '</div>' +
      '<h4>덜 올랐나, 거래는 활발한가</h4><p class="rp-lede">오른쪽일수록 주변 비슷한 단지보다 덜 올랐고, 위쪽일수록 세대수 대비 거래가 많습니다. 회색 점은 예산 안 다른 후보 ' + Math.max(0, res.list.length - top.length) + '곳.</p>' +
      '<div class="rp-fig" id="rpQuad"></div>' + peakTable(top) + '</section>';
  }
  function trendCharts(top, q) {
    var all = [], key = function (r) { return r.kb_no + '-' + r.band; };
    top.forEach(function (x) { var s = SERIES[key(x.r)]; if (s) s[1].forEach(function (v) { if (v != null) all.push(v); }); });
    if (!all.length) return;
    var lo = Math.min.apply(null, all), hi = Math.max.apply(null, all.concat([q.budget * 10000]));
    lo = Math.floor(lo * 0.92 / 10000) * 10000; hi = Math.ceil(hi * 1.03 / 10000) * 10000;
    top.forEach(function (x, i) {
      chart('rpTrend' + i, function (W) {
        var s = SERIES[key(x.r)]; if (!s) return '<p class="rp-cap">시세 이력 없음</p>';
        var H = 118, L = 4, R = 46, T = 8, B = 18, pw = W - L - R, ph = H - T - B, n = s[1].length;
        var start = s[0], idx = function (ymv) { return (+ymv.slice(0, 4) - +start.slice(0, 4)) * 12 + (+ymv.slice(4) - +start.slice(4)); };
        var X = function (k) { return L + pw * k / Math.max(1, n - 1); }, Y = function (v) { return T + ph * (1 - (v - lo) / (hi - lo)); };
        var a = Math.max(0, idx('202101')), b2 = Math.min(n - 1, idx('202212'));
        var g = b2 > a ? '<rect x="' + X(a) + '" y="' + T + '" width="' + (X(b2) - X(a)) + '" height="' + ph + '" fill="#f1f1f1"/>' : '';
        var by = Y(q.budget * 10000);
        if (by >= T && by <= T + ph) g += '<line x1="' + L + '" x2="' + (L + pw) + '" y1="' + by + '" y2="' + by + '" stroke="' + BRASS_D + '" stroke-dasharray="3 3"/>';
        var d = '', last = null, lastK = 0;
        s[1].forEach(function (v, k) { if (v == null) return; d += (d ? 'L' : 'M') + X(k).toFixed(1) + ' ' + Y(v).toFixed(1); last = v; lastK = k; });
        g += '<path d="' + d + '" fill="none" stroke="' + (i === 0 ? BRASS : INK) + '" stroke-width="2" stroke-linejoin="round"/>';
        if (last != null) g += '<circle cx="' + X(lastK) + '" cy="' + Y(last) + '" r="3.5" fill="' + (i === 0 ? BRASS : INK) + '"/>' + tx(X(lastK) + 6, Y(last) + 4, eok(last), { fill: '#111', size: 11.5, weight: 700 });
        var y0 = +start.slice(0, 4), y1 = y0 + Math.floor((n - 1 + +start.slice(4) - 1) / 12);
        for (var yr = y0; yr <= y1; yr += 2) { var k2 = idx(yr + '01'); if (k2 >= 0 && k2 < n) g += tx(X(k2), H - 4, "'" + String(yr).slice(2), { anchor: k2 === 0 ? 'start' : 'middle', fill: MUTE, size: 10.5 }); }
        return sv(W, H, g, x.r.name + ' KB시세 흐름');
      });
    });
    drawCharts();
  }

  // ④ 학교·교통 거리
  function secPlace(q, top) {
    chart('rpDist', function (W) {
      var lw = Math.min(130, W * 0.34), R = 14, rh = 30, H = top.length * rh + 44, pw = W - lw - R, MX = 2000;
      var X = function (m) { return lw + pw * Math.min(MX, m) / MX; };
      var g = [0, 500, 1000, 1500, 2000].map(function (m) {
        return '<line x1="' + X(m) + '" x2="' + X(m) + '" y1="18" y2="' + (H - 22) + '" stroke="' + HAIR + '"/>' + tx(X(m), H - 8, m === 0 ? '0' : (m / 1000) + 'km', { anchor: 'middle', fill: MUTE, size: 10.5 });
      }).join('');
      top.forEach(function (x, i) {
        var f = x.r.features || {}, y = 30 + i * rh;
        g += tx(lw - 8, y + 4, (i + 1) + '. ' + x.r.name, { anchor: 'end', fill: '#111', size: 12 }) +
          '<line x1="' + lw + '" x2="' + (lw + pw) + '" y1="' + y + '" y2="' + y + '" stroke="#f0f0f0"/>';
        if (f.mid) g += '<circle cx="' + X(f.mid.m) + '" cy="' + y + '" r="5.5" fill="#fff" stroke="#777" stroke-width="2"><title>중학교 ' + esc(f.mid.name) + ' ' + dist(f.mid.m) + '</title></circle>';
        if (f.station) g += '<rect x="' + (X(f.station.m) - 5.5) + '" y="' + (y - 5.5) + '" width="11" height="11" rx="2" fill="' + INK + '" stroke="#fff" stroke-width="1.5"><title>' + esc(f.station.name) + '역 ' + dist(f.station.m) + '</title></rect>';
        if (f.elem) g += '<circle cx="' + X(f.elem.m) + '" cy="' + y + '" r="6" fill="' + BLUE + '" stroke="#fff" stroke-width="1.5"><title>' + esc(f.elem.name) + ' ' + dist(f.elem.m) + '</title></circle>';
      });
      g += '<g font-size="11.5" fill="#555"><circle cx="' + (lw + 6) + '" cy="8" r="5" fill="' + BLUE + '"/><text x="' + (lw + 15) + '" y="12">초등학교</text>' +
        '<rect x="' + (lw + 80) + '" y="3" width="10" height="10" rx="2" fill="' + INK + '"/><text x="' + (lw + 95) + '" y="12">역</text>' +
        '<circle cx="' + (lw + 128) + '" cy="8" r="4.5" fill="#fff" stroke="#777" stroke-width="2"/><text x="' + (lw + 137) + '" y="12">중학교</text></g>';
      return sv(W, H, g, '단지별 학교·역까지 직선거리');
    });
    var mxA = Math.max.apply(null, top.map(function (x) { return (x.r.features || {}).academies_1km || 0; })) || 1;
    var hb = function (label, v, max, txt, first) {
      return '<div class="rp-hb"><span class="l">' + label + '</span><span class="t"><i style="width:' + (v == null ? 0 : Math.max(2, 100 * v / max)) + '%;background:' + (first ? BRASS : INK) + '"></i></span><span class="v">' + txt + '</span></div>';
    };
    return '<section class="rp-sec"><h3>④ 아이 키우기와 출퇴근 — 걸어서 닿는 곳</h3>' +
      '<p class="rp-lede">단지 중심에서 잰 직선거리입니다(실제 걷는 길은 1.2~1.4배). ' + KID_NAME[q.kid] + ' 기준으로 학교·육아 점수를 냈습니다.</p>' +
      '<div class="rp-fig" id="rpDist"></div>' +
      '<div class="rp-two"><div><h4>1km 안 학원 수</h4>' + top.map(function (x, i) { var a = (x.r.features || {}).academies_1km; return hb((i + 1) + '. ' + esc(x.r.name), a, mxA, a == null ? '—' : a + '곳', i === 0); }).join('') + '</div>' +
      '<div><h4>배정 추정 초등학교 학급당 학생 수</h4>' + top.map(function (x, i) { var e = (x.r.features || {}).elem, c = e && e.class_size; return hb((i + 1) + '. ' + esc(x.r.name), c, 32, c ? Math.round(c) + '명' : '—', i === 0); }).join('') +
      '<p class="rp-cap">학급당 학생 수는 적을수록 여유 있다는 뜻입니다.</p></div></div></section>';
  }

  // ⑤ 1위는 왜 1위인가 — 2위와 항목별 차이(우선순위 비중 반영)
  function secWhy(q, res, top) {
    if (top.length < 2) return '';
    var a = top[0], b = top[1], w = res.w, tw = 0;
    ITEMS.forEach(function (it) { if (a.sc[it[0]] != null && b.sc[it[0]] != null) tw += w[it[0]]; });
    var rows = ITEMS.map(function (it) {
      var k = it[0];
      if (a.sc[k] == null || b.sc[k] == null) return null;
      return { k: k, d: a.sc[k] - b.sc[k], c: w[k] * (a.sc[k] - b.sc[k]) / (tw || 1), wa: Math.round(w[k] * 100) };
    }).filter(Boolean);
    chart('rpWhy', function (W) {
      var lw = 96, rh = 30, H = rows.length * rh + 26, pw = W - lw - 10, mid = lw + pw / 2;
      var mx = Math.max(5, Math.max.apply(null, rows.map(function (r) { return Math.abs(r.c); })));
      var g = '<line x1="' + mid + '" x2="' + mid + '" y1="0" y2="' + (H - 20) + '" stroke="#bbb"/>' +
        tx(mid + 6, H - 4, a.r.name + ' 우세 →', { fill: BRASS_D, size: 11, weight: 700 }) + tx(mid - 6, H - 4, '← ' + b.r.name + ' 우세', { anchor: 'end', fill: '#555', size: 11 });
      rows.forEach(function (r, i) {
        var y = 4 + i * rh, len = (pw / 2 - 40) * Math.abs(r.c) / mx, x0 = r.c >= 0 ? mid : mid - len;
        g += tx(lw - 8, y + 15, ITEM_NAME[r.k] + ' ' + r.wa + '%', { anchor: 'end', fill: '#111', size: 12 }) +
          '<rect x="' + x0 + '" y="' + (y + 5) + '" width="' + Math.max(1.5, len) + '" height="14" rx="4" fill="' + (r.c >= 0 ? BRASS : '#9a9a9a') + '"/>' +
          tx(r.c >= 0 ? mid + len + 5 : mid - len - 5, y + 16, (r.c >= 0 ? '+' : '−') + Math.abs(r.c).toFixed(1) + '점', { anchor: r.c >= 0 ? 'start' : 'end', fill: '#111', size: 11.5, weight: 700 });
      });
      return sv(W, H, g, '1위와 2위의 항목별 점수 차');
    });
    var win = rows.slice().sort(function (x, y) { return y.c - x.c; })[0], lose = rows.slice().sort(function (x, y) { return x.c - y.c; })[0];
    return '<section class="rp-sec"><h3>⑥ 1위는 왜 1위인가</h3>' +
      '<p class="rp-lede"><b>' + esc(a.r.name) + '</b>(' + Math.round(a.t) + '점)와 <b>' + esc(b.r.name) + '</b>(' + Math.round(b.t) + '점)의 맞춤 점수 차 ' + (a.t - b.t).toFixed(1) + '점을 항목별로 나눴습니다. ' +
      (win && win.c > 0 ? '가장 크게 벌린 항목은 <b>' + ITEM_NAME[win.k] + '</b>입니다. ' : '') +
      (lose && lose.c < 0 ? ITEM_NAME[lose.k] + '은 ' + esc(b.r.name) + '가 앞섭니다.' : '') + '</p>' +
      '<div class="rp-fig" id="rpWhy"></div></section>';
  }

  // ⑥ 단지별 한 장 요약 — 마름모 점수판 + 강점·아쉬운 점
  var SUB = {
    station: function (f) { return f.station ? f.station.name + '역 ' + dist(f.station.m) : ''; },
    lines: function (f) { return '1km 안 노선 ' + (f.lines_1km || []).length + '개'; },
    elem: function (f) { return f.elem ? f.elem.name.replace(/^서울/, '') + ' ' + dist(f.elem.m) + (f.elem.by_zone ? '(학구 안)' : '') : ''; },
    'class': function (f) { return f.elem && f.elem.class_size ? '학급당 ' + Math.round(f.elem.class_size) + '명' : ''; },
    mid: function (f) { return f.mid ? f.mid.name.replace(/^서울/, '') + ' ' + dist(f.mid.m) : ''; },
    acad: function (f) { return f.academies_1km != null ? '1km 안 학원 ' + f.academies_1km + '곳' : ''; },
    hosp: function (f) { return f.hospital_general ? '종합병원 ' + dist(f.hospital_general.m) : ''; },
    under: function (f, r) { return r.underrise == null ? '' : '주변보다 ' + Math.abs(r.underrise).toFixed(1) + '%p ' + (r.underrise >= 0 ? '덜 오름' : '더 오름'); },
    turn: function (f, r) { return r.turnover_6m_pct != null ? '6개월 회전율 ' + r.turnover_6m_pct.toFixed(1) + '%' : ''; }
  };
  function pros(r) {
    var u = r.sub || {}, f = r.features || {};
    var arr = Object.keys(SUB).filter(function (k) { return u[k] != null; }).map(function (k) { return { v: u[k], txt: SUB[k](f, r) }; }).filter(function (o) { return o.txt; });
    arr.sort(function (a, b) { return b.v - a.v; });
    return { good: arr.filter(function (o) { return o.v >= 70; }).slice(0, 3), bad: arr.filter(function (o) { return o.v <= 45; }).slice(-2) };
  }
  function diamond(sc, first) {
    var SW = 230, S = 150, cx = SW / 2, c = S / 2, R = 52, keys = ['price', 'school', 'transit', 'life'];
    var ang = [-90, 0, 90, 180].map(function (d) { return d * Math.PI / 180; });
    var pt = function (k, v) { return [cx + R * v / 100 * Math.cos(ang[k]), c + R * v / 100 * Math.sin(ang[k])]; };
    var g = [25, 50, 75, 100].map(function (lv) { return '<polygon points="' + keys.map(function (_, k) { return pt(k, lv).join(','); }).join(' ') + '" fill="none" stroke="' + (lv === 100 ? '#ccc' : '#eee') + '"/>'; }).join('');
    g += '<polygon points="' + keys.map(function (k, i) { return pt(i, sc[k] == null ? 0 : sc[k]).join(','); }).join(' ') + '" fill="' + (first ? 'rgba(200,164,92,.35)' : 'rgba(17,17,17,.12)') + '" stroke="' + (first ? BRASS : INK) + '" stroke-width="2"/>';
    var lab = [[cx, 12, 'middle'], [cx + R + 8, c + 4, 'start'], [cx, S - 3, 'middle'], [cx - R - 8, c + 4, 'end']];
    keys.forEach(function (k, i) { g += tx(lab[i][0], lab[i][1], ITEM_SHORT[k] + ' ' + (sc[k] == null ? '—' : Math.round(sc[k])), { anchor: lab[i][2], fill: '#333', size: 11.5, weight: 700 }); });
    return sv(SW, S, g, '항목별 점수');
  }
  function secEach(top) {
    return '<section class="rp-sec"><h3>⑦ 단지별 한 장 요약</h3><div class="rp-cards">' + top.map(function (x, i) {
      var r = x.r, p = pros(r);
      return '<div class="rp-card' + (i === 0 ? ' first' : '') + '"><div class="rp-card-h">' + badge(i + 1) + '<b>' + esc(r.name) + '</b><span>' + Math.round(x.t) + '점</span></div>' +
        '<div class="rp-card-b"><div class="rp-dia">' + diamond(x.sc, i === 0) + '</div><div class="rp-card-t">' +
        '<p class="rp-k">KB ' + eok(r.kb_man) + ' · ' + (r.built_year || '') + '년 · ' + (r.households ? r.households.toLocaleString() + '세대' : '') + '</p>' +
        (p.good.length ? '<p><span class="tag g">강점</span>' + p.good.map(function (o) { return esc(o.txt); }).join(' · ') + '</p>' : '') +
        (p.bad.length ? '<p><span class="tag b">아쉬운 점</span>' + p.bad.map(function (o) { return esc(o.txt); }).join(' · ') + '</p>' : '<p><span class="tag b">아쉬운 점</span>크게 처지는 항목 없음</p>') +
        (r.price_flag ? '<p class="rp-cap">' + esc(r.price_flag) + '</p>' : '') +
        '</div></div></div>';
    }).join('') + '</div></section>';
  }

  // ⑦ 예산을 1억 바꾸면 · ⑧ 확인할 것 · 방법
  function secBudget(q, top, res) {
    var key = function (x) { return x.r.kb_no + x.r.band; }, now = top.map(key);
    var up = rank(q, (q.budget + 1) * 10000), down = rank(q, Math.max(0, q.budget - 1) * 10000);
    var newIn = up.list.slice(0, 5).filter(function (x) { return now.indexOf(key(x)) < 0; });
    var stay = down.list.slice(0, 5).filter(function (x) { return now.indexOf(key(x)) >= 0; });
    var chip = function (x, n) { return '<span class="rp-chip">' + (n ? badge(n) : '') + esc(x.r.name) + ' <small>' + Math.round(x.t) + '점 · ' + eok(x.r.kb_man) + '</small></span>'; };
    return '<section class="rp-sec"><h3>⑨ 예산을 바꾸면, 그리고 아쉽게 빠진 곳</h3><div class="rp-two">' +
      '<div class="rp-box"><h4>−1억 · ' + Math.max(0, q.budget - 1) + '억 이하</h4><p class="rp-big">' + down.list.length + '곳</p><p class="rp-cap">후보 수. 지금 상위 5곳 중 남는 단지</p>' +
      (stay.length ? stay.map(function (x) { return chip(x, now.indexOf(key(x)) + 1); }).join('') : '<p>없음</p>') + '</div>' +
      '<div class="rp-box"><h4>+1억 · ' + (q.budget + 1) + '억 이하</h4><p class="rp-big">' + up.list.length + '곳</p><p class="rp-cap">후보 수. 상위 5곳에 새로 들어오는 단지</p>' +
      (newIn.length ? newIn.map(function (x) { return chip(x); }).join('') : '<p>상위 5곳은 그대로</p>') + '</div></div>' + nearMiss(res, top) + '</section>';
  }
  function secCheck() {
    var li = ['로드뷰와 지도로 역·학교까지 실제로 걸을 길을 따라가 보세요. 큰길·육교·언덕이 있으면 체감 거리가 달라집니다.',
      '초등학교 배정은 관할 교육지원청 \'학구도 안내\'에서 주소로 확인하세요(이 리포트는 KB 학구도 기준 추정).',
      'KB시세는 ' + ym(DATA.kb_ym) + ' 기준 일반거래가입니다. 같은 단지도 동·층·향·수리 상태에 따라 수천만 원씩 다릅니다.',
      '최근 6개월 거래가 적은 단지는 사고팔 때 시간이 걸릴 수 있습니다(③ 사분면의 아래쪽 단지).',
      '준공 30년 안팎 단지는 재건축 추진 단계·분담금 이야기가 가격에 섞여 있을 수 있습니다. 조합·추진위 공지를 확인하세요.'];
    return '<section class="rp-sec"><h3>⑫ 계약 전에 꼭 확인하세요</h3><ol class="rp-check">' + li.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ol>' +
      '<p class="rp-cap">점수는 브동산 기준으로 낸 참고값이며 투자 권유가 아닙니다. 자료: KB부동산(시세·단지·학교·학원·병원·역), 지도 © OpenStreetMap contributors · OpenMapTiles · OpenFreeMap.</p></section>';
  }


  // ---------------------------------------------------------------- 확장 섹션 (③ 표 · ⑤ · ⑧ · ⑨ 아쉬운 곳 · ⑩ · ⑪)
  var BASE = 'https://www.brandongsan.com';
  var NEAR = null, NEAR_WAIT = [];
  function loadNearby(cb) {
    if (NEAR) return cb();
    NEAR_WAIT.push(cb);
    if (NEAR_WAIT.length > 1) return;
    (window.FINDER_NEARBY ? Promise.resolve(window.FINDER_NEARBY) : fetch('/finder/nearby.json').then(function (r) { return r.json(); }))
      .then(function (d) { NEAR = d; }).catch(function () { NEAR = {}; })
      .then(function () { var w = NEAR_WAIT; NEAR_WAIT = []; w.forEach(function (f) { f(); }); });
  }
  function ymDot(s) { return s ? s.slice(0, 4) + '.' + s.slice(4, 6) : '—'; }
  function shortReg(r) { return String(r || '').replace('서울특별시 ', '').replace('경기도 ', ''); }

  // ③ 고점 대비·상승·거래 한눈 표
  function peakTable(top) {
    var rows = top.map(function (x, i) {
      var r = x.r, peak = (r.recovery_pct && r.kb_man) ? r.kb_man / (r.recovery_pct / 100) : null;
      var turn = r.turnover_6m_pct != null ? '<b>' + r.turnover_6m_pct.toFixed(1) + '%</b>' + (r.turnover_region_median ? '<small>중간 ' + r.turnover_region_median.toFixed(1) + '%</small>' : '') : '—';
      return '<tr><td class="nm">' + badge(i + 1) + esc(r.name) + '</td>' +
        '<td><b>' + eok(r.kb_man) + '</b><small>고점 ' + (peak ? eok(peak) : '—') + ' (' + ymDot(r.peak_ym).slice(2) + ')</small></td>' +
        '<td>' + (r.recovery_pct != null ? '<b>' + r.recovery_pct.toFixed(0) + '%</b>' : '—') + (r.recovery_pct_peer_avg != null ? '<small>주변 ' + r.recovery_pct_peer_avg.toFixed(0) + '%</small>' : '') + '</td>' +
        '<td>' + (r.yoy_pct != null ? '<b>' + pct(r.yoy_pct, true) + '</b>' : '—') + (r.yoy_pct_peer_avg != null ? '<small>주변 ' + pct(r.yoy_pct_peer_avg, true) + '</small>' : '') + '</td>' +
        '<td>' + turn + '</td></tr>';
    }).join('');
    return '<h4>고점 대비·1년 상승·거래 — 한 표로</h4><p class="rp-lede">고점은 2020년 이후 KB시세의 가장 높은 달입니다. 작은 글씨는 같은 지역 비슷한 단지 평균(회전율은 지역 중간값)입니다.</p>' +
      '<div class="rp-tw"><table class="rp-tbl"><thead><tr><th>단지</th><th>지금(고점)</th><th>고점 대비</th><th>1년</th><th>거래</th></tr></thead><tbody>' + rows + '</tbody></table></div>';
  }

  // ⑤ 같은 구 안에서 위치
  function secLocal(q, top) {
    var all = rank(Object.assign({}, q, { age: 99 }), 1e9).list;
    var METRICS = [
      ['가격', function (x) { return x.r.kb_man; }, 1, '낮은 순'],
      ['학교', function (x) { return x.sc.school; }, -1, '점수 높은 순'],
      ['교통', function (x) { return x.sc.transit; }, -1, '점수 높은 순'],
      ['생활', function (x) { return x.sc.life; }, -1, '점수 높은 순'],
      ['거래', function (x) { return x.r.turnover_6m_pct; }, -1, '회전율 높은 순'],
      ['맞춤', function (x) { return x.t; }, -1, '맞춤 점수 순']
    ];
    var pos = function (x, m) {
      var v = m[1](x); if (v == null) return null;
      var peers = all.filter(function (y) { return y.r.region === x.r.region && m[1](y) != null; });
      var better = peers.filter(function (y) { return m[2] > 0 ? m[1](y) < v : m[1](y) > v; }).length;
      return { p: better + 1, n: peers.length };
    };
    var hl = [];
    var body = top.map(function (x, i) {
      var cells = METRICS.map(function (m) {
        var o = pos(x, m);
        if (!o) return '<td class="hc">—</td>';
        var score = o.n > 1 ? 100 * (1 - (o.p - 1) / (o.n - 1)) : 100;
        return '<td class="hc" style="background:' + heat(score) + ';color:' + (score >= 68 ? '#fff' : '#111') + '">' + o.p + '위</td>';
      }).join('');
      if (i === 0) {
        var ps = METRICS.slice(0, 5).map(function (m) { return { k: m[0], o: pos(x, m) }; }).filter(function (z) { return z.o; });
        ps.sort(function (a, b) { return (a.o.p / a.o.n) - (b.o.p / b.o.n); });
        if (ps.length) hl.push('1위 <b>' + esc(x.r.name) + '</b>은 ' + shortReg(x.r.region) + ' ' + q.band + '㎡ ' + ps[0].o.n + '곳 중 <b>' + ps[0].k + ' ' + ps[0].o.p + '위</b>가 가장 높은 순위입니다.');
      }
      return '<tr><td class="nm">' + badge(i + 1) + esc(x.r.name) + '<small>' + shortReg(x.r.region) + ' ' + (pos(x, METRICS[0]) ? pos(x, METRICS[0]).n + '곳 중' : '') + '</small></td>' + cells + '</tr>';
    }).join('');
    return '<section class="rp-sec"><h3>⑤ 같은 구 안에서 어느 정도 위치인가</h3>' +
      '<p class="rp-lede">예산과 상관없이 같은 구(시)·같은 평형 단지 전체와 견준 순위입니다. 가격은 싼 순, 나머지는 높은 순이고 진할수록 앞쪽입니다. ' + (hl[0] || '') + '</p>' +
      '<div class="rp-tw"><table class="rp-heat tight"><thead><tr><th>단지</th>' + METRICS.map(function (m) { return '<th>' + m[0] + '</th>'; }).join('') + '</tr></thead><tbody>' + body + '</tbody></table></div>' +
      '<p class="rp-cap">"곳 중"은 그 구(시)에서 같은 평형 시세가 있는 단지 수입니다. 거래는 최근 6개월 회전율입니다.</p></section>';
  }

  // ⑧ 59㎡·84㎡ 평형 비교
  function secLadder(q, top) {
    var other = q.band === '84' ? '59' : '84';
    var rows = top.map(function (x) {
      var o = DATA.rows.filter(function (r) { return r.kb_no === x.r.kb_no && r.region === x.r.region && r.band === other && r.kb_man != null; })[0];
      return { x: x, o: o };
    });
    var mx = Math.max.apply(null, rows.map(function (z) { return Math.max(z.x.r.kb_man, z.o ? z.o.kb_man : 0); })) || 1;
    var bar = function (label, r, first) {
      return '<div class="rp-hb"><span class="l">' + label + '㎡</span><span class="t"><i style="width:' + Math.max(2, 100 * r.kb_man / mx) + '%;background:' + (first ? BRASS : INK) + '"></i></span><span class="v">' + eok(r.kb_man) + '</span></div>';
    };
    var cards = rows.map(function (z, i) {
      var r = z.x.r, a = q.band === '84' ? r : z.o, b = q.band === '84' ? z.o : r;   // a=84, b=59
      var head = '<div class="rp-sm-h">' + badge(i + 1) + esc(r.name) + '</div>';
      if (!z.o) return '<div class="rp-sm">' + head + bar(q.band, r, i === 0) + '<p class="rp-cap">' + other + '㎡ 시세는 KB에 없습니다.</p></div>';
      var d = a.kb_man - b.kb_man;
      return '<div class="rp-sm">' + head + bar('59', b, i === 0) + bar('84', a, i === 0) +
        '<p class="rp-sm-f">84㎡가 59㎡보다 <b>' + eok(d) + '</b> 비쌈 (59㎡의 ' + (100 * a.kb_man / b.kb_man).toFixed(0) + '%)' +
        (a.yoy_pct != null && b.yoy_pct != null ? '<br>1년 상승 59㎡ ' + pct(b.yoy_pct, true) + ' · 84㎡ ' + pct(a.yoy_pct, true) : '') +
        (a.kb_man > q.budget * 10000 ? '<br>84㎡는 예산보다 ' + eok(a.kb_man - q.budget * 10000) + ' 높음' : '') + '</p></div>';
    }).join('');
    return '<section class="rp-sec"><h3>⑧ 59㎡와 84㎡ — 평형을 바꾸면 얼마나 달라지나</h3>' +
      '<p class="rp-lede">같은 단지의 두 평형을 KB시세로 나란히 놓았습니다. 아이가 크거나 가족이 늘 때 갈아타는 차액을 가늠하는 용도입니다.</p>' +
      '<div class="rp-grid">' + cards + '</div></section>';
  }

  // ⑨ 아쉽게 빠진 곳(6~10위)
  function nearMiss(res, top) {
    var last = top[top.length - 1]; if (!last) return '';
    var rest = res.list.slice(top.length, top.length + 5);
    if (!rest.length) return '';
    var li = rest.map(function (x, i) {
      var best = Object.keys(ITEM_SHORT).filter(function (k) { return x.sc[k] != null; }).sort(function (a, b) { return x.sc[b] - x.sc[a]; })[0];
      return '<tr><td class="nm">' + badge(top.length + i + 1) + esc(x.r.name) + '<small>' + shortReg(x.r.region) + ' · ' + (x.r.built_year || '') + '년</small></td><td>' + Math.round(x.t) + '점 <small>(' + (x.t - last.t).toFixed(1) + ')</small></td><td>' + eok(x.r.kb_man) + '</td><td>' + (best ? ITEM_SHORT[best] + ' ' + Math.round(x.sc[best]) : '—') + '</td></tr>';
    }).join('');
    return '<h4>아쉽게 5곳에 못 든 단지 (6~10위)</h4><p class="rp-lede">괄호는 5위(' + esc(last.r.name) + ' ' + Math.round(last.t) + '점)와의 점수 차입니다. 가장 높은 항목을 함께 적었습니다.</p>' +
      '<div class="rp-tw"><table class="rp-tbl"><thead><tr><th>단지</th><th>맞춤 점수</th><th>KB시세</th><th>가장 강한 항목</th></tr></thead><tbody>' + li + '</tbody></table></div>';
  }

  // ⑩ 사려면 필요한 돈 — 취득세·중개보수 (1주택 기본세율 기준)
  function acqCost(man, over85) {
    var p = man * 10000, eokv = p / 1e8;
    var rate = eokv <= 6 ? 0.01 : eokv <= 9 ? (eokv * 2 / 3 - 3) / 100 : 0.03;
    var t = p * rate, edu = t * 0.1, ag = over85 ? p * 0.002 : 0;
    var tiers = [[5e7, 0.006, 250000], [2e8, 0.005, 800000], [9e8, 0.004, null], [12e8, 0.005, null], [15e8, 0.006, null], [Infinity, 0.007, null]], fee = 0;
    for (var i = 0; i < tiers.length; i++) { if (p < tiers[i][0]) { fee = p * tiers[i][1]; if (tiers[i][2]) fee = Math.min(fee, tiers[i][2]); break; } }
    return { tax: (t + edu + ag) / 1e4, fee: fee / 1e4 };
  }
  function manTxt(m) { return Math.round(m).toLocaleString('ko-KR') + '만'; }
  function secCost(top) {
    var rows = top.map(function (x, i) {
      var r = x.r, c = acqCost(r.kb_man, r.type_excl > 85);
      return '<tr><td class="nm">' + badge(i + 1) + esc(r.name) + '</td><td>' + eok(r.kb_man) + '</td>' +
        '<td><b>' + manTxt(c.tax + c.fee) + '</b><small>세금 ' + manTxt(c.tax) + ' · 중개 ' + manTxt(c.fee) + '</small></td>' +
        '<td><a href="' + BASE + '/calc/acquisition-tax.html?price=' + Math.round(r.kb_man) + '" target="_blank" rel="noopener">계산기</a></td></tr>';
    }).join('');
    return '<section class="rp-sec"><h3>⑩ 사려면 필요한 돈 — 취득세·중개보수</h3>' +
      '<p class="rp-lede">KB시세를 매매가로 보고, 집이 이 한 채(1주택)라면 집값 외에 얼마가 더 드는지 계산했습니다. 등기·이사·수리비는 포함하지 않았습니다.</p>' +
      '<div class="rp-tw"><table class="rp-tbl"><thead><tr><th>단지</th><th>매매가(KB)</th><th>부대비용 합계</th><th></th></tr></thead><tbody>' + rows + '</tbody></table></div>' +
      '<p class="rp-cap">세금 = 취득세(6억 이하 1%, 6~9억은 구간식, 9억 초과 3%) + 지방교육세 + (전용 85㎡ 초과면) 농어촌특별세. 중개 = 공인중개사법 시행규칙의 매매 상한 요율이며 부가세 별도, 실제는 협의합니다. 2주택 이상·조정대상지역 중과나 생애최초 감면(200만 원 한도)은 \'계산기\' 링크에서 조건을 바꿔 볼 수 있습니다. 대출 한도는 계산하지 않았습니다.</p></section>';
  }

  // ⑪ 근처 청약·분양 (지금 진행 중인 새 집 선택지)
  function secNear() {
    return '<section class="rp-sec"><h3>⑪ 근처에서 진행 중인 청약·분양</h3>' +
      '<p class="rp-lede">기존 단지 대신 새 집으로 갈아타는 길도 있습니다. 브동산이 최근 분석한 같은 구(시)의 청약·분양 글입니다.</p><div id="rpNear" class="rp-near"><p class="rp-cap">불러오는 중…</p></div></section>';
  }
  function fillNear(top) {
    var el = $('rpNear'); if (!el) return;
    var seen = [], out = '';
    top.forEach(function (x) { if (seen.indexOf(x.r.region) < 0) seen.push(x.r.region); });
    seen.forEach(function (reg) {
      var d = (NEAR && NEAR[reg]) || { posts: [], first: [] };
      var items = d.posts.slice(0, 3).map(function (p) {
        var fact = [p.price ? p.area + '㎡ 분양가 ' + p.price.toFixed(2) + '억' : '', p.prem ? '예상 프리미엄 ' + p.prem : ''].filter(Boolean).join(' · ');
        return '<div class="rp-nr"><a href="' + BASE + p.url + '" target="_blank" rel="noopener"><b>' + esc(p.name) + '</b></a>' + (fact ? '<span>' + esc(fact) + '</span>' : '<span>분석 글 보기</span>') +
          (p.cash ? '<a class="ln" href="' + BASE + '/calc/cash-plan.html?apt=' + encodeURIComponent(p.id) + '" target="_blank" rel="noopener">당첨되면 필요한 돈 →</a>' : '') + '</div>';
      }).join('') + d.first.slice(0, 2).map(function (p) {
        return '<div class="rp-nr"><a href="' + BASE + p.url + '" target="_blank" rel="noopener"><b>' + esc(p.name) + '</b></a><span>선착순 계약' + (p.price ? ' · ' + p.size + '㎡ ' + p.price.toFixed(2) + '억~' : '') + '</span></div>';
      }).join('');
      out += '<h4>' + esc(shortReg(reg)) + '</h4>' + (items || '<p class="rp-cap">최근 브동산이 분석한 이 지역 청약 글은 아직 없습니다. 새 글이 올라오면 <a href="' + BASE + '/realestate.html" target="_blank" rel="noopener">청약·분양 코너</a>에서 확인하실 수 있습니다.</p>');
    });
    el.innerHTML = out;
  }

  function cover(q, res, top) {
    var pri = q.pri.filter(Boolean).map(function (k, i) { return (i + 1) + '순위 ' + ITEM_SHORT[k]; }).join(' · ');
    var o = window.FINDER_ORDER;
    return '<div class="rp-cover">' + (MODE === 'sample' ? '<span class="rp-sample">샘플 리포트 · 예시 조건</span>' : '') +
      '<span class="rp-k">브동산 맞춤 분석 리포트' + (MODE === 'order' && o ? ' · ' + esc(o.id) + ' · ' + esc(o.issued) + ' 발행' : '') + '</span>' +
      '<h2>' + regionLabel(q.regions) + ' <span class="nw">전용 ' + q.band + '㎡</span> <span class="nw">' + q.budget + '억 이하</span>, 우리 가족 맞춤 ' + top.length + '곳</h2>' +
      '<div class="rp-chips"><span>' + KID_NAME[q.kid] + '</span>' + (pri ? '<span>' + pri + '</span>' : '') + (q.age < 99 ? '<span>준공 ' + q.age + '년 이내</span>' : '') +
      '<span>후보 ' + res.list.length + '곳 비교</span><span>KB시세 ' + ym(DATA.kb_ym) + '</span></div></div>';
  }
  // 잠긴 부분: 실제 숫자 없이 구성만 흐리게 보여 준다(내용은 결제 후 리포트에만 들어간다)
  function ghost() {
    var bar = function (w) { return '<i style="width:' + w + '%"></i>'; };
    var secs = ['② 다섯 곳은 어디에 있나 — 순위 지도', '③ 가격 — 예산 대비 · 2020년~ KB시세 흐름 · 고점 대비 · 덜 오름×거래 사분면', '④ 아이 키우기와 출퇴근 — 학교·역 거리, 학원 수, 학급 규모',
      '⑤ 같은 구 안에서 어느 정도 위치인가 — 구 전체 단지와 비교한 순위', '⑥ 1위는 왜 1위인가 — 2위와 항목별 차이', '⑦ 단지별 한 장 요약 — 점수판·강점·아쉬운 점', '⑧ 59㎡와 84㎡ — 평형을 바꾸면 얼마나 달라지나',
      '⑨ 예산을 바꾸면, 그리고 아쉽게 빠진 곳', '⑩ 사려면 필요한 돈 — 취득세·중개보수', '⑪ 근처에서 진행 중인 청약·분양', '⑫ 계약 전에 꼭 확인하세요'];
    return '<div class="rp-ghost" aria-hidden="true">' + secs.map(function (t, i) {
      return '<div class="gh"><b>' + t + '</b><div class="gh-fig">' + (i === 0 ? '<span class="gh-map"></span>' : [86, 62, 74, 48, 68].map(bar).join('')) + '</div></div>';
    }).join('') + '</div>';
  }
  function cta(q) {
    return '<div class="fd-buy" id="fdBuy"><div class="fd-buy-h"><b>맞춤 분석 리포트</b><span class="fd-price-tag">' + won(PAY.price) + '</span></div>' +
      '<p>지금 조건(' + regionLabel(q.regions) + ' · ' + q.band + '㎡ · ' + q.budget + '억 이하)으로 위 ②~⑫를 모두 담은 리포트를 만들어 메일로 보내 드립니다. 링크와 HTML 파일로 받아 폰·PC에서 보고 가족과 나눌 수 있습니다.</p>' +
      '<div class="fd-buy-b"><a class="fd-btn line" href="/finder/?sample=1#fdReport" target="_blank" rel="noopener">샘플 리포트 전체 보기</a>' +
      '<button type="button" class="fd-btn solid" id="fdOrderOpen">이 조건으로 리포트 신청하기</button></div>' +
      '<form class="fd-order" id="fdOrder" hidden novalidate>' +
      '<div class="row2"><div class="fld"><label for="oName">이름 <small class="fd-mute">입금자명과 같게</small></label><input type="text" id="oName" maxlength="20" autocomplete="name"></div>' +
      '<div class="fld"><label for="oEmail">리포트 받을 이메일</label><input type="email" id="oEmail" maxlength="80" autocomplete="email"></div></div>' +
      '<label class="chk"><input type="checkbox" id="oAgree"> <span>리포트는 브동산 기준의 참고 자료이며 투자 권유가 아닌 점, 리포트를 보낸 뒤에는 단순 변심 환불이 제한되는 점(샘플로 미리 확인), 발송을 위해 이름·이메일·검색 조건을 받아 90일 뒤 지우는 데 동의합니다.</span></label>' +
      '<div class="fd-total"><span>입금 금액</span><b>' + won(PAY.price) + '</b></div>' +
      '<p class="fd-msg" id="oMsg" aria-live="polite"></p>' +
      '<button type="submit" class="fd-btn solid wide" id="oSend">신청하고 입금 계좌 받기</button>' +
      '<p class="fd-mute fd-note">신청하면 입금 계좌가 바로 나옵니다. ' + PAY.hours + '시간 안에 입금해 주시면, 입금 확인 후 ' + PAY.hours + '시간 안에 리포트를 보내 드립니다.</p></form>' +
      '<div class="fd-done" id="fdDone" hidden></div>' +
      '<details class="fd-policy"><summary>환불·개인정보 안내</summary><ul>' +
      '<li>리포트를 보내기 전에 취소하시면 전액 돌려 드립니다.</li>' +
      '<li>리포트를 보낸 뒤에는 단순 변심으로 인한 환불이 제한됩니다. 샘플 리포트로 내용을 먼저 확인해 주세요.</li>' +
      '<li>리포트가 이 페이지의 안내와 다르면 다시 보내 드리거나 환불해 드립니다.</li>' +
      '<li>받는 정보: 이름, 이메일, 검색 조건 · 쓰는 곳: 리포트 발송과 입금 확인 · 보관: 발송 후 90일이 지나면 지웁니다(받으신 파일은 계속 쓰실 수 있습니다).</li>' +
      '<li>현금영수증·세금계산서는 현재 발급되지 않습니다.</li></ul></details></div>';
  }
  function won(n) { return n.toLocaleString('ko-KR') + '원'; }

  function report(q, res, top) {
    if (!top.length) return '';
    CHARTS = [];
    if (MODE === 'free') {
      return '<div class="fd-report locked" id="fdReport">' + cover(q, res, top) + secScore(top) + ghost() + '</div>' + cta(q);
    }
    return '<div class="fd-report" id="fdReport">' + cover(q, res, top) +
      secScore(top) + secMap(top) + secPrice(q, res, top) + secPlace(q, top) + secLocal(q, top) + secWhy(q, res, top) + secEach(top) + secLadder(q, top) + secBudget(q, top, res) + secCost(top) + secNear(top) + secCheck() +
      '</div>' + (MODE === 'sample' ? '<div class="fd-buy after"><p><b>내 조건으로 받아 보세요.</b> 위 샘플은 예시 조건입니다. 위쪽에서 지역·예산·아이 단계·우선순위를 바꿔 찾은 뒤, 결과 아래에서 ' + won(PAY.price) + '에 신청하실 수 있습니다.</p>' +
        '<a class="fd-btn solid" href="#f">내 조건 넣으러 가기</a></div>' : '');
  }
  function mountReport(q, res, top) {
    var rep = $('fdReport'); if (!rep) return;
    drawCharts();
    if (MODE === 'free') { mountOrder(q); return; }
    if (RO) RO.observe(rep);
    loadSeries(function () { trendCharts(top, q); });
    loadNearby(function () { fillNear(top); });
    if ('IntersectionObserver' in window) {
      var io2 = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { drawOverview(top); io2.disconnect(); } }); });
      var m = $('fdMapAll'); if (m) io2.observe(m);
    } else drawOverview(top);
    if (MODE === 'sample') ga('finder_sample_view', {});
  }
  function ga(ev, o) { try { if (window.gtag) gtag('event', ev, o); } catch (e) { /* 없음 */ } }
  function mountOrder(q) {
    var open = $('fdOrderOpen'), f = $('fdOrder');
    if (!open || !f) return;
    open.addEventListener('click', function () { f.hidden = false; open.hidden = true; $('oName').focus(); ga('finder_order_open', { band: q.band, budget: q.budget }); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = $('oMsg'), name = $('oName').value.trim(), email = $('oEmail').value.trim();
      if (!name) { msg.textContent = '이름을 적어 주세요.'; return; }
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { msg.textContent = '이메일을 확인해 주세요.'; return; }
      if (!$('oAgree').checked) { msg.textContent = '안내 항목에 동의해 주세요.'; return; }
      var btn = $('oSend'); btn.disabled = true; msg.textContent = '접수하는 중…';
      fetch(PAY.endpoint, { method: 'POST', headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ name: name, email: email, cond: q, agree: true }) })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (x) {
          if (!x.ok) throw new Error(x.j && x.j.error || '접수하지 못했습니다');
          var j = x.j, d = $('fdDone');
          f.hidden = true;
          d.innerHTML = '<h3>접수됐습니다. ' + PAY.hours + '시간 안에 입금해 주세요</h3><dl><dt>신청번호</dt><dd>' + esc(j.id) + '</dd><dt>입금 계좌</dt><dd>' + esc(PAY.acct) + '</dd>' +
            '<dt>입금 금액</dt><dd>' + esc(won(j.total)) + '</dd><dt>입금자명</dt><dd>' + esc(j.name) + '</dd><dt>입금 기한</dt><dd>신청 후 ' + PAY.hours + '시간 안</dd></dl>' +
            '<p class="fd-mute">입금이 확인되면 ' + PAY.hours + '시간 안에 리포트를 ' + esc(email) + '로 보내 드립니다. 신청번호를 적어 두세요.</p>';
          d.hidden = false;
          ga('finder_order_submit', { band: q.band, budget: q.budget });
        })
        .catch(function (err) { btn.disabled = false; msg.textContent = err.message + ' — 잠시 뒤 다시 시도해 주세요.'; });
    });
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
    $('go').addEventListener('click', function () { if (MODE === 'sample') MODE = 'free'; run(); });
    (window.FINDER_DATA ? Promise.resolve(window.FINDER_DATA) : fetch('/finder/data.json', { cache: 'no-cache' }).then(function (r) { return r.json(); })).then(function (d) {
      DATA = d;
      buildRegions(d);
      if (window.FINDER_ORDER) {                         // 구매자에게 보내는 리포트(조건 고정·전체 공개)
        MODE = 'order'; document.body.classList.add('fd-order-mode');
        var o = window.FINDER_ORDER, h1 = document.querySelector('.finder-page h1'), lede = document.querySelector('.finder-page .calc-lede');
        if (h1) h1.textContent = '맞춤 분석 리포트';
        if (lede) lede.textContent = '신청번호 ' + o.id + ' · ' + o.issued + ' 발행. 신청하신 조건으로 고른 단지와 분석입니다. 발행 당시 KB시세 기준이라 다시 열어도 내용이 바뀌지 않습니다.';
        applyCond(o.cond); run();
      } else if (/[?&]sample=1/.test(location.search)) { // 샘플 리포트
        MODE = 'sample'; applyCond(SAMPLE); run();
        setTimeout(function () { var r = $('fdReport'); if (r) r.scrollIntoView({ block: 'start' }); }, 300);
      }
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
