#!/usr/bin/env python3
"""구별 대본 자동 작성: python3 auto.py <region.json> <작업폴더> <rail.json> [--check]  — d.json을 읽어 script.json(대본·노선·역·사건)을 만든다."""
import json,re,sys,collections,math
import prep
src,out,rf=sys.argv[1:4]; d,M,A=prep.load(src); R,L=prep.ranks(M,A); G=re.sub(r'^(서울|인천|경기) ','',d['area']); N=len(M)
runs=[(i,(L[j+1][0] if j+1<len(L) else N)-i,k) for j,(i,k) in enumerate(L)]; tot=collections.Counter()
for i,n,k in runs: tot[k]+=n
first,last=L[0][1],L[-1][1]; keep=[first]+([last] if last!=first else [])
for k,n in tot.most_common():
    if len(keep)>=6: break
    if k not in keep and n>=8 and prep.okloc(A[k]): keep.append(k)
pts=[(0,first)]
for k in keep:
    if k==first: continue
    rs=[r for r in runs if r[2]==k]; r=rs[-1] if k==last and tot[k]-rs[-1][1]<24 else max(rs,key=lambda r:(r[1]>=4,-r[0]))
    pts.append((r[0],k))
if last==first and len(L)>1: pts.append((L[-1][0],last))
elif pts and max(pts)[1]!=last: pts.append((L[-1][0],last))
pts=sorted(set(pts)); pts=[p for j,p in enumerate(pts) if j==0 or p[0]-pts[j-1][0]>=2 or p[1]==last]
un=[A[k]['name'] for _,k in pts if not prep.okloc(A[k])]
print(d['id'],G,'대본 단지',[(M[i],A[k]['name'],A[k]['loc'].get('osm'),A[k]['loc']['status']) for i,k in pts]); print('   미확인:',un)
if '--check' in sys.argv: sys.exit(0)
if un: sys.exit('위치 미확인 대장 있음 — 보류')
def say(n):
    n=re.sub(r'[()]',' ',n)
    for a,b in (('e편한세상','이편한세상'),('e-편한세상','이편한세상'),('I-PARK','아이파크'),('IPARK','아이파크'),('SK뷰','에스케이뷰'),('SKY-L65','스카이 엘 육십오'),('DMC','디엠씨'),('LH','엘에이치'),('1,2,3,4단지',''),('1,2단지',''),('-',' '),('KCC','케이씨씨')): n=n.replace(a,b)
    return re.sub(r'\s+',' ',n).strip()
def won(v):
    e,r=divmod(int(v),10000); c,h=divmod(r,1000); h=round(h/100); t=(f'{c}천' if c else '')+(f'{h}백' if h else ''); return f'{e}억'+(f' {t}만 원' if t else ' 원')
def bat(w): c=w[-1]; return ('가'<=c<='힣' and (ord(c)-0xAC00)%28>0) or c in '136780'
def jo(w,a,b): return w+(a if bat(w) else b)
def ro(w): c=w[-1]; j=(ord(c)-0xAC00)%28 if '가'<=c<='힣' else 0; return w+('으로' if j and j!=8 else '로')
segs=[]; pd=None; seen=set()
for j,(i,k) in enumerate(pts):
    c=A[k]; n=say(c['name']); y,m=M[i][:4],int(M[i][4:]); p=won(c['s'][i]); new=0<=(int(y)*12+m)-(int(c['built'][:4])*12+int((c['built']+'.01').split('.')[1]))<=8
    if j==0: t=f"지금 있는 단지 중 2004년 1위는 {c['dong']} {n}. 84제곱미터가 {p}이었습니다."
    else:
        if i==pts[-1][0]: a=f"{y}년 {m}월부터는 {n}. 지금은 {won(c['s'][-1])}입니다." if k not in seen else f"그리고 지금 1위는 다시 {n}, {won(c['s'][-1])}입니다."
        else:
            w=f"{'새로 입주한 ' if new else ''}{jo(n,'이','가')}"; q=(j-1)%3
            a=(f"{y}년 {m}월, {w} {p}으로 1위에 오릅니다." if q==0 else f"{y}년엔 {w} 새 대장이 됩니다. {p}이었죠." if q==1 else f"{y}년 {m}월, 이번엔 {w} {p}으로 1위를 차지합니다.")
        before=A[L[[x for x,_ in L].index(i)-1][1]]['dong']
        if i!=pts[-1][0]:
            if c['dong']!=pd and c['dong']!=before: a+=f" 대장이 {ro(c['dong'])} 넘어간 거죠." if j%2 and q!=1 else f" 중심도 {ro(c['dong'])} 옮겨 갑니다."
            elif tot[k]>=72 and k not in seen: a+=f" 모두 합쳐 {tot[k]//12}년 넘게 1위였던 단지입니다."
        t=a
    segs.append({'from':M[i],'say':t,**({'min':3.2} if j else {})}); pd=c['dong']; seen.add(k)
# 사건 전후 평균(대장 TOP10 경험 단지)
R10,_=prep.ranks(M,A,10); T10=sorted({k for r in R10 for k in r}); ix=M.index
def chg(a,b):
    v=1
    for i in range(ix(a)+1,ix(b)+1):
        r=[A[k]['s'][i]/A[k]['s'][i-1] for k in T10 if A[k]['s'][i] and A[k]['s'][i-1]]; v*=sum(r)/len(r)
    return (v-1)*100
f=lambda v:('−' if v<0 else '+')+f'{abs(v):.1f}%'; ev=[]; a,b=chg('200808','200903'),chg('202206','202306')
if a<=-1.5: ev.append({'at':'200809','a':'글로벌 금융위기','b':f'2008.08→2009.03 평균 시세 {f(a)}','tint':1,'d':1.5})
if b<=-1.5: ev.append({'at':'202207','a':'기준금리 인상기','b':f'2022.06→2023.06 평균 시세 {f(b)}','tint':1,'d':1.5})
D=json.load(open(out+'/d.json')); g=D['geo']; O=prep.merc(g['lon'],g['lat'],g['z']); xy=lambda x,y:(round((prep.merc(x,y,g['z'])[0]-O[0])*2+540,1),round((prep.merc(x,y,g['z'])[1]-O[1])*2+505,1)); inn=lambda p,m=0:m<p[0]<1080-m and 0<p[1]<1010
E=json.load(open(rf))['elements']; COL={'1호선':'#4a6fd0','2호선':'#33a95b','3호선':'#ef7c1c','4호선':'#4aa3df','5호선':'#9a5fd0','6호선':'#c0803a','7호선':'#9aaa45','8호선':'#e0559a','9호선':'#f2d24f','신분당':'#e0405c','분당선':'#f0b030','하남선':'#9a5fd0','별내선':'#e0559a','우이신설':'#c6cf4a','신림선':'#7a9fe0'}
def line(n,x,y):
    if re.search('기지|회차|검수|전환',n) : return None
    if '신분당' in n: return '신분당',('202205' if y>37.4985 else '201110'),'y'
    if n in('분당선','수인·분당선'): return '분당선',('201210' if y>37.5045 else None),'y'
    if '9호선' in n: return '9호선',('200907' if x<127.0252 else '201503' if x<127.0745 else '201812'),'x'
    for k,o,q in (('하남선','202008','x'),('별내선','202408','x'),('우이신설','201709','y'),('신림선','202205','y')):
        if k in n: return k,o,q
    m=re.search(r'([1-8]호선)',n); return (m.group(1),None,None) if m and '서울' in n else None
P=collections.OrderedDict()
for e in E:
    if e['type']!='way' or e['tags'].get('service'): continue
    for u,v in zip(e['geometry'],e['geometry'][1:]):
        z=line(e['tags'].get('name') or '',(u['lon']+v['lon'])/2,(u['lat']+v['lat'])/2)
        if not z: continue
        p,q=xy(u['lon'],u['lat']),xy(v['lon'],v['lat'])
        if inn(p,-60) or inn(q,-60): P.setdefault(z,[]).append(f'M{p[0]} {p[1]}L{q[0]} {q[1]}')
lines=[{'c':COL[k],'p':''.join(v),**({'open':o,'dir':q} if o else {})} for (k,o,q),v in P.items()]
nev={('9호선','200907'):('지하철 9호선 개통','2009.07 · 개화~신논현'),('9호선','201503'):('9호선 2단계 개통','2015.03 · 신논현~종합운동장'),('9호선','201812'):('9호선 3단계 개통','2018.12 · 종합운동장~중앙보훈병원'),('신분당','201110'):('신분당선 강남역 개통','2011.10 · 강남~정자'),('신림선','202205'):('신림선 개통','2022.05'),('하남선','202008'):('지하철 5호선 하남 연장','2020.08 1단계 · 2021.03 전 구간')}
OKEV={'강남구':('9호선','201503'),'영등포구':('9호선','200907'),'동작구':('9호선','200907'),'강서구':('9호선','200907'),'송파구':('9호선','201812'),'강동구':('9호선','201812'),'관악구':('신림선','202205'),'하남시':('하남선','202008')}
have=[(0,k) for k in P if (k[0],k[1])==OKEV.get(G)]
if have: k=have[0][1]; x=nev[(k[0],k[1])]; ev.append({'at':k[1],'a':x[0],'b':x[1],'d':1.8})
NEW={'언주':'201503','삼성중앙':'201503','봉은사':'201503','선정릉':'201210'}; 
for s in '삼전 석촌고분 송파나루 한성백제 둔촌오륜 중앙보훈병원'.split(): NEW[s]='201812'
for s in '구반포 신반포 사평 신논현 흑석 노들 샛강 국회의사당 선유도 신목동 염창 등촌 증미 가양 양천향교 마곡나루 신방화 공항시장 개화'.split(): NEW[s]='200907'
for s in '미사 하남풍산'.split(): NEW[s]='202008'
for s in '강일 하남시청 하남검단산'.split(): NEW[s]='202103'
for s in '서울숲 압구정로데오'.split(): NEW[s]='201210'
for x in '북한산우이 솔밭공원 4.19민주묘지 가오리 화계 삼양 삼양사거리 솔샘 북한산보국문 정릉'.split(): NEW[x]='201709'
for x in '서울대벤처타운 서원 보라매병원 보라매공원 서울지방병무청 당곡 관악산'.split(): NEW[x]='202205'
for x in '암사역사공원 장자호수공원 동구릉 다산'.split(): NEW[x]='202408'
NEW['마곡']='200806'
cnt=collections.Counter(); pos={}
for e in E:
    if e['type']!='node': continue
    n=re.sub(r'\(.*','',e['tags'].get('name') or ''); p=xy(e['lon'],e['lat'])
    if n and inn(p,70) and 290<p[1]<880: cnt[n]+=1; pos[n]=p
segd=[tuple(map(float,re.findall(r'[\d.\-]+',s)[:2])) for v in P.values() for s in v]; sta=[]; circ=[(c['x'],c['y']) for c in D['C'] if not c['hide']]
for n,_ in sorted(cnt.items(),key=lambda t:(-t[1],t[0] in NEW,-min([math.hypot(pos[t[0]][0]-x,pos[t[0]][1]-y) for x,y in circ]+[999]))):
    p=pos[n]
    if len(sta)>=7 or not segd or min(math.hypot(p[0]-x,p[1]-y) for x,y in segd)>25 or any(abs(p[0]-s['x'])<150 and abs(p[1]-s['y'])<70 for s in sta): continue
    sta.append({'n':n,'x':p[0],'y':p[1],**({'open':NEW[n]} if n in NEW else {})})
fn=D['first_now']; f0=say(A[first]['name']); same=first==last
end=(f"처음 1위였던 {jo(f0,'은','는')} 지금 {won(fn[0])}, {G} {fn[1]}위입니다. " if not same else f"22년 전 1위가 지금도 1위인 셈입니다. ")+"다음 대장은 어디일까요?"
S=dict(title=f'{G} 대장 아파트 변천사',hook=dict(lines=[f'{G}에서','가장 비싼 아파트','어떻게 바뀌었나'],hi=1,sub=f"2004년 {A[first]['s'][0]/1e4:.1f}억 → 지금 {A[last]['s'][-1]/1e4:.1f}억",say=f'{G}에서 가장 비싼 아파트, 22년 동안 어떻게 바뀌었을까요?'),seg=segs,ev=ev,end=dict(head=f'{G} 대장의 이동',q='다음 대장은 어디일까요?',say=end),lines=lines,sta=sta,t10=len(T10))
json.dump(S,open(out+'/script.json','w'),ensure_ascii=False,indent=1)
for s in segs: print('  ',s['from'],s['say'])
print('   끝:',end,'| 사건',[(e['at'],e['a'],e['b']) for e in ev],'| 역',[s['n'] for s in sta])
