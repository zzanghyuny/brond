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


def main():
    C._get = fake_get
    with tempfile.TemporaryDirectory() as d:
        res = C.build("TEST", MON, Path(d))
    c = res["counts"]
    assert res["week"]["start"] == "2026-12-07" and res["week"]["end"] == "2026-12-13", res["week"]
    assert c["candidates"] == 3, c
    assert c["excluded"] == {"지분 물건": 1, "감정가·최저가 없음(비공개 포함)": 1}, c["excluded"]
    top = res["top"]
    assert [r["cltrMngNo"] for r in top] == ["A1", "C1"], top
    c1 = top[1]["market"]
    assert c1["matched_by"] == "물건명 주소" and c1["deals"] == 2 and c1["median_won"] == 1_190_000_000, c1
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
    print("OK: 후보 3 · 제외 2 · TOP 2(PNU 매칭 1, 주소 매칭 1) · 별도 목록 1 · 지난주 낙찰 1/유찰 1 · 게이트웨이 오류 감지")


if __name__ == "__main__":
    main()
