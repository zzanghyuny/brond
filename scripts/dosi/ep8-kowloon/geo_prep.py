# -*- coding: utf-8 -*-
"""도시이야기 No.008 구룡성채 지도 데이터.
- 서울: 충칭 편 geo.json에서 복사
- kwc: 구룡성채 공원(옛 성채 자리) — OSM relation 1650915 (공원 3.1ha, 옛 성채 2.6ha)
- hk: 홍콩 경계 — OSM relation 913110
- land_city: 구룡 일대 육지(Mapbox Streets v8 water 레이어로 만든 바다의 여집합 — 지금의 해안선, 옛 카이탁 활주로 포함)
- runway: 옛 카이탁 활주로 13/31(1975~1998, 3,390m, 진북 134°) — 크루즈 터미널 끝에서 거꾸로 그은 브동산 자체 제작 개략선
- approach: 13번 활주로 착륙 경로(체커보드 언덕에서 오른쪽으로 꺾어 내려앉는 길) — 개략선, 실제 항로와 다름
원본: /home/claude/work/ep8/nom_raw.json, /home/claude/work/ep8/land_kowloon.json"""
import json, math
import numpy as np
from shapely.geometry import shape, mapping, LineString

EPD = '/home/claude/brond/scripts/dosi/ep8-kowloon/'
W8 = '/home/claude/work/ep8/'
seoul = json.load(open('/home/claude/brond/scripts/dosi/ep2-chongqing/geo.json'))['seoul']
N = json.load(open(W8 + 'nom_raw.json'))
def rel(key, oid=None):
    for x in N[key]:
        if oid and x.get('osm_id') != oid: continue
        if x['geojson']['type'] in ('Polygon', 'MultiPolygon', 'LineString', 'MultiLineString'): return shape(x['geojson'])
kwc = rel('kwcp', 1650915).buffer(0)
hk = rel('hk', 913110).buffer(0).simplify(0.002)
land = shape(json.load(open(W8 + 'land_kowloon.json'))).buffer(0).simplify(0.0002)

# 활주로: 남동쪽 끝(크루즈 터미널 끝) → 북서쪽 3,390m, 진북 314°
se = (114.2155, 22.3045); L = 3390; brg = math.radians(314)
dn, de = L * math.cos(brg), L * math.sin(brg)
nw = (se[0] + de / (111320 * math.cos(math.radians(22.315))), se[1] + dn / 110574)
runway_line = LineString([se, nw])
runway = runway_line.buffer(0.00045, cap_style=2)          # 폭은 그림에서 보이게 조금 넓혔다
def ext(k_km):   # 활주로 중심선을 북서쪽으로 늘인 점
    return (nw[0] - k_km * 1000 * math.sin(math.radians(134)) / (111320 * math.cos(math.radians(22.33))),
            nw[1] + k_km * 1000 * math.cos(math.radians(134)) * -1 / 110574)
f1, f2 = ext(1.0), ext(1.9)
approach = LineString([(114.120, 22.3395), (114.150, 22.3390), (114.168, 22.3385), (f2[0] - 0.004, f2[1] + 0.0012), f2, f1, nw])

P = dict(
    icn=dict(lon=126.44, lat=37.46), hkg=dict(lon=113.918, lat=22.308),
    kwc=dict(lon=114.1903, lat=22.3321),            # 구룡성채(지금 공원) 가운데
    yamen=dict(lon=114.1902, lat=22.3324),          # 옛 관청(아문) 건물
    southgate=dict(lon=114.1903, lat=22.3312),      # 남문 터
    kaitak=dict(lon=round(nw[0], 5), lat=round(nw[1], 5)),   # 옛 13번 활주로 북서쪽 끝
    runway_mid=dict(lon=round((se[0] + nw[0]) / 2, 5), lat=round((se[1] + nw[1]) / 2, 5)),
    cruise=dict(lon=114.2133, lat=22.3062),         # 카이탁 크루즈 터미널(옛 활주로 끝)
    checker=dict(lon=114.1795, lat=22.3348),        # 체커보드 언덕(구룡자이 공원)
    lionrock=dict(lon=114.1870, lat=22.3524),       # 사자산
    shamian=dict(lon=113.2440, lat=23.1070),        # 광저우 사몐섬(옛 영국 영사관 자리)
    guangzhou=dict(lon=113.2644, lat=23.1291),
    hongkong=dict(lon=114.17, lat=22.30),
)
km = lambda a, b: math.hypot((a['lon'] - b['lon']) * 111.32 * math.cos(math.radians(22.33)), (a['lat'] - b['lat']) * 110.57)
print('kwc ha', round(kwc.area * (111320 * math.cos(math.radians(22.33))) * 110574 / 1e4, 2),
      '| runway NW end', [round(v, 5) for v in nw], '| kwc→runway end km', round(km(P['kwc'], P['kaitak']), 2),
      '| kwc→checker km', round(km(P['kwc'], P['checker']), 2), '| hk→shamian km', round(km(P['kwc'], P['shamian']), 1))
# 인천→홍콩 대권 거리
def gc(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
print('ICN→HKG km', round(gc(P['icn'], P['hkg'])))
kw_gz = LineString([(P['kwc']['lon'], P['kwc']['lat']), (113.80, 22.75), (P['shamian']['lon'], P['shamian']['lat'])])
json.dump(dict(seoul=seoul, kw_gz=mapping(kw_gz), kwc=mapping(kwc), hk=mapping(hk), land_city=mapping(land), runway=mapping(runway), runway_line=mapping(runway_line),
               approach=mapping(approach), places=P,
               mm_texts=[('구룡만', 114.200, 22.306), ('빅토리아 항', 114.175, 22.292)]), open(EPD + 'geo.json', 'w'))
