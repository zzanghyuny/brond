# -*- coding: utf-8 -*-
"""도시이야기 6편 카트만두 지도 데이터.
- 서울: 충칭 편 geo.json에서 복사
- kmc: 카트만두 메트로폴리탄시 경계(OSM Nominatim relation), valley3: 카트만두·랄릿푸르·박타푸르 3개 군(OSM) 합집합
- floor: 분지 바닥(옛 호수 자리) — Copernicus DEM 30m(N27E085)에서 해발 1,450m 아래로 시내와 이어진 땅을 윤곽으로 딴 개략도
- bagmati: 바그마티강(OSM relation 4815251)을 분지 창으로 자른 것 + 비슈누마티강(OSM way)
- 산 꼭짓점: DEM 창 안 최고점(시바푸리·풀초키·찬드라기리·나가르코트·나가르준)
원본: /home/claude/work/ep6/nom_raw.json(Nominatim 결과), /home/claude/media/geo/dem_n27e085.tif"""
import json
import numpy as np, tifffile
from shapely.geometry import shape, mapping, Polygon, box, MultiLineString
from shapely.ops import unary_union, linemerge
from skimage import measure
from scipy import ndimage

EPD = '/home/claude/brond/scripts/dosi/ep6-kathmandu/'
seoul = json.load(open('/home/claude/brond/scripts/dosi/ep2-chongqing/geo.json'))['seoul']
N = json.load(open('/home/claude/work/ep6/nom_raw.json'))
def rel(key, kind='boundary'):
    for x in N[key]:
        if x.get('class') == kind and x['geojson']['type'] in ('Polygon', 'MultiPolygon', 'LineString', 'MultiLineString'): return shape(x['geojson'])
kmc = rel('kmc').simplify(0.0004)
valley3 = unary_union([rel('d_ktm'), rel('d_lal'), rel('d_bkt')]).buffer(0).simplify(0.002)

# 분지 바닥(DEM)
a = tifffile.imread('/home/claude/media/geo/dem_n27e085.tif')
LAT1, LAT0, LON0, LON1 = 27.83, 27.57, 85.17, 85.56
r0, r1 = int((28 - LAT1) * 3600), int((28 - LAT0) * 3600); c0, c1 = int((LON0 - 85) * 3600), int((LON1 - 85) * 3600)
sub = a[r0:r1, c0:c1]
low = ndimage.binary_opening(sub < 1450, iterations=2)
lab, _ = ndimage.label(low)
cr, cc = int((LAT1 - 27.7045) * 3600), int((85.3070 - LON0) * 3600)
mask = ndimage.binary_fill_holes(lab == lab[cr, cc])
mask = ndimage.binary_closing(mask, iterations=4)
cs = measure.find_contours(mask.astype(float), 0.5)
ring = max(cs, key=len)
floor = Polygon([(LON0 + c / 3600, LAT1 - r / 3600) for r, c in ring]).buffer(0).simplify(0.0025)
if floor.geom_type == 'MultiPolygon': floor = max(floor.geoms, key=lambda p: p.area)

# 강
win = box(85.17, 27.55, 85.55, 27.84)
bag = None
for x in N['bagmati3']:
    if x.get('osm_id') == 4815251: bag = shape(x['geojson']).intersection(win)
bishnu = unary_union([shape(x['geojson']) for x in N['bishnu2'] if x['geojson']['type'] == 'LineString'])
rivers = unary_union([bag, bishnu]).simplify(0.0006)

P = dict(
    icn=dict(lon=126.44, lat=37.46), ktm=dict(lon=85.3591, lat=27.6966),      # 인천공항, 트리부반 국제공항
    kathmandu=dict(lon=85.3240, lat=27.7090),
    swayambhu=dict(lon=85.2904, lat=27.7149),   # 스와얌부나트
    durbar=dict(lon=85.3070, lat=27.7045),      # 카트만두 더르바르 광장(바산타푸르)
    bhaktapur=dict(lon=85.4285, lat=27.6722),   # 박타푸르 더르바르 광장
    patan=dict(lon=85.3253, lat=27.6727),       # 파탄 더르바르 광장
    singha=dict(lon=85.3245, lat=27.6983),      # 싱하 더르바르
    thamel=dict(lon=85.3110, lat=27.7154),      # 타멜
    boudha=dict(lon=85.3620, lat=27.7215),      # 보우더나트
    dharahara=dict(lon=85.3121, lat=27.7006),   # 다라하라
    chobhar=dict(lon=85.2955, lat=27.6625),     # 초바르 협곡(바그마티강 출구)
    ringroad=dict(lon=85.3494, lat=27.6789),    # 링로드 코테스워르
    p_shivapuri=dict(lon=85.385, lat=27.8122, h=2730), p_phulchoki=dict(lon=85.4069, lat=27.5708, h=2762),
    p_chandragiri=dict(lon=85.2056, lat=27.6661, h=2552), p_nagarkot=dict(lon=85.52, lat=27.6922, h=2161), p_nagarjun=dict(lon=85.2594, lat=27.7453, h=2105),
)
km2 = lambda g: g.area * (111.32 * np.cos(np.radians(27.7))) * 110.57
json.dump(dict(seoul=seoul, kmc=mapping(kmc), valley3=mapping(valley3), floor=mapping(floor), rivers=mapping(rivers), places=P,
               mm_texts=[]), open(EPD + 'geo.json', 'w'))
print('kmc', round(km2(kmc)), 'valley3', round(km2(valley3)), 'floor', round(km2(floor)), 'rivers', rivers.geom_type)

# 지형 음영(지형 지도 배경) — Copernicus DEM, 북서쪽 빛. 작업 폴더에만 만든다(저장소에 넣지 않음)
from PIL import Image
RB = (85.0, 27.40, 86.0, 28.0)
q = a[int((28 - RB[3]) * 3600):int((28 - RB[1]) * 3600):2, int((RB[0] - 85) * 3600):int((RB[2] - 85) * 3600):2].astype(float)
dy, dx = np.gradient(q, 2 * 30.9, 2 * 27.4)
slope = np.arctan(1.6 * np.hypot(dx, dy)); aspect = np.arctan2(-dx, dy)
az, alt = np.radians(315), np.radians(40)
hs = np.clip(np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect), 0, 1)
hi = np.clip((q - 1300) / 1500, 0, 1)                          # 높을수록 조금 밝게(산이 분지를 두른 모양이 보이게)
v = 18 + 70 * hs * (0.45 + 0.55 * hi)
rgbimg = np.stack([v * 1.0, v * 0.98, v * 0.93, np.full_like(v, 255)], -1).clip(0, 255).astype(np.uint8)
Image.fromarray(rgbimg, 'RGBA').save('/home/claude/work/ep6/hillshade.png')
print('hillshade', rgbimg.shape)
