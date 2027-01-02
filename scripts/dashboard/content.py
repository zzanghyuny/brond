"""브동산 콘텐츠 제작·재고·배포 현황 칸. 입력 content.json: [{t:유형, n:이름, made:만든 날, s:done|stock|hold}]."""
import json,os,datetime as dt
D=os.path.dirname(os.path.abspath(__file__))
I=json.load(open(os.path.join(D,'content.json'),encoding='utf-8'))
TYPES=['청약 언박싱','정보·교통 글','미분양 랭킹','미분양 통계','랭킹 쇼츠','대장 아파트 변천사','도시이야기','공매 브리핑','BRAND INSIGHT','살까말까','3D 집들이 홍보']
CYCLE={'청약 언박싱':'새 공고마다','정보·교통 글':'교통 하루 1편','미분양 랭킹':'월 5회','미분양 통계':'월 1회','랭킹 쇼츠':'이틀 1편','대장 아파트 변천사':'1편 반응 본 뒤 결정','도시이야기':'세계 주 1회(화)·국내 이틀 1편','공매 브리핑':'주 1회(금)','BRAND INSIGHT':'주 1편(수)','살까말까':'매일 1편 · 살림템 주 3편','3D 집들이 홍보':'수시'}
import datetime as dt
TODAY=dt.date.fromisoformat(json.load(open(os.path.join(D,'state.json'),encoding='utf-8'))['date'])
def md(x): return f'{x.month}/{x.day}'
MON=TODAY-dt.timedelta(TODAY.weekday())
WEEKS=[(md(w)+'~'+(md(w+dt.timedelta(6)) if w<MON else ''),w.isoformat(),(w+dt.timedelta(6)).isoformat()) for w in (MON-dt.timedelta(7*i) for i in range(0,5))]
MONTHS=[]
for ym in sorted({x["made"][:7] for x in I},reverse=True): MONTHS.append((f'{int(ym[5:])}월',ym+'-01',ym+'-31'))
def cnt(t=None,a='2000-01-01',b='2099-01-01'):
    r=[x for x in I if (t is None or x['t']==t) and a<=x['made']<=b]
    return len(r),sum(x['s']=='done' for x in r),sum(x['s']=='stock' for x in r),sum(x['s']=='hold' for x in r)
def acc(t,b): return sum(x['s']=='stock' and (t is None or x['t']==t) and x['made']<=b for x in I)
def cell(c,k):
    n,p,s,h=c
    top=f'<b>제작 {n}</b><span class="sub">게시 {p}'+(f' · 보류 {h}' if h else '')+'</span>' if n else '<b class="ok0">–</b>'
    return f'<td class="num">{top}<span class="sub">'+(f'<em>재고 누적 {k}</em>' if k else '재고 누적 0')+'</span></td>'
def matrix(P):
    hd=''.join(f'<th class="num">{p[0]}</th>' for p in P)
    body=''.join(f'<tr><th>{t}</th>'+''.join(cell(cnt(t,a,b),acc(t,b)) for _,a,b in P)+'</tr>' for t in TYPES)
    tot='<tr class="tot"><th>합계</th>'+''.join(cell(cnt(None,a,b),acc(None,b)) for _,a,b in P)+'</tr>'
    return f'<div class="mx"><table><thead><tr><th>콘텐츠</th>{hd}</tr></thead><tbody>{tot}{body}</tbody></table></div>'
def section():
    n,p,s,h=cnt()
    top=''.join(f'<div class="kpi{" hero" if i==2 else ""}"><div class="k">{k}</div><div class="v">{v}건</div></div>' for i,(k,v) in enumerate([('제작',n),('배포(게시)',p),('재고',s),('보류',h)]))
    rows=''
    for t in TYPES:
        a,b,c,e=cnt(t); last=max(x['made'] for x in I if x['t']==t)
        rows+=f'<tr><th>{t}<span class="sub">{CYCLE[t]} · 최근 제작 {int(last[5:7])}/{int(last[8:])}</span></th><td class="num">{a}</td><td class="num">{b}</td><td class="num{" stk" if c else " ok0"}">{c}</td></tr>'
    st=''.join(f'<li><span class="w">{a}</span> {b}</li>' for a,b in json.load(open(os.path.join(D,'state.json'),encoding='utf-8'))['stock'])
    return f'''<section id="content">
<div class="sec-h"><h2>부동산 콘텐츠 현황</h2><span>브동산 · 11/27부터 {md(TODAY)} 아침까지 · 1건 = 드라이브 폴더 1개</span></div>
<div class="kpis c4">{top}</div>
<div class="tabs"><input type="radio" name="p" id="pw" checked><label for="pw">주간</label><input type="radio" name="p" id="pm"><label for="pm">월간</label><input type="radio" name="p" id="pt"><label for="pt">유형별 누적</label>
<div class="pane w">{matrix(WEEKS)}</div>
<div class="pane m">{matrix(MONTHS)}</div>
<div class="pane t"><div class="mx"><table><thead><tr><th>콘텐츠</th><th class="num">제작</th><th class="num">게시</th><th class="num">재고</th></tr></thead><tbody>{rows}</tbody></table></div></div></div>
<div class="mini">제작·게시는 그 주(달)에 <b>만든 것</b> 기준입니다. <b>재고 누적</b>은 지금 남아 있는 재고를 만든 날 순서로 쌓은 수라서, 맨 왼쪽 최근 칸이 지금 재고 전체입니다. 게시 = [게시완료] 표시 또는 업로드 주소 있음(일부 채널만 올린 것 포함, 카드뉴스 미게시는 게시로 봄). 보류 = 새 형식으로 다시 만들기로 한 도시이야기 예전 판.</div>
<div class="log" style="margin-top:12px"><h3>지금 재고</h3><ul>{st}</ul></div>
</section>'''
CSS='''<style>
.kpis.c4{grid-template-columns:repeat(4,1fr);margin:0 0 14px;gap:8px}.kpis.c4 .kpi{padding:10px 12px}.kpis.c4 .v{font-size:22px}
.tabs>input{position:absolute;opacity:0}.tabs>label{display:inline-block;border:1px solid var(--hair);border-radius:999px;padding:6px 16px;margin:0 6px 10px 0;font-weight:800;font-size:13px;cursor:pointer}
.tabs>input:checked+label{background:var(--ink);color:#fff;border-color:var(--ink)}
.tabs .pane{display:none}#pw:checked~.pane.w,#pm:checked~.pane.m,#pt:checked~.pane.t{display:block}
.mx{overflow-x:auto;border:1px solid var(--hair);border-radius:12px}.mx table{font-size:13.5px}.mx td,.mx th{padding:8px 9px}
.mx th:first-child{position:sticky;left:0;background:#fff;text-align:left;min-width:92px}
.mx tbody th{font-size:13px;color:var(--ink);border-bottom:1px solid var(--hair)}
.mx tr.tot>*{background:var(--brass-tint)!important}.mx td .sub{white-space:nowrap;font-size:11px}.mx em{font-style:normal;font-weight:800;color:var(--brass-ink)}
.mx td.stk{font-weight:800;color:var(--brass-ink)}
@media (max-width:600px){.kpis.c4{grid-template-columns:repeat(2,1fr)}}
</style>'''
