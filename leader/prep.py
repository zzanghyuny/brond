#!/usr/bin/env python3
"""구별 대장 아파트 변천사 — 수집 JSON(kb-series-data regions/<id>.json) → 영상용 데이터·지도·단지 확대 위성사진.
  MAPBOX_TOKEN=… python3 prep.py <region.json> <작업폴더>"""
import json,math,os,re,subprocess,sys,collections
from PIL import Image,ImageDraw,ImageEnhance
T=os.environ.get('MAPBOX_TOKEN',''); MW,MH=1080,1010; PAL=['#e2b75f','#7cc0dd','#e88a68','#b3abd0','#8fcf9a']
def merc(lon,lat,z): s=512*2**z; return (lon+180)/360*s,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*s
def static(lon,lat,z,w,h,f):
    if not os.path.exists(f):
        for _ in range(3):
            subprocess.run(['curl','-s','-m','90','-o',f,f'https://api.mapbox.com/styles/v1/mapbox/satellite-v9/static/{lon:.6f},{lat:.6f},{z:.2f},0/{w}x{h}@2x?access_token={T}'])
            try: Image.open(f).load(); return
            except Exception: pass
        raise SystemExit('위성사진 실패 '+f)
def months(a,b):
    y,m=int(a[:4]),int(a[4:]); o=[]
    while f'{y}{m:02d}'<=b: o.append(f'{y}{m:02d}'); y,m=(y,m+1) if m<12 else (y+1,1)
    return o
ALIAS={'북한산I-PARK','디엠씨센트레빌','디엠씨아이파크','DMC에스케이뷰','녹번제이알','삼성래미안','래미안상도3차','래미안길음1차','길음7구역두산위브','극동광장(1차)','신촌럭키','옥수어울림','목동신시가지(14단지)','목동신시가지(13단지)','은평뉴타운박석고개(1단지)'}
def okloc(c): L=c['loc']; return bool(L.get('ring')) and (L['status'] in('확인','경계 근처') or (L['status']=='이름 다름' and c['name'] in ALIAS))
def clean(n): return re.sub(r'\.$','',n or '').strip()
def load(path,end='202612'):
    d=json.load(open(path,encoding='utf-8')); M=months('200401',end); A=[]
    for c in d['complexes']:
        b=(c['built'] or '').replace('.','')[:6]; ser=dict(zip(months(c['start'],'209912')[:len(c['sale'])],c['sale']))
        s=[ser.get(m,0) if m>=b else 0 for m in M]
        if any(s): A.append({**c,'name':clean(c['name']),'s':s})
    return d,M,A
def ranks(M,A,n=5):
    prev=[];R=[];L=[]
    for i,m in enumerate(M):
        pos={k:j for j,k in enumerate(prev)}; o=sorted((k for k,c in enumerate(A) if c['s'][i]),key=lambda k:(-A[k]['s'][i],pos.get(k,999),A[k]['name'])); prev=o; R.append(o[:n])
        if o and (not L or L[-1][1]!=o[0]): L.append([i,o[0]])
    return R,L
def main(src,out):
    os.makedirs(out,exist_ok=True); d,M,A=load(src); R,L=ranks(M,A); use=sorted({k for r in R for k in r}); ix={k:i for i,k in enumerate(use)}; lead=list(dict.fromkeys(k for _,k in L))
    bad=[(A[k]['name'],A[k]['loc']['status'],A[k]['loc'].get('osm')) for k in use if not okloc(A[k])]
    pts=[]
    for k in use:
        r=A[k]['loc'].get('ring') if okloc(A[k]) or A[k].get('force') else None
        A[k]['ring']=r; pts+=r or []
    PT,PB,PL,PR=300,130,110,110; z=15.5
    while True:
        q=[merc(*p,z) for p in pts]; w=(max(a for a,_ in q)-min(a for a,_ in q))*2; h=(max(b for _,b in q)-min(b for _,b in q))*2
        if w<=MW-PL-PR and h<=MH-PT-PB: break
        z-=.02
    z=round(z,2); q=[merc(*p,z) for p in pts]; gx=(max(a for a,_ in q)+min(a for a,_ in q))/2; gy=(max(b for _,b in q)+min(b for _,b in q))/2-(PT-PB)/4
    s=512*2**z; lon=gx/s*360-180; lat=math.degrees(math.atan(math.sinh(math.pi*(1-2*gy/s)))); O=merc(lon,lat,z)
    static(lon,lat,z,MW//2,MH//2,f'{out}/map_raw.png'); im=Image.open(f'{out}/map_raw.png').convert('RGB'); ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(.6)).enhance(.74).save(f'{out}/map.jpg',quality=90); im.save(f'{out}/mapc.jpg',quality=90)
    xy=lambda p:[round((merc(*p,z)[0]-O[0])*2+MW/2,1),round((merc(*p,z)[1]-O[1])*2+MH/2,1)]
    dc=collections.Counter(A[k]['dong'] for r in R for k in r); col={g:PAL[i] if i<5 else '#9a9a9a' for i,(g,_) in enumerate(dc.most_common())}
    C=[]
    for k in use:
        c=A[k]; r=c['ring']; e=dict(n=c['name'],d=c['dong'],b=c['built'],h=c['hh'],c=re.sub(r'\(주\)|㈜|주식회사','',c['builder'] or '').strip(),s=c['s'],col=col[c['dong']],ring=[xy(p) for p in r] if r else None,hide=0 if r else 1)
        x,y=(xy([(min(p[0] for p in r)+max(p[0] for p in r))/2,(min(p[1] for p in r)+max(p[1] for p in r))/2]) if r else xy([c['lon'],c['lat']])); e['x'],e['y']=x,y
        if k in lead and r:
            P=r or [[c['lon']-.0012,c['lat']-.001],[c['lon']+.0012,c['lat']+.001]]; cx=(min(p[0] for p in P)+max(p[0] for p in P))/2; cy=(min(p[1] for p in P)+max(p[1] for p in P))/2; zz=17.2
            while True:
                a,b=merc(min(p[0] for p in P),max(p[1] for p in P),zz),merc(max(p[0] for p in P),min(p[1] for p in P),zz)
                if (b[0]-a[0])*2<=820 and (b[1]-a[1])*2<=640: break
                zz-=.05
            f=f'{out}/close{c["kb_no"]}.png'; static(cx,cy,zz,MW//2,MH//2,f); g=Image.open(f).convert('RGB')
            if r:
                o=merc(cx,cy,round(zz,2)); pp=[((merc(*p,zz)[0]-merc(cx,cy,zz)[0])*2+MW/2,(merc(*p,zz)[1]-merc(cx,cy,zz)[1])*2+MH/2) for p in r]; ImageDraw.Draw(g).line(pp+pp[:2],fill=(240,196,105),width=8,joint='curve')
            g.save(f'{out}/z{ix[k]}.jpg',quality=90); e['z']=1
        C.append(e)
    full=[sorted((c['s'][i] for c in A if c['s'][i]),reverse=True) for i in(0,len(M)-1)]
    first=A[L[0][1]]; now=first['s'][-1]; res=dict(area=d['area'],as_of=d['as_of'],M=M,C=C,R=[[ix[k] for k in r] for r in R],L=[[i,ix[k]] for i,k in L],col=col,total=len(A),n2004=len(full[0]),first_now=[now,full[1].index(now)+1 if now else None],bad=bad,geo=dict(lon=lon,lat=lat,z=z))
    json.dump(res,open(f'{out}/d.json','w'),ensure_ascii=False); print(d['area'],'84 단지',len(A),'TOP5 경험',len(use),'위치 미확인',bad,'색',col)
    for (i,k),n in zip(L,L[1:]+[[len(M),0]]): print(M[i],A[k]['name'],A[k]['dong'],A[k]['s'][i],n[0]-i,'개월',A[k]['built'],A[k]['hh'])
    print('첫 대장 현재',res['first_now'],'/',len(full[1]))
if __name__=='__main__': main(sys.argv[1],sys.argv[2])
