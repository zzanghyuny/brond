# -*- coding: utf-8 -*-
"""도시이야기 No.010 두바이 지도 데이터.
- 서울: 충칭 편 geo.json에서 복사
- db: 두바이 땅 = Mapbox Streets v8 물 레이어로 만든 지금의 해안선(zoom 11) ∩ OSM 두바이 토후국 경계(relation 4479752, polygons.openstreetmap.fr) — 간척 섬 포함
- palm·world: 지금의 해안선(zoom 12)에서 팜 주메이라·더 월드 자리만 떼어 낸 것
- land_city: 두바이 해안 일대 육지(지금의 해안선, zoom 12)
원본: /home/claude/work/ep10/(osm_dubai_4479752.json, land_db.json, land_dbw.json)"""
import json, math
from shapely.geometry import shape, mapping, box, Polygon, MultiPolygon
EPD = '/home/claude/brond/scripts/dosi/ep10-dubai/'; W10 = '/home/claude/work/ep10/'
seoul = json.load(open('/home/claude/brond/scripts/dosi/ep2-chongqing/geo.json'))['seoul']
landw = shape(json.load(open(W10 + 'land_dbw.json'))).buffer(0)
land = shape(json.load(open(W10 + 'land_db.json'))).buffer(0)
dub = shape(json.load(open(W10 + 'osm_dubai_4479752.json'))).buffer(0)
db = landw.intersection(dub).buffer(0)
if db.geom_type == 'MultiPolygon':
    db = MultiPolygon([p for p in db.geoms if p.area > 2e-5])
# 안쪽 작은 구멍(인공 호수·물길)은 메운다 — 서울과 넓이를 견주는 그림이라 윤곽만 깔끔하게
fill = lambda p: Polygon(p.exterior, [h for h in p.interiors if Polygon(h).area > 4e-4])
db = MultiPolygon([fill(p) for p in db.geoms]) if db.geom_type == 'MultiPolygon' else fill(db)
# 팜 주메이라: 해안선(주메이라 해변)보다 바다 쪽만. 해안선은 (55.118,25.090)→(55.178,25.132) 쯤
sea_side = Polygon([(55.090, 25.095), (55.118, 25.0905), (55.178, 25.1315), (55.17, 25.16), (55.09, 25.16)])
palm = land.intersection(sea_side).buffer(0)
world = land.intersection(box(55.125, 25.19, 55.205, 25.262)).buffer(0)
P = dict(icn=dict(lon=126.44, lat=37.46), dxb=dict(lon=55.364, lat=25.253),
         creek=dict(lon=55.309, lat=25.249),        # 두바이 크릭(옛 포구 물길, 알 시프·데이라 사이)
         portrashid=dict(lon=55.276, lat=25.268),   # 라시드항(1972)
         jebelali=dict(lon=55.030, lat=25.010),     # 제벨알리항(1979)
         palm=dict(lon=55.138, lat=25.117),         # 팜 주메이라(2001 착공)
         world=dict(lon=55.170, lat=25.225),        # 더 월드(2003 착공)
         burj=dict(lon=55.2741, lat=25.1971),       # 부르즈 할리파(2010)
         dubai=dict(lon=55.27, lat=25.20))
def gc(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
c = math.cos(math.radians(25.1)); k2 = lambda g: g.area * 111.32 * c * 110.57
km = lambda a, b: math.hypot((a['lon'] - b['lon']) * 111.32 * c, (a['lat'] - b['lat']) * 110.57)
print('db km2 (polygon)', round(k2(db)), '| palm km2', round(k2(palm), 1), '| world km2', round(k2(world), 1),
      '| ICN→DXB km', round(gc(P['icn'], P['dxb'])), '| creek→jebelali km', round(km(P['creek'], P['jebelali'])))
json.dump(dict(seoul=seoul, db=mapping(db.simplify(0.0006)), land_city=mapping(land.simplify(0.0002)),
               palm=mapping(palm.simplify(0.00005)), world=mapping(world.simplify(0.00005)), places=P,
               mm_texts=[('페르시아만', 55.08, 25.30)]), open(EPD + 'geo.json', 'w'))
