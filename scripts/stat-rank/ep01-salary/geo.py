"""시·군·구 색 지도(전국)와 수도권 순위 지도. 경계: 통계청 센서스 경계 2018(southkorea-maps), 구가 있는 시는 합침, 군위는 대구로."""
import json, math, pickle
from shapely.geometry import shape, box
from shapely.ops import unary_union
SD={'11':'서울','21':'부산','22':'대구','23':'인천','24':'광주','25':'대전','26':'울산','29':'세종','31':'경기','32':'강원','33':'충북','34':'충남','35':'전북','36':'전남','37':'경북','38':'경남','39':'제주'}
R={(s['sido'],s['name']):s for s in json.load(open('data/rank2025.json'))}
G={}
for f in json.load(open('geo/muni.json'))['features']:
    c,n=f['properties']['code'],f['properties']['name']; sd=SD[c[:2]]
    if sd=='세종': n='세종시'
    if '시' in n[:-1] and n.endswith('구') and len(n)>4: n=n[:n.index('시')+1]
    if n=='군위군': sd='대구'
    if (sd,n)==('인천','남구'): n='미추홀구'
    G.setdefault((sd,n),[]).append(shape(f['geometry']).buffer(0))
print(len(G),'지도에만',set(G)-set(R),'표에만',set(R)-set(G))
k=math.cos(math.radians(36.3)); out={}
for key,gs in G.items():
    g=unary_union(gs).simplify(0.0012)
    out[key]=[[(x*k,y) for x,y in p.exterior.coords] for p in (g.geoms if g.geom_type=='MultiPolygon' else [g]) if p.area>0.00004]
pickle.dump(out,open('geo/poly.pkl','wb'))
