#!/usr/bin/env python3
"""공매 주간 글의 숫자가 수집 JSON과 같은지 대조한다. 하나라도 빠지면 종료 코드 1.

python3 scripts/gongmae/check.py posts/<slug>.html scripts/gongmae/data/2026-w50.json
(네이버 원고도 같은 방법으로: check.py <원고.html> <json> --top 10)
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path


def text_of(path: Path) -> str:
    t = path.read_text("utf-8")
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\s+", " ", t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("post")
    ap.add_argument("data")
    ap.add_argument("--top", type=int, default=10, help="표에 실은 순위 수")
    a = ap.parse_args()
    body = text_of(Path(a.post))
    d = json.loads(Path(a.data).read_text("utf-8"))
    missing = []
    for i, r in enumerate(d["top"][: a.top], 1):
        need = [r["lowest_txt"], r["apsl_txt"], f"{r['lowest_to_apsl_pct']}%"]
        if r.get("market"):
            need += [r["market"]["median_txt"], f"{r['market']['lowest_to_market_pct']}%"]
        for s in need:
            if s and s not in body:
                missing.append(f"{i}위 {r['name'][:30]}: '{s}' 없음")
    lw = d.get("last_week") or {}
    if lw.get("available") and lw.get("median_win_to_apsl_pct") is not None:
        s = f"{lw['median_win_to_apsl_pct']}%"
        if s not in body:
            missing.append(f"지난주 낙찰가율 '{s}' 없음")
    if missing:
        print("숫자 대조 실패:\n- " + "\n- ".join(missing))
        sys.exit(1)
    print(f"숫자 대조 통과: TOP {min(a.top, len(d['top']))}건")


if __name__ == "__main__":
    main()
