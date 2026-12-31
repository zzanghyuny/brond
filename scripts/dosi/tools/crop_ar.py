import glob,numpy as np
from PIL import Image
P='/tmp/claude-tool-results/*/mcp-claude-in-chrome-blob-'
M={'yd6/cm/z_516':('vl8481',(8,8,1084,1088)),'yd6/cm/z_field':('gmff1n',(46,34,1058,1055)),'yd6/cm/z_fly':('1l427u',(64,34,1052,1036)),
'tp6/cm/z_tents':('bslkad',(34,34,1060,1056)),'tp6/cm/z_cheong':('vs5mvb',(34,34,1040,1058)),'tp6/cm/z_model':('dn0jba',(50,204,1060,856)),
'tp6/cm/z_houses':('ipx51m',(34,34,1060,1058)),'tp6/cm/z_market':('tzh8lz',(34,216,1032,886)),'yd6/cm/z_apt':('3a5vp2',(34,42,1060,1055)),
'yd6/cm/z_crowd':('6rvqz1',(92,206,1060,886)),'yd6/cm/z_dike':('06ehxx',(34,142,1060,950)),'yd6/cm/z_tower':('d6h5zq',(34,164,1060,930))}
for k,(h,b) in M.items():
    f=glob.glob(P+f'*{h}*')[0]; im=Image.open(f).convert('RGB').crop(b); s=1920/im.width
    im.resize((1920,int(im.height*s)),Image.LANCZOS).save(f'/home/claude/media/photos_{k}.jpg',quality=93); print(k,im.size)
