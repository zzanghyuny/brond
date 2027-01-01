#!/usr/bin/env python3
"""썸네일 — 검정 바탕 + 브동산 워드마크 + 큰 제목 + 현재 대장 위성사진 띠 + 황동 문구.  python3 thumb.py <작업폴더> <구 이름>"""
import json,sys
from PIL import Image,ImageDraw,ImageFont
d,g=sys.argv[1:3]; D=json.load(open(d+'/d.json')); F=lambda z,w='ExtraBold':ImageFont.truetype(f'/tmp/nanum/NanumGothic-{w}.ttf',z); im=Image.new('RGB',(1080,1920),(8,8,9)); q=ImageDraw.Draw(im)
def t(y,s,z,c,mw=960,w='ExtraBold'):
    while F(z,w).getlength(s)>mw: z-=2
    q.text((540,y),s,font=F(z,w),fill=c,anchor='mm')
k=D['L'][-1][1]; a=Image.open(f'{d}/z{k}.jpg').crop((0,120,1080,890)); im.paste(a,(0,720)); q.rectangle([0,716,1080,722],fill=(200,164,92)); q.rectangle([0,1488,1080,1494],fill=(200,164,92))
t(190,'브동산',50,(244,241,234)); t(300,'2004 → 2026 · 전용 84m² KB시세',40,(185,181,172),w='Bold'); t(440,g,150,(255,255,255)); t(600,'대장 아파트 변천사',112,(255,255,255))
v=lambda i,k:f"{D['C'][k]['s'][i]/1e4:.1f}억"; t(1600,f"{v(0,D['L'][0][1])} → {v(-1,k)}",130,(240,196,105)); t(1725,'1위는 몇 번이나 바뀌었을까?',50,(244,241,234),w='Bold'); im.save(d+'/thumb.png')
