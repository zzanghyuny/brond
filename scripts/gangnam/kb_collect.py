#!/usr/bin/env python3
"""강남 하락 리포트 — 강남3구 단지·타입별 KB 월별 시세 + 실거래 금액 목록 수집 (KB부동산 차트 API).

단지 목록은 맞춤단지 데이터(finder/data.json)의 강남·서초·송파 단지를 쓰고, 타입은 KB 타입 목록 전체
(세대수 MIN_HH 이상)를 본다. 결과: <out>/kb.json  {kb_no: {info, types:[{seq, excl, hh, chart}]}}
사용: python3 scripts/gangnam/kb_collect.py --out /home/claude/gangnam
"""
import argparse, json, time, urllib.parse, urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parents[2]
GU = ("서울특별시 강남구", "서울특별시 서초구", "서울특별시 송파구")
MIN_HH = 30
# 맞춤단지 목록에 없는 재건축 대장 단지(압구정 현대·한양, 은마, 잠실주공5 등)
EXTRA = "186,92,36573,36367,103,106,96,94,98,97,99,2000,345179,36403,1940,1999,2001,1520,192".split(",")


def get(path, **q):
    u = "https://api.kbland.kr/" + path + "?" + urllib.parse.urlencode(q)
    for k in range(5):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Origin": "https://kbland.kr",
                                                                          "Referer": "https://kbland.kr/"}), timeout=30)
            d = json.loads(r.read().decode())
            return (d.get("dataBody") or {}).get("data")
        except Exception:
            time.sleep(2 * (k + 1))
    return None


def one(no):
    info = get("land-complex/complex/main", 단지기본일련번호=no) or {}
    info = {k: info.get(k) for k in ("단지명", "준공년월", "총세대수", "시공사명", "도로기본주소", "지번주소", "wgs84위도", "wgs84경도", "최고층수")}
    types = []
    for t in get("land-complex/complex/typInfo", 단지기본일련번호=no) or []:
        try: hh = int(float(t.get("세대수") or 0)); excl = float(t.get("전용면적") or 0)
        except ValueError: continue
        if hh < MIN_HH or excl < 30: continue
        ch = get("land-price/price/complex/preSaleChart", 거래구분=0, 단지기본일련번호=no, 조회구분=0, 면적일련번호=t["면적일련번호"], 조회기간=1) or {}
        rows = [{k: r.get(k) for k in ("기준년월", "매매일반거래가", "전세일반거래가", "전세가율", "매매실거래거래량", "매매실거래평균가",
                                        "매매실거래금액리스트", "직거래금액리스트")} for r in (ch.get("시세") or []) if str(r.get("기준년월", "")) >= "202301"]
        types.append({"seq": t["면적일련번호"], "excl": excl, "supply": t.get("공급면적"), "hh": hh, "type": t.get("주택형타입내용"),
                      "hist_max": ch.get("역대최고가"), "chart": rows})
        time.sleep(0.15)
    return no, {"info": info, "types": types}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--only", default=""); ap.add_argument("--name", default="kb.json"); a = ap.parse_args()
    d = json.load(open(ROOT / "finder/data.json", encoding="utf-8"))
    nos = a.only.split(",") if a.only else sorted({r["kb_no"] for r in d["rows"] if r["region"] in GU} | set(EXTRA))
    print("단지", len(nos), flush=True)
    out = {}
    with ThreadPoolExecutor(4) as ex:
        for i, (no, v) in enumerate(ex.map(one, nos)):
            out[no] = v
            if i % 20 == 0: print(i, v["info"].get("단지명"), len(v["types"]), flush=True)
    p = Path(a.out); p.mkdir(parents=True, exist_ok=True)
    (p / a.name).write_text(json.dumps(out, ensure_ascii=False), "utf-8")
    print("done", len(out))


if __name__ == "__main__":
    main()
