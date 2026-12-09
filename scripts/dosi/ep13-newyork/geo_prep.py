# -*- coding: utf-8 -*-
"""도시이야기 No.013 뉴욕(맨해튼) 지도 데이터.
- seoul: 충칭 편 geo.json에서 복사(서울 605㎢ 비교용)
- db: 맨해튼 행정 경계(OSM Nominatim) ∩ 지금의 해안선(Mapbox Streets v8 물 레이어). 자체 제작 개략도(공식 육지 59.1㎢).
- land_city: 넓은 상자(-74.10~-73.86, 40.66~40.90) 육지 — 미니맵·확대 지도
원본: /home/claude/work/ep13/(manhattan.json, land_ny.json)"""
import json, math
from shapely.geometry import shape, mapping, Polygon
W = '/home/claude/work/ep13/'; EPD = '/home/claude/brond/scripts/dosi/ep13-newyork/'
seoul = json.load(open('/home/claude/brond/scripts/dosi/ep2-chongqing/geo.json'))['seoul']
land = shape(json.load(open(W + 'land_ny.json'))).buffer(0)
city = shape(json.load(open(W + 'manhattan.json'))).buffer(0)
db = city.intersection(land).buffer(0)
if db.geom_type == 'MultiPolygon':
    db = max(db.geoms, key=lambda p: p.area)
db = Polygon(db.exterior)
P = dict(icn=dict(lon=126.44, lat=37.46), jfk=dict(lon=-73.7781, lat=40.6413), jfk360=dict(lon=286.2219, lat=40.6413),
         equitable=dict(lon=-74.0110, lat=40.7085),   # 에퀴터블 빌딩(120 Broadway, 1915)
         woolworth=dict(lon=-74.0083, lat=40.7124),   # 울워스 빌딩(1913)
         esb=dict(lon=-73.9857, lat=40.7484),         # 엠파이어 스테이트 빌딩(1931)
         w57=dict(lon=-73.9775, lat=40.7647),         # 111 웨스트 57번가(2021)
         cpark=dict(lon=-73.9665, lat=40.7812),       # 센트럴파크
         newyork=dict(lon=-73.97, lat=40.76))
def gc(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
c = math.cos(math.radians(40.78)); k2 = lambda g: g.area * 111.32 * c * 110.57
print('db km2', round(k2(db), 1), '| ICN→JFK km', round(gc(P['icn'], P['jfk'])))
json.dump(dict(seoul=seoul, db=mapping(db.simplify(0.0002)), land_city=mapping(land.simplify(0.0002)), places=P), open(EPD + 'geo.json', 'w'))
