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
    """송파·하남 남쪽(위례) 범위의 OSM 역 원본 이름·태그를 확인."""
    q = ('[out:json][timeout:90];('
         'nwr["railway"~"^(station|halt)$"](37.465,127.10,37.50,127.16);'
         'nwr["public_transport"~"station|stop_position"](37.465,127.10,37.50,127.16);'
         'nwr["name"~"남위례|암사역사공원|장자호수공원"];'
         ');out center tags;')
    req = urllib.request.Request("https://overpass-api.de/api/interpreter",
                                 data=urllib.parse.urlencode({"data": q}).encode(),
                                 headers={"User-Agent": "brandongsan-finder/1.0 (https://www.brandongsan.com)"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            raw = r.read()
    except Exception as e:  # noqa: BLE001
        print("overpass: 실패", e)
        return
    (out / "src-overpass.json").write_bytes(raw[:200000])
    els = json.loads(raw.decode()).get("elements") or []
    print("overpass:", len(els), "개")
    for el in els[:60]:
        t = el.get("tags") or {}
        keep = {k: t[k] for k in ("name", "railway", "public_transport", "station", "subway", "light_rail", "tram",
                                  "bus", "line", "network", "construction") if k in t}
        print("  ", el.get("type"), keep)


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
