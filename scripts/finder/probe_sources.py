"""맞춤단지 2단계(학교·교통·생활) 무료 자료 경로 점검 — 응답 앞부분만 저장·출력한다. 키는 출력하지 않는다.

  python3 scripts/finder/probe_sources.py --out <폴더>

점검 대상(모두 무료):
- KB부동산 입지 지도(키 없음): 역·초등학교(학구 포함)·학원 표시
- 공공데이터포털(같은 인증키, 활용신청 필요할 수 있음): 도시공원 표준데이터, 심평원 병원정보(종합병원), 대규모점포
"""
from __future__ import annotations

import argparse
import json
import os
import urllib.error
import time
import urllib.parse
import urllib.request
from pathlib import Path

BOX = {"startLat": 37.545, "startLng": 127.13, "endLat": 37.565, "endLng": 127.17}   # 강동구 고덕·명일 일대
HDR = {"User-Agent": "Mozilla/5.0", "Origin": "https://kbland.kr", "Referer": "https://kbland.kr/",
       "Content-Type": "application/json"}


def call(url: str, body: dict | None = None) -> tuple[int, bytes]:
    try:
        data = json.dumps(body).encode() if body is not None else None
        with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=HDR), timeout=40) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception as e:  # noqa: BLE001
        return -1, str(e).encode()


def show(out: Path, name: str, code: int, raw: bytes):
    (out / f"src-{name}.txt").write_bytes(raw[:60000])
    txt = raw[:400].decode("utf-8", "replace").replace("\n", " ")
    print(f"{name}: HTTP {code} · {len(raw)} bytes · {txt}")


def kb(out: Path):
    base = "https://api.kbland.kr/land-complex/honeyLocation/"
    tests = {
        "kb-subway": ("subwayMarkerList", {"zoomLevel": 16, **BOX}),
        "kb-school-elem": ("schoolMarkerList", {"zoomLevel": 16, "schoolCode": "03", **BOX}),
        "kb-school-mid": ("schoolMarkerList", {"zoomLevel": 16, "schoolCode": "04", **BOX}),
        "kb-academy": ("academyMarkerList", {"zoomLevel": 16, "academyCode": "01", **BOX}),
        "kb-hospital": ("hospitalMarkerList", {"zoomLevel": 16, **BOX}),
    }
    for name, (path, params) in tests.items():
        code, raw = call(base + path + "?" + urllib.parse.urlencode(params))
        if code != 200 or b"31500" in raw or b"validation" in raw:
            code2, raw2 = call(base + path, params)            # GET이 안 되면 POST
            if code2 == 200:
                code, raw, name = code2, raw2, name + "-post"
        show(out, name, code, raw)


def molit(out: Path):
    key = os.environ.get("DATA_GO_KR_KEY", "").strip()
    if not key:
        print("data.go.kr: DATA_GO_KR_KEY 없음")
        return
    tests = {
        # 전국도시공원정보표준데이터
        "park-std": ("https://api.data.go.kr/openapi/tn_pubr_public_cty_park_info_api",
                     {"pageNo": 1, "numOfRows": 3, "type": "json"}),
        # 건강보험심사평가원 병원정보서비스 — 종별코드 11 종합병원, 01 상급종합(서울 강동구 시군구코드는 심평원 체계라 우선 시도만)
        "hira-hosp-v2": ("https://apis.data.go.kr/B551182/hospInfoServicev2/getHospBasisList",
                         {"pageNo": 1, "numOfRows": 3, "clCd": "11", "sidoCd": "110000", "_type": "json"}),
        # 대규모점포(대형마트) — 행정안전부 인허가 표준
        "mart-std": ("https://api.data.go.kr/openapi/tn_pubr_public_lrgscl_strs_api",
                     {"pageNo": 1, "numOfRows": 3, "type": "json"}),
        # 전국도시철도역사정보표준데이터
        "station-std": ("https://api.data.go.kr/openapi/tn_pubr_public_subway_info_api",
                        {"pageNo": 1, "numOfRows": 3, "type": "json"}),
        # 전국초중등학교위치표준데이터
        "school-std": ("https://api.data.go.kr/openapi/tn_pubr_public_elesch_mskul_lc_api",
                       {"pageNo": 1, "numOfRows": 3, "type": "json"}),
    }
    for name, (url, params) in tests.items():
        code, raw = call(url + "?" + urllib.parse.urlencode({"serviceKey": key, **params}))
        show(out, name, code, raw)


def overpass(out: Path):
    """시범 3곳(+주변) 범위에서 OSM에 그려진 '아직 안 연 역'(공사 중·계획)과 트램 정류장을 모두 본다 — 호재 목록 좌표용."""
    bb = "37.44,127.04,37.62,127.27"
    q = ('[out:json][timeout:120];('
         f'nwr["railway"~"^(construction|proposed)$"]["name"]({bb});'
         f'nwr["construction:railway"]({bb});nwr["proposed:railway"]({bb});'
         f'nwr["railway"="tram_stop"]({bb});nwr["station"="tram"]({bb});'
         f'nwr["construction"~"station|subway|light_rail|tram"]({bb});'
         f'nwr["public_transport"="station"]["name"~"^[0-9]+$"]({bb});'
         f'nwr["railway"~"^(station|halt|stop)$"]["name"~"^[0-9]+$"]({bb});'
         ');out center tags;')
    raw = None
    for k, url in enumerate(["https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter",
                             "https://overpass-api.de/api/interpreter", "https://overpass.private.coffee/api/interpreter"]):
        req = urllib.request.Request(url, data=urllib.parse.urlencode({"data": q}).encode(),
                                     headers={"User-Agent": "brandongsan-finder/1.0 (https://www.brandongsan.com)"})
        try:
            with urllib.request.urlopen(req, timeout=150) as r:
                raw = r.read()
            break
        except Exception as e:  # noqa: BLE001
            print("overpass: 실패", url, e)
            time.sleep(15 * (k + 1))
    if raw is None:
        return
    (out / "src-overpass-future.json").write_bytes(raw[:400000])
    res = json.loads(raw.decode())
    els = res.get("elements") or []
    print("overpass 미개통·트램:", len(els), "개", res.get("remark", ""))
    for el in els[:200]:
        t = el.get("tags") or {}
        if el.get("type") == "way" and not any(k in t for k in ("name",)):
            continue
        lat = el.get("lat") or (el.get("center") or {}).get("lat")
        lon = el.get("lon") or (el.get("center") or {}).get("lon")
        keep = {k: v for k, v in t.items() if k.split(":")[0] in (
            "name", "railway", "public_transport", "station", "construction", "proposed", "line", "network",
            "operator", "opening_date", "start_date", "ref", "tram", "subway", "light_rail")}
        print("  ", el.get("type"), round(lat or 0, 6), round(lon or 0, 6), json.dumps(keep, ensure_ascii=False)[:300])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    overpass(out)
    kb(out)
    molit(out)


if __name__ == "__main__":
    main()
