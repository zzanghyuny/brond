#!/usr/bin/env python3
"""collect.py 오프라인 테스트: API 응답을 가짜로 바꿔 파싱·매칭·계산만 확인한다.
python3 scripts/gongmae/test_collect.py
"""
import datetime as dt
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import collect as C  # noqa: E402

MON = dt.date(2026, 12, 7)

LIST = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 4, "items": {"item": [
    # 1) 아파트, 시세 매칭(같은 지번·면적), 최저가 4억 / 시세 중앙값 6억
    {"cltrMngNo": "A1", "pbctCdtnNo": 1, "onbidCltrNm": "서울특별시 노원구 상계동 123 ○○아파트 101동 1001호",
     "cltrUsgLclsCtgrNm": "토지/건물", "cltrUsgMclsCtgrNm": "주거용건물", "cltrUsgSclsCtgrNm": "아파트",
     "lctnSdnm": "서울특별시", "lctnSggnm": "노원구", "lctnEmdNm": "상계동", "ltnoPnu": "1135010500101230000",
     "bldSqms": "84.97", "apslEvlAmt": "700000000", "lowstBidPrcIndctCont": "400,000,000", "usbdNft": "3",
     "cltrBidBgngDt": "202612070900", "cltrBidEndDt": "202612091700", "alcYn": "N", "batcBidYn": "N"},
    # 2) 지분 물건 → 제외
    {"cltrMngNo": "A2", "pbctCdtnNo": 1, "onbidCltrNm": "지분 아파트", "cltrUsgSclsCtgrNm": "아파트",
     "ltnoPnu": "1135010500101230000", "bldSqms": "84", "apslEvlAmt": "1", "lowstBidPrcIndctCont": "1",
     "cltrBidEndDt": "202612091700", "alcYn": "Y"},
    # 3) 오피스텔, 시세 없음, 유찰 2회 → 별도 목록
    {"cltrMngNo": "B1", "pbctCdtnNo": 2, "onbidCltrNm": "경기도 수원시 ○○오피스텔 5층", "cltrUsgSclsCtgrNm": "오피스텔",
     "lctnSdnm": "경기도", "ltnoPnu": "4111110100100010002", "bldSqms": "30", "apslEvlAmt": "200000000",
     "lowstBidPrcIndctCont": "140000000", "usbdNft": "2", "cltrBidEndDt": "202612101700", "alcYn": "N"},
    # 5) PNU 없음 → 물건명 주소 '한강로2가 420' + 법정동코드 API로 매칭
    {"cltrMngNo": "C1", "pbctCdtnNo": 3, "onbidCltrNm": "서울시 용산구 한강로2가 420 용산푸르지오써밋 102동 1101호",
     "cltrUsgSclsCtgrNm": "아파트", "lctnSdnm": "서울특별시", "lctnSggnm": "용산구", "lctnEmdNm": "한강로2가",
     "ltnoPnu": None, "bldSqms": 59.9, "apslEvlAmt": 1000000000, "lowstBidPrcIndctCont": "900000000", "usbdNft": 0,
     "cltrBidEndDt": "202612111700", "alcYn": "N", "batcBidYn": "N"},
    # 6) 유찰 11회, 감정가의 3% → 순위 제외, '많이 유찰된 물건'으로
    {"cltrMngNo": "D1", "pbctCdtnNo": 4, "onbidCltrNm": "서울특별시 노원구 상계동 123 ○○아파트 102동 101호",
     "cltrUsgSclsCtgrNm": "아파트", "lctnSdnm": "서울특별시", "lctnEmdNm": "상계동", "ltnoPnu": "1135010500101230000",
     "bldSqms": "84.9", "apslEvlAmt": "700000000", "lowstBidPrcIndctCont": "21000000", "usbdNft": "11",
     "cltrBidEndDt": "202612091700", "alcYn": "N"},
    # 4) 최저가 비공개 → 제외
    {"cltrMngNo": "B2", "pbctCdtnNo": 1, "onbidCltrNm": "비공개 아파트", "cltrUsgSclsCtgrNm": "아파트",
     "ltnoPnu": "1135010500101230000", "bldSqms": "59", "apslEvlAmt": "500000000", "lowstBidPrcIndctCont": "비공개",
     "cltrBidEndDt": "202612101700", "alcYn": "N"},
]}}}}

RESULT = {"header": {"resultCode": "00"}, "body": {"totalCount": 2, "items": {"item": [
    {"cltrMngNo": "Z1", "pbctCdtnNo": 1, "onbidCltrNm": "낙찰 아파트", "cltrUsgSclsCtgrNm": "아파트",
     "pbctStatCd": "0010", "scfbAmt": "510000000", "apslPrcCtrsScfbPrcRto": "85.0", "vldBddrNope": "4"},
    {"cltrMngNo": "Z2", "pbctCdtnNo": 1, "onbidCltrNm": "유찰 오피스텔", "cltrUsgSclsCtgrNm": "오피스텔", "pbctStatCd": "0011"},
]}}}


def rtms_xml(kind, rows, umd="상계동", sgg="11350"):
    nm = "aptNm" if kind == "apt" else "offiNm"
    items = "".join(
        f"<item><sggCd>{sgg}</sggCd><umdNm>{umd}</umdNm><{nm}>○○</{nm}><jibun>{j}</jibun>"
        f"<excluUseAr>{a}</excluUseAr><dealYear>2026</dealYear><dealMonth>{m}</dealMonth><dealDay>3</dealDay>"
        f"<dealAmount>{amt}</dealAmount><cdealType>{c}</cdealType></item>" for j, a, m, amt, c in rows)
    return f"<response><header><resultCode>000</resultCode></header><body><items>{items}</items><totalCount>{len(rows)}</totalCount></body></response>".encode()


def fake_get(url, params, key, tries=3):
    if "OnbidRlstListSrvc2" in url:
        if params.get("lctnSdnm") == "서울특별시" and params.get("pvctTrgtYn") == "N" and params["pageNo"] == 1:
            return json.dumps(LIST).encode()
        return json.dumps({"response": {"header": {"resultCode": "00"}, "body": {"totalCount": 0, "items": ""}}}).encode()
    if "OnbidCltrBidRsltListSrvc2" in url:
        if params.get("lctnSdnm") == "서울특별시":
            return json.dumps(RESULT).encode()
        return json.dumps({"header": {"resultCode": "00"}, "body": {"totalCount": 0, "items": []}}).encode()
    if "StanReginCd" in url:
        assert params["locatadd_nm"] == "서울특별시 용산구", params
        return json.dumps({"StanReginCd": [{"head": [{"totalCount": 2}, {"RESULT": {"resultCode": "INFO-0"}}]},
                           {"row": [{"region_cd": "1117000000", "locatadd_nm": "서울특별시 용산구"},
                                    {"region_cd": "1117012900", "locatadd_nm": "서울특별시 용산구 한강로2가"}]}]}).encode()
    if "RTMSDataSvcAptTrade" in url and params["LAWD_CD"] == "11170" and params["DEAL_YMD"] == "202611":
        return rtms_xml("apt", [("420", "59.8", 11, "120,000", ""), ("420", "59.9", 10, "118,000", "")], umd="한강로2가", sgg="11170")
    if "RTMSDataSvcAptTrade" in url and params["LAWD_CD"] == "11350" and params["DEAL_YMD"] == "202611":
        return rtms_xml("apt", [("123", "84.97", 11, "60,000", ""), ("123", "84.5", 11, "62,000", ""),
                                ("123", "84.9", 11, "58,000", ""), ("123", "84.9", 11, "99,000", "O"),  # 해제 → 제외
                                ("123", "59.9", 11, "45,000", ""), ("124", "84.9", 11, "70,000", "")])
    return rtms_xml("apt", [])


class FakeKB:
    """KB: '한강로2가 420' 검색 → 주소가 같은 단지 1곳 + 이름만 비슷한 다른 주소 단지 1곳."""
    @staticmethod
    def search(w):
        return [("999", "용산푸르지오써밋(다른필지)", "서울특별시 용산구 한강로2가 421"),
                ("29655", "용산푸르지오써밋", "서울특별시 용산구 한강로2가 420")]


class FakeKD:
    @staticmethod
    def types(no):
        assert no == "29655", no
        return [(1, "59.97", "80.1", 10), (2, "84.9", "112.0", 20)]

    @staticmethod
    def sise(no, seq):
        assert seq == 1
        return [(59.97, 125000, 124000.0, "20261127")]


def main():
    C._get = fake_get
    # 1) KB에 접속하지 못하는 경우 → 국토부 실거래로 보완
    C._kb = lambda: (_ for _ in ()).throw(RuntimeError("kb 접속 불가"))
    with tempfile.TemporaryDirectory() as d:
        res = C.build("TEST", MON, Path(d))
    c = res["counts"]
    assert res["week"]["start"] == "2026-12-07" and res["week"]["end"] == "2026-12-13", res["week"]
    assert c["candidates"] == 4, c
    assert [r["cltrMngNo"] for r in res["deep_discount"]] == ["D1"] and c["deep_discount_total"] == 1, res["deep_discount"]
    assert c["excluded"] == {"지분 물건": 1, "감정가·최저가 없음(비공개 포함)": 1}, c["excluded"]
    top = res["top"]
    assert [r["cltrMngNo"] for r in top] == ["A1", "C1"], top
    tbk = res["top_by_kind"]
    assert sum(len(v) for v in tbk.values()) == len(top) and all(r["kind"] == k for k, v in tbk.items() for r in v), tbk
    c1 = top[1]["market"]
    assert c1["matched_by"] == "물건명 주소" and c1["deals"] == 2 and c1["median_won"] == 1_190_000_000, c1
    assert res["market_sources"]["kb_reachable"] is False and res["market_sources"]["matched"]["실거래"] == 3
    # 2) KB 접속 가능 → 주소가 정확히 같은 단지의 같은 면적 일반거래가 사용, 다른 필지는 무시
    C._kb = lambda: (FakeKB, FakeKD)
    st = C.MarketState("K", Path(tempfile.mkdtemp()), MON)
    kbm = C.kb_market(dict(res["top"][1]), st)
    assert kbm and kbm["kb_no"] == "29655" and kbm["median_won"] == 1_250_000_000 and kbm["median_txt"] == "12억 5,000만", kbm
    assert kbm["lowest_to_market_pct"] == 72.0 and kbm["as_of"] == "20261127", kbm
    # 3) --enrich: 저장된 JSON에 KB 시세를 다시 붙이면 C1은 KB, A1은 실거래 유지
    with tempfile.TemporaryDirectory() as d3:
        f = Path(d3) / "w.json"
        f.write_text(json.dumps(res, ensure_ascii=False), "utf-8")
        e = C.enrich(f, "K")
        src = {r["cltrMngNo"]: r["market"]["source"] for r in e["top"]}
        assert src == {"A1": "국토부 실거래 중앙값", "C1": "KB 일반거래가"}, src
    assert top[0]["market"]["matched_by"] == "PNU"
    m = top[0]["market"]
    assert m["deals"] == 3 and m["median_won"] == 600_000_000, m
    assert m["lowest_to_market_pct"] == 66.7, m
    assert top[0]["lowest_to_apsl_pct"] == 57.1, top[0]
    assert [r["cltrMngNo"] for r in res["no_market_failed2plus"]] == ["B1"]
    lw = res["last_week"]
    assert lw["available"] and lw["counts"] == {"낙찰": 1, "유찰": 1, "취소": 0} and lw["median_win_to_apsl_pct"] == 85.0, lw
    assert C.pnu_parts("1135010500201230004") == {"sgg": "11350", "bjd": "1135010500", "jibun": "산123-4"}
    assert C.norm_jibun("0123-0000") == "123" and C.norm_jibun("123-04") == "123-4"
    assert C.jibun_from_name("경기도 화성시 봉담읍 와우리 12-3 ○○아파트", "봉담읍") == "12-3"
    assert C.jibun_from_name("서울시 강서구 마곡동 대지 801-1", "마곡동") is None  # 지번이 바로 뒤가 아니면 추측하지 않음
    # 게이트웨이 오류 XML은 0건이 아니라 오류로
    C._get = lambda *a, **k: b"<OpenAPI_ServiceResponse><cmmMsgHeader><errMsg>HTTP_ERROR</errMsg><returnReasonCode>04</returnReasonCode></cmmMsgHeader></OpenAPI_ServiceResponse>"
    try:
        with tempfile.TemporaryDirectory() as d2:
            C.rtms_month("apt", "11170", "202611", "K", Path(d2), True)
        raise AssertionError("오류를 잡지 못함")
    except C.ApiError:
        pass
    print("OK: 후보 4 · 제외 2 · TOP 2(PNU 매칭 1, 주소 매칭 1) · 감정가 50% 미만 1건 순위 제외 · 별도 목록 1 · 지난주 낙찰 1/유찰 1 · 게이트웨이 오류 감지")


if __name__ == "__main__":
    main()
