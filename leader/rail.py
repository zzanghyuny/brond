#!/usr/bin/env python3
"""지하철 노선·역을 지도 좌표로 — script.json의 lines/sta를 채운다.
  python3 rail.py <작업폴더> <osm.json…>   (script.json의 "rail": {"노선 정규식": {c, open, dir}}, "stations": {역: {open, dx, dy, al}})"""
import json,math,re,sys
def merc(lon,lat,z): s=512*2**z; return (lon+180)/360*s,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*s
d=sys.argv[1]; G=json.load(open(d+'/d.json'))['geo']; O=merc(G['lon'],G['lat'],G['z']); S=json.load(open(d+'/script.json'))
xy=lambda a,b:(round((merc(a,b,G['z'])[0]-O[0])*2+540,1),round((merc(a,b,G['z'])[1]-O[1])*2+505,1)); E={}
for f in sys.argv[2:]:
    for e in json.load(open(f))['elements']: E[(e['type'],e['id'])]=e
L=[]
for pat,o in S.get('rail',{}).items():
    p=''.join('M'+'L'.join('%s %s'%xy(q['lon'],q['lat']) for q in e['geometry']) for e in E.values() if e['type']=='way' and re.search(pat,e['tags'].get('name') or '') and not e['tags'].get('service') and e['tags'].get('railway') in('subway','light_rail','rail') and not (o.get('not') and re.search(o['not'],e['tags']['name'])))
    print(pat,len(p)); p and L.append({**o,'p':p})
T=[];seen=set()
for e in E.values():
    n=re.sub(r'\(.*','',e.get('tags',{}).get('name') or '')
    if e['type']=='node' and e['tags'].get('railway')=='station' and n in S.get('stations',{}) and n not in seen:
        x,y=xy(e['lon'],e['lat']); seen.add(n)
        if 20<x<1060 and 20<y<990: T.append({'n':n,'x':x,'y':y,**S['stations'][n]})
S['lines'],S['sta']=L,T; json.dump(S,open(d+'/script.json','w'),ensure_ascii=False,indent=1); print([(t['n'],t['x'],t['y']) for t in T])
