import math, subprocess, os, concurrent.futures as cf
from PIL import Image, ImageDraw, ImageFont
T=open('token').read().strip(); os.makedirs('fly',exist_ok=True)
K=[(127.3830,36.3610,14.6,155,50,'정부대전청사 · CTX 현재 종점'),
   (127.3858,36.3465,15.2,155,58,'탄방 일대 · 도시철도 1호선 탄방역'),
   (127.3930,36.3382,15.3,150,58,'용문 일대 · 도시철도 1호선 용문역'),
   (127.3985,36.3292,15.3,145,58,'중간 정거장 1곳 신설 · 위치 미정'),
   (127.4031,36.3232,15.8,120,55,'서대전역 · 연장 종점(호남선 KTX)'),
   (127.4031,36.3225,15.2,60,45,'서대전역 · 복합환승센터 계획(광역교통시행계획안)')]
N=18; frames=[]
for i in range(len(K)-1):
    a,b=K[i],K[i+1]
    for j in range(N):
        t=j/N; e=t*t*(3-2*t); f=[a[k]+(b[k]-a[k])*e for k in range(5)]
        if abs(b[3]-a[3])>180: pass
        frames.append((f,a[5] if t<0.5 else b[5]))
frames.append((list(K[-1][:5]),K[-1][5]))
def get(idx):
    (lon,lat,z,br,p),lab=frames[idx]; out=f'fly/r{idx:03d}.jpg'
    url=f"https://api.mapbox.com/styles/v1/mapbox/satellite-v9/static/{lon:.5f},{lat:.5f},{z:.2f},{br:.1f},{p:.1f}/1280x720?access_token={T}&attribution=false&logo=false"
    for _ in range(4):
        if os.path.exists(out) and os.path.getsize(out)>20000: break
        subprocess.run(['curl','-s','-m','90','-o',out,url])
    im=Image.open(out).convert('RGB'); d=ImageDraw.Draw(im)
    Bf=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',40); Rf=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',22)
    tw=d.textlength(lab,font=Bf); d.rectangle([40,600,40+tw+40,672],fill=(17,17,17)); d.rectangle([40,600,48,672],fill=(200,164,92))
    d.text((62,606),lab,font=Bf,fill=(255,255,255))
    d.text((40,30),'위성사진 비행 영상(드론 시점 재현) · 브동산',font=Rf,fill=(255,255,255))
    d.text((1280-380,688),'© Mapbox © OpenStreetMap © Maxar',font=Rf,fill=(255,255,255))
    im.save(f'fly/f{idx:03d}.jpg',quality=90)
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(get,range(len(frames))))
print(len(frames))
