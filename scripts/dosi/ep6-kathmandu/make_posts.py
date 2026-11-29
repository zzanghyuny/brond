# -*- coding: utf-8 -*-
"""카트만두 편 사이트 글 + 네이버용 HTML + 이미지. 사용: python3 make_posts.py
사이트 글(평서문)은 영상 흐름(면적 → 가는 길 → 산에 둘러싸인 옛 호수 바닥 → 일곱 곳 여행 → 이 그릇이 가득 차면)을 따르고,
네이버용(해요체)은 한눈에 표 → 분지에 도시가 선 이유 3가지 → 꼭 보는 장면 4곳 → 사는 곳의 이동 표 → 지진으로 보는 카트만두 → 한국과의 인연 → 가는 법 → 영상으로 보기 → 마무리로 구성을 다르게 한다.
구글 어스 캡처는 본문 사진으로만 쓰고(출처 표기) 표지에는 쓰지 않는다. Wikimedia Commons 사진은 장마다 저작자·라이선스를 적는다.
"""
import os, sys, json, subprocess, html, importlib.util
from PIL import Image
from shapely.geometry import shape
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, '..', 'lib'); sys.path.insert(0, LIB)
import dosi_gfx as gfx
spec = importlib.util.spec_from_file_location('script', os.path.join(HERE, 'script.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
EP = S.EP; GEO = json.load(open(EP['geo'])); REPO = '/home/claude/brond/'
SLUG = 'kathmandu-city-structure'; IMG = REPO + f'posts/images/{SLUG}/'; os.makedirs(IMG, exist_ok=True)
URL = f'https://www.brandongsan.com/posts/{SLUG}.html'; IMGURL = f'https://www.brandongsan.com/posts/images/{SLUG}/'
DATE, DATEL = '2026-11-30', '2026. 11. 30'; TAG = '도시이야기 No.006'
TITLE = '카트만두는 왜 호수 바닥에 세워졌을까 — 산에 둘러싸인 분지 도시 이야기'
NTITLE = '네팔 카트만두 도시 총정리 | 산에 둘러싸인 옛 호수 분지, 일곱 곳으로 보는 도시, 한국에서 가는 법까지'
OUTN = EP['work'] + 'naver/'; os.makedirs(OUTN, exist_ok=True)
PH = '/home/claude/media/photos_ktm/'; GE = '/home/claude/media/gearth_ktm/'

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
PHOTOS = dict(cover=('34099272', 40), swayambhu_air=('39199841', 4), swayambhu=('37270664', 6), monkeys=('38754555', 3), durbar=('39203965', 6),
              asan=('34093834', 8), bhaktapur=('34077233', 6), nyatapola=('36307419', 20), yarn=('33672778', 5), thamel=('39363937', 6),
              boudha_air=('36508931', 4), boudha_dusk=('17485931', 40), suburb_air=('34099272', 90), city_hills=('34509771', 8),
              dharahara_new=('36753546', 4), end=('38004811', 8))
for k, (c, t) in PHOTOS.items(): photo(c, t, k)
for k in ('g3_valley3d', 'g4_swayambhu3d', 'g5_durbar3d', 'g6_bhaktapur3d', 'g7_singha3d', 'g8_thamel3d', 'g9_boudha3d', 'g10_city', 'g11_edge3d', 'g12_chobhar3d', 'g13_dharahara3d'):
    save_pair(Image.open(GE + k + '.jpg').convert('RGB'), 'ge-' + k.split('_', 1)[1])
for f, name in (('px/p_11531694.jpg', 'newar-house'), ('px/p_5954902.jpg', 'newar-people'), ('px/p_11472687.jpg', 'grain-drying'), ('px/p_11662801.jpg', 'rice-concrete'),
                ('px/p_33981155.jpg', 'concrete-city'), ('px/p_7806165.jpg', 'quake-bhaktapur'), ('px/p_7806189.jpg', 'quake-people'),
                ('cm/c07.jpg', 'singha-1915'), ('cm/c08.jpg', 'singha-1950s'), ('cm/c13.jpg', 'ktm-1920'), ('cm/c11.jpg', 'quake-1934'), ('cm/c14.jpg', 'freak-street'),
                ('cm/c03.jpg', 'dharahara-old'), ('cm/c00.jpg', 'dharahara-2015'), ('cm/c10.jpg', 'durbar-2015'), ('cm/c04.jpg', 'dharahara-new2'), ('cm/c15.jpg', 'ring-road'),
                ('cm/c21.jpg', 'kasthamandap'), ('cm/c06.jpg', 'city-dense')):
    save_pair(Image.open(PH + f).convert('RGB'), name)

# ---------------- 지도 그림
def render_last(name, o, W, H, short, ui, out):
    gfx.UI = ui; gfx.FPS = 2; last = None
    for fr in gfx.frames(name, W, H, 9.0, [0.4, 3.0, 5.0], o, GEO, short): last = fr
    Image.frombytes('RGB', (W, H), last).save(out, quality=86, optimize=True)
anims = {sh[1]: sh[2] for s in S.LONG for sh in s['shots'] if sh[0] == 'anim'}
terr = dict(anims['map']); terr.pop('shrink', None)
for key, name, o in (('map-size', 'overlay', anims['overlay']), ('map-flight', 'flight', anims['flight']), ('map-terrain', 'map', terr)):
    render_last(name, o, 1920, 804, False, 1.0, IMG + key + '.jpg')
    render_last(name, o, 1000, 1400, True, 1.35, IMG + key + '-n.jpg')
gfx.UI = 1.0

def route_map(W, H, out, s):
    """일곱 곳 여행 지도: 카트만두시 경계·강 위에 번호."""
    surf, cr = gfx.new_frame(W, H); B = (85.262, 27.648, 85.448, 27.742)
    pj = gfx.Proj.fit(B, (0, 0, W, H), pad=0.05)
    cr.set_source_rgba(*gfx.rgb(gfx.LAND)); cr.rectangle(0, 0, W, H); cr.fill()
    gfx.stroke_geom(cr, shape(GEO['kmc']), pj, gfx.SOFT, 0.55, 1.6 * s, fill_alpha=0.05)
    gfx.stroke_geom(cr, shape(GEO['rivers']), pj, (0x6E, 0x8F, 0xB0), 0.8, 2.4 * s)
    P = GEO['places']; pts = [pj(P[k]['lon'], P[k]['lat']) for k, _ in S.STOPS]
    gfx.polyline(cr, pts, gfx.BRASS, 0.7, 2.2 * s, [7 * s, 6 * s])
    offs = {0: (-1, -0.7), 1: (-1, -0.3), 2: (-1, 0.8), 3: (1, 0.9), 4: (1, -0.9), 5: (-1, -1.0), 6: (-1, 0.9)}
    for i, ((k, nm), (x, y)) in enumerate(zip(S.STOPS, pts)):
        gfx.dot(cr, x, y, 11 * s, gfx.BRASS, 1.0); dx, dy = offs[i]
        gfx.label(cr, f'{i + 1} {nm}', x + dx * 22 * s, y + dy * 30 * s, 30 * s, gfx.INK, 1.0, 'lm' if dx > 0 else 'rm')
    gfx.put_text(cr, '카트만두시 경계', *pj(85.335, 27.738), 'se6', 24 * s, gfx.FAINT, 1.0, 'mm')
    gfx.put_text(cr, '바그마티강', *pj(85.36, 27.668), 'se6', 24 * s, (0x7E, 0x9A, 0xB8), 1.0, 'mm')
    gfx.put_text(cr, '브동산 자체 제작 개략도 · © OpenStreetMap contributors', 24 * s, H - 24 * s, 'r', 18 * s, gfx.FAINT, 1.0, 'lb')
    Image.frombytes('RGB', (W, H), gfx.to_bytes(surf, W, H)).save(out, quality=88, optimize=True)
route_map(1920, 1100, IMG + 'map-route.jpg', 1.0)
route_map(1000, 1000, IMG + 'map-route-n.jpg', 0.8)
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
PX = '영상 캡처 Pexels'; PXP = '사진 Pexels'
GEC = '위성·3D 화면 Google Earth(2026 이미지)'; GEC2 = '위성·3D 화면 Google Earth'
MAPCAP = '브동산 자체 제작 개략도 · 지도 © OpenStreetMap contributors · Natural Earth · 지형 Copernicus DEM · 실제 경계·축척과 다를 수 있음'
C_SD15 = '사진 Dirgha Man Chitrakar(1915) · Public domain · Wikimedia Commons'
C_SD50 = '사진 1950년대 · Public domain · Wikimedia Commons'
C_K20 = '사진 1920년 무렵 · Public domain · Wikimedia Commons'
C_Q34 = '사진 1934년(키란 만 치트라카르 수집) · Public domain · Wikimedia Commons'
C_FS = '사진 Holynow · CC BY-SA 3.0 · Wikimedia Commons'
C_DH = '사진 janak bhatta · CC BY 3.0 · Wikimedia Commons'
C_D15 = '사진 Ameet Ranjit Photography(2015.4.25) · CC BY-SA 4.0 · Wikimedia Commons'
C_DS15 = '사진 Nirjal stha(2015.4.26) · CC BY-SA 4.0 · Wikimedia Commons'
C_DN = '사진 Ganesh Paudel(2025) · CC BY-SA 4.0 · Wikimedia Commons'
C_RR = '사진 Gaurav Dhwaj Khadka · CC BY-SA 4.0 · Wikimedia Commons'
C_KM = '사진 MiraclePotato(2023) · CC BY-SA 4.0 · Wikimedia Commons'
C_CD = '사진 Muhammad Saddam Hussain · CC BY 4.0 · Wikimedia Commons'
C_QB = '사진 Sanej Prasad Suwal · Pexels'

# ---------------- 사이트 글
tmpl = open(REPO + 'posts/baku-city-structure.html', encoding='utf-8').read()
head = tmpl[:tmpl.find('<title>')]
style = tmpl[tmpl.find('<style>'):tmpl.find('</head>')]
foot = tmpl[tmpl.find('<footer>'):]
DESC = '네팔의 수도 카트만두는 해발 1,400m, 산에 둘러싸인 옛 호수 바닥에 선 도시다. 스와얌부나트에서 더르바르 광장, 박타푸르, 라나 궁전, 타멜, 링로드 밖 새 동네, 두 번 무너지고 다시 선 다라하라까지 커 온 순서대로 정리했다.'

# 도시이야기 글 목록(최신순) — '도시이야기의 다른 포스팅'은 자기 글을 뺀 최신 5편
CITY = [('kathmandu-city-structure', '도시이야기 No.006', TITLE),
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

{img('cover', '산자락 아래까지 들어찬 카트만두 분지의 집들을 드론으로 내려다본 모습', '산자락 아래까지 들어찬 카트만두 분지의 집들 · ' + PX)}
<section><p class="lede">카트만두는 히말라야 산맥 남쪽, 네팔의 수도다. 2,000m 넘는 산들이 빙 둘러싼 그릇 같은 분지에 있고, 이 분지는 아주 오래전 호수였다. 사람들은 왜 하필 이 옛 호수 바닥에 모였고, 도시는 어떻게 커졌을까?</p></section>

<section><h2>1. 서울의 1.5배 분지, 300만 명</h2>
<p>카트만두 분지는 카트만두·랄릿푸르·박타푸르 세 군(郡)으로 나뉜다. 세 군을 합친 넓이는 933.73㎢로 서울(605㎢)의 1.5배쯤이고, 2021년 인구조사에서 299만 6,341명이 살았다. 그중 수도 카트만두시(카트만두 메트로폴리탄시)는 49.45㎢로 서울의 12분의 1 크기다.</p>
{img('map-size', '카트만두 분지 3개 군 위에 서울을 같은 축척으로 겹쳐 본 지도', '같은 축척으로 겹쳐 본 카트만두 분지 3개 군(황동색)·카트만두시(점선)·서울(흰색) · ' + MAPCAP)}
<div class="tbl-wrap"><table class="rule"><thead><tr><th>항목</th><th>카트만두</th><th>서울</th></tr></thead><tbody>
<tr><td>면적</td><td>분지 3개 군 933.73㎢ · 카트만두시 49.45㎢</td><td>605㎢</td></tr>
<tr><td>인구</td><td>분지 3개 군 299만 명(2021)</td><td>934만 명</td></tr>
<tr><td>해발 고도</td><td>평균 1,400m</td><td>—</td></tr>
<tr><td>나라</td><td>네팔(히말라야 남쪽)</td><td>—</td></tr>
</tbody></table></div>
<p class="note">출처: 위키백과 Kathmandu·Kathmandu Valley(네팔 2021년 인구조사), 통계청(서울 인구)</p>
</section>

<section><h2>2. 인천에서 카트만두까지</h2>
<p>인천에서 카트만두로는 대한항공 직항이 있다. 2026년 11월 기준 주 2회, 가는 데 7시간 45분쯤 걸린다. 네팔 시간은 UTC+5:45로 한국보다 3시간 15분 늦다. 한국 여권은 카트만두 트리부반 국제공항에서 도착 비자를 받을 수 있다(15일 US$30, 30일 US$50, 90일 US$125).</p>
{img('map-flight', '인천에서 카트만두로 가는 직항 항로 개략도', '인천 → 카트만두 직항(개략) · ' + MAPCAP)}
<p>두 나라는 생각보다 가깝다. 법무부 통계로 2025년 3월 한국에 머무는 네팔 사람은 8만 1,347명이었다.</p>
<p class="note">출처: FlightConnections(2026.11), 네팔 관광청 비자 안내, 위키백과 Time in Nepal, 위키백과 '대한민국 내 외국인 현황'(법무부 체류외국인 통계). 출국 전 항공사 일정과 비자 규정을 다시 확인하자.</p>
</section>

<section><h2>3. 산에 둘러싸인 옛 호수 바닥</h2>
<p>카트만두의 평균 해발 고도는 1,400m다. 북쪽 시바푸리, 남쪽 풀초키, 서쪽 찬드라기리, 동쪽 나가르코트까지 둘레의 산은 모두 2,000m가 넘는다(Copernicus DEM 기준 약 2,100~2,760m). 그 가운데 평평한 바닥에 도시가 들어앉았다.</p>
{img('ge-valley3d', '남쪽에서 비스듬히 본 카트만두 분지와 멀리 히말라야', '남쪽에서 본 카트만두 분지와 북쪽의 히말라야 · ' + GEC2)}
<p>지질학자들은 이 분지가 수만 년 전까지 호수였다고 본다. 물은 약 5만 년 전부터 빠지기 시작해 3만 8천 년 전 무렵 사라진 것으로 추정된다. 전설은 이렇게 말한다. 문수보살(만주슈리)이 칼로 남쪽 산을 갈라 물을 뺐고, 그 자리가 지금의 초바르 협곡이다. 실제로 분지의 강물은 바그마티강을 따라 이 좁은 협곡으로 빠져나간다.</p>
{img('map-terrain', '카트만두 분지의 지형과 옛 호수 바닥, 둘레 산 개략도', '산에 둘러싸인 분지 바닥(황동색)과 바그마티강 · ' + MAPCAP)}
{img('ge-chobhar3d', '바그마티강이 분지를 빠져나가는 초바르 협곡 3D 지도', '초바르 협곡 · ' + GEC)}
<p>호수가 남긴 땅은 평평하고 흙은 기름졌다. 여기에 인도와 티베트를 잇는 교역로가 지나면서 사람과 물건이 모였다. 지금부터 카트만두가 커 온 순서대로 일곱 곳을 따라가 본다.</p>
{img('map-route', '카트만두 일곱 곳 여행 경로 개략도', '이 글에서 가는 일곱 곳 · 브동산 자체 제작 개략도 · © OpenStreetMap contributors')}
</section>

<section><h2>4. 카트만두가 커 온 순서대로 일곱 곳</h2>
<h3>① 호수 위 연꽃 언덕, 스와얌부나트</h3>
<p>첫 번째는 분지 서쪽 언덕 위의 불교 성지 스와얌부나트다. 전설에서는 호수에 핀 연꽃 자리가 바로 이 언덕이다. 1979년 '카트만두 분지' 세계유산의 하나로 올랐고, 언덕에 원숭이가 많아 '몽키 템플'이라고도 부른다.</p>
{img('ge-swayambhu3d', '숲으로 덮인 스와얌부나트 언덕을 비스듬히 내려다본 3D 지도', '스와얌부나트 언덕 · ' + GEC)}
{img('swayambhu_air', '스와얌부나트 탑과 언덕 아래 시가지를 드론으로 내려다본 모습', '스와얌부나트 · ' + PX)}
{img('monkeys', '스와얌부나트의 원숭이와 작은 탑들', '몽키 템플이라는 별명의 원숭이들 · ' + PX)}

<h3>② 왕들의 광장, 카트만두 더르바르 광장</h3>
<p>두 번째는 옛 왕궁 앞 더르바르 광장이다. '카트만두'라는 이름도 이 광장에 있던 나무 정자 카스타만다프(나무로 지은 쉼터라는 뜻)에서 왔다. 분지의 첫 수도는 박타푸르였지만, 15세기 무렵 카트만두와 랄릿푸르(파탄)에도 왕도가 섰다. 1768년 고르카 왕국이 분지를 차지하면서 카트만두는 지금의 네팔로 이어지는 나라의 수도가 됐다.</p>
{img('ge-durbar3d', '카트만두 더르바르 광장과 옛 시가지를 비스듬히 내려다본 3D 지도', '더르바르 광장(가운데)과 빽빽한 옛 시가지 · ' + GEC)}
{img('durbar', '더르바르 광장의 탑 모양 사원들', '더르바르 광장 · ' + PX)}
<p>광장 옆 아산 시장은 티베트로 가던 옛 교역로 위에 있다. 골목마다 벽돌집이 안마당을 둘러싸고 붙어 있는데, 이 분지에 오래 살아온 네와르 사람들의 집이다.</p>
{img('asan', '사람들로 붐비는 아산·인드라 초크 시장 거리', '아산 일대 시장 · ' + PX)}
{img('newar-house', '나무 창틀을 단 오래된 벽돌집', '네와르 사람들의 벽돌집 · ' + PXP)}
{img('kasthamandap', '다시 지은 카스타만다프', '2015년 지진 뒤 다시 지은 카스타만다프(2023년) · ' + C_KM)}

<h3>③ 벽돌의 도시, 박타푸르</h3>
<p>세 번째는 분지 동쪽의 박타푸르다. 15세기까지 분지의 수도였고, 지금도 네와르 사람들의 큰 마을로 장인과 전통 음식, 축제로 이름났다. 광장에는 1702년 지은 5층 지붕 사원 냐타폴라가 있는데, 1934년과 2015년 큰 지진을 모두 견뎠다.</p>
{img('ge-bhaktapur3d', '박타푸르 옛 시가지를 비스듬히 내려다본 3D 지도', '박타푸르 옛 시가지 · ' + GEC)}
{img('nyatapola', '냐타폴라 사원 앞 광장에서 가면 춤을 추는 사람', '냐타폴라 사원 앞 광장 · ' + PX)}
{img('grain-drying', '광장에 곡식을 널어 말리는 풍경', '광장에서 곡식을 말리는 모습 · ' + PXP)}

<h3>④ 라나 가문의 궁전</h3>
<p>1846년부터 1951년까지 네팔은 총리 가문 라나가 다스렸다. 라나 가문은 옛 도시 밖에 유럽풍 궁전을 잇달아 지었다. 1908년 찬드라 숨셰르 라나가 지은 싱하 더르바르에는 안마당 8개와 방 1,700개가 있었고(1973년 화재 전), 뒤에 정부 청사가 됐다.</p>
{img('singha-1915', '1915년의 싱하 더르바르', '1915년의 싱하 더르바르 · ' + C_SD15)}
{img('ge-singha3d', '오늘날 싱하 더르바르 일대를 비스듬히 내려다본 3D 지도', '싱하 더르바르 일대 · ' + GEC)}
<p>1934년에는 규모 8.0 지진이 분지를 덮쳐 카트만두·박타푸르·파탄의 건물이 거의 다 무너졌다. 지진 뒤 주다 숨셰르 총리 때 넓은 새 길이 났는데, 그게 지금의 뉴 로드(주다 사닥)다.</p>
{img('ktm-1920', '1920년 무렵 카트만두와 툰디켈 광장', '1920년 무렵의 카트만두 · ' + C_K20)}
{img('quake-1934', '1934년 지진 뒤 바산타푸르 일대에서 무너진 잔해를 치우는 모습', '1934년 지진 뒤 바산타푸르 · ' + C_Q34)}

<h3>⑤ 문이 열린 도시, 타멜</h3>
<p>1951년 라나 시대가 끝나고 네팔이 바깥 세계에 문을 열자 카트만두와 주변 도시는 빠르게 커졌다. 1960년대 초부터 1970년대 말까지 이른바 '히피 트레일'의 여행자들이 모인 더르바르 광장 남쪽 골목은 지금도 프릭 스트리트(조첸)로 불린다. 그 뒤로 여행자 거리의 중심은 북쪽 타멜이 됐다. 타멜은 40년 넘게 카트만두 관광 산업의 중심이다.</p>
{img('freak-street', '프릭 스트리트의 가게', '프릭 스트리트 · ' + C_FS)}
{img('ge-thamel3d', '타멜 일대를 비스듬히 내려다본 3D 지도', '타멜 일대 · ' + GEC)}
{img('thamel', '여행자로 붐비는 타멜 거리', '타멜 거리 · ' + PX)}

<h3>⑥ 링로드 밖으로 번진 도시</h3>
<p>여섯 번째는 분지 동쪽의 보우더나트다. 1959년 티베트 봉기 뒤 넘어온 난민들이 이 큰 탑 둘레에 자리 잡았고, 지금은 탑 주변에 티베트 불교 사원(곰파)이 50곳 넘게 모여 있다. 탑 높이는 36m다.</p>
{img('ge-boudha3d', '보우더나트 탑과 주변 시가지를 비스듬히 내려다본 3D 지도', '보우더나트 · ' + GEC)}
{img('boudha_air', '보우더나트 탑을 드론으로 내려다본 모습', '보우더나트 · ' + PX)}
<p>1977년에는 도시를 한 바퀴 도는 27km 링로드가 생겼다. 그런데 도시는 이 길 밖으로 계속 번져 나갔다. 카트만두군 인구는 1981년 42만 2,237명에서 2021년 204만 1,587명으로 다섯 배 가까이 늘었다. 논밭이던 자리에 콘크리트 집이 빼곡히 들어섰고, 분지 바닥이 차자 집들은 산자락을 타고 오르고 있다.</p>
{img('ge-city', '링로드와 공항, 분지 바닥을 가득 메운 카트만두 시가지 위성 화면', '분지 바닥을 메운 시가지(오른쪽 길쭉한 땅이 공항) · ' + GEC2)}
{img('ring-road', '카트만두 링로드', '링로드 · ' + C_RR)}
{img('suburb_air', '논밭 사이로 들어선 새 콘크리트 집들을 드론으로 내려다본 모습', '분지 가장자리의 새 동네 · ' + PX)}
{img('ge-edge3d', '분지 남쪽 산자락까지 들어선 집들을 비스듬히 본 3D 지도', '남쪽 산자락으로 오르는 시가지 · ' + GEC)}

<h3>⑦ 무너지고 다시 선 탑, 다라하라</h3>
<p>마지막은 도심 한가운데의 다라하라 탑이다. 1832년 빔센 타파가 처음 지었고, 1934년 지진에 크게 부서졌다가 다시 섰다.</p>
{img('dharahara-old', '2015년 전 카트만두 시가지 가운데 선 옛 다라하라 탑', '옛 다라하라(2015년 전) · ' + C_DH)}
<p>그리고 2015년 4월 25일 낮 11시 56분, 규모 7.8 고르카 지진이 왔다. 탑은 무너졌고 그 안에서 180명이 숨졌다. 네팔 전체에서 9,000명 가까이 숨지고 50만 채 넘는 집이 무너졌다. 카트만두 분지 아래에는 옛 호수 흙이 최대 500m 두께로 쌓여 있는데, 미국지질조사국(USGS)은 이 흙이 2015년 지진의 흔들림을 어떻게 바꿨는지 조사를 이어 왔다.</p>
{img('dharahara-2015', '2015년 4월 25일 무너진 다라하라 탑 잔해 위의 사람들', '2015년 4월 25일 무너진 다라하라 · ' + C_D15)}
{img('quake-bhaktapur', '2015년 지진 뒤 무너진 박타푸르의 집들', '지진 뒤 박타푸르 · ' + C_QB)}
{img('durbar-2015', '2015년 지진으로 부서진 더르바르 광장의 사원', '지진 다음 날 더르바르 광장 · ' + C_DS15)}
<p>탑은 2021년 4월 24일, 지진 6년 만에 다시 문을 열었다. 무너질 때마다 이 도시는 같은 자리에 탑을 다시 세웠다.</p>
{img('dharahara_new', '구름 낀 하늘 아래 새 다라하라 탑이 보이는 카트만두 스카이라인', '새 다라하라 · ' + PX)}
{img('ge-dharahara3d', '새 다라하라와 툰디켈 광장 일대 3D 지도', '다라하라(가운데 흰 탑)와 툰디켈 광장(오른쪽) · ' + GEC)}
</section>

<section><h2>5. 이 그릇이 가득 차면</h2>
<div class="tbl-wrap"><table class="rule"><thead><tr><th>시기</th><th>일어난 일</th><th>사는 곳으로 보면</th></tr></thead><tbody>
<tr><td>수만 년 전</td><td>호수 물이 빠짐</td><td>평평하고 기름진 분지 바닥</td></tr>
<tr><td>15세기 무렵</td><td>박타푸르에 이어 카트만두·파탄에도 왕도</td><td>세 왕도와 벽돌집 마을</td></tr>
<tr><td>1768</td><td>고르카 왕국이 분지 차지</td><td>카트만두가 수도</td></tr>
<tr><td>1846~1951</td><td>라나 가문 통치</td><td>옛 도시 밖 유럽풍 궁전</td></tr>
<tr><td>1934</td><td>규모 8.0 지진</td><td>지진 뒤 뉴 로드</td></tr>
<tr><td>1951~</td><td>개방 · 히피 트레일</td><td>프릭 스트리트 → 타멜</td></tr>
<tr><td>1959~</td><td>티베트 난민</td><td>보우더나트 둘레</td></tr>
<tr><td>1977~</td><td>링로드</td><td>링로드 밖 콘크리트 동네</td></tr>
<tr><td>2015</td><td>규모 7.8 지진</td><td>다라하라 붕괴 → 2021 재개관</td></tr>
</tbody></table></div>
<p>정리하면 카트만두는 산이 두른 옛 호수 바닥에서 시작해 세 왕도와 벽돌집 마을, 라나 궁전, 여행자 거리, 링로드 밖 콘크리트 동네로 커 왔고, 이제 분지 바닥을 거의 다 채운 채 산자락으로 오르고 있다. 산에 갇힌 이 그릇이 가득 차면 카트만두는 어디로 커 갈까?</p>
{img('end', '산을 배경으로 한 카트만두 시가지 전경', '카트만두 전경 · ' + PX)}
<p class="note">이 글은 브동산 유튜브 '도시이야기 6 · 카트만두' 영상과 함께 만들었다. 다음 도시는 미국 라스베이거스다.</p>
</section>

<section><h2>참고한 자료</h2><ul class="src">
{SRC_LIST}
</ul>
<p class="note">사진: Pexels 영상 캡처·사진(Pexels License), 위성·3D 화면 Google Earth(출처 표기), 옛 사진·다라하라·지진 사진은 Wikimedia Commons(사진마다 저작자·라이선스 표기). 지도: 브동산 자체 제작 개략도(© OpenStreetMap contributors · Natural Earth · Copernicus DEM).</p></section>

{RELATED}

</div></div>

'''
ICONS = tmpl[tmpl.find('<!-- brand-icons -->'):tmpl.find('<!-- /brand-icons -->') + len('<!-- /brand-icons -->')] if '<!-- /brand-icons -->' in tmpl else ''
meta = f'''<title>{TITLE} | 브동산</title>
<meta name="description" content="{esc(DESC)}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="article"><meta property="og:title" content="{esc(TITLE)}"><meta property="og:description" content="{esc(DESC)}"><meta property="og:image" content="{IMGURL}cover.jpg"><meta property="og:url" content="{URL}">
'''
site = head + meta + style + '</head>\n' + body + foot
open(REPO + f'posts/{SLUG}.html', 'w', encoding='utf-8').write(site)
print('site', len(site))

# 이전 도시 글들의 '도시이야기의 다른 포스팅' 목록 갱신(최신순 5개)
import re
for s, _, _ in CITY[1:]:
    p = REPO + f'posts/{s}.html'; t = open(p, encoding='utf-8').read()
    t2 = re.sub(r'(<div class="related-list">).*?(</div>\s*<div class="list-more">)', lambda m: m.group(1) + related_list(s) + m.group(2), t, count=1, flags=re.S)
    if t2 != t: open(p, 'w', encoding='utf-8').write(t2); print('related', s)

# ---------------- 네이버용 (해요체, 구성 다르게)
NTAGS = '카트만두,네팔,네팔여행,카트만두여행,히말라야,스와얌부나트,박타푸르,보우더나트,타멜,다라하라,네팔지진,카트만두분지,도시이야기,도시구조,브동산'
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
cover_candidates: cover-n.jpg (대표사진 = 산자락까지 들어찬 카트만두 시가지 드론 사진)
site_url: {URL}
-->
<title>{NTITLE} — 네이버 블로그 복사용</title>
<style>
body{{font-family:'Nanum Myeongjo','NanumMyeongjo','AppleMyungjo',serif;line-height:1.8;font-size:16px;color:#111;max-width:720px;margin:0 auto;padding:24px;}}
h1{{font-size:26px;}} h2{{font-size:20px;font-weight:800;margin-top:42px;border-top:1px solid #E3E3E3;padding-top:30px;}} h3{{font-size:17px;}}
img{{max-width:100%;display:block;}} ul{{padding-left:20px;}} li{{margin:8px 0;}}
</style>
</head>

<body>

<p><strong>네팔의 수도 카트만두는 2,000m 넘는 산들이 빙 둘러싼 옛 호수 바닥에 선 도시예요. 호수 위 연꽃 언덕에서 두 번 무너지고 다시 선 탑까지, 이 도시가 커 온 길을 일곱 곳으로 따라가 봤어요.</strong></p><p {GRAY}>브동산 · {TAG} · {DATEL}</p>
<h1>{NTITLE}</h1>

{img('cover', '산자락까지 들어찬 카트만두 시가지 드론 사진', '산자락까지 들어찬 카트만두 · ' + PX, True)}

{h2('카트만두 한눈에 보기')}
<table {T2}><tbody>
{tr('나라', '네팔(히말라야 남쪽)')}
{tr('분지 넓이', '3개 군 933.73㎢ · 서울의 약 1.5배')}
{tr('카트만두시', '49.45㎢ · 서울의 12분의 1')}
{tr('분지 인구', '약 300만 명(2021년 인구조사)')}
{tr('해발 고도', '평균 1,400m · 둘레 산 2,000m 넘음')}
{tr('세계유산', '카트만두 분지 · 1979년 유네스코')}
{tr('한국에서', '대한항공 직항 약 7시간 45분 · 시차 3시간 15분')}
</tbody></table>
{img('map-size', '카트만두 분지에 서울을 같은 축척으로 겹친 지도', '같은 축척으로 겹쳐 본 카트만두 분지·서울 · ' + MAPCAP, True)}

{h2('카트만두가 이 분지에 선 이유 3가지')}
<p><b>① 호수가 남긴 평평하고 기름진 땅</b><br>이 분지는 수만 년 전까지 호수였어요. 물이 빠진 바닥은 평평하고 흙이 기름졌어요. 전설에선 문수보살이 칼로 남쪽 산을 갈라 물을 뺐다고 하고, 그 자리가 지금의 초바르 협곡이에요.</p>
{img('ge-valley3d', '남쪽에서 본 카트만두 분지와 히말라야', '산에 둘러싸인 분지, 멀리 히말라야 · ' + GEC2, True)}
{img('map-terrain', '분지 바닥과 둘레 산 개략도', '분지 바닥(황동색)과 바그마티강 · ' + MAPCAP, True)}
<p><b>② 인도와 티베트를 잇는 길목</b><br>인도와 티베트를 오가던 교역로가 이 분지를 지났어요. 더르바르 광장 옆 아산 시장이 바로 그 옛 교역로 위에 있어요.</p>
{img('asan', '아산 시장 거리', PX, True)}
<p><b>③ 250년 넘게 나라의 수도</b><br>1768년 고르카 왕국이 분지를 차지한 뒤로 카트만두는 줄곧 네팔의 수도였어요. 사람과 돈이 이곳으로 모였죠.</p>

{h2('꼭 보는 장면 4곳')}
<p><b>스와얌부나트</b> — 전설 속 '호수에 핀 연꽃' 자리라는 언덕 위 불교 성지예요. 원숭이가 많아 몽키 템플이라고도 불러요.</p>
{img('swayambhu_air', '스와얌부나트 드론 사진', PX, True)}
<p><b>카트만두 더르바르 광장</b> — 옛 왕궁 앞 광장이에요. '카트만두'라는 이름도 여기 있던 나무 정자 카스타만다프에서 왔어요.</p>
{img('durbar', '더르바르 광장의 사원들', PX, True)}
<p><b>박타푸르</b> — 15세기까지 분지의 수도였던 벽돌의 도시예요. 1702년 지은 5층 사원 냐타폴라는 1934년과 2015년 지진을 모두 견뎠어요.</p>
{img('nyatapola', '냐타폴라 사원 앞 광장', PX, True)}
<p><b>보우더나트</b> — 1959년 티베트 난민들이 둘레에 자리 잡은 큰 탑이에요. 지금은 사원 50곳 넘게 모여 있어요.</p>
{img('boudha_air', '보우더나트 드론 사진', PX, True)}

{h2('사는 곳은 이렇게 옮겨 갔어요')}
{img('map-route', '카트만두 일곱 곳 경로 개략도', '이 글에서 따라간 일곱 곳 · 브동산 자체 제작 개략도 · © OpenStreetMap contributors', True)}
<table {T2}><tbody>
{tr('15세기 무렵', '박타푸르·카트만두·파탄 세 왕도, 안마당을 둘러싼 벽돌집')}
{tr('1846~1951', '라나 가문이 옛 도시 밖에 유럽풍 궁전(싱하 더르바르, 방 1,700개)')}
{tr('1951년~', '문이 열리고 여행자 거리(프릭 스트리트 → 타멜)')}
{tr('1959년~', '티베트 난민이 보우더나트 둘레에 정착')}
{tr('1977년~', '27km 링로드, 그 밖 논밭으로 콘크리트 집')}
{tr('지금', '분지 바닥을 거의 채우고 산자락으로')}
</tbody></table>
{img('singha-1915', '1915년의 싱하 더르바르', C_SD15, True)}
{img('suburb_air', '논밭 사이 새 콘크리트 집들', PX, True)}
<p>카트만두군 인구는 1981년 42만 명에서 2021년 204만 명으로 다섯 배 가까이 늘었어요.</p>

{h2('지진으로 보는 카트만두')}
<table {T2}><tbody>
{tr('1934년 1월 15일', '규모 8.0 · 카트만두·박타푸르·파탄 건물 거의 다 무너짐 → 지진 뒤 뉴 로드')}
{tr('2015년 4월 25일', '규모 7.8 고르카 지진 · 네팔 전체 9,000명 가까이 사망, 집 50만 채 넘게 무너짐')}
{tr('다라하라 탑', '1832년 건립 → 1934년 크게 부서짐 → 복구 → 2015년 붕괴(180명 사망) → 2021년 4월 24일 재개관')}
{tr('분지 아래', '옛 호수 흙이 최대 500m 두께')}
</tbody></table>
{img('dharahara-2015', '2015년 무너진 다라하라 탑 잔해', C_D15, True)}
{img('dharahara_new', '새 다라하라 탑이 보이는 카트만두', PX, True)}

{h2('한국과의 인연')}
<p>한국에 머무는 네팔 사람은 8만 1,347명이에요(2025년 3월, 법무부 통계). 인천과 카트만두 사이엔 대한항공 직항도 다녀요. 생각보다 가까운 나라예요.</p>

{h2('한국에서 가는 법 체크리스트')}
<table {T2}><tbody>
{tr('비행', '인천 → 카트만두 대한항공 직항 · 주 2회(2026년 11월) · 약 7시간 45분')}
{tr('시차', '한국보다 3시간 15분 늦어요(UTC+5:45)')}
{tr('비자', '공항 도착 비자 · 15일 US$30 · 30일 US$50 · 90일 US$125')}
</tbody></table>
<p>노선과 비자 규정은 자주 바뀌어요. 출국 전에 항공사 일정과 네팔 관광청·이민국 안내를 꼭 다시 확인하세요.</p>

{h2('영상으로 보기')}
<p>구글 어스와 드론으로 일곱 곳을 따라가는 영상이에요.</p>
<p {GRAY}>[영상 넣는 자리] 유튜브 '카트만두는 왜 호수 바닥에 세워졌을까' 본편 주소를 글쓰기 창 '링크' 버튼으로 붙여 영상 카드로 넣고, 이 회색 줄은 지워 주세요.</p>

{h2('마무리')}
<p>카트만두는 산이 두른 옛 호수 바닥에서 시작해 이제 분지를 거의 다 채운 도시예요. 산에 갇힌 이 그릇이 가득 차면, 카트만두는 어디로 커 갈까요?</p>
<p>지도와 연표, 사진 출처를 더 자세히 담은 글은 브동산 홈페이지에 있어요: <a href="{URL}">{URL}</a></p>
{img('end', '카트만두 전경', PX, True)}

<p> </p><p {GRAY}>출처: {'; '.join(t.split(' — ')[0] for t, u in S.SOURCES)}. 사진은 Pexels, Google Earth 화면, Wikimedia Commons(사진마다 저작자·라이선스 표기), 지도는 브동산 자체 제작 개략도(© OpenStreetMap contributors · Natural Earth · Copernicus DEM)예요.</p>
<p {GRAY}>태그: {' '.join('#' + t for t in NTAGS.split(','))}</p>

</body></html>
'''
open(OUTN + f'{SLUG}-naver.html', 'w', encoding='utf-8').write(nv)
print('naver', len(nv))

# 글에 쓰지 않은 이미지는 지운다(저장소 용량). thumb.jpg는 build_thumbs.py가 만든 목록 사진
import re as _re
used = set(_re.findall(r'images/%s/([^"]+)' % SLUG, site)) | set(_re.findall(r'%s([^"]+)' % _re.escape(IMGURL), nv))
for f in os.listdir(IMG):
    if f not in used and f != 'thumb.jpg': os.remove(IMG + f)
print('kept images', len(os.listdir(IMG)))
