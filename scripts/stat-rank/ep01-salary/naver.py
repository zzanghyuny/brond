import sys,os,base64,html; sys.path.insert(0,'/home/claude/brond/scripts/cardnews'); sys.path.insert(0,'.')
from cardkit import *; from data import *; import maps, shutil
from PIL import Image, ImageDraw
O='out/네이버/images/'; os.makedirs(O,exist_ok=True); w=lambda v:f'{round(v):,}'
Y={'서초구':(8968.2,1),'강남구':(8932.3,2),'용산구':(8051.9,3),'과천시':(6973.2,4),'송파구':(6116.8,5),'성남시':(5953.5,6),'성동구':(5875.1,7),'중구':(5724.2,9),'마포구':(5693.9,10),'종로구':(5736.1,8)}
def canvas(h): im=Image.new('RGB',(1080,h),C['paper']); return im,ImageDraw.Draw(im)
def tail(d,h,s): wordmark(d,M,h-44,32); d.text((1080-M,h-44),s,font=font('r',21),fill=C['faint'],anchor='rm')
SR='자료: 국세청 국세통계(2025년 귀속)'
im=fit('/tmp/broll/fr_dusk/0060.jpg',1080,1080,.5,.3); ov=Image.new('RGBA',(1080,560),(8,8,9,222)); im.paste(ov,(0,520),ov); d=ImageDraw.Draw(im)
d.text((M,570),'전국 229개 시·군·구 순위',font=font('b',38),fill=C['brass'],anchor='lt'); text(d,(M,636),'직장인 연봉이\n가장 높은 동네는?',font('xb',104),C['ink'],lh=1.16); d.text((M,914),'1위  ?,???만 원',font=font('xb',56),fill=C['ink'],anchor='lt'); tail(d,1080,'사진: Pexels(서울, 자료 화면)'); im.save(O+'01-cover.jpg',quality=93)
im,d=canvas(1160); d.text((M,64),'직장인 연봉 TOP 10',font=font('xb',58),fill=C['ink'],anchor='lt'); d.text((M,140),'1인당 총급여 · 사는 곳 기준 · 단위 만 원',font=font('m',30),fill=C['ink_soft'],anchor='lt'); y=220
for s in TOP:
    c=C['brass'] if s['rank']<=3 else C['ink']; d.text((M,y),str(s['rank']),font=font('xb',42),fill=C['brass'],anchor='lt'); d.text((M+70,y),f"{s['sido']} {s['name']}",font=font('b',40),fill=c,anchor='lt'); d.rectangle((M+330,y+8,M+330+460*s['avg']/9411,y+38),fill=C['brass'] if s['rank']<=3 else '#6E6048'); d.text((1080-M,y),w(s['avg']),font=font('xb',42),fill=c,anchor='rt'); y+=80
x=M+330+460*NAT/9411; d.line((x,214,x,y-22),fill=C['ink'],width=3); d.text((x,y-6),'전국 평균 4,647',font=font('sb',26),fill=C['ink_soft'],anchor='mt'); tail(d,1160,SR); im.save(O+'02-top10.png')
im,d=canvas(1000); m=maps.seoul(952,800,1,ss=2,big=True); im.paste(m,(64,120),m); d.text((M,48),'톱 10은 모두 서울과 경기',font=font('xb',50),fill=C['ink'],anchor='lt'); tail(d,1000,SR+' · 경계: 통계청'); im.save(O+'03-map-seoul.png')
for i,r in enumerate((1,2,3,4)): shutil.copy(f'ph/{PH[r]}.jpg',O+f'0{4+i}-{["seocho","gangnam","yongsan","gwacheon"][i]}.jpg')
im,d=canvas(900); d.text((M,60),'회사가 있는 곳으로 바꾸면?',font=font('xb',56),fill=C['ink'],anchor='lt'); d.text((M,136),'1인당 총급여 · 원천징수지 기준 · 단위 만 원',font=font('m',30),fill=C['ink_soft'],anchor='lt'); y=220
from itertools import chain
WORK=[('경기 이천시',8400,1),('경기 수원시',7241,2),('인천 동구',6994,3),('울산 북구',6919,4),('서울 영등포구',6438,5),('서울 서초구',5678,10)]
for n,v,r in WORK:
    if r==10: y+=30
    c='#E87860' if r==10 else C['brass'] if r==1 else C['ink']; d.text((M,y),f'{r}위',font=font('xb',42),fill=c,anchor='lt'); d.text((M+120,y),n,font=font('b',42),fill=c,anchor='lt'); d.rectangle((M+420,y+10,M+420+370*v/8400,y+36),fill=c); d.text((1080-M,y),w(v),font=font('xb',42),fill=c,anchor='rt'); y+=90
tail(d,900,SR); im.save(O+'08-workplace.png'); shutil.copy(f'ph/{PH["이천"]}.jpg',O+'09-icheon.jpg')
im,d=canvas(1250); m=maps.national(760,1080); im.paste(m,(290,70),m); d.text((M,60),'우리 동네는',font=font('xb',58),fill=C['ink'],anchor='lt'); d.text((M,128),'무슨 색?',font=font('xb',88),fill=C['brass'],anchor='lt'); y=780
for _,l,c in maps.BINS: d.rectangle((M,y,M+36,y+30),fill=c); d.text((M+50,y+15),l,font=font('sb',28),fill=C['ink_soft'],anchor='lm'); y+=46
tail(d,1250,SR+' · 경계: 통계청 2018'); im.save(O+'10-map-korea.png')
TD='border:1px solid #ccc;padding:6px;text-align:left'
def table(h,rows): return '<table style="width:100%;border-collapse:collapse;word-break:keep-all"><tbody><tr>'+''.join(f'<th style="{TD}">{x}</th>' for x in h)+'</tr>'+''.join('<tr>'+''.join(f'<td style="{TD}">{x}</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table>'
def img(f,c): return f'<img src="images/{f}" alt="{html.escape(c)}" style="width:100%;height:auto;display:block;">\n<p class="note">{html.escape(c)}</p>'
P=lambda s:f'<p>{s}</p>'
non=[s for s in S if s['sido'] not in('서울','경기','인천')][:10]
best={}
for s in S: best.setdefault(s['sido'],s)
chg=lambda s:(lambda y0,r0:[str(s['rank']),f"{s['sido']} {s['name']}",w(s['avg']),f'+{w(round(s["avg"])-round(y0))}'+('' if r0==s['rank'] else f' ({r0}위→{s["rank"]}위)')])(*Y[s['name']])
T='직장인 연봉이 가장 높은 동네는? 전국 229곳 순위, 1위 9,411만 원 (2025년)'
TAGS='직장인연봉,평균연봉,연봉순위,동네연봉,서초구연봉,강남구연봉,과천시,이천시,지역별연봉,국세통계,연말정산,통계랭킹'
b=['<p><b>직장인 평균 연봉이 가장 높은 동네는 서울 서초구로, 1인당 9,411만 원입니다. 전국 평균 4,647만 원의 두 배가 넘습니다. 그런데 사는 곳이 아니라 회사가 있는 곳으로 기준을 바꾸면 1위는 경기 이천시로 바뀝니다.</b></p>','<p style="color:#888888;font-size:13px;">브동산 통계 랭킹 · 2026.12.23</p>',f'<h1>{T}</h1>',img('01-cover.jpg','직장인 연봉이 가장 높은 동네는? (사진: Pexels, 서울 자료 화면)'),
'<h2>1. 결론부터</h2>',table(['구분','결과'],[['전국 1위','서울 서초구 9,411만 원'],['서울 밖 1위','경기 과천시 7,213만 원 (전국 4위)'],['인구 50만 넘는 시 1위','경기 성남시 6,221만 원 (전국 6위)'],['수도권 밖 1위','울산 북구 5,711만 원 (전국 11위)'],['회사 소재지 기준 1위','경기 이천시 8,400만 원'],['전국 평균','4,647만 원']]),
P('국세청이 공개한 2025년 귀속 근로소득 연말정산 자료로 시·군·구 229곳의 1인당 총급여를 계산했습니다. 전국 평균보다 높은 곳은 49곳뿐이었습니다.'),
'<h2>2. 전국 TOP 10</h2>',img('02-top10.png','직장인 연봉 TOP 10 · 브동산 작성(국세청 국세통계)'),table(['순위','지역','연봉(만 원)','1년 전보다'],[chg(s) for s in TOP]),
P('1위부터 7위까지는 1년 전과 순위가 같습니다. 8~10위에서만 종로구가 두 계단 내려가고 중구와 마포구가 한 계단씩 올랐습니다.'),img('03-map-seoul.png','TOP 10 위치 · 브동산 작성'),P('10곳 가운데 8곳이 서울, 2곳이 경기입니다. 서초·강남·용산·송파·성동·마포구, 이렇게 6곳은 한강과 맞닿은 구입니다.'),
'<h2>3. 1위부터 4위까지 들여다보기</h2>',img('04-seocho.jpg','서울 서초구 반포대교 · '+cred(1).split(' · ')[1]),P('<b>1위 서초구 9,411만 원.</b> 직장인 18만 2천 명의 평균입니다. 1년 전보다 443만 원 올라 TOP 10 가운데 가장 많이 올랐습니다.' ),
img('05-gangnam.jpg','서울 강남구 · '+cred(2).split(' · ')[1]),P('<b>2위 강남구 9,311만 원.</b> 서초구와의 차이는 100만 원입니다. 1년 전 차이는 36만 원이었습니다.'),
img('06-yongsan.jpg','서울 용산구 노들섬 · '+cred(3).split(' · ')[1]),P('<b>3위 용산구 8,314만 원.</b> 8천만 원을 넘는 곳은 여기까지 세 곳뿐입니다. 4위와는 1,101만 원 차이가 납니다.'),
img('07-gwacheon.jpg','경기 과천시 서울대공원 · '+cred(4).split(' · ')[1]),P('<b>4위 과천시 7,213만 원.</b> 서울 밖에서는 1위입니다. 송파구보다 811만 원 높습니다.'),
'<h2>4. 반전 — 회사가 있는 곳으로 바꾸면</h2>',P('위 순위는 직장인이 <b>사는 곳</b> 기준입니다. 같은 자료를 회사가 세금을 신고한 곳(원천징수지) 기준으로 다시 계산하면 순위가 완전히 달라집니다.'),img('08-workplace.png','회사 소재지 기준 순위 · 브동산 작성(국세청 국세통계)'),
P('<b>1위는 경기 이천시로 8,400만 원</b>입니다. 2위 수원시, 3위 인천 동구, 4위 울산 북구, 5위 서울 영등포구가 뒤를 잇습니다. 사는 곳 1위였던 서초구는 5,678만 원으로 10위, 강남구는 5,292만 원으로 15위입니다.'),img('09-icheon.jpg','경기 이천시 설봉공원 · '+cred('이천').split(' · ')[1]),
P('이천시에 사는 직장인의 평균은 5,294만 원으로 21위입니다. 많이 주는 회사가 있는 동네와 많이 버는 사람이 사는 동네가 다르다는 뜻입니다.'),
'<h2>5. 우리 동네는 무슨 색일까요</h2>',img('10-map-korea.png','시·군·구별 직장인 연봉 지도 · 브동산 작성(국세청 국세통계)'),P('<b>수도권 밖 TOP 10</b>'),table(['전국 순위','지역','연봉(만 원)'],[[str(s['rank']),s['name'] if s['sido']=='세종' else f"{s['sido']} {s['name']}",w(s['avg'])] for s in non]),
P('<b>시·도별 1위</b>'),table(['시·도','1위 지역','연봉(만 원)','전국 순위'],[[k,v['name'],w(v['avg']),f"{v['rank']}위"] for k,v in best.items() if k not in('세종','제주')]),P('<b>전국 11~30위</b>'),table(['순위','지역','연봉(만 원)'],[[str(s['rank']),s['name'] if s['sido']=='세종' else f"{s['sido']} {s['name']}",w(s['avg'])] for s in S[10:30]]),
'<h2>6. 숫자를 볼 때 알아 둘 점</h2>',P('· 평균이라 연봉이 아주 높은 사람이 많으면 크게 올라갑니다. 그 동네 보통 직장인의 연봉과는 다를 수 있습니다.<br>· 총급여는 식대 같은 비과세 소득을 뺀 금액입니다. 자영업 소득이나 임대 소득은 들어 있지 않습니다.<br>· 가구가 아니라 한 사람 기준이라 맞벌이는 따로 계산됩니다.<br>· 시·도별 1위 표에서 세종은 시 전체가 한 곳이라 뺐습니다. 제주는 공개된 표에서 제주시와 서귀포시 인원이 1년 전과 뒤바뀐 듯 보여 확인될 때까지 뺐습니다.<br>· 행정구역은 2025년 기준입니다.'),
P('<b>우리 동네 순위가 궁금하시면 댓글에 동네 이름을 남겨 주세요.</b> 많이 물어보신 지역은 다음 편에서 따로 다루겠습니다.'),
'<p style="font-size:14px;color:#555">출처: 국세청 국세통계포털(TASIS) 4-2-15 시·군·구별 근로소득 연말정산 신고현황(주소지), 4-2-14(원천징수지), 2025년 귀속. 1인당 총급여 = 과세대상근로소득(총급여) 금액 ÷ 인원, 브동산 계산. 도시 사진: 한국관광공사 포토코리아(공공누리 제1유형).</p>']
H=f'<!doctype html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{T}</title>\n<style>body{{font:16px/1.7 system-ui,sans-serif;color:#000;background:#fff;max-width:720px;margin:auto;padding:16px;overflow-wrap:anywhere}}h1{{font-size:24px;line-height:1.35}}h2{{font-size:19px;margin:30px 0 16px}}p{{margin:14px 0}}img{{max-width:100%}}.note{{font-size:13px;color:#888}}table{{font-size:15px}}</style>\n<!--\ntitle: {T}\nnaver_category: 부동산이야기\ntags: {TAGS}\ncover: 01-cover.jpg\n--></head>\n<body>\n'+'\n'.join(b)+'\n</body></html>'
open('out/네이버/네이버원고.html','w').write(H)
import re
E=re.sub(r'src="images/([^"]+)"',lambda m:'src="data:image/jpeg;base64,'+(lambda p:(Image.open(p).convert('RGB').resize((900,round(900*Image.open(p).height/Image.open(p).width))).save('/tmp/x.jpg',quality=84),base64.b64encode(open('/tmp/x.jpg','rb').read()).decode())[1])(O+m[1])+'"',H); open('out/네이버원고-미리보기.html','w').write(E)
print(len(E)//1024,'KB'); print([(k,v['name'],round(v['avg'])) for k,v in best.items()])
# 검산
assert round(S[0]['avg'])-round(S[1]['avg'])==100 and round(S[2]['avg'])-round(S[3]['avg'])==1101 and round(S[3]['avg'])-round(S[4]['avg'])==811
print('강남서초 1년전 차',8968-8932,'최대 상승',max((round(s['avg'])-round(Y[s['name']][0]),s['name']) for s in TOP))
