"""기존 BRAND INSIGHT 네이버 원고(01_네이버원고.html)의 글·구성은 그대로 두고
표현(CSS·표·CSS 그래프·SVG)만 청약 언박싱 모바일 규격으로 바꾼다.
usage: python3 naver_restyle.py "<BRAND INSIGHT 폴더>" <출력폴더>"""
import os, re, sys, glob, shutil
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from naver_mobile import bar_chart, photo, font, FB, FR, ACC, INK

CSS = ("body{font:16px/1.7 system-ui,sans-serif;color:#000;max-width:720px;margin:auto;padding:16px;overflow-wrap:anywhere}"
       "h1{font-size:24px;line-height:1.4}h2{font-size:19px;margin:30px 0 16px}h3{font-size:15px}"
       "img{max-width:100%}")
TBL = 'style="width:100%;border-collapse:collapse;word-break:keep-all"'
CELL = 'style="border:1px solid #ccc;padding:6px;text-align:left"'
IMGS = '01_네이버원고-모바일판-이미지/'

def restyle_common(h):
    h = re.sub(r'<style>.*?</style>', '<style>' + CSS + '</style>', h, flags=re.S)
    h = re.sub(r'^font:.*\n', '', h, flags=re.M)
    h = h.replace('01_네이버원고-이미지/', IMGS)
    h = re.sub(r'<table>', '<table %s>' % TBL, h)
    h = re.sub(r'<(th|td)>', r'<\1 %s>' % CELL, h)
    h = re.sub(r'<p style="color:#8A8A8A;font-size:13px">', '<p style="color:#666;font-size:13px">', h)
    h = h.replace('#8A8A8A', '#666')
    h = re.sub(r'<p>(<img [^>]*?)style="width:100%;display:block;">', r'<p>\1style="width:100%;height:auto;display:block">', h)
    return h

# ---------- EP.04 전용: CSS 그래프·박스·SVG → PNG ----------
def card_png(path, title, sub, cards):
    W = 1000; pad = 48
    ft, fs, fl, fb = font(FB, 40), font(FR, 28), font(FB, 32), font(FB, 76)
    im = Image.new('RGB', (W, 520), 'white'); d = ImageDraw.Draw(im)
    d.text((pad, 40), title, font=ft, fill=INK)
    cw = (W - pad * 2 - 24) // 2
    for i, (name, big, small, hi) in enumerate(cards):
        x = pad + i * (cw + 24); y = 130
        d.rounded_rectangle((x, y, x + cw, y + 300), 16, fill=(17, 17, 17))
        d.text((x + 28, y + 26), name, font=fs, fill=(210, 210, 210))
        d.text((x + 28, y + 90), big, font=fb, fill=ACC)
        d.text((x + 28, y + 220), small, font=fs, fill=(230, 230, 230))
    d.text((pad, 460), sub, font=fs, fill=(90, 90, 90))
    im.save(path)

def flow_png(path, title, items, result):
    W = 1000; pad = 48
    ft, fs, fl = font(FB, 40), font(FR, 28), font(FB, 34)
    n = len(items); rows = (n + 1) // 2
    H = 130 + rows * 130 + 100 + 120
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    d.text((pad, 40), title, font=ft, fill=INK)
    cw = (W - pad * 2 - 20) // 2
    for i, (no, name) in enumerate(items):
        x = pad + (i % 2) * (cw + 20); y = 120 + (i // 2) * 130
        d.rounded_rectangle((x, y, x + cw, y + 110), 14, outline=(150, 150, 150), width=3)
        d.text((x + 24, y + 14), no, font=fs, fill=(139, 108, 48))
        d.text((x + 24, y + 54), name, font=fl, fill=INK)
    y = 120 + rows * 130 + 6
    d.polygon([(W // 2 - 22, y), (W // 2 + 22, y), (W // 2, y + 36)], fill=ACC)
    y += 60
    d.rounded_rectangle((pad, y, W - pad, y + 90), 14, fill=(17, 17, 17))
    tw = d.textlength(result, font=fl)
    d.text(((W - tw) / 2, y + 26), result, font=fl, fill=ACC)
    im.save(path)

def map_png(path):
    W, H = 1000, 640; k = W / 580
    im = Image.new('RGB', (W, H), (246, 245, 241)); d = ImageDraw.Draw(im)
    fs, fl, fb = font(FR, 28), font(FB, 34), font(FB, 40)
    d.rectangle((0, 0, W, 120), fill=(221, 226, 214))
    d.text((40, 38), 'Central Park 남쪽', font=fs, fill=(51, 51, 51))
    for yy in (230, 345, 460, 575): d.rectangle((0, yy - 7, W, yy + 7), fill=(225, 225, 225))
    d.rectangle((500 - 18, 120, 500 + 18, H), fill=ACC)
    for cy in (160, 470): d.ellipse((500 - 20, cy - 20, 500 + 20, cy + 20), fill=INK)
    d.line((520, 160, 600, 160), fill=(51, 51, 51), width=3)
    d.text((610, 118), 'APPLE', font=fb, fill=INK); d.text((610, 168), '767 Fifth Avenue', font=fs, fill=INK)
    d.line((480, 470, 400, 470), fill=(51, 51, 51), width=3)
    tw = d.textlength('NIKE', font=fb); d.text((390 - tw, 428), 'NIKE', font=fb, fill=INK)
    tw = d.textlength('650 Fifth Avenue', font=fs); d.text((390 - tw, 478), '650 Fifth Avenue', font=fs, fill=INK)
    d.text((530, 590), 'Fifth Avenue', font=fs, fill=(85, 85, 85))
    im.save(path)

def fig_text(fig):
    cap = re.search(r'<figcaption>(.*?)</figcaption>', fig, re.S)
    return re.sub(r'<[^>]+>', '', cap.group(1)).strip() if cap else ''

def ep04(h, idir):
    n = [0]
    def graph(m):
        fig = m.group(0); n[0] += 1
        title = re.search(r'<h3>(.*?)</h3>', fig).group(1)
        unit = (re.search(r'<div class="unit">(.*?)</div>', fig) or [None, ''])[1]
        cap = fig_text(fig)
        name = '차트%02d.png' % n[0]; path = os.path.join(idir, name)
        if 'class="duo"' in fig:
            cards = re.findall(r'<span>(.*?)</span><b>(.*?)</b><small>(.*?)</small>', fig)
            card_png(path, title, '', [(a, b, c, 0) for a, b, c in cards])
        elif 'class="nodes"' in fig:
            items = re.findall(r'<small>(\d+)</small><b>(.*?)</b>', fig)
            res = re.search(r'class="result">(.*?)</div>', fig).group(1)
            flow_png(path, title, items, res)
        elif '<svg' in fig:
            map_png(path)
        else:
            rows = []
            for lab, val, cls in re.findall(r'<div class="barlabel">(.*?)<strong>(.*?)</strong></div><div class="track"><div class="fill (.*?)"', fig):
                num = float(re.sub(r'[^0-9.]', '', val))
                rows.append((lab, num, '', 'accent' in cls, val))
            u = re.sub(r'단위:\s*', '', unit)
            suffix = '%' if u == '%' else ''
            sub = '단위: ' + u
            bar_chart(path, title, sub, [(a, b, c, d_) for a, b, c, d_, _ in rows], unit=suffix, maxv=max(r[1] for r in rows) * 1.0, fmt='{:,g}')
        alt = re.sub(r'<[^>]+>', '', title)
        out = '<p><img src="%s%s" alt="%s" style="width:100%%;height:auto;display:block"></p>' % (IMGS, name, alt)
        if cap: out += '<p style="font-size:13px;color:#666;text-align:center">%s</p>' % cap
        return out
    h = re.sub(r'<figure class="graph">.*?</figure>', graph, h, flags=re.S)
    # 사진 figure → p + 캡션
    def pic(m):
        fig = m.group(0)
        src = re.search(r'src="(.*?)"', fig).group(1); alt = re.search(r'alt="(.*?)"', fig).group(1)
        b = re.search(r'<figcaption><b>(.*?)</b><br>(.*?)</figcaption>', fig, re.S)
        cap = (b.group(1) + ' · ' + re.sub(r'<[^>]+>', '', b.group(2))) if b else fig_text(fig)
        return ('<p><img src="%s" alt="%s" style="width:100%%;height:auto;display:block"></p>'
                '<p style="font-size:13px;color:#666;text-align:center">%s</p>') % (src, alt, cap)
    h = re.sub(r'<figure><img.*?</figure>', pic, h, flags=re.S)
    h = re.sub(r'<header>.*?</header>', '', h, flags=re.S)
    h = re.sub(r'<p class="lead">(.*?)</p>', r'<p><b>\1</b></p>', h)
    h = re.sub(r'<p class="by">(.*?)</p>', r'<p style="color:#666;font-size:13px">\1</p>', h)
    h = re.sub(r'<p class="note">(.*?)</p>', r'<p style="font-size:13px;color:#666">\1</p>', h)
    h = re.sub(r'<div class="summary"><b>(.*?)</b><p>(.*?)</p></div>', r'<h2>\1</h2><p>\2</p>', h, flags=re.S)
    h = re.sub(r'<div class="draft">.*?</div>', '', h, flags=re.S)
    h = re.sub(r'</?(main|footer)[^>]*>', '', h)
    h = h.replace('<main class="wrap">', '')
    return h

def convert(src_dir, html_name, key, out):
    h = open(os.path.join(src_dir, html_name), encoding='utf-8').read()
    d = os.path.join(out, key); idir = os.path.join(d, IMGS.rstrip('/')); os.makedirs(idir, exist_ok=True)
    srcimgs = os.path.join(src_dir, '01_네이버원고-이미지')
    if key == 'EP04':
        h = re.sub(r'<style>.*?</style>', '<style>' + CSS + '</style>', h, flags=re.S)
        h = h.replace('01_네이버원고-이미지/', IMGS)
        h = ep04(h, idir)
        h = re.sub(r'<h2>(.*?)</h2>', r'<h2>\1</h2>', h)
    else:
        h = restyle_common(h)
    for f in os.listdir(srcimgs):
        p = os.path.join(srcimgs, f)
        if f.lower().endswith('.png'):
            shutil.copy(p, os.path.join(idir, f))      # 이미 1000px 차트
        elif f.lower().endswith(('.jpg', '.jpeg')):
            photo(p, os.path.join(idir, f))
    open(os.path.join(d, '01_네이버원고-모바일판.html'), 'w', encoding='utf-8').write(h)
    print(key, len(os.listdir(idir)), 'imgs')

if __name__ == '__main__':
    root, out = sys.argv[1], sys.argv[2]
    for key in ('EP01', 'EP02', 'EP03', 'EP04', 'EP05'):
        c = hn = None
        for name in sorted(os.listdir(root)):
            full = os.path.join(root, name)
            if (key + ' ') in name and os.path.isdir(full):
                hs = [f for f in os.listdir(full) if f.endswith('01_네이버원고.html')]
                if hs: c, hn = full, hs[0]
        convert(c, hn, key, out)
