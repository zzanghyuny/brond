"""한국관광공사 사진·동영상 API 접속 시험. 키는 환경변수 DATA_GO_KR_KEY, 출력·저장하지 않는다."""
import json, os, sys, urllib.parse, urllib.request, urllib.error
from pathlib import Path
key = os.environ.get("DATA_GO_KR_KEY", "").strip()
if not key: sys.exit("키 없음")
B = "https://apis.data.go.kr/B551011/"
def call(path, **p):
    q = dict(serviceKey=key, MobileOS="ETC", MobileApp="brandongsan", _type="json", numOfRows=5, pageNo=1); q.update(p)
    try:
        with urllib.request.urlopen(B + path + "?" + urllib.parse.urlencode(q), timeout=30) as r:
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
    with urllib.request.urlopen("https://apis.data.go.kr/1613000/RTMSDataSvcAptTrade/getRTMSDataSvcAptTrade?" + urllib.parse.urlencode(dict(serviceKey=key, LAWD_CD="11650", DEAL_YMD="202611", numOfRows=1, pageNo=1)), timeout=30) as r: out["비교:국토부 실거래가"] = {"http": r.status}
except Exception as e: out["비교:국토부 실거래가"] = {"http": 0, "raw": type(e).__name__ + " " + str(e)[:80]}
print(out, round(time.time() - _t, 1))
def rec(name, r):
    c, t, j = r
    try: b = j["response"]["body"]; out[name] = {"http": c, "total": b.get("totalCount"), "items": b.get("items")}
    except Exception: out[name] = {"http": c, "raw": t[:300]}
    print(name, c, out[name].get("total"), out[name].get("raw", "")[:160])

def items(j):
    try:
        x = j["response"]["body"]["items"]["item"]; return x if isinstance(x, list) else [x]
    except Exception: return []
def head(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=15) as r:
            return [r.status, r.headers.get("Content-Type"), r.headers.get("Content-Length")]
    except Exception as e: return [0, type(e).__name__, str(e)[:60]]

def retry(path, **p):
    for n in range(4):
        r = call(path, **p)
        if r[2] and "response" in r[2]: return r
        time.sleep(3)
    return r
out["사진"] = {}
for k, full in {"용산":"용산구","영암":"영암군","옹진":"옹진군","구리시":"구리시","평택":"평택시","부천":"부천시"}.items():
    c, t, j = retry("PhotoGalleryService1/gallerySearchList1", keyword=k, arrange="A", numOfRows=1000)
    xs = items(j); ok = [x for x in xs if full in (x.get("galPhotographyLocation") or "")]
    out["사진"][full] = {"http": c, "검색": len(xs), "일치": len(ok), "예": sorted({x["galTitle"] for x in ok})[:12]}
vs = items(retry("VideoService/videoList", numOfRows=1100)[2])
names = {}
sido = {x.get("lDongRegnCd") or x.get("code"): x for x in items(retry("VideoService/ldongCode", numOfRows=100)[2])}
out["코드 예"] = list(sido.values())[:2]
al = items(retry("VideoService/ldongCode", numOfRows=1000, lDongListYn="Y")[2])
out["코드 전체 예"] = al[:2]
cnt = {}
for x in vs: cnt.setdefault(x["lDongRegnCd"] + "-" + x["lDongSignguCd"], []).append(x["koTitle"])
out["영상 지역별"] = {k: [len(v), sorted(set(v))[:4]] for k, v in cnt.items()}
out["코드표"] = al
out["유형"] = {}
for x in vs: out["유형"][x["cpyrhtDivCd"]] = out["유형"].get(x["cpyrhtDivCd"], 0) + 1
out["상세"] = {}
cid = vs[0]["contentId"]
for op in ("videoDetailList", "videoDetailInfo", "videoInfo", "detailVideo", "videoDtl", "videoDetailCommon", "detailList", "videoFileList", "videoDetailInfoList", "videoView", "videoDetailView", "videoInfoDetail", "detailCommon", "videoDetail1", "videoInfoList", "videoBasedList"):
    c, t, j = call("VideoService/" + op, contentId=cid)
    out["상세"][op] = [c, t[:1500] if "NO_OPENAPI" not in t else "없음"]
Path("scripts/tour/probe-result3.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
