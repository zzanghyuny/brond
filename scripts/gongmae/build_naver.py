#!/usr/bin/env python3
"""'수도권 공매' 주간 네이버 원고 — naver-html/gongmae-YYYY-wNN.html (작업 원본, 커밋하지 않음 · 어사이드 전달은 드라이브 사본)

  python3 scripts/gongmae/build_naver.py <주간 JSON>
그다음: python3 scripts/naver_tables_to_png.py naver-html/<slug>.html posts/images/<slug> <slug>
        (쇼핑커넥트 칸 없음, 2026.12.02)
        python3 scripts/gongmae/check.py naver-html/<slug>.html <주간 JSON>

사이트 글(build_post.py)을 먼저 만들어 사진·그래프(posts/images/<slug>/)가 있어야 한다. 숫자는 JSON 값 그대로.
네이버는 모바일 기준: 종류별 TOP3는 사진 + 짧은 글, 4~10위는 4열 이하 표(→ PNG). 쿠팡 링크 없음.
"""
import datetime as dt
import html
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from build_post import KINDS, has_rtms, is_kb, kb_asof_of, label, mdeals, mlabel, rounds_txt, week_of_month, when, ymd_dot  # noqa: E402

D = json.loads(Path(sys.argv[1]).read_text("utf-8"))
wk = D["week"]
mon, sun = dt.date.fromisoformat(wk["start"]), dt.date.fromisoformat(wk["end"])
SLUG = f"gongmae-{wk['label']}"
BASE = f"https://www.brandongsan.com/posts/images/{SLUG}/"
IMG = ROOT / "posts" / "images" / SLUG
if not (IMG / "chart-top.png").exists():
    sys.exit("사이트 글(build_post.py)을 먼저 만드세요 — 그래프·사진이 없습니다.")
tbk = D.get("top_by_kind") or {}
groups = [(k, tbk.get(k) or []) for k in KINDS]
bk = D["counts"].get("by_kind") or {}
deep = D.get("deep_discount") or []
c = D["counts"]
cut = f"{(D.get('rules') or {}).get('top_min_lowest_to_apsl_pct', 50.0):g}%"
wl = week_of_month(mon)
span = f"{mon.month}/{mon.day}~{sun.month}/{sun.day}"
collected = D["collected_at"][:16].replace("T", " ")
pub = mon - dt.timedelta(days=3)
lead_k, lead = next((k, v) for k, v in groups if v)
t1 = lead[0]
kb_asof = kb_asof_of(v for _, v in groups)
rt = has_rtms(v for _, v in groups)  # KB 없이 국토부 실거래가로 맞춘 물건이 있으면 출처를 물건마다 밝힌다
E = html.escape

TD = "border:1px solid #ccc;padding:6px;text-align:left"


def table(head, rows):
    h = '<table style="width:100%;border-collapse:collapse;word-break:keep-all"><tbody><tr>' + "".join(f'<th style="{TD}">{x}</th>' for x in head) + "</tr>"
    for r in rows:
        h += "<tr>" + "".join(f'<td style="{TD}">{x}</td>' for x in r) + "</tr>"
    return h + "</tbody></table>"


def img(fn, cap):
    return f'<img src="{BASE}{fn}" alt="{E(cap)}" style="width:100%;height:auto;display:block;">\n<p class="note">{E(cap)}</p>'


def photo_file(kind, i):
    f = f"p-{'apt' if kind == '아파트' else 'offi'}-{i}.jpg"
    return f if (IMG / f).exists() else None


NT = f"수도권 공매 {wl} | {label(t1)[1]} {t1['kind']} 최저입찰가 {t1['lowest_txt']}, {mlabel(t1['market'])}의 {t1['market']['lowest_to_market_pct']}%"
first = " ".join(f"{k} 1위는 {label(v[0])[1]}({label(v[0])[0]})로 최저입찰가 {v[0]['lowest_txt']}, {mlabel(v[0]['market'])}의 {v[0]['market']['lowest_to_market_pct']}%입니다." for k, v in groups if v)
sggs = [label(v[0])[0].split()[0] for _, v in groups if v]
tags = list(dict.fromkeys(["공매", "온비드", "온비드공매", "수도권공매", "아파트공매", "오피스텔공매", "공매물건", "압류재산",
                           *[s + "공매" for s in sggs], "부동산공매", "공매입찰", "부동산정보"]))[:15]

b = []
b.append(f"<p><b>{mon.month}월 {mon.day}일(월)부터 {sun.month}월 {sun.day}일까지 입찰이 끝나는 서울·경기·인천 공매는 아파트 {bk.get('아파트', {}).get('candidates', '')}건, "
         f"오피스텔 {bk.get('오피스텔', {}).get('candidates', '')}건입니다. {first}</b></p>")
b.append(f'<p style="color:#888888;font-size:13px;">브동산 공매 브리핑 · {pub.year}.{pub.month:02d}.{pub.day:02d}</p>')
b.append(f"<h1>{E(NT)}</h1>")

b.append("<h2>1. 결론부터</h2>")
b.append(img("chart-top.png", f"브동산 작성 · {wl} 수도권 공매 종류별 상위 5곳, 최저입찰가 ÷ " + ("시세(KB 일반거래가, 없으면 실거래가)" if rt else "KB 시세")))
rows = [[f"{k} 1위", f"{E(label(v[0])[1])}<br>{E(v[0]['lowest_txt'])} ({mlabel(v[0]['market'])}의 {v[0]['market']['lowest_to_market_pct']}%)"] for k, v in groups if v]
first_end = min(r["bid_end"] for _, v in groups for r in v)
rows += [["가장 빠른 마감", E(when(first_end))], ["순위 기준", f"최저입찰가가 감정가의 {cut} 이상인 물건 중 시세 대비 낮은 순" + ("<br>(시세: KB 일반거래가, 없으면 국토부 실거래가)" if rt else "")]]
b.append(table(["구분", "내용"], rows))
b.append("<p>공매는 한국자산관리공사 온비드에서 전자입찰로만 받습니다. 주말에 공고문과 감정평가서를 먼저 보세요.</p>")

for no, (k, v) in enumerate(groups, 2):
    b.append(f"<h2>{no}. {k} TOP{len(v)}</h2>")
    if not v:
        b.append(f"<p>이번 주는 시세와 맞춘 {k} 물건이 없습니다.</p>")
        continue
    bb = bk.get(k) or {}
    b.append(f"<p>{span}에 입찰이 끝나는 {k} {bb.get('candidates', '')}건 중 시세와 맞춘 {bb.get('ranked', '')}건을 최저입찰가 ÷ 시세가 낮은 순으로 줄 세웠습니다.</p>")
    for i, r in enumerate(v[:3], 1):
        p, n, ar = label(r)
        m = r["market"]
        f = photo_file(k, i)
        if f:
            b.append(img(f, f"{i}위 {n} · 사진: 온비드(한국자산관리공사)"))
        b.append(f"<p><b>{i}위 {E(n)}</b><br>{E(p)} · {E(ar)} · {E(r.get('prpt'))}<br>"
                 f"최저입찰가 <b>{E(r['lowest_txt'])}</b> · {mlabel(m)} {E(m['median_txt'])}의 <b>{m['lowest_to_market_pct']}%</b>" + (f" ({E(mdeals(m))})" if mdeals(m) else "") + "<br>"
                 f"감정가 {E(r['apsl_txt'])}의 {r['lowest_to_apsl_pct']}% · 입찰 마감 {E(when(r['bid_end']))}<br>"
                 + (rounds_txt(r) + "<br>" if r.get("other_rounds") else "")
                 + f"온비드 물건관리번호 {E(r.get('cltrMngNo'))}</p>")
    if len(v) > 3:
        b.append(table(["순위", "물건", "최저입찰가", "시세 대비" if rt else "KB 시세 대비"],
                       [[str(i), f"{E(label(r)[1])}<br>{E(label(r)[0])}", f"{E(r['lowest_txt'])}<br>(감정가 {E(r['apsl_txt'])}의 {r['lowest_to_apsl_pct']}%)",
                         f"{r['market']['lowest_to_market_pct']}%<br>({'KB ' if is_kb(r['market']) else '실거래 '}{E(r['market']['median_txt'])})"] for i, r in enumerate(v[3:], 4)]))
        b.append("<p>" + " · ".join(f"{i}위 마감 {E(when(r['bid_end']))}" for i, r in enumerate(v[3:], 4)) + "</p>")

b.append("<h2>4. 많이 유찰된 물건</h2>")
if deep:
    b.append(f"<p>최저입찰가가 감정가의 {cut}보다 낮게 내려간 물건은 {c.get('deep_discount_total', len(deep))}건입니다. 임차인 보증금·점유자 명도처럼 낙찰자가 떠안을 부담이 있는 경우가 많아 순위에서 빼고 가격만 적습니다.</p>")
    b.append(table(["물건", "최저입찰가", "감정가 대비"],
                   [[f"{E(label(r)[1])}<br>{E(label(r)[0])} · {E(r['kind'])}", E(r["lowest_txt"]), f"감정가 {E(r['apsl_txt'])}의 {r['lowest_to_apsl_pct']}%"] for r in deep]))
else:
    b.append("<p>이번 주는 감정가의 절반 아래로 내려간 물건이 없습니다.</p>")

b.append("<h2>5. 이번 주 개찰 결과</h2>")
lw = D.get("last_week") or {}
lwc = lw.get("counts") or {}
if lw.get("available") and sum(lwc.values()) > 0:
    s = f"이번 주 개찰한 수도권 아파트·오피스텔 공매는 낙찰 {lwc.get('낙찰', 0)}건, 유찰 {lwc.get('유찰', 0)}건, 취소 {lwc.get('취소', 0)}건입니다."
    if lw.get("median_win_to_apsl_pct") is not None:
        s += f" 낙찰가는 감정가의 {lw['median_win_to_apsl_pct']}%(중앙값)였습니다."
    b.append(f"<p>{s}</p>")
else:
    b.append("<p>개찰 결과는 다음 회차부터 이 자리에 싣습니다.</p>")

b.append("<h2>6. 결론 — 입찰 전에 꼭 볼 것</h2>")
b.append(f"<p><b>{wl} 수도권 공매 {lead_k} 1위 {E(label(t1)[1])}, 최저입찰가 {E(t1['lowest_txt'])}({mlabel(t1['market'])}의 {t1['market']['lowest_to_market_pct']}%).</b></p>")
b.append("<p>입찰 전에는 공고문의 임차인·점유 관계, 배분요구, 낙찰 후 인도(명도) 책임, 등기부 권리, 밀린 관리비를 확인하세요. 온비드에서 물건관리번호로 찾으면 공고문과 감정평가서가 나옵니다.</p>")
b.append(f'<p style="font-size:16px;color:#000">출처: 한국자산관리공사 온비드 공매 물건({E(collected)} 수집)·물건 사진, KB부동산 일반거래가({E(kb_asof)} 기준)' + (', 국토부 아파트·오피스텔 매매 실거래가' if rt else '') + '. '
         "시세는 지번주소가 같은 단지의 같은 전용면적 KB 일반거래가" + ("(없으면 같은 지번·비슷한 면적의 최근 12개월 국토부 실거래가 중앙값, 3건 미만은 ‘거래 적음’)" if rt else "") + "이며 층·향·상태는 반영하지 않았습니다. 정보 제공용이며 투자 권유가 아닙니다. 브동산은 물건의 권리를 판단하지 않습니다.</p>")
b.append(f'<p><a href="https://www.brandongsan.com/posts/{SLUG}.html">브동산 웹사이트에서 아파트·오피스텔 TOP10 전체와 사진 보기</a></p>')
b.append('<p><a href="https://www.brandongsan.com/calc/acquisition-tax.html">낙찰 뒤 취득세는 브동산 취득세 계산기로</a></p>')

head = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<title>{E(NT)}</title>
<style>body{{font:16px/1.7 system-ui,sans-serif;color:#000;max-width:720px;margin:auto;padding:16px;overflow-wrap:anywhere}}h1{{font-size:24px;line-height:1.35}}h2{{font-size:19px;margin:30px 0 16px}}p,figure{{margin:14px 0}}img{{max-width:100%;height:auto}}.note{{font-size:13px;color:#888}}</style>
<!--
slug: {SLUG}
title: {NT}
category: 부동산
naver_category: 부동산정보
tags: {",".join(tags)}
cover_candidates: chart-top.png (대표사진 = 종류별 상위 5곳 그래프)
--><meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body>'''
(ROOT / "naver-html").mkdir(exist_ok=True)
(ROOT / "naver-html" / f"{SLUG}.html").write_text(head + "\n".join(b) + "\n</body></html>\n", "utf-8")
print(SLUG, NT)
print("tags:", ",".join(tags))
