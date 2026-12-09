# -*- coding: utf-8 -*-
"""도시이야기 No.014 모나코 지도 데이터.
- seoul: 충칭 편 geo.json에서 복사
- db: 모나코 국경(OSM Nominatim) ∩ 지금의 해안선(Mapbox Streets v8 물 레이어, zoom 15). 자체 제작 개략도(공식 2.08㎢).
- land_city: 넓은 상자(7.38~7.46, 43.715~43.765) 육지
원본: /home/claude/work/ep14/(monaco.json, land_mc.json)"""
import json, math
from shapely.geometry import shape, mapping, Polygon
W = '/home/claude/work/ep14/'; EPD = '/home/claude/brond/scripts/dosi/ep14-monaco/'
seoul = json.load(open('/home/claude/brond/scripts/dosi/ep2-chongqing/geo.json'))['seoul']
land = shape(json.load(open(W + 'land_mc.json'))).buffer(0)
city = shape(json.load(open(W + 'monaco.json'))).buffer(0)
db = city.intersection(land).buffer(0)
if db.geom_type == 'MultiPolygon':
    db = max(db.geoms, key=lambda p: p.area)
db = Polygon(db.exterior)
P = dict(icn=dict(lon=126.44, lat=37.46), cdg=dict(lon=2.5479, lat=49.0097), nce=dict(lon=7.2159, lat=43.6584),
         rock=dict(lon=7.4206, lat=43.7311),        # 모나코빌(바위 위 옛 마을)
         gare=dict(lon=7.4197, lat=43.7384),        # 모나코 기차역(1999년 지하)
         casino=dict(lon=7.4275, lat=43.7393),      # 몬테카를로 카지노
         fontvieille=dict(lon=7.4165, lat=43.7287), # 퐁비에유(1966~1973 바다를 메운 땅)
         mareterra=dict(lon=7.4335, lat=43.7448),   # 마레테라(2024, 6ha)
         odeon=dict(lon=7.4390, lat=43.7470),       # 오데옹 타워
         monaco=dict(lon=7.4246, lat=43.7384))
def gc(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
c = math.cos(math.radians(43.74)); k2 = lambda g: g.area * 111.32 * c * 110.57
print('db km2', round(k2(db), 2), '| ICN→CDG km', round(gc(P['icn'], P['cdg'])), '| CDG→NCE', round(gc(P['cdg'], P['nce'])), '| ICN→NCE', round(gc(P['icn'], P['nce'])))
json.dump(dict(seoul=seoul, db=mapping(db.simplify(0.00003)), land_city=mapping(land.simplify(0.00003)), places=P), open(EPD + 'geo.json', 'w'))
