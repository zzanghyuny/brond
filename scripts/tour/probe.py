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
CT = {"서초":"서초구","강남":"강남구","종로":"종로구","용산":"용산구","영등포":"영등포구","과천":"과천시","성남":"성남시","용인":"용인시","화성":"화성시","영암":"영암군","옹진":"옹진군","고흥":"고흥군","예천":"예천군","수원":"수원시","구리":"구리시"}
out["사진"] = {}; out["영상"] = {}
for k, full in CT.items():
    xs = items(call("PhotoGalleryService1/gallerySearchList1", keyword=k, arrange="A", numOfRows=1000)[2])
    ok = [x for x in xs if full in (x.get("galPhotographyLocation") or "")]
    out["사진"][full] = {"검색": len(xs), "촬영지 일치": len(ok), "예": [x["galTitle"] for x in ok[:12]]}
c, t, j = call("VideoService/videoList", numOfRows=1100)
vs = items(j)
out["영상 원본 예"] = vs[:2]
for full in CT.values(): 
    m = [x for x in vs if full in json.dumps(x, ensure_ascii=False)]
    out["영상"][full] = len(m)
out["영상 수신"] = len(vs)
urls = [v for x in vs[:3] for v in x.values() if isinstance(v, str) and v.startswith("http")]
out["파일"] = {u: head(u) for u in urls[:6] + ["https://tong.visitkorea.or.kr/cms2/website/52/3042952.jpg"]}
Path("scripts/tour/probe-result2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print("완료")
