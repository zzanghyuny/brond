"""맞춤단지 가격 매력 계산 — KB시세만 쓴다(2026.12.2 Paul: 실거래가는 쓰지 않음).

  python3 scripts/finder/score.py <regions 폴더> --out <결과 JSON>

입력은 collect.py가 모은 KB 월별 시세(preSaleChart)다. 단지·평형(59·84)마다:
- 시세 = 가장 최근 달의 KB 매매일반거래가(그 평형에서 세대수가 가장 많은 타입)
- ① 1년 상승률 = 지금 KB시세 ÷ 12개월 전 같은 달 KB시세 − 1
- ② 직전 고점 대비 회복률 = 지금 KB시세 ÷ 2021~2022년 KB시세 최고값
- 덜 오름 = ①·②를 각각 주변 비교단지(같은 평형·연식 ±7년·1.2km, 3곳 미만이면 같은 시·군·구) 평균과 비교해 합친 값.
  양수일수록 주변보다 덜 올랐다. 고점 이후 입주한 단지는 ①만 쓴다.
- 회전율 = 최근 6개월(완료된 달) KB 거래량 합(모든 타입) ÷ 세대수. 같은 시·군·구 중간값 이상이면 '거래 활발'.
값이 모자라면 비워 둔다(지어내지 않는다).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import statistics
from pathlib import Path

PEAK_FROM, PEAK_TO = "202101", "202212"
TURN_MONTHS = 6
NEAR_KM, AGE_BAND, MIN_PEERS = 1.2, 7, 3


def ym_add(ym: str, months: int) -> str:
    y, m = int(ym[:4]), int(ym[4:]) + months
    while m <= 0:
        y, m = y - 1, m + 12
    while m > 12:
        y, m = y + 1, m - 12
    return f"{y}{m:02d}"


def km(a, b) -> float:
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp, dl = p2 - p1, math.radians(b[1] - a[1])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def band_row(c: dict, band: str) -> dict | None:
    ts = [t for t in c["types"] if t.get("band") == band and any(p for _, p, _ in t.get("series") or [])]
    if not ts:
        return None
    t = max(ts, key=lambda t: t.get("hh") or 0)
    s = {ym: p for ym, p, _ in t["series"] if p}
    now_ym = max(s)
    now = s[now_ym]
    prev = s.get(ym_add(now_ym, -12))
    yoy = (now / prev - 1) * 100 if prev else None
    peak_items = [(ym, p) for ym, p in s.items() if PEAK_FROM <= ym <= PEAK_TO]
    peak_ym, peak = max(peak_items, key=lambda x: x[1]) if peak_items else (None, None)
    return {"type_excl": t.get("excl"), "type_hh": t.get("hh"), "kb_man": now, "kb_ym": now_ym,
            "kb_man_1y_ago": prev, "yoy_pct": round(yoy, 1) if yoy is not None else None,
            "peak_ym": peak_ym, "peak_man": peak,
            "recovery_pct": round(now / peak * 100, 1) if peak else None}


def score(regions_dir: Path, today: dt.date) -> dict:
    last_done = ym_add(f"{today.year}{today.month:02d}", -1)          # 이번 달은 아직 집계 중
    first = ym_add(last_done, -(TURN_MONTHS - 1))
    rows, n_complex = [], 0
    for f in sorted(regions_dir.glob("*.json")):
        d = json.loads(f.read_text("utf-8"))
        if d.get("source") != "KB부동산":
            continue
        for c in d.get("complexes", []):
            n_complex += 1
            deals = sum(q for t in c["types"] for ym, _, q in t.get("series") or [] if first <= ym <= last_done)
            turnover = deals / c["households"] * 100 if c.get("households") else None
            by = str(c.get("built") or "")[:4]
            for band in ("59", "84"):
                v = band_row(c, band)
                if v:
                    rows.append({"region": d["region"], "kb_no": c["kb_no"], "name": c["name"], "addr": c.get("addr"),
                                 "households": c["households"], "built_year": int(by) if by.isdigit() else None,
                                 "pos": (c["lat"], c["lon"]) if c.get("lat") and c.get("lon") else None,
                                 "band": band, "deals_6m": deals,
                                 "turnover_6m_pct": round(turnover, 2) if turnover is not None else None, **v})
    for r in rows:
        ps, scope = [], "near"
        for scope in ("near", "region"):
            ps = [o for o in rows if o is not r and o["band"] == r["band"]
                  and not (r["built_year"] and o["built_year"] and abs(o["built_year"] - r["built_year"]) > AGE_BAND)
                  and (o["region"] == r["region"] if scope == "region"
                       else bool(r["pos"] and o["pos"] and km(r["pos"], o["pos"]) <= NEAR_KM))]
            if len(ps) >= MIN_PEERS:
                break
        r["peer_scope"], r["peer_n"] = scope, len(ps)
        for k in ("yoy_pct", "recovery_pct"):
            vals = [p[k] for p in ps if p[k] is not None]
            avg = round(statistics.mean(vals), 1) if len(vals) >= MIN_PEERS else None
            r[f"{k}_peer_avg"] = avg
            r[f"{k}_gap"] = round(avg - r[k], 1) if avg is not None and r[k] is not None else None
        gaps = [g for g in (r["yoy_pct_gap"], r["recovery_pct_gap"]) if g is not None]
        r["underrise"] = round(statistics.mean(gaps), 1) if gaps else None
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
    return {"as_of": today.isoformat(), "source": "KB부동산 KB시세(월별)", "turnover_months": [first, last_done],
            "rows": rows, "counts": {"complexes": n_complex, "rows": len(rows),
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
