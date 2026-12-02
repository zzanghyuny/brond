# -*- coding: utf-8 -*-
"""도시이야기 No.009 싱가포르 지도 데이터.
- 서울: 충칭 편 geo.json에서 복사
- sg: 싱가포르 땅(Mapbox Streets v8 물 레이어로 만든 지금의 해안선 ∩ OSM 싱가포르 경계 relation 536780) — 간척지 포함
- toapayoh·queenstown·bukitmerah·tampines·punggol: OSM 계획구역 경계(Nominatim)
- land_city: 싱가포르·조호르 일대 육지(지금의 해안선)
원본: /home/claude/work/ep9/(nom_sg.json, nom_raw.json, nom_tp.json, land_sg.json)"""
import json, math
from shapely.geometry import shape, mapping, LineString
EPD = '/home/claude/brond/scripts/dosi/ep9-singapore/'; W9 = '/home/claude/work/ep9/'
seoul = json.load(open('/home/claude/brond/scripts/dosi/ep2-chongqing/geo.json'))['seoul']
land = shape(json.load(open(W9 + 'land_sg.json'))).buffer(0)
nsg = [x for x in json.load(open(W9 + 'nom_sg.json')) if x['osm_id'] == 536780][0]
sgb = shape(nsg['geojson']).buffer(0)
sg = land.intersection(sgb).buffer(0)
# 작은 조각(바위·부표 섬)은 버리고 본섬·큰 섬만
if sg.geom_type == 'MultiPolygon':
    from shapely.geometry import MultiPolygon
    sg = MultiPolygon([p for p in sg.geoms if p.area > 2e-6])
N = json.load(open(W9 + 'nom_raw.json')); N['toapayoh'] = json.load(open(W9 + 'nom_tp.json'))
def area(k): return [shape(x['geojson']).buffer(0) for x in N[k] if x['geojson']['type'] in ('Polygon', 'MultiPolygon')][0].simplify(0.0002)
P = dict(icn=dict(lon=126.44, lat=37.46), sin=dict(lon=103.989, lat=1.364),
         bhs=dict(lon=103.8289, lat=1.2881),        # 부킷호스위(1961년 화재 자리)
         stirling=dict(lon=103.8030, lat=1.2955),   # 퀸스타운 스털링로드 45·48·49동(1960년대 초기 HDB)
         toapayoh=dict(lon=103.8485, lat=1.3340),   # 토아파요(HDB 본사)
         tampines=dict(lon=103.9447, lat=1.3535),
         marina=dict(lon=103.8590, lat=1.2830),     # 마리나 베이(간척지)
         pinnacle=dict(lon=103.8415, lat=1.2765),   # 피너클앳덕스턴(50층 HDB)
         singapore=dict(lon=103.82, lat=1.35))
km = lambda a, b: math.hypot((a['lon'] - b['lon']) * 111.32 * math.cos(math.radians(a['lat'])), (a['lat'] - b['lat']) * 110.57)
def gc(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
c = math.cos(math.radians(1.35)); sg_km2 = sg.area * 111.32 * c * 110.57
print('sg km2 (polygon)', round(sg_km2), '| ICN→SIN km', round(gc(P['icn'], P['sin'])), '| bhs→toapayoh', round(km(P['bhs'], P['toapayoh']), 1))
json.dump(dict(seoul=seoul, sg=mapping(sg), land_city=mapping(land.simplify(0.0003)),
               toapayoh=mapping(area('toapayoh')), queenstown=mapping(area('queenstown')), bukitmerah=mapping(area('bukitmerah')),
               tampines=mapping(area('tampines')), punggol=mapping(area('punggol')), places=P,
               mm_texts=[('조호르 해협', 103.80, 1.455), ('싱가포르 해협', 103.95, 1.22)]), open(EPD + 'geo.json', 'w'))
