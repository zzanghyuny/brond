import sys,json; sys.path.insert(0,'/home/claude/zzanghyuny/brond/scripts/cardnews')
from cardkit import *; from PIL import ImageEnhance,ImageFilter
import os
os.makedirs('cards',exist_ok=True); N=8; LB='2차 공공기관 이전'; MB='© Mapbox © OpenStreetMap © Maxar'
by={a[3:-4]:b['by'] for a,b in json.load(open('ph/meta.json'))}; KT=lambda k:'사진 한국관광공사 '+(by[k] or '')
def grad(im,top=.8,bot=.9,y1=560,y2=700):
    ov=Image.new('L',(1,H)); 
    for y in range(H):
        a=0
        if y<y1: a=top*(1-y/y1)
        if y>y2: a=max(a,bot*min(1,(y-y2)/(H-y2)*1.7))
        ov.putpixel((0,y),int(255*a))
    im.paste(Image.new('RGB',(W,H),'#04060a'),(0,0),ov.resize((W,H))); return im
def st(f,cy=.5): return fit(f,W,H,.5,cy)
def go(i,im,cr):
    if i>3: raise SystemExit
    d=ImageDraw.Draw(im); d.text((W-M,H-52),cr,font=font('m',22),fill='#a8a294',anchor='rm'); d.text((M,H-52),'브동산',font=font('xb',34),fill='#f4f1ea',anchor='lm'); im.save({1:'img/cover.jpg',2:'img/nat.jpg',3:'img/bar.jpg'}[i],quality=92)
F=font
# 1 표지
im=grad(st('st_seoul.jpg',.42),.92,.92,760,820); d=ImageDraw.Draw(im)
d.text((M,150),'수도권을 떠나는 공공기관',font=F('b',50),fill=C['ink'],anchor='la'); d.text((M-8,205),'174곳',font=F('xb',270),fill='#FFD27A',anchor='la')
text(d,(M,1010),'우리 지역엔\n어디가 올까?',F('xb',104),C['ink'],lh=1.2); go(1,im,MB)
# 2 화살표 지도
im=grad(st('st_nat.jpg',.435),.9,.85,330,1100); d=ImageDraw.Draw(im)
d.text((M,118),'직원 약 3만 5천 명이 움직여요',font=F('xb',66),fill=C['ink'],anchor='la'); d.text((M,206),'2027년 하반기부터 순차 이전 · 검토한 340곳 중 174곳',font=F('m',34),fill=C['brass_ink'],anchor='la')
d.text((M,1192),'청사를 새로 짓기 전에 건물을 빌려 먼저 옮겨요.',font=F('sb',38),fill=C['ink'],anchor='la'); go(2,im,MB)
# 3 기둥 지도
im=grad(st('st_bar.jpg',.39),.9,.85,330,1080); d=ImageDraw.Draw(im)
d.text((M,112),'가장 많은 곳은 세종 27곳',font=F('xb',72),fill=C['ink'],anchor='la'); d.text((M,204),'기둥이 높을수록 많이 받는 곳이에요',font=F('m',34),fill=C['brass_ink'],anchor='la')
d.text((M,1190),'부산 14곳 중 2곳은 세종에서 옮겨요. 수도권을 떠나는 기관은 174곳이에요.',font=F('m',29),fill=C['ink_soft'],anchor='la'); go(3,im,MB)
def reg(i,ph,cy,title,sub,rows,cr,cx=.5):
    im,_=new(); p=fit(ph,W,560,cx,cy); im.paste(p,(0,0)); 
    g=Image.new('L',(1,560)); [g.putpixel((0,y),int(255*(max(.75*(1-y/240),0) if y<300 else .96*((y-300)/260)**1.4))) for y in range(560)]
    im.paste(Image.new('RGB',(W,560),C['paper']),(0,0),g.resize((W,560))); d=ImageDraw.Draw(im)
    d.text((M,400),title,font=F('xb',74),fill=C['ink'],anchor='la'); d.text((M,494),sub,font=F('m',34),fill=C['brass_ink'],anchor='la')
    y=572; step=(1240-572)//len(rows)
    for n,k,s in rows:
        d.rounded_rectangle((M,y,W-M,y+step-16),18,fill=C['soft_bg'],outline=C['hair'],width=2)
        d.text((M+30,y+(step-16)/2),n,font=F('xb',50),fill=C['ink'],anchor='lm'); d.text((M+330,y+(step-16)/2+4),str(k),font=F('xb',78),fill='#FFD27A',anchor='rm')
        ls=wrap(d,s,F('sb',31),W-M-24-(M+366)); yy=y+(step-16)/2-(len(ls)-1)*21
        for l in ls: d.text((M+366,yy),l,font=F('sb',31),fill=C['ink'],anchor='lm'); yy+=42
        y+=step
    go(i,im,cr)
reg(4,'ph/sejong_09.jpg',.45,'세종 27 · 대전 19','중부권이 74곳, 가장 많이 받아요',[('세종',27,'한국은행(시기 미정) · 예금보험공사 · 한국언론진흥재단'),('대전',19,'한국과학기술연구원 · 한국벤처투자 · 코레일유통'),('충북',16,'한국공항공사 · 대한체육회 · 한국철도기술연구원'),('충남',12,'한국환경산업기술원 · 한국국방연구원(계룡)')],KT('sejong_09'))
reg(5,'ph/jeonju_26.jpg',.45,'전북 15 · 강원 18','전북은 금융, 강원은 보건·생명',[('강원',18,'한국건강증진개발원 · 한국보건의료연구원 · 사회복지공동모금회'),('전남광주',16,'한국지역난방공사 · 수협중앙회 · 한국문화예술교육진흥원'),('전북',15,'농협중앙회 · 한국투자공사 · 공제회 9곳'),('제주',1,'한국문화관광연구원')],KT('jeonju_26'))
reg(6,'st_busan.jpg',.43,'부산 14 · 울산 12','영남권은 해양·복지·산업으로 나눠요',[('부산',14,'코트라 · 한국국제협력단 · 서울보증보험 · 해양환경공단'),('울산',12,'한국석유관리원 · 노사발전재단 · 한국폴리텍'),('경북',12,'한국마사회(영천) · 산림조합중앙회 · 항공안전기술원'),('대구',8,'새마을금고중앙회 · 한국산업기술진흥원'),('경남',6,'공영홈쇼핑 · 한국저작권보호원')],MB)
# 7 달라진 점
im=st('st_sejongapt.jpg',.45); im=ImageEnhance.Brightness(im).enhance(.42); im=grad(im,.8,.9,400,1000); d=ImageDraw.Draw(im)
d.text((M,120),'이번엔 아파트 특공이 없어요',font=F('xb',70),fill=C['ink'],anchor='la'); d.text((M,210),'1차 이전과 달라진 직원 지원',font=F('m',34),fill=C['brass_ink'],anchor='la')
y=300
for ok,a,b in [(1,'수당·이사비','최대 630만 → 2,510만 원'),(1,'지방 주택 취득세','전용 85㎡ 이하 면제 추진'),(1,'전용 임대주택','보육시설 갖춘 특화형으로 공급'),(0,'아파트 특별공급','이번 계획에서 빠짐')]:
    d.rounded_rectangle((M,y,W-M,y+186),22,fill='#0B0F18' if ok else '#96281F',outline=C['brass'] if ok else None,width=2)
    cx,cy=M+92,y+93
    if ok: d.ellipse((cx-36,cy-36,cx+36,cy+36),outline='#FFD27A',width=12)
    else: d.line((cx-32,cy-32,cx+32,cy+32),fill='#fff',width=13); d.line((cx+32,cy-32,cx-32,cy+32),fill='#fff',width=13)
    d.text((M+170,y+66),a,font=F('xb',48),fill=C['ink'],anchor='lm'); d.text((M+170,y+126),b,font=F('sb',38),fill='#FFE3AE' if ok else '#fff',anchor='lm'); y+=208
d.text((M,y+22),'떠난 청사 땅은 매각이 원칙, 큰 부지는 수도권 주택 용지로 먼저 검토해요.',font=F('m',29),fill=C['ink'],anchor='la'); go(7,im,MB)
# 8 볼 것
im=grad(st('ph/daejeon_23.jpg',.5),.95,.95,900,500); im=ImageEnhance.Brightness(im).enhance(.62); d=ImageDraw.Draw(im)
d.text((M,130),'집값보다 먼저 볼 것 3가지',font=F('xb',70),fill=C['ink'],anchor='la'); y=270
for i,(a,b) in enumerate([('언제 오나','2027년 하반기부터 순차로. 한국은행은 시기도 미정이에요.'),('어느 동네로 오나','도시 안 정확한 자리와 임차 건물은 기관별 계획에서 정해요.'),('가족도 함께 오나','10개 혁신도시 기혼 직원의 가족 동반 이주율은 60.6%예요.')]):
    d.rounded_rectangle((M,y,W-M,y+230),22,fill='#0A0D15',outline=C['hair'],width=2); d.text((M+44,y+115),str(i+1),font=F('xb',110),fill='#FFD27A',anchor='lm')
    d.text((M+150,y+62),a,font=F('xb',48),fill=C['ink'],anchor='lm'); text(d,(M+150,y+100),b,F('m',35),C['ink_soft'],maxw=W-2*M-190,lh=1.4); y+=254
d.text((M,y+34),'174곳 전체 명단은 네이버 블로그 글에서 확인하세요',font=F('b',38),fill=C['brass_ink'],anchor='la'); d.text((M,y+92),'출처: 제2차 공공기관 지방이전 계획(2026.12.23) · 언론 보도 · 투자 권유 아님',font=F('r',25),fill=C['faint'],anchor='la'); go(8,im,KT('daejeon_23'))
