# -*- coding: utf-8 -*-
"""도시이야기 No.011 도쿄 지도 데이터.
- seoul: 충칭 편 geo.json에서 복사 (서울 605㎢ 비교용)
- db: 23구 행정 경계(OSM Nominatim) ∩ 지금의 해안선(Mapbox Streets v8 물 레이어) → 약 600㎢ 윤곽(공식 627.51㎢). 자체 제작 개략도.
- land_city: 같은 경계를 넓은 상자(139.40~140.05, 35.40~35.92)로 잘라 미니맵 육지
- places: 장소 좌표(OSM·공개 지도 기준 근사, 자체 제작 개략도)
원본: /home/claude/work/ep11/(wards.json, land_tk.json)"""
import json, math
from shapely.geometry import shape, mapping, box, Polygon, MultiPolygon
from shapely.ops import unary_union
W = '/home/claude/work/ep11/'; EPD = '/home/claude/brond/scripts/dosi/ep11-tokyo/'
seoul = json.load(open('/home/claude/brond/scripts/dosi/ep2-chongqing/geo.json'))['seoul']
wards = json.load(open(W + 'wards.json'))   # Nominatim(OSM) 23구 행정 경계
u = unary_union([shape(v).buffer(0) for v in wards.values()]).buffer(0)
land = shape(json.load(open(W + 'land_tk.json'))).buffer(0)   # Mapbox Streets v8 물 레이어로 만든 지금의 해안선(zoom 12)
db = u.intersection(land).buffer(0)
if db.geom_type == 'MultiPolygon':
    db = MultiPolygon([p for p in db.geoms if p.area > 2e-5])
fill = lambda p: Polygon(p.exterior, [h for h in p.interiors if Polygon(h).area > 4e-4])
db = MultiPolygon([fill(p) for p in db.geoms]) if db.geom_type == 'MultiPolygon' else fill(db)
city = land
P = dict(icn=dict(lon=126.44, lat=37.46), tyo=dict(lon=139.7671, lat=35.6812),
         aoyama=dict(lon=139.7185, lat=35.6666),   # 청산 도준카이 아파트(1927~, 2003년 철거)
         roppongi=dict(lon=139.7292, lat=35.6604), # 롯폰기 힐즈(2003)
         fukagawa=dict(lon=139.7968, lat=35.6714), # 후카가와 일대(1945 대공습 피해)
         honjo=dict(lon=139.8003, lat=35.6965),    # 혼조 피복창 터(1923 화재 참사)
         shinjuku=dict(lon=139.7006, lat=35.6896), # 신주쿠
         shibuya=dict(lon=139.7016, lat=35.6580),
         sumida=dict(lon=139.805, lat=35.700),     # 스미다강 일대(1923·1945 화재)
         marunouchi=dict(lon=139.764, lat=35.684), # 마루노우치(도쿄역 앞)
         suginami=dict(lon=139.640, lat=35.700),   # 스기나미 주택가
         tokyo=dict(lon=139.69, lat=35.69))
def gc(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
c = math.cos(math.radians(35.68)); k2 = lambda gg: gg.area * 111.32 * c * 110.57
print('db km2 (approx)', round(k2(db)), '| ICN→TYO km', round(gc(P['icn'], P['tyo'])))
json.dump(dict(seoul=seoul, db=mapping(db.simplify(0.0005)), land_city=mapping(city.simplify(0.0002)),
               places=P), open(EPD + 'geo.json', 'w'))
