"""맞춤단지(가족 맞춤 단지 찾기) 수집 — KB부동산만 쓴다(2026.12.2 Paul: 시세는 KB시세로만, 실거래가는 쓰지 않음).

GitHub Actions `finder-collect`(.github/workflows/finder.yml)가 돌리고, 결과 JSON은 `finder-data` 브랜치에 쌓는다
(vercel.json에서 이 브랜치는 배포하지 않는다). 이 단계는 KB 값을 그대로 모으기만 하고, 점수는 score.py가 계산한다.

  python3 scripts/finder/collect.py --probe                 # KB 응답 구조만 저장
  python3 scripts/finder/collect.py                         # 시범 지역(강동·송파·하남)
  python3 scripts/finder/collect.py --regions "서울특별시 강동구"

모으는 것(KB api.kbland.kr):
- 단지 목록: 지도 목록 `land-complex/map/map250mBlwInfoList`(지역 사각 범위를 잘게 나눠 아파트만, 200세대 이상)
- 단지 정보: `land-complex/complex/main`(세대수·준공·좌표·주소) — 주소로 그 시·군·구 단지만 남긴다
- 면적(타입): `land-complex/complex/typInfo`
- 타입별 월별 KB시세·거래량: `land-price/price/complex/preSaleChart`(매매일반거래가, 매매실거래거래량)
후보 기준(기획서): 200세대 이상, 준공 35년 이내, 전용 57~62㎡(59) 또는 82~85㎡(84) 타입 보유.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
KST = dt.timezone(dt.timedelta(hours=9))
API = "https://api.kbland.kr/"

PILOT = ["서울특별시 강동구", "서울특별시 송파구", "경기도 하남시"]
MIN_HH = 200
MAX_AGE_YEARS = 35
BANDS = {"59": (57.0, 62.0), "84": (82.0, 85.0)}
SERIES_FROM = "202001"     # 직전 고점(2021~2022)·1년 전 비교에 필요한 만큼만 저장
TILE = 0.01                # 지도 목록을 부를 사각 칸 크기(도) — 칸이 크면 목록이 잘릴 수 있어 1km 안팎으로


def regions_table() -> dict:
    return {k: v for k, v in json.loads((HERE / "regions.json").read_text("utf-8")).items() if not k.startswith("_")}


# ---------------------------------------------------------------- KB 호출(메모리 캐시, 200건마다 파일 저장)

class KB:
    def __init__(self, cache_path: Path):
        self.path = cache_path
        self.cache: dict = json.loads(cache_path.read_text("utf-8")) if cache_path.exists() else {}
        self.dirty = 0
        self.calls = 0

    def flush(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.cache, ensure_ascii=False), "utf-8")
        os.replace(tmp, self.path)
        self.dirty = 0

    def _req(self, url: str, body: dict | None):
        key = url + ("|" + json.dumps(body, ensure_ascii=False, sort_keys=True) if body else "")
        if key in self.cache:
            return self.cache[key]
        last = None
        for k in range(4):
            try:
                data = json.dumps(body).encode() if body is not None else None
                req = urllib.request.Request(url, data=data, headers={
                    "User-Agent": "Mozilla/5.0", "Content-Type": "application/json",
                    "Origin": "https://kbland.kr", "Referer": "https://kbland.kr/"})
                with urllib.request.urlopen(req, timeout=30) as r:
                    d = json.loads(r.read().decode())
                self.calls += 1
                self.cache[key] = d
                self.dirty += 1
                if self.dirty >= 200:
                    self.flush()
                time.sleep(0.15)
                return d
            except Exception as e:  # noqa: BLE001
                last = e
                time.sleep(2 * (k + 1))
        raise RuntimeError(f"KB 실패 {url} {last}")

    def get(self, path: str, **params):
        return self._req(API + path + "?" + urllib.parse.urlencode(params), None)

    def post(self, path: str, body: dict):
        return self._req(API + path, body)


def data(d: dict):
    body = (d or {}).get("dataBody") or {}
    return body.get("data")


# ---------------------------------------------------------------- 단지 목록(지도)

MAP_BODY = {"selectCode": "1,2,3", "zoomLevel": 16, "물건종류": "01,05,41", "거래유형": "1,2,3", "webCheck": "Y",
            "단지묶음여부": "N", "분양단지구분코드": "C01", "분양진행단계코드": "S01,S11,S12", "일반분양여부": "1,0",
            "전용면적선택여부": False, "세대수시작값": str(MIN_HH)}


def map_list(kb: KB, bbox: list[float], log: list) -> dict[str, dict]:
    """bbox = [남, 북, 서, 동]. 칸마다 지도 목록을 불러 단지번호로 모은다."""
    s, n, w, e = bbox
    out: dict[str, dict] = {}
    lat = s
    while lat < n:
        lng = w
        while lng < e:
            body = dict(MAP_BODY, startLat=round(lat, 6), endLat=round(min(lat + TILE, n), 6),
                        startLng=round(lng, 6), endLng=round(min(lng + TILE, e), 6))
            try:
                d = data(kb.post("land-complex/map/map250mBlwInfoList", body)) or {}
            except RuntimeError as ex:
                log.append({"api": "지도 목록", "tile": [lat, lng], "error": str(ex)[:160]})
                d = {}
            for c in d.get("단지리스트") or []:
                no = str(c.get("단지기본일련번호") or "")
                if no:
                    out.setdefault(no, c)
            lng += TILE
        lat += TILE
    return out


# ---------------------------------------------------------------- 단지 정보·타입·월별 시세

def band_of(area) -> str | None:
    try:
        a = float(area)
    except (TypeError, ValueError):
        return None
    for k, (lo, hi) in BANDS.items():
        if lo <= a <= hi:
            return k
    return None


def num(v):
    try:
        return float(str(v).replace(",", ""))
    except (TypeError, ValueError):
        return None


def complex_info(kb: KB, no: str) -> dict:
    m = data(kb.get("land-complex/complex/main", 단지기본일련번호=no)) or {}
    return {k: m.get(k) for k in ("단지명", "준공년월", "준공년월일", "총세대수", "시공사명", "세대당주차대수비율",
                                  "도로기본주소", "지번주소", "법정동코드", "법정동명", "읍면동명", "동명",
                                  "wgs84위도", "wgs84경도", "최고층수")}


def type_list(kb: KB, no: str) -> list[dict]:
    d = data(kb.get("land-complex/complex/typInfo", 단지기본일련번호=no)) or []
    return [{"seq": x.get("면적일련번호"), "excl": num(x.get("전용면적")), "supply": num(x.get("공급면적")),
             "hh": num(x.get("세대수")), "type": x.get("주택형타입내용")} for x in d]


def monthly(kb: KB, no: str, seq) -> list[list]:
    """[[기준년월, 매매일반거래가(만원), 매매실거래거래량], ...] — SERIES_FROM 이후만."""
    d = data(kb.get("land-price/price/complex/preSaleChart", 거래구분=0, 단지기본일련번호=no, 조회구분=0,
                    면적일련번호=seq, 면적그룹여부=0)) or {}
    out = []
    for r in d.get("시세") or []:
        ym = str(r.get("기준년월") or "")
        if ym >= SERIES_FROM:
            out.append([ym, int(r.get("매매일반거래가") or 0), int(r.get("매매실거래거래량") or 0)])
    return out


def in_region(info: dict, sido: str, sgg: str) -> bool:
    addr = " ".join(str(info.get(k) or "") for k in ("도로기본주소", "지번주소"))
    short = {"서울특별시": "서울", "경기도": "경기", "인천광역시": "인천", "부산광역시": "부산", "대구광역시": "대구",
             "대전광역시": "대전", "울산광역시": "울산", "광주광역시": "광주"}.get(sido, sido)
    return sgg in addr and (sido in addr or short in addr)


def build_region(region: str, kb: KB, today: dt.date) -> dict:
    sido, sgg = region.split(maxsplit=1)
    bbox = regions_table().get(region)
    log: list[dict] = []
    if not bbox:
        return {"region": region, "error": "regions.json에 범위 없음"}
    listed = map_list(kb, bbox, log)
    print(f"  {region}: 지도 목록 {len(listed)}곳(200세대 이상)", flush=True)
    cutoff = today.year - MAX_AGE_YEARS
    gone: list[dict] = []
    out, dropped = [], {"다른 지역": 0, "세대수 미달": 0, "35년 초과": 0, "59·84 타입 없음": 0, "KB 시세 없음": 0, "오류": 0}
    for i, no in enumerate(listed, 1):
        if i % 50 == 0:
            print(f"  {region}: {i}/{len(listed)} · KB 호출 {kb.calls}", flush=True)
        try:
            info = complex_info(kb, no)
        except RuntimeError as ex:
            dropped["오류"] += 1
            log.append({"api": "단지 정보", "no": no, "error": str(ex)[:160]})
            continue
        if not in_region(info, sido, sgg):
            dropped["다른 지역"] += 1
            continue
        hh = num(info.get("총세대수"))
        if not hh or hh < MIN_HH:
            dropped["세대수 미달"] += 1
            gone.append({"kb_no": no, "name": info.get("단지명"), "hh": info.get("총세대수"),
                         "built": info.get("준공년월"), "kind": listed[no].get("물건종류"), "why": "세대수 미달"})
            continue
        yr = str(info.get("준공년월일") or info.get("준공년월") or "")[:4]
        if yr.isdigit() and int(yr) < cutoff:
            dropped["35년 초과"] += 1
            gone.append({"kb_no": no, "name": info.get("단지명"), "hh": info.get("총세대수"),
                         "built": info.get("준공년월"), "kind": listed[no].get("물건종류"), "why": "35년 초과"})
            continue
        try:
            types = type_list(kb, no)
        except RuntimeError as ex:
            dropped["오류"] += 1
            log.append({"api": "타입", "no": no, "error": str(ex)[:160]})
            continue
        for t in types:
            t["band"] = band_of(t["excl"])
        if not any(t["band"] for t in types):
            dropped["59·84 타입 없음"] += 1
            gone.append({"kb_no": no, "name": info.get("단지명"), "hh": info.get("총세대수"),
                         "built": info.get("준공년월"), "kind": listed[no].get("물건종류"), "why": "59·84 타입 없음"})
            continue
        for t in types[:16]:             # 회전율은 모든 타입 거래량을 더하므로 타입마다 부른다
            try:
                t["series"] = monthly(kb, no, t["seq"])
            except RuntimeError as ex:
                t["series"] = []
                log.append({"api": "월별 시세", "no": no, "seq": t["seq"], "error": str(ex)[:160]})
        if not any(t["band"] and any(p for _, p, _ in t.get("series", [])) for t in types):
            dropped["KB 시세 없음"] += 1
            gone.append({"kb_no": no, "name": info.get("단지명"), "hh": info.get("총세대수"),
                         "built": info.get("준공년월"), "kind": listed[no].get("물건종류"), "why": "KB 시세 없음"})
            continue
        out.append({"kb_no": no, "name": info.get("단지명"), "addr": info.get("지번주소") or info.get("도로기본주소"),
                    "road": info.get("도로기본주소"), "households": int(hh),
                    "dong": info.get("법정동명") or info.get("읍면동명") or info.get("동명"), "lawd": info.get("법정동코드"),
                    "built": info.get("준공년월일") or info.get("준공년월"), "builder": info.get("시공사명"),
                    "parking_per_hh": info.get("세대당주차대수비율"), "max_floor": info.get("최고층수"),
                    "lat": num(info.get("wgs84위도")), "lon": num(info.get("wgs84경도")), "types": types})
    am = amenities(kb, bbox, log)
    print(f"  {region}: 시설 " + ", ".join(f"{k} {len(v)}" for k, v in am.items()), flush=True)
    kb.flush()
    return {"region": region, "as_of": today.isoformat(), "source": "KB부동산", "amenities": am, "listed": len(listed),
            "candidates": len(out), "dropped": dropped, "dropped_list": gone, "complexes": out, "log": log[:200]}


# ---------------------------------------------------------------- 주변 시설(KB 입지 지도, 키 없음·무료)

HONEY = "land-complex/honeyLocation/"
AM_TILE = 0.02


def _tiles(bbox: list[float]):
    s, n, w, e = bbox[0] - 0.02, bbox[1] + 0.02, bbox[2] - 0.02, bbox[3] + 0.02   # 경계 너머 시설도 센다
    lat = s
    while lat < n:
        lng = w
        while lng < e:
            yield {"zoomLevel": 16, "startLat": round(lat, 6), "endLat": round(min(lat + AM_TILE, n), 6),
                   "startLng": round(lng, 6), "endLng": round(min(lng + AM_TILE, e), 6)}
            lng += AM_TILE
        lat += AM_TILE


OVERPASS = "https://overpass-api.de/api/interpreter"


def osm_stations(bbox: list[float], log: list) -> list[dict]:
    """오픈스트리트맵 역(무료·키 없음). KB 역 목록에 없는 새 역(남위례·별내선 등)을 채운다. 출처 표시: © OpenStreetMap contributors."""
    s, n, w, e = bbox
    s, n, w, e = s - 0.02, n + 0.02, w - 0.02, e + 0.02      # 경계 너머 역도 가까우면 쓴다
    q = (f'[out:json][timeout:120];('
         f'node["railway"~"^(station|halt)$"]({s},{w},{n},{e});'
         f'node["station"~"^(subway|light_rail|train|monorail)$"]({s},{w},{n},{e}););out tags center;')
    for k in range(3):
        try:
            req = urllib.request.Request(OVERPASS, data=urllib.parse.urlencode({"data": q}).encode(),
                                         headers={"User-Agent": "brandongsan-finder/1.0 (https://www.brandongsan.com)"})
            with urllib.request.urlopen(req, timeout=150) as r:
                res = json.loads(r.read().decode())
            if res.get("remark") and not res.get("elements"):      # 서버가 바빠 빈 결과를 줄 때
                raise RuntimeError(res["remark"][:120])
            els = res.get("elements") or []
            time.sleep(5)
            break
        except Exception as ex:  # noqa: BLE001
            if k == 2:
                log.append({"api": "OSM 역", "error": str(ex)[:160]})
                return []
            time.sleep(20 * (k + 1))
    out = {}
    for el in els:
        t = el.get("tags") or {}
        if t.get("railway") in ("construction", "proposed") or t.get("construction") or t.get("disused"):
            continue
        if t.get("bus") == "yes" or t.get("amenity") == "bus_station" or "버스" in (t.get("name") or ""):
            continue
        rail = (t.get("railway") in ("station", "halt") or t.get("station") in ("subway", "light_rail", "train", "monorail")
                or any(t.get(k) == "yes" for k in ("subway", "light_rail", "tram", "train")))
        if not rail:
            continue
        name = t.get("name:ko") or t.get("name")
        if not name:
            continue
        name = re.sub(r"역$", "", name.strip())
        if not re.search(r"[가-힣]", name):            # '940' 같은 공사 중 역 임시 번호는 뺀다
            continue
        if any(k.startswith("construction") or k.startswith("proposed") for k in t) or \
                (t.get("opening_date") or t.get("start_date") or "0") > dt.date.today().isoformat():
            continue                                      # 아직 열지 않은 역은 '현재 역'이 아니다(호재 목록에서 따로 다룬다)
        lat = el.get("lat") or (el.get("center") or {}).get("lat")
        lon = el.get("lon") or (el.get("center") or {}).get("lon")
        if lat is None or lon is None:
            continue
        out.setdefault(name, {"name": name, "line": t.get("line") or t.get("network") or t.get("operator") or "",
                              "lat": lat, "lon": lon, "src": "OSM"})
    return list(out.values())


def amenities(kb: KB, bbox: list[float], log: list) -> dict:
    """역·초등학교(학구 포함)·중학교·학원·종합병원. 범위는 지역보다 넓게 잡혀 있어 경계 너머 시설도 함께 센다."""
    out = {"stations": {}, "elem": {}, "mid": {}, "academies": {}, "hospitals_general": {}}
    for box in _tiles(bbox):
        for kind, path, extra in (("stations", "subwayMarkerList", {}), ("elem", "schoolMarkerList", {"schoolCode": "03"}),
                                  ("mid", "schoolMarkerList", {"schoolCode": "04"}),
                                  ("academies", "academyMarkerList", {"academyCode": "01"}),
                                  ("hospitals_general", "hospitalMarkerList", {})):
            try:
                rows = data(kb.get(HONEY + path, **box, **extra)) or []
            except RuntimeError as ex:
                log.append({"api": f"입지 {kind}", "tile": box, "error": str(ex)[:160]})
                continue
            for r in rows if isinstance(rows, list) else []:
                lat, lon = num(r.get("wgs84위도")), num(r.get("wgs84경도"))
                if lat is None or lon is None:
                    continue
                if kind == "stations":
                    key = f"{r.get('지하철역명')}|{r.get('지하철호선명')}"
                    out[kind][key] = {"name": r.get("지하철역명"), "line": r.get("지하철호선명"), "lat": lat, "lon": lon}
                elif kind in ("elem", "mid"):
                    poly = r.get("wgs84폴리곤")
                    out[kind][r.get("학교식별자") or f"{lat},{lon}"] = {
                        "name": r.get("학교명"), "lat": lat, "lon": lon, "type": r.get("학교설립구분명"),
                        "class_size": num(r.get("학급당학생수")), "students": num(r.get("전체학생수")),
                        "polygon": poly if poly and poly != "None" else None}
                elif kind == "academies":
                    out[kind][f"{lat:.6f},{lon:.6f}"] = {"lat": lat, "lon": lon, "n": int(r.get("학원개수") or 1)}
                elif str(r.get("대표종류코드")) == "01":           # 종합병원만
                    out[kind][f"{lat:.6f},{lon:.6f}"] = {"name": r.get("병원목록"), "lat": lat, "lon": lon}
    res = {k: list(v.values()) for k, v in out.items()}
    # KB 역 목록에 없는 역(이름 기준)은 OSM에서 더한다
    have = {re.sub(r"역$", "", (st["name"] or "")) for st in res["stations"]}
    added = []
    for st in osm_stations(bbox, log):
        if st["name"] not in have:
            res["stations"].append(st)
            added.append(st["name"])
    print(f"    OSM 역 보충 {len(added)}곳: {', '.join(added[:20])}", flush=True)
    return res


# ---------------------------------------------------------------- probe

MOLIT = "https://apis.data.go.kr/1613000/"


def probe_molit(out: Path):
    """국토부 공동주택 단지 목록·기본정보 API가 저장소 인증키로 열리는지 확인(활용신청 확인용). 키는 출력하지 않는다."""
    key = os.environ.get("DATA_GO_KR_KEY", "").strip()
    if not key:
        print("molit: DATA_GO_KR_KEY 없음")
        return
    first = None
    for name, path, params in (
            ("aptlist-v4", "AptListService4/getSigunguAptList4", {"sigunguCode": "11740", "pageNo": 1, "numOfRows": 3}),
            ("basis-v5", "AptBasisInfoServiceV5/getAphusBassInfoV5", None),
            ("detail-v5", "AptBasisInfoServiceV5/getAphusDtlInfoV5", None)):
        if params is None:
            params = {"kaptCode": first or "A13410002"}
        url = MOLIT + path + "?" + urllib.parse.urlencode({"serviceKey": key, **params})
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "brandongsan-finder/1.0"}),
                                        timeout=40) as r:
                code, raw = r.status, r.read()
        except urllib.error.HTTPError as e:
            code, raw = e.code, e.read()
        except Exception as e:  # noqa: BLE001
            code, raw = -1, str(e).encode()
        (out / f"probe-molit-{name}.txt").write_bytes(raw[:20000])
        if first is None:
            m = re.search(rb"A\d{8}", raw)
            first = m.group(0).decode() if m else None
        print(f"molit {name}: HTTP {code} · {raw[:240]!r}")


def probe(kb: KB, out: Path):
    out.mkdir(parents=True, exist_ok=True)
    probe_molit(out)
    dump = {}
    bbox = regions_table()["서울특별시 강동구"]
    body = dict(MAP_BODY, startLat=bbox[0], endLat=bbox[0] + TILE, startLng=bbox[2] + 0.04, endLng=bbox[2] + 0.04 + TILE)
    m = data(kb.post("land-complex/map/map250mBlwInfoList", body)) or {}
    lst = m.get("단지리스트") or []
    dump["map_keys"], dump["map_n"], dump["map_first"] = list(m.keys()), len(lst), lst[:2]
    dump["info"] = complex_info(kb, "34391")
    dump["types"] = type_list(kb, "34391")
    seq = next((t["seq"] for t in dump["types"] if band_of(t["excl"]) == "84"), dump["types"][0]["seq"])
    dump["series_84"] = monthly(kb, "34391", seq)[-15:]
    (out / "probe-kb2.json").write_text(json.dumps(dump, ensure_ascii=False, indent=1), "utf-8")
    print("map:", len(lst), list(lst[0].keys())[:30] if lst else None)
    print("info:", dump["info"])
    print("types:", dump["types"][:3])
    print("series:", dump["series_84"][-4:])


def debug(kb: KB, nos: list[str], out: Path):
    """탈락 사유가 이상한 단지의 KB 원본(타입·월별 시세)을 그대로 남긴다."""
    out.mkdir(parents=True, exist_ok=True)
    for no in nos:
        raw_t = kb.get("land-complex/complex/typInfo", 단지기본일련번호=no)
        types = type_list(kb, no)
        rec = {"no": no, "typInfo_raw_head": json.dumps(raw_t, ensure_ascii=False)[:3000], "types": types, "charts": {}}
        for t in types[:6]:
            raw_c = kb.get("land-price/price/complex/preSaleChart", 거래구분=0, 단지기본일련번호=no, 조회구분=0,
                           면적일련번호=t["seq"], 면적그룹여부=0)
            d = data(raw_c) or {}
            ser = d.get("시세") or []
            rec["charts"][str(t["seq"])] = {"head": json.dumps(raw_c, ensure_ascii=False)[:600], "n": len(ser),
                                            "last": ser[-3:] if ser else None}
        (out / f"debug-{no}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), "utf-8")
        print("debug", no, "types:", [(t["seq"], t["excl"], t["supply"], t["hh"]) for t in types][:8])
        for seq, c in rec["charts"].items():
            print("   chart", seq, "n", c["n"], "last", json.dumps(c["last"], ensure_ascii=False)[:300] if c["last"] else c["head"][:300])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--debug", default="")
    ap.add_argument("--amenities-only", action="store_true", help="이미 받은 지역 파일에 주변 시설만 새로 붙인다")
    ap.add_argument("--regions", default=",".join(PILOT))
    ap.add_argument("--out", default=str(HERE / "data"))
    ap.add_argument("--probe", action="store_true")
    a = ap.parse_args()
    out = Path(a.out)
    today = dt.datetime.now(KST).date()
    iso = today.isocalendar()
    # KB 원본 응답은 커서(지역 3곳에 100MB 넘음) 데이터 브랜치에 남기지 않고 실행 임시 폴더에만 둔다
    kb = KB(Path(os.environ.get("RUNNER_TEMP", "/tmp")) / f"kb-{iso.year}w{iso.week:02d}.json")
    if a.amenities_only:
        for f in sorted((out / "regions").glob("*.json")):
            d = json.loads(f.read_text("utf-8"))
            if d.get("source") != "KB부동산" or d["region"] not in regions_table():
                continue
            log: list = []
            d["amenities"] = amenities(kb, regions_table()[d["region"]], log)
            d.setdefault("log", []).extend(log[:50])
            f.write_text(json.dumps(d, ensure_ascii=False, indent=1), "utf-8")
            print(d["region"], {k: len(v) for k, v in d["amenities"].items()}, flush=True)
        return
    if a.debug:
        debug(kb, [x.strip() for x in a.debug.split(",") if x.strip()], out / "probe")
        return
    if a.probe:
        probe(kb, out / "probe")
        kb.flush()
        return
    for old in (out / "regions").glob("*.json"):      # 실거래 기반 옛 결과(2026.12.2 이전)는 지운다
        try:
            if json.loads(old.read_text("utf-8")).get("source") != "KB부동산":
                old.unlink()
        except (ValueError, OSError):
            pass
    summary = []
    for region in [r.strip() for r in a.regions.split(",") if r.strip()]:
        res = build_region(region, kb, today)
        code = re.sub(r"\s+", "_", region)
        f = out / "regions" / f"{code}.json"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(res, ensure_ascii=False, indent=1), "utf-8")
        summary.append({k: res.get(k) for k in ("region", "listed", "candidates", "dropped", "error")})
        print(json.dumps(summary[-1], ensure_ascii=False), flush=True)
    (out / "latest.json").write_text(json.dumps({"as_of": today.isoformat(), "kb_calls": kb.calls,
                                                "regions": summary}, ensure_ascii=False, indent=1), "utf-8")


if __name__ == "__main__":
    sys.exit(main())
