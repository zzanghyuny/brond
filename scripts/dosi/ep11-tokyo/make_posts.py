# -*- coding: utf-8 -*-
"""도쿄 편(세계 도시 이야기 No.011) 사이트 글 + 네이버용 HTML + 이미지. 사용: python3 make_posts.py
사이트 글(평서문)은 영상의 질문 사슬(Hook → Context → Origin → 숨은 비밀 → 반전 → Insight)을 그대로 따르고,
네이버용(해요체)은 한눈에 표 → 질문 다섯 개로 보는 도쿄 → 숫자로 보기 → 걸어서 볼 곳 → 가는 법 → 영상 → 마무리로 순서·표현을 바꾼다.
옛 사진은 자유 이용 사진(Public domain·CC)만 쓰고 장마다 저작자·라이선스를 적는다.
위성 사진(Mapbox)은 영상에만 쓰고 저장소·글에는 넣지 않는다.
"""
import os, sys, json, subprocess, html, importlib.util, re
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, '..', 'lib'); sys.path.insert(0, LIB)
import dosi_gfx as gfx
spec = importlib.util.spec_from_file_location('script', os.path.join(HERE, 'script.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
EP = S.EP; GEO = json.load(open(EP['geo'])); REPO = '/home/claude/brond/'
SLUG = 'tokyo-city-structure'; IMG = REPO + f'posts/images/{SLUG}/'; os.makedirs(IMG, exist_ok=True)
URL = f'https://www.brandongsan.com/posts/{SLUG}.html'; IMGURL = f'https://www.brandongsan.com/posts/images/{SLUG}/'
DATE, DATEL = '2026-12-08', '2026. 12. 8'; TAG = '도시이야기 No.011'
TITLE = '도쿄, 왜 멀쩡한 집을 허물고 새로 지을까 — 땅을 지키려고 건물을 갈아 끼우는 도시'
NTITLE = '도쿄 재건축 총정리 | 목조 주택 세법 수명 22년, 76년 버틴 아파트도 헐린 진짜 이유'
OUTN = EP['work'] + 'naver/'; os.makedirs(OUTN, exist_ok=True)
PH = '/home/claude/media/photos_tk/'

def save_pair(im, name):
    w = min(1600, im.width)   # 작은 옛 사진은 키우지 않는다
    im.resize((w, int(w * im.height / im.width)), Image.LANCZOS).save(IMG + name + '.jpg', quality=82, optimize=True)
    w2 = min(1000, im.width); n = im.resize((w2, int(w2 * im.height / im.width)), Image.LANCZOS); q = 82
    while True:
        n.save(IMG + name + '-n.jpg', quality=q, optimize=True)
        if os.path.getsize(IMG + name + '-n.jpg') <= 400_000 or q <= 60: break
        q -= 6
def photo(clip, t, name):
    raw = EP['work'] + f'post_{clip}_{t}.png'
    if not os.path.exists(raw): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', EP['px'] + f'px_{clip}.mp4', '-frames:v', '1', raw], check=True)
    save_pair(Image.open(raw).convert('RGB'), name)
PHOTOS = dict(cover=('31025079', 6), rebuild=('40178944', 5), street=('31980662', 1), skyline=('35462656', 4), shibuya=('12304263', 5),
              bay=('17956563', 10), houses=('30226809', 5), suburb=('6773728', 10), apartment=('35611750', 3), crossing=('38298405', 4),
              station=('16381232', 12), roofs=('6971150', 6), frame=('17506766', 1), neon=('18662635', 1))
for k, (c, t) in PHOTOS.items(): photo(c, t, k.replace('_', '-'))
for f, name in (('cm/c01_sumida1923.jpg', 'fire-1923-a'), ('cm/c02_marunouchi1923.jpg', 'fire-1923-b'), ('cm/c04_bomb1945.jpg', 'tokyo-1945'),
                ('cm/c06_univ1923.jpg', 'univ-1923'), ('cm/c07_aoyama2002.jpg', 'aoyama-2002'), ('cm/c05_aoyama.jpg', 'aoyama-replica')):
    save_pair(Image.open(PH + f).convert('RGB'), name)

# ---------------- 지도·그래픽(본편 그래픽의 마지막 장면)
def render_last(name, o, W, H, short, ui, out):
    gfx.UI = ui; gfx.FPS = 2; last = None
    for fr in gfx.frames(name, W, H, 9.0, [0.4, 3.0, 5.0], o, GEO, short): last = fr
    Image.frombytes('RGB', (W, H), last).save(out, quality=86, optimize=True)
A = [(sh[1], sh[2]) for s in S.LONG for sh in s['shots'] if sh[0] == 'anim']
byname = {}
for n, o in A: byname.setdefault(n, []).append(o)
for key, name, o in (('chart-law', 'card', byname['card'][0]), ('map-size', 'overlay', byname['overlay'][0]), ('map-flight', 'flight', byname['flight'][0]),
                     ('map-fire', 'map', S.FIRE[2]), ('chart-kobe', 'card', byname['card'][1]), ('chart-vacant', 'card', byname['card'][2]),
                     ('chart-seoul', 'card', byname['card'][3]), ('map-route', 'recap', byname['recap'][0])):
    render_last(name, o, 1920, 804, False, 1.0, IMG + key + '.jpg')
    render_last(name, o, 1000, 1800 if name == 'card' else 1400, True, 1.35, IMG + key + '-n.jpg')
gfx.UI = 1.0; gfx.FPS = 30
print('images', len(os.listdir(IMG)))

# ---------------- 공통 조각
def esc(x): return html.escape(x, quote=True)
def img(name, alt, cap=None, naver=False):
    src = (IMGURL + name + '-n.jpg') if naver else f'images/{SLUG}/{name}.jpg'
    if naver:
        c = f'<p style="color:#8A8A8A;font-size:13px;">{cap}</p>' if cap else ''
        return f'<img src="{src}" alt="{esc(alt)}" style="width:100%;display:block;">{c}'
    c = f'<div class="cap">{cap}</div>' if cap else ''
    return f'<div class="photo-block"><img src="{src}" alt="{esc(alt)}" loading="lazy" style="width:100%;display:block;">{c}</div>'
SRC_LIST = '\n'.join(f'<li>{esc(t)} — <a href="{esc(u)}" target="_blank" rel="noopener">{esc(u)}</a></li>' for t, u in S.SOURCES)
PX = '영상 캡처 Pexels'
WC = ' · Wikimedia Commons'
MAPCAP = '브동산 자체 제작 개략도 · 지도 © OpenStreetMap contributors · © Mapbox · Natural Earth · 실제 경계·축척과 다를 수 있음'
CHART = '브동산 정리'
C_FIRE_A = '1923년 관동대지진 당시 기록사진 · Public domain' + WC
C_FIRE_B = '1923년 관동대지진 때 마루노우치 일대 화재 · Public domain' + WC
C_BOMB = '1945년 공습 뒤 도쿄 · Public domain' + WC
C_UNIV = '관동대지진 뒤 도쿄제국대학(1923) · Public domain' + WC
C_AOYAMA = '도준카이 아오야마 아파트(2002) · 사진 PhantomII.Rider · CC BY-SA 4.0' + WC
C_REPLICA = '오모테산도 힐즈 안의 옛 아파트 재현동 · 사진 おむこさん志望 · CC BY 2.5' + WC

# ---------------- 사이트 글
tmpl = open(REPO + 'posts/dubai-city-structure.html', encoding='utf-8').read()
head = tmpl[:tmpl.find('<title>')]
style = tmpl[tmpl.find('<style>'):tmpl.find('</head>')]
foot = tmpl[tmpl.find('<footer>'):]
DESC = '도쿄 23구는 627.51㎢로 서울과 비슷한 땅에 973만 명이 산다. 일본 세법은 목조 주택을 22년, 철근콘크리트 집을 47년 쓰는 걸로 보고, 1927년에 지은 아파트는 76년을 버티고도 헐렸다. 1923년 관동대지진과 1945년 공습, 1981년 신내진 기준, 땅값이 건물을 갈아 끼우게 만드는 이유, 도쿄 밖 빈집 900만 호까지 질문을 따라 정리했다.'

CITY = [(SLUG, '도시이야기 No.011', TITLE),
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
def related_list(me):
    return ''.join([f'<a class="related-item" href="{s}.html"><span class="r-tag">{t}</span><span class="r-title">{ti}</span></a>' for s, t, ti in CITY if s != me][:5])
RELATED = f'''<section id="related">
  <h2>도시이야기의 다른 포스팅</h2>
  <div class="related-list">{related_list(SLUG)}</div>
  <div class="list-more"><a class="btn-list" href="https://brandongsan.com/city-story.html">도시이야기 목록 전체보기</a></div>
</section>'''
body = f'''<body>
<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/city-story.html">☰ 목록</a></div></div>
<div class="wrap">
  <div class="titleblock"><h1>{TITLE}</h1></div>
  <div class="byline"><span class="avatar">브</span><span class="who">서당개</span><span class="dot">·</span><span class="when">{DATEL}</span><span class="tag">{TAG}</span></div>
</div>
<div class="hairline"></div>
<div class="content"><div class="wrap">

{img('cover', '도쿄에서 새 집의 목조 뼈대를 세우는 공사 현장', '도쿄의 새 집 공사 · ' + PX)}
<section><p class="lede">두바이는 바다에 새 땅을 그려 넣은 도시였다. 그렇다면 이미 지은 집을 허물고 같은 땅에 다시 짓는 도시는 어떤 곳일까. 도쿄 골목에서는 멀쩡해 보이는 집이 헐리고 그 자리에 새 집이 올라간다. 일본에서는 흔한 풍경이다. 그런데 도쿄는 땅이 넉넉한 도시가 아니다. 서울만 한 땅에 사람이 가득 산다. 이렇게 붐비는 도시는 왜 멀쩡한 집을 허물고 새로 지을까?</p>
<p class="note">이 글은 브동산 '세계 도시 이야기 — 도시의 비밀' No.011(CITY-011-TOKYO) 영상과 함께 만들었다. 질문 하나를 따라가며, 답이 다음 질문을 낳는 순서로 썼다.</p></section>

<section><h2>1. 골목마다 새 집이 올라간다</h2>
<p>도쿄 도심에서는 철거 현장과 새 건물 공사 현장이 가까이 있다. 낡은 건물이 사라지는 속도보다 새 건물이 들어서는 속도가 눈에 띈다.</p>
{img('rebuild', '도쿄 도심의 건물 철거 현장', '도쿄 도심의 철거 현장 · ' + PX)}
{img('street', '도쿄 골목에서 공사 트럭이 작업하는 모습', '도쿄 골목의 공사 · ' + PX)}
</section>

<section><h2>2. 얼마나 큰 도시일까, 어디에 있을까</h2>
<p>도쿄 중심 23구의 넓이는 627.51㎢로 서울(605㎢)의 약 1.04배다. 여기에 2025년 1월 1일 기준 약 973만 명이 산다. 인천에서는 비행기로 두 시간 반쯤, 직선으로 약 1,200km 떨어진 일본의 수도다. 땅이 서울만 한데 이렇게 붐비는 도시가 왜 멀쩡한 집을 허물고 새로 지을까? 먼저 집이 정말 낡아서인지부터 살펴보자.</p>
{img('map-size', '도쿄 23구와 서울을 같은 축척으로 겹쳐 본 지도', '도쿄 23구(황동색)와 서울(흰색), 같은 축척 · ' + MAPCAP)}
{img('map-flight', '인천에서 도쿄로 가는 항로 개략도', '인천 → 도쿄(개략) · ' + MAPCAP)}
{img('skyline', '도쿄 도심의 고층 빌딩과 주택가', '도쿄 도심 · ' + PX)}
<p class="note">출처: 도시마구 「도쿄도의 지역별 인구」(2025.1.1), 도쿄 23구 면적 627.51㎢(2025.7.1). 서울 비교는 브동산 계산(627.51 ÷ 605 ≈ 1.04). 지도의 23구 윤곽은 OSM 행정 경계와 현재 해안선으로 만든 자체 제작 개략도라 공식 면적과 약간 다르다.</p>
</section>

<section><h2>3. 집은 정말 낡았을까 (세법 22년·47년)</h2>
<p>일본 세법은 집의 수명을 정해 놓았다. 목조 주택은 22년, 철근콘크리트 집은 47년이다(법정 내용연수). 이것은 세금을 매기려고 정한 숫자일 뿐 집이 그때 무너진다는 뜻은 아니다. 그래도 중고 시장에서는 건물 값을 그쯤 거의 없는 걸로 치는 경우가 많다. 그렇다면 건물이 멀쩡해도 땅만 남는 셈이다. 그런데 도쿄는 왜 집의 수명을 이렇게 짧게 잡게 됐을까?</p>
{img('chart-law', '목조 주택 22년, 철근콘크리트 집 47년, 세법 숫자일 뿐 집이 무너지는 때가 아님', '일본 세법이 보는 집의 수명 · ' + CHART + '(UCLA Lewis Center 2021)')}
{img('houses', '도쿄 주택가를 위에서 본 흑백 영상 캡처', '도쿄 주택가 · ' + PX)}
</section>

<section><h2>4. 숨은 비밀 — 불에 탄 도시 (1923 · 1945)</h2>
<p>답은 도쿄가 불에 탄 도시라는 데 있다. 1923년 9월 1일 관동대지진이 일어났고, 나무로 지은 집들이 큰불로 번졌다. 도쿄도에 따르면 불에 탄 면적은 3,465ha, 도시의 44%였다. 도쿄는 불탄 땅의 약 90%(약 3,117ha)를 구획정리로 다시 짰다. 길을 넓히고 땅을 반듯하게 나눠 새로 짓는 도시로 만든 것이다. 1945년에는 공습으로 도시가 다시 크게 무너졌다.</p>
{img('fire-1923-a', '1923년 관동대지진 당시 스미다강 일대의 피해를 담은 사진', '1923년 관동대지진 · ' + C_FIRE_A)}
{img('fire-1923-b', '1923년 관동대지진 때 큰불이 번지는 마루노우치 일대 거리', '1923년 불이 번지는 거리 · ' + C_FIRE_B)}
{img('map-fire', '스미다강 일대와 마루노우치 위치 개략도', '1923년 관동대지진 때 불탄 곳(개략) · ' + MAPCAP)}
{img('tokyo-1945', '1945년 공습 뒤 불에 탄 도쿄를 위에서 찍은 사진', '1945년 공습 뒤의 도쿄 · ' + C_BOMB)}
<p>불에 탄 도시는 허물고 새로 짓는 일에 익숙해졌다. 그렇다면 흔들리는 땅은 어땠을까?</p>
<p class="note">출처: 도쿄 레질리언스 본부 「관동대지진」, 도쿄도 도시정비국 도시만들기 자료.</p>
</section>

<section><h2>5. 숨은 비밀 — 흔들리는 땅 (1924 · 1981)</h2>
<p>일본은 지진이 잦은 나라라서 집을 짓는 기준도 지진을 따라 바뀌었다. 1924년 일본은 처음으로 건물에 내진 기준을 세웠고, 1981년 6월 1일에는 훨씬 엄격한 신내진 기준이 시작됐다. 1995년 고베 지진에서 무너진 건물 중 76%는 1971년 이전에 지은 집이었고, 1981년 이후에 지은 집은 3%뿐이었다. 그래서 옛 집은 허물고 새 기준에 맞춰 다시 짓는 쪽이 안전했다. 그렇다면 기준에 맞게 튼튼히 지은 집은 계속 쓰면 될까?</p>
{img('univ-1923', '관동대지진 뒤 무너진 도쿄제국대학 정문과 건물', '1923년, 지진 뒤의 도쿄제국대학 · ' + C_UNIV)}
{img('chart-kobe', '1995년 고베 지진에서 무너진 건물 중 1971년 이전 건물 76%, 1981년 이후 건물 3%', '1995년 고베 지진, 무너진 건물 · ' + CHART + '(World Bank GPSS 2019)')}
{img('frame', '도쿄에서 새로 짓는 목조 주택의 뼈대', '새 기준으로 짓는 목조 뼈대 · ' + PX)}
<p class="note">출처: GFDRR(세계은행)·요코하마시(신내진 1981.6.1), World Bank GPSS(2019).</p>
</section>

<section><h2>6. 반전 — 76년을 버텨도 헐린 집</h2>
<p>도쿄 아오야마에는 1927년에 지은 철근콘크리트 아파트가 있었다. 세법이 47년을 말하는 집이 76년을 버텼다. 그런데 이 아파트는 2003년부터 헐리기 시작했고, 그 자리에는 오모테산도 힐즈가 들어섰다. 지금은 그 한쪽에 옛 아파트 한 동을 본뜬 건물만 남아 있다. 건물이 낡아서라기보다 땅이 훨씬 비싸졌기 때문이다. 땅값이 건물 값보다 훨씬 크면 헐고 높이 올리는 쪽이 이득이다. 도쿄 도심에서는 건물 값이 줄어도 땅값이 오래 이어진다. 그렇다면 땅값이 힘을 쓰지 못하는 곳은 어떨까?</p>
{img('aoyama-2002', '2002년 가로수길 옆에 서 있던 도준카이 아오야마 아파트', '1927년에 지은 아오야마 아파트(2002) · ' + C_AOYAMA)}
{img('aoyama-replica', '오모테산도 힐즈 안에 옛 아파트를 본떠 지은 건물', '지금 남은 재현동 · ' + C_REPLICA)}
{img('crossing', '도쿄 도심 거리를 건너는 사람들', '도쿄 도심의 거리 · ' + PX)}
<p class="note">출처: Wikipedia 「Dōjunkai」「Omotesando Hills」.</p>
</section>

<section><h2>7. 반전 2 — 땅이 힘을 잃은 곳</h2>
<p>도쿄 밖으로 나가면 이야기가 달라진다. 땅값이 오르지 않으면 헐고 새로 짓는 일도 줄어든다. 일본 전체로는 빈집이 약 900만 호로, 전체 주택의 13.8%다(2023년 조사). 집 일곱 채 중 한 채쯤은 비어 있는 셈이다. 헐고 새로 짓는 도시와 비어 가는 동네가 함께 있다.</p>
{img('chart-vacant', '일본 빈집 900만 호, 전체 주택의 13.8%', '일본의 빈집(2023) · ' + CHART + '(총무성 주택·토지통계조사)')}
{img('suburb', '도쿄 바깥 주택가를 멀리서 본 모습', '도쿄 바깥의 주택가 · ' + PX)}
</section>

<section><h2>8. 통찰 — 땅을 지키려고 건물을 갈아 끼우는 도시</h2>
{img('map-route', '이 글에서 간 네 곳 개략도', '스미다강 일대 → 마루노우치 → 아오야마 → 스기나미 · ' + MAPCAP)}
<div class="tbl-wrap"><table class="rule"><thead><tr><th>때</th><th>무슨 일이 있었나</th><th>도시에 남긴 것</th></tr></thead><tbody>
<tr><td>1923</td><td>관동대지진, 도시 44%가 불탐</td><td>구획정리로 다시 짠 땅</td></tr>
<tr><td>1924</td><td>첫 내진 기준</td><td>짓는 기준이 지진을 따라 바뀜</td></tr>
<tr><td>1945</td><td>공습으로 다시 무너짐</td><td>허물고 새로 짓는 도시</td></tr>
<tr><td>1981</td><td>신내진 기준(6월 1일)</td><td>옛 집을 새 기준으로 교체</td></tr>
<tr><td>1927~2003</td><td>아오야마 아파트 76년</td><td>땅값이 더 커서 헐림</td></tr>
<tr><td>2023</td><td>일본 빈집 900만 호</td><td>땅값이 약한 곳은 비어 감</td></tr>
</tbody></table></div>
<p>결국 도쿄가 멀쩡한 집을 허물고 새로 짓는 것은 집이 아까워서가 아니라 땅을 지키기 위해서였다. 도쿄는 건물을 쓰고 버리는 도시가 아니라 땅을 지키려고 건물을 갈아 끼우는 도시였다.</p>
<p>한국은 어떨까. 서울 아파트의 약 30%가 준공 30년이 넘었고(파이낸셜뉴스, 2026.4.8), 2025년 6월 4일부터는 준공 30년 이상 재건축의 안전진단도 면제한다(뉴시스, 2025.5.27). 우리는 왜 허물고, 무엇을 지키려는 걸까?</p>
{img('chart-seoul', '서울 아파트 약 30%가 준공 30년 넘음, 2025.6.4부터 30년 이상 재건축 안전진단 면제', '한국 서울의 오래된 아파트 · ' + CHART + '(파이낸셜뉴스 · 뉴시스)')}
{img('apartment', '도쿄의 벽돌색 아파트 외관', '도쿄의 아파트 · ' + PX)}
<p class="note">다음 세계 도시 이야기 No.012는 스페인의 바르셀로나다.</p>
</section>

<section><h2>참고한 자료</h2><ul class="src">
{SRC_LIST}
</ul>
<p class="note">사진: Wikimedia Commons(1923·1945년 기록사진 Public domain, PhantomII.Rider CC BY-SA 4.0, 오모테산도 힐즈 재현동 사진 CC BY 2.5), Pexels 영상 캡처(Pexels License). 지도: 브동산 자체 제작 개략도(© OpenStreetMap contributors · © Mapbox · Natural Earth).</p></section>

{RELATED}

</div></div>

'''
meta = f'''<title>{TITLE} | 브동산</title>
<meta name="description" content="{esc(DESC)}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="article"><meta property="og:title" content="{esc(TITLE)}"><meta property="og:description" content="{esc(DESC)}"><meta property="og:image" content="{IMGURL}cover.jpg"><meta property="og:url" content="{URL}">
'''
head = re.sub(r'<!-- brand-icons -->.*?<!-- /brand-icons -->\s*', '', head, flags=re.S)
site = head + meta + style + '</head>\n' + body + foot
open(REPO + f'posts/{SLUG}.html', 'w', encoding='utf-8').write(site)
print('site', len(site))

for s, _, _ in CITY[1:]:
    p = REPO + f'posts/{s}.html'; t = open(p, encoding='utf-8').read()
    t2 = re.sub(r'(<div class="related-list">).*?(</div>\s*<div class="list-more">)', lambda m: m.group(1) + related_list(s) + m.group(2), t, count=1, flags=re.S)
    if t2 != t: open(p, 'w', encoding='utf-8').write(t2); print('related', s)

# ---------------- 네이버용 (해요체, 순서·표현을 바꿔서)
NTAGS = '도쿄,일본,도쿄재건축,일본재건축,내용연수,관동대지진,신내진,일본빈집,오모테산도힐즈,세계도시이야기,도시의비밀,도시이야기,브동산'
sp = '<p> </p><p> </p>'
def h2(t): return f'{sp}<h2><b><span style="font-size:20px;">{t}</span></b></h2>\n<p> </p>'
T2 = 'style="width:100%;border-collapse:collapse;margin:14px 0;font-size:15px;"'
def tr(a, b): return f'<tr><td style="border:1px solid #E3E3E3;padding:9px 10px;width:34%;background:#FAFAFA;font-weight:800;">{a}</td><td style="border:1px solid #E3E3E3;padding:9px 10px;">{b}</td></tr>'
GRAY = 'style="color:#8A8A8A;font-size:13px;"'
nv = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<!--
slug: {SLUG}
title: {NTITLE}
category: 도시이야기
naver_category: 부동산정보
tags: {NTAGS}
cover_candidates: cover-n.jpg (대표사진 = 도쿄 새 집 목조 뼈대 공사, Pexels)
site_url: {URL}
series: 세계 도시 이야기 — 도시의 비밀 No.011 (CITY-011-TOKYO)
-->
<title>{NTITLE} — 네이버 블로그 복사용</title>
<style>
body{{font-family:'Nanum Myeongjo','NanumMyeongjo','AppleMyungjo',serif;line-height:1.8;font-size:16px;color:#111;max-width:720px;margin:0 auto;padding:24px;}}
h1{{font-size:26px;}} h2{{font-size:20px;font-weight:800;margin-top:42px;border-top:1px solid #E3E3E3;padding-top:30px;}} h3{{font-size:17px;}}
img{{max-width:100%;display:block;}} ul{{padding-left:20px;}} li{{margin:8px 0;}}
</style>
</head>

<body>

<p><strong>도쿄 23구는 서울과 비슷한 땅에 973만 명이 사는데, 일본 세법은 목조 주택 수명을 22년으로 봐요. 76년을 버틴 아파트도 헐렸죠. 이유는 건물이 아니라 땅에 있었어요. 질문 다섯 개로 따라가 봤어요.</strong></p><p {GRAY}>브동산 · 세계 도시 이야기 No.011 · {DATEL}</p>
<h1>{NTITLE}</h1>

{img('cover', '도쿄의 새 집 목조 뼈대 공사', '도쿄의 새 집 공사 · ' + PX, True)}

{h2('도쿄, 한눈에 보기')}
<table {T2}><tbody>
{tr('23구 넓이', '627.51㎢ · 서울의 약 1.04배')}
{tr('23구 인구', '약 973만 명(2025.1.1)')}
{tr('세법 내용연수', '목조 22년 · 철근콘크리트 47년')}
{tr('신내진 기준', '1981년 6월 1일')}
{tr('아오야마 아파트', '1927년 지어 76년 버티고 2003년부터 철거')}
{tr('일본 빈집', '약 900만 호 · 13.8%(2023)')}
</tbody></table>
{img('map-size', '도쿄 23구와 서울 크기 비교', MAPCAP, True)}

{h2('질문 다섯 개로 보는 도쿄')}
<p><b>Q1. 집이 정말 낡아서 허물까요?</b><br>일본 세법은 목조 주택을 22년, 철근콘크리트 집을 47년 쓰는 걸로 봐요. 세금용 숫자라 집이 그때 무너지는 건 아니에요. 그래도 중고 시장에서는 건물 값을 그쯤 거의 없는 걸로 치는 경우가 많아요.</p>
{img('chart-law', '세법이 보는 집의 수명', CHART, True)}
<p><b>Q2. 왜 집의 수명을 짧게 잡게 됐을까요?</b><br>도쿄가 불에 탄 도시여서예요. 1923년 9월 1일 관동대지진 때 도시의 44%가 불탔고, 불탄 땅의 약 90%를 구획정리로 다시 짰어요. 1945년엔 공습으로 또 크게 무너졌죠.</p>
{img('fire-1923-b', '1923년 불이 번지는 거리', C_FIRE_B, True)}
{img('tokyo-1945', '1945년 공습 뒤의 도쿄', C_BOMB, True)}
<p><b>Q3. 지진은 집 짓는 기준을 어떻게 바꿨을까요?</b><br>1924년 첫 내진 기준, 1981년 6월 1일 신내진 기준이 생겼어요. 1995년 고베 지진에서 무너진 건물의 76%는 1971년 이전에 지은 집, 1981년 이후 집은 3%였어요.</p>
{img('chart-kobe', '고베 지진, 무너진 건물', CHART, True)}
<p><b>Q4. 튼튼히 지은 집은 계속 쓸까요?</b><br>꼭 그렇지 않았어요. 1927년에 지은 철근콘크리트 아오야마 아파트는 76년을 버텼지만 2003년부터 헐렸고, 그 자리에 오모테산도 힐즈가 들어섰어요. 건물보다 땅이 훨씬 비싸졌기 때문이에요.</p>
{img('aoyama-2002', '아오야마 아파트(2002)', C_AOYAMA, True)}
{img('aoyama-replica', '지금 남은 재현동', C_REPLICA, True)}
<p><b>Q5. 땅값이 힘을 못 쓰는 곳은요?</b><br>도쿄 밖은 이야기가 달라요. 일본 전체 빈집이 약 900만 호(13.8%)예요. 헐고 새로 짓는 도시와 비어 가는 동네가 함께 있어요.</p>
{img('chart-vacant', '일본의 빈집', CHART, True)}

{h2('숫자로 보는 도쿄 재건축')}
<table {T2}><tbody>
{tr('3,465ha · 44%', '1923년 관동대지진으로 불탄 면적과 비율')}
{tr('약 90%', '불탄 땅 중 구획정리로 다시 짠 비율(약 3,117ha)')}
{tr('1924년', '일본 첫 국가 내진 기준')}
{tr('76% · 3%', '고베 지진 붕괴 건물 중 1971년 이전·1981년 이후 비율')}
{tr('76년', '아오야마 아파트가 버틴 시간(1927~2003)')}
{tr('약 30%', '서울 아파트 중 준공 30년 넘은 비율(2026.4)')}
</tbody></table>

{h2('도쿄에서 걸어서 볼 곳')}
<p><b>오모테산도 힐즈</b> — 옛 아오야마 아파트 자리예요. 안쪽에 옛 아파트 한 동을 본뜬 건물이 남아 있어요.</p>
{img('aoyama-replica', '오모테산도 힐즈 안의 재현동', C_REPLICA, True)}
<p><b>마루노우치</b> — 도쿄역 앞 고층 빌딩가예요. 1923년 큰불이 번졌던 곳이기도 해요.</p>
{img('station', '도쿄역 앞 마루노우치 일대', PX, True)}
<p><b>시부야 스크램블 교차로</b> — 서울만 한 땅에 973만 명이 산다는 걸 몸으로 느낄 수 있어요.</p>
{img('shibuya', '시부야 교차로', PX, True)}

{h2('한국에서 가는 법')}
<table {T2}><tbody>
{tr('비행', '인천 → 도쿄 직항 두 시간 반쯤(약 1,200km)')}
{tr('공항', '나리타(NRT)·하네다(HND) 두 곳')}
</tbody></table>
<p>항공 일정과 입국 규정은 자주 바뀌어요. 출국 전에 항공사 일정과 일본 정부 안내를 꼭 다시 확인하세요.</p>

{h2('영상으로 보기')}
<p>기록사진과 지도로 질문을 따라가는 영상이에요.</p>
<p {GRAY}>[영상 넣는 자리] 유튜브 '도쿄는 왜 멀쩡한 집을 허물고 새로 지을까' 본편 주소를 글쓰기 창 '링크' 버튼으로 붙여 영상 카드로 넣고, 이 회색 줄은 지워 주세요.</p>

{h2('마무리')}
<p>도쿄는 건물을 쓰고 버리는 도시가 아니라, 땅을 지키려고 건물을 갈아 끼우는 도시였어요. 서울 아파트의 약 30%도 지은 지 30년이 넘었고, 2025년 6월 4일부터 준공 30년 이상 재건축은 안전진단을 면제해요. 우리는 왜 허물고, 무엇을 지키려는 걸까요?</p>
{img('chart-seoul', '한국 서울의 오래된 아파트', CHART, True)}
<p>연표와 지도, 사진 출처를 더 자세히 담은 글은 브동산 홈페이지에 있어요: <a href="{URL}">{URL}</a></p>
{img('crossing', '도쿄 도심의 거리', PX, True)}

<p> </p><p {GRAY}>출처: {'; '.join(t.split(' — ')[0] for t, u in S.SOURCES)}. 사진은 Wikimedia Commons(사진마다 저작자·라이선스 표기), Pexels 영상 캡처, 지도는 브동산 자체 제작 개략도(© OpenStreetMap contributors · Natural Earth)예요.</p>
<p {GRAY}>태그: {' '.join('#' + t for t in NTAGS.split(','))}</p>

</body></html>
'''
open(OUTN + f'{SLUG}-naver.html', 'w', encoding='utf-8').write(nv)
print('naver', len(nv))

used = set(re.findall(r'images/%s/([^"]+)' % SLUG, site)) | set(re.findall(r'%s([^"]+)' % re.escape(IMGURL), nv))
for f in os.listdir(IMG):
    if f not in used and f != 'thumb.jpg': os.remove(IMG + f)
print('kept images', len(os.listdir(IMG)))
