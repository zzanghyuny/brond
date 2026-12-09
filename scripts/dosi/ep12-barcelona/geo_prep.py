# -*- coding: utf-8 -*-
"""도시이야기 No.012 바르셀로나 지도 데이터.
- seoul: 충칭 편 geo.json에서 복사(서울 605㎢ 비교용)
- db: 바르셀로나 시 행정 경계(OSM Nominatim) ∩ 지금의 해안선(Mapbox Streets v8 물 레이어). 자체 제작 개략도(공식 101.4㎢).
- land_city: 넓은 상자(2.02~2.32, 41.28~41.50) 육지 — 미니맵·확대 지도
원본: /home/claude/work/ep12/(bcn.json, land_bc.json)"""
import json, math
from shapely.geometry import shape, mapping, Polygon, MultiPolygon
W = '/home/claude/work/ep12/'; EPD = '/home/claude/brond/scripts/dosi/ep12-barcelona/'
seoul = json.load(open('/home/claude/brond/scripts/dosi/ep2-chongqing/geo.json'))['seoul']
land = shape(json.load(open(W + 'land_bc.json'))).buffer(0)
city = shape(json.load(open(W + 'bcn.json'))).buffer(0)
db = city.intersection(land).buffer(0)
if db.geom_type == 'MultiPolygon':
    db = max(db.geoms, key=lambda p: p.area)
db = Polygon(db.exterior)

P = dict(icn=dict(lon=126.44, lat=37.46), bcn=dict(lon=2.0785, lat=41.2974),
         oldcity=dict(lon=2.1765, lat=41.3833),     # 고딕 지구(옛 성벽 안)
         pgracia=dict(lon=2.1649, lat=41.3917),     # 그라시아 거리(에이샴플라 한가운데)
         balmes=dict(lon=2.1566, lat=41.3930),      # 발메스 거리(옛 증기기차 길)
         santantoni=dict(lon=2.1617, lat=41.3784),  # 산안토니 시장 슈퍼블록
         consell=dict(lon=2.1580, lat=41.3848),     # 콘셀 데 센트 녹색 거리
         sagrada=dict(lon=2.1744, lat=41.4036),
         beach=dict(lon=2.1960, lat=41.3880),
         barcelona=dict(lon=2.165, lat=41.39))
def gc(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
c = math.cos(math.radians(41.39)); k2 = lambda g: g.area * 111.32 * c * 110.57
print('db km2', round(k2(db), 1), '| ICN→BCN km', round(gc(P['icn'], P['bcn'])))
json.dump(dict(seoul=seoul, db=mapping(db.simplify(0.0003)),
               land_city=mapping(land.simplify(0.0002)), places=P), open(EPD + 'geo.json', 'w'))
