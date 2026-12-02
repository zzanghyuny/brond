"""맞춤단지 가격 매력 계산 — collect.py가 모은 JSON(finder-data 브랜치 regions/*.json)으로 단지별 값을 만든다.

  python3 scripts/finder/score.py <regions 폴더> --out <결과 JSON>

기획서 '무료판 확정(2026.12.2)':
- 시세 = 최근 6개월 실거래 중간값과 KB 일반가를 섞는다. 거래가 많을수록 실거래 비중을 높인다(비중은 내부용, 공개하지 않음).
- 덜 오름 = ① 최근 1년 상승률 ② 직전 고점(2021~2022) 대비 회복률을, 주변 비교단지(같은 평형·연식 ±7년·1.2km) 평균과 비교해 합친다.
  고점 이후 입주한 단지(2021~2022 거래 없음)는 ①만 쓴다.
- 회전율 = 최근 6개월 매매 건수 ÷ 세대수.
- 덜 올랐는데 거래가 활발한 단지가 가장 높다.
숫자는 JSON 값으로만 계산하고, 표본이 모자라면 값을 비워 둔다(지어내지 않는다).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import statistics
from pathlib import Path

RECENT_M = 6            # 최근 시세 창(개월)
YOY_GAP_M = 12          # 1년 전 비교 창은 최근 창보다 12개월 앞
PEAK_FROM, PEAK_TO = "2021-01", "2022-12"
MIN_DEALS = 2           # 창마다 최소 거래 수
NEAR_KM, AGE_BAND = 1.2, 7
MIN_PEERS = 3

# 시세 섞는 비중(내부용): 최근 6개월 거래 수 → 실거래 비중
def rtms_weight(n: int) -> float:
    return 0.0 if n == 0 else 0.3 if n <= 2 else 0.5 if n <= 5 else 0.7


def ym_shift(d: dt.date, months: int) -> str:
    y, m = d.year, d.month - months
    while m <= 0:
        y, m = y - 1, m + 12
    return f"{y}-{m:02d}"


def window(trades: list[dict], band: str, start: str, end: str) -> list[int]:
    """start·end는 'YYYY-MM'(포함)."""
    return [t["man"] for t in trades if t["band"] == band and start <= t["date"][:7] <= end]


def km(a, b) -> float:
    r = 6371.0
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp, dl = p2 - p1, math.radians(b[1] - a[1])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def built_year(c: dict) -> int | None:
    for v in (c.get("used_date"), c.get("built_ym"), c.get("build_year")):
        s = str(v or "")[:4]
        if s.isdigit():
            return int(s)
    return None


def kb_price(c: dict, band: str) -> tuple[float | None, str | None]:
    rows = ((c.get("kb") or {}).get("prices") or {}).get(band) or []
    # 같은 평형대에 타입이 여럿이면 세대수가 가장 많은 타입의 일반가
    rows = [r for r in rows if r.get("general_man")]
    if not rows:
        return None, None
    r = max(rows, key=lambda r: float(r.get("households") or 0))
    return float(r["general_man"]), r.get("as_of")


def band_values(c: dict, band: str, today: dt.date) -> dict | None:
    tr = c.get("trades") or []
    now_end = ym_shift(today, 0)
    now_start = ym_shift(today, RECENT_M - 1)
    recent = window(tr, band, now_start, now_end)
    kb, kb_asof = kb_price(c, band)
    if not recent and kb is None:
        return None
    med = statistics.median(recent) if recent else None
    w = rtms_weight(len(recent)) if kb is not None else (1.0 if recent else 0.0)
    price = (w * med if med else 0) + ((1 - w) * kb if kb is not None and w < 1 else 0)
    # ① 1년 상승률: 최근 6개월 중간값 vs 12개월 앞 6개월 중간값(실거래끼리 비교)
    prev = window(tr, band, ym_shift(today, YOY_GAP_M + RECENT_M - 1), ym_shift(today, YOY_GAP_M))
    yoy = (statistics.median(recent) / statistics.median(prev) - 1) * 100 \
        if len(recent) >= MIN_DEALS and len(prev) >= MIN_DEALS else None
    # ② 직전 고점 대비 회복률: 2021~2022 분기별 중간값의 최고치 대비 지금 시세
    q: dict[str, list[int]] = {}
    for t in tr:
        if t["band"] == band and PEAK_FROM <= t["date"][:7] <= PEAK_TO:
            y, m = int(t["date"][:4]), int(t["date"][5:7])
            q.setdefault(f"{y}Q{(m - 1) // 3 + 1}", []).append(t["man"])
    qmed = {k: statistics.median(v) for k, v in q.items() if len(v) >= MIN_DEALS}
    peak_q = max(qmed, key=qmed.get) if qmed else None
    recovery = price / qmed[peak_q] * 100 if peak_q and price else None
    return {"price_man": round(price), "rtms_median_man": med, "rtms_deals_6m": len(recent),
            "kb_general_man": kb, "kb_as_of": kb_asof, "rtms_weight": w,
            "yoy_pct": round(yoy, 1) if yoy is not None else None,
            "peak_quarter": peak_q, "peak_man": qmed.get(peak_q) if peak_q else None,
            "recovery_pct": round(recovery, 1) if recovery is not None else None}


def score(regions_dir: Path, today: dt.date) -> dict:
    complexes = []
    for f in sorted(regions_dir.glob("*.json")):
        d = json.loads(f.read_text("utf-8"))
        for c in d.get("complexes", []):
            c["_region"] = d["region"]
            complexes.append(c)
    rows = []
    for c in complexes:
        kb = c.get("kb") or {}
        pos = (kb.get("lat"), kb.get("lon")) if kb.get("lat") and kb.get("lon") else None
        by = built_year(c)
        tr6 = [t for t in c.get("trades") or [] if t["date"][:7] >= ym_shift(today, RECENT_M - 1)]
        deals = c.get("all_deals_6m", len(tr6))          # 모든 평형 매매 건수(없으면 59·84만)
        turnover = deals / c["households"] * 100 if c.get("households") else None
        for band in ("59", "84"):
            v = band_values(c, band, today)
            if not v:
                continue
            rows.append({"region": c["_region"], "name": c.get("name"), "addr": c.get("addr"),
                         "households": c.get("households"), "built_year": by, "pos": pos, "band": band,
                         "turnover_6m_pct": round(turnover, 2) if turnover is not None else None,
                         "deals_6m": deals, **v})
    # 주변 비교단지 평균과의 차이(같은 평형·연식 ±7년·1.2km, 모자라면 같은 시·군·구)
    for r in rows:
        def peers(scope):
            out = []
            for o in rows:
                if o is r or o["band"] != r["band"]:
                    continue
                if r["built_year"] and o["built_year"] and abs(o["built_year"] - r["built_year"]) > AGE_BAND:
                    continue
                if scope == "near":
                    if not (r["pos"] and o["pos"]) or km(r["pos"], o["pos"]) > NEAR_KM:
                        continue
                elif o["region"] != r["region"]:
                    continue
                out.append(o)
            return out
        for scope in ("near", "region"):
            ps = peers(scope)
            if len(ps) >= MIN_PEERS:
                break
        r["peer_scope"], r["peer_n"] = scope, len(ps)
        for k in ("yoy_pct", "recovery_pct"):
            vals = [p[k] for p in ps if p[k] is not None]
            r[f"{k}_peer_avg"] = round(statistics.mean(vals), 1) if len(vals) >= MIN_PEERS else None
            r[f"{k}_gap"] = round(r[f"{k}_peer_avg"] - r[k], 1) \
                if r[k] is not None and r[f"{k}_peer_avg"] is not None else None
    # 덜 오름(합친 값): 두 차이가 다 있으면 평균, 하나면 그 값. 양수 = 주변보다 덜 오름
    for r in rows:
        gaps = [g for g in (r["yoy_pct_gap"], r["recovery_pct_gap"]) if g is not None]
        r["underrise"] = round(statistics.mean(gaps), 1) if gaps else None
    # 회전율은 같은 시·군·구 안 중간값과 비교해 '활발/보통 이하'
    for reg in {r["region"] for r in rows}:
        ts = [r["turnover_6m_pct"] for r in rows if r["region"] == reg and r["turnover_6m_pct"] is not None]
        mid = statistics.median(ts) if ts else None
        for r in rows:
            if r["region"] == reg:
                r["turnover_region_median"] = round(mid, 2) if mid is not None else None
                r["active"] = None if mid is None or r["turnover_6m_pct"] is None else r["turnover_6m_pct"] >= mid
    for r in rows:
        u, a = r["underrise"], r["active"]
        r["quadrant"] = None if u is None or a is None else (
            "덜 올랐고 거래 활발" if u > 0 and a else "덜 올랐고 거래 뜸" if u > 0 else
            "더 올랐고 거래 활발" if a else "더 올랐고 거래 뜸")
        r.pop("pos", None)
    return {"as_of": today.isoformat(), "rows": rows,
            "counts": {"complexes": len(complexes), "rows": len(rows),
                       "with_underrise": sum(r["underrise"] is not None for r in rows)}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("regions_dir")
    ap.add_argument("--out", required=True)
    ap.add_argument("--today")
    a = ap.parse_args()
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    res = score(Path(a.regions_dir), today)
    Path(a.out).write_text(json.dumps(res, ensure_ascii=False, indent=1), "utf-8")
    print(json.dumps(res["counts"], ensure_ascii=False))


if __name__ == "__main__":
    main()
