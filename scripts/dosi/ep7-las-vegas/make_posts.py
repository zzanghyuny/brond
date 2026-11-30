# -*- coding: utf-8 -*-
"""라스베이거스 편(세계 도시 이야기 No.007) 사이트 글 + 네이버용 HTML + 이미지. 사용: python3 make_posts.py
사이트 글(평서문)은 영상의 6단 구조(Hook → Context → Origin → Discovery → Twist → Insight)를 따르고,
네이버용(해요체)은 한눈에 표 → 라스베이거스를 만든 규칙 6가지 → 꼭 보는 장면 4곳 → 숫자로 보는 물 → 한국과의 인연 → 가는 법 → 영상으로 보기 → 마무리로 구성을 다르게 한다.
구글 어스 캡처는 본문 사진으로만 쓰고(출처 표기) 표지에는 쓰지 않는다. 옛 사진은 기록사진(Public domain)만 쓰고 장마다 출처를 적는다.
"""
import os, sys, json, subprocess, html, importlib.util, re
from PIL import Image
from shapely.geometry import shape
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, '..', 'lib'); sys.path.insert(0, LIB)
import dosi_gfx as gfx
spec = importlib.util.spec_from_file_location('script', os.path.join(HERE, 'script.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
EP = S.EP; GEO = json.load(open(EP['geo'])); REPO = '/home/claude/brond/'
SLUG = 'las-vegas-city-structure'; IMG = REPO + f'posts/images/{SLUG}/'; os.makedirs(IMG, exist_ok=True)
URL = f'https://www.brandongsan.com/posts/{SLUG}.html'; IMGURL = f'https://www.brandongsan.com/posts/images/{SLUG}/'
DATE, DATEL = '2026-12-01', '2026. 12. 1'; TAG = '도시이야기 No.007'
TITLE = '라스베이거스 스트립은 왜 라스베이거스에 없을까 — 사막 위에 규칙으로 세운 도시'
NTITLE = '미국 라스베이거스 도시 총정리 | 스트립은 왜 시 밖에 있을까, 강물 1.8%로 사는 법, 한국에서 가는 법까지'
OUTN = EP['work'] + 'naver/'; os.makedirs(OUTN, exist_ok=True)
PH = '/home/claude/media/photos_lv/'; GE = '/home/claude/media/gearth_lv/'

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
PHOTOS = dict(cover=('18065154', 4), strip_night=('39734198', 6), desert=('30116751', 10), train=('30116754', 6), fremont=('27469154', 12),
              strip_day=('40137230', 8), fairway=('13038239', 20), suburb=('9814054', 8), suburb2=('9650153', 10), sphere=('26892134', 6),
              nasa_urban=('nasaurban', 6.4), nasa_mead=('nasamead', 6.4), end=('7751313', 6))
for k, (c, t) in PHOTOS.items(): photo(c, t, k)
for k in ('g2_valley', 'g4_strip3d', 'g5_fremont3d', 'g6_hoover3d', 'g7_mead3d', 'g8_wash3d', 'g9_edge3d', 'g10_sahara3d', 'g11_boulder3d'):
    save_pair(Image.open(GE + k + '.jpg').convert('RGB'), 'ge-' + k.split('_', 1)[1])
for f, name in (('px/p_28034910.jpg', 'mead-air'), ('px/p_8527365.jpg', 'mead-shore'), ('px/p_30894140.jpg', 'hoover'), ('px/p_18041018.jpg', 'strip-dusk'),
                ('px/p_23961607.jpg', 'valley-air'), ('px/p_36567831.jpg', 'suburb-roofs'),
                ('cm/c01_bank1905.jpg', 'lv-1905'), ('cm/c10_blasting1932.jpg', 'blasting-1932'), ('cm/c07_visitors1933.jpg', 'dam-1933'),
                ('cm/c08_bouldercity1933.jpg', 'boulder-1933'), ('cm/c03_elrancho.jpg', 'el-rancho'), ('cm/c11_wash.jpg', 'wash'), ('cm/c12_wetlands.jpg', 'wetlands')):
    save_pair(Image.open(PH + f).convert('RGB'), name)

# ---------------- 지도 그림(본편 그래픽의 마지막 장면)
def render_last(name, o, W, H, short, ui, out):
    gfx.UI = ui; gfx.FPS = 2; last = None
    for fr in gfx.frames(name, W, H, 9.0, [0.4, 3.0, 5.0], o, GEO, short): last = fr
    Image.frombytes('RGB', (W, H), last).save(out, quality=86, optimize=True)
A = [(sh[1], sh[2]) for s in S.LONG for sh in s['shots'] if sh[0] == 'anim']
byname = {}
for n, o in A: byname.setdefault(n, []).append(o)
terr = dict(byname['map'][0]); terr.pop('shrink', None)
for key, name, o in (('map-size', 'overlay', byname['overlay'][0]), ('map-flight', 'flight', byname['flight'][0]), ('map-terrain', 'map', terr),
                     ('map-strip', 'map', byname['map'][1]), ('map-water', 'map', byname['map'][2])):
    render_last(name, o, 1920, 804, False, 1.0, IMG + key + '.jpg')
    render_last(name, o, 1000, 1400, True, 1.35, IMG + key + '-n.jpg')
gfx.UI = 1.0

def route_map(W, H, out, s):
    """여섯 곳 지도: 골짜기 시가지·미드호 위에 번호."""
    surf, cr = gfx.new_frame(W, H); B = (-115.36, 35.94, -114.68, 36.26)
    pj = gfx.Proj.fit(B, (0, 0, W, H), pad=0.05)
    cr.set_source_rgba(*gfx.rgb(gfx.LAND)); cr.rectangle(0, 0, W, H); cr.fill()
    gfx.stroke_geom(cr, shape(GEO['valley']), pj, gfx.SOFT, 0.5, 1.4 * s, fill_alpha=0.05)
    gfx.stroke_geom(cr, shape(GEO['lv']), pj, gfx.INK, 0.55, 1.4 * s)
    gfx.stroke_geom(cr, shape(GEO['mead']), pj, (0x6E, 0x8F, 0xB0), 0.95, 1.2 * s, fill_alpha=0.7)
    gfx.stroke_geom(cr, shape(GEO['lvwash']), pj, (0x8F, 0xB4, 0xD6), 0.9, 2.4 * s)
    P = GEO['places']; pts = [pj(P[k]['lon'], P[k]['lat']) for k, _ in S.STOPS]
    offs = {0: (-1, -0.8), 1: (1, 0.9), 2: (-1, 0.7), 3: (1, -0.9), 4: (1, -0.9), 5: (-1, 0.9)}
    for i, ((k, nm), (x, y)) in enumerate(zip(S.STOPS, pts)):
        gfx.dot(cr, x, y, 11 * s, gfx.BRASS, 1.0); dx, dy = offs[i]
        gfx.label(cr, f'{i + 1} {nm}', x + dx * 22 * s, y + dy * 30 * s, 30 * s, gfx.INK, 1.0, 'lm' if dx > 0 else 'rm')
    gfx.put_text(cr, '라스베이거스 골짜기 시가지', *pj(-115.20, 36.245), 'se6', 24 * s, gfx.FAINT, 1.0, 'mm')
    gfx.put_text(cr, '미드호', *pj(-114.78, 36.15), 'se6', 24 * s, (0x7E, 0x9A, 0xB8), 1.0, 'mm')
    gfx.put_text(cr, '브동산 자체 제작 개략도 · © OpenStreetMap contributors', 24 * s, H - 24 * s, 'r', 18 * s, gfx.FAINT, 1.0, 'lb')
    Image.frombytes('RGB', (W, H), gfx.to_bytes(surf, W, H)).save(out, quality=88, optimize=True)
route_map(1920, 1000, IMG + 'map-route.jpg', 1.0)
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
NASA = '위성 영상 NASA Scientific Visualization Studio(Landsat) · Public domain'
GEC = '위성·3D 화면 Google Earth(2026 이미지)'; GEC2 = '위성 화면 Google Earth'
MAPCAP = '브동산 자체 제작 개략도 · 지도 © OpenStreetMap contributors · Natural Earth · 지형 Copernicus DEM · 실제 경계·축척과 다를 수 있음'
C_1905 = '사진 1905년 · Public domain · Wikimedia Commons'
C_NARA32 = '사진 1932년 · 미국 국립기록관리청(NARA) · Public domain · Wikimedia Commons'
C_NARA33 = '사진 1933년 · 미국 국립기록관리청(NARA) · Public domain · Wikimedia Commons'
C_ER = '엽서 Frasher Foto(1940년대) · Public domain · Wikimedia Commons'
C_WASH = '사진 Stan Shebs · CC BY-SA 3.0 · Wikimedia Commons'
C_WET = '사진 Ken Lund · CC BY-SA 2.0 · Wikimedia Commons'

# ---------------- 사이트 글
tmpl = open(REPO + 'posts/kathmandu-city-structure.html', encoding='utf-8').read()
head = tmpl[:tmpl.find('<title>')]
style = tmpl[tmpl.find('<style>'):tmpl.find('</head>')]
foot = tmpl[tmpl.find('<footer>'):]
DESC = '라스베이거스 스트립은 라스베이거스시 밖에 있다. 1905년 철도가 고른 샘, 1931년 댐과 도박, 1950년 시 경계 밖에 따로 만든 타운, 콜로라도강 물의 1.8%, 쓴 물을 돌려보내는 물길, 골짜기 땅의 85%를 가진 연방 정부까지 사막 도시를 만든 규칙을 정리했다.'

CITY = [('las-vegas-city-structure', '도시이야기 No.007', TITLE),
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

{img('cover', '해 질 녘 불이 켜지기 시작한 라스베이거스 스트립을 높은 곳에서 내려다본 모습', '해 질 녘 라스베이거스 스트립 · ' + PX)}
<section><p class="lede">2025년 라스베이거스를 찾은 사람은 3,850만 명이다. 이들이 떠올리는 화려한 호텔 거리, '스트립'은 사실 라스베이거스시 안에 있지 않다. 1년 강수량이 106mm뿐인 사막 한가운데에 어떻게 235만 명이 모여 사는 도시가 섰을까? 답은 물보다 '규칙'에 있다.</p>
<p class="note">이 글은 브동산 '세계 도시 이야기 — 도시의 비밀' No.007(CITY-007-LASVEGAS) 영상과 함께 만들었다.</p></section>

<section><h2>1. 라스베이거스는 얼마나 클까</h2>
<p>라스베이거스시의 육지 면적은 141.83제곱마일, 약 367㎢로 서울(605㎢)의 0.6배쯤이다. 2020년 인구조사에서 시 인구는 64만 1,903명이었다. 하지만 시 경계 바깥의 클라크 카운티 땅까지 이어진 라스베이거스 골짜기 전체에는 2024년 기준 235만 2,230명이 산다.</p>
{img('map-size', '라스베이거스 골짜기 시가지와 라스베이거스시, 서울을 같은 축척으로 겹쳐 본 지도', '같은 축척으로 겹쳐 본 골짜기 시가지(황동색)·라스베이거스시(점선)·서울(흰색) · ' + MAPCAP)}
<div class="tbl-wrap"><table class="rule"><thead><tr><th>항목</th><th>라스베이거스</th><th>서울</th></tr></thead><tbody>
<tr><td>면적</td><td>라스베이거스시 약 367㎢</td><td>605㎢</td></tr>
<tr><td>인구</td><td>시 64만 명(2020) · 골짜기 235만 명(2024)</td><td>934만 명</td></tr>
<tr><td>1년 강수량</td><td>106mm(1991~2020 평년)</td><td>1,418mm</td></tr>
<tr><td>방문객</td><td>3,850만 명(2025)</td><td>—</td></tr>
</tbody></table></div>
<p class="note">출처: 미국 인구조사국(2020), City of Las Vegas, 미국 기상청(NWS 라스베이거스), 기상청, LVCVA, 통계청(서울 인구)</p>
</section>

<section><h2>2. 인천에서 라스베이거스까지</h2>
<p>인천에서 라스베이거스로는 대한항공 직항(KE005)이 매일 밤 9시에 뜬다. 비행시간은 12시간 안팎이고, 겨울에는 한국보다 17시간 늦다(서머타임 때는 16시간). 2026년 1월 이곳에서 열린 세계 최대 IT 전시회 CES에는 한국 기업 853곳이 참가해 미국·중국 다음으로 많았다.</p>
{img('map-flight', '인천에서 라스베이거스로 가는 직항 항로 개략도', '인천 → 라스베이거스 직항(개략) · ' + MAPCAP)}
<p class="note">출처: 대한항공 라스베이거스 운항 스케줄(2026), FlightConnections, 세계일보(한국정보통신기술산업협회 집계). 출국 전 항공사 일정과 미국 입국 규정(ESTA 등)을 다시 확인하자.</p>
</section>

<section><h2>3. 모하비 사막 한가운데 골짜기</h2>
<p>라스베이거스는 모하비 사막의 골짜기에 있다. 1년 강수량은 4.18인치(약 106mm)로 서울(1,417.9mm)의 13분의 1이다. 서쪽에는 높이 3,632m 찰스턴산이 솟은 스프링산맥이, 동쪽에는 콜로라도강을 막아 만든 미드호가 있다.</p>
{img('desert', '메마른 네바다 사막을 드론으로 내려다본 모습', '네바다 사막 · ' + PX)}
{img('map-terrain', '라스베이거스 골짜기와 찰스턴산, 미드호, 콜로라도강의 지형 개략도', '골짜기 시가지(황동색)·미드호·콜로라도강 · ' + MAPCAP)}
<p>이 메마른 골짜기에 도시가 선 것은 몇 가지 '규칙' 덕분이다. 도시가 커 온 순서대로 여섯 곳을 따라가 본다.</p>
{img('map-route', '라스베이거스 여섯 곳 여행 경로 개략도', '이 글에서 가는 여섯 곳 · 브동산 자체 제작 개략도 · © OpenStreetMap contributors')}
</section>

<section><h2>4. 기원 — 샘을 고른 철도, 도박을 연 법</h2>
<h3>① 샘과 철도 (1902~1905)</h3>
<p>라스베이거스(Las Vegas)는 스페인어로 '초원'이라는 뜻이다. 사막 한가운데 샘이 솟아 풀밭이 있었다. 1902년 캘리포니아와 유타를 잇는 철도를 놓던 윌리엄 클라크 상원의원은 이 샘 때문에 라스베이거스를 철도의 중간 거점으로 골랐다.</p>
{img('train', '사막을 가로지르는 화물 열차를 드론으로 내려다본 모습', '네바다 사막의 화물 열차 · ' + PX)}
<p>1905년 5월 15일, 철도 회사는 지금의 스튜어트 애비뉴·가르세스 애비뉴·메인 스트리트·5번가(지금의 라스베이거스 대로) 사이 110에이커 땅을 이틀 동안 경매로 팔았다. 라스베이거스시는 이날을 도시의 생일로 기념한다. 프리몬트 스트리트와 메인 스트리트가 만나는 곳을 중심으로 40개 블록이 그어졌고, 그 중심 거리가 지금의 프리몬트 스트리트다.</p>
{img('lv-1905', '1905년 라스베이거스의 첫 은행 앞에 모인 사람들', '1905년 라스베이거스 퍼스트 스테이트 뱅크 앞 · ' + C_1905)}
{img('ge-fremont3d', '프리몬트 스트리트가 있는 다운타운 라스베이거스 3D 지도', '1905년 철도 마을 자리인 다운타운 · ' + GEC)}
{img('fremont', '빛 지붕 아래 사람들로 붐비는 프리몬트 스트리트', '오늘날 프리몬트 스트리트 · ' + PX)}

<h3>② 댐과 도박 (1931)</h3>
<p>1931년 3월, 연방 정부는 콜로라도강을 막는 볼더 댐(지금의 후버 댐) 공사 계약을 4,900만 달러에 맺었다. 그리고 8일 뒤인 3월 19일, 네바다 주지사는 거의 모든 도박을 합법으로 만드는 법에 서명했다.</p>
{img('ge-hoover3d', '후버 댐과 콜로라도강 협곡, 위쪽 미드호를 비스듬히 본 3D 지도', '후버 댐과 미드호 · ' + GEC)}
{img('blasting-1932', '1932년 블랙 캐니언에서 댐 공사를 위해 바위를 발파하는 모습', '1932년 블랙 캐니언 발파 · ' + C_NARA32)}
<p>대공황 속에 일자리를 찾아 수천 명이 몰려왔다. 연방 개척국은 노동자들이 살 마을 볼더시티를 따로 지었는데, 노동자를 연방의 통제 아래 두고 라스베이거스의 술과 도박을 멀리하려는 뜻이었다. 볼더시티는 지금도 시 헌장으로 도박을 금지하는 네바다의 두 곳 가운데 하나다. 도박은 가장 가까운 도시, 라스베이거스의 몫이 됐다.</p>
{img('boulder-1933', '1933년 공사 중인 볼더시티 주택가', '1933년 볼더시티 · ' + C_NARA33)}
{img('ge-boulder3d', '오늘날 볼더시티를 비스듬히 내려다본 3D 지도', '오늘날 볼더시티 · ' + GEC)}
</section>

<section><h2>5. 발견 — 시 경계 밖의 스트립, 강물 1.8%</h2>
<h3>③ 시 경계 밖의 스트립 (1941~1950)</h3>
<p>1941년 4월 3일, 로스앤젤레스로 가는 91번 국도 위에 첫 리조트 카지노 '엘 란초 베이거스'가 문을 열었다. 주인 토머스 헐은 시 세금과 규제를 피하려고 일부러 시 경계 바로 밖을 골랐다. 그 뒤 카지노들이 이 길을 따라 줄지어 들어서며 지금의 스트립이 됐다.</p>
{img('el-rancho', '1940년대 엘 란초 베이거스의 수영장과 풍차 탑', '1940년대 엘 란초 베이거스 · ' + C_ER)}
<p>1950년 라스베이거스시는 세수를 늘리려 이 땅을 시에 합치려 했다. 그러자 카지노 경영자들은 카운티에 청원해 1950년 12월 8일 비법인 타운 '파라다이스'를 만들게 했고, 시는 카운티 동의 없이 이 땅을 합칠 수 없게 됐다. 그래서 4.2마일(약 6.8km)의 스트립은 지금도 라스베이거스시가 아니라 클라크 카운티가 다스린다. 다만 우편 주소는 여전히 'Las Vegas, NV'를 쓴다.</p>
{img('map-strip', '라스베이거스시 경계와 파라다이스 타운, 스트립 위치 개략도', '라스베이거스시(검은 선)와 파라다이스(황동색), 스트립 · ' + MAPCAP)}
{img('ge-sahara3d', '사하라 애비뉴를 경계로 스트립 북쪽 끝을 비스듬히 본 3D 지도', '스트립 북쪽 끝(사하라 애비뉴 일대) · ' + GEC)}
{img('strip_day', '낮의 라스베이거스 스트립을 드론으로 내려다본 모습', '낮의 스트립 · ' + PX)}

<h3>④ 강물 1.8% (1920년대~)</h3>
<p>사막 도시의 물은 어디서 올까. 라스베이거스 골짜기 물의 약 90%는 후버 댐이 만든 미드호, 곧 콜로라도강에서 온다. 그런데 1920년대에 정한 몫으로 네바다가 받는 콜로라도강 물은 연 30만 에이커피트, 강 전체 배분의 1.8%뿐이다. 그 몫을 정할 때 이 사막에는 사람이 거의 살지 않았다.</p>
{img('ge-mead3d', '물이 빠진 자리에 하얀 띠가 드러난 미드호 3D 지도', '미드호 · ' + GEC)}
{img('mead-air', '하늘에서 본 미드호와 메마른 호숫가', '하늘에서 본 미드호 · ' + PXP)}
<p>가뭄이 이어지며 호수는 계속 줄었다. 호숫가의 하얀 띠는 예전에 물이 차 있던 자리다. 남부네바다수자원청(SNWA)은 2015년 9월 호수 바닥 가까이 세 번째 취수구로 물을 끌어오기 시작했고, 2020년에는 바닥 물까지 퍼 올리는 저수위 펌프장을 완공했다(2022년 4월 가동).</p>
{img('nasa_mead', '1985년부터 2025년까지 줄어든 미드호를 보여 주는 위성 영상의 마지막 장면', '미드호(2025년) · ' + NASA)}

<h3>⑤ 다시 돌아오는 물</h3>
<p>라스베이거스가 1.8%로 버티는 비밀은 골짜기 동쪽의 물길, 라스베이거스 워시에 있다. 집 안에서 쓴 물은 고도로 정화해 이 물길로 미드호에 돌려보낸다. 돌려보낸 만큼은 '리턴 플로 크레딧'으로 다시 퍼 올릴 수 있어서, 이 방식이 네바다의 콜로라도강 공급을 70% 가까이 늘린다. 반대로 집 밖, 잔디와 정원에 뿌린 물은 증발해 되찾을 수 없다.</p>
{img('ge-wash3d', '사막 사이를 흐르는 라스베이거스 워시와 습지를 비스듬히 본 3D 지도', '라스베이거스 워시 · ' + GEC)}
{img('map-water', '미드호 취수구에서 골짜기로 갔다가 라스베이거스 워시로 돌아오는 물길 개략도', '물이 돌아오는 길(개략) · ' + MAPCAP)}
{img('wash', '라스베이거스 워시의 물길', '라스베이거스 워시 · ' + C_WASH)}
</section>

<section><h2>6. 반전 — 잔디가 불법이 되는 날, 그리고 정부 땅의 끝</h2>
<h3>잔디가 불법이 되는 날 (2027년 1월 1일)</h3>
<p>그래서 네바다 주의회는 2021년 법(AB356)을 만들었다. 2027년 1월 1일부터 단독주택이 아닌 땅의 '기능 없는 잔디', 곧 도로 화단이나 사무실 앞처럼 보기만 하는 잔디에는 SNWA가 공급하는 콜로라도강 물을 쓸 수 없다. 공원처럼 사람이 쓰는 잔디는 대상이 아니다.</p>
{img('fairway', '주택가 사이의 초록 잔디밭을 드론으로 내려다본 모습', '사막 주택가의 잔디 · ' + PX)}
<p>물 사정은 더 나빠질 수 있다. 연방 내무부가 2026년 8월 21일 내놓은 새 콜로라도강 운영 결정에 대해 네바다는 8월 24일 소송을 냈다. 2027~2028년에는 네바다 몫이 해마다 5만 에이커피트(17%) 줄고, 강 사정이 가장 나쁜 경우에는 21만 3,556에이커피트, 몫의 71%까지 깎일 수 있기 때문이다.</p>
{img('mead-shore', '물이 빠진 미드호 호숫가', '미드호 호숫가 · ' + PXP)}

<h3>⑥ 정부 땅의 끝</h3>
<p>마지막 규칙은 땅이다. 시가지 남서쪽 끝에서는 집들이 칼로 자른 듯 끝나고 바로 사막이 시작된다. 라스베이거스 골짜기 땅의 약 85%는 연방 토지관리국(BLM)이 관리하는 연방 정부 땅이기 때문이다.</p>
{img('ge-edge3d', '시가지가 끝나고 사막이 시작되는 라스베이거스 남서쪽 끝 3D 지도', '시가지 남서쪽 끝 · ' + GEC)}
<p>도시는 정부가 경매로 내놓는 땅만큼만 커질 수 있다. 1998년 남부네바다공유지관리법(SNPLMA)이 팔 수 있는 땅의 경계를 그었고, BLM에 따르면 2025회계연도 초 그 안에 팔 수 있게 남은 땅은 2만 7천 에이커(약 110㎢) 남짓이다. 서울 면적의 5분의 1이 안 된다.</p>
{img('suburb', '사막 언덕 아래까지 들어선 주택가를 드론으로 내려다본 모습', '사막 언덕까지 들어선 주택가 · ' + PX)}
{img('nasa_urban', '1985년부터 2025년까지 사막으로 번진 라스베이거스 시가지 위성 영상의 마지막 장면', '라스베이거스 골짜기(2025년) · ' + NASA)}
</section>

<section><h2>7. 통찰 — 물이 아니라 규칙이 만든 도시</h2>
<div class="tbl-wrap"><table class="rule"><thead><tr><th>때</th><th>규칙</th><th>도시에 남긴 것</th></tr></thead><tbody>
<tr><td>1902·1905</td><td>철도가 샘을 거점으로 고르고 땅을 경매</td><td>다운타운·프리몬트 스트리트</td></tr>
<tr><td>1931</td><td>댐 공사 계약 8일 뒤 도박 합법화</td><td>카지노 도시 · 도박 없는 볼더시티</td></tr>
<tr><td>1941·1950</td><td>시 세금 피해 경계 밖에 카지노 · 타운 파라다이스</td><td>시 밖의 스트립</td></tr>
<tr><td>1920년대</td><td>콜로라도강 몫 1.8%</td><td>미드호 90% 의존 · 세 번째 취수구</td></tr>
<tr><td>1984~</td><td>리턴 플로 크레딧</td><td>라스베이거스 워시로 돌아오는 물</td></tr>
<tr><td>2021→2027</td><td>보기만 하는 잔디에 강물 금지</td><td>잔디 대신 사막 정원</td></tr>
<tr><td>1998~</td><td>연방 땅 처분 경계(SNPLMA)</td><td>칼로 자른 듯한 시가지 끝</td></tr>
</tbody></table></div>
<p>라스베이거스는 사막에 물이 있어서 생긴 도시가 아니다. 철도가 고른 샘, 도박을 연 법, 시 경계 밖에 그은 선, 강물을 나눈 몫, 돌아오는 물, 연방 정부 땅의 경계가 차례로 도시의 자리와 모양과 크기를 정했다. 한국의 신도시도 마찬가지다. 택지를 언제, 얼마나 공급하느냐가 도시의 모양을 정한다. 우리 동네의 모양을 정한 규칙은 무엇이었을까?</p>
{img('end', '해 뜰 무렵 라스베이거스 스카이라인', '라스베이거스 · ' + PX)}
<p class="note">다음 세계 도시 이야기 No.008은 한때 세계에서 가장 빽빽했던 동네, 홍콩 구룡성채다.</p>
</section>

<section><h2>참고한 자료</h2><ul class="src">
{SRC_LIST}
</ul>
<p class="note">사진: Pexels 영상 캡처·사진(Pexels License), NASA SVS 위성 영상(Public domain), 위성·3D 화면 Google Earth(출처 표기), 옛 사진은 기록사진(NARA·Wikimedia Commons, Public domain)과 Wikimedia Commons(사진마다 저작자·라이선스 표기). 지도: 브동산 자체 제작 개략도(© OpenStreetMap contributors · Natural Earth · Copernicus DEM).</p></section>

{RELATED}

</div></div>

'''
meta = f'''<title>{TITLE} | 브동산</title>
<meta name="description" content="{esc(DESC)}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="article"><meta property="og:title" content="{esc(TITLE)}"><meta property="og:description" content="{esc(DESC)}"><meta property="og:image" content="{IMGURL}cover.jpg"><meta property="og:url" content="{URL}">
'''
# 템플릿 head에 남은 카트만두 글 전용 icon/og 묶음은 apply_brand_icons.py가 다시 넣는다
head = re.sub(r'<!-- brand-icons -->.*?<!-- /brand-icons -->\s*', '', head, flags=re.S)
site = head + meta + style + '</head>\n' + body + foot
open(REPO + f'posts/{SLUG}.html', 'w', encoding='utf-8').write(site)
print('site', len(site))

for s, _, _ in CITY[1:]:
    p = REPO + f'posts/{s}.html'; t = open(p, encoding='utf-8').read()
    t2 = re.sub(r'(<div class="related-list">).*?(</div>\s*<div class="list-more">)', lambda m: m.group(1) + related_list(s) + m.group(2), t, count=1, flags=re.S)
    if t2 != t: open(p, 'w', encoding='utf-8').write(t2); print('related', s)

# ---------------- 네이버용 (해요체, 구성 다르게)
NTAGS = '라스베이거스,미국,미국여행,라스베이거스여행,라스베이거스스트립,후버댐,미드호,볼더시티,콜로라도강,CES,세계도시이야기,도시의비밀,도시이야기,도시구조,브동산'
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
cover_candidates: cover-n.jpg (대표사진 = 해 질 녘 라스베이거스 스트립 실사)
site_url: {URL}
series: 세계 도시 이야기 — 도시의 비밀 No.007 (CITY-007-LASVEGAS)
-->
<title>{NTITLE} — 네이버 블로그 복사용</title>
<style>
body{{font-family:'Nanum Myeongjo','NanumMyeongjo','AppleMyungjo',serif;line-height:1.8;font-size:16px;color:#111;max-width:720px;margin:0 auto;padding:24px;}}
h1{{font-size:26px;}} h2{{font-size:20px;font-weight:800;margin-top:42px;border-top:1px solid #E3E3E3;padding-top:30px;}} h3{{font-size:17px;}}
img{{max-width:100%;display:block;}} ul{{padding-left:20px;}} li{{margin:8px 0;}}
</style>
</head>

<body>

<p><strong>라스베이거스 스트립은 사실 라스베이거스시 밖에 있어요. 비가 1년에 106mm 오는 사막에 235만 명이 사는 도시가 선 이유를 여섯 가지 '규칙'으로 정리했어요.</strong></p><p {GRAY}>브동산 · 세계 도시 이야기 No.007 · {DATEL}</p>
<h1>{NTITLE}</h1>

{img('cover', '해 질 녘 라스베이거스 스트립', '해 질 녘 라스베이거스 스트립 · ' + PX, True)}

{h2('라스베이거스 한눈에 보기')}
<table {T2}><tbody>
{tr('나라', '미국 네바다주(모하비 사막)')}
{tr('라스베이거스시', '약 367㎢ · 서울의 약 0.6배 · 64만 명(2020)')}
{tr('골짜기 전체', '235만 명(2024)')}
{tr('1년 강수량', '106mm · 서울의 13분의 1')}
{tr('방문객', '3,850만 명(2025)')}
{tr('한국에서', '대한항공 직항 매일 · 12시간 안팎 · 시차 17시간(겨울)')}
</tbody></table>
{img('map-size', '라스베이거스와 서울을 같은 축척으로 겹친 지도', '같은 축척으로 겹쳐 본 라스베이거스·서울 · ' + MAPCAP, True)}

{h2('라스베이거스를 만든 규칙 6가지')}
<p><b>① 철도가 고른 샘(1902·1905)</b><br>라스베이거스는 스페인어로 '초원'이에요. 사막 한가운데 샘이 있어서 철도가 이곳을 중간 거점으로 골랐고, 1905년 5월 15일 철도 회사가 땅을 경매로 판 날이 도시의 생일이 됐어요.</p>
{img('lv-1905', '1905년 라스베이거스', C_1905, True)}
<p><b>② 댐 계약 8일 뒤 도박 합법화(1931)</b><br>1931년 3월 후버 댐 공사 계약이 맺어지고 8일 뒤 네바다가 도박을 합법으로 만들었어요. 정부가 노동자 마을로 지은 볼더시티는 지금도 도박이 금지예요.</p>
{img('blasting-1932', '1932년 댐 공사 발파', C_NARA32, True)}
<p><b>③ 시 경계 밖의 스트립(1941·1950)</b><br>첫 리조트 카지노는 시 세금을 피해 일부러 시 경계 밖에 섰어요. 1950년 시가 합치려 하자 카지노들은 '파라다이스'라는 타운을 따로 만들어 막았죠. 그래서 스트립은 지금도 카운티가 다스려요.</p>
{img('map-strip', '라스베이거스시와 파라다이스, 스트립 개략도', MAPCAP, True)}
<p><b>④ 강물 1.8%</b><br>골짜기 물의 90%가 미드호(콜로라도강)에서 오는데, 네바다 몫은 강 전체 배분의 1.8%뿐이에요.</p>
<p><b>⑤ 다시 돌아오는 물</b><br>집 안에서 쓴 물을 정화해 라스베이거스 워시로 호수에 돌려보내고, 그만큼 다시 퍼 올려요. 이 방식으로 공급이 70% 가까이 늘어요.</p>
{img('map-water', '물이 돌아오는 길 개략도', MAPCAP, True)}
<p><b>⑥ 정부 땅의 경계</b><br>골짜기 땅의 약 85%가 연방 정부 땅이에요. 도시는 정부가 경매로 내놓는 땅만큼만 커질 수 있어요.</p>
{img('ge-edge3d', '시가지가 끝나고 사막이 시작되는 곳', GEC, True)}

{h2('꼭 보는 장면 4곳')}
<p><b>프리몬트 스트리트</b> — 1905년 철도 마을의 중심 거리예요. 지금은 빛 지붕 아래 거리 공연이 이어져요.</p>
{img('fremont', '프리몬트 스트리트', PX, True)}
<p><b>후버 댐</b> — 1931년 공사를 시작한 댐이에요. 라스베이거스의 물과 도박이 모두 여기서 시작됐어요.</p>
{img('hoover', '후버 댐과 취수탑', PXP, True)}
<p><b>미드호의 하얀 띠</b> — 호숫가의 하얀 띠는 예전에 물이 차 있던 자리예요.</p>
{img('mead-air', '하늘에서 본 미드호', PXP, True)}
<p><b>스트립</b> — 4.2마일(약 6.8km) 호텔 거리예요. 주소는 'Las Vegas'를 쓰지만 시가 아니라 카운티 땅이에요.</p>
{img('strip-dusk', '해 질 녘 스트립의 호텔들', PXP, True)}

{h2('숫자로 보는 라스베이거스의 물')}
<table {T2}><tbody>
{tr('미드호 의존', '골짜기 물의 약 90%')}
{tr('네바다 몫', '연 30만 에이커피트 · 강 배분의 1.8%')}
{tr('세 번째 취수구', '2015년 9월부터 · 저수위 펌프장 2020년 완공')}
{tr('돌려보내는 물', '공급을 70% 가까이 늘림')}
{tr('잔디 금지', '2027년 1월 1일부터 보기만 하는 잔디에 강물 금지')}
{tr('2026년 소송', '최악의 경우 몫의 71%(21만 3,556에이커피트) 감축 가능')}
</tbody></table>
{img('nasa_mead', '줄어든 미드호 위성 영상', NASA, True)}

{h2('한국과의 인연')}
<p>2026년 1월 이곳에서 열린 CES에 한국 기업 853곳이 참가했어요. 미국·중국 다음으로 많아요. 인천과 라스베이거스 사이엔 대한항공 직항이 매일 다녀요.</p>
{img('sphere', '밤에 빛나는 스피어', PX, True)}

{h2('한국에서 가는 법 체크리스트')}
<table {T2}><tbody>
{tr('비행', '인천 → 라스베이거스 대한항공 직항 KE005 · 매일 21:00 출발 · 12시간 안팎')}
{tr('시차', '한국보다 17시간 늦어요(서머타임 때 16시간)')}
{tr('입국', '미국 전자여행허가(ESTA) 등 입국 규정 확인')}
</tbody></table>
<p>노선과 입국 규정은 자주 바뀌어요. 출국 전에 항공사 일정과 미국 대사관 안내를 꼭 다시 확인하세요.</p>

{h2('영상으로 보기')}
<p>구글 어스와 드론, 기록사진으로 여섯 곳을 따라가는 영상이에요.</p>
<p {GRAY}>[영상 넣는 자리] 유튜브 '라스베이거스 스트립은 왜 라스베이거스에 없을까' 본편 주소를 글쓰기 창 '링크' 버튼으로 붙여 영상 카드로 넣고, 이 회색 줄은 지워 주세요.</p>

{h2('마무리')}
<p>라스베이거스는 물이 아니라 규칙이 만든 도시예요. 한국의 신도시도 택지를 언제, 얼마나 공급하느냐가 모양을 정하죠. 우리 동네의 모양을 정한 규칙은 무엇이었을까요?</p>
<p>지도와 연표, 사진 출처를 더 자세히 담은 글은 브동산 홈페이지에 있어요: <a href="{URL}">{URL}</a></p>
{img('end', '라스베이거스 스카이라인', PX, True)}

<p> </p><p {GRAY}>출처: {'; '.join(t.split(' — ')[0] for t, u in S.SOURCES)}. 사진은 Pexels, NASA SVS 위성 영상, Google Earth 화면, 기록사진(NARA·Wikimedia Commons), 지도는 브동산 자체 제작 개략도(© OpenStreetMap contributors · Natural Earth · Copernicus DEM)예요.</p>
<p {GRAY}>태그: {' '.join('#' + t for t in NTAGS.split(','))}</p>

</body></html>
'''
open(OUTN + f'{SLUG}-naver.html', 'w', encoding='utf-8').write(nv)
print('naver', len(nv))

used = set(re.findall(r'images/%s/([^"]+)' % SLUG, site)) | set(re.findall(r'%s([^"]+)' % re.escape(IMGURL), nv))
for f in os.listdir(IMG):
    if f not in used and f != 'thumb.jpg': os.remove(IMG + f)
print('kept images', len(os.listdir(IMG)))
