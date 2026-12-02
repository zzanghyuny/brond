"""맞춤단지(가족 맞춤 단지 찾기) 1단계 수집 — 단지 목록·기본정보·실거래·KB 시세.

GitHub Actions `finder-collect`(.github/workflows/finder.yml)가 돌리고, 결과 JSON은 `finder-data` 브랜치에 쌓는다
(vercel.json에서 이 브랜치는 배포하지 않는다). 이 단계는 **API 값을 그대로 모으기만** 한다.
점수(덜 오름·회전율·학교·교통·생활)는 다음 단계 score.py가 이 JSON으로 계산한다.

  python3 scripts/finder/collect.py --probe                 # API별 1건씩 원본 응답만 저장(명세·활용신청 확인용)
  python3 scripts/finder/collect.py                         # 시범 지역(강동·송파·하남)
  python3 scripts/finder/collect.py --regions "서울특별시 강동구,경기도 하남시"

후보 단지 기준(기획서 2026.11.22·12.2): 200세대 이상, 사용승인 35년 이내, 전용 57~62㎡(59) 또는 82~85㎡(84) 보유.
실거래는 2021년 1월부터(직전 고점 대비 회복률 계산용) 지금까지 모은다. 인증키는 Secrets `DATA_GO_KR_KEY`에만 둔다.
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
KST = dt.timezone(dt.timedelta(hours=9))

# 공매 수집기의 HTTP·법정동코드·실거래 함수를 그대로 쓴다(같은 키, 같은 오류 처리)
_spec = importlib.util.spec_from_file_location("gongmae_collect", HERE.parent / "gongmae" / "collect.py")
G = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(G)

PILOT = ["서울특별시 강동구", "서울특별시 송파구", "경기도 하남시"]
START_YM = "202101"          # 직전 고점(2021~2022) 비교용
MIN_HH = 200
MAX_AGE_YEARS = 35
BANDS = {"59": (57.0, 62.0), "84": (82.0, 85.0)}

# 공동주택 단지 목록·기본정보(국토교통부). 버전이 바뀌어 왔으므로 probe로 살아 있는 주소를 먼저 확인한다
APT_LIST = os.environ.get("FINDER_APT_LIST", "https://apis.data.go.kr/1613000/AptListService4/getSigunguAptList4")
APT_BASIS = "https://apis.data.go.kr/1613000/AptBasisInfoServiceV5/getAphusBassInfoV5"
APT_DETAIL = "https://apis.data.go.kr/1613000/AptBasisInfoServiceV5/getAphusDtlInfoV5"


# ---------------------------------------------------------------- 응답 파싱(JSON·XML 모두)

def items_any(raw: bytes, where: str) -> tuple[list[dict], int]:
    txt = raw.decode("utf-8", "replace").strip()
    if txt.startswith("{"):
        return G._json_items(raw, where)
    root = ET.fromstring(raw)
    if root.find(".//cmmMsgHeader") is not None or root.findtext(".//returnReasonCode"):
        raise G.ApiError(f"{where}: {root.findtext('.//errMsg')} {root.findtext('.//returnAuthMsg')}")
    code = (root.findtext(".//resultCode") or "").strip()
    if code and code not in ("00", "000"):
        raise G.ApiError(f"{where}: resultCode={code} {root.findtext('.//resultMsg')}")
    rows = [{c.tag: (c.text or "").strip() for c in it} for it in root.findall(".//item")]
    return rows, int(root.findtext(".//totalCount") or len(rows))


def one_item(raw: bytes, where: str) -> dict:
    txt = raw.decode("utf-8", "replace").strip()
    if txt.startswith("{"):
        d = json.loads(txt).get("response", {})
        body = d.get("body") or {}
        it = body.get("item") or body.get("items") or {}
        if isinstance(it, dict) and "item" in it:
            it = it["item"]
        return it[0] if isinstance(it, list) and it else (it if isinstance(it, dict) else {})
    rows, _ = items_any(raw, where)
    return rows[0] if rows else {}


# ---------------------------------------------------------------- 단지 목록·기본정보

def apt_list(sgg: str, key: str) -> list[dict]:
    out: list[dict] = []
    for page in range(1, 30):
        raw = G._get(APT_LIST, {"sigunguCode": sgg, "pageNo": page, "numOfRows": 500}, key)
        rows, total = items_any(raw, f"단지목록 {sgg}")
        out.extend(rows)
        if not rows or page * 500 >= total:
            break
    return out


def basis(kapt: str, key: str, cache: Path) -> dict:
    f = cache / f"basis-{kapt}.json"
    if f.exists():
        return json.loads(f.read_text("utf-8"))
    b = one_item(G._get(APT_BASIS, {"kaptCode": kapt}, key), f"기본정보 {kapt}")
    try:
        d = one_item(G._get(APT_DETAIL, {"kaptCode": kapt}, key), f"상세정보 {kapt}")
    except G.ApiError as e:
        d = {"_error": str(e)[:200]}
    rec = {"basis": b, "detail": d}
    cache.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(rec, ensure_ascii=False), "utf-8")
    return rec


def emd_jibun(addr: str | None) -> tuple[str, str] | None:
    """'서울특별시 강동구 고덕동 693 고덕그라시움' → ('고덕동', '693')"""
    if not addr:
        return None
    m = re.search(r"(\S+?[동가리로])\s+(산?\d+(?:-\d+)?)", addr)
    return (m.group(1), m.group(2).lstrip("산")) if m else None


def used_date(b: dict) -> dt.date | None:
    s = re.sub(r"\D", "", str(b.get("kaptUsedate") or ""))
    try:
        return dt.date(int(s[:4]), int(s[4:6] or 1), int(s[6:8] or 1)) if len(s) >= 6 else None
    except ValueError:
        return None


# ---------------------------------------------------------------- 실거래

def months_since(start: str, today: dt.date) -> list[str]:
    y, m = int(start[:4]), int(start[4:])
    out = []
    while (y, m) <= (today.year, today.month):
        out.append(f"{y}{m:02d}")
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return out


def band_of(area: float | None) -> str | None:
    if area is None:
        return None
    for k, (lo, hi) in BANDS.items():
        if lo <= area <= hi:
            return k
    return None


def trade_key(emd: str, jibun: str) -> str:
    return f"{G.norm_emd(emd)}|{str(jibun).lstrip('0') or '0'}"


def region_trades(sgg: str, key: str, cache: Path, today: dt.date, log: list,
                  meta: dict | None = None) -> dict[str, list[dict]]:
    """법정동+지번별로 59·84 매매 거래를 모은다(해제 신고 건 제외). meta에는 단지 이름·건축년도를 모은다."""
    by: dict[str, list[dict]] = {}
    meta = meta if meta is not None else {}
    months = months_since(START_YM, today)
    for i, ym in enumerate(months):
        try:
            rows = G.rtms_month("apt", sgg, ym, key, cache / "rtms", refresh=i >= len(months) - G.REFRESH_MONTHS)
        except G.ApiError as e:
            log.append({"api": "실거래", "sgg": sgg, "ym": ym, "error": str(e)[:200]})
            continue
        recent = i >= len(months) - 6
        for r in rows:
            if (r.get("cdealType") or "").strip():          # 해제된 거래
                continue
            if recent:                                      # 회전율(최근 6개월, 모든 평형)
                k0 = trade_key(r.get("umdNm", ""), r.get("jibun", ""))
                m0 = meta.setdefault(k0, {"apt": r.get("aptNm"), "emd": r.get("umdNm"), "jibun": r.get("jibun"),
                                          "build_year": r.get("buildYear")})
                m0["all_deals_6m"] = m0.get("all_deals_6m", 0) + 1
            area = G.num(r.get("excluUseAr"))
            b = band_of(area)
            amt = G.num(r.get("dealAmount"))
            if not b or not amt:
                continue
            k = trade_key(r.get("umdNm", ""), r.get("jibun", ""))
            meta.setdefault(k, {"apt": r.get("aptNm"), "emd": r.get("umdNm"), "jibun": r.get("jibun"),
                                "build_year": r.get("buildYear")})
            by.setdefault(k, []).append({
                "band": b, "area": area, "man": int(amt),
                "date": f"{r.get('dealYear')}-{int(r.get('dealMonth') or 0):02d}-{int(r.get('dealDay') or 0):02d}",
                "floor": r.get("floor"), "apt": r.get("aptNm")})
    return by


# ---------------------------------------------------------------- KB

_KB = None


def _kb():
    """kb.py는 호출마다 캐시 파일 전체를 다시 쓴다(단지 수천 곳이면 점점 느려짐).
    맞춤단지는 메모리 캐시로 받고 200건마다 한 번만 파일에 쓴다."""
    global _KB
    if _KB:
        return _KB
    import time
    import urllib.parse
    import urllib.request
    kb, kd = G._kb()
    cache, path, dirty = kb._cache, kb._C, [0]

    def flush():
        tmp = f"{path}.{os.getpid()}.tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False)
        os.replace(tmp, path)
        dirty[0] = 0

    def get(p, **params):
        u = "https://api.kbland.kr/" + p + "?" + urllib.parse.urlencode(params)
        if u in cache:
            return cache[u]
        last = None
        for k in range(4):
            try:
                r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=25)
                d = json.loads(r.read().decode())
                cache[u] = d
                dirty[0] += 1
                if dirty[0] >= 200:
                    flush()
                return d
            except Exception as e:  # noqa: BLE001
                last = e
                time.sleep(2 * (k + 1))
        raise RuntimeError(f"kb fail {u} {last}")

    kb.get = get
    kd.get = get
    kb.flush = flush
    _KB = (kb, kd)
    return _KB


def kb_match(name: str, emd: str, jibun: str, log: list) -> dict | None:
    want = trade_key(emd, jibun)
    res: list = []
    try:
        kb, kd = _kb()
        for q in (f"{emd} {jibun}", name):
            if not q:
                continue
            res = kb.search(q)
            if any((ej := emd_jibun(j)) and trade_key(*ej) == want for _, _, j in res):
                break
    except Exception as e:  # noqa: BLE001
        log.append({"api": "KB 검색", "name": name, "error": str(e)[:160]})
        return None
    for no, nm, juso in res:
        ej = emd_jibun(juso)
        if ej and trade_key(*ej) == want:
            try:
                info = kd.info(no)
            except Exception as e:  # noqa: BLE001
                log.append({"api": "KB 상세", "no": no, "error": str(e)[:160]})
                return {"kb_no": no, "kb_name": nm}
            hh = G.num(info.get("총세대수"))
            if hh is not None and hh < MIN_HH:     # 후보가 아니면 면적·시세는 부르지 않는다
                return {"kb_no": no, "kb_name": nm, "households": hh}
            try:
                types = kd.types(no)
            except Exception as e:  # noqa: BLE001
                log.append({"api": "KB 면적", "no": no, "error": str(e)[:160]})
                types = []
            prices = {}
            for seq, ex, sup, hh in types:
                b = band_of(G.num(ex))
                if not b:
                    continue
                try:
                    s = kd.sise(no, seq)
                except Exception as e:  # noqa: BLE001
                    log.append({"api": "KB 시세", "no": no, "seq": seq, "error": str(e)[:120]})
                    continue
                if s and s[0][1]:
                    prices.setdefault(b, []).append({"area": G.num(ex), "households": hh,
                                                     "general_man": G.num(s[0][1]), "avg_man": G.num(s[0][2]),
                                                     "as_of": s[0][3]})
            return {"kb_no": no, "kb_name": nm, "kb_addr": juso, "households": G.num(info.get("총세대수")),
                    "built_ym": info.get("준공년월"),
                    "lat": G.num(info.get("wgs84위도")), "lon": G.num(info.get("wgs84경도")),
                    "parking_per_hh": info.get("세대당주차대수비율"), "builder": info.get("시공사명"), "prices": prices}
    return None


# ---------------------------------------------------------------- 지역 하나

def build_region(region: str, key: str, cache: Path, today: dt.date) -> dict:
    sido, sgg_name = region.split(maxsplit=1)
    log: list[dict] = []
    code = G.lawd_code(sido, sgg_name, key, cache)
    if not code:
        return {"region": region, "error": "법정동코드 없음"}
    # 일반구가 있는 시(수원·성남 등)는 시 코드 아래 구 코드가 따로 있다 — 시범 지역에는 없음, 넓힐 때 추가
    meta: dict = {}
    trades = region_trades(code, key, cache, today, log, meta)
    try:
        lst = apt_list(code, key)
        source = "K-apt 단지 목록"
    except G.ApiError as e:
        # 활용신청 전에는 실거래 신고에 나온 단지(2021.1~, 59·84 거래 있음)를 후보로 쓴다
        log.append({"api": "단지목록", "error": str(e)[:200], "fallback": "실거래 신고 단지 + KB 정보"})
        lst, source = [], "실거래 신고 단지 + KB"
    cutoff_year = today.year - MAX_AGE_YEARS
    out, dropped = [], {"세대수 미달": 0, "35년 초과": 0, "KB 매칭 실패": 0, "59·84 거래·시세 없음": 0, "기본정보 오류": 0}
    if lst:
        for row in lst:
            kapt = row.get("kaptCode")
            try:
                rec = basis(kapt, key, cache / "basis")
            except G.ApiError as e:
                dropped["기본정보 오류"] += 1
                log.append({"api": "기본정보", "kapt": kapt, "error": str(e)[:160]})
                continue
            b = rec["basis"]
            hh, ud = G.num(b.get("kaptdaCnt")), used_date(b)
            if not hh or hh < MIN_HH:
                dropped["세대수 미달"] += 1
                continue
            if ud and ud.year < cutoff_year:
                dropped["35년 초과"] += 1
                continue
            ej = emd_jibun(b.get("kaptAddr"))
            tr = trades.get(trade_key(*ej), []) if ej else []
            kb = kb_match(b.get("kaptName") or row.get("kaptName"), *ej, log) if ej else None
            if not tr and not (kb and kb.get("prices")):
                dropped["59·84 거래·시세 없음"] += 1
                continue
            out.append({"kapt": kapt, "name": b.get("kaptName"), "addr": b.get("kaptAddr"), "road": b.get("doroJuso"),
                        "households": int(hh), "used_date": ud.isoformat() if ud else None,
                        "builder": b.get("kaptBcompany"), "hall": b.get("codeHallNm"), "heat": b.get("codeHeatNm"),
                        "kb": kb, "trades": sorted(tr, key=lambda t: t["date"])})
    else:
        print(f"  {region}: 실거래 단지 {len(meta)}곳 → KB 대조 시작", flush=True)
        for n, (k, m) in enumerate(meta.items(), 1):
            if n % 100 == 0:
                print(f"  {region}: {n}/{len(meta)}", flush=True)
            by = str(m.get("build_year") or "")
            if by.isdigit() and int(by) < cutoff_year:
                dropped["35년 초과"] += 1
                continue
            kb = kb_match(m.get("apt"), m.get("emd"), m.get("jibun"), log)
            if not kb or not kb.get("households"):
                dropped["KB 매칭 실패"] += 1
                continue
            if kb["households"] < MIN_HH:
                dropped["세대수 미달"] += 1
                continue
            if not trades.get(k) and not kb.get("prices"):
                dropped["59·84 거래·시세 없음"] += 1
                continue
            out.append({"kapt": None, "all_deals_6m": m.get("all_deals_6m", 0), "name": kb.get("kb_name") or m.get("apt"), "rtms_name": m.get("apt"),
                        "addr": kb.get("kb_addr"), "households": int(kb["households"]),
                        "built_ym": kb.get("built_ym"), "build_year": by or None,
                        "kb": kb, "trades": sorted(trades.get(k, []), key=lambda t: t["date"])})
    if _KB:
        _KB[0].flush()
    return {"region": region, "lawd": code, "as_of": today.isoformat(), "source": source,
            "listed": len(lst) or len(meta), "candidates": len(out), "dropped": dropped,
            "complexes": out, "log": log[:200]}


# ---------------------------------------------------------------- probe

def _raw(url: str, params: dict, key: str) -> tuple[int, bytes]:
    """probe 전용: HTTP 오류여도 본문을 돌려준다(400·403 사유 확인용)."""
    import urllib.error
    import urllib.parse
    import urllib.request
    q = urllib.parse.urlencode({"serviceKey": key, **params})
    try:
        with urllib.request.urlopen(urllib.request.Request(f"{url}?{q}", headers={"User-Agent": "brandongsan-finder/1.0"}),
                                    timeout=40) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception as e:  # noqa: BLE001
        return -1, str(e).encode()


def probe(key: str, out: Path):
    """API 후보 주소마다 원본 응답을 저장한다(주소 버전·필드 이름·활용신청 여부 확인용)."""
    out.mkdir(parents=True, exist_ok=True)
    base = "https://apis.data.go.kr/1613000/"
    lists = {f"aptlist-{v}": base + p for v, p in (
        ("v4", "AptListService4/getSigunguAptList4"), ("v3", "AptListService4/getSigunguAptList4"),
        ("v2", "AptListService2/getSigunguAptList"), ("v3-total", "AptListService3/getTotalAptList3"),
        ("v4-total", "AptListService4/getTotalAptList4"))}
    first = None
    for name, url in lists.items():
        for extra in ({}, {"_type": "json"}):
            code, raw = _raw(url, {"sigunguCode": "11740", "pageNo": 1, "numOfRows": 3, **extra}, key)
            tag = name + ("-json" if extra else "")
            (out / f"probe-{tag}.txt").write_bytes(raw[:20000])
            print(f"{tag}: HTTP {code} · {raw[:300]!r}")
            if code == 200 and first is None:
                m = re.search(rb"A\d{8}", raw)
                first = m.group(0).decode() if m else None
    print("첫 단지코드:", first)
    for name, path in (("basis-v5", "AptBasisInfoServiceV5/getAphusBassInfoV5"),
                       ("detail-v5", "AptBasisInfoServiceV5/getAphusDtlInfoV5"),
                       ("basis-v4", "AptBasisInfoServiceV4/getAphusBassInfoV4")):
        code, raw = _raw(base + path, {"kaptCode": first or "A13410002"}, key)
        (out / f"probe-{name}.txt").write_bytes(raw[:20000])
        print(f"{name}: HTTP {code} · {raw[:300]!r}")
    code, raw = _raw(G.RTMS["apt"], {"LAWD_CD": "11740", "DEAL_YMD": "202510", "pageNo": 1, "numOfRows": 3}, key)
    print(f"rtms-apt: HTTP {code} · {len(raw)} bytes")
    try:
        kb, kd = G._kb()
        r = kb.search("고덕그라시움")
        no = r[0][0] if r else None
        dump = {"search": r[:3]}
        if no:
            dump["info"] = kd.info(no)
            dump["types"] = kd.types(no)
            dump["sise_raw"] = kb.get("land-price/price/BasePrcInfoNew", 단지기본일련번호=no,
                                      면적일련번호=dump["types"][0][0])
        (out / "probe-kb.json").write_text(json.dumps(dump, ensure_ascii=False, indent=1), "utf-8")
        print("kb:", r[:2], "types:", dump.get("types"))
    except Exception as e:  # noqa: BLE001
        print("kb: 실패", e)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--regions", default=",".join(PILOT))
    ap.add_argument("--out", default=str(HERE / "data"))
    ap.add_argument("--probe", action="store_true")
    a = ap.parse_args()
    key = os.environ.get("DATA_GO_KR_KEY", "").strip()
    if not key:
        sys.exit("DATA_GO_KR_KEY 환경변수가 없습니다.")
    out = Path(a.out)
    if a.probe:
        probe(key, out / "probe")
        return
    today = dt.datetime.now(KST).date()
    cache = out / "cache"
    # KB 응답은 주 단위로 데이터 브랜치에 남긴다(같은 주에 다시 돌리면 KB를 다시 부르지 않음)
    os.environ.setdefault("KB_CACHE", str(cache / f"kb-{today.isocalendar().year}w{today.isocalendar().week:02d}.json"))
    cache.mkdir(parents=True, exist_ok=True)
    summary = []
    for region in [r.strip() for r in a.regions.split(",") if r.strip()]:
        res = build_region(region, key, cache, today)
        f = out / "regions" / f"{res.get('lawd', region)}.json"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(res, ensure_ascii=False, indent=1), "utf-8")
        summary.append({k: res.get(k) for k in ("region", "lawd", "listed", "candidates", "dropped", "error")})
        print(json.dumps(summary[-1], ensure_ascii=False))
    (out / "latest.json").write_text(json.dumps({"as_of": today.isoformat(), "regions": summary},
                                                ensure_ascii=False, indent=1), "utf-8")


if __name__ == "__main__":
    main()
