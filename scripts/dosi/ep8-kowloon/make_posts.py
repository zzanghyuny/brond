# -*- coding: utf-8 -*-
"""구룡성채 편(세계 도시 이야기 No.008) 사이트 글 + 네이버용 HTML + 이미지. 사용: python3 make_posts.py
사이트 글(평서문)은 영상의 질문 사슬(Hook → Context → Origin → 숨은 비밀 → 반전 → Insight)을 그대로 따르고,
네이버용(해요체)은 한눈에 표 → 질문 다섯 개로 보는 구룡성채 → 숫자로 보기 → 지금 가서 볼 곳 → 가는 법 → 영상 → 마무리로 순서·표현을 바꾼다.
옛 사진은 자유 이용 사진(Public domain·CC)만 쓰고 장마다 저작자·라이선스를 적는다. 성채 안쪽 생활 사진(Greg Girard·Ian Lambot 책)은 쓰지 않는다.
위성 사진은 Mapbox(© Mapbox © Maxar)를 본문에만 쓰고 표지에는 쓰지 않는다.
"""
import os, sys, json, subprocess, html, importlib.util, re
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, '..', 'lib'); sys.path.insert(0, LIB)
import dosi_gfx as gfx
spec = importlib.util.spec_from_file_location('script', os.path.join(HERE, 'script.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
EP = S.EP; GEO = json.load(open(EP['geo'])); REPO = '/home/claude/brond/'
SLUG = 'kowloon-walled-city-structure'; IMG = REPO + f'posts/images/{SLUG}/'; os.makedirs(IMG, exist_ok=True)
URL = f'https://www.brandongsan.com/posts/{SLUG}.html'; IMGURL = f'https://www.brandongsan.com/posts/images/{SLUG}/'
DATE, DATEL = '2026-12-02', '2026. 12. 2'; TAG = '도시이야기 No.008'
TITLE = '구룡성채, 축구장 4개도 안 되는 땅에 어떻게 3만 3천 명이 살았을까 — 규칙이 사라진 땅의 도시'
NTITLE = '홍콩 구룡성채 도시 총정리 | 서울보다 80배 빽빽했던 동네, 모두 14층에서 멈춘 이유, 공원이 되기까지'
OUTN = EP['work'] + 'naver/'; os.makedirs(OUTN, exist_ok=True)
PH = '/home/claude/media/photos_kw/'; MB = '/home/claude/media/mapbox_kw/'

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
PHOTOS = dict(hkg=('35231774', 3), night=('37760048', 6), lionrock=('5349089', 8), kaitak=('10709521', 10), dense=('4355373', 8), towers=('9090266', 8), skyline=('4463746', 5))
for k, (c, t) in PHOTOS.items(): photo(c, t, k)
for f, name in (('cm/c03_aerial1989.jpg', 'cover'), ('cm/c01_1898.jpg', 'kwc-1898'), ('cm/c02_rudolph.jpg', 'kwc-rudolph'), ('cm/c04_earlymodel.jpg', 'model-early'),
                ('cm/c05_streetmap.jpg', 'street-map'), ('cm/c09_southgate.jpg', 'south-gate'), ('cm/c10_park01.jpg', 'park-gate'), ('cm/c11_park03.jpg', 'park-moongate'),
                ('cm/c13_checker.jpg', 'checkerboard'), ('cm/c14_cx747.jpg', 'kaitak-747'), ('cm/c15_cxfinal.jpg', 'kaitak-final'), ('cm/c16_lights1962.jpg', 'lights-1962'),
                ('cm/c17_cx_hif.jpg', 'kaitak-1997'), ('cm/c19_bronze.jpg', 'bronze-model'), ('cm/c23_park2025.jpg', 'yamen')):
    save_pair(Image.open(PH + f).convert('RGB'), name)
# 위성 사진(Mapbox)은 영상에만 쓰고 저장소·글에는 넣지 않는다

# ---------------- 지도·그래픽(본편 그래픽의 마지막 장면)
def render_last(name, o, W, H, short, ui, out):
    gfx.UI = ui; gfx.FPS = 2; last = None
    for fr in gfx.frames(name, W, H, 9.0, [0.4, 3.0, 5.0], o, GEO, short): last = fr
    Image.frombytes('RGB', (W, H), last).save(out, quality=86, optimize=True)
A = [(sh[1], sh[2]) for s in S.LONG for sh in s['shots'] if sh[0] == 'anim']
byname = {}
for n, o in A: byname.setdefault(n, []).append(o)
kow = dict(S.KOWLOON[2]); kow.pop('shrink', None)
for key, name, o in (('chart-density', 'card', byname['card'][0]), ('map-flight', 'flight', byname['flight'][0]), ('map-kowloon', 'map', kow),
                     ('map-canton', 'map', S.CANTON[2]), ('chart-1948', 'card', byname['card'][1]), ('chart-height', 'stack', byname['stack'][0]),
                     ('map-approach', 'map', S.APPROACH[2]), ('chart-1987', 'card', byname['card'][2]), ('map-route', 'recap', byname['recap'][0])):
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
MBC = '위성 사진 © Mapbox © Maxar'
WC = ' · Wikimedia Commons'
MAPCAP = '브동산 자체 제작 개략도 · 지도 © OpenStreetMap contributors · © Mapbox · Natural Earth · 실제 경계·축척과 다를 수 있음'
CHART = '브동산 정리'
C_AERIAL = '사진 Ian Lambot(1989) · CC BY-SA 4.0' + WC
C_1898 = '사진 1898년 · Public domain' + WC
C_RUD = '사진 Paul Rudolph(1960~1980년) · Public domain(미국 의회도서관)' + WC
C_MODEL = '홍콩역사박물관 모형 · 사진 Ceeseven · CC BY-SA 3.0' + WC
C_MAP = '1980년대 건물·골목 지도 · 사진 Lord Jaraxxus · CC BY-SA 4.0' + WC
C_GATE = '남문 터 · 사진 Cathouse116 · CC BY-SA 3.0' + WC
C_PARK = '사진 Abasaa · Public domain' + WC
C_CHECK = '사진 Ubahnverleih(2023) · CC0' + WC
C_YW = '사진 Ywchow · Public domain' + WC
C_LIGHT = '사진 1962년 · Public domain' + WC
C_GW = '사진 Gary Watt(1997) · GFDL 1.2' + WC
C_BRONZE = '공원 입구 청동 모형 · 사진 Archangelselect · CC BY-SA 3.0' + WC
C_YAMEN = '옛 관청(아문) 건물 · 사진 姒姓賢寧(2025) · CC0' + WC

# ---------------- 사이트 글
tmpl = open(REPO + 'posts/las-vegas-city-structure.html', encoding='utf-8').read()
head = tmpl[:tmpl.find('<title>')]
style = tmpl[tmpl.find('<style>'):tmpl.find('</head>')]
foot = tmpl[tmpl.find('<footer>'):]
DESC = '1987년 조사로 2.6ha 땅에 3만 3천 명이 살던 홍콩 구룡성채. 1898년 조약이 이 성만 빼놓은 일, 아무도 다스리지 않은 땅, 1948년 광저우에서 불탄 영국 영사관, 남쪽 800m 카이탁 착륙 길이 정한 13~14층 높이, 1987년 두 정부의 철거 발표까지 질문을 따라 정리했다.'

CITY = [(SLUG, '도시이야기 No.008', TITLE),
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

{img('cover', '1989년 하늘에서 내려다본 구룡성채. 높이가 비슷한 건물들이 한 덩어리로 붙어 있다', '1989년의 구룡성채 · ' + C_AERIAL)}
<section><p class="lede">라스베이거스는 규칙이 만든 도시였다. 그렇다면 규칙이 하나도 없는 땅에는 어떤 도시가 생길까. 1995년 12월 22일 홍콩 구룡에 문을 연 공원 자리에는, 8년 전 3만 3천 명이 사는 동네가 있었다. 땅은 2.6ha, 축구장 4개도 안 되는 넓이였다. 이 좁은 땅에 어떻게 3만 3천 명이 살았을까?</p>
<p class="note">이 글은 브동산 '세계 도시 이야기 — 도시의 비밀' No.008(CITY-008-KOWLOON) 영상과 함께 만들었다. 질문 하나를 따라가며, 답이 다음 질문을 낳는 순서로 썼다.</p></section>

<section><h2>1. 얼마나 빽빽했을까</h2>
<p>1987년 홍콩 정부 조사에서 구룡성채에는 2.6ha 땅에 약 3만 3천 명이 살았다. 1㎢로 바꾸면 약 127만 명이다. 2025년 서울의 인구 밀도(1㎢당 1만 5,432명)와 비교하면 80배쯤 빽빽하다.</p>
{img('chart-density', '구룡성채와 서울의 1제곱킬로미터당 인구 비교', '구룡성채 1987년 조사와 서울 2025년 인구 밀도 · ' + CHART)}
<div class="tbl-wrap"><table class="rule"><thead><tr><th>항목</th><th>구룡성채(1987)</th><th>서울(2025)</th></tr></thead><tbody>
<tr><td>면적</td><td>2.6ha(0.026㎢) · 축구장 4개 미만</td><td>605㎢</td></tr>
<tr><td>인구</td><td>약 3만 3천 명</td><td>934만 명</td></tr>
<tr><td>1㎢당 인구</td><td>약 127만 명(브동산 계산)</td><td>1만 5,432명</td></tr>
</tbody></table></div>
<p class="note">출처: Wikipedia(1987년 홍콩 정부 조사 인용), e-나라지표(인구밀도). 1㎢당 인구는 33,000 ÷ 0.026으로 브동산이 계산했다. 축구장은 국제 규격 105×68m 기준이다.</p>
</section>

<section><h2>2. 인천에서 홍콩까지, 그리고 비행기가 내려앉던 동네</h2>
<p>구룡성채가 있던 곳은 홍콩 구룡이다. 인천에서 홍콩까지는 직항으로 3시간 50분 안팎, 거리는 약 2,070km다. 지금 비행기는 바다를 메운 첵랍콕의 새 공항에 내리지만, 1998년 7월 6일까지는 시내 한가운데 카이탁 공항에 내렸다. 그때 비행기는 구룡성채 바로 위로 내려앉았다. 이 사실은 이 이야기의 마지막 열쇠가 된다.</p>
{img('map-flight', '인천에서 홍콩으로 가는 직항 항로 개략도', '인천 → 홍콩 직항(개략) · ' + MAPCAP)}
{img('hkg', '첵랍콕 홍콩 국제공항 터미널과 주차장', '지금의 홍콩 국제공항(첵랍콕) · ' + PX)}
{img('lights-1962', '1962년 구룡성 일대 건물 지붕 위에 세운 카이탁 공항 착륙 유도등', '1962년 구룡성 일대 지붕 위의 착륙 유도등 · ' + C_LIGHT)}
<p class="note">출처: KAYAK(인천→홍콩 직항 3시간 50분 안팎), Wikipedia(Kai Tak Airport). 노선과 입국 규정은 출국 전 항공사와 홍콩 정부 안내로 다시 확인하자.</p>
</section>

<section><h2>3. 성채는 어디에 있었을까</h2>
<p>구룡성채는 구룡반도 북쪽, 사자산 아래 기슭에 있었다. 지금은 구룡성채 공원(넓이 약 3.1ha)이 그 자리를 차지한다. 바로 앞바다 구룡만에는 바다를 메워 만든 카이탁 활주로가 뻗어 있었다.</p>
{img('map-kowloon', '구룡성채와 사자산, 카이탁 활주로, 구룡만 위치 개략도', '구룡성채(황동색)와 옛 카이탁 활주로 · ' + MAPCAP)}
{img('lionrock', '구룡 북쪽에서 바라본 사자산', '구룡 북쪽의 사자산 · ' + PX)}
<p>영국이 다스리던 홍콩 한가운데에 왜 이런 동네가 생겼을까. 이 글은 네 곳을 따라간다. 성채 자리, 카이탁 활주로, 광저우 사몐섬, 체커보드 언덕이다.</p>
{img('map-route', '이 글에서 가는 네 곳 개략도', '이 글에서 가는 네 곳 · ' + MAPCAP)}
</section>

<section><h2>4. 기원 — 왜 이 땅만 빠졌을까 (1847 · 1898)</h2>
<p>시작은 1847년 청나라가 쌓은 작은 돌성이다. 아편전쟁 뒤 홍콩섬을 영국에 내준 청나라는 맞은편 구룡의 진지를 돌성으로 키웠고, 성벽은 1847년에 완공됐다. 바다 건너 영국을 지켜보는 요새였다.</p>
{img('model-early', '성벽에 둘러싸인 초기 구룡성채 모형', '초기 구룡성채 모형 · ' + C_MODEL)}
<p>1898년 영국은 홍콩 북쪽 땅(신계)을 99년 동안 빌리는 조약을 맺었다. 그런데 이 조약은 구룡성채만 빼놓았다. 청나라 관리가 계속 다스린다는 조건이었다. 당시 성 안에는 군인 500여 명과 주민 200명, 모두 700명쯤이 있었다. 이렇게 구룡성채는 영국 땅 한가운데 남은 청나라 땅이 됐다.</p>
{img('kwc-1898', '1898년 구룡성채 앞 모습', '1898년의 구룡성채 · ' + C_1898)}
<p>그런데 지금 이곳에는 성벽이 없다. 성벽은 어디로 갔을까?</p>
{img('south-gate', '구룡성채 공원에 남은 남문 터 돌판', '남아 있는 남문 터 · ' + C_GATE)}
</section>

<section><h2>5. 성벽은 어디로 갔을까 (1899 · 1940 · 1942)</h2>
<p>1899년 영국군이 성에 들어왔고 청나라 관리와 군인은 물러났다. 하지만 중국은 이 땅이 여전히 중국 땅이라고 주장했다. 영국도 중국도 실제로 다스리지 않는 땅이 되자 성 안은 점점 비어 갔고, 1940년쯤에는 관청과 학교, 집 한 채만 남았다.</p>
{img('park-gate', '구룡성채 공원 입구의 옛 돌기둥', '구룡성채 공원 입구 · ' + C_PARK)}
<p>그리고 일본군이 홍콩을 점령한 1942년, 카이탁 공항을 넓히면서 성벽을 허물어 그 돌을 활주로 재료로 썼다. 성벽은 사라졌지만 땅의 주인은 여전히 정해지지 않았다. 전쟁이 끝나자 이 빈 땅으로 사람들이 몰려왔다. 그럼 영국은 왜 이들을 내보내지 못했을까?</p>
{img('kaitak', '지금의 카이탁 일대를 미니어처처럼 찍은 모습', '지금의 카이탁 일대 · ' + PX)}
</section>

<section><h2>6. 숨은 비밀 — 영국은 왜 손을 못 댔을까 (1948 · 1963)</h2>
<p>답은 1948년 1월에 나온다. 1월 5일 홍콩 정부가 성 안 판잣집 54채를 헐었고, 1월 12일 다시 철거하러 간 경찰이 주민과 충돌했다. 그리고 1월 16일, 130km 떨어진 광저우에서 시위대가 사몐섬의 영국 영사관에 불을 질렀다. 철거 열하루 만에 일이 국경 너머로 번진 것이다.</p>
{img('map-canton', '구룡성채에서 광저우 사몐섬까지 130킬로미터 개략도', '구룡성채 → 광저우 사몐섬 · ' + MAPCAP)}
{img('chart-1948', '1948년 1월 5일, 12일, 16일 사건 정리', '1948년 1월의 열하루 · ' + CHART + '(영국 의회 기록·미국 국무부 외교문서)')}
<p>1963년 홍콩 정부가 다시 철거하려 하자 이번에는 베이징이 공식으로 항의했고, 계획은 또 멈췄다. 구룡성채는 누구도 손댈 수 없는 땅이 됐다. 그래서 집은 허가 없이 지어졌다. 빈 땅에 짓고, 땅이 다 차자 집 위에 또 올렸다.</p>
{img('kwc-rudolph', '1960~1970년대 층층이 올라간 구룡성채 건물들', '1960~1980년 사이의 구룡성채 · ' + C_RUD)}
{img('street-map', '1980년대 구룡성채의 건물과 골목을 그린 지도', '1980년대 건물·골목 지도 · ' + C_MAP)}
<p>그런데 막는 규칙이 없는데도 건물 높이는 거의 비슷했다. 왜일까?</p>
</section>

<section><h2>7. 왜 모두 14층에서 멈췄을까</h2>
<p>1960~70년대 건물은 빠르게 올라가 대부분 10층을 넘겼다. 그런데 모두 13~14층 언저리에서 멈췄다. 답은 처음에 본 비행기다. 성채 남쪽 약 800m에 카이탁 공항 13번 활주로 끝이 있었고, 착륙하는 비행기는 이 동네 위를 낮게 지나갔다.</p>
{img('chart-height', '구룡성채 건물 높이가 13~14층에서 멈춘 모습을 나타낸 그림', '구룡성채 건물 높이 · ' + CHART)}
{img('map-approach', '체커보드 언덕에서 꺾어 구룡성채 옆을 지나 카이탁 활주로로 내려앉는 착륙 길 개략도', '착륙 길(개략) · ' + MAPCAP)}
<p>조종사들은 성채 서쪽 체커보드 언덕의 바둑판 무늬를 보고 오른쪽으로 47° 꺾어 활주로에 맞췄다. 비행기 길보다 높이 지을 수는 없었다. 아무 규칙도 없던 이 동네에 남은 규칙은 딱 하나, 하늘 길이었다. 규칙이 하나뿐이니 건물은 그 높이까지 꽉 차올랐고, 3만 3천 명이 이 좁은 땅에 층층이 쌓였다.</p>
{img('checkerboard', '구룡성채 공원에서 바라본 체커보드 언덕', '구룡성채 공원에서 본 체커보드 언덕 · ' + C_CHECK)}
{img('kaitak-final', '구룡 시내 건물 사이로 낮게 내려앉는 캐세이퍼시픽 747', '카이탁으로 내려앉는 747 · ' + C_YW)}
{img('kaitak-1997', '1997년 구룡 시내 위를 지나 카이탁으로 착륙하는 747', '1997년 카이탁 착륙 · ' + C_GW)}
</section>

<section><h2>8. 반전 — 100년 다툼의 끝 (1984 · 1987 · 1993~1994)</h2>
<p>1984년 영국과 중국은 홍콩을 1997년에 돌려주기로 합의했다. 그리고 1987년 1월 14일, 두 정부는 구룡성채를 허문다고 함께 발표했다. 100년 가까이 다툰 이 땅을 두고 두 나라가 처음 함께 내린 결정이 철거였다.</p>
{img('chart-1987', '1987년 철거 발표부터 1995년 공원 개장까지 정리', '두 정부가 함께 내린 결정 · ' + CHART)}
<p>주민 보상에는 27억 홍콩달러가 들었고, 철거는 1993년 3월에 시작해 1994년 4월에 끝났다. 1995년 12월 22일 그 자리에 구룡성채 공원이 문을 열었다. 옛 관청(아문) 건물과 남문 터가 공원 안에 남았다.</p>
{img('yamen', '구룡성채 공원에 남은 옛 관청(아문) 건물', '옛 관청 건물 · ' + C_YAMEN)}
{img('bronze-model', '구룡성채 공원 입구의 청동 모형', '공원 입구의 구룡성채 청동 모형 · ' + C_BRONZE)}
<p>1998년 7월 카이탁 공항도 문을 닫았다. 하늘 길이 사라지자 이 일대의 엄격하던 높이 제한도 풀렸고, 옛 활주로 자리에는 새 아파트와 경기장이 들어섰다.</p>
</section>

<section><h2>9. 통찰 — 규칙이 사라져도 도시는 비지 않는다</h2>
<div class="tbl-wrap"><table class="rule"><thead><tr><th>때</th><th>무슨 일이 있었나</th><th>도시에 남긴 것</th></tr></thead><tbody>
<tr><td>1847</td><td>청나라가 돌성을 쌓음</td><td>성벽에 둘러싸인 2.6ha</td></tr>
<tr><td>1898</td><td>신계 조차 조약이 이 성만 뺌</td><td>영국 땅 한가운데 남은 청나라 땅</td></tr>
<tr><td>1899·1942</td><td>청 관리가 물러나고, 성벽 돌은 카이탁 활주로로</td><td>아무도 다스리지 않는, 벽 없는 땅</td></tr>
<tr><td>1948·1963</td><td>철거 시도가 광저우 방화·베이징 항의로 멈춤</td><td>허가 없이 집 위에 집</td></tr>
<tr><td>~1998</td><td>남쪽 800m 카이탁 착륙 길</td><td>13~14층에서 멈춘 높이</td></tr>
<tr><td>1987·1993~94</td><td>두 정부가 함께 철거 결정</td><td>공원 · 옛 관청 건물과 남문 터</td></tr>
</tbody></table></div>
<p>축구장 4개도 안 되는 땅에 3만 3천 명이 살 수 있었던 것은, 막는 규칙은 없고 하늘 길 하나만 높이를 정했기 때문이다. 규칙이 사라져도 도시는 비지 않는다. 남은 규칙 하나를 따라 끝까지 빽빽해질 뿐이다. 한국 아파트의 높이와 동 사이 간격도 규칙이 정한다. 규칙이 하나도 없다면, 우리 동네는 몇 층까지 올라갔을까?</p>
{img('dense', '홍콩의 빽빽한 공공 주택 단지를 위에서 내려다본 모습', '홍콩의 공공 주택 단지 · ' + PX)}
<p class="note">다음 세계 도시 이야기 No.009는 반대로 나라가 집을 지어 주는 도시, 싱가포르다.</p>
</section>

<section><h2>참고한 자료</h2><ul class="src">
{SRC_LIST}
</ul>
<p class="note">사진: Wikimedia Commons(사진마다 저작자·라이선스 표기 — Ian Lambot CC BY-SA 4.0, Paul Rudolph Public domain 외), Pexels 영상 캡처(Pexels License). 지도: 브동산 자체 제작 개략도(© OpenStreetMap contributors · © Mapbox · Natural Earth). 구룡성채 안쪽 생활을 담은 사진집(Greg Girard·Ian Lambot, 『City of Darkness』)의 사진은 저작권 때문에 싣지 않았다.</p></section>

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
NTAGS = '구룡성채,홍콩,홍콩여행,구룡성채공원,카이탁공항,체커보드언덕,인구밀도,홍콩역사,세계도시이야기,도시의비밀,도시이야기,도시구조,브동산'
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
cover_candidates: cover-n.jpg (대표사진 = 1989년 구룡성채 항공 사진, Ian Lambot CC BY-SA 4.0)
site_url: {URL}
series: 세계 도시 이야기 — 도시의 비밀 No.008 (CITY-008-KOWLOON)
-->
<title>{NTITLE} — 네이버 블로그 복사용</title>
<style>
body{{font-family:'Nanum Myeongjo','NanumMyeongjo','AppleMyungjo',serif;line-height:1.8;font-size:16px;color:#111;max-width:720px;margin:0 auto;padding:24px;}}
h1{{font-size:26px;}} h2{{font-size:20px;font-weight:800;margin-top:42px;border-top:1px solid #E3E3E3;padding-top:30px;}} h3{{font-size:17px;}}
img{{max-width:100%;display:block;}} ul{{padding-left:20px;}} li{{margin:8px 0;}}
</style>
</head>

<body>

<p><strong>축구장 4개도 안 되는 땅에 3만 3천 명이 살던 동네가 홍콩에 있었어요. 아무 규칙도 없던 이 동네의 건물이 왜 모두 13~14층에서 멈췄는지, 질문 다섯 개로 따라가 봤어요.</strong></p><p {GRAY}>브동산 · 세계 도시 이야기 No.008 · {DATEL}</p>
<h1>{NTITLE}</h1>

{img('cover', '1989년 하늘에서 본 구룡성채', '1989년의 구룡성채 · ' + C_AERIAL, True)}

{h2('구룡성채 한눈에 보기')}
<table {T2}><tbody>
{tr('어디', '홍콩 구룡반도 북쪽(지금은 구룡성채 공원)')}
{tr('넓이', '2.6ha · 축구장 4개가 안 돼요')}
{tr('인구', '약 3만 3천 명(1987년 조사)')}
{tr('빽빽함', '1㎢당 약 127만 명 · 서울의 80배쯤(브동산 계산)')}
{tr('건물 높이', '대부분 10층 넘게, 13~14층에서 멈춤')}
{tr('지금', '1993~1994년 철거 → 1995년 12월 22일 공원 개장')}
</tbody></table>
{img('chart-density', '구룡성채와 서울 인구 밀도 비교', CHART, True)}

{h2('질문 다섯 개로 보는 구룡성채')}
<p><b>Q1. 왜 이 성만 조약에서 빠졌을까요?</b><br>1847년 청나라가 쌓은 돌성이에요. 1898년 영국이 홍콩 북쪽 땅(신계)을 99년 동안 빌릴 때, 청나라 관리가 계속 다스린다는 조건으로 이 성만 빼놓았어요. 그때 성 안엔 700명쯤 있었어요.</p>
{img('kwc-1898', '1898년 구룡성채', C_1898, True)}
<p><b>Q2. 그럼 성벽은 어디로 갔을까요?</b><br>1899년 영국군이 들어오자 청나라 관리들은 물러났지만, 중국은 계속 자기 땅이라고 했어요. 아무도 다스리지 않는 땅이 됐죠. 성벽은 일본군 점령 때 헐려서, 그 돌이 카이탁 공항 활주로를 넓히는 데 쓰였어요.</p>
{img('kaitak', '지금의 카이탁 일대', PX, True)}
<p><b>Q3. 영국은 왜 사람들을 내보내지 못했을까요?</b><br>1948년 1월 판잣집을 헐자, 열하루 만에 130km 떨어진 광저우에서 영국 영사관이 불탔어요. 1963년엔 베이징이 공식 항의해 또 멈췄고요. 그 뒤로 집은 허가 없이 집 위에 또 올라갔어요.</p>
{img('map-canton', '구룡성채에서 광저우까지 개략도', MAPCAP, True)}
{img('kwc-rudolph', '층층이 올라간 구룡성채 건물들', C_RUD, True)}
<p><b>Q4. 규칙이 없는데 왜 모두 14층에서 멈췄을까요?</b><br>남쪽 약 800m에 카이탁 공항 활주로가 있었거든요. 착륙하는 비행기가 이 동네 위를 낮게 지났어요. 아무 규칙도 없던 동네에 남은 규칙 하나, 하늘 길이 높이를 정한 거예요.</p>
{img('map-approach', '카이탁 착륙 길 개략도', MAPCAP, True)}
{img('kaitak-final', '건물 사이로 내려앉는 747', C_YW, True)}
<p><b>Q5. 100년 가까이 다툰 이 땅은 어떻게 끝났을까요?</b><br>1987년 1월 14일 영국과 중국 정부가 함께 철거를 발표했어요. 이 땅을 두고 두 나라가 처음 함께 내린 결정이 철거였던 셈이에요. 주민 보상에 27억 홍콩달러가 들었고, 1993년 3월부터 1994년 4월까지 허물었어요.</p>
{img('chart-1987', '철거 발표부터 공원 개장까지', CHART, True)}

{h2('숫자로 보는 구룡성채')}
<table {T2}><tbody>
{tr('1847년', '청나라 돌성 완공')}
{tr('1898년', '조약에서 빠짐 · 성 안 약 700명')}
{tr('1948년 1월', '철거 열하루 만에 광저우 영국 영사관 방화')}
{tr('약 800m', '성채에서 카이탁 활주로 끝까지')}
{tr('13~14층', '건물이 멈춘 높이')}
{tr('27억 홍콩달러', '철거 주민 보상')}
</tbody></table>

{h2('지금 가서 볼 수 있는 곳')}
<p><b>옛 관청 건물</b> — 공원 한가운데 청나라 때 관청(아문) 건물이 남아 있어요.</p>
{img('yamen', '구룡성채 공원의 옛 관청 건물', C_YAMEN, True)}
<p><b>남문 터</b> — 성벽은 없지만 남문 자리의 돌판이 남아 있어요.</p>
{img('south-gate', '남문 터 돌판', C_GATE, True)}
<p><b>청동 모형</b> — 공원 입구에 철거 직전 구룡성채를 본뜬 청동 모형이 있어요.</p>
{img('bronze-model', '구룡성채 청동 모형', C_BRONZE, True)}
<p><b>체커보드 언덕</b> — 공원에서 서쪽을 보면, 조종사들이 방향을 틀던 바둑판 무늬 언덕이 보여요.</p>
{img('checkerboard', '체커보드 언덕', C_CHECK, True)}

{h2('한국에서 가는 법')}
<table {T2}><tbody>
{tr('비행', '인천 → 홍콩 직항 3시간 50분 안팎(약 2,070km)')}
{tr('도착', '첵랍콕 홍콩 국제공항(1998년 7월부터)')}
{tr('공원 자리', '구룡반도 북쪽 구룡성(Kowloon City) 일대')}
</tbody></table>
<p>노선과 입국 규정은 자주 바뀌어요. 출국 전에 항공사 일정과 홍콩 정부 안내를 꼭 다시 확인하세요.</p>

{h2('영상으로 보기')}
<p>기록사진과 위성 사진, 지도로 질문을 따라가는 영상이에요.</p>
<p {GRAY}>[영상 넣는 자리] 유튜브 '축구장 4개도 안 되는 땅에 어떻게 3만 3천 명이 살았을까' 본편 주소를 글쓰기 창 '링크' 버튼으로 붙여 영상 카드로 넣고, 이 회색 줄은 지워 주세요.</p>

{h2('마무리')}
<p>규칙이 사라져도 도시는 비지 않아요. 남은 규칙 하나를 따라 끝까지 빽빽해질 뿐이죠. 한국 아파트의 높이와 동 사이 간격도 규칙이 정해요. 규칙이 하나도 없다면, 우리 동네는 몇 층까지 올라갔을까요?</p>
<p>연표와 지도, 사진 출처를 더 자세히 담은 글은 브동산 홈페이지에 있어요: <a href="{URL}">{URL}</a></p>
{img('dense', '홍콩의 빽빽한 주택 단지', PX, True)}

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
