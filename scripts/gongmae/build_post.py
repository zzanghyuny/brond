#!/usr/bin/env python3
"""'수도권 공매' 주간 글 만들기 — 사이트 글 + 그래프 + 물건 사진 + 썸네일.

  python3 scripts/gongmae/build_post.py <주간 JSON> <No> [--date YYYY-MM-DD]
→ posts/gongmae-YYYY-wNN.html, posts/images/gongmae-YYYY-wNN/(chart-top.png, thumb.jpg, p-*.jpg, _entry.json)

목요일 밤 수집 → 금요일 아침 발행(다음 주 월~일 입찰 마감 물건 + 이번 주 개찰 결과). 아파트·오피스텔을 나눠 각 TOP10(그래프는 각 상위 5곳).
숫자는 collect.py가 만든 주간 JSON의 값(*_txt, *_pct)을 그대로 쓴다. 이 스크립트는 계산하지 않고
'몇 곳인지' 같은 개수만 센다. 만든 뒤 check.py로 대조한다. 권리분석 판정·투자 권유 문구는 넣지 않는다.
물건 사진은 온비드 공개 사진(thnlImgUrlAdr의 원본)을 받아 줄여 쓰고 '사진: 온비드'를 밝힌다. 못 받으면 사진 칸만 비운다.
작업지시서: https://claude.ai/artifact/SLRJVHxjJD3L3b6Mzc9qdm · 절차: docs/gongmae-runbook.md
"""
import argparse
import datetime as dt
import html
import io
import json
import os
import re
from collections import Counter
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FONT = os.environ.get("QUIZ_FONTS", "/tmp/nanum/")
INK, SOFT, FAINT, BRASS, LINE = (17, 17, 17), (85, 85, 85), (150, 150, 150), (200, 164, 92), (227, 227, 227)
WD = "월화수목금토일"
KINDS = ("아파트", "오피스텔")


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


def is_kb(m):
    """시세 출처가 KB 일반거래가인지(아니면 국토부 실거래 중앙값)."""
    return str((m or {}).get("source", "")).startswith("KB")


def mlabel(m):
    """시세 이름 — 물건마다 출처대로: 'KB 시세' 또는 '실거래가'(2026.12.4: 국토부 실거래 API가 열려 KB 없는 물건은 실거래 중앙값)."""
    return "KB 시세" if is_kb(m) else "실거래가"


def mdeals(m):
    """실거래 근거 짧게: '실거래 1건 · 거래 적음' (KB면 빈 문자열)."""
    if is_kb(m):
        return ""
    n = m.get("deals")
    return f"실거래 {n}건" + (" · 거래 적음" if m.get("few_deals") else "")


def mdetail(m):
    """시세 근거 한 줄(숫자는 JSON 값 그대로)."""
    if is_kb(m):
        return f"{m.get('complex')} 전용 {m.get('area_m2')}㎡ KB 일반거래가 {m['median_txt']} ({ymd_dot(m.get('as_of'))} 기준)"
    n = m.get("deals")
    what = f"국토부 실거래 {n}건" + ("" if n == 1 else " 중앙값")
    few = " · 거래 적음" if m.get("few_deals") else ""
    return (f"{m.get('complex')} 같은 지번·비슷한 면적(±3㎡) 최근 12개월 {what} {m['median_txt']}"
            f" (최근 거래 {ymd_dot(m.get('as_of'))}{few})")


def kb_asof_of(lists):
    """KB 시세 기준일 — KB로 맞춘 첫 물건의 as_of."""
    for v in lists:
        for r in v:
            if is_kb(r.get("market")):
                return ymd_dot(r["market"].get("as_of"))
    return ""


def has_rtms(lists):
    return any(r.get("market") and not is_kb(r["market"]) for v in lists for r in v)


def label(r):
    """표에 쓰는 짧은 이름: '영등포구 당산동4가 · 해라톤시티2 303호 · 전용 27.6㎡'"""
    m = r.get("market") or {}
    cx = m.get("complex") or ""
    place = f"{r.get('sgg') or ''} {r.get('emd') or ''}".strip()
    nm = f"{cx} {ho(r['name'])}".strip() if cx else (ho(r["name"]) or r["name"][:30])
    area = f"전용 {r['area_m2']:.1f}㎡" if r.get("area_m2") else ""
    return place, nm, area


def rounds_txt(r):
    """같은 물건의 같은 주 다른 회차 요약: '같은 주 다른 회차 3번(가장 이른 회차 12/10(목) 11:00 마감 4억 96만)'."""
    o = sorted(r.get("other_rounds") or [], key=lambda x: str(x.get("bid_end")))
    if not o:
        return ""
    return f'같은 주 다른 회차 {len(o)}번(가장 이른 회차 {html.escape(when(o[0].get("bid_end")))} 마감 {html.escape(o[0]["lowest_txt"])})'


def week_of_month(mon: dt.date):
    """주 번호는 그 주 목요일이 속한 달 기준: 2026-12-07(월) 주 → 목요일 12/10 → '12월 2주'."""
    thu = mon + dt.timedelta(days=3)
    return f"{thu.month}월 {(thu.day - 1) // 7 + 1}주"


def chart(groups, path, title, sub, src):
    """가로 막대: 최저입찰가 ÷ KB 시세(%). 아파트·오피스텔 묶음. 1000px 폭·글씨 28px 안팎(폰에서 읽히게)."""
    W, rh, gh = 1000, 104, 78
    rows = sum(len(v) for _, v in groups)
    H = 196 + gh * len(groups) + rh * rows + 130
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    d.text((48, 40), title, font=F(46, "X"), fill=INK)
    d.text((48, 106), sub, font=F(28, "R"), fill=SOFT)
    d.line((48, 168, W - 48, 168), fill=INK, width=3)
    x0, x1 = 430, W - 170
    scale = (x1 - x0) / 100.0
    y = 188
    for gname, top in groups:
        d.text((48, y + 18), f"{gname} TOP{len(top)}", font=F(32, "X"), fill=INK)
        lab = "시세 100%"
        d.text((x1 - d.textlength(lab, font=F(24, "R")) / 2, y + 26), lab, font=F(24, "R"), fill=FAINT)
        y += gh
        d.line((x1, y, x1, y + rh * len(top)), fill=FAINT, width=2)
        for i, r in enumerate(top):
            pct = r["market"]["lowest_to_market_pct"]
            c = BRASS if i == 0 else INK
            d.text((48, y + 22), f"{i + 1}", font=F(34, "X"), fill=c)
            nm = r["market"].get("complex") or ""
            while d.textlength(nm, font=F(32, "B")) > x0 - 120:
                nm = nm[:-1]
            d.text((98, y + 8), nm, font=F(32, "B"), fill=INK)
            d.text((98, y + 52), f"{r.get('sgg') or ''} · {ho(r['name'])}"[:15], font=F(26, "R"), fill=SOFT)
            L = max(6, round(scale * min(pct, 100)))
            d.rectangle((x0, y + 24, x0 + L, y + 74), fill=c)
            d.text((x0 + L + 14, y + 26), f"{pct}%", font=F(34, "X"), fill=INK)
            if not is_kb(r["market"]):  # KB 없는 물건은 실거래가 기준임을 막대 옆에 밝힌다
                tag = f"실거래 {r['market'].get('deals')}건"
                tw = d.textlength(tag, font=F(24, "R"))
                tx = min(x0 + L + 14, W - 24 - tw)
                d.rectangle((tx - 4, y + 66, tx + tw + 4, y + 94), fill="white")
                d.text((tx, y + 66), tag, font=F(24, "R"), fill=SOFT)
            d.line((48, y + rh - 4, W - 48, y + rh - 4), fill=LINE, width=1)
            y += rh
    lines = [src] if d.textlength(src, font=F(24, "R")) <= W - 96 else src.split(" · ", 1)
    for k, line in enumerate(lines):
        d.text((48, H - 92 + k * 34), line, font=F(24, "R"), fill=FAINT)
    im.save(path, optimize=True)
    return im


def photo(r, dest: Path):
    """온비드 물건 사진 원본(downloadImageKind 빼면 원본)을 받아 긴 변 720px로 줄인다. 실패하면 None."""
    url = r.get("thumb") or ""
    if not url.startswith("http"):
        return None
    if dest.exists():
        return dest.name
    full = re.sub(r"&downloadImageKind=[^&]*", "", url)
    for u in (full, url):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (brandongsan gongmae brief)"})
            raw = urllib.request.urlopen(req, timeout=20).read()
            im = Image.open(io.BytesIO(raw)).convert("RGB")
            if min(im.size) < 60:
                continue
            im.thumbnail((720, 720))
            im.save(dest, quality=80, optimize=True)
            return dest.name
        except Exception:  # noqa: BLE001 — 사진은 없어도 글은 나간다
            continue
    return None


CSS = """<style id="gongmae">
.sm{font-size:12.5px;color:#8A8A8A;font-weight:400}
.nw{white-space:nowrap}
ol.gm-list{list-style:none;margin:14px 0 6px;padding:0;border-top:2px solid #111}
.gm-item{display:flex;gap:14px;padding:16px 0;border-bottom:1px solid #E3E3E3;align-items:flex-start}
.gm-ph{flex:0 0 120px;height:120px;object-fit:cover;background:#F2F2F2}
.gm-noph{flex:0 0 120px;height:120px;background:#F2F2F2;color:#AAA;font-size:12px;display:flex;align-items:center;justify-content:center}
.gm-body{flex:1;min-width:0}
.gm-t{display:flex;gap:8px;align-items:baseline}
.gm-rank{font-weight:800;color:#111;font-size:19px;flex:0 0 auto}
.gm-item:first-child .gm-rank{color:#C8A45C}
.gm-t b{font-size:16.5px;line-height:1.35;word-break:keep-all}
.gm-where{font-size:12.5px;color:#8A8A8A;margin:3px 0 8px;word-break:keep-all}
.gm-pct{display:flex;align-items:center;gap:8px;margin:0 0 7px}
.gm-bar{flex:1;max-width:240px;height:12px;background:#EEE;position:relative}
.gm-bar i{position:absolute;left:0;top:0;bottom:0;background:#111}
.gm-item:first-child .gm-bar i{background:#C8A45C}
.gm-pct b{font-size:14px;white-space:nowrap}
.gm-kv{display:grid;grid-template-columns:auto 1fr;gap:3px 12px;margin:0;font-size:14px;line-height:1.5}
.gm-kv dt{color:#8A8A8A;font-weight:400;white-space:nowrap}
.gm-kv dd{margin:0;word-break:keep-all}
.gm-kv dd b{font-size:15px}
.gm-card{border:1px solid #E3E3E3;margin:18px 0}
.gm-card .gm-big{max-height:420px;object-fit:contain;background:#F2F2F2}
.gm-card .gm-in{padding:14px 16px 4px}
.gm-h{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.gm-h .gm-rank{color:#C8A45C}
.gm-h b{font-size:17px}
.gm-kind{font-size:12px;color:#8A8A8A;border:1px solid #E3E3E3;padding:1px 7px;border-radius:4px}
.gm-card dl.spec .row dt{flex-basis:120px}
.gm-check{font-size:13.5px;color:#555}
.gm-deep{list-style:none;margin:12px 0;padding:0;border-top:2px solid #111}
.gm-deep li{padding:12px 0;border-bottom:1px solid #E3E3E3;font-size:14px;line-height:1.55}
.gm-deep li b{word-break:keep-all}
ol.plain{margin:14px 0;padding-left:22px}ol.plain li{margin:9px 0}
.photo-cap{font-size:12px;color:#8A8A8A;margin:4px 0 0}
@media(max-width:520px){
 .gm-item{gap:11px}
 .gm-ph,.gm-noph{flex-basis:92px;height:92px}
 .gm-t b{font-size:15.5px}
 .gm-bar{max-width:none}
 .gm-card dl.spec .row{flex-direction:column;gap:2px}
 .gm-card dl.spec .row dt{flex-basis:auto}
}
</style>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("no", type=int)
    ap.add_argument("--date", help="발행일(YYYY-MM-DD). 없으면 대상 주 바로 앞 금요일")
    ap.add_argument("--no-photo", action="store_true", help="온비드 사진을 받지 않는다")
    a = ap.parse_args()
    D = json.loads(Path(a.data).read_text("utf-8"))
    wk = D["week"]
    mon = dt.date.fromisoformat(wk["start"])
    sun = dt.date.fromisoformat(wk["end"])
    pub = dt.date.fromisoformat(a.date) if a.date else mon - dt.timedelta(days=3)
    slug = f"gongmae-{wk['label']}"
    img = ROOT / "posts" / "images" / slug
    img.mkdir(parents=True, exist_ok=True)
    tbk = D.get("top_by_kind") or {k: [r for r in D["top"] if r["kind"] == k][:10] for k in KINDS}
    NT = max(len(v) for v in tbk.values()) if tbk else 0
    groups = [(k, tbk.get(k) or []) for k in KINDS]
    deep, extra = D.get("deep_discount") or [], D.get("no_market_failed2plus") or []
    c = D["counts"]
    bk = c.get("by_kind") or {}
    rules = D.get("rules") or {"top_min_lowest_to_apsl_pct": 50.0}
    cut_txt = f"{rules['top_min_lowest_to_apsl_pct']:g}%"
    if not any(v for _, v in groups):
        raise SystemExit("TOP이 비어 있어 글을 만들지 않습니다(작업지시서: 발행 건너뛰기).")
    lead_kind, lead_list = next((k, v) for k, v in groups if v)
    t1 = lead_list[0]
    m1 = t1["market"]
    kb_asof = kb_asof_of(v for _, v in groups)
    rt = has_rtms(v for _, v in groups)  # KB 없이 국토부 실거래가로 맞춘 물건이 순위에 있는가
    collected = D["collected_at"][:16].replace("T", " ")
    wlabel = week_of_month(mon)
    span = f"{mon.month}/{mon.day}~{sun.month}/{sun.day}"

    # ---- 그래프·썸네일
    src = (f"자료: 온비드 공매 물건({collected} 수집) · KB부동산 일반거래가({kb_asof})"
           + (" · 국토부 실거래가" if rt else "") + " · 브동산 그래프")
    shown = [(k, v) for k, v in groups if v]
    im = chart([(k, v[:5]) for k, v in shown], img / "chart-top.png", f"수도권 공매 {wlabel} · 종류별 상위 5곳",
               f"최저입찰가 ÷ {'시세(KB·실거래)' if rt else 'KB 시세'} · {span} 입찰 마감", src)
    th = im.crop((0, 0, im.width, min(im.height, 640))).convert("RGB")
    th.thumbnail((720, 720))
    th.save(img / "thumb.jpg", quality=82, optimize=True)

    # ---- 물건 사진(온비드)
    pics = {}
    if not a.no_photo:
        for k, v in groups:
            for i, r in enumerate(v, 1):
                pics[r["id"]] = photo(r, img / f"p-{'apt' if k == '아파트' else 'offi'}-{i}.jpg")

    def ph(r, cls="gm-ph", w="120px"):
        f = pics.get(r["id"])
        if not f:
            return '<div class="gm-noph">사진 없음</div>' if cls == "gm-ph" else ""
        p, n, _ = label(r)
        style = "width:100%;display:block;" if cls == "gm-big" else f"width:{w};display:block;"
        return f'<img class="{cls}" src="images/{slug}/{f}" alt="{esc(n)} 공매 물건 사진(온비드)" loading="lazy" style="{style}">'

    # ---- 개수만 센 사실(해설 문단용)
    allt = [r for _, v in groups for r in v]
    sggs = Counter(r.get("sgg") for r in allt).most_common(2)
    sgg_txt = ", ".join(f"{k} {v}곳" for k, v in sggs if k)
    first_end = min(r["bid_end"] for r in allt)

    place1, nm1, area1 = label(t1)
    TITLE = (f"수도권 - {wlabel} 공매 아파트·오피스텔 TOP{NT} | {nm1} {t1['kind']}, "
             f"최저입찰가 {t1['lowest_txt']}({mlabel(m1)}의 {m1['lowest_to_market_pct']}%)")
    DESC = (f"브동산 공매 브리핑 — {span} 입찰이 끝나는 서울·경기·인천 공매 아파트 {bk.get('아파트', {}).get('candidates', '')}건·"
            f"오피스텔 {bk.get('오피스텔', {}).get('candidates', '')}건 중 시세(KB 일반거래가, 없으면 국토부 실거래가)와 맞춘 물건을 최저입찰가 ÷ 시세 순으로 각 TOP{NT}. 물건 사진 포함.")

    def item(i, r):
        p, n, ar = label(r)
        m = r["market"]
        pct = m["lowest_to_market_pct"]
        return (f'<li class="gm-item">{ph(r)}<div class="gm-body">'
                f'<div class="gm-t"><span class="gm-rank">{i}</span><b>{esc(n)}</b></div>'
                f'<div class="gm-where">{esc(p)} · {esc(ar)} · {esc(r.get("prpt"))}</div>'
                f'<div class="gm-pct"><span class="gm-bar"><i style="width:{min(pct, 100)}%"></i></span><b>{mlabel(m)}의 {pct}%</b></div>'
                f'<dl class="gm-kv"><dt>최저입찰가</dt><dd><b>{esc(r["lowest_txt"])}</b></dd>'
                f'<dt>{mlabel(m)}</dt><dd>{esc(m["median_txt"])}' + (f' <span class="sm nw">({esc(mdeals(m))})</span>' if mdeals(m) else "") + '</dd>'
                f'<dt>감정가</dt><dd>{esc(r["apsl_txt"])} <span class="sm nw">(최저가 {r["lowest_to_apsl_pct"]}%)</span></dd>'
                f'<dt>입찰 마감</dt><dd>{esc(when(r["bid_end"]))}</dd>{other(r)}</dl>'
                f'</div></li>')

    def other(r):
        o = r.get("other_rounds") or []
        if not o:
            return ""
        return f'<dt>다른 회차</dt><dd class="sm">{rounds_txt(r)}</dd>'

    def kind_sec(no, k, v):
        b = bk.get(k) or {}
        if not v:
            return (f'<section id="s{no}"><h2>{no}. {k} TOP{NT}</h2><p>이번 주 입찰이 끝나는 {k} 공매 중 시세와 맞춘 물건이 없다'
                    f'(후보 {b.get("candidates", 0)}건).</p></section>')
        return (f'<section id="s{no}"><h2>{no}. {k} TOP{len(v)}</h2>'
                f'<p>{span}에 입찰이 끝나는 {k} 공매 {b.get("candidates", "")}건 가운데 시세와 맞춘 {b.get("ranked", "")}건을 최저입찰가 ÷ 시세가 낮은 순으로 줄 세웠다.</p>'
                f'<ol class="gm-list">{"".join(item(i, r) for i, r in enumerate(v, 1))}</ol>'
                f'<p class="photo-cap">사진: 온비드(한국자산관리공사) 공매 물건 사진. 빨간 표시는 온비드 원본에 있던 것이다.</p></section>')

    def card(i, r):
        p, n, ar = label(r)
        m = r["market"]
        hand = r.get("handover") or "공고문 확인"
        return f'''<div class="gm-card">{ph(r, "gm-big")}<div class="gm-in"><div class="gm-h"><span class="gm-rank">{i}위</span><b>{esc(n)}</b><span class="gm-kind">{esc(r["kind"])}</span></div>
<dl class="spec">
<div class="row"><dt>소재지</dt><dd>{esc(r.get("sido"))} {esc(p)} · {esc(ar)}</dd></div>
<div class="row"><dt>감정가 → 최저가</dt><dd>{esc(r["apsl_txt"])} → <b>{esc(r["lowest_txt"])}</b> (감정가의 {r["lowest_to_apsl_pct"]}%)</dd></div>
<div class="row"><dt>{mlabel(m)}</dt><dd>{esc(mdetail(m))} → 최저입찰가는 <b>시세의 {m["lowest_to_market_pct"]}%</b></dd></div>
<div class="row"><dt>입찰 기간</dt><dd>{esc(when(r.get("bid_start")))} ~ {esc(when(r["bid_end"]))}{"" if not r.get("other_rounds") else " · " + rounds_txt(r)}</dd></div>
<div class="row"><dt>재산 종류</dt><dd>{esc(r.get("prpt"))} · 이번 공고 유찰 {r["fail_count"]}회 · 명도 책임 {esc(hand)}</dd></div>
<div class="row"><dt>온비드 번호</dt><dd>물건관리번호 {esc(r.get("cltrMngNo"))} · 물건번호 {esc(r.get("onbidCltrno"))}</dd></div>
</dl>
<p class="gm-check"><b>입찰 전 확인할 것</b> — 공고문의 임차인·점유 관계와 배분요구 내용, 낙찰 후 인도(명도) 책임, 등기부의 권리 관계, 밀린 관리비. 온비드에서 위 물건관리번호로 찾으면 공고문과 감정평가서를 볼 수 있다.</p></div></div>'''

    cards = "".join(f'<h3>{k} TOP{min(3, len(v))}</h3>' + "".join(card(i, r) for i, r in enumerate(v[:3], 1)) for k, v in groups if v)

    deep_items = "".join(
        f'<li><b>{esc(label(r)[1])}</b> <span class="sm">{esc(r["kind"])}</span><br><span class="sm">{esc(label(r)[0])} · {esc(label(r)[2])}</span><br>'
        f'최저입찰가 <b>{esc(r["lowest_txt"])}</b> · 감정가 <span class="nw">{esc(r["apsl_txt"])}</span>의 {r["lowest_to_apsl_pct"]}%</li>'
        for r in deep)
    deep_sec = "" if not deep else f'''<section id="s5"><h2>5. 많이 유찰된 물건 — 순위에서 뺀 곳</h2>
<p>최저입찰가가 감정가의 {cut_txt}보다 낮게 내려간 물건은 이번 주 {c.get("deep_discount_total", len(deep))}건이다. 낙찰자가 떠안을 부담(임차인 보증금, 점유자 명도 등)처럼 이유가 있는 경우가 많아 순위에 넣지 않고 가격만 싣는다. 감정가 대비 가장 많이 내려간 {len(deep)}건이다.</p>
<ul class="gm-deep">{deep_items}</ul>
<p class="note">공고문의 임차인·권리 내용을 꼭 확인하세요. 브동산은 이 물건들의 권리를 판단하지 않습니다.</p></section>'''

    lw = D.get("last_week") or {}
    lwc = lw.get("counts") or {}
    cday = dt.date.fromisoformat(D["collected_at"][:10])
    lw_end = min(dt.date.fromisoformat(lw["end"]), cday) if lw.get("end") else cday
    if lw.get("available") and sum(lwc.values()) > 0:
        ls = dt.date.fromisoformat(lw["start"])
        lw_sec = (f'<section id="s6"><h2>6. 이번 주 개찰 결과</h2><p>{ls.month}/{ls.day}~{lw_end.month}/{lw_end.day}에 개찰한 수도권 아파트·오피스텔 공매는 '
                  f'낙찰 {lwc.get("낙찰", 0)}건, 유찰 {lwc.get("유찰", 0)}건, 취소 {lwc.get("취소", 0)}건이다.') + (
            f' 낙찰된 물건의 낙찰가는 감정가의 {lw["median_win_to_apsl_pct"]}%(중앙값)였다.' if lw.get("median_win_to_apsl_pct") is not None else "") + "</p></section>"
    else:
        lw_sec = '<section id="s6"><h2>6. 이번 주 개찰 결과</h2><p>개찰 결과는 다음 회차부터 이 자리에 싣는다(낙찰·유찰 건수와 감정가 대비 낙찰가율).</p></section>'

    extra_txt = ""
    if extra:
        extra_txt = (f"<p>시세를 맞추지 못해 순위에는 없지만, 감정가의 {cut_txt} 이상이면서 이번 공고에서 2번 넘게 유찰된 물건도 "
                     f"{len(extra)}건 있다: " + ", ".join(esc(f"{label(r)[0]} {label(r)[1]}" if not (r.get("market") or {}).get("complex") else label(r)[1]) for r in extra) + ".</p>")

    brief = "".join(
        f'<div><dt>0{n} · {k} 1위</dt><dd><strong>{esc(label(v[0])[1])}</strong>({esc(label(v[0])[0])}). 최저입찰가 <strong>{esc(v[0]["lowest_txt"])}</strong>로 '
        f'{mlabel(v[0]["market"])} {esc(v[0]["market"]["median_txt"])}의 <strong>{v[0]["market"]["lowest_to_market_pct"]}%</strong>.</dd></div>'
        for n, (k, v) in enumerate(shown, 1))
    nb = len(shown)

    body = f'''<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/realestate.html">목록</a></div></div>
<div class="wrap">
<div class="titleblock"><h1>{esc(TITLE)}</h1></div>
<div class="byline"><span class="avatar">브</span><span class="who">브동산</span><span class="dot">·</span><span class="when">{pub.year}. {pub.month}. {pub.day}</span><span class="tag">공매 브리핑 No.{a.no:03d}</span></div>
</div>
<div class="hairline"></div>
<div class="wrap content">
<div class="cover"><img src="images/{slug}/chart-top.png" alt="{wlabel} 수도권 공매 아파트·오피스텔 상위 5곳 최저입찰가와 시세 비교 그래프" style="width:100%;display:block;"></div>
<div class="cover-cap">그래프: 종류별 상위 5곳의 최저입찰가가 시세의 몇 %인지 — 온비드·KB부동산{"·국토부 실거래" if rt else ""} 공개 자료를 브동산이 다시 그림. 10위까지는 아래 목록</div>
<section id="s1"><h2>1. 결론부터 — {wlabel} 수도권 공매</h2>{{S1STYLE}}
<p class="lede">{mon.month}월 {mon.day}일(월)부터 {sun.month}월 {sun.day}일까지 입찰이 끝나는 서울·경기·인천 공매는 아파트 {bk.get("아파트", {}).get("candidates", "")}건, 오피스텔 {bk.get("오피스텔", {}).get("candidates", "")}건이다. 각각 시세(KB 일반거래가, 없으면 국토부 실거래가)와 맞춘 물건을 최저입찰가가 시세의 몇 %인지로 줄 세웠다.</p>
<dl class="summary-brief" aria-label="핵심 정보">
{brief}
<div><dt>0{nb + 1} · 가장 빠른 마감</dt><dd><strong>{esc(when(first_end))}</strong>. 공매는 온비드에서 전자입찰로만 받는다. 주말에 공고문·감정평가서를 미리 보세요.</dd></div>
<div><dt>0{nb + 2} · 순위 기준</dt><dd>최저입찰가가 감정가의 {cut_txt} 이상인 물건만 줄 세웠다. 그보다 많이 내려간 {c.get("deep_discount_total", len(deep))}건은 5장에 가격만 싣는다.</dd></div>
</dl>
<p class="note">기준: 온비드 공매 물건 {esc(collected)} 수집 · KB부동산 일반거래가(같은 지번 단지·같은 전용면적, {esc(kb_asof)} 기준){" · KB 시세가 없으면 국토부 실거래가(같은 지번·전용면적 ±3㎡, 최근 12개월 중앙값, 3건 미만은 ‘거래 적음’)" if rt else ""} · 지분 물건·일괄입찰·최저가 비공개 {sum((c.get("excluded") or {}).values())}건 제외.</p>
</section>
{kind_sec(2, "아파트", tbk.get("아파트") or [])}
{kind_sec(3, "오피스텔", tbk.get("오피스텔") or [])}
<section id="s4"><h2>4. TOP3 자세히</h2><p>TOP{NT}에 많이 오른 곳은 {esc(sgg_txt)}이다. 감정가 대비 비율은 이미 몇 차례 값이 내려간 결과이고, 시세 대비 비율은 지금 시세(KB 일반거래가, 없으면 최근 실거래가)와 견준 값이다.</p>{cards}
{extra_txt}<p class="note">시세는 공매 물건과 지번주소가 같은 단지의 같은 전용면적 KB 일반거래가다.{" KB 시세가 없는 물건은 같은 지번·비슷한 면적(±3㎡)의 최근 12개월 국토부 실거래가 중앙값을 썼고, 거래가 3건 미만이면 ‘거래 적음’으로 적었다. 거래가 적으면 시세가 실제와 다를 수 있다." if rt else ""} 층·향·상태는 반영하지 않았다.</p></section>
{deep_sec}
{lw_sec}
<section id="s7"><h2>7. 공매가 처음이라면</h2><ol class="plain"><li><b>온비드 가입·공동인증서 등록</b> — 공매는 한국자산관리공사 온비드(onbid.co.kr)에서 전자입찰로 진행한다.</li><li><b>공고문·감정평가서 읽기</b> — 임차인·점유 관계, 배분요구, 인도 책임을 먼저 본다.</li><li><b>입찰보증금 준비</b> — 공고문에 적힌 비율만큼 입찰 기간 안에 낸다.</li><li><b>전자입찰</b> — 입찰 마감 시각 전에 금액을 적어 낸다.</li><li><b>개찰·잔금</b> — 개찰 결과를 확인하고, 낙찰되면 정해진 기한 안에 잔금을 낸다.</li></ol></section>
<section id="related"><h2>부동산이야기의 다른 포스팅</h2><div class="related-list"><a class="related-item" href="https://www.brandongsan.com/jupjup/"><span class="r-tag">줍줍찬스</span><span class="r-title">전국 미분양 줍줍 현황 — 선착순 동·호 지정 단지 모아 보기</span></a><a class="related-item" href="https://www.brandongsan.com/calc/acquisition-tax.html"><span class="r-tag">계산기</span><span class="r-title">취득세 계산기 — 주택 수·지역별 세율</span></a></div></section>
</div>

<footer>
  <div class="wrap">
    <div class="hairline" style="margin-bottom:20px;"></div>
    <p>
      이 글은 한국자산관리공사 온비드 공매 공개 데이터·물건 사진과 KB부동산 시세{"·국토부 실거래가" if rt else ""}를 정리한 정보이며 투자 권유가 아니다. 권리관계와 입찰 조건은 반드시 온비드 공고문과 등기부로 직접 확인하세요. 브동산은 물건의 권리를 판단하지 않는다. 데이터 기준: 온비드 {esc(collected)} 수집, KB 일반거래가 {esc(kb_asof)}.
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
    headp += CSS
    s1style = tpl[tpl.index("<style>#s1 .summary-brief"): tpl.index("</style>", tpl.index("<style>#s1 .summary-brief")) + 8]
    tail = tpl[tpl.index("</footer>") + len("</footer>"):]
    out = headp + "<body>\n" + body.replace("{S1STYLE}", s1style) + tail
    (ROOT / "posts" / f"{slug}.html").write_text(out, "utf-8")
    a1 = (tbk.get("아파트") or [None])[0]
    o1 = (tbk.get("오피스텔") or [None])[0]
    pv = "".join(f"<p>{k} 1위 {esc(label(r)[1])}: 최저입찰가 {esc(r['lowest_txt'])}, {mlabel(r['market'])}의 {r['market']['lowest_to_market_pct']}%.</p>"
                 for k, r in (("아파트", a1), ("오피스텔", o1)) if r)
    entry = dict(id=slug, category="realestate", region="수도권", tag=f"공매 브리핑 No.{a.no:03d}", title=TITLE,
                 date=pub.isoformat(), dateLabel=f"{pub.year}. {pub.month}. {pub.day}", url=f"posts/{slug}.html",
                 thumb=f"posts/images/{slug}/thumb.jpg",
                 preview=f"<p>{span} 입찰이 끝나는 수도권 공매 아파트·오피스텔 각 TOP{NT}.</p>" + pv)
    (img / "_entry.json").write_text(json.dumps(entry, ensure_ascii=False, indent=1), "utf-8")
    print(slug, TITLE, f"· 사진 {sum(1 for v in pics.values() if v)}/{len(pics)}")


if __name__ == "__main__":
    main()
