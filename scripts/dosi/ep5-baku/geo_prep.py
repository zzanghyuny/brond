# -*- coding: utf-8 -*-
"""도시이야기 5편 바쿠 지도 데이터: 서울(충칭 편에서 복사), 바쿠시 경계, 장소 좌표(OSM Nominatim·위키백과 좌표).
바쿠시 경계: OSM Nominatim으로 12개 구(rayon) 경계를 받아 합친 것(baku_osm.json, 바다 포함)을 Natural Earth 육지와 겹쳐 본토만 남겼다(약 2,185㎢ ≈ 공식 2,140㎢).
Natural Earth admin1 'Bakı'는 모양이 거칠어 쓰지 않는다."""
import json
from shapely.geometry import shape, mapping
GEO = '/home/claude/media/geo/'
seoul = json.load(open('/home/claude/brond/scripts/dosi/ep2-chongqing/geo.json'))['seoul']
fs = json.load(open(GEO + 'ne_admin1.geojson'))['features']
from shapely.geometry import box
from shapely.ops import unary_union
u = shape(json.load(open('/home/claude/brond/scripts/dosi/ep5-baku/baku_osm.json'))); win = box(*u.bounds)
land = unary_union([shape(f['geometry']).intersection(win) for f in json.load(open(GEO + 'ne_land10.geojson'))['features'] if shape(f['geometry']).intersects(win)])
baku = max(u.intersection(land).buffer(0).geoms, key=lambda p: p.area).simplify(0.003)   # 본토 부분(작은 섬 제외)
P = dict(
    icn=dict(lon=126.44, lat=37.46), dxb=dict(lon=55.36, lat=25.25), ist=dict(lon=28.75, lat=41.26), gyd=dict(lon=50.047, lat=40.467),
    baku=dict(lon=49.867, lat=40.377),
    icheri=dict(lon=49.8355, lat=40.3664),          # 이체리셰헤르(옛 성벽 도시)
    boomtown=dict(lon=49.8460, lat=40.3770),        # 석유 붐 시가지(니자미 거리 일대)
    blackcity=dict(lon=49.889, lat=40.383),         # 블랙 시티 → 화이트 시티(위키백과 좌표)
    mikro=dict(lon=49.818, lat=40.412),             # 소련 미크로라이온(3·4 미크로라이온, Nominatim)
    flame=dict(lon=49.8263, lat=40.3596),           # 플레임 타워
    oilrocks=dict(lon=50.858, lat=40.236),          # 네프트 다슐라르(오일 록스)
)
# 시내 해안선: Natural Earth는 바쿠 만 모양이 거칠어, OSM natural=coastline(Overpass, 2026.11.29 Chrome에서 받아 단순화)을 이어 붙여 육지 면을 만든다
from shapely.geometry import LineString, Point
from shapely.ops import linemerge, split
coast = linemerge([LineString(w) for w in json.load(open('/home/claude/brond/scripts/dosi/ep5-baku/coast_osm.json'))])
land_city = [p for p in split(box(49.70, 40.28, 50.00, 40.47), coast).geoms if p.contains(Point(49.85, 40.42))][0].simplify(0.0002)
json.dump(dict(seoul=seoul, baku=mapping(baku), places=P, land_city=mapping(land_city), mm_texts=[['바쿠 만', 49.86, 40.345], ['카스피해', 50.6, 40.2]]), open('/home/claude/brond/scripts/dosi/ep5-baku/geo.json', 'w'))
print('ok', round(baku.area * 111.32 * 0.7615 * 110.57))
