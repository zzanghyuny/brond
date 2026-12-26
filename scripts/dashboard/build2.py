#!/usr/bin/env python3
"""suenai 일일 업무보고 대시보드 생성기.
입력: state.json(그날 모은 숫자·활동), ledger.json(발생 수입 장부, 일 단위), deposits.json(사장님 입금 장부를 읽은 것)
출력: index.html (artifact로 publish)
"""
import json, html, datetime as dt, sys, os
D = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(D, 'state.json'), encoding='utf-8'))
L = json.load(open(os.path.join(D, 'ledger.json'), encoding='utf-8'))['rows']
DEP = json.load(open(os.path.join(D, 'deposits.json'), encoding='utf-8'))['rows']
e = html.escape
today = dt.date.fromisoformat(S['date']); yday = today - dt.timedelta(1)
mstart = yday.replace(day=1)
WD = '월화수목금토일'
BIZ = ['브동산', '효도노트', '멍냥노트', 'Soi Gia Du An']
BIZC = {'브동산': '#111111', '효도노트': '#8A8A8A', '멍냥노트': '#FFFFFF', 'Soi Gia Du An': '#C8A45C'}
BIZS = {'멍냥노트': '#555555'}

def won(v):
    return f'{v:,.0f}'

def ssum(rows):
    return sum(r['amount'] for r in rows)

def pick(src=None, biz=None, frm=None, to=None):
    out = []
    for r in L:
        d = dt.date.fromisoformat(r['date'])
        if src and r['source'] != src: continue
        if biz and r['biz'] != biz: continue
        if frm and d < frm: continue
        if to and d > to: continue
        out.append(r)
    return out

WAIT = '<span class="wait">{}</span>'

# ---------- 수입 표 ----------
rev_rows = []
last_grp = None
for m in S['rev_meta']:
    if m.get('group') and m['group'] != last_grp:
        rev_rows.append(f'<tr class="grp"><td colspan="6">{e(m["group"])}</td></tr>'); last_grp = m['group']
    rows_all = pick(m['source'], m['biz'])
    if rows_all or m.get('zero'):
        y = ssum(pick(m['source'], m['biz'], yday, yday)); mo = ssum(pick(m['source'], m['biz'], mstart, yday)); tot = ssum(rows_all)
        has_y = bool(pick(m['source'], m['biz'], yday, yday)) or m.get('zero')
        cells = [won(y) if has_y else WAIT.format('대기'), won(mo), won(tot)]
        cls = ['num' + ('' if v else ' ok0') for v in (y, mo, tot)]
    else:
        lab = m.get('wait', '대기')
        cells = [WAIT.format(lab)] * 3 if m.get('waiting') else ['—'] * 3
        cls = ['num'] * 3
    labs = ['어제', f'{yday.month}월 누적', '전체 누적']
    tds = ''.join(f'<td data-l="{labs[i]}" class="{cls[i]}">{cells[i]}</td>' for i in range(3))
    tag = f'<span class="tag {m.get("tagc", "")}">{e(m["tag"])}</span>' if m.get('tag') else ''
    sub = f'<span class="sub">{e(m["sub"])}</span>' if m.get('sub') else ''
    main = ' class="main"' if m.get('main') else ''
    first = f'<b>{e(m["source"])}</b>' if m.get('main') else e(m['source'])
    rev_rows.append(f'<tr{main}><td>{first}</td><td>{e(m["biz"])}</td>{tds}<td>{tag}{sub}</td></tr>')

# ---------- KPI ----------
m_tot = ssum(pick(frm=mstart, to=yday)); all_tot = ssum(L); y_tot = ssum(pick(frm=yday, to=yday))
dep_tot = sum(r['amount'] for r in DEP)
has_any = bool(L)
def kpi(k, v, s, hero=False):
    return f'<div class="kpi{" hero" if hero else ""}"><div class="k">{k}</div><div class="v">{v}</div><div class="s">{s}</div></div>'
kp = [
    kpi(f'{yday.month}월 누적 발생 수입', (won(m_tot) + ' 원') if has_any else '— 원', S['kpi_notes']['month'], True),
    kpi('전체 누적 발생 수입', (won(all_tot) + ' 원') if has_any else '— 원', S['kpi_notes']['total']),
    kpi('어제 발생 수입', (won(y_tot) + ' 원') if pick(frm=yday, to=yday) else '— 원', S['kpi_notes']['yday']),
    kpi('입금 누적', won(dep_tot) + ' 원', f'사장님 입력 {len(DEP)}건 · 수입 장부 시트'),
]

# ---------- 일별 발생 수입 막대 ----------
def daily_chart():
    days = [(mstart + dt.timedelta(i)) for i in range((yday - mstart).days + 1)]
    if not pick(frm=mstart, to=yday):
        return '<div class="empty">아직 입력된 발생 수입이 없습니다. 애드포스트 숫자가 들어오면 날마다 블로그별로 쌓여 그려집니다.</div>'
    w, h, l, t, r, b = 640, 200, 52, 14, 10, 26
    iw, ih = w - l - r, h - t - b
    per = {d: {bz: ssum(pick(frm=d, to=d, biz=bz)) for bz in BIZ} for d in days}
    mx = max(sum(v.values()) for v in per.values())
    if not mx:
        return f'<div class="empty">{yday.month}월 발생 수입은 아직 0원입니다. 수입이 생기면 날마다 블로그·사이트별 막대로 쌓입니다.</div>'
    step = 10 ** max(0, len(str(int(mx))) - 1); mx = ((int(mx) // step) + 1) * step
    bw = iw / max(len(days), 1) * 0.62
    o = [f'<div class="chartbox"><div class="legend">' + ''.join(f'<span><i style="background:{BIZC[bz]};border:{"1.2px solid #555" if bz in BIZS else "0"};height:9px;width:14px"></i>{bz}</span>' for bz in BIZ[:3]) + f'</div><svg viewBox="0 0 {w} {h}" class="bars">']
    for k in range(5):
        v = mx * k / 4; y = t + ih * (1 - v / mx)
        o.append(f'<line x1="{l}" x2="{w-r}" y1="{y:.1f}" y2="{y:.1f}" stroke="#E3E3E3"/><text x="{l-6}" y="{y+4:.1f}" text-anchor="end" class="ax">{won(v)}</text>')
    for i, d in enumerate(days):
        x = l + iw * (i + 0.5) / len(days) - bw / 2; acc = 0
        for bz in BIZ:
            v = per[d][bz]
            if not v: continue
            y0 = t + ih * (1 - (acc + v) / mx); hh = ih * v / mx; acc += v
            o.append(f'<rect x="{x:.1f}" y="{y0:.1f}" width="{bw:.1f}" height="{hh:.1f}" fill="{BIZC[bz]}" stroke="{BIZS.get(bz, 'none')}" stroke-width="1.2"><title>{d.month}/{d.day} {bz} {won(v)}원</title></rect>')
        if len(days) <= 12 or i % 5 == 0 or d == yday:
            o.append(f'<text x="{x+bw/2:.1f}" y="{h-6}" text-anchor="middle" class="ax">{d.month}/{d.day}</text>')
    o.append('</svg></div>')
    return ''.join(o)

# ---------- 입금 내역 ----------
def deposits():
    if not DEP:
        return ('<div class="empty">입금이 생기면 <b>suenai 입금 장부</b> 시트에 한 줄씩 적어 주세요 — 입금일 · 사업 · 수입원 · 금액 · 메모.'
                '<div class="mini">다음 날 08:30 보고에 자동으로 들어갑니다.</div></div>')
    rows = sorted(DEP, key=lambda r: r['date'], reverse=True)[:8]
    tr = ''.join(f'<tr><td>{e(r["date"])}</td><td>{e(r["biz"])}</td><td>{e(r["source"])}</td><td class="num">{won(r["amount"])}</td><td>{e(r.get("note", ""))}</td></tr>' for r in rows)
    return f'<div class="tablewrap"><table><thead><tr><th>입금일</th><th>사업</th><th>수입원</th><th class="num">금액</th><th>메모</th></tr></thead><tbody>{tr}</tbody></table></div>'

# ---------- 차트 ----------
G = S['ga']
def line_chart(series, labels, w=640, h=200, P=(36, 14, 24, 26)):
    l, t, r, b = P; iw = w - l - r; ih = h - t - b
    vals = [v for s in series for v in s['d'] if v is not None] or [1]
    mx = max(vals); mx = ((mx // 10) + 1) * 10
    n = len(labels); X = lambda i: l + iw * i / (n - 1); Y = lambda v: t + ih * (1 - v / mx)
    o = [f'<svg viewBox="0 0 {w} {h}" class="chart" role="img">']
    for k in range(5):
        v = mx * k / 4; y = Y(v)
        o.append(f'<line x1="{l}" x2="{w-r}" y1="{y:.1f}" y2="{y:.1f}" stroke="#E3E3E3"/><text x="{l-6}" y="{y+4:.1f}" text-anchor="end" class="ax">{int(v)}</text>')
    for i in range(0, n - 3, 7):
        o.append(f'<text x="{X(i):.1f}" y="{h-6}" text-anchor="middle" class="ax">{labels[i]}</text>')
    o.append(f'<text x="{X(n-1):.1f}" y="{h-6}" text-anchor="end" class="ax">{labels[-1]}</text>')
    for s in series:
        pts = [(X(i), Y(v)) for i, v in enumerate(s['d']) if v is not None]
        if not pts: continue
        o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{s["c"]}" stroke-width="{s.get("w", 2)}" {('stroke-dasharray="' + s['dash'] + '"') if s.get('dash') else ''} stroke-linejoin="round" stroke-linecap="round"/>')
        x, y = pts[-1]; o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{s.get("dot", s["c"])}" stroke="#fff" stroke-width="1.5"/>')
    o.append('</svg>'); return ''.join(o)

def spark(d, w=120, h=34, c='#111'):
    v = [x for x in d if x is not None]
    if len(v) < 2: return '<span class="tag">집계 시작</span>'
    mx = max(v) or 1; n = len(d)
    pts = [(w * i / (n - 1), h - 3 - (h - 6) * x / mx) for i, x in enumerate(d) if x is not None]
    x, y = pts[-1]
    return f'<svg viewBox="0 0 {w} {h}" class="spark"><polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{c}" stroke-width="1.6"/><circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="#C8A45C"/></svg>'

chart = line_chart([{'d': G['meong'], 'c': '#555555', 'dash': '6 4', 'w': 2}, {'d': G['hyodo'], 'c': '#8A8A8A'}, {'d': G['brond'], 'c': '#111111', 'w': 2.4, 'dot': '#C8A45C'}], G['labels'])

cards = []
for c in S['cards']:
    sp = spark(c['spark']) if c.get('spark') else (f'<span class="tag">{e(c["spark_tag"])}</span>' if c.get('spark_tag') else '')
    rows = ''.join(f'<div class="row"><span>{e(a)}</span><b>{b}</b></div>' for a, b in c['rows'])
    tag = f'<span class="tag {c.get("tagc", "")}">{e(c["tag"])}</span>' if c.get('tag') else ''
    cards.append(f'<div class="card{" lead-biz" if c.get("lead") else ""}"><h3>{e(c["name"])} {tag}</h3><div class="dom">{e(c["dom"])}</div>'
                 f'<div class="big"><div><div class="v">{c["big_v"]}</div><div class="l">{e(c["big_l"])}</div></div>{sp}</div><div class="rows">{rows}</div></div>')

def li(items):
    return ''.join(f'<li><span class="w">{e(i["w"])}</span>{(" — " + e(i["t"])) if i.get("t") else ""}{("<span class=sub>" + e(i["sub"]) + "</span>") if i.get("sub") else ""}</li>' for i in items)

checks = ''.join(f'<div class="chk{" need" if c.get("need") else ""}"><div class="n">{n+1}</div><div class="t"><b>{e(c["t"])}</b><span class="sub">{e(c.get("sub", ""))}</span></div><span class="who tag {"brass" if c.get("need") else ""}">{e(c["who"])}</span></div>' for n, c in enumerate(S['checks']))
plan = ''.join(f'<div><div class="t">{e(p["t"])}</div>{e(p["d"])}{("<div class=sub>" + e(p["sub"]) + "</div>") if p.get("sub") else ""}</div>' for p in S['plan'])

def tops():
    out = []
    for c in S.get('top', []):
        if c.get('items'):
            lis = ''.join(f'<li><span>{e(i["t"])}</span><b>{e(i["v"])}</b>{("<span class=s>" + e(i["sub"]) + "</span>") if i.get("sub") else ""}</li>' for i in c['items'])
            body = f'<ol>{lis}</ol>'
        else:
            body = f'<div class="mini">{e(c.get("empty", "어사이드 일일보고부터 채워집니다"))}</div>'
        out.append(f'<div class="top"><h3>{e(c["title"])}</h3><div class="p">{e(c["period"])}</div>{body}</div>')
    return ''.join(out)

style = open(os.path.join(D, 'style.css.part'), encoding='utf-8').read()
out = open(os.path.join(D, 'tpl2.html'), encoding='utf-8').read()
sys.path.insert(0, D); import content, blog
rep = {
    '{{BLOG}}': blog.section(),
    '{{CONTENT}}': content.section(), '{{CONTENT_CSS}}': content.CSS,
    '{{STYLE}}': style,
    '{{BANNER}}': (f'<div class="draft">{S["banner"]}</div>' if S.get('banner') else ''),
    '{{DATE_LONG}}': f'{today.year}. {today.month:02d}. {today.day:02d} ({WD[today.weekday()]})',
    '{{YDAY}}': f'{yday.month}.{yday.day:02d}', '{{TODAY_SHORT}}': f'{today.month}.{today.day:02d} ({WD[today.weekday()]})',
    '{{LEAD}}': S['lead'], '{{KPIS}}': ''.join(kp), '{{REV_ROWS}}': ''.join(rev_rows),
    '{{MON}}': f'{yday.month}월', '{{MONTH_LABEL}}': f'{yday.year}년 {yday.month}월', '{{DAILY_CHART}}': daily_chart(), '{{DEPOSITS}}': deposits(),
    '{{CARDS}}': ''.join(cards), '{{TOP}}': tops(), '{{CHART}}': chart,
    '{{CLAUDE}}': li(S['claude']), '{{CLAUDE_TAG}}': e(S['claude_tag']), '{{ASIDE}}': li(S['aside']), '{{ASIDE_TAG}}': e(S['aside_tag']),
    '{{CHECKS}}': checks, '{{PLAN}}': plan, '{{SOURCES}}': S['sources'], '{{GENERATED}}': e(S['generated']),
}
for k, v in rep.items(): out = out.replace(k, v)
assert '{{' not in out, [k for k in rep if k in out]
open(os.path.join(D, 'index.html'), 'w', encoding='utf-8').write(out)
print('ok', len(out), 'month', m_tot, 'total', all_tot)
