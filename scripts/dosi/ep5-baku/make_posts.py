# -*- coding: utf-8 -*-
"""바쿠 편 사이트 글 + 네이버용 HTML + 이미지. 사용: python3 make_posts.py
사이트 글(평서문)은 영상 흐름(면적 → 가는 길 → 지형 → 일곱 곳 여행 → 석유가 끝나면)을 따르고,
네이버용(해요체)은 한눈에 표 → 바다보다 낮은 이유 → 여행 지도 7곳 → 석유 연표 → 사는 집 변천 → 가는 법 → 영상으로 보기 → 마무리로 구성을 다르게 한다.
구글 어스 캡처는 본문 사진으로만 쓰고(출처 표기) 표지에는 쓰지 않는다. Wikimedia Commons 사진은 장마다 저작자·라이선스를 적는다.
"""
import os, sys, json, subprocess, html, math, importlib.util
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, '..', 'lib'); sys.path.insert(0, LIB)
import dosi_gfx as gfx
spec = importlib.util.spec_from_file_location('script', os.path.join(HERE, 'script.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
EP = S.EP; GEO = json.load(open(EP['geo'])); REPO = '/home/claude/brond/'
SLUG = 'baku-city-structure'; IMG = REPO + f'posts/images/{SLUG}/'; os.makedirs(IMG, exist_ok=True)
URL = f'https://www.brandongsan.com/posts/{SLUG}.html'; IMGURL = f'https://www.brandongsan.com/posts/images/{SLUG}/'
DATE, DATEL = '2026-11-29', '2026. 11. 29'; TAG = '도시이야기 No.005'
TITLE = '바쿠는 왜 바다보다 낮은 곳에 세워졌을까 — 석유가 만든 도시 150년'
NTITLE = '아제르바이잔 바쿠 도시 총정리 | 바다보다 28m 낮은 수도, 석유가 만든 일곱 동네, 한국에서 가는 법까지'
OUTN = EP['work'] + 'naver/'; os.makedirs(OUTN, exist_ok=True)
PH = '/home/claude/media/photos_bk/'; GE = '/home/claude/media/gearth_bk/'

def save_pair(im, name):
    im.resize((1600, int(1600 * im.height / im.width)), Image.LANCZOS).save(IMG + name + '.jpg', quality=82, optimize=True)
    n = im.resize((1000, int(1000 * im.height / im.width)), Image.LANCZOS); q = 82
    while True:
        n.save(IMG + name + '-n.jpg', quality=q, optimize=True)
        if os.path.getsize(IMG + name + '-n.jpg') <= 400_000 or q <= 60: break
        q -= 6
def photo(clip, t, name):
    raw = EP['work'] + f'post_{clip}_{t}.png'
    if not os.path.exists(raw): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', EP['px'] + f'px_{clip}.mp4', '-frames:v', '1', raw], check=True)
    save_pair(Image.open(raw).convert('RGB'), name)
PHOTOS = dict(cover=('31446564', 20), maiden_air=('33497150', 4), maiden=('19558137', 3), gate=('19558263', 3), boom_street=('32727185', 4),
              center=('34041652', 8), boulevard=('32160535', 5), port=('19402356', 5), soviet=('34075856', 10), flame=('32449358', 12),
              flame_night=('33902496', 6), hac=('31695535', 4), bay_view=('31432572', 10), night_end=('33899038', 20))
for k, (c, t) in PHOTOS.items(): photo(c, t, k)
for k in ('g1_caspian', 'g3_bay3d', 'g4_icheri3d', 'g5_whitecity3d', 'g6_mikro3d'):
    save_pair(Image.open(GE + k + '.jpg').convert('RGB'), 'ge-' + k.split('_', 1)[1])
for f, name in (('c15.jpg', 'old-derricks'), ('c06.jpg', 'old-oilcart'), ('c03w.jpg', 'old-workers'), ('c18.jpg', 'white-city'), ('c19.jpg', 'white-city2'),
                ('c13.jpg', 'oilrocks'), ('c11.jpg', 'oilrocks-bridge'), ('px/p_32929283.jpg', 'icheri-balcony'), ('px/p_32905212.jpg', 'icheri-people'),
                ('px/p_32929156.jpg', 'icheri-carpet'), ('px/p_18313668.jpg', 'boom-houses'), ('px/p_19998460.jpg', 'boom-street2')):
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
    """일곱 곳 여행 지도: 시내 여섯 곳 번호 + 바다 위 마을은 동쪽 화살표."""
    surf, cr = gfx.new_frame(W, H); B = (49.79, 40.335, 49.925, 40.425)
    pj = gfx.Proj.fit(B, (0, 0, W, H), pad=0.03)
    cr.set_source_rgba(*gfx.rgb((0x17, 0x1D, 0x25))); cr.rectangle(0, 0, W, H); cr.fill()
    from shapely.geometry import shape as _sh
    cr.set_source_rgba(*gfx.rgb((0x2A, 0x2A, 0x2C))); gfx.path_geom(cr, _sh(GEO['land_city']), pj); cr.fill()
    P = GEO['places']
    pts = [pj(P[k]['lon'], P[k]['lat']) for k, _ in S.STOPS[:6]]
    gfx.polyline(cr, pts, gfx.BRASS, 0.7, 2.2 * s, [7 * s, 6 * s])
    labs = {0: ('1 성벽 도시', (-1, 0.2)), 1: ('2 석유 붐 시가지', (1, -0.6)), 2: ('3 블랙 시티 → 5 화이트 시티', (1, -0.9) if W > 1500 else (-1, -1.4)), 3: ('4 소련 아파트 단지', (1, -0.4)), 5: ('6 플레임 타워', (-1, 0.9))}
    for i, (x, y) in enumerate(pts):
        if i == 4: continue
        gfx.dot(cr, x, y, 11 * s, gfx.BRASS, 1.0)
        t, (dx, dy) = labs[i]; gfx.label(cr, t, x + dx * 22 * s, y + dy * 30 * s, 30 * s, gfx.INK, 1.0, 'lm' if dx > 0 else 'rm')
    gfx.label(cr, '7 바다 위 마을(네프트 다슐라르) → 동쪽 카스피해', W - 30 * s, H - 70 * s, 26 * s, gfx.SOFT, 1.0, 'rm')
    gfx.put_text(cr, '바쿠 만', *pj(49.875, 40.352), 'se6', 30 * s, (0x7E, 0x8A, 0x98), 1.0, 'mm')
    gfx.put_text(cr, '브동산 자체 제작 개략도 · © OpenStreetMap contributors · Natural Earth', 24 * s, H - 24 * s, 'r', 18 * s, gfx.FAINT, 1.0, 'lb')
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
GEC = '위성·3D 화면 Google Earth(2025 이미지)'
MAPCAP = '브동산 자체 제작 개략도 · 지도 © OpenStreetMap contributors · Natural Earth · 실제 경계·축척과 다를 수 있음'
C_ERM = '사진 D. Ermakov(1900년 무렵) · Public domain · Wikimedia Commons'
C_CART = '사진 Tekniska museet · CC0 · Wikimedia Commons'
C_WORK = '사진 Tekniska museet · CC BY 2.0 · Wikimedia Commons'
C_WC1 = '사진 Gouvernement Azerbaïdjan · CC BY-SA 3.0 · Wikimedia Commons'
C_WC2 = '사진 아제르바이잔 대통령실 언론팀 · CC BY 4.0 · Wikimedia Commons'
C_OR1 = '사진 Bruno Girin · CC BY-SA 2.0 · Wikimedia Commons'
C_OR2 = '사진 Interfase · Public domain · Wikimedia Commons'

# ---------------- 사이트 글
tmpl = open(REPO + 'posts/brasilia-city-structure.html', encoding='utf-8').read()
head = tmpl[:tmpl.find('<title>')]
style = tmpl[tmpl.find('<style>'):tmpl.find('</head>')]
foot = tmpl[tmpl.find('<footer>'):]
DESC = '아제르바이잔의 수도 바쿠는 바다보다 28m 낮은, 세계에서 가장 낮은 수도다. 성벽 도시에서 석유 붐 시가지, 블랙 시티, 소련 아파트 단지, 화이트 시티, 플레임 타워, 바다 위 석유 마을까지 석유를 따라 커 온 순서대로 정리했다.'
RELATED = '''<section id="related">
  <h2>도시이야기의 다른 포스팅</h2>
  <div class="related-list"><a class="related-item" href="brasilia-city-structure.html"><span class="r-tag">도시이야기 No.004</span><span class="r-title">브라질리아는 왜 비행기 모양일까 — 41개월 만에 세운 수도</span></a><a class="related-item" href="mexico-city-city-structure.html"><span class="r-tag">도시이야기 No.003</span><span class="r-title">멕시코시티는 왜 가라앉을까 — 호수를 메워 세운 도시 700년</span></a><a class="related-item" href="chongqing-city-structure.html"><span class="r-tag">도시이야기 No.002</span><span class="r-title">충칭은 왜 8D 도시가 됐을까 — 두 강과 산이 만든 입체 도시</span></a><a class="related-item" href="hcmc-city-structure.html"><span class="r-tag">도시이야기 No.001</span><span class="r-title">호치민은 왜 이런 모양이 됐을까 — 강을 따라 자란 도시 300년</span></a></div>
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

{img('cover', '언덕 위에서 내려다본 바쿠 만과 시가지', '바쿠 만과 시가지 · ' + PX)}
<section><p class="lede">바쿠는 카스피해 서쪽 끝, 아제르바이잔의 수도다. 해발 −28m, 바다보다 낮은 땅에 있는 세계에서 가장 낮은 수도이기도 하다. 그리고 이 도시는 바다 한가운데에도 마을을 지었다. 왜 이런 곳에 도시가 생겼고, 어떻게 커졌을까?</p></section>

<section><h2>1. 서울의 3.5배, 234만 명이 사는 도시</h2>
<p>바쿠시의 면적은 2,140㎢로 서울(605㎢)의 3.5배쯤이다. 압셰론 반도의 상당 부분과 그 남쪽 바닷가가 바쿠시에 들고, 12개 구로 나뉜다. 2024년 인구는 234만 4,900명이다.</p>
{img('map-size', '바쿠시 경계 위에 서울을 같은 축척으로 겹쳐 본 지도', '같은 축척으로 겹쳐 본 바쿠시(황동색)와 서울(흰색) · ' + MAPCAP)}
<div class="tbl-wrap"><table class="rule"><thead><tr><th>항목</th><th>바쿠</th><th>서울</th></tr></thead><tbody>
<tr><td>면적</td><td>2,140㎢</td><td>605㎢</td></tr>
<tr><td>인구</td><td>234만 명(2024)</td><td>934만 명</td></tr>
<tr><td>해발 고도</td><td>−28m(세계에서 가장 낮은 수도)</td><td>—</td></tr>
<tr><td>나라</td><td>아제르바이잔(카스피해 서쪽, 캅카스)</td><td>—</td></tr>
</tbody></table></div>
<p class="note">출처: 위키백과 Baku(아제르바이잔 국가통계위원회 자료), CIA World Factbook, 통계청(서울 인구)</p>
</section>

<section><h2>2. 서울에서 바쿠까지</h2>
<p>인천에서 바쿠로 가는 직항은 없다. 두바이 같은 중동 공항에서 한 번 갈아타면 빠르면 15시간 안팎이 걸린다. 시차는 5시간(바쿠가 늦다)이다. 아제르바이잔 외교부 안내로는 2026년 7월 1일부터 2027년 7월 1일까지 한국 여권은 비자 없이 들어갈 수 있다(1년에 3번, 한 번에 30일까지).</p>
{img('map-flight', '인천에서 두바이를 거쳐 바쿠로 가는 항로 개략도', '인천 → 바쿠 항로(개략) · ' + MAPCAP)}
<p class="note">출처: 호텔스컴바인 노선 조회(2026), 아제르바이잔 외교부 무비자 국가 안내. 출국 전 항공사 일정과 외교부 공지를 다시 확인하자.</p>
</section>

<section><h2>3. 바다보다 낮은 땅</h2>
<p>바쿠가 기대 선 카스피해는 바다와 이어지지 않은 세계에서 가장 큰 호수다. 수면부터 해수면보다 28m쯤 낮다. 그 호숫가에 자리 잡은 바쿠도 자연히 바다보다 낮은 땅이 됐다.</p>
{img('ge-caspian', '우주에서 내려다본 카스피해와 캅카스산맥', '카스피해와 압셰론 반도(가운데 왼쪽으로 튀어나온 땅) · ' + GEC)}
<p>도시는 압셰론 반도 남쪽, 바쿠 만을 둘러싼 언덕 비탈을 따라 올라간다. 그리고 이 땅 밑에는 석유가 있었다. 바쿠가 커 온 과정은 석유를 따라간 길이다. 지금부터 그 순서대로 일곱 곳을 따라가 본다.</p>
{img('map-terrain', '압셰론 반도와 카스피해, 바다 위 석유 마을 위치 개략도', '압셰론 반도와 바쿠 · ' + MAPCAP)}
{img('ge-bay3d', '바다 쪽에서 비스듬히 내려다본 바쿠 만과 시가지 3D 지도', '바쿠 만과 언덕 비탈의 시가지 · ' + GEC)}
{img('map-route', '바쿠 일곱 곳 여행 경로 개략도', '이 글에서 가는 일곱 곳 · ' + MAPCAP)}
</section>

<section><h2>4. 바쿠가 커 온 순서대로 일곱 곳</h2>
<h3>① 성벽 안 옛 도시, 이체리셰헤르</h3>
<p>첫 번째는 성벽 안의 옛 도시 이체리셰헤르다. 12세기에 쌓은 성벽이 서쪽과 북쪽에 지금도 남아 있고, 성 안 넓이는 21.5ha다. 1191년 시르반샤 왕조가 지진으로 무너진 샤마히에서 이곳으로 궁정을 옮겼다. 성 안 가장 높은 곳에는 15세기 시르반샤 궁전이 있다.</p>
{img('ge-icheri3d', '성벽으로 둘러싸인 옛 도시를 비스듬히 내려다본 3D 지도', '둥근 성벽 안의 이체리셰헤르 · ' + GEC)}
<p>도시의 상징은 처녀의 탑이다. 높이 29.5m, 지름 16.5m, 아래쪽 벽 두께가 5m다. 2000년 유네스코는 성벽 도시와 시르반샤 궁전, 처녀의 탑을 세계유산으로 올렸다.</p>
{img('maiden_air', '처녀의 탑과 옛 도시를 드론으로 내려다본 모습', '처녀의 탑 · ' + PX)}
{img('gate', '옛 도시 성문과 성벽', '성문과 성벽 · ' + PX)}
<p>좁은 돌길 골목에는 나무로 짠 돌출 발코니가 달린 집들이 붙어 있고, 골목 위로 카펫을 내건 가게가 이어진다. 세계유산이 된 지금도 사람들이 사는 동네다.</p>
{img('icheri-balcony', '나무 돌출 발코니가 달린 옛 도시의 집', '나무 발코니 집 · ' + PXP)}
{img('icheri-carpet', '골목 위로 카펫을 내건 옛 도시 거리', '카펫 가게 거리 · ' + PXP)}

<h3>② 석유가 만든 새 시가지</h3>
<p>19세기 말 바쿠 땅에서 석유가 쏟아졌다. 아제르바이잔 에너지부 자료로 1901년 바쿠 일대는 1,100만 톤을 캐 세계 생산의 50%가 넘었다. 노벨상을 만든 알프레드 노벨의 형 로베르트와 루드비그도 1876년 바쿠에서 석유 사업을 시작했고, 석유를 나르려고 세계 첫 유조선 조로아스터호를 들여왔다.</p>
{img('old-derricks', '1900년 무렵 바쿠의 나무 유정탑들', '1900년 무렵 바쿠의 유정탑 · ' + C_ERM)}
<p>돈이 몰리자 성벽 밖으로 유럽풍 건물과 큰길이 생겼다. 1863년 1만 4,500명이던 인구는 1913년 21만 명을 넘었다. 석유 부자들은 바닷가를 따라 저택을 지었고, 1909년 그 앞 바닷가에 공원 대로를 깔았다. 지금의 바쿠 불바르다.</p>
{img('boom_street', '석유 붐 때 지은 건물이 늘어선 시내 거리', '시내 중심 거리 · ' + PX)}
{img('boom-houses', '석조 건물이 마주 선 시내 골목', '석유 붐 시가지의 석조 건물 · ' + PXP)}
{img('boulevard', '바닷가 공원 대로를 걷는 사람들', '바쿠 불바르 · ' + PX)}
<p>위키백과는 지금의 바쿠를 세 겹으로 설명한다. 성벽 안 옛 도시, 석유 붐 때 생긴 시가지, 그리고 소련이 지은 도시다.</p>

<h3>③ 검은 도시, 블랙 시티</h3>
<p>정유 공장은 시내 동쪽 바닷가에 모였다. 1880년 이 일대에서 공장 118곳이 돌아갔고, 연기에 그을린 이곳을 사람들은 블랙 시티(검은 도시)라고 불렀다. 부자들은 석유 채굴과 정제가 금지된 시내 중심에 집을 지었고, 노벨 형제는 블랙 시티 옆에 직원 마을(빌라 페트롤레아)과 큰 공원을 만들었다.</p>
{img('old-oilcart', '석유통을 실은 마차', '노벨 형제 회사 시절 바쿠의 석유 마차 · ' + C_CART)}
{img('old-workers', '노벨 형제 회사 시절 바쿠의 사람들', '노벨 형제 회사 시절의 바쿠 사람들 · ' + C_WORK)}
<p>2차 세계대전 때 바쿠는 소련 석유의 70~75%를 댔다(아제르바이잔 측 추산). 그래서 1942년 히틀러의 에델바이스 작전은 바쿠 유전을 목표로 삼았지만, 독일군은 끝내 바쿠에 닿지 못했다.</p>
{img('port', '바쿠 항구와 바닷가 일대', '오늘날 바쿠 항구 일대 · ' + PX)}

<h3>④ 소련이 지은 아파트 단지, 미크로라이온</h3>
<p>전쟁 뒤 사람이 몰리자 소련은 시 북서쪽에 아파트 단지, 미크로라이온을 지었다. 첫 단지가 1957~58년에 생겨 아홉 개로 늘었고, 한 단지에 5,000~1만 2,000명이 살며 학교·병원·가게·녹지를 단지 안에 두도록 계획했다. 바쿠 인구는 1959년 98만 7,200명에서 1979년 154만 9,800명으로 늘었다.</p>
{img('ge-mikro3d', '줄지어 선 소련식 아파트와 그 옆의 낮은 주택가 3D 지도', '미크로라이온(왼쪽)과 붉은 지붕의 낮은 주택가(오른쪽) · ' + GEC)}
{img('soviet', '시내 대로변의 소련 시절 아파트', '소련 시절 아파트 · ' + PX)}

<h3>⑤ 검은 도시가 하얀 도시로, 화이트 시티</h3>
<p>공장이 떠난 블랙 시티 자리 221ha에 2011년부터 화이트 시티를 짓고 있다. 주거·상가·공원이 섞인 열 개 구역으로 나눠 짓고, 2015년에는 바닷가 공원 대로가 이곳까지 이어졌다. 파리 거리를 닮은 하얀 아파트가 줄지어 섰다.</p>
{img('ge-whitecity3d', '옛 블랙 시티 자리의 화이트 시티를 비스듬히 내려다본 3D 지도', '화이트 시티(가운데)와 아직 남은 기름 탱크(오른쪽 아래) · ' + GEC)}
{img('white-city', '파리풍 하얀 아파트가 늘어선 화이트 시티 거리', '화이트 시티 · ' + C_WC1)}

<h3>⑥ 불꽃 모양 탑, 플레임 타워</h3>
<p>언덕 위에는 2012년 불꽃 모양 탑 세 개가 섰다. 가장 높은 탑은 182m이고, 세 탑에 아파트·호텔·사무실이 나뉘어 들어 있다. 밤에는 탑 전체가 불꽃처럼 빛나는데, '불의 나라'라는 아제르바이잔의 별명을 건물로 세운 셈이다.</p>
{img('flame', '언덕 위 플레임 타워와 바쿠 시가지를 드론으로 내려다본 모습', '플레임 타워 · ' + PX)}
{img('flame_night', '밤에 불꽃처럼 빛나는 플레임 타워', '밤의 플레임 타워 · ' + PX)}
<p>같은 해 물결 같은 지붕의 헤이다르 알리예프 센터도 문을 열었다. 서울 동대문디자인플라자(DDP)를 설계한 자하 하디드의 작품이다.</p>
{img('hac', '헤이다르 알리예프 센터와 주변 아파트', '헤이다르 알리예프 센터 · ' + PX)}

<h3>⑦ 바다 위의 마을, 네프트 다슐라르</h3>
<p>마지막은 바쿠 동쪽 카스피해 한가운데다. 1949년 바다 밑 1,100m에서 석유를 찾자 배 일곱 척을 가라앉혀 기초로 삼고 마을을 세웠다. 가라앉힌 배 가운데에는 노벨 형제의 조로아스터호도 있었다. 이름은 '석유 바위'라는 뜻의 네프트 다슐라르(오일 록스)다.</p>
{img('oilrocks', '카스피해 위에 늘어선 석유 시추 시설', '네프트 다슐라르 · ' + C_OR1)}
<p>전성기에는 바다 위 다리와 길이 300km까지 이어졌고 5,000명이 일했다. 아파트와 빵집, 극장, 공원까지 생겼다. 지금도 2,000명쯤이 이곳에서 일한다.</p>
{img('oilrocks-bridge', '바다 위로 이어진 네프트 다슐라르의 다리와 부두', '네프트 다슐라르의 다리 · ' + C_OR2)}
</section>

<section><h2>5. 석유가 끝나면, 바쿠는?</h2>
<div class="tbl-wrap"><table class="rule"><thead><tr><th>연도</th><th>일어난 일</th><th>도시 모양으로 보면</th></tr></thead><tbody>
<tr><td>12세기</td><td>성벽 쌓음 · 1191 시르반샤 궁정 이전</td><td>성벽 안 옛 도시</td></tr>
<tr><td>1876·1879</td><td>노벨 형제 석유 사업</td><td>성벽 밖 시가지 · 블랙 시티</td></tr>
<tr><td>1901</td><td>세계 석유의 절반</td><td>인구 급증</td></tr>
<tr><td>1909</td><td>바닷가 공원 대로</td><td>부자들의 바닷가 저택</td></tr>
<tr><td>1942</td><td>에델바이스 작전의 목표</td><td>소련 석유 70~75%</td></tr>
<tr><td>1949</td><td>네프트 다슐라르</td><td>바다 위 석유 마을</td></tr>
<tr><td>1957~</td><td>미크로라이온</td><td>북서쪽 아파트 단지</td></tr>
<tr><td>2011~</td><td>화이트 시티</td><td>블랙 시티 → 주거지</td></tr>
<tr><td>2012</td><td>플레임 타워 · 헤이다르 알리예프 센터</td><td>새 랜드마크</td></tr>
</tbody></table></div>
<p>정리하면 바쿠는 바다보다 낮은 호숫가에서 시작해 석유를 따라 성벽 밖으로, 공장 지대로, 소련 아파트 단지로, 그리고 바다 위까지 뻗어 나간 도시다. 공장이 떠난 블랙 시티는 화이트 시티가 됐다. 석유가 끝난 뒤의 바쿠가 어떤 모습일지는, 이 도시가 지금 짓고 있는 동네들이 보여 줄 것이다.</p>
{img('night_end', '밤의 바쿠 만과 플레임 타워', '밤의 바쿠 · ' + PX)}
<p class="note">이 글은 브동산 유튜브 '도시이야기 5 · 바쿠' 영상과 함께 만들었다. 다음 도시는 카트만두다.</p>
</section>

<section><h2>참고한 자료</h2><ul class="src">
{SRC_LIST}
</ul>
<p class="note">사진: Pexels 영상 캡처·사진(Pexels License), 위성·3D 화면 Google Earth(출처 표기), 옛 사진·화이트 시티·네프트 다슐라르 사진은 Wikimedia Commons(사진마다 저작자·라이선스 표기). 지도: 브동산 자체 제작 개략도(© OpenStreetMap contributors · Natural Earth).</p></section>

{RELATED}

</div></div>

'''
ICONS = tmpl[tmpl.find('<!-- brand-icons -->'):tmpl.find('\n', tmpl.find('<!-- brand-icons -->'))] if '<!-- brand-icons -->' in tmpl else ''
meta = f'''<title>{TITLE} | 브동산</title>{ICONS}
<meta name="description" content="{esc(DESC)}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="article"><meta property="og:title" content="{esc(TITLE)}"><meta property="og:description" content="{esc(DESC)}"><meta property="og:image" content="{IMGURL}cover.jpg"><meta property="og:url" content="{URL}">
'''
site = head + meta + style + '</head>\n' + body + foot
open(REPO + f'posts/{SLUG}.html', 'w', encoding='utf-8').write(site)
print('site', len(site))

# ---------------- 네이버용 (해요체, 구성 다르게)
NTAGS = '바쿠,아제르바이잔,아제르바이잔여행,바쿠여행,카스피해,플레임타워,이체리셰헤르,오일록스,블랙시티,화이트시티,세계에서가장낮은수도,도시이야기,도시구조,브동산'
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
cover_candidates: cover-n.jpg (대표사진 = 바쿠 만과 시가지 드론 사진)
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

<p><strong>아제르바이잔의 수도 바쿠는 바다보다 28m 낮은, 세계에서 가장 낮은 수도예요. 석유를 따라 성벽 도시에서 바다 위 마을까지 커진 이 도시를 일곱 곳으로 따라가 봤어요.</strong></p><p {GRAY}>브동산 · {TAG} · {DATEL}</p>
<h1>{NTITLE}</h1>

{img('cover', '바쿠 만과 시가지 드론 사진', '바쿠 만과 시가지 · ' + PX, True)}

{h2('바쿠 한눈에 보기')}
<table {T2}><tbody>
{tr('나라', '아제르바이잔(카스피해 서쪽)')}
{tr('면적', '2,140㎢ · 서울의 약 3.5배')}
{tr('인구', '234만 명(2024)')}
{tr('해발 고도', '−28m · 세계에서 가장 낮은 수도')}
{tr('세계유산', '성벽 도시 · 2000년 유네스코')}
{tr('한국에서', '직항 없음 · 1회 경유 약 15시간 · 시차 5시간')}
</tbody></table>
{img('map-size', '바쿠시에 서울을 같은 축척으로 겹친 지도', '같은 축척으로 겹쳐 본 바쿠시·서울 · ' + MAPCAP, True)}

{h2('바쿠는 왜 바다보다 낮을까요?')}
<p>바쿠가 기대 선 카스피해는 바다와 이어지지 않은 세계에서 가장 큰 호수예요. 수면부터 해수면보다 28m쯤 낮아요.</p>
{img('ge-caspian', '우주에서 본 카스피해', GEC, True)}
<p>그 호숫가, 압셰론 반도 남쪽 언덕에 바쿠가 자리 잡았어요. 그리고 이 땅 밑엔 석유가 있었어요.</p>
{img('map-terrain', '압셰론 반도와 바쿠 위치 개략도', '압셰론 반도와 바쿠 · ' + MAPCAP, True)}

{h2('바쿠가 커 온 순서대로, 일곱 곳')}
{img('map-route', '바쿠 일곱 곳 여행 경로 개략도', '이 글에서 가는 일곱 곳 · ' + MAPCAP, True)}
<p><b>1) 성벽 안 옛 도시(이체리셰헤르)</b> — 12세기 성벽이 남은 21.5ha 옛 도시예요. 처녀의 탑은 높이 29.5m예요.</p>
{img('ge-icheri3d', '성벽 안 옛 도시 3D 지도', GEC, True)}
{img('icheri-balcony', '나무 돌출 발코니 집', PXP, True)}
<p><b>2) 석유가 만든 새 시가지</b> — 1901년 세계 석유의 절반을 캐면서 성벽 밖에 유럽풍 거리가 생겼어요. 노벨의 형들도 이곳에서 석유 회사를 차렸어요.</p>
{img('old-derricks', '1900년 무렵 바쿠의 유정탑', C_ERM, True)}
<p><b>3) 검은 도시(블랙 시티)</b> — 정유 공장이 모인 동쪽 바닷가예요. 1880년 공장 118곳이 돌아갔어요.</p>
{img('old-oilcart', '석유통을 실은 마차', C_CART, True)}
<p><b>4) 소련 아파트 단지(미크로라이온)</b> — 1957년부터 아홉 단지, 한 곳에 5천~1만 2천 명이 살게 지었어요.</p>
{img('ge-mikro3d', '미크로라이온 3D 지도', GEC, True)}
<p><b>5) 화이트 시티</b> — 블랙 시티 자리 221ha에 2011년부터 하얀 아파트 동네를 짓고 있어요.</p>
{img('white-city', '화이트 시티 거리', C_WC1, True)}
<p><b>6) 플레임 타워</b> — 2012년 세운 불꽃 모양 탑 세 개, 가장 높은 탑은 182m예요.</p>
{img('flame_night', '밤의 플레임 타워', PX, True)}
<p><b>7) 바다 위 마을(네프트 다슐라르)</b> — 1949년 배 일곱 척을 가라앉혀 기초로 삼은 석유 마을이에요. 길이 300km까지 이어졌어요.</p>
{img('oilrocks', '카스피해 위 석유 시추 시설', C_OR1, True)}

{h2('석유로 보는 바쿠 연표')}
<table {T2}><tbody>
{tr('1876·1879', '노벨 형제 석유 사업 시작 · 회사 설립')}
{tr('1901', '세계 석유 생산의 50% 이상')}
{tr('1942', '히틀러 에델바이스 작전의 목표(독일군은 못 닿음)')}
{tr('1949', '바다 위 석유 마을 네프트 다슐라르')}
{tr('2011~', '블랙 시티 자리에 화이트 시티')}
</tbody></table>

{h2('사는 집은 이렇게 바뀌었어요')}
<table {T2}><tbody>
{tr('12세기~', '성벽 안 돌집 · 나무 돌출 발코니')}
{tr('1900년 전후', '성벽 밖 석조 건물 · 바닷가 부자 저택')}
{tr('1957년~', '소련 아파트 단지(미크로라이온)')}
{tr('2011년~', '화이트 시티의 파리풍 아파트 · 플레임 타워')}
</tbody></table>
{img('soviet', '소련 시절 아파트', PX, True)}

{h2('한국에서 가는 법 체크리스트')}
<table {T2}><tbody>
{tr('비행', '직항 없음 · 두바이 등 1회 경유 · 빠르면 약 15시간')}
{tr('시차', '한국보다 5시간 늦어요')}
{tr('비자', '2026.7.1~2027.7.1 한국 여권 무비자(1년에 3번, 한 번에 30일까지)')}
</tbody></table>
<p>노선과 입국 규정은 자주 바뀌어요. 출국 전에 항공사 일정과 아제르바이잔 외교부 공지를 꼭 다시 확인하세요.</p>

{h2('영상으로 보기')}
<p>구글 어스와 드론으로 일곱 곳을 따라가는 영상이에요.</p>
<p {GRAY}>[영상 넣는 자리] 유튜브 '바쿠는 왜 바다보다 낮은 곳에 세워졌을까' 본편 주소를 글쓰기 창 '링크' 버튼으로 붙여 영상 카드로 넣고, 이 회색 줄은 지워 주세요.</p>

{h2('마무리')}
<p>바쿠는 바다보다 낮은 호숫가에서 시작해 석유를 따라 바다 위까지 뻗은 도시예요. 그런데 석유가 끝나면, 바쿠는 어떤 모습이 될까요?</p>
<p>지도와 연표, 사진 출처를 더 자세히 담은 글은 브동산 홈페이지에 있어요: <a href="{URL}">{URL}</a></p>
{img('night_end', '밤의 바쿠', PX, True)}

<p> </p><p {GRAY}>출처: {'; '.join(t.split(' — ')[0] for t, u in S.SOURCES)}. 사진은 Pexels, Google Earth 화면, Wikimedia Commons(사진마다 저작자·라이선스 표기), 지도는 브동산 자체 제작 개략도(© OpenStreetMap contributors · Natural Earth)예요.</p>
<p {GRAY}>태그: {' '.join('#' + t for t in NTAGS.split(','))}</p>

</body></html>
'''
open(OUTN + f'{SLUG}-naver.html', 'w', encoding='utf-8').write(nv)
print('naver', len(nv))
