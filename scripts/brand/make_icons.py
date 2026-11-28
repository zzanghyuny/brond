# 브동산 파비콘·공유 이미지·프로필 이미지 생성 (2026.11.29 Paul B안: 검정 바탕 황동 브). 사용법: python3 scripts/brand/make_icons.py <출력폴더>
from PIL import Image, ImageDraw, ImageFont
import sys, os
import glob as _g
FONT_DIRS=['/home/claude/dl/fonts','/tmp/nanum','/usr/share/fonts']
def _font(n):
    for d in FONT_DIRS:
        h=_g.glob(d+'/**/'+n,recursive=True)
        if h: return h[0]
    raise SystemExit('나눔고딕 폰트 '+n+' 를 찾지 못했습니다 (FONT_DIRS에 경로 추가)')
F_XB=_font('NanumGothic-ExtraBold.ttf')
F_RG=_font('NanumGothic-Regular.ttf')
INK=(17,17,17); BRASS=(200,164,92); GREY=(138,138,138); WHITE=(255,255,255)
out=sys.argv[1]; os.makedirs(out,exist_ok=True)

def icon(size, radius_ratio=0.21, scale=4):
    S=size*scale
    im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,S-1,S-1],radius=int(S*radius_ratio),fill=INK)
    f=ImageFont.truetype(F_XB,int(S*0.62))
    b=d.textbbox((0,0),'브',font=f)
    w,h=b[2]-b[0],b[3]-b[1]
    d.text(((S-w)/2-b[0],(S-h)/2-b[1]),'브',font=f,fill=BRASS)
    return im.resize((size,size),Image.LANCZOS)

def square(size):  # full-bleed (no rounding) for profiles / apple
    S=size
    im=Image.new('RGB',(S,S),INK); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(F_XB,int(S*0.55))
    b=d.textbbox((0,0),'브',font=f); w,h=b[2]-b[0],b[3]-b[1]
    d.text(((S-w)/2-b[0],(S-h)/2-b[1]),'브',font=f,fill=BRASS)
    return im

# favicon.ico (16,32,48) rounded
icon(48).save(f'{out}/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
icon(32).save(f'{out}/favicon-32.png')
icon(16).save(f'{out}/favicon-16.png')
square(180).save(f'{out}/apple-touch-icon.png')
icon(192).save(f'{out}/icon-192.png')
icon(512).save(f'{out}/icon-512.png')
# profile 800x800 (YouTube/Naver crop circle -> keep glyph centered)
square(800).save(f'{out}/profile-800.png')

# OG 1200x630
W,H=1200,630
im=Image.new('RGB',(W,H),INK); d=ImageDraw.Draw(im)
fb=ImageFont.truetype(F_XB,150); fr=ImageFont.truetype(F_RG,150)
x0=110; y0=150
d.text((x0,y0),'브',font=fb,fill=WHITE)
bw=d.textlength('브',font=fb)
d.text((x0+bw+4,y0),'동산',font=fr,fill=(200,200,200))

ft=ImageFont.truetype(F_XB,54)
d.text((x0,y0+250),'청약 적정가, 숫자로.',font=ft,fill=BRASS)
fs=ImageFont.truetype(F_RG,30)
d.text((x0,H-80),'www.brandongsan.com',font=fs,fill=GREY)
im.save(f'{out}/og-image.png',optimize=True)
