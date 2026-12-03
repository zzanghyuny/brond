# -*- coding: utf-8 -*-
"""두바이 편(세계 도시 이야기 No.010) 사이트 글 + 네이버용 HTML + 이미지. 사용: python3 make_posts.py
사이트 글(평서문)은 영상의 질문 사슬(Hook → Context → Origin → 숨은 비밀 → 반전 → Insight)을 그대로 따르고,
네이버용(해요체)은 한눈에 표 → 질문 다섯 개로 보는 두바이 → 숫자로 보기 → 지금 가서 볼 곳 → 가는 법 → 영상 → 마무리로 순서·표현을 바꾼다.
옛 사진은 자유 이용 사진(Public domain·CC)만 쓰고 장마다 저작자·라이선스를 적는다.
위성 사진(Mapbox)은 영상에만 쓰고 저장소·글에는 넣지 않는다.
"""
import os, sys, json, subprocess, html, importlib.util, re
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, '..', 'lib'); sys.path.insert(0, LIB)
import dosi_gfx as gfx
spec = importlib.util.spec_from_file_location('script', os.path.join(HERE, 'script.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
EP = S.EP; GEO = json.load(open(EP['geo'])); REPO = '/home/claude/brond/'
SLUG = 'dubai-city-structure'; IMG = REPO + f'posts/images/{SLUG}/'; os.makedirs(IMG, exist_ok=True)
URL = f'https://www.brandongsan.com/posts/{SLUG}.html'; IMGURL = f'https://www.brandongsan.com/posts/images/{SLUG}/'
DATE, DATEL = '2026-12-04', '2026. 12. 4'; TAG = '도시이야기 No.010'
TITLE = '두바이, 땅이 넓은데 왜 바다에 야자수 섬을 만들었을까 — 모자란 바닷가를 그려 넣은 도시'
NTITLE = '두바이 인공섬 총정리 | 땅이 서울 6.8배인데 바다에 야자수 섬을 만든 이유, 더 월드는 왜 아직 모래뿐일까'
OUTN = EP['work'] + 'naver/'; os.makedirs(OUTN, exist_ok=True)
PH = '/home/claude/media/photos_db/'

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
PHOTOS = dict(cover=('19444055', 6), creek=('14918327', 5), abra=('7606888', 3), port=('11336233', 4), beach=('10593888', 4), villas=('10518489', 4),
              atlantis=('8396975', 4), skyline=('15897486', 10), sunset=('11644547', 4), desert=('8865773', 4), burj=('11110914', 4))
for k, (c, t) in PHOTOS.items(): photo(c, t, k.replace('_', '-'))
for f, name in (('cm/c06_alras60s.jpg', 'alras-1960s'), ('cm/c11_air1965.jpg', 'airport-1965'), ('cm/c04_rashid07.jpg', 'port-rashid-2007'),
                ('cm/c05_jebel07.jpg', 'jebel-ali-2007'), ('cm/c01_iss2003.jpg', 'palm-2003'), ('cm/c02_world07a.jpg', 'world-2007'),
                ('cm/c10_iss2010.jpg', 'iss-2010'), ('cm/c23_burj05.jpg', 'burj-2005')):
    save_pair(Image.open(PH + f).convert('RGB'), name)

# ---------------- 지도·그래픽(본편 그래픽의 마지막 장면)
def render_last(name, o, W, H, short, ui, out):
    gfx.UI = ui; gfx.FPS = 2; last = None
    for fr in gfx.frames(name, W, H, 9.0, [0.4, 3.0, 5.0], o, GEO, short): last = fr
    Image.frombytes('RGB', (W, H), last).save(out, quality=86, optimize=True)
A = [(sh[1], sh[2]) for s in S.LONG for sh in s['shots'] if sh[0] == 'anim']
byname = {}
for n, o in A: byname.setdefault(n, []).append(o)
for key, name, o in (('chart-oil', 'card', byname['card'][0]), ('map-size', 'overlay', byname['overlay'][0]), ('map-flight', 'flight', byname['flight'][0]),
                     ('map-coast', 'map', S.COAST[2]), ('chart-palm', 'card', byname['card'][1]), ('chart-people', 'card', byname['card'][2]),
                     ('chart-saemangeum', 'card', byname['card'][3]), ('map-route', 'recap', byname['recap'][0])):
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
C_NASA3 = '국제우주정거장 사진(2003) · NASA · Public domain' + WC
C_NASA10 = '국제우주정거장 사진(2010) · NASA · Public domain' + WC
C_ALRAS = '사진 Noor Ali(1960년대 중반) · Public domain' + WC
C_AIR = '사진 Patche99z(1965) · CC BY-SA 3.0' + WC
C_RASHID = '사진 Imre Solt(2007) · CC BY-SA 3.0' + WC
C_WORLD = '사진 Imre Solt(2007) · CC BY-SA 3.0' + WC
C_BURJ = '사진 Gavin from Dublin(2005) · CC BY-SA 2.0' + WC

# ---------------- 사이트 글
tmpl = open(REPO + 'posts/kowloon-walled-city-structure.html', encoding='utf-8').read()
head = tmpl[:tmpl.find('<title>')]
style = tmpl[tmpl.find('<style>'):tmpl.find('</head>')]
foot = tmpl[tmpl.find('<footer>'):]
DESC = '두바이는 땅이 4,114㎢로 서울의 약 6.8배인데도 바다에 모래를 부어 야자수 모양 섬(팜 주메이라)과 섬 300개짜리 세계지도(더 월드)를 만들었다. 크릭의 작은 포구, 1966년 석유와 1972·1979년 두 항구, 원래 70km쯤이던 바닷가, 2002년 외국인 프리홀드, 아직 대부분 모래뿐인 더 월드까지 질문을 따라 정리했다.'

CITY = [(SLUG, '도시이야기 No.010', TITLE),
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

{img('cover', '하늘에서 내려다본 팜 주메이라의 야자수 잎 모양 섬과 집들', '팜 주메이라 · ' + PX)}
<section><p class="lede">싱가포르는 나라가 땅을 쥐고 집을 지어 주는 도시였다. 그렇다면 땅이 모자라자 바다에 땅을 그려 넣은 도시는 어떤 모양일까. 그 답에 가장 가까운 곳이 두바이다. 우주에서 보면 두바이 앞바다에는 야자수와 세계지도가 떠 있다. 모두 사람이 모래를 부어 만든 섬이다. 그런데 정말 땅이 모자랐을까? 두바이 땅은 서울의 6.8배쯤이다. 땅이 넓은 두바이는 왜 바다에 야자수 섬을 만들었을까?</p>
<p class="note">이 글은 브동산 '세계 도시 이야기 — 도시의 비밀' No.010(CITY-010-DUBAI) 영상과 함께 만들었다. 질문 하나를 따라가며, 답이 다음 질문을 낳는 순서로 썼다.</p></section>

<section><h2>1. 우주에서 보이는 섬</h2>
<p>국제우주정거장에서 2010년에 찍은 두바이 앞바다다. 왼쪽 아래가 야자수 모양 섬 팜 주메이라, 오른쪽 위가 섬 약 300개로 세계지도를 그린 더 월드다. 둘 다 바다에 모래를 부어 만든 섬이다.</p>
{img('iss-2010', '국제우주정거장에서 본 팜 주메이라와 더 월드', '2010년, 우주에서 본 두바이 앞바다 · ' + C_NASA10)}
</section>

<section><h2>2. 얼마나 큰 도시일까, 어디에 있을까</h2>
<p>두바이 토후국의 땅은 4,114㎢로 서울(605㎢)의 약 6.8배다. 2025년 말 인구는 약 458만 명이다. 아랍에미리트를 이루는 일곱 토후국 가운데 하나이고, 연방은 1971년 12월 2일 만들어졌다. 인천에서는 직항으로 9시간 30분 안팎, 거리는 약 6,730km로 페르시아만 바닷가에 있다. 도시 뒤로는 사막이 끝없이 펼쳐진다. 땅이 이렇게 넓은데 두바이는 왜 바다에 섬을 만들었을까?</p>
{img('map-size', '두바이와 서울을 같은 축척으로 겹쳐 본 지도', '두바이(황동색)와 서울(흰색), 같은 축척 · ' + MAPCAP)}
{img('map-flight', '인천에서 두바이로 가는 직항 항로 개략도', '인천 → 두바이 직항(개략) · ' + MAPCAP)}
{img('desert', '두바이 외곽 사막을 가로지르는 도로', '두바이 외곽의 사막 · ' + PX)}
<p class="note">출처: 두바이 정부 포털(dubai.ae) fact sheet, 두바이 데이터통계청(2025년 말 인구, WAM·Gulf News 보도), u.ae, Emirates 운항 일정. 서울 비교와 거리는 브동산 계산(4,114 ÷ 605 ≈ 6.8, 대권거리 6,728km). 노선과 입국 규정은 출국 전 항공사와 아랍에미리트 정부 안내로 다시 확인하자.</p>
</section>

<section><h2>3. 기원 — 작은 포구는 어떻게 커졌을까 (1960년대)</h2>
<p>답을 찾으려면 섬이 생기기 훨씬 전으로 가 봐야 한다. 1960년대 두바이는 바닷물이 드나드는 물길, 크릭을 따라 생긴 작은 포구였다. 크릭에서는 지금도 작은 나무배가 사람을 실어 나른다. 1965년의 두바이 공항은 모래 위에 건물 몇 채뿐이었다.</p>
{img('alras-1960s', '1960년대 중반 데이라 알라스 쪽 크릭과 배들', '1960년대 중반의 크릭 · ' + C_ALRAS)}
{img('airport-1965', '1965년 두바이 공항의 관제탑과 건물', '1965년 두바이 공항 · ' + C_AIR)}
{img('creek', '지금의 두바이 크릭과 나무배', '지금의 두바이 크릭 · ' + PX)}
<p>이듬해인 1966년 앞바다에서 파테 유전이 발견됐고, 1969년 9월 첫 원유를 배에 실어 보냈다. 그런데 두바이의 석유는 많지 않았다. 지금은 두바이 경제에서 석유가 1%도 되지 않는다. 그렇다면 많지 않은 석유 돈을 두바이는 어디에 썼을까?</p>
{img('chart-oil', '1966년 파테 유전 발견, 1969년 첫 원유 수출, 지금 경제에서 석유 1% 미만', '두바이와 석유 · ' + CHART + '(u.ae · Gulf News · Zawya)')}
</section>

<section><h2>4. 숨은 비밀 — 석유 돈은 어디에 썼을까 (1972 · 1979)</h2>
<p>답은 항구다. 1958년부터 1990년까지 두바이를 다스린 셰이크 라시드는 석유 돈으로 항구부터 지었다. 1972년 10월 크릭 입구 옆에 라시드항이 문을 열었고, 1979년 2월 26일에는 시내에서 약 40km 떨어진 바닷가에 제벨알리항이 문을 열었다. 제벨알리항은 사람이 만든 항구로는 세계에서 가장 크다. 이 항구 옆 바다는 뒤에서 다시 나온다.</p>
{img('port-rashid-2007', '하늘에서 본 라시드항', '라시드항(2007) · ' + C_RASHID)}
{img('jebel-ali-2007', '하늘에서 본 제벨알리항', '제벨알리항(2007) · ' + C_RASHID)}
{img('port', '두바이 항구를 드나드는 화물선', '두바이 항구 · ' + PX)}
<p>그렇게 두바이는 바다를 고쳐 물건이 오가는 길목이 됐다. 그리고 2000년대에는 바다에 섬을 그리기 시작했다. 땅이 넓은데 왜 하필 바다였을까?</p>
</section>

<section><h2>5. 숨은 비밀 — 땅이 넓은데 왜 바다였을까 (2001)</h2>
<p>사막 땅은 넓어도 바닷가는 길지 않았다. 개발사 나킬에 따르면 두바이의 원래 해안선은 약 70km다(자료에 따라 60~72km). 바닷가 집과 호텔을 더 지으려면 바닷가부터 늘려야 했다. 야자수 모양은 잎이 많을수록 바다에 닿는 땅이 길어진다. 나킬은 자사의 섬과 물가 사업으로 두바이 바닷가가 300km 넘게 늘었다고 밝힌다.</p>
{img('beach', '두바이 해변과 고층 빌딩', '두바이의 해변 · ' + PX)}
{img('map-coast', '크릭, 제벨알리항, 팜 주메이라, 더 월드 위치 개략도', '두바이 해안과 바다에 그린 섬 · ' + MAPCAP)}
<p>첫 섬이 팜 주메이라다. 2001년 6월 공사를 시작했다. 바닷모래 약 9,400만㎥와 바위 약 700만t을 쌓았고 콘크리트도 철근도 쓰지 않았다. 그렇게 약 560ha, 축구장 600개쯤 되는 땅이 바다 위에 생겼다. 이제 야자수 잎마다 집이 늘어서 집 앞이 곧 바닷가다. 그런데 이 비싼 바닷가 집은 누가 샀을까?</p>
{img('palm-2003', '2003년 국제우주정거장에서 본 공사 중인 팜 주메이라', '공사 중인 팜 주메이라(2003) · ' + C_NASA3)}
{img('chart-palm', '팜 주메이라에 쓴 모래 9,400만㎥, 바위 700만t, 콘크리트·철근 0, 새 땅 560ha', '팜 주메이라는 무엇으로 만들었을까 · ' + CHART + '(Nakheel 2007 · The National 2023)')}
{img('villas', '팜 주메이라 잎 위의 바닷가 집들', '팜 주메이라의 바닷가 집 · ' + PX)}
</section>

<section><h2>6. 누가 그 섬을 샀을까 (2002 · 2006)</h2>
<p>답은 세계다. 2002년 5월 두바이는 정해진 지역에서 외국인도 땅과 집을 영원히 가질 수 있게 했다(프리홀드). 2006년에는 부동산 등기법(법 제7호)과 외국인 소유 허용 지역 규정(규정 제3호)으로 이를 법에 담았다. 팜 주메이라와 더 월드도 그 지역에 들어간다. 그래서 두바이는 열 명 중 아홉이 외국인인 도시가 됐다(2016년 91.3%).</p>
{img('chart-people', '2002년 외국인 프리홀드, 외국인 비율 91.3%, 인구 458만 명', '두바이에 사는 사람 · ' + CHART)}
{img('atlantis', '팜 주메이라 끝의 리조트와 해변', '팜 주메이라 · ' + PX)}
<p>2009년 9월 9일에는 메트로가, 2010년 1월 4일에는 세계에서 가장 높은 828m 빌딩 부르즈 할리파가 문을 열었다. 그렇다면 섬을 만들면 사람이 오고 도시가 되는 걸까?</p>
{img('burj-2005', '2005년 12월 공사 중인 부르즈 두바이(지금의 부르즈 할리파)', '공사 중인 부르즈 두바이(2005) · ' + C_BURJ)}
{img('burj', '지금의 부르즈 할리파', '부르즈 할리파 · ' + PX)}
</section>

<section><h2>7. 반전 — 섬을 만들면 도시가 될까</h2>
<p>그 답은 바로 옆 바다에 있다. 섬 약 300개로 세계지도를 그린 더 월드는 2003년 공사를 시작해 2008년까지 섬의 60%가 팔렸다. 그런데 2008년 세계 금융위기가 닥쳤다. 공사를 시작한 지 20년이 넘은 지금도 섬 대부분은 비어 있다(AGBI, 2024년 10월). 섬을 만든다고 저절로 도시가 되지는 않았던 것이다.</p>
{img('world-2007', '2007년 하늘에서 본 더 월드의 모래섬들', '더 월드(2007) · ' + C_WORLD)}
<p>그래도 두바이는 멈추지 않았다. 앞에서 본 제벨알리항 옆에는 2008년 이후 멈췄던 또 하나의 야자수 섬, 팜 제벨알리가 있다. 두바이는 2023년 5월 31일 이 섬의 새 계획을 승인했다. 13.4㎢ 섬에 해안선 약 110km를 더하고 약 3만 5천 가구가 살게 한다는 계획이다.</p>
<p class="note">출처: Gulf News(더 월드 300개 섬·60% 판매), AGBI(2024), 두바이 미디어오피스(2023.5.31 팜 제벨알리).</p>
</section>

<section><h2>8. 통찰 — 모자란 땅이 아니라 모자란 바닷가</h2>
{img('map-route', '이 글에서 간 다섯 곳 개략도', '크릭 → 라시드항 → 제벨알리항 → 팜 주메이라 → 더 월드 · ' + MAPCAP)}
<div class="tbl-wrap"><table class="rule"><thead><tr><th>때</th><th>무슨 일이 있었나</th><th>도시에 남긴 것</th></tr></thead><tbody>
<tr><td>1960년대</td><td>크릭을 따라 생긴 포구</td><td>배와 장사꾼의 물길</td></tr>
<tr><td>1966·1969</td><td>파테 유전 발견, 첫 수출</td><td>많지 않은 석유 돈</td></tr>
<tr><td>1972·1979</td><td>라시드항, 제벨알리항</td><td>물건이 오가는 길목</td></tr>
<tr><td>2001</td><td>팜 주메이라 착공</td><td>바닷가 집 560ha</td></tr>
<tr><td>2002·2006</td><td>외국인 프리홀드, 법제화</td><td>열 명 중 아홉이 외국인</td></tr>
<tr><td>2003~</td><td>더 월드, 2008년 금융위기</td><td>아직 대부분 빈 섬</td></tr>
</tbody></table></div>
<p>땅이 넓은 두바이가 바다에 야자수 섬을 만든 것은, 석유 다음에 팔 바닷가를 만들기 위해서였다. 두바이는 모자란 땅이 아니라 모자란 바닷가를 그려 넣은 도시였다.</p>
<p>한국에도 바다를 막아 만든 땅이 있다. 새만금은 33.9km 방조제 안에 매립지 291㎢(서울의 약 절반), 호수까지 합쳐 409㎢(서울의 약 3분의 2)를 만들고 있다(국토교통부). 바다를 메운 땅에 무엇이 들어서야 도시가 될까?</p>
{img('chart-saemangeum', '새만금 방조제 33.9km, 매립지 291㎢, 호수 포함 409㎢', '한국에도 바다를 막아 만든 땅 · ' + CHART + '(국토교통부)')}
{img('sunset', '해 질 무렵 두바이 해변과 스카이라인', '해 질 무렵의 두바이 · ' + PX)}
<p class="note">다음 세계 도시 이야기 No.011은 일본의 수도, 도쿄다.</p>
</section>

<section><h2>참고한 자료</h2><ul class="src">
{SRC_LIST}
</ul>
<p class="note">사진: Wikimedia Commons(사진마다 저작자·라이선스 표기 — NASA Public domain, Noor Ali Public domain, Patche99z CC BY-SA 3.0, Imre Solt CC BY-SA 3.0, Gavin from Dublin CC BY-SA 2.0), Pexels 영상 캡처(Pexels License). 지도: 브동산 자체 제작 개략도(© OpenStreetMap contributors · © Mapbox · Natural Earth).</p></section>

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
NTAGS = '두바이,아랍에미리트,팜주메이라,더월드,인공섬,두바이여행,부르즈할리파,프리홀드,새만금,세계도시이야기,도시의비밀,도시이야기,브동산'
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
cover_candidates: cover-n.jpg (대표사진 = 하늘에서 본 팜 주메이라, Pexels)
site_url: {URL}
series: 세계 도시 이야기 — 도시의 비밀 No.010 (CITY-010-DUBAI)
-->
<title>{NTITLE} — 네이버 블로그 복사용</title>
<style>
body{{font-family:'Nanum Myeongjo','NanumMyeongjo','AppleMyungjo',serif;line-height:1.8;font-size:16px;color:#111;max-width:720px;margin:0 auto;padding:24px;}}
h1{{font-size:26px;}} h2{{font-size:20px;font-weight:800;margin-top:42px;border-top:1px solid #E3E3E3;padding-top:30px;}} h3{{font-size:17px;}}
img{{max-width:100%;display:block;}} ul{{padding-left:20px;}} li{{margin:8px 0;}}
</style>
</head>

<body>

<p><strong>두바이 땅은 서울의 6.8배쯤인데, 바다엔 사람이 만든 야자수 섬과 섬 300개짜리 세계지도가 있어요. 모자란 건 땅이 아니라 바닷가였거든요. 질문 다섯 개로 따라가 봤어요.</strong></p><p {GRAY}>브동산 · 세계 도시 이야기 No.010 · {DATEL}</p>
<h1>{NTITLE}</h1>

{img('cover', '하늘에서 본 팜 주메이라', '팜 주메이라 · ' + PX, True)}

{h2('두바이, 한눈에 보기')}
<table {T2}><tbody>
{tr('땅 넓이', '4,114㎢ · 서울의 약 6.8배')}
{tr('인구', '약 458만 명(2025년 말)')}
{tr('외국인 비율', '91.3%(2016년)')}
{tr('원래 바닷가', '약 70km(나킬)')}
{tr('팜 주메이라', '2001년 6월 착공 · 새 땅 약 560ha')}
{tr('더 월드', '섬 약 300개 · 대부분 아직 비어 있어요')}
</tbody></table>
{img('iss-2010', '우주에서 본 팜 주메이라와 더 월드', C_NASA10, True)}

{h2('질문 다섯 개로 보는 두바이')}
<p><b>Q1. 바다에 섬을 만들기 전, 두바이는 어떤 곳이었을까요?</b><br>1960년대 두바이는 바닷물이 드나드는 물길(크릭)을 따라 생긴 작은 포구였어요. 1965년 공항은 모래 위 건물 몇 채뿐이었죠. 1966년 앞바다에서 파테 유전이 나왔지만 석유는 많지 않았고, 지금은 경제에서 석유가 1%도 안 돼요.</p>
{img('alras-1960s', '1960년대 크릭', C_ALRAS, True)}
{img('chart-oil', '두바이와 석유', CHART, True)}
<p><b>Q2. 많지 않은 석유 돈은 어디에 썼을까요?</b><br>항구예요. 셰이크 라시드가 1972년 라시드항, 1979년 제벨알리항을 열었어요. 제벨알리항은 사람이 만든 항구 가운데 가장 커요.</p>
{img('jebel-ali-2007', '제벨알리항', C_RASHID, True)}
<p><b>Q3. 땅이 넓은데 왜 바다에 섬을 만들었을까요?</b><br>사막은 넓어도 바닷가는 70km쯤이었거든요. 바닷가 집과 호텔을 지으려고, 잎마다 바다에 닿는 야자수 모양 섬을 그렸어요. 개발사 나킬은 섬과 물가 사업으로 바닷가를 300km 넘게 늘렸다고 해요.</p>
{img('map-coast', '두바이 해안과 섬 위치 개략도', MAPCAP, True)}
{img('chart-palm', '팜 주메이라는 무엇으로 만들었을까', CHART, True)}
<p><b>Q4. 그 바닷가 집은 누가 샀을까요?</b><br>세계예요. 2002년부터 정해진 곳에선 외국인도 땅과 집을 영원히 가질 수 있게 했고(프리홀드), 2006년 법으로 정했어요. 그래서 두바이는 열 명 중 아홉이 외국인이에요.</p>
{img('chart-people', '두바이에 사는 사람', CHART, True)}
<p><b>Q5. 섬을 만들면 저절로 도시가 될까요?</b><br>아니었어요. 섬 300개로 그린 더 월드는 2008년까지 섬의 60%가 팔렸지만, 금융위기 뒤 공사 20년이 넘은 지금도 대부분 비어 있어요. 그래도 두바이는 2023년, 멈췄던 팜 제벨알리를 다시 짓기로 했어요.</p>
{img('world-2007', '더 월드(2007)', C_WORLD, True)}

{h2('숫자로 보는 두바이 바닷가')}
<table {T2}><tbody>
{tr('9,400만㎥', '팜 주메이라에 쓴 바닷모래')}
{tr('700만t', '팜 주메이라에 쓴 바위(콘크리트·철근 없이)')}
{tr('1979년 2월 26일', '제벨알리항 개항')}
{tr('828m', '부르즈 할리파(2010년 1월 4일 개장)')}
{tr('약 110km', '팜 제벨알리가 더할 해안선(2023년 계획)')}
{tr('3만 5천 가구', '팜 제벨알리 계획 인구')}
</tbody></table>

{h2('지금 가서 볼 수 있는 곳')}
<p><b>두바이 크릭</b> — 옛 포구 물길이에요. 지금도 작은 나무배가 사람을 실어 날라요.</p>
{img('abra', '두바이 크릭의 나무배 선착장', PX, True)}
<p><b>팜 주메이라</b> — 야자수 섬의 줄기와 잎 위 바닷가 집들을 볼 수 있어요.</p>
{img('villas', '팜 주메이라의 바닷가 집', PX, True)}
<p><b>부르즈 할리파</b> — 828m, 세계에서 가장 높은 빌딩이에요(전망대 요금·운영은 방문 전 확인).</p>
{img('burj', '부르즈 할리파', PX, True)}

{h2('한국에서 가는 법')}
<table {T2}><tbody>
{tr('비행', '인천 → 두바이 직항 9시간 30분 안팎(약 6,730km)')}
{tr('도착', '두바이 국제공항(DXB)')}
</tbody></table>
<p>노선과 입국 규정은 자주 바뀌어요. 출국 전에 항공사 일정과 아랍에미리트 정부 안내를 꼭 다시 확인하세요.</p>

{h2('영상으로 보기')}
<p>기록사진과 지도로 질문을 따라가는 영상이에요.</p>
<p {GRAY}>[영상 넣는 자리] 유튜브 '땅이 넓은데 왜 바다에 야자수 섬을 만들었을까' 본편 주소를 글쓰기 창 '링크' 버튼으로 붙여 영상 카드로 넣고, 이 회색 줄은 지워 주세요.</p>

{h2('마무리')}
<p>두바이는 모자란 땅이 아니라, 모자란 바닷가를 그려 넣은 도시였어요. 한국 새만금도 33.9km 방조제 안에 서울 절반쯤(291㎢) 땅을 만들고 있죠. 바다를 메운 땅에 무엇이 들어서야 도시가 될까요?</p>
{img('chart-saemangeum', '새만금', CHART, True)}
<p>연표와 지도, 사진 출처를 더 자세히 담은 글은 브동산 홈페이지에 있어요: <a href="{URL}">{URL}</a></p>
{img('sunset', '해 질 무렵의 두바이', PX, True)}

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
