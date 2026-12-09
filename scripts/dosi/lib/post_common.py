# -*- coding: utf-8 -*-
"""도시이야기 사이트 글·네이버 원고 공통 도구 (No.012 바르셀로나부터).
각 편 make_posts.py는 글 내용만 쓰고, 이미지 저장·그래픽 정지 화면·페이지 조립·관련 글 목록·정리는 여기서 한다.
환경 변수 NO_RELATED=1 이면 예전 도시 글의 '다른 포스팅' 목록을 고치지 않는다(미리 만들어 둘 때)."""
import os, sys, json, subprocess, html, re
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dosi_gfx as gfx
REPO = '/home/claude/brond/'
PX = '영상 캡처 Pexels'
WC = ' · Wikimedia Commons'
MAPCAP = '브동산 자체 제작 개략도 · 지도 © OpenStreetMap contributors · © Mapbox · Natural Earth · 실제 경계·축척과 다를 수 있음'
CHART = '브동산 정리'
GRAY = 'style="color:#8A8A8A;font-size:13px;"'
T2 = 'style="width:100%;border-collapse:collapse;margin:14px 0;font-size:15px;"'

# 도시이야기 글 목록(최신이 위). 새 편은 make_posts에서 앞에 붙인다.
CITY_BASE = [('tokyo-city-structure', '도시이야기 No.011', '도쿄, 왜 멀쩡한 집을 허물고 새로 지을까 — 땅을 지키려고 건물을 갈아 끼우는 도시'),
        ('dubai-city-structure', '도시이야기 No.010', '두바이, 땅이 넓은데 왜 바다에 야자수 섬을 만들었을까 — 모자란 바닷가를 그려 넣은 도시'),
        ('singapore-city-structure', '도시이야기 No.009', '싱가포르, 왜 10명 중 8명은 나라가 지은 아파트에 살까 — 나라가 집을 지어 주는 도시'),
        ('kowloon-walled-city-structure', '도시이야기 No.008', '구룡성채, 축구장 4개도 안 되는 땅에 어떻게 3만 3천 명이 살았을까 — 규칙이 사라진 땅의 도시'),
        ('las-vegas-city-structure', '도시이야기 No.007', '라스베이거스 스트립은 왜 라스베이거스에 없을까 — 사막 위에 규칙으로 세운 도시'),
        ('kathmandu-city-structure', '도시이야기 No.006', '카트만두는 왜 호수 바닥에 세워졌을까 — 산에 둘러싸인 분지 도시 이야기'),
        ('baku-city-structure', '도시이야기 No.005', '바쿠는 왜 바다보다 낮은 곳에 세워졌을까 — 석유가 만든 도시 150년'),
        ('brasilia-city-structure', '도시이야기 No.004', '브라질리아는 왜 비행기 모양일까 — 41개월 만에 세운 수도'),
        ('mexico-city-city-structure', '도시이야기 No.003', '멕시코시티는 왜 가라앉을까 — 호수를 메워 세운 도시 700년'),
        ('chongqing-city-structure', '도시이야기 No.002', '충칭은 왜 8D 도시가 됐을까 — 두 강과 산이 만든 입체 도시'),
        ('hcmc-city-structure', '도시이야기 No.001', '호치민은 왜 이런 모양이 됐을까 — 강을 따라 자란 도시 300년')]
# 미리 만든 편(공개 순서대로)
QUEUE = [('barcelona-city-structure', '도시이야기 No.012', '바르셀로나 블록은 왜 모서리가 잘려 있을까 — 차를 위해 자른 모서리가 사람의 광장이 되는 도시'),
         ('newyork-city-structure', '도시이야기 No.013', '뉴욕 빌딩은 왜 위로 갈수록 계단처럼 좁아질까 — 거리의 햇빛을 지키려고 하늘을 깎은 도시'),
         ('monaco-city-structure', '도시이야기 No.014', '여의도보다 작은 나라, 모나코는 땅을 어디로 넓혔을까 — 옆으로 갈 수 없어 위로, 아래로, 바다로 넓힌 나라')]

class Post:
    def __init__(self, S, slug):
        self.S = S; self.EP = S.EP; self.GEO = json.load(open(S.EP['geo'])); self.SLUG = slug
        self.IMG = REPO + f'posts/images/{slug}/'; os.makedirs(self.IMG, exist_ok=True)
        self.URL = f'https://www.brandongsan.com/posts/{slug}.html'; self.IMGURL = f'https://www.brandongsan.com/posts/images/{slug}/'
        self.OUTN = S.EP['work'] + 'naver/'; os.makedirs(self.OUTN, exist_ok=True)
        i = [q[0] for q in QUEUE].index(slug)
        self.CITY = list(reversed(QUEUE[:i + 1])) + CITY_BASE
    def save_pair(self, im, name):
        w = min(1600, im.width)
        im.resize((w, int(w * im.height / im.width)), Image.LANCZOS).save(self.IMG + name + '.jpg', quality=82, optimize=True)
        w2 = min(1000, im.width); n = im.resize((w2, int(w2 * im.height / im.width)), Image.LANCZOS); q = 82
        while True:
            n.save(self.IMG + name + '-n.jpg', quality=q, optimize=True)
            if os.path.getsize(self.IMG + name + '-n.jpg') <= 400_000 or q <= 60: break
            q -= 6
    def photo(self, clip, t, name):
        raw = self.EP['work'] + f'post_{clip}_{t}.png'
        if not os.path.exists(raw): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(t), '-i', self.EP['px'] + f'px_{clip}.mp4', '-frames:v', '1', raw], check=True)
        self.save_pair(Image.open(raw).convert('RGB'), name)
    def still(self, path, name):
        self.save_pair(Image.open(path).convert('RGB'), name)
    def render_last(self, name, o, key):
        for W, H, short, ui, out in ((1920, 804, False, 1.0, self.IMG + key + '.jpg'), (1000, 1800 if name == 'card' else 1400, True, 1.35, self.IMG + key + '-n.jpg')):
            gfx.UI = ui; gfx.FPS = 2; last = None
            for fr in gfx.frames(name, W, H, 9.0, [0.4, 3.0, 5.0], o, self.GEO, short): last = fr
            Image.frombytes('RGB', (W, H), last).save(out, quality=86, optimize=True)
        gfx.UI = 1.0; gfx.FPS = 30
    def anims(self):
        by = {}
        for s in self.S.LONG:
            for sh in s['shots']:
                if sh[0] == 'anim': by.setdefault(sh[1], []).append(sh[2])
        return by
    def img(self, name, alt, cap=None, naver=False):
        esc = lambda x: html.escape(x, quote=True)
        src = (self.IMGURL + name + '-n.jpg') if naver else f'images/{self.SLUG}/{name}.jpg'
        if naver:
            c = f'<p style="color:#8A8A8A;font-size:13px;">{cap}</p>' if cap else ''
            return f'<img src="{src}" alt="{esc(alt)}" style="width:100%;display:block;">{c}'
        c = f'<div class="cap">{cap}</div>' if cap else ''
        return f'<div class="photo-block"><img src="{src}" alt="{esc(alt)}" loading="lazy" style="width:100%;display:block;">{c}</div>'
    def src_list(self):
        esc = lambda x: html.escape(x, quote=True)
        return '\n'.join(f'<li>{esc(t)} — <a href="{esc(u)}" target="_blank" rel="noopener">{esc(u)}</a></li>' for t, u in self.S.SOURCES)
    def related_list(self, me):
        return ''.join([f'<a class="related-item" href="{s}.html"><span class="r-tag">{t}</span><span class="r-title">{ti}</span></a>' for s, t, ti in self.CITY if s != me][:5])
    def write_site(self, title, desc, tag, datel, sections, cover_name):
        esc = lambda x: html.escape(x, quote=True)
        tmpl = open(REPO + 'posts/dubai-city-structure.html', encoding='utf-8').read()
        head = tmpl[:tmpl.find('<title>')]; style = tmpl[tmpl.find('<style>'):tmpl.find('</head>')]; foot = tmpl[tmpl.find('<footer>'):]
        related = f'''<section id="related">
  <h2>도시이야기의 다른 포스팅</h2>
  <div class="related-list">{self.related_list(self.SLUG)}</div>
  <div class="list-more"><a class="btn-list" href="https://brandongsan.com/city-story.html">도시이야기 목록 전체보기</a></div>
</section>'''
        body = f'''<body>
<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/city-story.html">☰ 목록</a></div></div>
<div class="wrap">
  <div class="titleblock"><h1>{title}</h1></div>
  <div class="byline"><span class="avatar">브</span><span class="who">서당개</span><span class="dot">·</span><span class="when">{datel}</span><span class="tag">{tag}</span></div>
</div>
<div class="hairline"></div>
<div class="content"><div class="wrap">

{sections}

{related}

</div></div>

'''
        meta = f'''<title>{title} | 브동산</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{self.URL}">
<meta property="og:type" content="article"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{self.IMGURL}{cover_name}.jpg"><meta property="og:url" content="{self.URL}">
'''
        head = re.sub(r'<!-- brand-icons -->.*?<!-- /brand-icons -->\s*', '', head, flags=re.S)
        site = head + meta + style + '</head>\n' + body + foot
        open(REPO + f'posts/{self.SLUG}.html', 'w', encoding='utf-8').write(site); self.site = site
        print('site', len(site))
        if not os.environ.get('NO_RELATED'):
            for s, _, _ in self.CITY:
                if s == self.SLUG: continue
                p = REPO + f'posts/{s}.html'
                if not os.path.exists(p): continue
                t = open(p, encoding='utf-8').read()
                t2 = re.sub(r'(<div class="related-list">).*?(</div>\s*<div class="list-more">)', lambda m: m.group(1) + self.related_list(s) + m.group(2), t, count=1, flags=re.S)
                if t2 != t: open(p, 'w', encoding='utf-8').write(t2); print('related', s)
    def write_naver(self, ntitle, ntags, cover_note, no_label, series, lead, body):
        nv = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<!--
slug: {self.SLUG}
title: {ntitle}
category: 도시이야기
naver_category: 부동산정보
tags: {ntags}
cover_candidates: {cover_note}
site_url: {self.URL}
series: {series}
-->
<title>{ntitle} — 네이버 블로그 복사용</title>
<style>
body{{font-family:'Nanum Myeongjo','NanumMyeongjo','AppleMyungjo',serif;line-height:1.8;font-size:16px;color:#111;max-width:720px;margin:0 auto;padding:24px;}}
h1{{font-size:26px;}} h2{{font-size:20px;font-weight:800;margin-top:42px;border-top:1px solid #E3E3E3;padding-top:30px;}} h3{{font-size:17px;}}
img{{max-width:100%;display:block;}} ul{{padding-left:20px;}} li{{margin:8px 0;}}
</style>
</head>

<body>

<p><strong>{lead}</strong></p><p {GRAY}>브동산 · {no_label}</p>
<h1>{ntitle}</h1>

{body}

<p> </p><p {GRAY}>출처: {'; '.join(t.split(' — ')[0] for t, u in self.S.SOURCES)}. 사진은 Wikimedia Commons(사진마다 저작자·라이선스 표기), Pexels 영상 캡처, 지도는 브동산 자체 제작 개략도(© OpenStreetMap contributors · Natural Earth)예요.</p>
<p {GRAY}>태그: {' '.join('#' + t for t in ntags.split(','))}</p>

</body></html>
'''
        open(self.OUTN + f'{self.SLUG}-naver.html', 'w', encoding='utf-8').write(nv); self.nv = nv
        print('naver', len(nv))
    def cleanup(self):
        used = set(re.findall(r'images/%s/([^"]+)' % self.SLUG, self.site)) | set(re.findall(r'%s([^"]+)' % re.escape(self.IMGURL), self.nv))
        for f in os.listdir(self.IMG):
            if f not in used and f != 'thumb.jpg': os.remove(self.IMG + f)
        print('kept images', len(os.listdir(self.IMG)))

def h2(t): return f'<p> </p><p> </p><h2><b><span style="font-size:20px;">{t}</span></b></h2>\n<p> </p>'
def tr(a, b): return f'<tr><td style="border:1px solid #E3E3E3;padding:9px 10px;width:34%;background:#FAFAFA;font-weight:800;">{a}</td><td style="border:1px solid #E3E3E3;padding:9px 10px;">{b}</td></tr>'
def table(rows): return f'<table {T2}><tbody>\n' + '\n'.join(tr(a, b) for a, b in rows) + '\n</tbody></table>'
def load_script(here):
    import importlib.util
    spec = importlib.util.spec_from_file_location('script', os.path.join(here, 'script.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S); return S
