"""맞춤단지 가격 매력 계산 — KB시세만 쓴다(2026.12.2 Paul: 실거래가는 쓰지 않음).

  python3 scripts/finder/score.py <regions 폴더> --out <결과 JSON>

입력은 collect.py가 모은 KB 월별 시세(preSaleChart)다. 단지·평형(59·84)마다:
- 시세 = 가장 최근 달의 KB 매매일반거래가(그 평형에서 세대수가 가장 많은 타입)
- ① 1년 상승률 = 지금 KB시세 ÷ 12개월 전 같은 달 KB시세 − 1
- ② 직전 고점 대비 회복률 = 지금 KB시세 ÷ 2021~2022년 KB시세 최고값
- 덜 오름 = ①·②를 각각 주변 비교단지(같은 평형·연식 ±7년·1.2km, 3곳 미만이면 같은 시·군·구) 평균과 비교해 합친 값.
  양수일수록 주변보다 덜 올랐다. 고점 이후 입주한 단지는 ①만 쓴다.
- 회전율 = 최근 6개월(신고가 거의 끝난 두 달 전까지) KB 거래량 합(모든 타입) ÷ 세대수. 같은 시·군·구 중간값 이상이면 '거래 활발'.
값이 모자라면 비워 둔다(지어내지 않는다).

KB 시세가 없거나 이력이 짧은 단지(2026.12.3 Paul 승인):
- KB 시세 없음(입주 초기 신축·공공분양·임대 등) → 순위에서 빼고 `no_kb_price`에 이름·입주·세대수·사유만 남긴다
  (예산 안인지 확인할 수 없으므로). 다음 주 갱신 때 시세가 생기면 자동으로 순위에 들어온다.
- ①·② 중 하나만 있음 → 있는 값으로 계산하고 price_flag = "고점 이후 입주"(2021년 이후 준공, ①만)·
  "2021~22 시세 기록 없음"(그 전 준공인데 그때 KB시세가 없음, ①만)·"1년 전 시세 없음"(②만).
- ①·② 둘 다 없음(시세 이력 1년 미만) → 순위에는 넣고 덜 오름은 비운다. price_flag = "판단 이력 부족",
  맞춤 점수는 가격 매력을 빼고 나머지 항목으로 비교한다.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import statistics
from pathlib import Path

PEAK_FROM, PEAK_TO = "202101", "202212"
SERIES_FROM_WEB = "202001"          # 리포트의 5년 시세 그래프용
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


# ---------------------------------------------------------------- 주변 시설 값(직선거리, 1차 시범 — 무료 방식)

def _in_ring(lat: float, lon: float, ring: list) -> bool:
    inside, j = False, len(ring) - 1
    for i in range(len(ring)):
        yi, xi = ring[i][0], ring[i][1]
        yj, xj = ring[j][0], ring[j][1]
        if (xi > lon) != (xj > lon) and lat < (yj - yi) * (lon - xi) / ((xj - xi) or 1e-12) + yi:
            inside = not inside
        j = i
    return inside


def in_zone(lat: float, lon: float, poly: str | None) -> bool:
    """KB 학구 폴리곤(MultiPolygon, 좌표는 [위도, 경도])."""
    if not poly:
        return False
    try:
        g = json.loads(poly)
    except ValueError:
        return False
    for p in g.get("coordinates") or []:
        if p and _in_ring(lat, lon, p[0]) and not any(_in_ring(lat, lon, h) for h in p[1:]):
            return True
    return False


def features(c: dict, am: dict) -> dict:
    if not (c.get("lat") and c.get("lon")) or not am:
        return {}
    here = (c["lat"], c["lon"])
    m = lambda o: round(km(here, (o["lat"], o["lon"])) * 1000)  # noqa: E731
    f: dict = {"distance": "직선거리(1차 시범)"}
    st = sorted(am.get("stations") or [], key=m)
    if st:
        f["station"] = {"name": st[0]["name"], "line": st[0]["line"], "m": m(st[0]), "src": st[0].get("src", "KB"),
                        "ll": [round(st[0]["lat"], 5), round(st[0]["lon"], 5)]}
        f["lines_1km"] = sorted({s["line"] for s in st if m(s) <= 1000})
    el = am.get("elem") or []
    zone = [e for e in el if in_zone(c["lat"], c["lon"], e.get("polygon"))]
    pick = min(zone, key=m) if zone else (min(el, key=m) if el else None)
    if pick:
        f["elem"] = {"name": pick["name"], "m": m(pick), "by_zone": bool(zone),
                     "class_size": pick.get("class_size"), "students": pick.get("students"),
                     "ll": [round(pick["lat"], 5), round(pick["lon"], 5)]}
    mid = sorted(am.get("mid") or [], key=m)
    if mid:
        f["mid"] = {"name": mid[0]["name"], "m": m(mid[0]), "class_size": mid[0].get("class_size"),
                    "ll": [round(mid[0]["lat"], 5), round(mid[0]["lon"], 5)]}
    f["academies_1km"] = sum(a["n"] for a in am.get("academies") or [] if m(a) <= 1000)
    hg = sorted(am.get("hospitals_general") or [], key=m)
    if hg:
        f["hospital_general"] = {"name": hg[0]["name"], "m": m(hg[0]), "ll": [round(hg[0]["lat"], 5), round(hg[0]["lon"], 5)]}
    return f


# ---------------------------------------------------------------- 항목별 0~100 점수(직선거리, 1차 시범)
# 꺾은선 기준점: (값, 점수). 직선거리는 실제 걷는 길보다 짧으므로(보통 1.2~1.4배) 기준을 넉넉히 잡지 않는다.
RAMP = {
    "station_m":  [(300, 100), (500, 85), (800, 60), (1200, 30), (1800, 0)],
    "lines_1km":  [(0, 0), (1, 50), (2, 80), (3, 100)],
    "elem_m":     [(300, 100), (500, 85), (800, 60), (1200, 30), (1600, 0)],
    "class_size": [(24, 100), (27, 70), (30, 40), (33, 0)],        # 학급당 학생수 — 과밀일수록 낮다
    "mid_m":      [(500, 100), (1000, 60), (1500, 20), (2000, 0)],
    "academies":  [(0, 0), (20, 30), (80, 60), (200, 85), (400, 100)],
    "hosp_m":     [(1000, 100), (2000, 70), (3000, 40), (5000, 0)],
    "underrise":  [(-10, 0), (0, 50), (10, 100)],                  # 주변보다 덜 오른 %p
    "turn_ratio": [(0.5, 0), (1.0, 50), (2.0, 100)],               # 같은 시·군·구 중간값 대비 회전율
}


def ramp(x, pts):
    if x is None:
        return None
    if x <= pts[0][0]:
        return float(pts[0][1])
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return round(y0 + (y1 - y0) * (x - x0) / (x1 - x0), 1)
    return float(pts[-1][1])


def subscores(r: dict) -> dict:
    """브라우저가 아이 단계·우선순위에 따라 묶어 쓰는 세부 점수(0~100). 값이 없으면 None — 지어내지 않는다."""
    f = r.get("features") or {}
    g = lambda k, *ks: (f.get(k) or {}).get(ks[0]) if ks else f.get(k)  # noqa: E731
    med = r.get("turnover_region_median")
    tr = (r["turnover_6m_pct"] / med) if med and r.get("turnover_6m_pct") is not None else None
    return {
        "station": ramp(g("station", "m"), RAMP["station_m"]),
        "lines": ramp(len(f["lines_1km"]) if "lines_1km" in f else None, RAMP["lines_1km"]),
        "elem": ramp(g("elem", "m"), RAMP["elem_m"]),
        "class": ramp(g("elem", "class_size"), RAMP["class_size"]),
        "mid": ramp(g("mid", "m"), RAMP["mid_m"]),
        "acad": ramp(f.get("academies_1km"), RAMP["academies"]),
        "hosp": ramp(g("hospital_general", "m"), RAMP["hosp_m"]),
        "under": ramp(r.get("underrise"), RAMP["underrise"]),
        "turn": ramp(tr, RAMP["turn_ratio"]),
    }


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
    sers = sorted((ym, p) for ym, p in s.items() if ym >= SERIES_FROM_WEB)
    return {"_series": sers,
            "type_excl": t.get("excl"), "type_hh": t.get("hh"), "kb_man": now, "kb_ym": now_ym,
            "kb_man_1y_ago": prev, "yoy_pct": round(yoy, 1) if yoy is not None else None,
            "peak_ym": peak_ym, "peak_man": peak,
            "recovery_pct": round(now / peak * 100, 1) if peak else None}


def score(regions_dir: Path, today: dt.date) -> dict:
    # 실거래 신고 기한이 계약 후 30일이라 지난달 거래량도 아직 덜 찼다 → 두 달 전까지만 센다
    last_done = ym_add(f"{today.year}{today.month:02d}", -2)
    first = ym_add(last_done, -(TURN_MONTHS - 1))
    rows, n_complex, no_price = [], 0, []
    for f in sorted(regions_dir.glob("*.json")):
        d = json.loads(f.read_text("utf-8"))
        if d.get("source") != "KB부동산":
            continue
        for g in d.get("dropped_list") or []:
            if g.get("why") != "KB 시세 없음":
                continue
            yr = str(g.get("built") or "")[:4]
            new = yr.isdigit() and int(yr) >= today.year - 2
            no_price.append({"region": d["region"], "kb_no": g.get("kb_no"), "name": g.get("name"),
                             "households": g.get("hh"), "built": g.get("built"),
                             "reason": "입주 초기 신축 — KB시세 산정 전" if new else "KB시세 미제공(공공분양·임대 등)"})
        am = d.get("amenities") or {}
        for c in d.get("complexes", []):
            n_complex += 1
            feat = features(c, am)
            deals = sum(q for t in c["types"] for ym, _, q in t.get("series") or [] if first <= ym <= last_done)
            turnover = deals / c["households"] * 100 if c.get("households") else None
            by = str(c.get("built") or "")[:4]
            for band in ("59", "84"):
                v = band_row(c, band)
                if v:
                    rows.append({"region": d["region"], "kb_no": c["kb_no"], "name": c["name"], "addr": c.get("addr"),
                                 "dong": c.get("dong"),
                                 "households": c["households"], "built_year": int(by) if by.isdigit() else None,
                                 "pos": (c["lat"], c["lon"]) if c.get("lat") and c.get("lon") else None,
                                 "band": band, "deals_6m": deals,
                                 "turnover_6m_pct": round(turnover, 2) if turnover is not None else None,
                                 "features": feat, **v})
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
        has_yoy, has_rec = r["yoy_pct"] is not None, r["recovery_pct"] is not None
        after_peak = bool(r["built_year"] and r["built_year"] >= 2021)
        r["price_flag"] = (None if has_yoy and has_rec
                           else ("고점 이후 입주" if after_peak else "2021~22 시세 기록 없음") if has_yoy
                           else "1년 전 시세 없음" if has_rec else "판단 이력 부족")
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
        r["pos"] = [round(r["pos"][0], 5), round(r["pos"][1], 5)] if r.get("pos") else None
        r["sub"] = subscores(r)
    return {"as_of": today.isoformat(), "source": "KB부동산 KB시세(월별)", "turnover_months": [first, last_done],
            "ramps": RAMP,
            "rows": rows, "no_kb_price": no_price,
            "counts": {"complexes": n_complex, "rows": len(rows), "no_kb_price": len(no_price),
                       "price_flags": {k: sum(r["price_flag"] == k for r in rows)
                                       for k in ("고점 이후 입주", "2021~22 시세 기록 없음", "1년 전 시세 없음", "판단 이력 부족")},
                                     "with_underrise": sum(r["underrise"] is not None for r in rows)}}


WEB_KEYS = ("region", "kb_no", "name", "addr", "dong", "households", "built_year", "band", "type_excl", "kb_man", "kb_ym",
            "yoy_pct", "yoy_pct_peer_avg", "recovery_pct", "recovery_pct_peer_avg", "peak_ym", "underrise", "turnover_6m_pct", "turnover_region_median", "active",
            "quadrant", "price_flag", "peer_scope", "peer_n", "features", "sub", "pos")


def series_web(res: dict) -> dict:
    """리포트 시세 그래프용 — {kb_no-평형: [시작 연월, [월별 KB시세(만원) …]]}. 빈 달은 null."""
    out = {}
    for r in res["rows"]:
        ser = r.get("_series") or []
        if not ser:
            continue
        start, end = ser[0][0], ser[-1][0]
        d = dict(ser)
        vals, ym = [], start
        while ym <= end:
            vals.append(d.get(ym))
            ym = ym_add(ym, 1)
        out[f'{r["kb_no"]}-{r["band"]}'] = [start, vals]
    return out


def web(res: dict) -> dict:
    """/finder 페이지가 읽는 작은 파일(브라우저에서 점수만 합친다)."""
    return {"as_of": res["as_of"], "source": res["source"], "turnover_months": res["turnover_months"],
            "kb_ym": max((r["kb_ym"] for r in res["rows"]), default=None),
            "rows": [{k: r.get(k) for k in WEB_KEYS} for r in res["rows"]],
            "no_kb_price": res["no_kb_price"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("regions_dir")
    ap.add_argument("--out", required=True)
    ap.add_argument("--web", help="웹 페이지용 작은 JSON 경로(예: finder/data.json)")
    ap.add_argument("--today")
    a = ap.parse_args()
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    res = score(Path(a.regions_dir), today)
    if a.web:
        Path(a.web).parent.mkdir(parents=True, exist_ok=True)
        Path(a.web).write_text(json.dumps(web(res), ensure_ascii=False, separators=(",", ":")), "utf-8")
        Path(a.web).with_name("series.json").write_text(json.dumps(series_web(res), separators=(",", ":")), "utf-8")
    for r in res["rows"]:
        r.pop("_series", None)
    Path(a.out).write_text(json.dumps(res, ensure_ascii=False, indent=1), "utf-8")
    print(json.dumps(res["counts"], ensure_ascii=False))


if __name__ == "__main__":
    main()
