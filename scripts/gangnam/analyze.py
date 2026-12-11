#!/usr/bin/env python3
"""강남 하락 리포트 — 고점 대비 하락률 계산 + '진짜 하락' 판정.

입력: kb.json(+kb_extra.json) — kb_collect.py 결과
출력: rank.json — 단지·타입별 지표, TOP 목록, 요약 통계

정의 (글에 그대로 밝힌다)
- 기간: 2025년 1월 ~ 최신 KB 기준월
- KB 고점 = 기간 중 KB 매매 일반거래가(월) 최고값, 현재 = 최신 기준월 값, KB 하락률 = 현재 ÷ 고점 − 1
- 실거래 고점 = 기간 중 직거래를 뺀 실거래 최고가, 최근 실거래 = 최근 3개월(직거래 제외) 중앙값
- 판정
  · '진짜 하락': KB 하락률 −3% 이하 AND 최근 실거래 2건 이상 AND 최근 실거래 중앙값이 실거래 고점보다 5% 이상 낮음
  · 'KB만 하락(거래 적음)': KB 하락률 −3% 이하이지만 최근 실거래가 0~1건
  · '시세는 그대로': KB 하락률 −3% 초과(보합·상승) — 뉴스 속 낮은 거래가 있어도 대표 가격은 아직 안 빠진 단지
- 순위 대상: 단지 총세대수 300세대 이상, 타입 세대수 50세대 이상. 단지마다 세대수가 가장 많은 '대표 타입' 하나로 순위를 매긴다
"""
import json, statistics, sys
from pathlib import Path

W = Path(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/gangnam")
FROM = "202501"


def gu_of(info):
    a = (info.get("지번주소") or "") + " " + (info.get("도로기본주소") or "")
    for g in ("강남구", "서초구", "송파구"):
        if g in a: return g
    return None


def py(excl):  # 전용 → 대표 평형 표기용
    return round(excl)


def main():
    kb = json.load(open(W / "kb.json", encoding="utf-8"))
    if (W / "kb_extra.json").exists(): kb.update(json.load(open(W / "kb_extra.json", encoding="utf-8")))
    rows = []
    latest = max((r["기준년월"] for v in kb.values() for t in v["types"] for r in t["chart"] if r.get("매매일반거래가")), default=None)
    rec_months = sorted({r["기준년월"] for v in kb.values() for t in v["types"] for r in t["chart"]})
    rec3 = [m for m in rec_months if m <= latest][-3:]
    for no, v in kb.items():
        info = v["info"]; gu = gu_of(info)
        if not gu: continue
        try: hh_total = int(float(info.get("총세대수") or 0))
        except ValueError: hh_total = 0
        for t in v["types"]:
            ch = [r for r in t["chart"] if r["기준년월"] >= FROM]
            kbv = [(r["기준년월"], r["매매일반거래가"]) for r in ch if r.get("매매일반거래가")]
            if len(kbv) < 6: continue
            peak_ym, peak = max(kbv, key=lambda x: (x[1], x[0]))
            cur_ym, cur = kbv[-1]
            if cur_ym != latest: continue
            deals = []  # (월, 금액) 직거래 제외
            for r in ch:
                lst = list(r.get("매매실거래금액리스트") or []); direct = list(r.get("직거래금액리스트") or [])
                for x in direct:
                    if x in lst: lst.remove(x)
                deals += [(r["기준년월"], x) for x in lst]
            dpeak = max(deals, key=lambda x: x[1]) if deals else None
            recent = [x for m, x in deals if m in rec3]
            rmed = statistics.median(recent) if recent else None
            kb_chg = cur / peak - 1
            deal_chg = (rmed / dpeak[1] - 1) if (dpeak and rmed) else None
            if kb_chg <= -0.03 and len(recent) >= 2 and deal_chg is not None and deal_chg <= -0.05: verdict = "진짜 하락"
            elif kb_chg <= -0.03 and len(recent) < 2: verdict = "KB만 하락(거래 적음)"
            elif kb_chg <= -0.03: verdict = "KB 하락·실거래 버팀"
            else: verdict = "시세는 그대로"
            jeonse = next((r.get("전세가율") for r in reversed(ch) if r.get("전세가율")), None)
            rows.append(dict(kb_no=no, name=info.get("단지명"), gu=gu, built=str(info.get("준공년월") or "")[:4], hh_total=hh_total,
                             excl=t["excl"], hh=t["hh"], peak_ym=peak_ym, peak=peak, cur_ym=cur_ym, cur=cur, kb_chg=round(kb_chg * 100, 1),
                             kb_drop_man=peak - cur, deal_peak=dpeak[1] if dpeak else None, deal_peak_ym=dpeak[0] if dpeak else None,
                             recent_n=len(recent), recent_med=rmed, recent_min=min(recent) if recent else None, deal_chg=round(deal_chg * 100, 1) if deal_chg is not None else None,
                             verdict=verdict, jeonse_ratio=jeonse, lat=float(info.get("wgs84위도") or 0), lon=float(info.get("wgs84경도") or 0)))
    elig = [r for r in rows if r["hh_total"] >= 300 and r["hh"] >= 50]
    # 단지당 대표 타입 1개 = 세대수가 가장 많은 타입(골라 쓰지 않도록 하락률이 아니라 세대수로 정한다)
    best = {}
    for r in elig:
        if r["kb_no"] not in best or (r["hh"], -r["excl"]) > (best[r["kb_no"]]["hh"], -best[r["kb_no"]]["excl"]): best[r["kb_no"]] = r
    top = sorted(best.values(), key=lambda r: r["kb_chg"])[:20]
    n = len(best); down = [r for r in best.values() if r["kb_chg"] <= -3]
    summ = dict(latest=latest, recent_months=rec3, complexes=n, types=len(elig),
                down3=len(down), down5=sum(r["kb_chg"] <= -5 for r in best.values()), down10=sum(r["kb_chg"] <= -10 for r in best.values()),
                by_gu={g: dict(n=sum(r["gu"] == g for r in best.values()), down3=sum(r["gu"] == g and r["kb_chg"] <= -3 for r in best.values()),
                               median_chg=statistics.median([r["kb_chg"] for r in best.values() if r["gu"] == g] or [0])) for g in ("강남구", "서초구", "송파구")},
                verdicts={v: sum(r["verdict"] == v for r in best.values()) for v in ("진짜 하락", "KB 하락·실거래 버팀", "KB만 하락(거래 적음)", "시세는 그대로")})
    out = dict(summary=summ, top20=top, all=sorted(best.values(), key=lambda r: r["kb_chg"]), types=rows)
    (W / "rank.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), "utf-8")
    print(json.dumps(summ, ensure_ascii=False, indent=1))
    for i, r in enumerate(top, 1):
        print(i, r["gu"], r["name"], r["excl"], r["peak_ym"], r["peak"], "→", r["cur"], r["kb_chg"], "%", "| 실거래", r["deal_peak"], r["recent_n"], r["recent_med"], r["deal_chg"], r["verdict"])


if __name__ == "__main__":
    main()
