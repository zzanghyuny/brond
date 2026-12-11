#!/usr/bin/env python3
"""강남 하락 리포트 네이버 원고(해요체, 사이트와 구성 절반 이상 다르게). 숫자는 rank.json·top20_table.json 그대로."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
W = Path(sys.argv[1])
SLUG = "gangnam-drop-2026-12"
R = json.load(open(W / "rank.json", encoding="utf-8")); T = json.load(open(W / "top20_table.json", encoding="utf-8"))
S = R["summary"]; G = S["by_gu"]
U = f"https://www.brandongsan.com/posts/images/{SLUG}/"
TITLE = "강남 아파트 고점 대비 가장 많이 빠진 곳은? | 은마·압구정 KB시세로 확인해 봤어요"
TAGS = "강남집값, 강남아파트, 은마아파트, 압구정현대, 강남3구, 집값하락, KB시세, 대치동, 잠실주공5단지"


def e(v): return f"{v:.2f}억".replace(".00억", "억")
def img(f, alt, cap): return f'<p><img src="{U}{f}" alt="{alt}" style="width:100%;display:block;"></p>\n<p class="note">{cap}</p>\n<p> </p>\n'
def h2(t): return f'\n<p> </p>\n<h2><b><span style="font-size:20px;">{t}</span></b></h2>\n'


rows = "".join(f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{e(r[3])} → {e(r[5])}</td><td>{r[6]:.1f}%</td></tr>\n" for r in T[:10])
rows2 = "".join(f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{e(r[3])} → {e(r[5])}</td><td>{r[6]:.1f}%</td></tr>\n" for r in T[10:20])

html = f'''<!-- slug: {SLUG}
title: {TITLE}
category: 부동산정보
tags: {TAGS}
cover_candidates: {U}map-gangnam3.jpg (대표사진 = 강남3구 하락 위성지도)
-->
<meta name="robots" content="noindex,nofollow">
<style>.note{{font-size:13px;color:#8A8A8A;line-height:1.6}}h2{{font-size:20px;font-weight:800}}table{{width:100%;border-collapse:collapse}}th,td{{border-bottom:1px solid #E3E3E3;padding:8px 6px;text-align:left;vertical-align:top}}</style>
<p><b>강남 집값이 빠진다는 기사가 많은데, 실제로 고점보다 많이 내린 아파트는 어디일까요? 강남·서초·송파 300세대 이상 {S["complexes"]}곳의 KB시세를 전부 확인해 보니 고점보다 3% 넘게 내린 곳은 {S["down3"]}곳이었어요.</b></p>
<p class="note">브동산 · 강남 하락 리포트 No.001 · 2026. 12. 12 (KB시세 2026.12.11 조회 기준)</p>

<h1>강남 아파트 고점 대비 가장 많이 빠진 곳은?</h1>
{h2("1. 결론부터 — 빠진 곳은 압구정·대치에 몰려 있어요")}
{img("map-gangnam3.jpg", "강남3구 아파트 고점 대비 하락 위성지도", "빨간 점이 KB시세가 고점보다 3% 이상 내린 단지예요(클수록 많이 내림). 흰 점은 아직 고점 근처. © Mapbox © OpenStreetMap © Maxar · 브동산 집계")}
<p>2025년 1월 이후 가장 비쌌던 달과 이번 달(2026년 12월)의 KB시세를 단지마다 비교했어요. 단지마다 세대수가 가장 많은 대표 면적 하나로만 봤어요.</p>
<p><b>{S["complexes"]}곳 중 고점보다 3% 넘게 내린 곳은 {S["down3"]}곳, 10% 넘게 내린 곳은 {S["down10"]}곳이에요.</b> 10% 넘게 내린 {S["down10"]}곳은 모두 강남구(압구정·대치·개포)였어요. 나머지 4곳 중 3곳은 아직 고점 근처예요.</p>
{h2("2. 고점 대비 하락 TOP10")}
<table><tbody>
<tr><th>순위</th><th>단지</th><th>KB시세 고점 → 12월</th><th>하락</th></tr>
{rows}</tbody></table>
<p><b>1위는 압구정 현대8차(-17.9%), 2위는 대치 은마(-17.7%)예요.</b> 금액으로는 3위 압구정 신현대 183㎡가 16.5억으로 가장 많이 빠졌어요.</p>
<p class="note">KB부동산 매매 일반거래가 · 단지별 대표 면적 · 단지명은 KB 표기를 줄여 썼어요.</p>
{h2("3. 11~20위도 볼게요")}
<table><tbody>
<tr><th>순위</th><th>단지</th><th>KB시세 고점 → 12월</th><th>하락</th></tr>
{rows2}</tbody></table>
<p><b>11위부터는 서초구(반포·잠원)와 송파구가 섞여 나와요.</b> 하락 폭은 -9.5%~-6.8% 사이예요.</p>
{img("chart-top20.png", "강남3구 고점 대비 하락률 TOP20 그래프", "진한 막대는 최근 석 달 실거래도 함께 내린 단지예요. KB부동산 자료를 브동산이 다시 그렸어요.")}
{h2("4. 뉴스 속 'OO억 하락', 진짜일까요?")}
<p>한 건의 거래만 보면 착시가 생겨요. 그래서 KB시세와 최근 석 달 실거래를 같이 봤어요.</p>
{img("chart-eunma.png", "은마 KB시세와 실거래 그래프", "검은 선은 KB시세, 황동 점은 실거래 한 건씩이에요(직거래 제외).")}
<p><b>은마는 거래로 확인된 하락이에요.</b> 76㎡ KB시세가 36.67억에서 30.17억이 됐고, 10~12월 거래 19건의 중간값도 31.3억이에요.</p>
{img("chart-sinhyundai.png", "압구정 신현대 KB시세와 실거래 그래프", "2025년 말 128억 거래 한 건이 다른 거래보다 훨씬 높게 찍혀 있어요.")}
<p><b>압구정 신현대는 128억 거래 한 건을 기준으로 삼으면 28% 빠진 것처럼 보여요.</b> 하지만 KB시세로 보면 107.5억에서 91억, 15.3% 하락이에요. 그래서 이 글은 KB시세로 순위를 매겼어요.</p>
<p>TOP20 가운데 KB시세와 최근 거래가 함께 내린 '진짜 하락'은 10곳이고, 나머지 10곳은 최근 거래가 0~1건이라 시세만 내려간 상태예요.</p>
{h2("5. 구별로 보면 서초·송파는 아직 버티는 중")}
{img("chart-gu.png", "강남 서초 송파 구별 하락 분포", "구별 단지 수 — 고점 대비 하락 폭별로 나눴어요.")}
<p>강남구는 76곳 중 {G["강남구"]["down3"]}곳이 3% 넘게 내렸어요. 서초구는 51곳 중 {G["서초구"]["down3"]}곳, 송파구는 52곳 중 {G["송파구"]["down3"]}곳이에요.</p>
<p>한국부동산원 주간 통계(11월 다섯째 주)에서는 송파구가 -0.57%로 가장 많이 내렸는데, 단지별 KB시세로 보면 송파 단지 대부분은 아직 고점 근처예요. 두 통계는 조사 방식이 달라서 속도가 달라요.</p>
{h2("6. 정리 — 1년 전보다는 아직 비싸요")}
<p><b>고점에서 빠졌다고 싸진 건 아니에요.</b> 2025년 1월 KB시세가 있는 176곳 중 174곳은 지금도 그때보다 비싸요. 은마 76㎡도 27억에서 30.17억으로 11.7% 높아요.</p>
<p>하락이 계속된다는 쪽은 보유세와 실거주 요건으로 매물이 늘고 있다고 보고, 제한적 조정이라는 쪽은 전월세 상승과 중저가 수요를 근거로 들어요. 같은 기준으로 매달 순위를 다시 매겨서 하락이 다른 단지로 번지는지 확인할게요.</p>
<p>20위까지 전체 표와 판정 기준은 <a href="https://www.brandongsan.com/posts/{SLUG}.html">브동산 홈페이지 글</a>에 정리해 뒀어요.</p>
<p class="note">이 글은 KB부동산 KB시세와 국토교통부 신고 실거래(KB부동산 공개분)를 정리한 정보 글이에요. 매수·매도 권유가 아니에요.</p>
'''
(ROOT / "naver-html" / f"{SLUG}.html").write_text(html, encoding="utf-8")
print("ok")
