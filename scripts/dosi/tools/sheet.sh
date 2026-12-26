#!/bin/bash
cd $1; python3 - <<'P'
from PIL import Image;import glob,re
fs=sorted(glob.glob('check_*.jpg'),key=lambda f:[int(x) for x in re.findall(r'\d+',f)]); C=4
S=Image.new('RGB',(C*480,((len(fs)+C-1)//C)*270))
for i,f in enumerate(fs): S.paste(Image.open(f).convert('RGB').resize((478,268)),((i%C)*480,(i//C)*270))
S.save('/tmp/chk.jpg',quality=85); print(len(fs))
P
