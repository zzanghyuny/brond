# -*- coding: utf-8 -*-
"""도시이야기 No.007 라스베이거스 지도 데이터.
- 서울: 충칭 편 geo.json에서 복사
- lv(라스베이거스시)·paradise(파라다이스, 스트립이 있는 비법인 타운)·nlv·henderson·boulder(볼더시티)·valley(골짜기 시가지 = 시 3곳 + 주변 CDP 7곳 합집합) — OSM Nominatim 경계
- mead(미드호, OSM relation 1275469), lvwash(라스베이거스 워시, OSM relation 9392151), strip(OSM 'Las Vegas Strip' 관광 구역)
- colorado: Natural Earth 강을 창으로 자른 것
- pipe: 취수구(세들 섬) → 골짜기 개략 물길(브동산 자체 제작, 실제 관로와 다름)
원본: /home/claude/work/ep7/nom_raw.json, Copernicus DEM 30m 타일 4장(/home/claude/media/geo/dem_N3[56]_00_W11[56]_00.tif)"""
import json
import numpy as np, tifffile
from shapely.geometry import shape, mapping, box, LineString
from shapely.ops import unary_union

EPD = '/home/claude/brond/scripts/dosi/ep7-las-vegas/'
W7 = '/home/claude/work/ep7/'
seoul = json.load(open('/home/claude/brond/scripts/dosi/ep2-chongqing/geo.json'))['seoul']
N = json.load(open(W7 + 'nom_raw.json'))
def rel(key, oid=None):
    for x in N[key]:
        if oid and x.get('osm_id') != oid: continue
        if x['geojson']['type'] in ('Polygon', 'MultiPolygon', 'LineString', 'MultiLineString'): return shape(x['geojson'])
lv = rel('lv', 170117).buffer(0); paradise = rel('paradise', 170053).buffer(0)
nlv = rel('nlv', 170118).buffer(0); hen = rel('henderson', 170116).buffer(0); boulder = rel('boulder', 170002).buffer(0)
cdps = [rel(k) for k in ('winchester', 'springvalley', 'enterprise', 'sunrise', 'whitney', 'summerlin')]
valley = unary_union([lv, nlv, hen, paradise] + [c.buffer(0) for c in cdps]).buffer(0.002).buffer(-0.002)
# 시가지 합집합에서 동떨어진 조각(헨더슨 남쪽 끝 등)은 남겨 두되 단순화
valley = valley.simplify(0.0015)
mead = rel('mead', 1275469).buffer(0).simplify(0.002)
lvwash = rel('lvwash', 9392151).simplify(0.0008)
strip = rel('strip').simplify(0.0005)

rv = json.load(open('/home/claude/media/geo/ne_rivers10.geojson'))
win = box(-116.2, 34.6, -113.8, 37.0)
colorado = unary_union([shape(f['geometry']) for f in rv['features'] if (f['properties'].get('name') or '') == 'Colorado' and shape(f['geometry']).bounds[2] < -100]).intersection(win)

P = dict(
    icn=dict(lon=126.44, lat=37.46), las=dict(lon=-115.1537, lat=36.0840), las360=dict(lon=-115.1537 + 360, lat=36.0840),
    lasvegas=dict(lon=-115.1484, lat=36.1674),
    springs=dict(lon=-115.1886, lat=36.1714),      # 스프링스 프리저브(옛 샘 자리, 라스베이거스 크리크 수원)
    fremont=dict(lon=-115.1437, lat=36.1708),      # 프리몬트 스트리트(1905년 철도 마을 중심)
    hoover=dict(lon=-114.7377, lat=36.0160),       # 후버 댐
    boulder=dict(lon=-114.8324, lat=35.9786),      # 볼더시티
    strip=dict(lon=-115.1728, lat=36.1147),        # 스트립 가운데
    sahara=dict(lon=-115.1563, lat=36.1446),       # 사하라 애비뉴(시 경계와 스트립이 만나는 곳)
    intake=dict(lon=-114.7960, lat=36.0660),       # 세들 섬 취수구(미드호)
    wash=dict(lon=-114.9300, lat=36.1180),         # 라스베이거스 워시 하류
    wetlands=dict(lon=-115.0290, lat=36.1070),     # 클라크 카운티 웨트랜즈 파크
    edge=dict(lon=-115.2850, lat=36.0050),         # 마운틴스 엣지(시가지 남서쪽 끝, 연방 땅과 맞닿음)
    p_charleston=dict(lon=-115.6956, lat=36.2716, h=3632),   # 찰스턴산
)
pipe = LineString([(P['intake']['lon'], P['intake']['lat']), (-114.90, 36.03), (-115.02, 36.05), (-115.12, 36.12)])

km2 = lambda g: g.area * (111.32 * np.cos(np.radians(36.15))) * 110.57
json.dump(dict(seoul=seoul, lv=mapping(lv), paradise=mapping(paradise), nlv=mapping(nlv), henderson=mapping(hen), boulder=mapping(boulder),
               valley=mapping(valley), mead=mapping(mead), lvwash=mapping(lvwash), strip=mapping(strip), colorado=mapping(colorado),
               pipe=mapping(pipe), places=P, mm_texts=[]), open(EPD + 'geo.json', 'w'))
print('lv', round(km2(lv)), 'paradise', round(km2(paradise)), 'valley', round(km2(valley)), 'mead', round(km2(mead)), 'colorado', colorado.geom_type)

# 지형 음영(지형 지도 배경) — Copernicus DEM 4장, 북서쪽 빛. 작업 폴더에만 만든다(저장소에 넣지 않음)
from PIL import Image
G = '/home/claude/media/geo/dem_'
t = lambda la, lo: tifffile.imread(f'{G}N{la}_00_W{lo}_00.tif')
a = np.vstack([np.hstack([t(36, 116), t(36, 115)]), np.hstack([t(35, 116), t(35, 115)])])   # 북36~37 / 남35~36, 서116~114
RB = (-116.0, 35.0, -114.0, 37.0)
q = a[::3, ::3].astype(float)
dy, dx = np.gradient(q, 3 * 30.9, 3 * 25.0)
slope = np.arctan(1.5 * np.hypot(dx, dy)); aspect = np.arctan2(-dx, dy)
az, alt = np.radians(315), np.radians(40)
hs = np.clip(np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect), 0, 1)
hi = np.clip((q - 500) / 2600, 0, 1)
v = 18 + 72 * hs * (0.45 + 0.55 * hi)
img = np.stack([v * 1.0, v * 0.97, v * 0.90, np.full_like(v, 255)], -1).clip(0, 255).astype(np.uint8)
Image.fromarray(img, 'RGBA').save(W7 + 'hillshade.png')
print('hillshade', img.shape, 'max elev', int(a.max()))
