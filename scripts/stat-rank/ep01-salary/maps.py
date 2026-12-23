import numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont
from data import *
BINS=[(8000,'8천만 이상',(255,214,120)),(6000,'6천만~',(214,160,70)),(5000,'5천만~',(168,116,48)),(4500,'4천5백만~',(132,94,48)),(4000,'4천만~',(98,76,50)),(3500,'3천5백만~',(70,61,50)),(0,'3천5백만 미만',(47,46,46))]
def color(v): return next(c for lo,_,c in BINS if v>=lo)
def proj(b,w,h,pad=0):
    x0,y0,x1,y1=b[0]*K,b[1],b[2]*K,b[3]; s=min((w-2*pad)/(x1-x0),(h-2*pad)/(y1-y0)); ox=(w-(x1-x0)*s)/2; oy=(h-(y1-y0)*s)/2
    return lambda x,y:(ox+(x-x0)*s, oy+(y1-y)*s)
def ulleung(key,p): return [(x-0.98*K,y-0.35) for x,y in p] if key[1]=='울릉군' else p
def national(w,h,mode='bins',upto=99,ss=2,bounds=(125.85,33.08,129.75,38.65),hl=None,line=(12,12,13)):
    im=Image.new('RGBA',(w*ss,h*ss),(0,0,0,0)); d=ImageDraw.Draw(im); P=proj(bounds,w*ss,h*ss)
    for key,ps in POLY.items():
        v=R[key]['avg']; bi=next(i for i,(lo,_,_) in enumerate(BINS) if v>=lo)
        c=BINS[bi][2] if len(BINS)-1-bi<=upto else (24,24,26)
        if hl is not None and key not in hl: c=(30,30,33)
        if hl is not None and key in hl: c=hl[key]
        for p in ps: d.polygon([P(x,y) for x,y in ulleung(key,p)],fill=c+(255,),outline=line+(255,),width=max(1,ss-1))
    return im.resize((w,h),Image.LANCZOS)
SB=(126.74,37.30,127.24,37.72)
def cen(key):
    from shapely.geometry import Polygon
    p=max(POLY[key],key=lambda q:Polygon(q).area); c=Polygon(p).representative_point() if key[1] not in('성남시',) else Polygon(p).centroid; return c.x,c.y
FP='/tmp/fonts/Pretendard-%s.otf'
def seoul(w,h,upto,ss=3,big=False):
    """upto위까지 공개된 상태의 수도권 순위 지도"""
    im=Image.new('RGBA',(w*ss,h*ss),(0,0,0,0)); d=ImageDraw.Draw(im); P=proj(SB,w*ss,h*ss,8*ss)
    top={(s['sido'],s['name']):s['rank'] for s in TOP}
    for key,ps in POLY.items():
        r=top.get(key); on=r and r>=upto; c=(200,164,92) if (r==upto) else (140,114,66) if on else (72,72,78) if key[0]=='서울' else (40,40,44)
        for p in ps: d.polygon([P(x,y) for x,y in p],fill=c+(255,),outline=(10,10,11,255),width=ss)
    f=ImageFont.truetype(FP%'ExtraBold',int((26 if not big else 34)*ss)); rr=(17 if not big else 24)*ss
    for key,r in sorted(top.items(),key=lambda x:-x[1]):
        if r<upto: continue
        x,y=P(*cen(key)); cur=r==upto and not big
        d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=(255,255,255,255) if cur else (10,10,11,255),outline=(200,164,92,255),width=2*ss); d.text((x,y),str(r),font=f if r<10 else ImageFont.truetype(FP%'ExtraBold',int((20 if not big else 28)*ss)),fill=(10,10,11,255) if cur else (244,241,234,255),anchor='mm')
    return im.resize((w,h),Image.LANCZOS)
if __name__=='__main__':
    a=Image.new('RGB',(1500,1130),(8,8,9)); m=national(790,1130); a.paste(m,(0,0),m); q=seoul(330,330,3); a.paste(q,(820,20),q); q=seoul(660,560,1,big=True); a.paste(q,(820,400),q); a.save('out/maps.png')
