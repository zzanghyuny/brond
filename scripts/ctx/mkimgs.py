import math, subprocess
from PIL import Image, ImageDraw, ImageFont
T=open('token').read().strip()
B=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',s)
R=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',s)
GOLD=(200,164,92); WH=(255,255,255); INK=(17,17,17)
def hav(a,b):
    la1,lo1,la2,lo2=map(math.radians,[a[1],a[0],b[1],b[0]])
    return 2*6371*math.asin(math.sqrt(math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2))
def base(clon,clat,z,w,h,out,style='satellite-v9',dark=0.32):
    url=f"https://api.mapbox.com/styles/v1/mapbox/{style}/static/{clon},{clat},{z},0/{w}x{h}@2x?access_token={T}&attribution=false&logo=false"
    subprocess.run(['curl','-s','-m','90','-o',out,url],check=True)
    im=Image.open(out).convert('RGB'); return Image.blend(im,Image.new('RGB',im.size,(0,0,0)),dark)
def proj(clon,clat,z,w,h):
    s=512*2**z; f=lambda la:(1-math.log(math.tan(math.radians(la))+1/math.cos(math.radians(la)))/math.pi)/2*s
    return lambda lon,lat:((((lon+180)/360*s-(clon+180)/360*s)+w/2)*2,((f(lat)-f(clat))+h/2)*2)
def label(d,x,y,t,sub,dx,dy,kind='ci',fs=44):
    if kind=='sq': d.rectangle([x-20,y-20,x+20,y+20],fill=GOLD,outline=INK,width=5)
    elif kind=='ci': d.ellipse([x-15,y-15,x+15,y+15],fill=WH,outline=INK,width=5)
    f=B(fs); tw=max(d.textlength(t,font=f), d.textlength(sub,font=R(int(fs*.68))) if sub else 0)
    bx=x+dx if dx>=0 else x+dx-tw; by=y+dy
    d.rounded_rectangle([bx-14,by-8,bx+tw+14,by+fs+12+(int(fs*.9) if sub else 0)],8,fill=INK)
    d.text((bx,by),t,font=f,fill=GOLD if kind=='sq' else WH)
    if sub: d.text((bx,by+fs+8),sub,font=R(int(fs*.68)),fill=(205,205,205))
def legend(d,im,lines):
    lx,ly=40,im.height-60-len(lines)*58
    d.rounded_rectangle([lx,ly-20,im.width-40,im.height-36],14,fill=INK)
    for i,(kind,t) in enumerate(lines):
        y=ly+i*58+14
        if kind=='dash':
            for k in range(3): d.line([(lx+28+k*14,y),(lx+36+k*14,y)],fill=GOLD,width=9)
        elif kind=='line': d.line([(lx+28,y),(lx+68,y)],fill=WH,width=7)
        elif kind=='band': d.rectangle([lx+28,y-14,lx+68,y+14],fill=(120,100,60))
        d.text((lx+(90 if kind else 30),y-24),t,font=R(32 if kind else 26),fill=WH if kind else (170,170,170))
    d.text((im.width-30,30),'© Mapbox © OpenStreetMap © Maxar',font=R(28),fill=WH,anchor='ra')
def dashed(d,pts,col,w,seg=34,gap=22):
    for (x1,y1),(x2,y2) in zip(pts,pts[1:]):
        L=math.hypot(x2-x1,y2-y1); n=int(L//(seg+gap))+1
        for k in range(n):
            a=k*(seg+gap)/L; b=min(1,(k*(seg+gap)+seg)/L)
            if a>=1: break
            d.line([(x1+(x2-x1)*a,y1+(y2-y1)*a),(x1+(x2-x1)*b,y1+(y2-y1)*b)],fill=col,width=w)
G=(127.3812,36.3574); S=(127.4031,36.3225); TB=(127.3855,36.3469); YM=(127.3930,36.3382)
ROUTE=[G,TB,YM,(127.3985,36.3290),S]
L=sum(hav(a,b) for a,b in zip(ROUTE,ROUTE[1:])); print('route km %.2f straight %.2f'%(L,hav(G,S)))
# 1) 예상 노선 위성지도
cl=(127.3930,36.3360,13.35,800,1000); im=base(*cl,'b1.jpg'); P=proj(*cl); d=ImageDraw.Draw(im,'RGBA')
pts=[P(*p) for p in ROUTE]
d.line(pts,fill=(200,164,92,70),width=150,joint='curve')
dashed(d,pts,GOLD,12)
x,y=P(*G); label(d,x,y,'정부대전청사','CTX 현재 종점(정부청사역 일대)',40,-150,'sq',50)
x,y=P(*S); label(d,x,y,'서대전역','연장 종점 · 호남선 KTX·환승센터 계획',-40,40,'sq',50)
x,y=P(*TB); label(d,x,y,'탄방역','도시철도 1호선',40,-30,'ci',38)
x,y=P(*YM); label(d,x,y,'용문역','도시철도 1호선',40,-30,'ci',38)
mx,my=P(127.3962,36.3335); t='중간 정거장 1곳 신설 · 위치 미정'; tw=d.textlength(t,font=B(40))
d.rounded_rectangle([mx-tw-60,my-30,mx-20,my+40],10,fill=(17,17,17,235)); d.text((mx-tw-40,my-24),t,font=B(40),fill=GOLD)
legend(d,im,[('dash','브동산 추정 경로 — 두 종점 사이를 도시철도 1호선 축으로 가정'),('band','오차 범위(약 ±0.7km) · 공식 노선도 미공개'),('', '약 5km 복선전철·정거장 1곳 신설(공청회안·대전시 발표) · 실제 노선 아님 · 브동산 작성')])
im.save('map-route.jpg',quality=86)
# 2) CTX 전체 개략
K={'정부대전청사':(127.3812,36.3574),'정부세종청사':(127.2645,36.5039),'조치원':(127.2972,36.6010),'오송':(127.3278,36.6208),'청주공항':(127.4975,36.7156)}
cl=(127.39,36.50,9.95,800,1000); im=base(*cl,'b2.jpg',dark=0.38); P=proj(*cl); d=ImageDraw.Draw(im,'RGBA')
d.line([P(*v) for v in K.values()],fill=WH,width=9,joint='curve')
dashed(d,[P(*K['정부대전청사']),P(*S)],GOLD,14,seg=24,gap=14)
off={'정부대전청사':(40,-60),'정부세종청사':(-40,-40),'조치원':(-40,-40),'오송':(40,-40),'청주공항':(-40,40)}
for n,v in K.items():
    x,y=P(*v); label(d,x,y,n,'',*off[n],'ci',44)
x,y=P(*S); label(d,x,y,'서대전역','이번 연장 구간(약 5km)',40,10,'sq',46)
legend(d,im,[('line','CTX 본선(정부대전청사~세종~조치원~오송~청주공항) 개략'),('dash','5차 철도망 공청회안 신규 반영: 서대전역 연장'),('', '역 위치는 역·청사 좌표 기준 개략 · 실제 선형 아님 · 브동산 작성')])
im.save('map-ctx.jpg',quality=86); print('ok')
