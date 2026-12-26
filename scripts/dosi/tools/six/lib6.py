import sys, os, subprocess
sys.path.insert(0, '/home/claude/brond/scripts/dosi/lib'); sys.path.insert(0, '/home/claude/work')
import dosi_gfx as g
from PIL import Image
from naver_new import build
PI = '/home/claude/brond/posts/images/'
def _save(im, out, w=1000):
    im = im.convert('RGB')
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(out, quality=86)
def make_img(k, slug, name, src):
    d = PI + slug + '/'; os.makedirs(d, exist_ok=True); out = d + name
    t = src[0]
    if t == 'cm': _save(Image.open(f'/home/claude/media/photos_{k}6/cm/{src[1]}'), out)
    elif t == 'mb': _save(Image.open(f'/home/claude/media/mapbox_{k}6/{src[1]}'), out)
    elif t == 'px':
        tmp = f'/tmp/pxf_{src[1]}_{src[2]}.jpg'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(src[2]), '-i', f'/home/claude/media/pexels_{k}6/px_{src[1]}.mp4', '-frames:v', '1', '-q:v', '2', tmp], check=True)
        _save(Image.open(tmp), out)
    elif t == 'dg':
        name0, o, D = src[1], src[2], src[3]; W, H = 1428, 803
        def last(oo):
            fr = None
            for f in g.frames(name0, W, H, D, [0.0, 0.0, 0.0], oo, src[4] if len(src) > 4 else {}): fr = f
            return Image.frombytes('RGB', (W, H), fr)
        _save(last(o), out)
        base = out[:-6]
        oc = dict(o); oc.pop('side', None); im = last(oc)
        _save(im, base + '-c.jpg')
        w = im.resize((1000, 562), Image.LANCZOS); y0 = (562 - 333) // 2; w.crop((0, y0, 1000, y0 + 333)).save(base + '-w.jpg', quality=88)
def naver(k, meta, body, out):
    b2 = []
    for it in body:
        if it[0] == 'img':
            make_img(k, meta['slug'], it[1], it[4]); b2.append(it[:4])
        else: b2.append(it)
    os.makedirs(os.path.dirname(out), exist_ok=True); build(meta, b2, out)
