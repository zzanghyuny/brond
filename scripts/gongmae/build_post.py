#!/usr/bin/env python3
"""'이번 주 수도권 공매' 주간 글 만들기 — 사이트 글 + 그래프 + 썸네일.

  python3 scripts/gongmae/build_post.py <주간 JSON> <No> [--date YYYY-MM-DD]
→ posts/gongmae-YYYY-wNN.html, posts/images/gongmae-YYYY-wNN/(chart-top.png, thumb.jpg, _entry.json)

숫자는 collect.py가 만든 주간 JSON의 값(*_txt, *_pct)을 그대로 쓴다. 이 스크립트는 계산하지 않고
'몇 곳인지' 같은 개수만 센다. 만든 뒤 check.py로 대조한다. 권리분석 판정·투자 권유 문구는 넣지 않는다.
작업지시서: https://claude.ai/artifact/SLRJVHxjJD3L3b6Mzc9qdm · 절차: docs/gongmae-runbook.md
"""
import argparse
import datetime as dt
import html
import json
import os
import re
from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FONT = os.environ.get("QUIZ_FONTS", "/tmp/nanum/")
INK, SOFT, FAINT, BRASS, LINE = (17, 17, 17), (85, 85, 85), (150, 150, 150), (200, 164, 92), (227, 227, 227)
WD = "월화수목금토일"


def F(px, w="B"):
    return ImageFont.truetype(FONT + "NanumGothic-%s.ttf" % {"R": "Regular", "B": "Bold", "X": "ExtraBold"}[w], px)


def esc(s):
    return html.escape(str(s or ""))


def when(s):
    """'202612091700' → '12/9(수) 17:00'"""
    s = re.sub(r"\D", "", str(s or ""))
    if len(s) < 8:
        return "-"
    d = dt.date(int(s[:4]), int(s[4:6]), int(s[6:8]))
    t = f" {s[8:10]}:{s[10:12]}" if len(s) >= 12 else ""
    return f"{d.month}/{d.day}({WD[d.weekday()]}){t}"


def ymd_dot(s):
    s = re.sub(r"\D", "", str(s or ""))
    return f"{int(s[:4])}.{int(s[4:6])}.{int(s[6:8])}" if len(s) >= 8 else ""


def ho(name):
    """물건명에서 동·층·호 꼬리만: '... 제102동 제3층 제303호' → '102동 303호'"""
    n = str(name or "")
    dong = re.search(r"제?\s*([0-9A-Za-z에이비씨가-힣]{1,4})동\s*(?:제\s*\d+\s*층)?\s*제?\s*\d+\s*호", n)
    h = re.findall(r"제?\s*(\d{2,5})\s*호", n)
    d = re.search(r"제\s*(\d{1,4})\s*동", n)
    out = (f"{d.group(1)}동 " if d else "") + (f"{h[-1]}호" if h else "")
    return out.strip()


def label(r):
    """표에 쓰는 짧은 이름: '영등포구 당산동4가 · 해라톤시티2 303호 · 전용 27.6㎡'"""
    m = r.get("market") or {}
    cx = m.get("complex") or ""
    place = f"{r.get('sgg') or ''} {r.get('emd') or ''}".strip()
    nm = f"{cx} {ho(r['name'])}".strip() if cx else (ho(r["name"]) or r["name"][:30])
    area = f"전용 {r['area_m2']:.1f}㎡" if r.get("area_m2") else ""
    return place, nm, area


def week_of_month(mon: dt.date):
    """주 번호는 그 주 목요일이 속한 달 기준: 2026-12-07(월) 주 → 목요일 12/10 → '12월 2주'."""
    thu = mon + dt.timedelta(days=3)
    return f"{thu.month}월 {(thu.day - 1) // 7 + 1}주"


def chart(top, path, title, sub, src):
    """가로 막대: 최저입찰가 ÷ KB 시세(%). 100% 기준선. 1000px 폭·글씨 28px 이상(모바일)."""
    W = 1000
    rh = 92
    y0 = 200
    H = y0 + rh * len(top) + 110
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    d.text((48, 44), title, font=F(40, "X"), fill=INK)
    d.text((48, 104), sub, font=F(26, "R"), fill=SOFT)
    d.line((48, 166, W - 48, 166), fill=INK, width=3)
    x0, x1 = 360, W - 150
    scale = (x1 - x0) / 100.0
    d.line((x1, 176, x1, H - 86), fill=FAINT, width=2)
    lab = "시세 100%"
    d.text((x1 - 10 - d.textlength(lab, font=F(22, "R")), 174), lab, font=F(22, "R"), fill=FAINT)
    for i, r in enumerate(top):
        y = y0 + i * rh
        pct = r["market"]["lowest_to_market_pct"]
        c = BRASS if i == 0 else INK
        d.text((48, y + 18), f"{i + 1}", font=F(30, "X"), fill=c)
        cx = (r["market"].get("complex") or "")[:9]
        d.text((96, y + 6), cx, font=F(28, "B"), fill=INK)
        d.text((96, y + 44), f"{r.get('sgg') or ''} · {ho(r['name'])}"[:16], font=F(22, "R"), fill=SOFT)
        L = max(6, round(scale * min(pct, 100)))
        d.rectangle((x0, y + 18, x0 + L, y + 62), fill=c)
        d.text((x0 + L + 14, y + 18), f"{pct}%", font=F(30, "X"), fill=INK)
        d.line((48, y + rh - 4, W - 48, y + rh - 4), fill=LINE, width=1)
    for k, line in enumerate(src.split(" · ", 1) if d.textlength(src, font=F(22, "R")) > W - 96 else [src]):
        d.text((48, H - 74 + k * 30), line, font=F(22, "R"), fill=FAINT)
    im.save(path, optimize=True)
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("no", type=int)
    ap.add_argument("--date", help="발행일(YYYY-MM-DD). 없으면 대상 주 월요일")
    a = ap.parse_args()
    D = json.loads(Path(a.data).read_text("utf-8"))
    wk = D["week"]
    mon = dt.date.fromisoformat(wk["start"])
    sun = dt.date.fromisoformat(wk["end"])
    pub = dt.date.fromisoformat(a.date) if a.date else mon
    slug = f"gongmae-{wk['label']}"
    img = ROOT / "posts" / "images" / slug
    img.mkdir(parents=True, exist_ok=True)
    top, deep, extra = D["top"], D.get("deep_discount") or [], D.get("no_market_failed2plus") or []
    c = D["counts"]
    rules = D.get("rules") or {"top_min_lowest_to_apsl_pct": 50.0}
    cut = rules["top_min_lowest_to_apsl_pct"]
    cut_txt = f"{cut:g}%"
    if not top:
        raise SystemExit("TOP이 비어 있어 글을 만들지 않습니다(작업지시서: 발행 건너뛰기).")
    t1 = top[0]
    m1 = t1["market"]
    kb_asof = ymd_dot(m1.get("as_of"))
    collected = D["collected_at"][:16].replace("T", " ")
    wlabel = week_of_month(mon)

    # ---- 그래프·썸네일
    src = f"자료: 온비드 공매 물건({collected} 수집) · KB부동산 일반거래가({kb_asof}) · 브동산 그래프"
    im = chart(top, img / "chart-top.png", f"이번 주 수도권 공매 TOP{len(top)}",
               f"최저입찰가 ÷ KB 시세 · {mon.month}/{mon.day}~{sun.month}/{sun.day} 입찰 마감", src)
    th = im.crop((0, 0, im.width, min(im.height, 640))).convert("RGB")
    th.thumbnail((720, 720))
    th.save(img / "thumb.jpg", quality=82, optimize=True)

    # ---- 개수만 센 사실(해설 문단용)
    kinds = Counter(r["kind"] for r in top)
    sggs = Counter(r.get("sgg") for r in top).most_common(2)
    prpts = Counter(r.get("prpt") for r in top)
    sidos = Counter((r.get("sido") or "")[:2] for r in top)
    kind_txt = " · ".join(f"{k} {v}곳" for k, v in kinds.most_common())
    sgg_txt = ", ".join(f"{k} {v}곳" for k, v in sggs if k)
    prpt_txt = " · ".join(f"{k} {v}곳" for k, v in prpts.most_common() if k)
    sido_txt = " · ".join(f"{k} {v}곳" for k, v in sidos.most_common() if k)
    first_end = min(r["bid_end"] for r in top)

    place1, nm1, area1 = label(t1)
    TITLE = (f"수도권 - 이번 주 공매 TOP{len(top)} ({wlabel}) | {nm1} {t1['kind']}, "
             f"최저입찰가 {t1['lowest_txt']}(KB 시세의 {m1['lowest_to_market_pct']}%)")
    DESC = (f"브동산 공매 브리핑 — {mon.month}/{mon.day}~{sun.month}/{sun.day} 입찰이 끝나는 서울·경기·인천 아파트·오피스텔 공매 "
            f"{c['candidates']}건 중 KB 시세와 맞춘 물건을 최저입찰가 ÷ 시세 순으로 정리. 감정가 {cut_txt} 미만 물건은 따로 표시.")

    # ---- 표
    def row_top(i, r):
        p, n, ar = label(r)
        m = r["market"]
        return (f'<tr><td>{i}</td><td><b>{esc(n)}</b><br><span class="sm">{esc(p)} · {esc(r["kind"])} · {esc(ar)}</span></td>'
                f'<td class="figure"><b>{esc(r["lowest_txt"])}</b><br><span class="sm">감정가 {esc(r["apsl_txt"])}의 {r["lowest_to_apsl_pct"]}%</span></td>'
                f'<td class="figure"><span class="nw">{esc(m["median_txt"])}</span><br><span class="sm nw"><b>시세의 {m["lowest_to_market_pct"]}%</b></span></td>'
                f'<td class="nw">{esc(when(r["bid_end"]))}</td></tr>')

    top_rows = "".join(row_top(i, r) for i, r in enumerate(top, 1))

    def card(i, r):
        p, n, ar = label(r)
        m = r["market"]
        hand = r.get("handover") or "공고문 확인"
        return f'''<div class="gm-card"><div class="gm-h"><span class="gm-rank">{i}</span><b>{esc(n)}</b><span class="gm-kind">{esc(r["kind"])}</span></div>
<dl class="spec">
<div class="row"><dt>소재지</dt><dd>{esc(r.get("sido"))} {esc(p)} · {esc(ar)}</dd></div>
<div class="row"><dt>감정가 → 최저입찰가</dt><dd>{esc(r["apsl_txt"])} → <b>{esc(r["lowest_txt"])}</b> (감정가의 {r["lowest_to_apsl_pct"]}%)</dd></div>
<div class="row"><dt>KB 시세</dt><dd>{esc(m.get("complex"))} 전용 {m.get("area_m2")}㎡ 일반거래가 {esc(m["median_txt"])} ({esc(ymd_dot(m.get("as_of")))} 기준) → 최저입찰가는 <b>시세의 {m["lowest_to_market_pct"]}%</b></dd></div>
<div class="row"><dt>입찰 기간</dt><dd>{esc(when(r.get("bid_start")))} ~ {esc(when(r["bid_end"]))}</dd></div>
<div class="row"><dt>재산 종류</dt><dd>{esc(r.get("prpt"))} · 이번 공고 유찰 {r["fail_count"]}회 · 명도 책임 {esc(hand)}</dd></div>
<div class="row"><dt>온비드 번호</dt><dd>물건관리번호 {esc(r.get("cltrMngNo"))} · 온비드 물건번호 {esc(r.get("onbidCltrno"))}</dd></div>
</dl>
<p class="gm-check"><b>입찰 전 확인할 것</b> — 공고문의 임차인·점유 관계와 배분요구 내용, 낙찰 후 인도(명도) 책임, 등기부의 권리 관계, 밀린 관리비. 온비드에서 위 물건관리번호로 찾으면 공고문과 감정평가서를 볼 수 있다.</p></div>'''

    cards = "".join(card(i, r) for i, r in enumerate(top[:3], 1))

    deep_rows = "".join(
        f'<tr><td><b>{esc(label(r)[1])}</b><br><span class="sm">{esc(label(r)[0])} · {esc(r["kind"])} · {esc(label(r)[2])}</span></td>'
        f'<td class="figure"><b>{esc(r["lowest_txt"])}</b></td><td class="figure">감정가 {esc(r["apsl_txt"])}의 {r["lowest_to_apsl_pct"]}%</td></tr>'
        for r in deep)
    deep_sec = "" if not deep else f'''<section id="s4"><h2>4. 많이 유찰된 물건 — 순위에서 뺀 곳</h2>
<p>최저입찰가가 감정가의 {cut_txt}보다 낮게 내려간 물건은 이번 주 {c.get("deep_discount_total", len(deep))}건이다. 가격이 이만큼 내려간 데는 낙찰자가 떠안을 부담(임차인 보증금, 점유자 명도 등)처럼 이유가 있는 경우가 많아 순위에 넣지 않고 가격만 싣는다. 감정가 대비 가장 많이 내려간 {len(deep)}건이다.</p>
<div class="tablewrap"><table><thead><tr><th>물건</th><th>최저입찰가</th><th>감정가 대비</th></tr></thead><tbody>{deep_rows}</tbody></table></div>
<p class="note">공고문의 임차인·권리 내용을 꼭 확인하세요. 브동산은 이 물건들의 권리를 판단하지 않습니다.</p></section>'''

    lw = D.get("last_week") or {}
    lwc = lw.get("counts") or {}
    if lw.get("available") and sum(lwc.values()) > 0:
        lw_sec = f'''<section id="s5"><h2>5. 지난주 결과</h2><p>{esc(lw["start"])}~{esc(lw["end"])}에 개찰한 수도권 아파트·오피스텔 공매는 낙찰 {lwc.get("낙찰", 0)}건, 유찰 {lwc.get("유찰", 0)}건, 취소 {lwc.get("취소", 0)}건이다.''' + (
            f' 낙찰된 물건의 낙찰가는 감정가의 {lw["median_win_to_apsl_pct"]}%(중앙값)였다.' if lw.get("median_win_to_apsl_pct") is not None else "") + "</p></section>"
    else:
        lw_sec = '<section id="s5"><h2>5. 지난주 결과</h2><p>지난주 개찰 결과는 다음 회차부터 이 자리에 싣는다(낙찰·유찰 건수와 감정가 대비 낙찰가율).</p></section>'

    extra_txt = ""
    if extra:
        extra_txt = (f"<p>KB 시세를 맞추지 못해 순위에는 없지만, 감정가의 {cut_txt} 이상이면서 이번 공고에서 2번 넘게 유찰된 물건도 "
                     f"{len(extra)}건 있다: " + ", ".join(esc(label(r)[1]) for r in extra) + ".</p>")

    body = f'''<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/realestate.html">목록</a></div></div>
<div class="wrap">
<div class="titleblock"><h1>{esc(TITLE)}</h1></div>
<div class="byline"><span class="avatar">브</span><span class="who">브동산</span><span class="dot">·</span><span class="when">{pub.year}. {pub.month}. {pub.day}</span><span class="tag">공매 브리핑 No.{a.no:03d}</span></div>
</div>
<div class="hairline"></div>
<div class="wrap content">
<div class="cover"><img src="images/{slug}/chart-top.png" alt="이번 주 수도권 공매 TOP{len(top)} 최저입찰가와 KB 시세 비교 그래프" style="width:100%;display:block;"></div>
<div class="cover-cap">그래프: 최저입찰가가 KB 시세의 몇 %인지 — 온비드·KB부동산 공개 자료를 브동산이 다시 그림</div>
<section id="s1"><h2>1. 결론부터 — {wlabel} 수도권 공매</h2>{{S1STYLE}}
<p class="lede">{mon.month}월 {mon.day}일부터 {sun.month}월 {sun.day}일까지 입찰이 끝나는 서울·경기·인천 아파트·오피스텔 공매는 {c["candidates"]}건이다. 이 가운데 KB 시세와 정확히 맞춘 물건을 최저입찰가가 시세의 몇 %인지로 줄 세웠다.</p>
<dl class="summary-brief" aria-label="핵심 정보">
<div><dt>01 · 1위</dt><dd><strong>{esc(nm1)}</strong>({esc(place1)}, {esc(t1["kind"])}). 최저입찰가 <strong>{esc(t1["lowest_txt"])}</strong>로 KB 시세 {esc(m1["median_txt"])}의 <strong>{m1["lowest_to_market_pct"]}%</strong>.</dd></div>
<div><dt>02 · TOP{len(top)} 구성</dt><dd>{esc(kind_txt)}. {esc(sido_txt)}. {esc(prpt_txt)}.</dd></div>
<div><dt>03 · 가장 빠른 마감</dt><dd><strong>{esc(when(first_end))}</strong>. 공매는 온비드에서 전자입찰로만 받는다.</dd></div>
<div><dt>04 · 순위 기준</dt><dd>최저입찰가가 감정가의 {cut_txt} 이상인 물건만 줄 세웠다. 그보다 많이 내려간 {c.get("deep_discount_total", len(deep))}건은 4장에 가격만 싣는다.</dd></div>
</dl>
<p class="note">기준: 온비드 공매 물건 {esc(collected)} 수집 · KB부동산 일반거래가(같은 지번 단지·같은 전용면적, {esc(kb_asof)} 기준) · 지분 물건·일괄입찰·최저가 비공개 {sum((c.get("excluded") or {}).values())}건 제외.</p>
</section>
<section id="s2"><h2>2. 이번 주 TOP{len(top)} — 최저입찰가 ÷ KB 시세</h2>
<p>TOP{len(top)}에 오른 곳은 {esc(sgg_txt)} 순으로 많다. 감정가 대비 비율은 이미 몇 차례 값이 내려간 결과이고, 시세 대비 비율은 지금 KB 일반거래가와 견준 값이다.</p>
<div class="tablewrap"><table class="gm"><thead><tr><th>#</th><th>물건</th><th>최저입찰가</th><th>KB 시세</th><th>입찰 마감</th></tr></thead><tbody>{top_rows}</tbody></table></div>
{extra_txt}<p class="note">시세는 공매 물건과 지번주소가 같은 단지의 같은 전용면적 KB 일반거래가다. 층·향·상태는 반영하지 않았다.</p>
</section>
<section id="s3"><h2>3. 상위 3곳 한 장 요약</h2>{cards}</section>
{deep_sec}
{lw_sec}
<section id="s6"><h2>6. 공매가 처음이라면</h2><ol class="plain"><li><b>온비드 가입·공동인증서 등록</b> — 공매는 한국자산관리공사 온비드(onbid.co.kr)에서 전자입찰로 진행한다.</li><li><b>공고문·감정평가서 읽기</b> — 임차인·점유 관계, 배분요구, 인도 책임을 먼저 본다.</li><li><b>입찰보증금 준비</b> — 공고문에 적힌 비율만큼 입찰 기간 안에 낸다.</li><li><b>전자입찰</b> — 입찰 마감 시각 전에 금액을 적어 낸다.</li><li><b>개찰·잔금</b> — 개찰 결과를 확인하고, 낙찰되면 정해진 기한 안에 잔금을 낸다.</li></ol></section>
<section id="related"><h2>부동산이야기의 다른 포스팅</h2><div class="related-list"><a class="related-item" href="https://www.brandongsan.com/jupjup/"><span class="r-tag">줍줍찬스</span><span class="r-title">전국 미분양 줍줍 현황 — 선착순 동·호 지정 단지 모아 보기</span></a><a class="related-item" href="https://www.brandongsan.com/calc/acquisition-tax.html"><span class="r-tag">계산기</span><span class="r-title">취득세 계산기 — 주택 수·지역별 세율</span></a></div></section>
</div>

<footer>
  <div class="wrap">
    <div class="hairline" style="margin-bottom:20px;"></div>
    <p>
      이 글은 한국자산관리공사 온비드 공매 공개 데이터와 KB부동산 시세를 정리한 정보이며 투자 권유가 아니다. 권리관계와 입찰 조건은 반드시 온비드 공고문과 등기부로 직접 확인하세요. 브동산은 물건의 권리를 판단하지 않는다. 데이터 기준: 온비드 {esc(collected)} 수집, KB 일반거래가 {esc(kb_asof)}.
    </p>
  </div>
</footer>
'''
    tpl = (ROOT / "posts" / "dec-2026-move-in.html").read_text("utf-8")
    headp = tpl[: tpl.index("<body>")]
    headp = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="https://www.brandongsan.com/posts/{slug}.html">', headp)
    headp = re.sub(r"<title>.*?</title><!-- brand-icons -->.*?\n", f"<title>{esc(TITLE)}</title>\n", headp, flags=re.S)
    headp = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(DESC)}">', headp)
    headp = re.sub(r'<style id="cp-style">.*?</style>\n', "", headp, flags=re.S)
    headp += """<style id="gongmae">
.sm{font-size:12.5px;color:#8A8A8A;font-weight:400}
table.gm td{vertical-align:top}
table.gm td.figure b,table.gm td.figure>span.num{white-space:nowrap}
.nw{white-space:nowrap}
.gm-card{border:1px solid #E3E3E3;padding:16px 18px 6px;margin:18px 0}
.gm-h{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.gm-rank{font-weight:800;color:#C8A45C;font-size:20px}
.gm-h b{font-size:17px}
.gm-kind{font-size:12px;color:#8A8A8A;border:1px solid #E3E3E3;padding:1px 7px;border-radius:4px}
.gm-card dl.spec .row dt{flex-basis:132px}
.gm-check{font-size:13.5px;color:#555}
ol.plain{margin:14px 0;padding-left:22px}ol.plain li{margin:9px 0}
@media(max-width:520px){.gm-card dl.spec .row{flex-direction:column;gap:2px}}
</style>
"""
    s1style = tpl[tpl.index("<style>#s1 .summary-brief"): tpl.index("</style>", tpl.index("<style>#s1 .summary-brief")) + 8]
    tail = tpl[tpl.index("</footer>") + len("</footer>"):]
    out = headp + "<body>\n" + body.replace("{S1STYLE}", s1style) + tail
    (ROOT / "posts" / f"{slug}.html").write_text(out, "utf-8")
    entry = dict(id=slug, category="realestate", region="수도권", tag=f"공매 브리핑 No.{a.no:03d}", title=TITLE,
                 date=pub.isoformat(), dateLabel=f"{pub.year}. {pub.month}. {pub.day}", url=f"posts/{slug}.html",
                 thumb=f"posts/images/{slug}/thumb.jpg",
                 preview=f"<p>{mon.month}/{mon.day}~{sun.month}/{sun.day} 입찰이 끝나는 수도권 아파트·오피스텔 공매 {c['candidates']}건.</p>"
                         f"<p>1위 {esc(nm1)}: 최저입찰가 {esc(t1['lowest_txt'])}, KB 시세의 {m1['lowest_to_market_pct']}%.</p>")
    (img / "_entry.json").write_text(json.dumps(entry, ensure_ascii=False, indent=1), "utf-8")
    print(slug, TITLE)


if __name__ == "__main__":
    main()
