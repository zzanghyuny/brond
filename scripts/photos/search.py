# -*- coding: utf-8 -*-
"""한국관광공사 관광사진갤러리(공공누리 1유형) 검색 — GitHub Actions 전용(키는 Secrets DATA_GO_KR_KEY).
사용: KEYWORDS="세종,전주" python3 scripts/photos/search.py out.json  → photo-data 브랜치에 저장(photos.yml)."""
import os, sys, json, time, urllib.parse, urllib.request
KEY = os.environ['DATA_GO_KR_KEY'].strip(); KEY = urllib.parse.unquote(KEY)
out = {}
for q in [x.strip() for x in os.environ['KEYWORDS'].split(',') if x.strip()]:
    u = 'https://apis.data.go.kr/B551011/PhotoGalleryService1/gallerySearchList1?' + urllib.parse.urlencode(dict(serviceKey=KEY, numOfRows=60, pageNo=1, MobileOS='ETC', MobileApp='brond', arrange='A', _type='json', keyword=q))
    for k in range(4):
        try:
            d = json.loads(urllib.request.urlopen(u, timeout=40).read()); it = d['response']['body']['items']; it = it['item'] if it else []
            out[q] = [dict(t=i.get('galTitle'), u=i.get('galWebImageUrl'), loc=i.get('galPhotographyLocation'), by=i.get('galPhotographer'), ym=i.get('galPhotographyMonth'), kw=i.get('galSearchKeyword')) for i in it]
            print(q, len(out[q])); break
        except Exception as e:
            print(q, 'retry', type(e).__name__); time.sleep(4)
json.dump(out, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
