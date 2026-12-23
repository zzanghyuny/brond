"""한국관광공사 사진·동영상 API 접속 시험. 키는 환경변수 DATA_GO_KR_KEY, 출력·저장하지 않는다."""
import json, os, sys, urllib.parse, urllib.request, urllib.error
from pathlib import Path
key = os.environ.get("DATA_GO_KR_KEY", "").strip()
if not key: sys.exit("키 없음")
B = "https://apis.data.go.kr/B551011/"
def call(path, **p):
    q = dict(serviceKey=key, MobileOS="ETC", MobileApp="brandongsan", _type="json", numOfRows=5, pageNo=1); q.update(p)
    try:
        with urllib.request.urlopen(B + path + "?" + urllib.parse.urlencode(q), timeout=12) as r:
            c, t = r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e: c, t = e.code, e.read().decode("utf-8", "replace")
    except Exception as e: c, t = 0, type(e).__name__ + ' ' + str(e)[:80]
    t = t.replace(key, "***").replace(urllib.parse.quote(key, safe=""), "***")
    try: j = json.loads(t)
    except Exception: j = None
    return c, t, j
out = {}
import time
_t = time.time()
try:
    with urllib.request.urlopen("https://apis.data.go.kr/1613000/RTMSDataSvcAptTrade/getRTMSDataSvcAptTrade?" + urllib.parse.urlencode(dict(serviceKey=key, LAWD_CD="11650", DEAL_YMD="202611", numOfRows=1, pageNo=1)), timeout=12) as r: out["비교:국토부 실거래가"] = {"http": r.status}
except Exception as e: out["비교:국토부 실거래가"] = {"http": 0, "raw": type(e).__name__ + " " + str(e)[:80]}
print(out, round(time.time() - _t, 1))
def rec(name, r):
    c, t, j = r
    try: b = j["response"]["body"]; out[name] = {"http": c, "total": b.get("totalCount"), "items": b.get("items")}
    except Exception: out[name] = {"http": c, "raw": t[:300]}
    print(name, c, out[name].get("total"), out[name].get("raw", "")[:160])
for op in ("gallerySearchList1", "gallerySearchList"):
    rec("photo/" + op, call("PhotoGalleryService1/" + op, keyword="서초", arrange="A"))
photo = next((o for o in ("gallerySearchList1", "gallerySearchList") if out["photo/" + o].get("total") is not None), None)
if photo:
    for k in "용산 과천 영암 고흥 구리".split():
        rec("photo:" + k, call("PhotoGalleryService1/" + photo, keyword=k, arrange="A"))
for op in ("videoList", "videoInfoList", "videoBasedList", "videoSyncList", "getVideoList", "videoSearchList", "ldongCode", "lclsSystmCode", "videoList1", "videoDetail"):
    rec("video/" + op, call("VideoService/" + op))
Path("scripts/tour/probe-result.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
