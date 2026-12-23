#!/usr/bin/env python3
"""브동산 단지 실거래 일일 수집 (국토부 아파트 매매 실거래가).
대상 단지는 TARGETS에 추가한다. 결과는 --out 폴더(데이터 브랜치 trades-data)에 단지별 JSON으로 누적한다.
- 해제(cdealType='O') 거래도 남기고 canceled 플래그만 표시한다. 신규 신고분은 first_seen(수집일)을 찍는다.
- 인증키는 환경변수 DATA_GO_KR_KEY. 키는 출력·저장하지 않는다.
"""
import argparse, datetime as dt, json, os, sys, time
import urllib.parse, urllib.request, urllib.error
import xml.etree.ElementTree as ET
from pathlib import Path

URL = "https://apis.data.go.kr/1613000/RTMSDataSvcAptTrade/getRTMSDataSvcAptTrade"
KST = dt.timezone(dt.timedelta(hours=9))
TARGETS = {
    "olpapo": {"label": "올림픽파크포레온", "lawd": "11740", "umd": "둔촌동", "match": "올림픽파크포레온", "from": "202411"},
    "ydp-dignity": {"label": "영등포자이 디그니티", "lawd": "11560", "umd": "양평동1가", "match": "영등포자이", "from": "202603"},
}


def months(start: str, end: dt.date):
    y, m = int(start[:4]), int(start[4:])
    while (y, m) <= (end.year, end.month):
        yield f"{y}{m:02d}"
        m += 1
        if m > 12:
            y, m = y + 1, 1


def call(key, lawd, ymd, page):
    q = urllib.parse.urlencode({"serviceKey": key, "LAWD_CD": lawd, "DEAL_YMD": ymd, "pageNo": page, "numOfRows": 1000})
    last = None
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(URL + "?" + q, headers={"User-Agent": "brond-trades/1.0"}), timeout=40) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code} {e.read()[:200]!r}"
            time.sleep(3 * (i + 1))
        except Exception as e:  # noqa: BLE001
            last = f"{type(e).__name__} {getattr(e, 'reason', e)}"
            time.sleep(3 * (i + 1))
    raise RuntimeError(f"API 호출 실패 {lawd} {ymd}: {last}")


def fetch_month(key, lawd, ymd):
    out, page = [], 1
    while True:
        raw = call(key, lawd, ymd, page)
        root = ET.fromstring(raw)
        code = (root.findtext(".//resultCode") or "").strip()
        if code not in ("00", "000"):
            raise RuntimeError(f"API 응답 오류 {ymd}: {code} {root.findtext('.//resultMsg')}")
        items = root.findall(".//item")
        for it in items:
            out.append({c.tag: (c.text or "").strip() for c in it})
        total = int(root.findtext(".//totalCount") or 0)
        if page * 1000 >= total or not items:
            return out
        page += 1


def norm(r):
    amt = int(r["dealAmount"].replace(",", ""))
    return {
        "date": f"{r['dealYear']}-{int(r['dealMonth']):02d}-{int(r['dealDay']):02d}",
        "amount": amt, "area": float(r["excluUseAr"]), "floor": r.get("floor", ""), "dong": r.get("aptDong", ""),
        "gbn": r.get("dealingGbn", ""), "canceled": r.get("cdealType", "") == "O", "cancel_day": r.get("cdealDay", ""),
        "reg_date": r.get("rgstDate", ""), "apt": r.get("aptNm", ""), "umd": r.get("umdNm", ""), "jibun": r.get("jibun", ""),
    }


def key_of(t):
    return f"{t['date']}|{t['area']}|{t['floor']}|{t['dong']}|{t['amount']}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--refresh", type=int, default=3, help="캐시가 있어도 다시 받는 최근 개월 수")
    a = ap.parse_args()
    key = os.environ.get("DATA_GO_KR_KEY", "").strip()
    if not key:
        sys.exit("DATA_GO_KR_KEY 없음")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    today = dt.datetime.now(KST).date()
    for slug, t in TARGETS.items():
        p = out / f"{slug}.json"
        old = json.loads(p.read_text("utf-8")) if p.exists() else {"trades": {}}
        trades = old["trades"]
        ms = list(months(t["from"], today))
        todo = ms if not trades else ms[-a.refresh:]
        new = 0
        for ymd in todo:
            rows = [norm(r) for r in fetch_month(key, t["lawd"], ymd)
                    if t["match"] in r.get("aptNm", "") and t["umd"] in r.get("umdNm", "")]
            for r in rows:
                k = key_of(r)
                if k not in trades:
                    r["first_seen"] = today.isoformat()
                    trades[k] = r
                    new += 1
                else:
                    trades[k].update({x: r[x] for x in ("canceled", "cancel_day", "reg_date")})
            print(f"{slug} {ymd}: {len(rows)}건", flush=True)
        res = {"label": t["label"], "updated": dt.datetime.now(KST).isoformat(timespec="minutes"),
               "source": "국토교통부 아파트 매매 실거래가 공개자료(공공데이터포털)", "new_today": new,
               "trades": dict(sorted(trades.items(), key=lambda kv: kv[1]["date"]))}
        p.write_text(json.dumps(res, ensure_ascii=False, indent=1), "utf-8")
        print(f"{slug}: 총 {len(trades)}건, 신규 {new}건")


if __name__ == "__main__":
    main()
