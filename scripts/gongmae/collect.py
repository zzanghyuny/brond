#!/usr/bin/env python3
"""브동산 '이번 주 수도권 공매' 주간 수집·계산기.

GitHub Actions(.github/workflows/gongmae.yml)가 매주 일요일 22:00(KST)에 돌린다.
숫자는 모두 이 스크립트가 계산하고, 글을 쓰는 Claude는 결과 JSON 값만 인용한다.

입력: 환경변수 DATA_GO_KR_KEY (공공데이터포털 일반 인증키, Decoding)
출력: <out>/YYYY-wNN.json  (기본 out = scripts/gongmae/data)
      <out>/cache/rtms-<apt|offi>-<sgg>-<yyyymm>.json  실거래 캐시

사용:
  python3 scripts/gongmae/collect.py                 # 다음 주(월~일) 대상
  python3 scripts/gongmae/collect.py --week 2026-12-07   # 그 날짜가 속한 주
  python3 scripts/gongmae/collect.py --probe         # API별 1건씩 원본 응답만 저장(명세 확인용)

데이터 출처(공공데이터포털, 2026-11-29 명세 확인):
  온비드 부동산 물건목록  B010003/OnbidRlstListSrvc2/getRlstCltrList2
  온비드 물건 입찰결과목록  B010003/OnbidCltrBidRsltListSrvc2/getCltrBidRsltList2
  국토부 아파트 매매 실거래가  1613000/RTMSDataSvcAptTrade/getRTMSDataSvcAptTrade
  국토부 오피스텔 매매 실거래가  1613000/RTMSDataSvcOffiTrade/getRTMSDataSvcOffiTrade
  행정안전부 법정동코드  1741000/StanReginCd/getStanReginCdList (PNU가 없는 물건의 시군구 코드)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

KST = dt.timezone(dt.timedelta(hours=9))
HERE = Path(__file__).resolve().parent

ONBID_LIST = "https://apis.data.go.kr/B010003/OnbidRlstListSrvc2/getRlstCltrList2"
ONBID_RESULT = "https://apis.data.go.kr/B010003/OnbidCltrBidRsltListSrvc2/getCltrBidRsltList2"
RTMS = {
    "apt": "https://apis.data.go.kr/1613000/RTMSDataSvcAptTrade/getRTMSDataSvcAptTrade",
    "offi": "https://apis.data.go.kr/1613000/RTMSDataSvcOffiTrade/getRTMSDataSvcOffiTrade",
}

STAN_REGION = "https://apis.data.go.kr/1741000/StanReginCd/getStanReginCdList"

SIDO = ["서울특별시", "경기도", "인천광역시"]
# 재산유형 전체 (압류·국유·기타일반·불용품·공유·금융권담보·유입·수탁·공공개발·파산)
PRPT_ALL = "0007,0010,0005,0004,0002,0003,0006,0008,0011,0013"
STAT_NAMES = {"0010": "낙찰", "0011": "유찰", "0012": "취소"}

AREA_TOL = 3.0          # 전용면적 허용 오차(㎡)
RTMS_MONTHS = 12        # 시세에 쓰는 최근 개월 수
FEW_DEALS = 3           # 이보다 적으면 '거래 적음'
TOP_N = 10
TOP_PER_KIND = 10       # 글은 아파트·오피스텔을 나눠 각각 TOP10(Paul 2026.12.1)
KINDS = ("아파트", "오피스텔")
EXTRA_N = 5
DEEP_N = 5
TOP_MIN_APSL_PCT = 50.0  # 최저가가 감정가의 50% 미만이면 순위에서 빼고 '많이 유찰된 물건'으로(Paul 2026.11.29)
REFRESH_MONTHS = 2      # 캐시가 있어도 다시 받는 최근 개월 수


# ---------------------------------------------------------------- HTTP

class ApiError(RuntimeError):
    pass


def _get(url: str, params: dict, key: str, tries: int = 3) -> bytes:
    q = urllib.parse.urlencode({"serviceKey": key, **params})
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(f"{url}?{q}", headers={"User-Agent": "brandongsan-gongmae/1.0"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read()
        except (urllib.error.URLError, TimeoutError) as e:  # 네트워크 일시 오류만 재시도
            last = e
            time.sleep(2 * (i + 1))
    raise ApiError(f"요청 실패 {url.split('/')[-1]}: {last}")


def _json_items(raw: bytes, where: str) -> tuple[list[dict], int]:
    """data.go.kr JSON 응답에서 item 목록과 totalCount를 꺼낸다(감싼 구조 차이를 흡수)."""
    txt = raw.decode("utf-8", "replace").strip()
    if txt.startswith("<"):
        # 키 오류 등은 JSON 요청에도 XML로 올 때가 있다
        raise ApiError(f"{where}: JSON이 아닌 응답 — {re.sub(r'\s+', ' ', txt)[:300]}")
    d = json.loads(txt)
    if "response" in d:
        d = d["response"]
    head = d.get("header") or {}
    code = str(head.get("resultCode", "00"))
    if code not in ("00", "0", "000", "INFO-000"):
        raise ApiError(f"{where}: resultCode={code} {head.get('resultMsg')}")
    body = d.get("body") or {}
    items = body.get("items") or []
    if isinstance(items, dict):
        items = items.get("item") or []
    if isinstance(items, dict):
        items = [items]
    return list(items), int(body.get("totalCount") or 0)


def _paged_json(url: str, params: dict, key: str, where: str, rows: int = 100, max_pages: int = 30) -> list[dict]:
    out: list[dict] = []
    for page in range(1, max_pages + 1):
        raw = _get(url, {**params, "pageNo": page, "numOfRows": rows, "resultType": "json"}, key)
        items, total = _json_items(raw, where)
        out.extend(items)
        if not items or page * rows >= total:
            break
    return out


# ---------------------------------------------------------------- 파싱 도우미

def num(v) -> float | None:
    """'1,234,000', '1234000원', 1234000 → 1234000.0. 숫자가 아니면(비공개 등) None."""
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = re.sub(r"[,\s원]", "", str(v))
    try:
        return float(s)
    except ValueError:
        return None


def ymd(s: str | None) -> dt.date | None:
    if not s:
        return None
    s = re.sub(r"\D", "", str(s))
    try:
        return dt.date(int(s[0:4]), int(s[4:6]), int(s[6:8]))
    except (ValueError, IndexError):
        return None


def kind_of(item: dict) -> str | None:
    """용도 분류명·물건명으로 아파트/오피스텔만 고른다."""
    names = " ".join(str(item.get(k) or "") for k in (
        "cltrUsgSclsCtgrNm", "cltrUsgMclsCtgrNm", "cltrUsgLclsCtgrNm"))
    if "오피스텔" in names:
        return "offi"
    if "아파트" in names:
        return "apt"
    title = str(item.get("onbidCltrNm") or "")
    if "오피스텔" in title:
        return "offi"
    if "아파트" in title:
        return "apt"
    return None


def pnu_parts(pnu: str | None) -> dict | None:
    """PNU 19자리 → 시군구코드·지번. 산(2)이면 지번 앞에 '산'."""
    p = re.sub(r"\D", "", str(pnu or ""))
    if len(p) != 19:
        return None
    bon, bu = int(p[11:15]), int(p[15:19])
    jibun = f"{bon}-{bu}" if bu else f"{bon}"
    if p[10] == "2":
        jibun = "산" + jibun
    return {"sgg": p[:5], "bjd": p[:10], "jibun": jibun}


def norm_jibun(s: str | None) -> str:
    s = re.sub(r"\s", "", str(s or ""))
    m = re.match(r"^(산)?0*(\d+)(?:-0*(\d+))?", s)
    if not m:
        return s
    j = m.group(2) + (f"-{m.group(3)}" if m.group(3) and m.group(3) != "0" else "")
    return (m.group(1) or "") + j


def won_txt(won: float | int | None) -> str | None:
    """원 → 글 표기. 만 원 단위 반올림: 423,450,000 → '4억 2,345만', 98,000,000 → '9,800만', 400,000,000 → '4억'."""
    if won is None:
        return None
    man = int(round(won / 10000))
    eok, rest = divmod(man, 10000)
    if eok and rest:
        return f"{eok}억 {rest:,}만"
    if eok:
        return f"{eok}억"
    return f"{rest:,}만"


def norm_emd(s: str | None) -> str:
    return re.sub(r"\s", "", str(s or ""))


JIBUN_RE = re.compile(r"^(산)?\d+(-\d+)?$")


def jibun_from_name(name: str | None, emd: str | None) -> str | None:
    """'서울시 용산구 한강로2가 420 용산푸르지오써밋 102동 1101호' + emd '한강로2가' → '420'.
    읍면동(또는 리) 바로 뒤 토큰이 지번 형식일 때만 쓴다. 못 찾으면 None(추측하지 않는다)."""
    toks = str(name or "").replace(",", " ").split()
    e = norm_emd(emd)
    for i, t in enumerate(toks[:-1]):
        if e and norm_emd(t) == e or (not e and re.search(r"(동|가|리)$", t)):
            nxt = toks[i + 1]
            if re.search(r"리$", nxt) and i + 2 < len(toks):  # '○○읍 ○○리 123'
                nxt = toks[i + 2]
            if JIBUN_RE.match(nxt):
                return norm_jibun(nxt)
    return None


def lawd_code(sido: str, sgg: str, key: str, cache: Path) -> str | None:
    """'서울특별시' '용산구' → '11170' (행정안전부 법정동코드 API, 결과는 cache/lawd.json에 보관)."""
    q = f"{sido} {sgg}".strip()
    f = cache / "lawd.json"
    table = json.loads(f.read_text("utf-8")) if f.exists() else {}
    if q in table:
        return table[q]
    raw = _get(STAN_REGION, {"pageNo": 1, "numOfRows": 1000, "type": "json", "locatadd_nm": q}, key)
    txt = raw.decode("utf-8", "replace")
    if txt.lstrip().startswith("<"):
        raise ApiError(f"법정동코드 {q}: {re.sub(r'\\s+', ' ', txt)[:200]}")
    rows: list[dict] = []

    def walk(o):
        if isinstance(o, dict):
            if "region_cd" in o:
                rows.append(o)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(json.loads(txt))
    code = None
    for r in rows:  # 시군구 단위 행: 읍면동·리 코드가 0
        if norm_emd(r.get("locatadd_nm")) == norm_emd(q) and str(r.get("region_cd", ""))[5:] == "00000":
            code = str(r["region_cd"])[:5]
            break
    table[q] = code
    cache.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(table, ensure_ascii=False, indent=0), "utf-8")
    return code


def locate(it: dict, key: str, cache: Path) -> dict | None:
    """물건 위치 → {sgg(5자리), jibun, emd, via}. PNU가 있으면 PNU, 없으면 물건명 주소 + 법정동코드 API."""
    p = pnu_parts(it.get("ltnoPnu"))
    if p:
        return {"sgg": p["sgg"], "jibun": p["jibun"], "emd": it.get("lctnEmdNm"), "via": "PNU"}
    j = jibun_from_name(it.get("onbidCltrNm"), it.get("lctnEmdNm"))
    if not j or not it.get("lctnSdnm") or not it.get("lctnSggnm"):
        return None
    code = lawd_code(it["lctnSdnm"], it["lctnSggnm"], key, cache)
    if not code:
        return None
    return {"sgg": code, "jibun": j, "emd": it.get("lctnEmdNm"), "via": "물건명 주소"}


# ---------------------------------------------------------------- 실거래가

def rtms_month(kind: str, sgg: str, yyyymm: str, key: str, cache: Path, refresh: bool) -> list[dict]:
    f = cache / f"rtms-{kind}-{sgg}-{yyyymm}.json"
    if f.exists() and not refresh:
        return json.loads(f.read_text("utf-8"))
    rows: list[dict] = []
    for page in range(1, 20):
        raw = _get(RTMS[kind], {"LAWD_CD": sgg, "DEAL_YMD": yyyymm, "pageNo": page, "numOfRows": 1000}, key)
        root = ET.fromstring(raw)
        # 게이트웨이 오류는 <OpenAPI_ServiceResponse><cmmMsgHeader>…로 온다 — 0건으로 넘기지 않는다
        if root.find(".//cmmMsgHeader") is not None or root.findtext(".//returnReasonCode"):
            raise ApiError(f"실거래({kind}) {sgg} {yyyymm}: {root.findtext('.//errMsg')} "
                           f"code={root.findtext('.//returnReasonCode')} {root.findtext('.//returnAuthMsg')}")
        code = (root.findtext(".//resultCode") or "").strip()
        if not code or code not in ("00", "000"):
            raise ApiError(f"실거래({kind}) {sgg} {yyyymm}: resultCode={code or '없음'} {root.findtext('.//resultMsg')}")
        items = root.findall(".//item")
        for it in items:
            rows.append({c.tag: (c.text or "").strip() for c in it})
        total = int(root.findtext(".//totalCount") or 0)
        if not items or page * 1000 >= total:
            break
    cache.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(rows, ensure_ascii=False), "utf-8")
    return rows


def months_back(ref: dt.date, n: int) -> list[str]:
    y, m = ref.year, ref.month
    out = []
    for _ in range(n):
        out.append(f"{y}{m:02d}")
        m -= 1
        if m == 0:
            y, m = y - 1, 12
    return out


# ---------------------------------------------------------------- 시세 (KB 우선, 국토부 실거래 보조)

class MarketState:
    """시세 소스 접속 상태와 로그. 한 소스가 막혀 있으면(해외 IP 차단 등) 그 실행에서는 더 부르지 않는다."""

    def __init__(self, key: str, cache: Path, today: dt.date):
        self.key, self.cache, self.today = key, cache, today
        self.months = months_back(today, RTMS_MONTHS)
        self.kb_ok: bool | None = None
        self.rtms_ok: bool | None = None
        self.rtms_rows: dict[tuple[str, str], list[dict]] = {}
        self.log: list[dict] = []
        self.counts = {"KB": 0, "실거래": 0}

    def summary(self) -> dict:
        return {"kb_reachable": self.kb_ok, "rtms_reachable": self.rtms_ok, "matched": self.counts}


def _kb():
    """scripts/beodongsan/kb.py 재사용. 캐시는 실행마다 새로(KB_CACHE) — 시세가 매주 바뀌므로 지난 캐시를 쓰지 않는다."""
    os.environ.setdefault("KB_CACHE", str(Path(os.environ.get("RUNNER_TEMP", "/tmp")) / f"kbcache-{os.getpid()}.json"))
    sys.path.insert(0, str(HERE.parent / "beodongsan"))
    import kb  # noqa: E402
    import kb_detail  # noqa: E402
    return kb, kb_detail


def addr_key(*parts) -> str:
    """주소 비교용: 시도 표기 차이를 없애고 '시군구 읍면동 지번'만 남긴다."""
    s = " ".join(str(p or "") for p in parts)
    toks = s.split()
    if toks and re.search(r"(특별시|광역시|특별자치시|특별자치도|도|서울시|인천시)$", toks[0]):
        toks = toks[1:]
    return norm_emd(" ".join(toks))


def kb_market(rec: dict, state: MarketState) -> dict | None:
    loc, area = rec.get("loc"), rec.get("area_m2")
    if not loc or not area or state.kb_ok is False:
        return None
    try:
        kb, kd = _kb()
    except Exception as e:  # noqa: BLE001
        state.kb_ok = False
        state.log.append({"api": "KB", "error": f"모듈 오류 {e}"[:200]})
        return None
    want = addr_key(rec.get("sgg"), loc.get("emd"), loc.get("jibun"))
    title = str(rec.get("name") or "")
    after = title.split(loc["jibun"], 1)[1].split() if loc["jibun"] in title else []
    words = [f"{loc.get('emd')} {loc['jibun']}"] + ([after[0]] if after else [])
    found = None
    for w in words:
        try:
            res = kb.search(w)
            state.kb_ok = True
        except Exception as e:  # noqa: BLE001
            state.kb_ok = False
            state.log.append({"api": "KB", "error": str(e)[:200]})
            return None
        for no, nm, juso in res:
            if juso and addr_key(juso) == want:  # 지번주소가 정확히 같은 단지만
                found = (no, nm, juso)
                break
        if found:
            break
    if not found:
        return None
    no, nm, juso = found
    try:
        types = kd.types(no)
    except Exception as e:  # noqa: BLE001
        state.log.append({"api": "KB 면적", "no": no, "error": str(e)[:120]})
        return None
    best = min(types, key=lambda t: abs(float(t[1]) - area), default=None)
    if not best or abs(float(best[1]) - area) > 1.5:
        return None
    try:
        sise = kd.sise(no, best[0])
    except Exception as e:  # noqa: BLE001
        state.log.append({"api": "KB 시세", "no": no, "error": str(e)[:120]})
        return None
    if not sise or not sise[0][1]:
        return None
    won = float(sise[0][1]) * 10000
    state.counts["KB"] += 1
    return {"source": "KB 일반거래가", "complex": nm, "kb_no": no, "address": juso,
            "area_m2": float(best[1]), "as_of": sise[0][3], "matched_by": loc["via"],
            "median_won": int(won), "median_txt": won_txt(won), "deals": None, "few_deals": False,
            "lowest_to_market_pct": round(rec["lowest_won"] / won * 100, 1)}


def rtms_market(rec: dict, state: MarketState) -> dict | None:
    loc, area = rec.get("loc"), rec.get("area_m2")
    if not loc or not area or state.rtms_ok is False:
        return None
    kind = "apt" if rec["kind"] == "아파트" else "offi"
    k = (kind, loc["sgg"])
    if k not in state.rtms_rows:
        rows = []
        try:
            for i, ym in enumerate(state.months):
                rows += rtms_month(kind, loc["sgg"], ym, state.key, state.cache, refresh=i < REFRESH_MONTHS)
            state.rtms_ok = True
        except ApiError as e:
            state.rtms_ok = False
            state.log.append({"api": "실거래", "error": str(e)[:200]})
            return None
        state.rtms_rows[k] = rows
        state.log.append({"api": f"실거래 {kind}", "sgg": loc["sgg"], "rows": len(rows)})
    emd = norm_emd(loc.get("emd"))
    same = [d for d in state.rtms_rows[k]
            if norm_jibun(d.get("jibun")) == loc["jibun"]
            and (not emd or not d.get("umdNm") or emd in norm_emd(d.get("umdNm")) or norm_emd(d.get("umdNm")) in emd)
            and str(d.get("cdealType") or "").strip().upper() != "O"
            and num(d.get("excluUseAr")) is not None and abs(num(d["excluUseAr"]) - area) <= AREA_TOL]
    amts = [num(d["dealAmount"]) * 10000 for d in same if num(d.get("dealAmount"))]
    if not amts:
        return None
    med = statistics.median(amts)
    names = sorted({d.get("aptNm") or d.get("offiNm") or "" for d in same} - {""})
    last = max(same, key=lambda d: (int(d.get("dealYear") or 0), int(d.get("dealMonth") or 0), int(d.get("dealDay") or 0)))
    state.counts["실거래"] += 1
    return {"source": "국토부 실거래 중앙값", "complex": names[0] if names else None, "matched_by": loc["via"],
            "deals": len(amts), "median_won": int(med), "median_txt": won_txt(med),
            "months": f"{state.months[-1]}~{state.months[0]}",
            "as_of": f"{last.get('dealYear')}-{int(last.get('dealMonth') or 0):02d}-{int(last.get('dealDay') or 0):02d}",
            "lowest_to_market_pct": round(rec["lowest_won"] / med * 100, 1), "few_deals": len(amts) < FEW_DEALS}


def attach_market(rec: dict, state: MarketState) -> None:
    rec["market"] = kb_market(rec, state) or rtms_market(rec, state)


# ---------------------------------------------------------------- 주간 계산

def week_bounds(anchor: dt.date) -> tuple[dt.date, dt.date]:
    mon = anchor - dt.timedelta(days=anchor.weekday())
    return mon, mon + dt.timedelta(days=6)


def collect_listings(key: str, mon: dt.date, sun: dt.date, log: dict) -> list[dict]:
    seen: dict[str, dict] = {}
    for sido in SIDO:
        for pvct in ("N", "Y"):
            params = {
                "prptDivCd": PRPT_ALL, "pvctTrgtYn": pvct, "dspsMthodCd": "0001",
                "lctnSdnm": sido,
                "bidPrdYmdStart": mon.strftime("%Y%m%d"), "bidPrdYmdEnd": sun.strftime("%Y%m%d"),
            }
            items = _paged_json(ONBID_LIST, params, key, f"물건목록 {sido} {pvct}")
            log["calls"].append({"api": "물건목록", "sido": sido, "pvct": pvct, "rows": len(items)})
            for it in items:
                k = f"{it.get('cltrMngNo')}|{it.get('pbctCdtnNo')}"
                seen.setdefault(k, it)
    return list(seen.values())


def build(key: str, anchor: dt.date, out: Path) -> dict:
    mon, sun = week_bounds(anchor)
    now = dt.datetime.now(KST)
    log = {"calls": [], "excluded": {}}

    def excl(reason: str, it: dict):
        log["excluded"].setdefault(reason, []).append(it.get("onbidCltrNm"))

    raw = collect_listings(key, mon, sun, log)
    cands = []
    for it in raw:
        kind = kind_of(it)
        if not kind:
            continue
        end = ymd(it.get("cltrBidEndDt"))
        if not end or not (mon <= end <= sun):
            excl("입찰 마감이 대상 주 밖", it)
            continue
        if str(it.get("alcYn") or "").upper() == "Y":
            excl("지분 물건", it)
            continue
        if str(it.get("batcBidYn") or "").upper() == "Y":
            excl("일괄입찰", it)
            continue
        apsl, low = num(it.get("apslEvlAmt")), num(it.get("lowstBidPrcIndctCont"))
        if not apsl or not low:
            excl("감정가·최저가 없음(비공개 포함)", it)
            continue
        cands.append((kind, it, apsl, low))

    cache = out / "cache"
    items_out = []
    for kind, it, apsl, low in cands:
        try:
            loc = locate(it, key, cache)
        except ApiError as e:  # 법정동코드 조회 실패는 그 물건만 시세 비교 없음으로 둔다
            loc = None
            log["calls"].append({"api": "법정동코드", "error": str(e)[:200]})
        items_out.append({
            "id": f"{it.get('cltrMngNo')}|{it.get('pbctCdtnNo')}",
            "cltrMngNo": it.get("cltrMngNo"), "pbctCdtnNo": it.get("pbctCdtnNo"),
            "onbidCltrno": it.get("onbidCltrno"),
            "name": it.get("onbidCltrNm"), "kind": "아파트" if kind == "apt" else "오피스텔",
            "sido": it.get("lctnSdnm"), "sgg": it.get("lctnSggnm"), "emd": it.get("lctnEmdNm"),
            "loc": loc,
            "area_m2": num(it.get("bldSqms")), "prpt": it.get("prptDivNm"), "org": it.get("orgNm"),
            "apsl_won": int(apsl), "lowest_won": int(low),
            "apsl_txt": won_txt(apsl), "lowest_txt": won_txt(low),
            "lowest_to_apsl_pct": round(low / apsl * 100, 1),
            "fail_count": int(num(it.get("usbdNft")) or 0),  # 이번 공고 안의 유찰 횟수(이전 공고 회차는 포함 안 됨)
            "bid_start": it.get("cltrBidBgngDt"), "bid_end": it.get("cltrBidEndDt"),
            "pvct": it.get("pvctTrgtYn"), "handover": it.get("evcRsbyTrgtCont"),
            "thumb": it.get("thnlImgUrlAdr"),
            "market": None,
        })
    state = MarketState(key, cache, now.date())
    for rec in items_out:
        attach_market(rec, state)
    log["calls"] += state.log

    result = {
        "week": {"label": f"{mon.isocalendar().year}-w{mon.isocalendar().week:02d}",
                 "start": mon.isoformat(), "end": sun.isoformat()},
        "collected_at": now.isoformat(timespec="minutes"),
        "scope": {"sido": SIDO, "kinds": ["아파트", "오피스텔"], "dspsMthod": "매각"},
        "market_sources": state.summary(),
        "counts": {
            "listed_raw": len(raw), "candidates": len(cands),
            "excluded": {k: len(v) for k, v in log["excluded"].items()},
        },
        "all": items_out,
        "last_week": last_week(key, mon, log),
        "log": log["calls"],
        "sources": [
            "한국자산관리공사 온비드 부동산 물건목록 조회서비스(공공데이터포털)",
            "한국자산관리공사 온비드 물건 입찰결과목록 조회서비스(공공데이터포털)",
            "국토교통부 아파트·오피스텔 매매 실거래가 자료(공공데이터포털)",
        ],
    }
    rerank(result, state)
    return result


def rerank(d: dict, state: "MarketState") -> None:
    """시세가 붙은 결과로 TOP·별도 목록·매칭 건수를 다시 계산한다(build와 --enrich가 같이 쓴다)."""
    items = d["all"]
    ok = [r for r in items if r["lowest_to_apsl_pct"] >= TOP_MIN_APSL_PCT]
    with_mkt = sorted([r for r in ok if r["market"]],
                      key=lambda r: (r["market"]["lowest_to_market_pct"], -r["fail_count"]))
    # 같은 물건(물건관리번호)이 한 주에 여러 회차(예: 오전 회차 유찰 → 오후 회차)로 나오면 순위에는 한 번만:
    # 가장 낮은 회차를 남기고 나머지는 other_rounds에 적는다(글에 '같은 주 다른 회차'로 표시).
    seen = {}
    for r in with_mkt:
        k = r.get("cltrMngNo") or r["id"]
        if k in seen:
            seen[k].setdefault("other_rounds", []).append(
                {"lowest_txt": r["lowest_txt"], "bid_start": r.get("bid_start"), "bid_end": r.get("bid_end")})
        else:
            r.pop("other_rounds", None)
            seen[k] = r
    with_mkt = list(seen.values())
    d["top"] = with_mkt[:TOP_N]
    d["top_by_kind"] = {k: [r for r in with_mkt if r["kind"] == k][:TOP_PER_KIND] for k in KINDS}
    d["no_market_failed2plus"] = sorted([r for r in ok if not r["market"] and r["fail_count"] >= 2],
                                        key=lambda r: r["lowest_to_apsl_pct"])[:EXTRA_N]
    # 감정가의 50% 미만: 낙찰자가 떠안는 부담(임차인 보증금 등)이 있을 가능성이 커 순위에 넣지 않는다. 글에는 가격만.
    deep = sorted([r for r in items if r["lowest_to_apsl_pct"] < TOP_MIN_APSL_PCT],
                  key=lambda r: (r["lowest_to_apsl_pct"], -r["fail_count"]))
    d["deep_discount"] = deep[:DEEP_N]
    d["counts"]["deep_discount_total"] = len(deep)
    d["rules"] = {"top_min_lowest_to_apsl_pct": TOP_MIN_APSL_PCT, "top_n": TOP_N, "top_per_kind": TOP_PER_KIND}
    d["counts"]["by_kind"] = {k: {"candidates": sum(1 for r in items if r["kind"] == k),
                                  "ranked": sum(1 for r in with_mkt if r["kind"] == k)} for k in KINDS}
    n = len(with_mkt)
    d["counts"]["market_matched"] = n
    d["counts"]["match_rate_pct"] = round(n / len(items) * 100, 1) if items else None
    d["market_sources"] = state.summary()


def enrich(path: Path, key: str) -> dict:
    """저장된 주간 JSON에 시세만 다시 붙인다. GitHub에서 KB·실거래에 접속하지 못한 주에 월요일 작업 환경에서 실행."""
    d = json.loads(path.read_text("utf-8"))
    state = MarketState(key, path.parent / "cache", dt.datetime.now(KST).date())
    for r in d["all"]:
        attach_market(r, state)
    rerank(d, state)
    d["enriched_at"] = dt.datetime.now(KST).isoformat(timespec="minutes")
    d.setdefault("log", []).extend(state.log)
    path.write_text(json.dumps(d, ensure_ascii=False, indent=1), "utf-8")
    return d


def last_week(key: str, mon: dt.date, log: dict) -> dict:
    """대상 주 바로 앞 주(월~일)의 개찰 결과. 목요일 밤에 돌리면 그 주 월~목 개찰분까지 들어온다.
    물건 입찰결과목록 API 권한이 없으면 사유만 남긴다."""
    pm, ps = mon - dt.timedelta(days=7), mon - dt.timedelta(days=1)
    rows = []
    try:
        for sido in SIDO:
            params = {"cltrTypeCd": "0001", "prptDivCd": PRPT_ALL, "dspsMthodCd": "0001", "lctnSdnm": sido,
                      "opbdDtStart": pm.strftime("%Y%m%d"), "opbdDtEnd": ps.strftime("%Y%m%d")}
            got = _paged_json(ONBID_RESULT, params, key, f"입찰결과 {sido}")
            log["calls"].append({"api": "입찰결과", "sido": sido, "rows": len(got)})
            rows += [r for r in got if kind_of(r)]
    except ApiError as e:
        return {"available": False, "reason": str(e)[:300], "start": pm.isoformat(), "end": ps.isoformat()}
    cnt = {v: 0 for v in STAT_NAMES.values()}
    rates = []
    sold = []
    for r in rows:
        name = STAT_NAMES.get(str(r.get("pbctStatCd")))
        if name:
            cnt[name] += 1
        if name == "낙찰":
            rate = num(r.get("apslPrcCtrsScfbPrcRto"))
            if rate is not None:
                rates.append(rate)
            sold.append({"id": f"{r.get('cltrMngNo')}|{r.get('pbctCdtnNo')}", "name": r.get("onbidCltrNm"),
                         "won": int(num(r.get("scfbAmt")) or 0), "to_apsl_pct": rate,
                         "valid_bidders": r.get("vldBddrNope")})
    return {"available": True, "start": pm.isoformat(), "end": ps.isoformat(), "counts": cnt,
            "median_win_to_apsl_pct": round(statistics.median(rates), 1) if rates else None,
            "sold": sold}


def probe(key: str, out: Path):
    """API마다 1페이지 원본을 저장한다(필드 이름이 명세와 같은지 확인용)."""
    out.mkdir(parents=True, exist_ok=True)
    today = dt.datetime.now(KST).date()
    mon, sun = week_bounds(today + dt.timedelta(days=7))
    tests = {
        "onbid-list": (ONBID_LIST, {"prptDivCd": PRPT_ALL, "pvctTrgtYn": "N", "lctnSdnm": "서울특별시",
                                    "bidPrdYmdStart": mon.strftime("%Y%m%d"), "bidPrdYmdEnd": sun.strftime("%Y%m%d"),
                                    "pageNo": 1, "numOfRows": 5, "resultType": "json"}),
        "onbid-result": (ONBID_RESULT, {"cltrTypeCd": "0001", "prptDivCd": PRPT_ALL,
                                        "opbdDtStart": (mon - dt.timedelta(days=14)).strftime("%Y%m%d"),
                                        "opbdDtEnd": (mon - dt.timedelta(days=8)).strftime("%Y%m%d"),
                                        "pageNo": 1, "numOfRows": 5, "resultType": "json"}),
        "stan-region": (STAN_REGION, {"pageNo": 1, "numOfRows": 5, "type": "json", "locatadd_nm": "서울특별시 용산구"}),
        "rtms-apt": (RTMS["apt"], {"LAWD_CD": "11680", "DEAL_YMD": months_back(today, 2)[1], "pageNo": 1, "numOfRows": 5}),
        "rtms-apt-dev": ("https://apis.data.go.kr/1613000/RTMSDataSvcAptTradeDev/getRTMSDataSvcAptTradeDev",
                         {"LAWD_CD": "11680", "DEAL_YMD": months_back(today, 2)[1], "pageNo": 1, "numOfRows": 5}),
        "rtms-apt-min": (RTMS["apt"], {"LAWD_CD": "11680", "DEAL_YMD": months_back(today, 2)[1]}),
        "rtms-offi": (RTMS["offi"], {"LAWD_CD": "11680", "DEAL_YMD": months_back(today, 2)[1], "pageNo": 1, "numOfRows": 5}),
    }
    try:
        kb, _ = _kb()
        r = kb.search("한강로2가 420")
        (out / "probe-kb.txt").write_text(json.dumps(r, ensure_ascii=False), "utf-8")
        print("kb:", r[:2])
    except Exception as e:  # noqa: BLE001
        (out / "probe-kb.txt").write_text(f"실패 {e}", "utf-8")
        print("kb: 실패", e)
    for name, (url, params) in tests.items():
        try:
            raw = _get(url, params, key)
            (out / f"probe-{name}.txt").write_bytes(raw[:20000])
            print(f"{name}: {len(raw)} bytes · {raw[:160]!r}")
        except ApiError as e:
            print(f"{name}: 실패 {e}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--week", help="이 날짜(YYYY-MM-DD)가 속한 주. 없으면 지금+4일이 속한 주(목요일 밤 실행 → 다음 주)")
    ap.add_argument("--out", default=str(HERE / "data"))
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--enrich", help="저장된 주간 JSON 경로. 시세만 다시 붙인다(KB는 키 없이 동작)")
    ap.add_argument("--rerank", help="저장된 주간 JSON 경로. 순위 규칙만 다시 적용한다(네트워크 없음, 규칙을 바꾼 뒤 옛 JSON에 쓴다)")
    a = ap.parse_args()
    key = os.environ.get("DATA_GO_KR_KEY", "").strip()
    if a.enrich:
        d = enrich(Path(a.enrich), key)
        c = d["counts"]
        print(f"{a.enrich}: 시세 매칭 {c['market_matched']}건({c['match_rate_pct']}%), TOP {len(d['top'])}건, 소스 {d['market_sources']}")
        return
    if a.rerank:
        f = Path(a.rerank)
        d = json.loads(f.read_text("utf-8"))

        class _Keep:
            def summary(self):
                return d.get("market_sources")
        rerank(d, _Keep())
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), "utf-8")
        print(f"{f}: 순위 다시 계산 — " + ", ".join(f"{k} {len(v)}건" for k, v in d["top_by_kind"].items()))
        return
    if not key:
        sys.exit("DATA_GO_KR_KEY 환경변수가 없습니다.")
    out = Path(a.out)
    if a.probe:
        probe(key, out)
        return
    # 목요일 23시 실행 → 다음 주(월~일). 수요일 17시 마감·목요일 개찰이 끝난 뒤라 이번 주 결과도 함께 잡힌다.
    # 금요일 아침 글 → 독자가 주말에 공고문·감정평가서를 보고 월요일 14시 입찰 시작에 맞춘다(Paul 2026.12.1).
    # +4일 기준이라 예약이 하루쯤 늦어도(금·토 실행) 같은 다음 주를 잡는다.
    anchor = dt.date.fromisoformat(a.week) if a.week else (dt.datetime.now(KST) + dt.timedelta(days=4)).date()
    res = build(key, anchor, out)
    out.mkdir(parents=True, exist_ok=True)
    f = out / f"{res['week']['label']}.json"
    f.write_text(json.dumps(res, ensure_ascii=False, indent=1), "utf-8")
    (out / "latest.json").write_text(json.dumps({"file": f.name, "week": res["week"]}, ensure_ascii=False), "utf-8")
    c = res["counts"]
    print(f"{f.name}: 후보 {c['candidates']}건, 시세 매칭 {c['market_matched']}건({c['match_rate_pct']}%), TOP {len(res['top'])}건, 소스 {res['market_sources']}")


if __name__ == "__main__":
    main()
