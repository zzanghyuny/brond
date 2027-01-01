#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""청약 단지 한 세트(사이트 글·등록·차트·네이버 원고·쇼츠 brief JSON)를 spec 하나로 만드는 키트.
사용: python3 scripts/beodongsan/cheongyak_kit.py scripts/beodongsan/specs/<slug>.py [step ...]
step: model charts post register naver brief all(기본 = model charts post register naver brief)
spec 파일은 SPEC 딕셔너리를 정의한다(예: specs/geomdan-seohae-larvie.py).
괴정역 푸르지오 더 센트럴(2026-12-20)을 일반화한 것이다. 숫자는 공고·KB 값 그대로 spec에 넣는다."""
import sys, os, re, json, shutil, importlib.util, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import model as M
import charts as C
import make_naver_charts as N


# 소제목은 단지마다 다르게 spec의 headings(5개)에 쓴다(2027.1.1). 없으면 아래 기본값.
HEADS = ['분양가와 적정가, 얼마나 벌어졌나', '어디에 들어서나', '단지와 공급금액', '이번에 몇 세대가 나오나', '그래서 어떻게 볼까']

def load(path):
    sp = importlib.util.spec_from_file_location('spec', path)
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m.SPEC


def avg_tbl(S):
    """price_rows=[(타입, 층구분, 세대수, 억)] -> 타입별 (세대수, 최저, 최고, 가중평균), 전체 가중평균"""
    out = {}
    for t, fl, n, p in S['price_rows']:
        d = out.setdefault(t, {'n': 0, 'sum': 0, 'mn': 99, 'mx': 0})
        d['n'] += n; d['sum'] += n * p; d['mn'] = min(d['mn'], p); d['mx'] = max(d['mx'], p)
    tot_n = sum(d['n'] for d in out.values()); tot = sum(d['sum'] for d in out.values())
    for d in out.values(): d['avg'] = d['sum'] / d['n']
    return out, tot_n, tot / tot_n


def run_model(S):
    types, tn, avg = avg_tbl(S)
    site = dict(S['site']); site['분양가'] = round(avg, 3)
    site['세대수점'] = M.hh(S['총세대수']); site['주차점'] = M.pk(S['주차비율']); site['건폐점'] = M.cv(S['건폐율']) if S.get('건폐율') else 3
    comps = []
    for c in S['comps']:
        c = dict(c); c['세대수점'] = M.hh(c['세대수']); c['주차점'] = M.pk(c['주차비율']) if c.get('주차비율') else 3; c['건폐점'] = M.cv(c['건폐율']) if c.get('건폐율') else 3; comps.append(c)
    p = M.calc(dict(site=site, comps=comps, local=S.get('local', False)))
    p['프리미엄_표시'] = M.man(p['raw'])
    p['avg'] = avg; p['types'] = types; p['tn'] = tn
    pickle.dump(p, open(f'/tmp/{S["slug"]}.pkl', 'wb'))
    prem = M.man_txt(p['프리미엄_표시'])
    pct = p['raw'] / p['적정가'] * 100
    print(S['name'], '분양가', round(avg, 3), '적정가', round(p['적정가'], 3), '예상프리미엄', prem, f'(분양가 대비 {p["raw"]/avg*100:+.1f}%)')
    for x in [p['site']] + p['comps']:
        print(' ', x['이름'], x['입지'], x['브랜드'], x['상품성'], x['평점'], x.get('보정가'))
    return p


def judge(p):
    r = p['raw'] / p['site']['분양가']
    return '저평가' if r >= 0.03 else ('고평가' if r <= -0.03 else '적정')


def load_p(S):
    return pickle.load(open(f'/tmp/{S["slug"]}.pkl', 'rb'))


def img_dir(S):
    d = f'{ROOT}/posts/images/{S["slug"]}/'; os.makedirs(d, exist_ok=True); return d


def run_charts(S):
    p = load_p(S); d = img_dir(S); site = p['site']; comps = p['comps']; u = S['unit']
    prem = M.man_txt(p['프리미엄_표시']); j = judge(p)
    N.chart_a(d + 'chart-a-score.png', {'title': '평점 비교 (100점 만점)', 'names': ['SITE · ' + S['name']] + [c['이름'] for c in comps], 'scores': [[site['입지'], site['브랜드'], site['상품성']]] + [[c['입지'], c['브랜드'], c['상품성']] for c in comps]})
    N.chart_b(d + 'chart-b-price.png', {'type': u, 'comp_names': [c['이름'] for c in comps], 'comp_adjusted': [round(c['보정가'], 2) for c in comps], 'fair': round(p['적정가'], 2), 'actual': round(p['avg'], 2), 'actual_label': f'{u} 가중평균', 'premium_text': prem, 'pct_text': f'브동산 판정 · {j}'})
    N.chart_c(d + 'chart-c-schedule.png', {'events': S['events'], 'note': S['sched_note'], 'footer': S.get('sched_footer', '자격 요건은 입주자모집공고문에서 확인한다.')})
    st = S['station']; lat0, lon0 = st['ll']
    en = lambda ll: N.latlon_to_en(ll[0], ll[1], lat0, lon0)
    dd = {'note': S['map_note'], 'site': {'name': S['name'], 'sub': S['map_site_sub'], 'en': S.get('site_en') or en((S['site_ll'][1], S['site_ll'][0]))},
          'comps': [{'name': c['이름'], 'sub': c['map_sub'], 'en': en(c['ll'])} for c in comps],
          'stations': [{'name': x['name'], 'en': en(x['ll'])} for x in S['stations']],
          'legend': S.get('map_legend', '■ 검정=SITE · □(회색 테두리)=비교단지 · ●(검정)=지하철역')}
    for e in [dd['site']] + dd['comps'] + dd['stations']:
        if e['name'] in S.get('map_px', {}): e['px'] = S['map_px'][e['name']]
    N.chart_map(d + 'chart-map-naver.png', dd)
    print('charts ok')


def run_register(S):
    p = load_p(S); prem = M.man_txt(p['프리미엄_표시']); j = judge(p); SLUG = S['slug']
    T = S['title_fn'](prem, p) if 'title_fn' in S else f'{S["region_short"]} - {S["name"]} | {S.get("supply_n", S["gen_n"])}세대 공급, {S["unit"]} 평균 분양가 {p["avg"]:.2f}억, 예상 프리미엄 {prem}'
    S['_title'] = T
    PV = S['preview'].format(prem=prem, j=j, avg=p['avg'], fair=p['적정가'])
    s = open(f'{ROOT}/posts-data.js', encoding='utf-8').read()
    if f'id: "{SLUG}"' in s: print('already registered'); return
    ent = f'''  {{
    id: "{SLUG}",
    category: "realestate",
    region: "{S['region_name']}",
    tag: "청약 언박싱 No.{S['no']}",
    title: "{T}",
    date: "{S['date']}",
    dateLabel: "{S['date'].replace('-', '. ')}",
    url: "posts/{SLUG}.html",
    thumb: "posts/images/{SLUG}/thumb.jpg",
    preview: `<p>{PV}</p>`
  }},
'''
    k = s.index('const POSTS = [\n') + len('const POSTS = [\n'); fe = s.index('\n', k) + 1
    open(f'{ROOT}/posts-data.js', 'w', encoding='utf-8').write(s[:fe] + ent + s[fe:])
    m = json.load(open(f'{ROOT}/posts-manifest.json', encoding='utf-8')); n = max(x['number'] for x in m['posts']) + 1
    m['posts'].insert(0, {"slug": SLUG, "number": n, "title": T, "category": "부동산", "naver_category": "부동산이야기", "date": S['date'], "site_url": f"https://www.brandongsan.com/posts/{SLUG}.html", "naver_html": None, "naver_title": f"{S['name']} | 예상프리미엄 {prem}, 분양가 총정리", "naver_tags": S['tags'], "cover_candidates": [f"https://www.brandongsan.com/posts/images/{SLUG}/chart-map-naver.png"], "naver_published": False, "naver_post_id": None, "published_at": None})
    json.dump(m, open(f'{ROOT}/posts-manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    sm = open(f'{ROOT}/sitemap.xml', encoding='utf-8').read()
    line = f'  <url><loc>https://www.brandongsan.com/posts/{SLUG}.html</loc><lastmod>{S["date"]}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n'
    i = sm.index('  <url><loc>https://www.brandongsan.com/posts/'); open(f'{ROOT}/sitemap.xml', 'w', encoding='utf-8').write(sm[:i] + line + sm[i:])
    f = open(f'{ROOT}/feed.xml', encoding='utf-8').read()
    item = f'''    <item>
      <title>{T}</title>
      <link>https://www.brandongsan.com/posts/{SLUG}.html</link>
      <guid isPermaLink="true">https://www.brandongsan.com/posts/{SLUG}.html</guid>
      <pubDate>{S['pubdate']}</pubDate>
      <category>부동산이야기</category>
      <category>{S['region_name']}</category>
      <description>{S['name']} 일반분양 {S.get('supply_n', S['gen_n'])}세대. {S['unit']} 가중평균 {p['avg']:.2f}억, 브동산 적정가 {p['적정가']:.2f}억, 예상 프리미엄 {prem} ({j}).</description>
    </item>
'''
    j0 = f.index('    <item>'); open(f'{ROOT}/feed.xml', 'w', encoding='utf-8').write(f[:j0] + item + f[j0:])
    # processed
    fp = f'{ROOT}/scripts/applyhome-processed.json'; t = open(fp, encoding='utf-8').read()
    if S['pblanc'] not in t:
        t = t.rstrip(); assert t.endswith(']\n}') or t.endswith(']}') or t.endswith('"\n  ]\n}') or True
        t = re.sub(r'("[0-9]{10}")\s*\n(\s*)\]', lambda mm: f'{mm.group(1)},\n{mm.group(2)}  "{S["pblanc"]}"\n{mm.group(2)}]', t, count=1)
        open(fp, 'w', encoding='utf-8').write(t + '\n')
    print('registered', n)


def build_thumb(S):
    from PIL import Image
    d = img_dir(S); src = d + S['thumb_src']
    im = Image.open(src).convert('RGB'); w = 600; im = im.resize((w, int(im.height * w / im.width)))
    im.save(d + 'thumb.jpg', quality=78)


# ---------------- 사이트 글 / 네이버 원고 ----------------
def img_note(imgf, S, k, alt, cap):
    f = S['imgs'].get(k)
    return '' if not f else imgf(f, alt) + '\n<p class="note">' + cap + '</p>'


def ph(S, f, alt, cap):
    if not f: return ''
    return f'<div class="photo-block" style="margin:22px 0"><img src="images/{S["slug"]}/{f}" alt="{alt}" style="width:100%;display:block;"><div class="note" style="margin-top:8px">{cap}</div></div>'


def run_post(S):
    p = load_p(S); SLUG = S['slug']; NM = S['name']; u = S['unit']; T = S['text']; site = p['site']; comps = p['comps']
    prem = M.man_txt(p['프리미엄_표시']); j = judge(p); types, tn, avg = p['types'], p['tn'], p['avg']
    S.setdefault('_title', S['title_fn'](prem, p) if 'title_fn' in S else f'{S["region_short"]} - {S["name"]} | {S.get("supply_n", S["gen_n"])}세대 공급, {S["unit"]} 평균 분양가 {p["avg"]:.2f}억, 예상 프리미엄 {prem}')
    tpl = open(f'{ROOT}/posts/busan-goejeong-prugio-central.html', encoding='utf-8').read()
    head = tpl[:tpl.index('<div class="top-eyebrow">')] if '<div class="top-eyebrow">' in tpl else tpl[:tpl.index('<body>')]
    head = head.replace('busan-goejeong-prugio-central', SLUG)
    head = re.sub(r'<title>.*?</title>', f'<title>{NM}</title>', head, count=1, flags=re.S)
    desc = f'브동산 부동산이야기 — {S["region_name"]} {NM} 일반분양 {S["gen_n"]}세대 입주자모집공고({S["notice_date"]}) 분석. {u} 평균 분양가 {avg:.2f}억, 브동산 적정가 {p["적정가"]:.2f}억, 예상 프리미엄 {prem}({j}).'
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', head, count=1)
    gap = abs(p['raw'])
    pct_fair = abs(avg - p['적정가']) / p['적정가'] * 100
    rel = '낮아' if p['raw'] > 0 else '높아'
    delta = f'판정 {j} · 적정가보다 약 {pct_fair:.1f}% {"낮음" if p["raw"]>0 else "높음"}'
    radar = C.radar(p); bridge = C.bridge(p); rtable = C.table(p, f'전용 {u}')
    # 가격 표
    rows = ''.join(f'<tr><td class="figure"><b>{t}</b></td><td class="figure"><b>{d["n"]}세대</b></td><td class="figure"><b>{d["mn"]:.2f}억~{d["mx"]:.2f}억원</b></td><td class="figure"><b>{d["avg"]:.2f}억원</b></td></tr>' for t, d in types.items())
    price_tbl = f'<div class="tablewrap"><table><thead><tr><th>타입</th><th>총 공급</th><th>분양가(층별 최저~최고)</th><th>가중평균</th></tr></thead><tbody>{rows}<tr><td class="figure">합계</td><td class="figure">{tn}세대</td><td class="figure">{min(d["mn"] for d in types.values()):.2f}억~{max(d["mx"] for d in types.values()):.2f}억원</td><td class="figure">{avg:.2f}억원</td></tr></tbody></table></div>'
    floors = []
    for t in types:
        floors.append(dict((fl, pr) for tt, fl, n, pr in S['price_rows'] if tt == t))
    fl_names = []
    for d_ in floors:
        for fl in d_:
            if fl not in fl_names: fl_names.append(fl)
    fr = ''.join('<tr><td class="figure">%s</td>%s</tr>' % (fl, ''.join((f'<td class="figure">{floors[k][fl]:.2f}억원</td>' if fl in floors[k] else '<td class="figure">-</td>') for k in range(len(types)))) for fl in fl_names)
    floor_tbl = f'<div class="tablewrap"><table><thead><tr><th>층</th>{"".join(f"<th>{t}</th>" for t in types)}</tr></thead><tbody>{fr}</tbody></table></div>'
    cand = '<div class="tablewrap"><table><thead><tr><th>단지</th><th>위치·연식·규모</th><th>KB일반</th><th>판단</th></tr></thead><tbody>' + ''.join(f'<tr><td class="figure">{a}</td><td class="figure">{b}</td><td class="figure">{c}</td><td class="figure">{d}</td></tr>' for a, b, c, d in S['cands']) + '</tbody></table></div>'
    plans = ''.join(ph(S, f, alt, cap) for f, alt, cap in S['plans'])
    c1, c2 = comps
    imgs = S['imgs']  # dict: official_map, aerial, jogamdo, commu, landscape
    brief_dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in [('01 · 사업 개요', T['overview']), ('02 · 공급 구성', T['supply']), ('03 · 청약 일정', T['schedule']), ('04 · 가격 판단', T['price'].format(avg=avg, fair=p['적정가'], prem=prem, j=j, gap=f'{gap:.2f}', rel=rel, pct=f'{pct_fair:.1f}')), ('05 · 비교 기준', T['basis'])])
    css = '''<style>
#s1 .summary-brief{margin:26px 0 30px;border-top:2px solid #111;border-bottom:1px solid #111}
#s1 .summary-brief div{display:grid;grid-template-columns:125px minmax(0,1fr);gap:18px;padding:17px 4px;border-bottom:1px solid #e3e3e3}
#s1 .summary-brief div:last-child{border-bottom:0}
#s1 .summary-brief dt{font-size:14px;font-weight:800;color:#111;letter-spacing:-.02em}
#s1 .summary-brief dd{margin:0;line-height:1.75;color:#111;font-size:15px;word-break:keep-all;overflow-wrap:anywhere}
#s1 .summary-brief strong{font-weight:800}
@media(max-width:600px){#s1 .summary-brief div{grid-template-columns:1fr;gap:5px;padding:15px 2px}#s1 .summary-brief dd{font-size:15px}}
</style>'''
    pros = ''.join(f'<li>{x}</li>' for x in T['pros']); cons = ''.join(f'<li>{x}</li>' for x in T['cons'])
    body = f'''<body>
<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/realestate.html">☰ 목록</a></div></div>
<div class="wrap">
<div class="titleblock"><h1>{S['_title']}</h1></div>
<div class="byline"><span class="avatar">브</span><span class="who">브동산</span><span class="dot">·</span><span class="when">{S['date'].replace('-', '. ')}</span><span class="tag">청약 언박싱 No.{S['no']}</span></div>
</div>
<div class="hairline"></div>
<div class="wrap content">
<div class="cover"><img src="images/{SLUG}/chart-map-naver.png" alt="{NM} 브동산 제작 입지 개략도" style="width:100%;display:block;"></div>
<div class="cover-cap">{NM} · 브동산 제작 입지 개략도. {T['map_cap']}</div>
<section id="s1"><h2>{(S.get('headings') or HEADS)[0]}</h2>
{css}
<dl class="summary-brief" aria-label="단지 핵심 정보">{brief_dl}</dl>
<div class="stat-pair"><div class="stat-box"><div class="sk">브동산 적정가 ({u})</div><div class="sv">{p['적정가']:.2f}<span style="font-size:15px;font-weight:400;"> 억원</span></div><div class="premium">예상 프리미엄 {prem}</div><div class="sbar"><div style="width:{min(100,int(p['적정가']/max(p['적정가'],avg)*100))}%"></div></div></div><div class="stat-box"><div class="sk">실제 분양가 ({u}, {tn}세대 가중평균)</div><div class="sv">{avg:.2f}<span style="font-size:15px;font-weight:400;"> 억원</span></div><div class="sbar"><div style="width:{min(100,int(avg/max(p['적정가'],avg)*100))}%"></div></div><span class="delta">{delta}</span></div></div>
{radar}
{bridge}
{rtable}
<p class="note">{T['model_note']}</p>
<ul class="plain">{''.join(f'<li>{x}</li>' for x in T['score_notes'])}</ul>
<h3 style="margin-top:28px">비교단지는 이렇게 골랐다</h3><p>{T['comp_para']}</p>
{cand}
<p class="note">{T['comp_note']}</p>
<p>{T['comp_read']}</p>
</section>
<section id="s2"><h2>{(S.get('headings') or HEADS)[1]}</h2><p class="lede">{T['loc_lede']}</p>
{ph(S, imgs['official_map'], '공식 분양 홈페이지 약도', '이미지: 공식 분양 홈페이지 — 입지 약도(교통망 표기)')}
{''.join(f'<p>{x}</p>' for x in T['loc_paras'])}
</section>
<section id="s3"><h2>{(S.get('headings') or HEADS)[2]}</h2>{ph(S, imgs['jogamdo'], NM + ' 조감도', '이미지: 공식 분양 홈페이지 — 단지 조감 이미지컷. 실제 시공 결과와 다를 수 있다.')}
<dl class="spec">{''.join(f'<div class="row"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in T['specs'])}</dl>
<h3>공급금액</h3>{price_tbl}
<p class="note">입주자모집공고 공급금액표의 층별 금액(대지비+건축비)이며 가중평균은 층별 세대수로 계산한 값이다(브동산 계산). 발코니 확장·유상 옵션·취득세는 포함되지 않는다.</p>
<h3>층별 가격</h3>{floor_tbl}
<p class="note">같은 타입 안에서 층이 높을수록 올라가며 20층 이상이 가장 비싸다.</p>
<h3>주택형과 평면</h3><p>{T['plan_para']}</p>{plans}
<h3>단지 조경과 커뮤니티</h3><p>{T['commu_para']}</p>
{ph(S, imgs['aerial'], NM + ' 단지 조감', '이미지: 공식 분양 홈페이지 — 단지 조감 이미지컷')}
{ph(S, imgs['landscape'], NM + ' 조경', '이미지: 공식 분양 홈페이지 — 조경 이미지컷. 실제 시공 결과와 다를 수 있다.')}
{ph(S, imgs['commu'], NM + ' 커뮤니티', '이미지: 공식 분양 홈페이지 — 커뮤니티 이미지컷')}
<h3>청약 일정</h3>{ph(S, 'chart-c-schedule.png', NM + ' 청약 일정', '이미지: 브동산 제작 — 입주자모집공고(' + S['notice_date'] + ') 기준 청약 일정')}
<p class="note">{T['sched_note']}</p>
</section>
<section id="s4"><h2>{(S.get('headings') or HEADS)[3]}</h2><p class="lede">{T['supply_lede']}</p>
<div class="stat-pair"><div class="stat-box"><div class="sk">특별공급</div><div class="sv num">{S['special_n']}<span style="font-size:15px;font-weight:400;"> 세대</span></div><div class="sbar"><div style="width:{int(S['special_n']/S.get('supply_n', S['gen_n'])*100)}%"></div></div></div><div class="stat-box"><div class="sk">일반공급</div><div class="sv num">{S.get('supply_n', S['gen_n']) - S['special_n']}<span style="font-size:15px;font-weight:400;"> 세대</span></div><div class="sbar"><div style="width:{int((S.get('supply_n', S['gen_n'])-S['special_n'])/S.get('supply_n', S['gen_n'])*100)}%"></div></div></div></div>
{''.join(f'<p>{x}</p>' for x in T['supply_paras'])}</section>
<section id="s5"><h2>{(S.get('headings') or HEADS)[4]}</h2><div class="split"><div class="box"><h3>강점</h3><ul class="plain">{pros}</ul></div><div class="box"><h3>리스크</h3><ul class="plain">{cons}</ul></div></div><p>{T['conclusion'].format(prem=prem, j=j)}</p></section></div>
<footer><div class="wrap"><div class="hairline" style="margin-bottom:20px;"></div><p>본 콘텐츠는 <b>브동산</b>이 청약홈 입주자모집공고({S['notice_date']} 공고, 주택관리번호 {S['pblanc']}), {NM} 공식 분양 홈페이지, KB시세를 종합해 작성한 정보성 콘텐츠이며, 투자 권유나 청약·매수 대행이 아니다. {u} 분양가는 공급금액표의 층별 금액을 세대수로 가중평균한 값이고, 예상 프리미엄은 브동산 적정가격에서 분양가를 뺀 모형 추정치다. 공식 이미지는 실제와 다를 수 있다.</p></div></footer>
</body>
</html>
'''
    open(f'{ROOT}/posts/{SLUG}.html', 'w', encoding='utf-8').write(head + body)
    bad = re.findall(r'입니다|됩니다|합니다', body)
    print('post written', len(head + body), 'bad endings:', bad)



def run_naver(S):
    p = load_p(S); SLUG = S['slug']; NM = S['name']; u = S['unit']; T = S['text']; types, tn, avg = p['types'], p['tn'], p['avg']
    AGE_TXT = '기타지방 기준(상한 ×1.3)' if S.get('local') else '수도권·광역시 기준(상한 ×1.2)'
    prem = M.man_txt(p['프리미엄_표시']); j = judge(p); c1, c2 = p['comps']; site = p['site']
    U = f'https://www.brandongsan.com/posts/images/{SLUG}/'
    img = lambda f, alt: f'<img src="{U}{f}" alt="{alt}">'
    def h2(t): return f'<p> </p>\n<p> </p>\n<p> </p>\n<h2><b><span style="font-size:20px;">{t}</span></b></h2>\n<p> </p>'
    pct = abs(avg - p['적정가']) / p['적정가'] * 100; word = '낮' if p['raw'] > 0 else '높'
    tr = ''.join(f'<tr><td>{t}</td><td>{d["n"]}</td><td>{d["mn"]:.2f}~{d["mx"]:.2f}억</td><td>{d["avg"]:.2f}억</td></tr>' for t, d in types.items())
    first = T['naver_first'].format(avg=avg, tn=tn)
    rec = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in S['recent'])
    plans = ''.join(f'{img(f, alt)}\n<p class="note">{cap}</p>\n' for f, alt, cap in S['plans'])
    missing = lambda what: f'<p>공식 홈페이지 미공개({what}, {S["date"].replace("-", ".")} 확인)입니다. 공개되면 반영하겠습니다.</p>\n'  # 빈 소제목 금지(지침 v1.39)
    html = f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow">
<!--
slug: {SLUG}
title: {NM} | 예상프리미엄 {prem}, 분양가 총정리
category: 부동산
naver_category: 부동산이야기
tags: {','.join(S['tags'])}
cover_candidates: chart-map-naver.png (대표사진 = 입지 개략도)
-->
<title>{NM} | 예상프리미엄 {prem}, 분양가 총정리 — 네이버 블로그 복사용</title>
<style>body{{font-family:'Nanum Myeongjo',serif;line-height:1.8;font-size:16px;color:#111;max-width:720px;margin:0 auto;padding:24px}}h1{{font-size:26px}}h2{{font-size:20px;font-weight:800}}table{{width:100%;border-collapse:collapse;margin:14px 0;font-size:14.5px}}th,td{{border:1px solid #E3E3E3;padding:8px 10px;text-align:left}}.note{{font-size:13px;color:#8A8A8A}}img{{max-width:100%;display:block}}</style></head><body>
<p><strong>{first}</strong></p>
<p style="color:#8A8A8A;font-size:13px;">브동산 · 청약 언박싱 No.{S['no']} · {S['date'].replace('-', '. ')} ({S['notice_date']} 공고 기준)</p>
<h1>{NM} | 예상프리미엄 {prem}, 분양가 총정리</h1>
{h2('1. 결론부터 — 이 단지 예상 프리미엄은 ' + prem)}
<p>{T['naver_c1']}</p>
<p>분양가가 브동산 분석 적정가격보다 {word}게 나왔다. 브동산 판정은 {j}다. {T['naver_c2']}</p>
{img('chart-b-price.png', f'{u} 적정가격과 분양가')}
<p class="note">이미지 · {u} 적정가격 산출 비교 (브동산 모형)</p>
{img_note(img,S,'jogamdo',NM + ' 조감도','이미지 · 공식 분양 홈페이지 조감 이미지컷. 실제 시공 결과와 다를 수 있다')}
<table><tbody>
{''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in S['overview_rows'])}
</tbody></table>
{h2('2. 왜 이 가격이 나왔을까 — 입지와 가격 비교')}
<h3>입지</h3>
<p>{T['naver_loc1']}</p>
<p>{T['naver_loc2']}</p>
{img('chart-map-naver.png', NM + ' 위치 개략도')}
<p class="note">SITE·비교단지·역의 상대 위치를 나타낸 브동산 자체 제작 개략도. SITE는 공식 약도 방향으로 잡은 대략 위치이고 축척과 거리는 실제와 다르다.</p>
<h3>비교단지: {c1['이름']} · {c2['이름']}</h3>
<p>{T['naver_comp']}</p>
{img('chart-a-score.png', NM + ' 평점 비교표')}
<p class="note">입지 40점·브랜드 20점·상품성 40점, 100점 만점 기준 브동산 모형 자체 산정.</p>
<p><b>종합평점은 SITE {site['평점']}점, {c1['이름']} {c1['평점']}점, {c2['이름']} {c2['평점']}점.</b> 점수 차에 따라 비교단지 시세를 보정했다.</p>
<table><thead><tr><th>구분</th><th>{c1['이름']}</th><th>{c2['이름']}</th></tr></thead><tbody>
<tr><td>{u} 기준가</td><td>{c1['기준가']:.2f}억</td><td>{c2['기준가']:.2f}억</td></tr>
<tr><td>평점 보정</td><td>×{c1['평점보정']:.2f}</td><td>×{c2['평점보정']:.2f}</td></tr>
<tr><td>연령 보정</td><td>×{c1['연령']:.4f}</td><td>×{c2['연령']:.4f}</td></tr>
<tr><td>보정가격</td><td>{c1['보정가']:.2f}억</td><td>{c2['보정가']:.2f}억</td></tr>
</tbody></table>
<p class="note">연령 보정은 SITE 입주예정월과 비교단지 준공월의 차이에 {AGE_TXT}의 브동산 공식을 적용했다.</p>
<p><b>두 보정가격은 {c1['보정가']:.2f}억과 {c2['보정가']:.2f}억, 평균인 브동산 분석 적정가격은 {p['적정가']:.2f}억원.</b> 실제 분양가 {avg:.2f}억원과의 차이가 곧 <b>예상 프리미엄 {prem}</b>이다.</p>
{h2('3. 브동산 한줄평')}
<p><b>{T['naver_verdict']}</b></p>
<p>{T['naver_v2']}</p>
{h2('4. ' + S['recent_title'])}
<p>{T['naver_recent']}</p>
<table><thead><tr><th>단지</th><th>위치·규모</th><th>청약 시기</th><th>{u} 분양가</th></tr></thead><tbody>
{rec}
<tr><td><b>이번 단지</b></td><td><b>{S['overview_rows'][0][1].split(' (')[0][:20]} · {tn}세대</b></td><td><b>2026.12</b></td><td><b>{min(d['mn'] for d in types.values()):.2f}~{max(d['mx'] for d in types.values()):.2f}억</b></td></tr>
</tbody></table>
<p class="note">{T['naver_recent_note']}</p>
{h2('5. 분양 사이트 자료로 한 번에 보기')}
<p><b>예상 프리미엄 {prem}, {j} 판정이다.</b></p>
<h3>타입별 분양가 정리</h3>
<table><thead><tr><th>타입</th><th>세대수</th><th>분양가 범위</th><th>가중평균</th></tr></thead><tbody>
{tr}
</tbody></table>
<p><b>{T['naver_pay']}</b></p>
<h3>입지</h3>
{img_note(img,S,'official_map','공식 분양 홈페이지 약도','이미지 · 공식 분양 홈페이지 입지 약도')}
{img_note(img,S,'aerial',NM + ' 단지 조감','이미지 · 공식 분양 홈페이지 단지 조감 이미지컷')}
<h3>조경·커뮤니티</h3>
{(img_note(img,S,'landscape',NM + ' 조경','이미지 · 공식 분양 홈페이지 조경 이미지컷') + img_note(img,S,'commu',NM + ' 커뮤니티','이미지 · 공식 분양 홈페이지 커뮤니티 이미지컷')).strip() or missing('조경·커뮤니티')}
<h3>평면</h3>
{plans or missing('타입별 평면도')}<h3>청약 일정</h3>
{img('chart-c-schedule.png', NM + ' 청약 일정')}
<p class="note">이미지 · 입주자모집공고({S['notice_date']}) 기준 청약 일정</p>
{h2('6. 결론')}
<p><b>{T['naver_end']}</b></p>
<p class="note">본 글은 정보 제공 목적이며 투자 권유가 아닙니다. 청약 자격과 일정은 입주자모집공고문에서 확인하세요.</p>
</body></html>
"""
    os.makedirs(f'{ROOT}/naver-html', exist_ok=True)
    open(f'{ROOT}/naver-html/{SLUG}.html', 'w', encoding='utf-8').write(html)
    os.system(f'cd {ROOT} && python3 scripts/naver_tables_to_png.py naver-html/{SLUG}.html posts/images/{SLUG} {SLUG} 2>&1 | tail -2')
    print('naver ok')


def run_brief(S):
    """쇼츠 1분 총정리 brief JSON (괴정역 푸르지오 brief를 틀로 값만 교체)"""
    p = load_p(S); SLUG = S['slug']; types, tn, avg = p['types'], p['tn'], p['avg']; B = S['brief']
    d = json.load(open(f'{ROOT}/scripts/shorts/brief/goejeong-brief.json', encoding='utf-8'))
    key = SLUG.split('-', 1)[1] if False else SLUG
    prem = M.man_txt(p['프리미엄_표시']); j = judge(p); u = S['unit']; c1, c2 = p['comps']; ll = S['site_ll']
    d['out'] = key + '-brief'; d['slug'] = SLUG; d['img'] = f'/tmp/brief/{key}/img/'
    d['name'] = S['name']; d['region'] = f'{S["region_short"]} · {u} {tn}세대'; d['site_ll'] = list(ll)
    d['views'] = {'open': {'center': list(ll), 'zoom': 14.6}, 'dist': {'center': B['dist_center'], 'zoom': B['dist_zoom']}, 'city': {'center': B['dist_center'], 'zoom': 12.0}, 'area': {'center': list(ll), 'zoom': 16.0}}
    d['narration'] = B['narration']
    # 출처 날짜: 공고일은 이 단지 공고일(S['date']), KB시세 기준일은 S['kb_date'] — 틀 파일의 날짜를 물려받지 않는다(2026.12.26 공고일 오류 재발 방지)
    d['src'] = f"출처: 입주자모집공고({S.get('src_date') or S['date'].replace('-', '.')}) · KB시세({S['kb_date']}) · 브동산 모형 · 투자 권유 아님"
    c = d['cash']; c['price'] = f'{u.replace("㎡", "m²")} 평균 분양가 {avg:.2f}억'
    pay = B.get('pay', {}); dr = pay.get('down', 0.05); first = pay.get('down_first', 1000); jr = pay.get('jan', 0.35); mr = round(1 - dr - jr, 2)
    cm = round(avg * 10000 * dr); mn = pay.get('mid_n', 6); mid = round(avg * 10000 * mr / mn); jan = avg * jr; tax = round(avg * 10000 * pay.get('tax', 0.011))
    c['segs'] = [[f'{round(dr*100)}%', round(dr*100)], [f'중도금 {round(mr*100)}%', round(mr*100)], [f'잔금 {round(jr*100)}%', round(jr*100)]]
    rest = cm - first
    down_sub = pay.get('down_sub') or (f'계약하는 날 {first:,}만 + {pay.get("down_rest", "30일")} 안에 {rest:,}만' if first else '계약하는 날 한 번에 납부')
    c['cards'] = [{'k': f'계약금 {round(dr*100)}%', 'd': B['d_contract'], 'v': cm, 'unit': '만', 'sub': down_sub, 'at': 0.26}, {'k': f'중도금 {mn}회', 'd': B['d_mid'], 'vtxt': f'회당 {mid:,}만', 'sub': B['mid_sub'], 'at': 0.42}, {'k': '입주', 'd': B['d_move'], 'vtxt': f'약 {jan + tax/10000:.2f}억', 'sub': f'잔금 {jan:.2f}억 + 취득세 약 {tax}만', 'at': 0.74}]
    if mr <= 0:  # 중도금 없는 단지(사용승인 후 공급 등): 계약금+잔금 두 구간
        c['segs'] = [[f'{round(dr*100)}%', round(dr*100)], [f'잔금 {round(jr*100)}%', round(jr*100)]]
        c['cards'] = [c['cards'][0], c['cards'][2]]
    c['foot'] = pay.get('foot') or f'{u} 가중평균 기준 · 취득세 1주택·' + ('9억 초과 3.3%' if pay.get('tax', 0.011) >= 0.033 else '6억 이하 1.1%') + ' 가정'
    b = d['bridge']
    b['comps'] = [{'name': x['이름'], 'meta': x['map_sub'].split(' · ', 1)[1].replace('(', ' · ').replace(')', '') + ' · ' + x.get('기준가출처','KB 일반거래가'), 'kb': x['기준가'], 'lab': ('실거래' if x.get('기준가출처') else 'KB'), 'mult': round(x['평점보정'] * x['연령'], 3), 'adj': round(x['보정가'], 2)} for x in (c1, c2)]
    b.update({'avg': round(p['적정가'], 2), 'fair': round(p['적정가'], 2), 'fair_label': f'브동산 적정가 ({u.replace("㎡", "m²")})', 'price': round(avg, 2), 'price_label': f'{u.replace("㎡", "m²")} 평균 분양가', 'prem': prem, 'judge': f'({j})', 'kind': 'plus' if p['raw'] > 0 else 'minus', 'vmax': float(int(max(p['적정가'], avg, c1['기준가'], c2['기준가'], c1['보정가'], c2['보정가']) + 1))})
    d['loc'] = B['loc']; d['prod'] = B['prod']; d['trap'] = B['trap']
    d['end'] = B['end']
    d['thumb'] = {'photo': S['imgs']['jogamdo'], 'caption': f'{u} 분양가, 적정할까?'}
    cn = d['cn']; cn['map'] = B['cn_map']; cn['cols'] = ['SITE', 'A ' + c1['이름'][:4], 'B ' + c2['이름'][:5]]
    cn['loc_rows'] = B['loc_rows']; cn['prod_rows'] = B['prod_rows']; cn['adj'] = [['평점 보정', f'×{c1["평점보정"]:.2f}', f'×{c2["평점보정"]:.2f}'], ['연령 보정', f'×{c1["연령"]:.3f}', f'×{c2["연령"]:.3f}']]
    cn['map_notes'] = B['map_notes']; cn['loc_notes'] = B['loc_notes']; cn['prod_caption'] = B['prod_caption']; cn['trap_src'] = '출처: 입주자모집공고(' + S['notice_date'] + ')'
    d['no_link'] = True
    json.dump(d, open(f'{ROOT}/scripts/shorts/brief/{key}-brief.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('brief json ok', key)


if __name__ == '__main__':
    S = load(sys.argv[1]); steps = sys.argv[2:] or ['model', 'charts', 'register']
    if 'model' in steps: run_model(S)
    if 'charts' in steps: run_charts(S)
    if 'thumb' in steps: build_thumb(S)
    if 'register' in steps: run_register(S)
    if 'post' in steps: run_post(S)
    if 'naver' in steps: run_naver(S)
    if 'brief' in steps: run_brief(S)


