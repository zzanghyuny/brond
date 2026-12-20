# -*- coding: utf-8 -*-
"""BRAND INSIGHT 네이버 원고 모바일판 생성기 (2026.12.20).
청약 언박싱 샘플(docs/naver-sample/)과 docs/naver-mobile-spec.md 기준.
사용: python3 naver_mobile.py <staged_root> <out_root>
  staged_root = /mnt/user-data/uploads/Aside 작업용 폴더/브동산 BRAND INSIGHT
  out_root    = 결과(에피소드별 폴더 EPNN/)
"""
import os, sys, re, html, glob
from PIL import Image, ImageDraw, ImageFont

FB = '/tmp/fonts/Pretendard-Bold.otf'
FR = '/tmp/fonts/Pretendard-Regular.otf'
ACC = (200, 164, 92)   # 황동 #C8A45C
INK = (17, 17, 17)

def font(p, s): return ImageFont.truetype(p, s)

# ---------- 차트 PNG (폭 1000px, 글씨 28px 이상) ----------
def bar_chart(path, title, sub, rows, unit='', maxv=None, fmt='{:g}'):
    """rows: [(label, value, note, highlight)]"""
    W = 1000; pad = 48
    ft, fs, fl, fv = font(FB, 40), font(FR, 28), font(FB, 32), font(FB, 36)
    H = 40 + 56 + (44 if sub else 0) + len(rows) * 150 + 90
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    y = 40; d.text((pad, y), title, font=ft, fill=INK); y += 62
    if sub: d.text((pad, y), sub, font=fs, fill=(90, 90, 90)); y += 50
    mv = maxv or max(r[1] for r in rows)
    bw = W - pad * 2
    for lab, v, note, hi in rows:
        d.text((pad, y), lab, font=fl, fill=INK); y += 46
        w = max(8, int(bw * v / mv * 0.78))
        d.rectangle((pad, y, pad + w, y + 44), fill=ACC if hi else (40, 40, 40))
        d.text((pad + w + 14, y + 2), fmt.format(v) + unit, font=fv, fill=INK)
        y += 56
        if note: d.text((pad, y), note, font=fs, fill=(90, 90, 90))
        y += 40
    im.save(path)

# ---------- 사진 리사이즈 (가로 ≤1000, ≤400KB) ----------
def photo(src, dst):
    im = Image.open(src).convert('RGB')
    if im.width > 1000:
        im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
    q = 85
    while True:
        im.save(dst, 'JPEG', quality=q, optimize=True)
        if os.path.getsize(dst) <= 400_000 or q <= 60: break
        q -= 5

# ---------- HTML 조각 ----------
TD = 'border:1px solid #ccc;padding:6px;text-align:left'
def esc(t): return t  # 본문은 이미 안전한 문자열만 사용
def inl(t): return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
def P(t): return '<p style="font-size:16px;color:#000">%s</p>' % inl(t)
def H2(t): return '<h2>%s</h2>' % t
def H3(t): return '<h3>%s</h3>' % t
def BL(t): return '<p style="font-size:16px;color:#000">%s</p>' % ('<br>'.join(inl(x) for x in t))
def IMG(f, cap): return ('<figure style="margin:22px 0"><img src="%s" alt="%s" style="width:100%%;height:auto;display:block">'
                         '<figcaption style="font-size:13px;color:#777;font-weight:normal">%s</figcaption></figure>') % (f, html.escape(cap, quote=True), cap)
def TBL(rows, note=None):
    out = ['<table style="width:100%;border-collapse:collapse;word-break:keep-all"><tbody>']
    for i, r in enumerate(rows):
        tag = 'th' if i == 0 else 'td'
        out.append('<tr>' + ''.join('<%s style="%s">%s</%s>' % (tag, TD, inl(c), tag) for c in r) + '</tr>')
    out.append('</tbody></table>')
    if note: out.append('<p style="font-size:13px;color:#777">%s</p>' % note)
    return ''.join(out)
def CH(f, alt): return ('<figure style="margin:22px 0"><img src="%s" alt="%s" style="width:100%%;height:auto;display:block"></figure>') % (f, alt)
GAP = '<p>&nbsp;</p>'

def build_html(ep):
    meta = ep['meta']
    head = ('<!doctype html>\n<html lang="ko"><head><meta charset="utf-8">\n'
            '<meta name="robots" content="noindex,nofollow">\n<title>%s</title>\n'
            '<style>body{font:16px/1.7 system-ui,sans-serif;color:#000;max-width:720px;margin:auto;padding:16px;overflow-wrap:anywhere}'
            'h1{font-size:24px;line-height:1.35}h2{font-size:19px;margin:30px 0 16px}h3{font-size:15px}p,figure{margin:14px 0}'
            'img{max-width:100%%;height:auto}table{width:100%%;border-collapse:collapse}td,th{padding:7px;border:1px solid #ddd;text-align:left;overflow-wrap:anywhere}</style>\n'
            '<!--\nslug: %s\ntitle: %s\ncategory: 브랜드\nnaver_category: 브랜드이야기\ntags: %s\ncover_candidates: %s\nversion: 모바일판 2026-12-20 (기존 게시본 수정 발행용)\n-->'
            '<meta name="viewport" content="width=device-width, initial-scale=1"></head>\n<body>') % (
            meta['title'], meta['slug'], meta['title'], meta['tags'], meta['cover'])
    body = ['<p style="font-size:16px;color:#000"><b>%s</b></p>' % meta['lead'],
            '<p style="font-size:13px;color:#777">%s</p>' % meta['byline'],
            '<h1>%s</h1>' % meta['title']]
    for b in ep['blocks']:
        body.append(b)
    return head + '\n'.join(body) + '\n</body></html>\n'

def run(staged, out):
    from episodes_nm import EPISODES
    for ep in EPISODES:
        src = glob.glob(os.path.join(staged, '*' + ep['key'] + ' *'))[0]
        imgs_src = os.path.join(src, '01_네이버원고-이미지')
        d = os.path.join(out, ep['key']); idir = os.path.join(d, '01_네이버원고-모바일판-이미지')
        os.makedirs(idir, exist_ok=True)
        rel = '01_네이버원고-모바일판-이미지/'
        # 사진
        for name in ep['photos']:
            photo(os.path.join(imgs_src, name), os.path.join(idir, name))
        # 차트
        for name, args in ep.get('charts', {}).items():
            bar_chart(os.path.join(idir, name), **args)
        blocks = ep['build'](rel)
        ep2 = dict(ep); ep2['blocks'] = blocks
        open(os.path.join(d, '01_네이버원고-모바일판.html'), 'w', encoding='utf-8').write(build_html(ep2))
        tot = sum(os.path.getsize(os.path.join(idir, f)) for f in os.listdir(idir))
        print(ep['key'], len(os.listdir(idir)), 'imgs', round(tot / 1e6, 2), 'MB')

if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    run(sys.argv[1], sys.argv[2])
