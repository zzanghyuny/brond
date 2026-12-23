import sys; sys.path.insert(0,'/home/claude/zzanghyuny/brond/scripts/cardnews')
from cardkit import *; from PIL import ImageEnhance
im=Image.open('st_seoul.jpg').convert('RGB'); im=ImageEnhance.Brightness(im).enhance(.95); g=Image.new('L',(1,1920))
for y in range(1920): g.putpixel((0,y),int(255*max(.88*(1-y/1000) if y<1000 else 0,.9*min(1,max(0,(y-1050)/350)))))
im.paste(Image.new('RGB',im.size,'#04060a'),(0,0),g.resize(im.size)); d=ImageDraw.Draw(im); F=font
def c(y,t,w,s,f):
    fo=F(w,s)
    d.text((540,y),t,font=fo,fill=f,anchor='mm')
c(330,'수도권을 떠나는 공공기관','xb',78,'#f4f1ea'); c(570,'174곳','xb',360,'#FFD27A'); c(1380,'우리 지역엔','xb',150,'#f4f1ea'); c(1555,'어디가 올까?','xb',150,'#f4f1ea'); c(1720,'브동산','xb',48,'#e2c27c')
im.save('/mnt/user-data/outputs/gonggong/02_쇼츠-썸네일.png')
