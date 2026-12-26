import sys,os,subprocess
from PIL import Image,ImageDraw,ImageFont
k,mode=sys.argv[1],sys.argv[2]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
items=[]
if mode=='cm':
    d=f'/home/claude/media/photos_{k}6/cm/'
    for n in sorted(os.listdir(d),key=lambda s:(len(s),s)):
        items.append((n[:-4],Image.open(d+n).convert('RGB')))
else:
    d=f'/home/claude/media/pexels_{k}6/'
    for n in sorted(os.listdir(d)):
        t='/tmp/f.jpg'; subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',d+n,'-frames:v','1','-vf','scale=480:-1',t])
        try: items.append((n[3:-4],Image.open(t).convert('RGB')))
        except: pass
W=320;H=200;C=6;R=(len(items)+C-1)//C
S=Image.new('RGB',(C*W,R*H),'black');dr=ImageDraw.Draw(S)
for i,(lab,im) in enumerate(items):
    im.thumbnail((W-4,H-4));x=(i%C)*W;y=(i//C)*H;S.paste(im,(x+2,y+2));dr.text((x+6,y+6),lab,fill='yellow',font=F,stroke_width=2,stroke_fill='black')
S.save(f'/tmp/cs_{k}_{mode}.jpg',quality=80);print(len(items))
