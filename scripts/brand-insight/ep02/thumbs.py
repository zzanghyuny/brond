import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from paths import WORK as WK, SCRIPTS

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
import vid, gfx
from gfx import F
C=WK + '/src/commons/'
def fit(p,w,h,cx=.5,cy=.5):
    im=Image.open(p).convert('RGB'); s=max(w/im.width,h/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=int((im.width-w)*cx); y=int((im.height-h)*cy); return im.crop((x,y,x+w,y+h))
def grad(im, x0, x1, a0, a1):
    W,H=im.size; g=Image.new('L',(W,1))
    for x in range(W): t=min(1,max(0,(x-x0)/(x1-x0))); g.putpixel((x,0),int(255*(a0+(a1-a0)*t)))
    im.paste(Image.new('RGB',(W,H),(8,8,9)),(0,0),g.resize((W,H)))
# 메인 1280x720
im=fit(C+'apple_mbs.jpg',1280,720,.75,.5); im=ImageEnhance.Brightness(im).enhance(.75)
grad(im,0,820,.92,0.0)
d=ImageDraw.Draw(im)
d.text((70,90),'BRAND INSIGHT EP.02',font=F('b',30),fill=vid.BRASS)
y=150
for ln in ['매장은 왜','미술관이 될까?']:
    d.text((66,y),ln,font=F('xb',112),fill=vid.INK); y+=130
d.rounded_rectangle((70,445,600,535),radius=14,fill=vid.BRASS)
d.text((335,490),'팔 자리를 줄였더니 1조',font=F('xb',40),fill=(8,8,9),anchor='mm')
d.text((70,600),'더현대 서울 · 프라다 · 애플 · 젠틀몬스터',font=F('m',32),fill=vid.SOFT)
fb,fr=F('xb',40),F('r',40); x=1280-60-d.textlength('브',font=fb)-d.textlength('동산',font=fr)
d.text((x,660),'브',font=fb,fill=vid.INK,anchor='lm'); d.text((x+d.textlength('브',font=fb)+1,660),'동산',font=fr,fill=vid.SOFT,anchor='lm')
im.save(WK + '/out/EP02_main-thumbnail.jpg',quality=92)
def vthumb(src,lines,kicker,out,cx=.5,cy=.5,sub=None):
    W,H=1080,1920; im=fit(src,W,H,cx,cy); im=ImageEnhance.Brightness(im).enhance(.55)
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov); od.rectangle((0,560,W,1340),fill=(8,8,9,170)); im=im.convert('RGBA'); im.alpha_composite(ov); im=im.convert('RGB')
    d=ImageDraw.Draw(im); y=640
    d.text((W/2,y),kicker,font=F('b',40),fill=vid.BRASS,anchor='mm'); y+=90
    for ln in lines: d.text((W/2,y),ln,font=F('xb',118),fill=vid.INK,anchor='ma'); y+=140
    if sub: d.text((W/2,y+30),sub,font=F('m',44),fill=vid.SOFT,anchor='ma')
    fb,fr=F('xb',44),F('r',44); tw=d.textlength('브',font=fb)+d.textlength('동산',font=fr); x=W/2-tw/2
    d.text((x,1270),'브',font=fb,fill=vid.INK,anchor='lm'); d.text((x+d.textlength('브',font=fb)+1,1270),'동산',font=fr,fill=vid.SOFT,anchor='lm')
    im.save(out,quality=92)
import subprocess
vthumb(WK+'/work/stills/mall_a.jpg',['팔 자리를','절반으로 줄인','백화점'],'BRAND INSIGHT EP.02',WK + '/out/EP02_shortA-thumbnail.jpg',sub='33개월 만에 연매출 1조')
subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','4','-i',WK + '/src/pexels/p_lux_a.mp4','-frames:v','1',WK + '/work/lux_still.jpg'])
vthumb(WK + '/work/lux_still.jpg',['매장이','지갑을 여는','3단계'],'BRAND INSIGHT EP.02',WK + '/out/EP02_shortB-thumbnail.jpg')
print('ok')
