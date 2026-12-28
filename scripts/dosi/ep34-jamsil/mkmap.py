import sys; sys.path.insert(0,'/home/claude/brond/scripts/dosi/lib'); sys.path.insert(0,'/home/claude/brond/scripts/dosi/ep34-jamsil')
import photo_fx as p, script as S, json
from PIL import Image
g=json.load(open(S.GEOP))
o=dict(map=S.MAP,cam=[(0,0,1010,680,1450)],steps=dict(old=(0,-9),water=(0,-9)),labels=[dict(t='잠실섬',xy=(1010,620),at=(0,-2),size=0)])
o['labels']=[]
f=None
for f in p.anim_flowmap(1920,1280,.4,[0],o,g): pass
Image.frombytes('RGB',(1920,1280),f).save(S.PH+'th_map.jpg',quality=93)
