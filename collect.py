#!/usr/bin/env python3
"""수도권 단지별 84 타입(전용 82~85㎡) KB 월별 시세 2004.01~ 수집 + 단지 위치 검증.
  python3 collect.py <지역 id> <출력 폴더>
한 지역(행정경계 다각형) 안에 좌표가 들어오는 단지만 맡아 중복이 없다. 200세대 이상, 준공 연도 제한 없음(재건축 단지 포함).
대표 타입 = 84 타입 중 세대수가 가장 많고 시세가 있는 타입. series = 시작월 + [매매, 전세, 거래량] 배열(만원, 없는 달은 0).
위치: KB 좌표를 오픈스트리트맵 단지 경계와 대조해 loc에 결과를 남긴다."""
import json,math,re,sys,time,urllib.parse,urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
API='https://api.kbland.kr/'; H={'User-Agent':'Mozilla/5.0','Content-Type':'application/json','Origin':'https://kbland.kr','Referer':'https://kbland.kr/'}
TILE=0.02
def call(path,params=None,body=None):
    u=API+path+('?'+urllib.parse.urlencode(params) if params else ''); last=None
    for k in range(6):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,data=json.dumps(body).encode() if body else None,headers=H),timeout=30)
            d=json.loads(r.read().decode()); time.sleep(.12); return (d.get('dataBody') or {}).get('data')
        except Exception as e: last=e; time.sleep(2*(k+1))
    raise RuntimeError(f'{path} {last}')
def num(v):
    try: return float(str(v).replace(',',''))
    except Exception: return None
def ins(x,y,r):
    c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
def dist(x,y,r):
    kx=111320*math.cos(math.radians(y)); best=1e9
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        ax,ay,bx,by=(a-x)*kx,(b-y)*111000,(d-x)*kx,(e-y)*111000; l=(bx-ax)**2+(by-ay)**2
        t=0 if l==0 else max(0,min(1,-(ax*(bx-ax)+ay*(by-ay))/l)); best=min(best,math.hypot(ax+t*(bx-ax),ay+t*(by-ay)))
    return best
def tiles(rings):
    out=set()
    for r in rings:
        xs=[p[0] for p in r]; ys=[p[1] for p in r]
        for i in range(math.floor(min(xs)/TILE),math.floor(max(xs)/TILE)+1):
            for j in range(math.floor(min(ys)/TILE),math.floor(max(ys)/TILE)+1):
                x0,y0=i*TILE,j*TILE; n=5
                if any(ins(x0+TILE*a/(n-1),y0+TILE*b/(n-1),r) for a in range(n) for b in range(n)) or any(x0<=p[0]<=x0+TILE and y0<=p[1]<=y0+TILE for p in r): out.add((i,j))
    return sorted(out)
BODY={"selectCode":"1,2,3","zoomLevel":16,"물건종류":"01,05,41","거래유형":"1,2,3","webCheck":"Y","단지묶음여부":"N","분양단지구분코드":"C01","분양진행단계코드":"S01,S11,S12","일반분양여부":"1,0","전용면적선택여부":False,"세대수시작값":"200"}
def tile(ij):
    i,j=ij; b=dict(BODY,startLng=round(i*TILE,6),endLng=round((i+1)*TILE,6),startLat=round(j*TILE,6),endLat=round((j+1)*TILE,6))
    return [str(c['단지기본일련번호']) for c in (call('land-complex/map/map250mBlwInfoList',body=b) or {}).get('단지리스트') or [] if c.get('단지기본일련번호')]
def one(no,rings):
    m=call('land-complex/complex/main',{'단지기본일련번호':no}) or {}; lat,lon=num(m.get('wgs84위도')),num(m.get('wgs84경도')); hh=num(m.get('총세대수')) or 0
    base={'kb_no':no,'name':m.get('단지명'),'hh':int(hh),'built':m.get('준공년월'),'addr':m.get('지번주소') or m.get('도로기본주소'),'road':m.get('도로기본주소'),'dong':m.get('법정동명') or m.get('읍면동명') or m.get('동명'),'lawd':m.get('법정동코드'),'builder':m.get('시공사명'),'lat':lat,'lon':lon}
    if not lat or not lon: return 'drop',{**base,'why':'좌표 없음'}
    if not any(ins(lon,lat,r) for r in rings): return 'other',None
    if hh<200: return 'drop',{**base,'why':'200세대 미만'}
    ts=[t for t in call('land-complex/complex/typInfo',{'단지기본일련번호':no}) or [] if 82<=(num(t.get('전용면적')) or 0)<=85]
    if not ts: return 'drop',{**base,'why':'84 타입 없음'}
    for t in sorted(ts,key=lambda t:-(num(t.get('세대수')) or 0))[:6]:
        d=call('land-price/price/complex/preSaleChart',{'거래구분':0,'단지기본일련번호':no,'조회구분':0,'면적일련번호':t['면적일련번호'],'면적그룹여부':0}) or {}
        s={str(r['기준년월']):(int(r.get('매매일반거래가') or 0),int(r.get('전세일반거래가') or 0),int(r.get('매매실거래거래량') or 0)) for r in d.get('시세') or []}
        p=sorted(k for k,v in s.items() if v[0])
        if p:
            y,q=int(p[0][:4]),int(p[0][4:]); ser=[]; gaps=0
            while f'{y}{q:02d}'<=max(s):
                v=s.get(f'{y}{q:02d}',(0,0,0)); ser.append(v); gaps+=(not v[0] and f'{y}{q:02d}'<p[-1]); y,q=(y,q+1) if q<12 else (y+1,1)
            return 'ok',{**base,'type':{'seq':t['면적일련번호'],'excl':num(t.get('전용면적')),'supply':num(t.get('공급면적')),'hh':num(t.get('세대수'))},'n84':len(ts),'start':p[0],'end':p[-1],'gaps':gaps,'sale':[v[0] for v in ser],'jeonse':[v[1] for v in ser],'vol':[v[2] for v in ser]}
    return 'drop',{**base,'why':'KB 시세 없음'}
OVP=['https://overpass-api.de/api/interpreter','https://maps.mail.ru/osm/tools/overpass/api/interpreter','https://overpass.kumi.systems/api/interpreter','https://overpass.private.coffee/api/interpreter']
def osm(b):
    bb='%f,%f,%f,%f'%b; q=f'[out:json][timeout:150];(way["landuse"="residential"]({bb});relation["landuse"="residential"]({bb});way["building"="apartments"]({bb}););out geom;'
    for k in range(12):
        try:
            r=urllib.request.urlopen(urllib.request.Request(OVP[k%4],data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'brandongsan/1.0 (https://www.brandongsan.com)'}),timeout=200); d=json.loads(r.read().decode())
            if d.get('elements'): return d['elements']
        except Exception as e: print('OSM 재시도',k,str(e)[:100],flush=True)
        time.sleep(8+4*k)
    return None
def key(s):
    s=re.sub(r'\(.*?\)|아파트|주상복합|단지|[\s·,.\-]','',s or ''); return re.sub(r'제(?=\d)','',s).lower()
def alike(a,b):
    a,b=key(a),key(b)
    if not a or not b: return False
    if a in b or b in a: return True
    g=lambda s:{s[i:i+2] for i in range(len(s)-1)}; A,B=g(a),g(b); return len(A&B)/max(1,min(len(A),len(B)))>=.6
def locate(cs,el):
    P=[];bl=[]
    for e in el:
        t=e.get('tags') or {}
        for gm in ([e.get('geometry')] if e['type']=='way' else [m.get('geometry') for m in e.get('members',[]) if m.get('role')=='outer']):
            if not gm or len(gm)<4: continue
            r=[(round(p['lon'],6),round(p['lat'],6)) for p in gm if p]
            (bl if t.get('building') else P).append((t.get('name'),r,min(p[0] for p in r),max(p[0] for p in r),min(p[1] for p in r),max(p[1] for p in r)))
    D=.004
    for c in cs:
        x,y=c['lon'],c['lat']; near=[z for z in P if z[2]-D<x<z[3]+D and z[4]-D<y<z[5]+D]; h=[z for z in near if ins(x,y,z[1])]
        ok=[z for z in h if alike(c['name'],z[0])]; nm=[z for z in near if z[0] and alike(c['name'],z[0])]
        inb=[z for z in bl if z[2]-.0015<x<z[3]+.0015 and z[4]-.0015<y<z[5]+.0015]
        if ok: z=min(ok,key=lambda z:len(z[1])); L={'status':'확인','osm':z[0],'ring':z[1]}
        elif nm: z=min(nm,key=lambda z:dist(x,y,z[1])); m=round(dist(x,y,z[1])); L={'status':'경계 근처' if m<=60 else '불일치','osm':z[0],'m':m,'ring':z[1]}
        elif [z for z in h if z[0]]: z=min([z for z in h if z[0]],key=lambda z:len(z[1])); L={'status':'이름 다름','osm':z[0],'ring':z[1]}
        elif inb: L={'status':'아파트 동 근처','osm':next((z[0] for z in inb if z[0]),None)}
        else: L={'status':'대조 자료 없음'}
        c['loc']=L
def main(aid,out):
    a=next(z for z in json.load(open(Path(__file__).parent/'areas.json',encoding='utf-8')) if z['id']==aid); R=[[tuple(p) for p in r] for r in a['rings']]; T=tiles(R); t0=time.time(); err=[]
    nos=set()
    with ThreadPoolExecutor(3) as ex:
        for z in ex.map(tile,T): nos|=set(z)
    print(a['name'],'칸',len(T),'목록',len(nos),round(time.time()-t0),'초',flush=True)
    ok=[];drop=[]
    def safe(n):
        try: return one(n,R)
        except Exception as e: return 'err',{'kb_no':n,'e':str(e)[:150]}
    with ThreadPoolExecutor(3) as ex:
        for k,v in ex.map(safe,sorted(nos)): (ok if k=='ok' else drop if k=='drop' else err if k=='err' else []).append(v)
    for z in list(err):
        k,v=safe(z['kb_no'])
        if k!='err': err.remove(z); (ok if k=='ok' else drop if k=='drop' else []).append(v)
    o=None
    if ok:
        la=[c['lat'] for c in ok]; lo=[c['lon'] for c in ok]; o=osm((min(la)-.005,min(lo)-.005,max(la)+.005,max(lo)+.005))
        if o: locate(ok,o)
        else:
            for c in ok: c['loc']={'status':'대조 실패(지도 서버)'}
    st={}
    for c in ok: st[c['loc']['status']]=st.get(c['loc']['status'],0)+1
    res={'id':aid,'area':a['name'],'as_of':time.strftime('%Y-%m-%d'),'source':'KB부동산 일반거래가(월별) · 위치 대조 © OpenStreetMap','listed':len(nos),'complexes':ok,'dropped':drop,'errors':err,'loc_summary':st}
    Path(out).mkdir(parents=True,exist_ok=True); (Path(out)/f'{aid}.json').write_text(json.dumps(res,ensure_ascii=False,separators=(',',':')),'utf-8')
    print(a['name'],'단지',len(ok),'제외',len(drop),'오류',len(err),st,round(time.time()-t0),'초',flush=True)
if __name__=='__main__': main(sys.argv[1],sys.argv[2])
