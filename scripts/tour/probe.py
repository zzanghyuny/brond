"""관광공사 사진 목록(메타데이터)만 받는다. 키는 환경변수, 출력·저장하지 않는다."""
import json, os, time, urllib.parse, urllib.request
key = os.environ["DATA_GO_KR_KEY"].strip()
def get(k):
    q = dict(serviceKey=key, MobileOS="ETC", MobileApp="brandongsan", _type="json", numOfRows=1000, pageNo=1, arrange="A", keyword=k)
    for n in range(5):
        try:
            with urllib.request.urlopen("https://apis.data.go.kr/B551011/PhotoGalleryService1/gallerySearchList1?" + urllib.parse.urlencode(q), timeout=40) as r:
                x = json.loads(r.read())["response"]["body"]["items"]
                x = x["item"] if x else []
                return x if isinstance(x, list) else [x]
        except Exception as e: print(k, type(e).__name__); time.sleep(4)
    return None
out = {}
for k, full in {"서초":"서초구","강남":"강남구","용산":"용산구","과천":"과천시","송파":"송파구","성남":"성남시","분당":"성남시","성동":"성동구","성수":"성동구","서울 중구":"중구","명동":"중구","을지로":"중구","마포":"마포구","종로":"종로구","광화문":"종로구","이천":"이천시","울산":"북구","울산 북구":"북구"}.items():
    xs = get(k)
    if xs is None: out[k] = "실패"; continue
    ok = [x for x in xs if full in (x.get("galPhotographyLocation") or "")]
    out[k] = [[x["galTitle"], x["galWebImageUrl"], x["galPhotographyLocation"], x["galPhotographer"], x["galPhotographyMonth"], x["galSearchKeyword"][:90]] for x in ok]
    print(k, len(ok))
json.dump(out, open("scripts/tour/list.json", "w"), ensure_ascii=False)
