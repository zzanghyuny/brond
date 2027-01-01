# -*- coding: utf-8 -*-
"""교통 노선 시리즈 공통 생성기 (2026.12.11).
노선 한 편 = scripts/rail/<slug>/ep.py(EP 설정) + body.html(사이트 본문) + naver.html(네이버 원고).
사용: python3 scripts/rail/rail.py <slug> maps|neon|fly|post|register|shorts-script|all
지도는 2026.12.11부터 네온 스타일(scripts/rail/neon.py, maps 스펙에 neon=True). 쇼츠 장면 src=('neon', 이름, 0, 999)로 neon_anim 프레임을 쓴다.
지도·비행 영상은 Mapbox 위성(토큰 /home/claude/hub/token, 커밋 금지). 경로는 브동산 추정, 오차·'실제 노선 아님' 표기 필수.
"""
import os, sys, re, math, json, subprocess, importlib.util, shutil
import concurrent.futures as cf
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
TOKEN = open(os.environ.get('MAPBOX_TOKEN_FILE', '/home/claude/hub/token')).read().strip()
B = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', s)
R = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', s)
GOLD = (200, 164, 92); WH = (255, 255, 255); INK = (17, 17, 17)
COLORS = {'gold': GOLD, 'white': WH, 'grey': (170, 170, 170), 'red': (214, 96, 77), 'blue': (110, 160, 220), 'green': (120, 190, 130)}


def load_ep(slug):
    p = os.path.join(HERE, slug, 'ep.py')
    spec = importlib.util.spec_from_file_location('ep_' + slug.replace('-', '_'), p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.EP


def work(slug):
    d = f'/home/claude/rail/{slug}'; os.makedirs(d, exist_ok=True); return d


def imgdir(slug):
    d = os.path.join(ROOT, 'posts', 'images', slug); os.makedirs(d, exist_ok=True); return d


# ---------- 지도 ----------
def hav(a, b):
    la1, lo1, la2, lo2 = map(math.radians, [a[1], a[0], b[1], b[0]])
    return 2 * 6371 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))


def path_km(pts): return sum(hav(a, b) for a, b in zip(pts, pts[1:]))


def proj(clon, clat, z, w, h):
    s = 512 * 2 ** z
    f = lambda la: (1 - math.log(math.tan(math.radians(la)) + 1 / math.cos(math.radians(la))) / math.pi) / 2 * s
    return lambda lon, lat: ((((lon + 180) / 360 * s - (clon + 180) / 360 * s) + w / 2) * 2, ((f(lat) - f(clat)) + h / 2) * 2)


def dashed(d, pts, col, w, seg=34, gap=22):
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1) or 1; n = int(L // (seg + gap)) + 1
        for k in range(n):
            a = k * (seg + gap) / L; b = min(1, (k * (seg + gap) + seg) / L)
            if a >= 1: break
            d.line([(x1 + (x2 - x1) * a, y1 + (y2 - y1) * a), (x1 + (x2 - x1) * b, y1 + (y2 - y1) * b)], fill=col, width=w)


def label(d, x, y, t, sub, dx, dy, kind='ci', fs=44):
    if kind == 'sq': d.rectangle([x - 20, y - 20, x + 20, y + 20], fill=GOLD, outline=INK, width=5)
    elif kind == 'ci': d.ellipse([x - 15, y - 15, x + 15, y + 15], fill=WH, outline=INK, width=5)
    elif kind == 'dot': d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=WH, outline=INK, width=3)
    f = B(fs); tw = max(d.textlength(t, font=f), d.textlength(sub, font=R(int(fs * .68))) if sub else 0)
    bx = x + dx if dx >= 0 else x + dx - tw; by = y + dy
    d.rounded_rectangle([bx - 14, by - 8, bx + tw + 14, by + fs + 12 + (int(fs * .9) if sub else 0)], 8, fill=INK)
    d.text((bx, by), t, font=f, fill=GOLD if kind == 'sq' else WH)
    if sub: d.text((bx, by + fs + 8), sub, font=R(int(fs * .68)), fill=(205, 205, 205))


def legend(d, im, lines):
    lx, ly = 40, im.height - 60 - len(lines) * 58
    d.rounded_rectangle([lx, ly - 20, im.width - 40, im.height - 36], 14, fill=INK)
    for i, (kind, col, t) in enumerate(lines):
        y = ly + i * 58 + 14; c = COLORS.get(col, GOLD)
        if kind == 'dash':
            for k in range(3): d.line([(lx + 28 + k * 14, y), (lx + 36 + k * 14, y)], fill=c, width=9)
        elif kind == 'line': d.line([(lx + 28, y), (lx + 68, y)], fill=c, width=7)
        elif kind == 'band': d.rectangle([lx + 28, y - 14, lx + 68, y + 14], fill=(120, 100, 60))
        d.text((lx + (90 if kind else 30), y - 24), t, font=R(32 if kind else 26), fill=WH if kind else (170, 170, 170))
    d.text((im.width - 30, 30), '© Mapbox © OpenStreetMap © Maxar', font=R(28), fill=WH, anchor='ra')


def render_map(spec, out, tmp):
    clon, clat, z, w, h = spec['center']
    url = f"https://api.mapbox.com/styles/v1/mapbox/satellite-v9/static/{clon},{clat},{z},0/{w}x{h}@2x?access_token={TOKEN}&attribution=false&logo=false"
    for _ in range(3):
        subprocess.run(['curl', '-s', '-m', '90', '-o', tmp, url])
        if os.path.exists(tmp) and os.path.getsize(tmp) > 50000: break
    im = Image.open(tmp).convert('RGB'); im = Image.blend(im, Image.new('RGB', im.size, (0, 0, 0)), spec.get('dark', 0.34))
    P = proj(clon, clat, z, w, h); d = ImageDraw.Draw(im, 'RGBA')
    for ln in spec.get('lines', []):
        pts = [P(*p) for p in ln['pts']]; c = COLORS.get(ln.get('color', 'gold'), GOLD)
        if ln.get('band'): d.line(pts, fill=(200, 164, 92, 70), width=ln['band'], joint='curve')
        if ln.get('kind', 'line') == 'dash': dashed(d, pts, c, ln.get('width', 12))
        else: d.line(pts, fill=c, width=ln.get('width', 9), joint='curve')
    for n in spec.get('notes', []):
        mx, my = P(*n['at']); t = n['text']; f = B(n.get('fs', 40)); tw = d.textlength(t, font=f)
        x0 = mx + n.get('dx', 20) if n.get('dx', 20) >= 0 else mx + n['dx'] - tw
        d.rounded_rectangle([x0 - 20, my - 30, x0 + tw + 20, my + 40], 10, fill=(17, 17, 17, 235)); d.text((x0, my - 24), t, font=f, fill=GOLD)
    for p in spec.get('points', []):
        x, y = P(*p['at']); label(d, x, y, p['name'], p.get('sub', ''), p.get('dx', 40), p.get('dy', -40), p.get('kind', 'ci'), p.get('fs', 44))
    legend(d, im, spec.get('legend', []))
    im.save(out, quality=86)


def maps(slug):
    EP = load_ep(slug); W = work(slug); I = imgdir(slug)
    for name, spec in EP['maps'].items():
        if spec.get('neon'):  # 2026.12.11 Paul: 앞으로 네온 위성지도(예시 스타일)가 기본
            import neon; neon.still(spec, os.path.join(I, name), os.path.join(W, '_sat_' + name)); print('neon map', name); continue
        render_map(spec, os.path.join(I, name), os.path.join(W, '_base_' + name))
        print('map', name)
    for k, v in EP.get('route_km', {}).items(): print('km', k, round(path_km(v), 2))


# ---------- 위성 비행 영상 ----------
def fly(slug):
    EP = load_ep(slug); W = work(slug); fd = os.path.join(W, 'fly'); os.makedirs(fd, exist_ok=True)
    K = EP['fly']; N = EP.get('fly_n', 18); frames = []
    for i in range(len(K) - 1):
        a, b = K[i], K[i + 1]
        for j in range(N):
            t = j / N; e = t * t * (3 - 2 * t); f = [a[k] + (b[k] - a[k]) * e for k in range(5)]
            frames.append((f, a[5] if t < 0.5 else b[5]))
    frames.append((list(K[-1][:5]), K[-1][5]))
    Bf = B(40); Rf = R(22)

    def get(idx):
        (lon, lat, z, br, p), lab = frames[idx]; raw = f'{fd}/r{idx:03d}.jpg'
        url = f"https://api.mapbox.com/styles/v1/mapbox/satellite-v9/static/{lon:.5f},{lat:.5f},{z:.2f},{br:.1f},{p:.1f}/1280x720?access_token={TOKEN}&attribution=false&logo=false"
        for _ in range(4):
            if os.path.exists(raw) and os.path.getsize(raw) > 20000: break
            subprocess.run(['curl', '-s', '-m', '90', '-o', raw, url])
        im = Image.open(raw).convert('RGB'); d = ImageDraw.Draw(im)
        tw = d.textlength(lab, font=Bf); d.rectangle([40, 600, 40 + tw + 40, 672], fill=INK); d.rectangle([40, 600, 48, 672], fill=GOLD)
        d.text((62, 606), lab, font=Bf, fill=WH)
        d.text((40, 30), '위성사진 비행 영상(드론 시점 재현) · 브동산', font=Rf, fill=WH)
        d.text((1280 - 380, 688), '© Mapbox © OpenStreetMap © Maxar', font=Rf, fill=WH)
        im.save(f'{fd}/f{idx:03d}.jpg', quality=90)
    with cf.ThreadPoolExecutor(4) as ex: list(ex.map(get, range(len(frames))))
    q = ['ffmpeg', '-nostdin', '-v', 'error', '-y', '-framerate', '6']
    subprocess.run(q + ['-i', f'{fd}/f%03d.jpg', '-vf', 'minterpolate=fps=30:mi_mode=blend,format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', f'{W}/flyover.mp4'], check=True)
    I = imgdir(slug)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f'{W}/flyover.mp4', '-c:v', 'libx264', '-crf', '28', '-preset', 'veryfast', '-an', f'{I}/drone-flyover.mp4'], check=True)
    sf = f'/tmp/rail-fly-{slug}'; shutil.rmtree(sf, ignore_errors=True); os.makedirs(sf)
    subprocess.run(q + ['-i', f'{fd}/r%03d.jpg', '-vf', 'minterpolate=fps=24:mi_mode=blend,crop=720:720,scale=1080:1080', '-q:v', '3', f'{sf}/%04d.jpg'], check=True)
    for name, idx in EP.get('stills', {}).items(): shutil.copy(f'{fd}/f{idx:03d}.jpg', f'{I}/{name}')
    print('frames', len(frames), 'shorts frames', len(os.listdir(sf)))


# ---------- 네온 애니메이션(쇼츠 1080×1080 프레임 + 사이트용 짧은 영상) ----------
def neon_anim(slug):
    import neon
    EP = load_ep(slug); W = work(slug); I = imgdir(slug)
    for name, spec in EP.get('neon_anim', {}).items():
        d = f'/tmp/rail-neon-{slug}/{name}'; shutil.rmtree(d, ignore_errors=True)
        n = neon.frames(spec, d, os.path.join(W, f'_sat_anim_{name}.jpg'), dur=spec.get('dur', 8), fps=24)
        print('neon frames', name, n)
        if spec.get('site_clip'):
            neon.clip(spec, os.path.join(I, spec['site_clip']), os.path.join(W, f'_sat_anim_{name}.jpg'), dur=spec.get('dur', 8))
            print('neon clip', spec['site_clip'])


# ---------- 사이트 글 ----------
def post(slug):
    EP = load_ep(slug); IMG = f'images/{slug}/'
    def fig(f, alt, cap): return f'<figure class="rf"><img src="{IMG}{f}" alt="{alt}" loading="lazy" style="width:100%;display:block;"><figcaption>{cap}</figcaption></figure>'
    src = open(os.path.join(ROOT, 'posts', 'ctx-seodaejeon.html'), encoding='utf8').read()
    head = src[:src.find('<body')]
    head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="https://www.brandongsan.com/posts/{slug}.html">', head)
    head = re.sub(r'<title>.*?</title>', f"<title>{EP['title']}</title>", head, flags=re.S)
    head = re.sub(r'<meta name="description"[^>]*>', f"<meta name=\"description\" content=\"{EP['desc']}\">", head)
    head = re.sub(r'<meta property="og:[^>]*>\s*', '', head)
    head = re.sub(r'<!-- brand-icons -->.*?<!-- /brand-icons -->\s*', '', head, flags=re.S)
    body = open(os.path.join(HERE, '_head.html'), encoding='utf8').read() + open(os.path.join(HERE, slug, 'body.html'), encoding='utf8').read() + open(os.path.join(HERE, '_foot.html'), encoding='utf8').read()
    body = body.replace('{SUBLINE}', EP['subline']).replace('2026. 12. 10', EP['date'].replace('-', '. '))
    body = re.sub(r'\{fig:([^|]+)\|([^|]+)\|([^}]+)\}', lambda m: fig(m.group(1), m.group(2), m.group(3)), body)
    body = body.replace('{IMG}', IMG).replace('{TITLE}', EP['title']).replace('{TAGNO}', EP['tagno'])
    open(os.path.join(ROOT, 'posts', slug + '.html'), 'w', encoding='utf8').write(head + body)
    print('post', slug)


def register(slug):
    EP = load_ep(slug); T = EP['title']
    s = open(os.path.join(ROOT, 'posts-data.js'), encoding='utf-8').read()
    if f'id: "{slug}"' not in s:
        line = f'  {{ id: "{slug}", category: "realestate", region: "{EP["region"]}", tag: "{EP["tagno"]}", title: "{T}", date: "{EP["date"]}", dateLabel: "{EP["date"].replace("-", ". ")}", url: "posts/{slug}.html", thumb: "posts/images/{slug}/thumb.jpg", preview: `{EP["preview"]}` }},\n'
        i = s.index('  { id: "ctx-seodaejeon"'); s = s[:i] + line + s[i:]; open(os.path.join(ROOT, 'posts-data.js'), 'w', encoding='utf-8').write(s)
    s = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
    if f'posts/{slug}.html' not in s:
        s = s.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n', f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>https://www.brandongsan.com/posts/{slug}.html</loc><lastmod>{EP["date"]}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n', 1)
        open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(s)
    s = open(os.path.join(ROOT, 'feed.xml'), encoding='utf-8').read()
    if f'posts/{slug}.html' not in s and '    <item>' in s:  # 2027.1.1~ 피드·사이트맵은 curate.py가 관리(형식이 다르면 건너뜀)
        item = f'''    <item>
      <title>{T}</title>
      <link>https://www.brandongsan.com/posts/{slug}.html</link>
      <guid isPermaLink="true">https://www.brandongsan.com/posts/{slug}.html</guid>
      <pubDate>{EP["pubdate"]}</pubDate>
      <category>부동산이야기</category>
      <category>{EP["region"]}</category>
      <description>{EP["desc"]}</description>
    </item>
'''
        i = s.index('    <item>'); s = s[:i] + item + s[i:]; open(os.path.join(ROOT, 'feed.xml'), 'w', encoding='utf-8').write(s)
    m = json.load(open(os.path.join(ROOT, 'posts-manifest.json'), encoding='utf-8'))
    if not any(p['slug'] == slug for p in m['posts']):
        n = max(p.get('number') or 0 for p in m['posts']) + 1
        m['posts'].insert(0, {"slug": slug, "number": n, "title": T, "category": "부동산", "naver_category": "부동산정보", "date": EP['date'], "site_url": f"https://www.brandongsan.com/posts/{slug}.html", "naver_html": f"naver-html/{slug}.html", "naver_title": EP['naver_title'], "naver_tags": EP['tags'], "cover_candidates": [f"https://www.brandongsan.com/posts/images/{slug}/{EP['cover']}"], "naver_published": False, "naver_post_id": None, "published_at": None})
        json.dump(m, open(os.path.join(ROOT, 'posts-manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for cmd in (['python3', 'scripts/build_thumbs.py', slug], ['python3', 'scripts/coupang/apply_coupang.py', f'posts/{slug}.html'], ['python3', 'scripts/apply_brand_icons.py']):
        subprocess.run(cmd, cwd=ROOT, stdout=subprocess.DEVNULL)
    print('registered', slug)


# ---------- 쇼츠 (scripts/hub/make_shorts.py 틀에 설정만 바꿔 끼움) ----------
def shorts_script(slug):
    EP = load_ep(slug); S = EP['shorts']
    s = open(os.path.join(ROOT, 'scripts', 'hub', 'make_shorts.py'), encoding='utf-8').read()
    a = s.index("HEAD = "); b = s.index("if MODE == 'tts':")
    cfg = f"HEAD = {S['head']!r}; T1 = {S['t1']!r}; T2 = {S['t2']!r}\nFOOT = {S['foot']!r}; OUTNAME = {slug!r}\nTHUMB = {S['thumb']!r}\nSC = {S['sc']!r}\n\n"
    s = s[:a] + cfg + s[b:]
    s = s.replace("HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))", "HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))")
    s = s.replace("sys.path.insert(0, os.path.join(HERE, '..', 'shorts'))", "sys.path.insert(0, os.path.join(HERE, '..', '..', 'shorts'))")
    tag = slug.replace('-', '')[:10]
    s = s.replace("OUT = os.environ.get('HUB_OUT', '/tmp/hub-out/'); TTS = '/tmp/hub-tts/'", f"OUT = os.environ.get('HUB_OUT', '/home/claude/rail/{slug}/out/'); TTS = '/tmp/{tag}-tts/'")
    s = s.replace("FLY = '/tmp/hub-fly/'; IMG = os.path.join(ROOT, 'posts/images/transfer-centers-5th-plan/')", f"FLY = '/tmp/rail-fly-{slug}/'; IMG = os.path.join(ROOT, 'posts/images/{slug}/')")
    s = s.replace("    if src[0] == 'fit':", f"    if src[0] == 'neon':  # ('neon', 이름, 시작프레임, 끝프레임) 24fps 실시간 재생\n        d_ = '/tmp/rail-neon-{slug}/' + src[1] + '/'; n_ = len(os.listdir(d_)); i = min(src[3], src[2] + int(lt * 24))\n        return Image.open(d_ + '%04d.jpg' % max(1, min(n_, i))).convert('RGB')\n    if src[0] == 'fit':", 1)
    if EP.get('skycam'):  # 2026.12.17: 위성 이동 장면은 skycam(연속 카메라 + 위치 표기)으로
        s = s.replace("SC = ", f"SKYSPEC = {EP['skycam']!r}\nSC = ", 1)
        s = s.replace("        i = int(src[1] + (src[2] - src[1]) * p); return Image.open(FLY + '%04d.jpg' % max(1, min(N_FLY, i))).convert('RGB')",
            f"        return sky_frame(S, lt)")
        s = s.replace("def visual(S, lt):", f"""_sky = {{}}
def sky_frame(S, lt):
    if 'c' not in _sky:
        sys.path.insert(0, os.path.join(HERE, '..')); import skycam
        _sky['c'] = skycam.SkyCam(SKYSPEC, {slug!r}); fl = [x for x in SC if x['src'][0] == 'fly']; a = 0.0
        for x in fl: x['_f0'] = a; a += x['_dur']
        _sky['T'] = a
    return _sky['c'].frame(min(1.0, (S['_f0'] + lt) / _sky['T']), S['_t0'] + lt)

def visual(S, lt):""", 1)
    s = s.replace('_hub_', f'_{tag}_').replace('/tmp/hub-still-', f'/tmp/{tag}-still-')
    p = os.path.join(HERE, slug, 'make_shorts.py'); open(p, 'w', encoding='utf-8').write(s)
    os.makedirs(f'/home/claude/rail/{slug}/out', exist_ok=True); print('shorts script', p)


if __name__ == '__main__':
    slug, what = sys.argv[1], sys.argv[2]
    steps = {'maps': maps, 'neon': neon_anim, 'fly': fly, 'post': post, 'register': register, 'shorts-script': shorts_script}
    for k in (steps if what == 'all' else [what]): steps[k](slug)
