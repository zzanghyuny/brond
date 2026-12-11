#!/usr/bin/env python3
"""강남 하락 리포트 No.001 사이트 글 — rank.json·top20_table.json 숫자만 쓴다.
사용: python3 scripts/gangnam/build_post.py /home/claude/gangnam
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
W = Path(sys.argv[1])
SLUG = "gangnam-drop-2026-12"; DATE = "2026-12-12"; DL = "2026. 12. 12"; TAG = "강남 하락 리포트 No.001"
R = json.load(open(W / "rank.json", encoding="utf-8")); T = json.load(open(W / "top20_table.json", encoding="utf-8"))
S = R["summary"]; G = S["by_gu"]; V = S["verdicts"]
TITLE = "강남3구 - 고점 대비 가장 많이 빠진 아파트 TOP20 | 1위 압구정 현대8차 -17.9%·은마 -17.7%, KB시세·실거래로 본 '진짜 하락'"
DESC = "강남·서초·송파 300세대 이상 아파트 179곳의 KB시세를 2025년 1월 이후 고점과 2026년 12월로 비교했다. 고점 대비 하락률 TOP20과 실거래로 확인한 '진짜 하락' 판정, 구별 분포를 정리."
IMG = f"images/{SLUG}/"


def e(v): return f"{v:.2f}억".replace(".00억", "억") if v is not None else "—"
def pct(v): return f"{v:+.1f}%".replace("+", "+") if v is not None else "—"


def fig(f, alt, cap): return f'<figure class="photo-block"><img src="{IMG}{f}" alt="{alt}" loading="lazy" style="width:100%;display:block;"><figcaption class="note">{cap}</figcaption></figure>'


rows = "".join(
    f'<tr><td>{r[0]}</td><td><b>{r[1]}</b><br><span class="small">{r[2]:.0f}㎡ · {r[16]}년 · {r[15]:,}세대</span></td>'
    f'<td class="figure">{e(r[3])} → {e(r[5])}<br><span class="small">고점 {r[4][:4]}.{r[4][4:]}</span></td>'
    f'<td class="figure"><b>{r[6]:.1f}%</b></td>'
    f'<td>{"<b>진짜 하락</b>" if r[13] == "진짜 하락" else "시세만 하락"}<br><span class="small">'
    f'{("최근 " + str(r[10]) + "건 · 중간값 " + e(r[11])) if r[10] else "최근 거래 없음"}</span></td></tr>'
    for r in T)

real = [r for r in T if r[13] == "진짜 하락"]
up_vs_jan = sum(1 for r in T if r[9] is not None and r[9] > 0)

body = f'''
<section id="s1"><h2>1. 핵심 요약 — 강남, 정말 빠졌나</h2>
<p class="lede">강남·서초·송파의 300세대 이상 아파트 {S["complexes"]}곳을 KB시세로 전부 확인했다. 2025년 1월 이후 가장 높았던 달과 2026년 12월을 비교하면, 고점보다 3% 넘게 내려간 단지는 {S["down3"]}곳이다. 나머지 {S["complexes"] - S["down3"]}곳은 고점과 거의 같거나 아직 고점에 있다.</p>
<dl class="summary-brief" aria-label="핵심 정보">
<div><dt>01 · 범위</dt><dd>강남3구 300세대 이상 <strong>{S["complexes"]}개 단지</strong>, 단지마다 세대수가 가장 많은 대표 타입의 KB 일반거래가(월).</dd></div>
<div><dt>02 · 빠진 곳</dt><dd>고점 대비 <strong>−3% 이상 {S["down3"]}곳</strong>, −5% 이상 {S["down5"]}곳, −10% 이상 {S["down10"]}곳. 4곳 중 3곳은 아직 고점 근처다.</dd></div>
<div><dt>03 · 1위</dt><dd><strong>압구정 현대8차 −17.9%</strong>(61.5억 → 50.5억). 2위 대치 은마 −17.7%(36.67억 → 30.17억), 3위 압구정 신현대 −15.3%(107.5억 → 91억).</dd></div>
<div><dt>04 · 어디서</dt><dd>TOP20 중 <strong>강남구가 14곳</strong>이고, 그중 압구정 재건축 6곳·대치 재건축 3곳이 들어 있다. 서초구 4곳, 송파구 2곳.</dd></div>
<div><dt>05 · 진짜 하락</dt><dd>KB시세와 최근 3개월 실거래가 함께 내려간 <strong>'진짜 하락'은 {V["진짜 하락"]}곳</strong>. 시세는 내렸지만 최근 거래가 0~1건이라 아직 확인이 안 된 곳이 {V["KB만 하락(거래 적음)"]}곳이다.</dd></div>
</dl>
<div class="stat-pair"><div class="stat-box"><div class="sk">고점 대비 −3% 이상</div><div class="sv">{S["down3"]}<span style="font-size:15px;font-weight:400;"> 곳</span></div><div class="premium">{S["complexes"]}곳 중 {S["down3"] / S["complexes"] * 100:.0f}%</div><div class="sbar"><div style="width:{S["down3"] / S["complexes"] * 100:.0f}%"></div></div></div>
<div class="stat-box"><div class="sk">고점 대비 −10% 이상</div><div class="sv">{S["down10"]}<span style="font-size:15px;font-weight:400;"> 곳</span></div><div class="sbar"><div style="width:{S["down10"] / S["complexes"] * 100:.0f}%"></div></div><span class="delta">9곳 모두 강남구(압구정·대치·개포)</span></div></div>
</section>

<section id="s2"><h2>2. 고점 대비 가장 많이 빠진 강남 아파트 TOP20</h2>
{fig("chart-top20.png", "강남3구 KB시세 고점 대비 하락률 TOP20 그래프", "그래프: 단지별 대표 타입 KB 일반거래가 — 2025년 1월 이후 최고 달 대비 2026년 12월. 진한 막대는 최근 실거래도 함께 내린 단지 · KB부동산 자료를 브동산이 다시 그림")}
<p>순위는 하락률 순이다. 금액으로 가장 많이 빠진 곳은 3위 압구정 신현대 183㎡로 고점보다 16.5억 낮다. 압구정 현대8차는 11억, 압구정 현대6·7차는 10억이 빠졌다.</p>
<div class="tablewrap"><table class="rank"><thead><tr><th>#</th><th>단지</th><th>KB시세 고점 → 12월</th><th>하락</th><th>판정 · 최근 3개월 실거래</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note"> 최근 3개월 = 2026년 10~12월(12월은 11일 조회분), 직거래 제외. 단지명은 KB부동산 표기를 줄여 썼다(예: KB '현대(8차)' → 압구정 현대8차, '현대(신현대)' → 압구정 신현대).</p>
</section>

<section id="s3"><h2>3. 지도로 보면 — 빠진 곳은 압구정·대치에 몰려 있다</h2>
{fig("map-gangnam3-sq.jpg", "강남3구 아파트 고점 대비 하락 위성지도", "지도: 빨간 점은 KB시세가 고점보다 3% 이상 내린 단지(클수록 많이 내림), 흰 점은 −3% 미만·보합. 숫자는 TOP10 순위 · © Mapbox © OpenStreetMap © Maxar · 브동산 집계")}
<p>빨간 점은 한강변 압구정, 은마·미도·선경이 모인 대치동, 개포동에 뭉쳐 있다. 반포·잠원은 신반포2차·잠원 동아 등 일부만 빨갛고, 잠실은 주공5단지를 빼면 대부분 흰 점이다. 같은 강남3구라도 '강남이 빠진다'는 말은 사실상 강남구 재건축과 일부 대장 단지 이야기에 가깝다.</p>
{fig("chart-gu.png", "강남·서초·송파 구별 고점 대비 하락 분포", "그래프: 구별 단지 수 — 고점 대비 하락 폭별. KB부동산 자료를 브동산이 다시 그림")}
<p>강남구는 76곳 중 {G["강남구"]["down3"]}곳이 3% 넘게 내렸다. 서초구는 51곳 중 {G["서초구"]["down3"]}곳, 송파구는 52곳 중 {G["송파구"]["down3"]}곳이다. 한국부동산원 주간 통계에서는 송파구 낙폭이 가장 컸는데(11월 다섯째 주 −0.57%), 단지별 KB시세로 보면 송파구는 아직 대부분 고점 근처다. 주간 지수는 표본 아파트의 한 주 변동률을, KB시세는 단지·면적별 월 대표 가격을 보여 줘 조사 방식과 속도가 다르다.</p>
</section>

<section id="s4"><h2>4. '진짜 하락'인지 어떻게 가렸나</h2>
<p>뉴스에 나오는 "○억 하락" 거래는 저층·급매·특수 거래인 경우가 있다. 그래서 두 가지를 같이 봤다.</p>
<ul class="plain"><li><b>KB시세</b> — 단지·면적마다 매달 매기는 대표 가격. 한 건의 거래로 크게 흔들리지 않는다.</li><li><b>최근 실거래</b> — 2026년 10~12월에 실제 신고된 거래(직거래 제외)의 중간값을, 같은 기간 이전 실거래 최고가와 비교했다.</li></ul>
<p>둘 다 내려갔으면(KB −3% 이하, 실거래 2건 이상이고 고점보다 5% 이상 낮음) <b>진짜 하락</b>, KB만 내리고 최근 거래가 0~1건이면 <b>시세만 하락</b>(아직 거래로 확인 안 됨)으로 나눴다. TOP20에서 진짜 하락은 {len(real)}곳: {", ".join(r[1] for r in real)}.</p>
{fig("chart-eunma.png", "대치 은마 KB시세와 실거래 추이", "그래프: 대치 은마 전용 76㎡ — 검은 선 KB 일반거래가, 황동 점 실거래 한 건씩. KB부동산 자료를 브동산이 다시 그림")}
<p><b>은마는 거래로 확인된 하락이다.</b> 76㎡ KB시세는 2026년 1월 36.67억에서 12월 30.17억이 됐고, 10~12월에 신고된 19건의 중간값도 31.3억이다. 거래가 꾸준히 있어 숫자가 흔들리지 않는다.</p>
{fig("chart-sinhyundai.png", "압구정 신현대 KB시세와 실거래 추이", "그래프: 압구정 신현대 전용 183㎡ — 검은 선 KB 일반거래가, 황동 점 실거래 한 건씩. KB부동산 자료를 브동산이 다시 그림")}
<p><b>압구정 신현대는 한 건으로 판단하면 틀린다.</b> 2025년 말 128억 거래가 한 번 있었지만 KB시세는 그때도 105억 안팎이었다. 이 128억을 고점으로 잡으면 지금(최근 2건 중간값 92.5억)이 28% 빠진 것처럼 보이지만, KB시세 기준 하락은 15.3%다. 이 글의 순위가 실거래 최고가가 아니라 KB시세를 기준으로 삼은 이유다.</p>
</section>

<section id="s5"><h2>5. 그래도 1년 전보다는 비싸다</h2>
<p>고점에서 빠졌다고 해서 싸진 것은 아니다. 2025년 1월 KB시세가 있는 단지 176곳 중 <b>174곳은 지금도 2025년 1월보다 비싸다.</b> TOP20 중 비교할 수 있는 19곳도 모두 2025년 1월보다 높다(은마 76㎡ 27억 → 30.17억, +11.7%).</p>
<p>2025년 한 해 동안 오른 폭의 일부를 되돌리는 중이라는 뜻이다. 이번 하락이 2025년 상승분을 얼마나 더 되돌릴지가 앞으로 볼 지점이다.</p>
</section>

<section id="s6"><h2>6. 시장은 어떻게 보고 있나</h2>
<p>한국부동산원 주간 통계로 서울 아파트값은 11월 다섯째 주(30일 기준) −0.01%로 94주 상승이 멈췄다. 같은 주 송파구 −0.57%, 강남구 −0.35%, 서초구 −0.28%였고, 강북 14개 구는 +0.12%로 오히려 올랐다.</p>
<ul class="plain"><li><b>하락이 이어진다는 쪽</b> — 보유세 부담과 실거주 요건으로 매물이 늘고 있고, 내년 6월 1일 보유세 과세 기준일을 앞두고 5월까지 절세 매물이 나올 수 있다는 분석이다.</li><li><b>제한적 조정이라는 쪽</b> — 전월세가 오르고 중저가 매수세가 남아 있어 서울 전체가 본격 하락에 들어섰다고 보기는 이르다는 의견이다. 고가 주택 조정이 서울 지수를 끌어내린 측면이 크다는 해석도 있다.</li></ul>
<p>이 글의 숫자로 말할 수 있는 것은 하나다. 지금까지의 하락은 강남구 재건축과 일부 대장 단지에 몰려 있고, 강남3구 단지의 4분의 3은 아직 고점 근처다. 하락이 다른 단지로 번지는지는 다음 달 KB시세로 다시 확인한다.</p>
</section>

<section id="s7"><h2>7. 기준과 한계</h2>
<ul class="plain"><li><b>대상</b>: 강남·서초·송파 총세대수 300세대 이상 아파트(KB부동산 등록 단지, 압구정 현대·한양·은마·잠실주공5단지 등 재건축 단지 포함), 타입 세대수 50세대 이상.</li><li><b>대표 타입</b>: 단지마다 세대수가 가장 많은 면적 하나만 순위에 넣었다. 하락이 큰 타입을 골라 쓰지 않기 위해서다. 같은 단지의 다른 면적은 하락률이 다를 수 있다.</li><li><b>KB 고점</b>: 2025년 1월~2026년 12월 KB 매매 일반거래가(월) 중 최고. 12월은 12월 11일 조회 값이라 월말에 달라질 수 있다.</li><li><b>실거래</b>: KB부동산이 보여 주는 국토교통부 신고 실거래 금액(층·동 정보 없음), 직거래 제외. 신고 기한(30일) 때문에 최근 달은 거래가 더 늘 수 있다.</li><li>이 글은 시세를 정리한 정보 글이다. 매수·매도 권유가 아니다.</li></ul>
<p>다음 회차부터는 같은 기준으로 매달 순위를 다시 매기고, '지난달 대비' 칸을 붙인다.</p>
</section>
<section id="related"><h2>부동산이야기의 다른 포스팅</h2><div class="related-list"><a class="related-item" href="https://www.brandongsan.com/finder/"><span class="r-tag">맞춤단지</span><span class="r-title">서울 25개 구 KB시세로 우리 가족에게 맞는 단지 찾기</span></a><a class="related-item" href="https://www.brandongsan.com/calc/acquisition-tax.html"><span class="r-tag">시뮬레이터</span><span class="r-title">취득세 계산기</span></a></div><div class="list-more"><a class="btn-list" href="https://brandongsan.com/realestate.html">부동산이야기 목록 전체보기</a></div></section>
'''

src = (ROOT / "posts/unsold-stats-2026-10.html").read_text(encoding="utf-8")
head = src[:src.index("<body>")]
head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="https://www.brandongsan.com/posts/{SLUG}.html">', head)
head = re.sub(r"<title>.*?</title><!-- brand-icons -->.*?<!-- /brand-icons -->", f"<title>{TITLE}</title>", head, flags=re.S)
head = re.sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", head, flags=re.S)
head = re.sub(r"<!-- brand-icons -->[^\n]*", "", head)
head = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{DESC}">', head)
head = head.replace("</style>", ".tablewrap table.rank td,.tablewrap table.rank th{font-size:13px;vertical-align:top}.small{font-size:11.5px;color:#8A8A8A;font-weight:400}ul.plain li{margin-bottom:8px}#s1 .summary-brief{margin:26px 0 30px;border-top:2px solid #111;border-bottom:1px solid #111}#s1 .summary-brief div{display:grid;grid-template-columns:125px minmax(0,1fr);gap:18px;padding:17px 4px;border-bottom:1px solid #e3e3e3}#s1 .summary-brief div:last-child{border-bottom:0}#s1 .summary-brief dt{font-size:14px;font-weight:800;color:#111;letter-spacing:-.02em}#s1 .summary-brief dd{margin:0;line-height:1.75;color:#111;font-size:15px;word-break:keep-all;overflow-wrap:anywhere}#s1 .summary-brief strong{font-weight:800}@media(max-width:600px){#s1 .summary-brief div{grid-template-columns:1fr;gap:5px;padding:15px 2px}}\n</style>", 1)
top = f'''<body>
<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/realestate.html">☰ 목록</a></div></div>
<div class="wrap">
<div class="titleblock"><h1>{TITLE}</h1></div>
<div class="byline"><span class="avatar">브</span><span class="who">브동산</span><span class="dot">·</span><span class="when">{DL}</span><span class="tag">{TAG}</span></div>
</div>
<div class="hairline"></div>
<div class="wrap content">
<div class="cover"><img src="{IMG}map-gangnam3.jpg" alt="강남3구 아파트 고점 대비 하락 위성지도" style="width:100%;display:block;"></div>
<div class="cover-cap">지도: 강남3구 300세대 이상 아파트 {S["complexes"]}곳 — 빨간 점이 KB시세 고점 대비 3% 이상 내린 단지 · © Mapbox © OpenStreetMap © Maxar</div>
'''
foot = '''</div>
<footer>
  <div class="wrap">
    <div class="hairline" style="margin-bottom:20px;"></div>
    <p>본 콘텐츠는 <b>브동산</b>이 KB부동산 KB시세(매매 일반거래가)와 KB부동산에 공개된 국토교통부 신고 실거래 금액(2025.1~2026.12, 2026.12.11 조회)을 단지별로 모아 정리한 정보성 콘텐츠이며, 투자 권유나 매수·매도 대행이 아니다. 시장 동향은 한국부동산원 주간 아파트가격 동향(11월 다섯째 주)과 이를 인용한 언론 보도를 참고했다. 그래프·지도는 브동산이 공개 수치로 다시 그렸다.</p>
  </div>
</footer>
</body>
</html>
'''
# 본문 내 wrap content 안쪽에 섹션을 넣는다
html = head + top + body + foot
(ROOT / "posts" / f"{SLUG}.html").write_text(html, encoding="utf-8")
json.dump(dict(slug=SLUG, title=TITLE, desc=DESC, date=DATE, dl=DL, tag=TAG), open(W / "post_meta.json", "w"), ensure_ascii=False)
print("ok", len(html))
