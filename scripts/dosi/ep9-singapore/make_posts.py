# -*- coding: utf-8 -*-
"""싱가포르 편(세계 도시 이야기 No.009) 사이트 글 + 네이버용 HTML + 이미지. 사용: python3 make_posts.py
사이트 글(평서문)은 영상의 질문 사슬(Hook → Context → Origin → 숨은 비밀 → 반전 → Insight)을 그대로 따르고,
네이버용(해요체)은 한눈에 표 → 질문 다섯 개로 보는 싱가포르 → 숫자로 보기 → 지금 가서 볼 곳 → 가는 법 → 영상 → 마무리로 순서·표현을 바꾼다.
옛 사진은 자유 이용 사진(Public domain·CC)만 쓰고 장마다 저작자·라이선스를 적는다.
위성 사진(Mapbox)은 영상에만 쓰고 저장소·글에는 넣지 않는다.
"""
import os, sys, json, subprocess, html, importlib.util, re
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, '..', 'lib'); sys.path.insert(0, LIB)
import dosi_gfx as gfx
spec = importlib.util.spec_from_file_location('script', os.path.join(HERE, 'script.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
EP = S.EP; GEO = json.load(open(EP['geo'])); REPO = '/home/claude/brond/'
SLUG = 'singapore-city-structure'; IMG = REPO + f'posts/images/{SLUG}/'; os.makedirs(IMG, exist_ok=True)
URL = f'https://www.brandongsan.com/posts/{SLUG}.html'; IMGURL = f'https://www.brandongsan.com/posts/images/{SLUG}/'
DATE, DATEL = '2026-12-03', '2026. 12. 3'; TAG = '도시이야기 No.009'
TITLE = '싱가포르, 왜 10명 중 8명은 나라가 지은 아파트에 살까 — 나라가 집을 지어 주는 도시'
NTITLE = '싱가포르 HDB 도시 총정리 | 10명 중 8명이 나라 아파트에 사는 이유, 민족 비율 상한, 99년 뒤 나라로 돌아가는 집'
OUTN = EP['work'] + 'naver/'; os.makedirs(OUTN, exist_ok=True)
PH = '/home/claude/media/photos_sg/'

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
PHOTOS = dict(cover=('14372130', 5), hdb_green=('14371851', 5), jewel=('35008873', 5), marina=('34862468', 6), market=('7905702', 4), busstop=('32342756', 4),
              cbd=('14372139', 6), eastcoast=('37231578', 5), laundry=('4693665', 3), towns=('14372134', 4))
for k, (c, t) in PHOTOS.items(): photo(c, t, k.replace('_', '-'))
for f, name in (('cm/c01_st1961.jpg', 'st-1961'), ('cm/c02_kampong1964.jpg', 'kampong-1964'), ('cm/c04_chinatown03.jpg', 'chinatown-1965'),
                ('cm/c06_stirling45.jpg', 'stirling-45'), ('cm/c07_stirling48.jpg', 'stirling-48'), ('cm/c08_slab.jpg', 'slab-blocks'),
                ('cm/c10_voiddeck.jpg', 'void-deck'), ('cm/c11_pinnacle.jpg', 'pinnacle'), ('cm/c12_pinnacle04.jpg', 'pinnacle-street'), ('cm/c13_braddell.jpg', 'braddell-1963')):
    save_pair(Image.open(PH + f).convert('RGB'), name)

# ---------------- 지도·그래픽(본편 그래픽의 마지막 장면)
def render_last(name, o, W, H, short, ui, out):
    gfx.UI = ui; gfx.FPS = 2; last = None
    for fr in gfx.frames(name, W, H, 9.0, [0.4, 3.0, 5.0], o, GEO, short): last = fr
    Image.frombytes('RGB', (W, H), last).save(out, quality=86, optimize=True)
A = [(sh[1], sh[2]) for s in S.LONG for sh in s['shots'] if sh[0] == 'anim']
byname = {}
for n, o in A: byname.setdefault(n, []).append(o)
for key, name, o in (('chart-hdb', 'card', byname['card'][0]), ('map-size', 'overlay', byname['overlay'][0]), ('map-flight', 'flight', byname['flight'][0]),
                     ('chart-land', 'card', byname['card'][1]), ('map-towns', 'map', S.TOWNS[2]), ('chart-area', 'card', byname['card'][2]),
                     ('chart-own', 'card', byname['card'][3]), ('chart-eip', 'card', byname['card'][4]), ('chart-lease', 'card', byname['card'][5]),
                     ('map-route', 'recap', byname['recap'][0])):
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
C_ST = '「The Straits Times」 1961년 5월 27일 1면 · Public domain' + WC
C_KP = '사진 Don Christie(1964) · CC BY-SA 4.0' + WC
C_CT = '사진 Don Christie(1965) · CC BY-SA 4.0' + WC
C_BR = '사진 Don Christie(1963) · CC BY-SA 4.0' + WC
C_S45 = '블록 45 · 사진 Seloloving(2021) · CC BY-SA 4.0' + WC
C_S48 = '블록 48·49 · 사진 Seloloving(2021) · CC BY-SA 4.0' + WC
C_SLAB = '사진 Littlemisshy · CC BY-SA 4.0' + WC
C_VOID = '사진 ProjectManhattan · CC BY-SA 3.0' + WC
C_PIN = '사진 Someformofhuman(2010) · CC BY-SA 3.0' + WC
C_PIN4 = '사진 Zairon · CC BY-SA 4.0' + WC

# ---------------- 사이트 글
tmpl = open(REPO + 'posts/kowloon-walled-city-structure.html', encoding='utf-8').read()
head = tmpl[:tmpl.find('<title>')]
style = tmpl[tmpl.find('<style>'):tmpl.find('</head>')]
foot = tmpl[tmpl.find('<footer>'):]
DESC = '싱가포르는 10명 중 8명이 나라(HDB)가 지은 아파트에 살고, 열 집 중 아홉 집이 자기 집에 산다. 1961년 부킷호스위 화재, 1966년 토지수용법과 바다를 메운 땅, 1964년 주택 소유 제도와 1968년 CPF, 1989년 민족 비율 상한, 99년 뒤 나라로 돌아가는 집까지 질문을 따라 정리했다.'

CITY = [(SLUG, '도시이야기 No.009', TITLE),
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

{img('cover', '하늘에서 내려다본 싱가포르 HDB 아파트 단지와 녹지', '싱가포르의 HDB 아파트 단지 · ' + PX)}
<section><p class="lede">구룡성채는 규칙이 하나도 없어 빽빽해진 동네였다. 그렇다면 나라가 집을 지어 주는 도시는 어떤 모양일까. 그 답에 가장 가까운 곳이 싱가포르다. 이 나라에서는 10명 중 8명이 나라(주택개발청, HDB)가 지은 아파트에 살고, 열 집 중 아홉 집이 자기 집에 산다. 그런데 1959년에는 나라가 지은 집에 사는 사람이 9%뿐이었다. 몇십 년 만에 어떻게 10명 중 8명이 나라가 지은 아파트에 살게 됐을까?</p>
<p class="note">이 글은 브동산 '세계 도시 이야기 — 도시의 비밀' No.009(CITY-009-SINGAPORE) 영상과 함께 만들었다. 질문 하나를 따라가며, 답이 다음 질문을 낳는 순서로 썼다.</p></section>

<section><h2>1. 나라가 지은 집에 몇 명이 살까</h2>
<p>싱가포르 국립도서관(BiblioAsia)에 따르면 HDB 아파트에 사는 사람의 비율은 1960년 9%에서 1970년 35%, 1980년 67%로 늘었고, 1985년부터는 80%를 넘었다. 싱가포르 통계청의 2025년 가구 조사에서 자기 집에 사는 가구는 91.2%다.</p>
{img('chart-hdb', '싱가포르 공공주택 거주 비율과 자기 집 비율', '1959년 9% → 지금 약 80% · ' + CHART)}
<div class="tbl-wrap"><table class="rule"><thead><tr><th>해</th><th>HDB·공공주택에 사는 사람</th></tr></thead><tbody>
<tr><td>1959(자치)</td><td>9%</td></tr><tr><td>1970</td><td>35%</td></tr><tr><td>1980</td><td>67%</td></tr><tr><td>1985~</td><td>80% 넘음</td></tr>
</tbody></table></div>
<p class="note">출처: BiblioAsia 2018, 싱가포르 공무원대학, SingStat General Household Survey 2025(자기 집에 사는 가구 2020년 87.9% → 2025년 91.2%).</p>
</section>

<section><h2>2. 얼마나 큰 나라일까, 어디에 있을까</h2>
<p>싱가포르는 나라 전체가 744.3㎢(2025년 말)로 서울(605㎢)의 약 1.2배다. 이 땅에 611만 명(2025년)이 산다. 인천에서는 직항으로 6시간 25분~45분, 거리는 약 4,630km이고 적도 바로 위에 있다. 착륙 직전 창밖을 보면 바다 쪽 해안선이 자로 그은 듯 반듯하다. 이 반듯한 땅은 뒤에서 다시 나온다.</p>
{img('map-size', '싱가포르와 서울을 같은 축척으로 겹쳐 본 지도', '싱가포르(황동색)와 서울(흰색), 같은 축척 · ' + MAPCAP)}
{img('map-flight', '인천에서 싱가포르로 가는 직항 항로 개략도', '인천 → 싱가포르 직항(개략) · ' + MAPCAP)}
{img('jewel', '창이 공항 쥬얼의 실내 폭포', '창이 공항 쥬얼 · ' + PX)}
<p class="note">출처: data.gov.sg Land Area(SingStat·싱가포르 국토청), SingStat Population Trends 2025, KAYAK. 서울 비교는 브동산 계산(744.3 ÷ 605 ≈ 1.23). 노선과 입국 규정은 출국 전 항공사와 싱가포르 정부 안내로 다시 확인하자.</p>
</section>

<section><h2>3. 1959년, 판잣집 마을의 섬</h2>
<p>1959년 싱가포르는 영국에서 자치를 얻었다. 그때 많은 사람이 판잣집 마을(캄퐁)이나 비좁은 셋집에 살았다. 이 많던 판잣집 마을은 어떻게 사라졌을까?</p>
{img('braddell-1963', '1963년 브래델 로드 근처의 판잣집 마을과 채소밭', '1963년의 판잣집 마을 · ' + C_BR)}
{img('kampong-1964', '1964년 싱가포르의 초가 지붕 캄퐁 집', '1964년의 캄퐁 · ' + C_KP)}
{img('chinatown-1965', '1965년 차이나타운 거리 시장', '1965년의 차이나타운 · ' + C_CT)}
</section>

<section><h2>4. 기원 — 판잣집 마을은 어떻게 사라졌을까 (1960 · 1961)</h2>
<p>시작은 1960년 2월 1일 주택개발청(HDB)이 생기면서다. 그해 10월 퀸스타운 스털링 로드에 7층짜리 아파트 세 동(45·48·49동)이 완공됐다. HDB가 처음 다 지은 아파트다.</p>
{img('stirling-45', '퀸스타운 스털링 로드 45동, HDB가 처음 다 지은 아파트', '스털링 로드 45동 · ' + C_S45)}
<p>그런데 이듬해 1961년 5월 25일 부킷호스위 판잣집 마을에 큰불이 났다. 약 0.4㎢가 타고 집 2,800채가 사라져 1만 6천 명쯤이 하루아침에 집을 잃었다. 이틀 뒤 신문 1면에는 '정부가 불탄 땅을 사들여 집을 짓는다'는 제목이 실렸다. 나라는 9개월 만에 이재민을 새 아파트로 옮겼고, 부킷호스위는 1967년까지 새 아파트 단지가 됐다.</p>
{img('st-1961', '1961년 5월 27일 스트레이츠 타임스 1면, 부킷호스위 화재와 불탄 땅을 사들인다는 기사', '1961년 5월 27일자 1면 · ' + C_ST)}
<p>이 일을 계기로 판잣집 대신 줄지어 선 아파트가 섬 곳곳에 올라갔고, 1965년까지 지은 집이 5만 4천여 채였다. 그런데 땅이 모자란 섬에서 이 많은 집을 지을 땅은 어디서 났을까?</p>
{img('slab-blocks', '1960년대식 7층 판상형 HDB 아파트', '7층 판상형 아파트 · ' + C_SLAB)}
</section>

<section><h2>5. 숨은 비밀 — 그 많은 땅은 어디서 났을까 (1966)</h2>
<p>답은 법이다. 1966년 10월 26일 나라가 공공 목적으로 땅을 사들일 수 있게 한 토지수용법이 통과됐다(1967년 6월 17일 시행). 1959년부터 1984년까지 나라가 사들인 땅은 4만 3,713에이커, 당시 국토의 약 3분의 1이다. 1960년 44%였던 나라 땅은 지금 약 90%다.</p>
{img('chart-land', '1966년 토지수용법과 나라 땅 비율', '나라가 가진 땅 · ' + CHART + '(NLB Infopedia · Land Portal)')}
<p>그 땅에는 학교와 시장까지 갖춘 새 동네, HDB 타운이 들어섰다. 1966년 1단계가 끝난 토아파요는 HDB가 처음부터 계획한 첫 신도시였고, 동네는 섬 동쪽과 북쪽으로 퍼져 나갔다.</p>
{img('map-towns', '퀸스타운, 토아파요, 탐피네스, 펑골 위치 개략도', 'HDB 타운이 퍼져 나간 방향 · ' + MAPCAP)}
{img('towns', '하늘에서 본 HDB 아파트 단지', 'HDB 타운 · ' + PX)}
<p>그래도 모자라면 바다를 메웠다. 처음에 본 반듯한 해안선이 그 흔적이다. 지금의 마리나 베이 일대도 1970년대부터 바다를 메운 땅이다. 1960년 581.5㎢였던 땅은 2025년 말 744.3㎢로 4분의 1 넘게(+28%) 넓어졌다.</p>
{img('chart-area', '싱가포르 땅 넓이 1960년과 2025년 비교', '싱가포르 땅 넓이 · ' + CHART + '(SingStat·SLA, 증가율은 브동산 계산)')}
{img('marina', '새벽의 마리나 베이와 가든스 바이 더 베이', '마리나 베이 · ' + PX)}
<p>나라가 땅을 쥐었으니 10명 중 8명이 살 만큼 집을 지을 수 있었다. 그런데 사람들은 왜 세 들지 않고 이 집을 샀을까?</p>
</section>

<section><h2>6. 왜 세 들지 않고 샀을까 (1964 · 1968)</h2>
<p>1964년 나라는 HDB 아파트를 세 주는 데서 그치지 않고 팔기 시작했다(주택 소유 제도). 1968년에는 월급에서 떼어 모으는 연금 저축(CPF)으로 집값을 낼 수 있게 했다. 월급이 곧 집이 되는 길이 열린 것이다. 리콴유 전 총리는 2009년 연설에서 '지난 50년 동안 지은 HDB 90만 채가 모두 임대였다면 싱가포르는 지금과 매우 다른 사회였을 것'이라고 했다.</p>
{img('stirling-48', '스털링 로드 48·49동', '스털링 로드 48·49동 · ' + C_S48)}
{img('chart-own', '1964년 주택 소유 제도, 1968년 CPF, 2025년 자기 집 비율', '집값은 어떻게 냈을까 · ' + CHART)}
{img('laundry', 'HDB 아파트 외벽에 내건 빨래', 'HDB 아파트 · ' + PX)}
</section>

<section><h2>7. 숨은 비밀 — 왜 이웃은 섞여 살까 (1989)</h2>
<p>싱가포르 HDB 단지에서는 중국계, 말레이계, 인도계가 한 동에 섞여 산다. 우연이 아니다. 1980년대 같은 민족끼리 한 동네에 몰리기 시작했고, 베독과 탐피네스에는 말레이계가 30%로 전국 평균(약 15%)의 두 배쯤이었다. 그래서 1989년 2월 16일 민족 통합 정책(EIP)을 도입해 동과 동네마다 한 민족이 넘을 수 없는 비율을 정했다.</p>
{img('void-deck', 'HDB 아파트 1층의 비어 있는 공용 공간 보이드 덱', '보이드 덱(1층 공용 공간) · ' + C_VOID)}
{img('chart-eip', '한 동의 민족 비율 상한 중국계 87%, 말레이계 25%, 인도계와 기타 15%', '한 동의 민족 비율 상한(지금 기준) · ' + CHART)}
<div class="tbl-wrap"><table class="rule"><thead><tr><th>민족</th><th>동네 상한</th><th>한 동 상한</th></tr></thead><tbody>
<tr><td>중국계</td><td>84%</td><td>87%</td></tr><tr><td>말레이계</td><td>22%</td><td>25%</td></tr><tr><td>인도계·기타</td><td>12%</td><td>15%</td></tr>
</tbody></table></div>
<p>상한이 다 찬 동에서는 집을 팔 때도 같은 민족에게만 팔 수 있다. 나라가 지은 집이라 이웃 구성까지 정할 수 있었던 것이다. 그렇다면 이렇게 산 집은 정말 영원히 내 것일까?</p>
{img('busstop', 'HDB 단지 앞 버스 정류장', 'HDB 단지 앞 · ' + PX)}
<p class="note">출처: sg101.gov.sg(1989년 도입, 2010년 인도계·기타 상한 조정), gov.sg(2025년 3월), 99.co, 싱가포르국립대 리콴유 공공정책대학원(2025).</p>
</section>

<section><h2>8. 반전 — 99년 뒤 이 집은</h2>
<p>아니다. HDB 아파트는 99년짜리 집이다. 기간이 끝나면 집은 나라로 돌아간다. 땅은 처음부터 나라 것이기 때문이다. 리셴룽 총리는 2018년 국경일 연설에서 다음 세대도 새 집을 살 수 있도록 땅을 돌려써야 하기 때문이라고 설명했다. 정부는 약 70년 된 단지를 주민 투표로 일찍 사들이는 제도(VERS)도 준비하고 있으며, 첫 사업은 2030년대 초로 예정돼 있다.</p>
{img('chart-lease', 'HDB 아파트 99년 임차와 반환', 'HDB 아파트, 99년 뒤 · ' + CHART)}
<p>2009년 12월 시내 한가운데에 완공된 50층짜리 피너클 앳 덕스턴도 HDB다. 이 집도 99년이 지나면 나라로 돌아간다.</p>
{img('pinnacle-street', '거리에서 올려다본 피너클 앳 덕스턴', '피너클 앳 덕스턴 · ' + C_PIN4)}
{img('pinnacle', '50층 스카이브리지로 이어진 피너클 앳 덕스턴', '피너클 앳 덕스턴 · ' + C_PIN)}
</section>

<section><h2>9. 통찰 — 나라가 집을 지어 주는 도시는, 땅을 끝까지 나라가 쥔 도시</h2>
{img('map-route', '이 글에서 간 네 곳 개략도', '스털링 로드 → 부킷호스위 → 마리나 베이 → 탐피네스 · ' + MAPCAP)}
<div class="tbl-wrap"><table class="rule"><thead><tr><th>때</th><th>무슨 일이 있었나</th><th>도시에 남긴 것</th></tr></thead><tbody>
<tr><td>1960</td><td>HDB 설립, 스털링 로드 첫 아파트</td><td>7층 판상형 아파트</td></tr>
<tr><td>1961</td><td>부킷호스위 화재, 불탄 땅 매입</td><td>9개월 만의 재입주</td></tr>
<tr><td>1964·1968</td><td>주택 소유 제도, CPF로 집값</td><td>열 집 중 아홉이 집주인</td></tr>
<tr><td>1966~</td><td>토지수용법, 바다 매립</td><td>나라 땅 약 90%, 744㎢</td></tr>
<tr><td>1989</td><td>민족 비율 상한</td><td>섞여 사는 동</td></tr>
<tr><td>99년 뒤</td><td>집이 나라로</td><td>다음 세대의 새 집</td></tr>
</tbody></table></div>
<p>10명 중 8명이 나라가 지은 아파트에 사는 것은, 나라가 땅을 쥐고 집을 지어 99년씩 팔았기 때문이다. 나라가 집을 지어 주는 도시는 땅을 끝까지 나라가 쥔 도시였다. 한국에도 나라가 짓는 공공임대·공공분양이 있고, 땅은 공공이 갖고 건물만 파는 토지임대부 분양주택도 있다(주택법). 집은 내 것이지만 땅은 나라 것이라면, 그 집을 사겠는가?</p>
{img('eastcoast', '이스트코스트 해변과 뒤편의 아파트들', '이스트코스트 해변 · ' + PX)}
<p class="note">다음 세계 도시 이야기 No.010은 사막 앞바다를 메워 섬을 만든 도시, 두바이다.</p>
</section>

<section><h2>참고한 자료</h2><ul class="src">
{SRC_LIST}
</ul>
<p class="note">사진: Wikimedia Commons(사진마다 저작자·라이선스 표기 — Don Christie CC BY-SA 4.0, Seloloving CC BY-SA 4.0, 1961년 스트레이츠 타임스 Public domain 외), Pexels 영상 캡처(Pexels License). 지도: 브동산 자체 제작 개략도(© OpenStreetMap contributors · © Mapbox · Natural Earth).</p></section>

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
NTAGS = '싱가포르,HDB,싱가포르공공주택,싱가포르여행,주택개발청,토지임대부,공공분양,99년임차,민족통합정책,세계도시이야기,도시의비밀,도시이야기,브동산'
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
cover_candidates: cover-n.jpg (대표사진 = 하늘에서 본 HDB 아파트 단지, Pexels)
site_url: {URL}
series: 세계 도시 이야기 — 도시의 비밀 No.009 (CITY-009-SINGAPORE)
-->
<title>{NTITLE} — 네이버 블로그 복사용</title>
<style>
body{{font-family:'Nanum Myeongjo','NanumMyeongjo','AppleMyungjo',serif;line-height:1.8;font-size:16px;color:#111;max-width:720px;margin:0 auto;padding:24px;}}
h1{{font-size:26px;}} h2{{font-size:20px;font-weight:800;margin-top:42px;border-top:1px solid #E3E3E3;padding-top:30px;}} h3{{font-size:17px;}}
img{{max-width:100%;display:block;}} ul{{padding-left:20px;}} li{{margin:8px 0;}}
</style>
</head>

<body>

<p><strong>싱가포르에선 10명 중 8명이 나라가 지은 아파트에 살고, 열 집 중 아홉 집이 집주인이에요. 그런데 그 집은 99년이 지나면 나라로 돌아가요. 질문 다섯 개로 따라가 봤어요.</strong></p><p {GRAY}>브동산 · 세계 도시 이야기 No.009 · {DATEL}</p>
<h1>{NTITLE}</h1>

{img('cover', '하늘에서 본 싱가포르 HDB 단지', '싱가포르 HDB 아파트 단지 · ' + PX, True)}

{h2('싱가포르 집, 한눈에 보기')}
<table {T2}><tbody>
{tr('나라 크기', '744.3㎢(2025년 말) · 서울의 약 1.2배')}
{tr('인구', '611만 명(2025년)')}
{tr('나라가 지은 아파트(HDB)', '국민 약 80%가 살아요 · 1959년엔 9%')}
{tr('자기 집에 사는 가구', '91.2%(2025년)')}
{tr('나라 땅', '약 90%(1960년 44%)')}
{tr('HDB 아파트 기간', '99년 · 끝나면 나라로 돌아가요')}
</tbody></table>
{img('chart-hdb', '싱가포르 공공주택 거주 비율', CHART, True)}

{h2('질문 다섯 개로 보는 싱가포르')}
<p><b>Q1. 판잣집 마을은 어떻게 사라졌을까요?</b><br>1960년 2월 주택개발청(HDB)이 생기고 그해 10월 스털링 로드에 첫 아파트 세 동이 섰어요. 이듬해 5월 부킷호스위 판잣집 마을 화재로 1만 6천 명쯤이 집을 잃자, 나라는 불탄 땅을 사들여 9개월 만에 이들을 새 아파트로 옮겼어요.</p>
{img('st-1961', '1961년 5월 27일자 신문 1면', C_ST, True)}
{img('stirling-45', '스털링 로드 45동', C_S45, True)}
<p><b>Q2. 그 많은 집을 지을 땅은 어디서 났을까요?</b><br>1966년 토지수용법이 통과되면서 나라가 땅을 사들였어요. 1960년 44%였던 나라 땅이 지금은 90%쯤이에요. 그래도 모자라면 바다를 메웠어요. 1960년 581.5㎢였던 땅이 2025년 말 744.3㎢가 됐죠.</p>
{img('chart-area', '싱가포르 땅 넓이 비교', CHART, True)}
{img('map-towns', 'HDB 타운이 퍼져 나간 방향 개략도', MAPCAP, True)}
<p><b>Q3. 사람들은 왜 세 들지 않고 집을 샀을까요?</b><br>1964년부터 나라가 HDB 아파트를 팔기 시작했고, 1968년엔 월급에서 모으는 연금 저축(CPF)으로 집값을 낼 수 있게 했어요. 그래서 열 집 중 아홉 집이 집주인이 됐어요.</p>
{img('chart-own', '주택 소유 제도와 CPF', CHART, True)}
<p><b>Q4. 이웃은 왜 모두 섞여 살까요?</b><br>1980년대 베독·탐피네스에 말레이계가 30%로 몰리자, 1989년 한 동에 한 민족이 넘을 수 없는 비율을 정했어요. 지금은 중국계 87%, 말레이계 25%, 인도계와 기타 15%까지예요. 비율이 차면 집을 팔 때도 같은 민족에게만 팔 수 있어요.</p>
{img('chart-eip', '한 동의 민족 비율 상한', CHART, True)}
{img('void-deck', 'HDB 1층 보이드 덱', C_VOID, True)}
<p><b>Q5. 이 집은 정말 영원히 내 것일까요?</b><br>아니에요. HDB 아파트는 99년짜리 집이에요. 기간이 끝나면 나라로 돌아가요. 다음 세대도 새 집을 살 수 있게 땅을 돌려써야 하기 때문이라고 2018년 리셴룽 총리가 설명했어요.</p>
{img('chart-lease', 'HDB 아파트 99년 뒤', CHART, True)}

{h2('숫자로 보는 싱가포르 HDB')}
<table {T2}><tbody>
{tr('1960년 2월 1일', 'HDB 설립')}
{tr('1961년 5월 25일', '부킷호스위 화재 · 약 1만 6천 명 집 잃음')}
{tr('5만 4천여 채', '1965년까지 지은 집')}
{tr('1966년', '토지수용법 통과')}
{tr('1989년', '민족 비율 상한 도입')}
{tr('50층', '피너클 앳 덕스턴(2009년), HDB 첫 50층')}
</tbody></table>

{h2('지금 가서 볼 수 있는 곳')}
<p><b>스털링 로드 45·48·49동</b> — 퀸스타운에 HDB가 처음 다 지은 7층 아파트가 지금도 있어요.</p>
{img('stirling-48', '스털링 로드 48·49동', C_S48, True)}
<p><b>피너클 앳 덕스턴</b> — 시내 한가운데 50층 HDB예요. 50층 스카이브리지는 유료로 일반에 열려 있어요(요금·운영은 방문 전 확인).</p>
{img('pinnacle', '피너클 앳 덕스턴', C_PIN, True)}
<p><b>마리나 베이</b> — 1970년대부터 바다를 메운 땅이에요.</p>
{img('marina', '마리나 베이', PX, True)}

{h2('한국에서 가는 법')}
<table {T2}><tbody>
{tr('비행', '인천 → 싱가포르 직항 6시간 25분~45분(약 4,630km)')}
{tr('도착', '창이 국제공항')}
</tbody></table>
<p>노선과 입국 규정은 자주 바뀌어요. 출국 전에 항공사 일정과 싱가포르 정부 안내를 꼭 다시 확인하세요.</p>

{h2('영상으로 보기')}
<p>기록사진과 지도로 질문을 따라가는 영상이에요.</p>
<p {GRAY}>[영상 넣는 자리] 유튜브 '왜 10명 중 8명은 나라가 지은 아파트에 살까' 본편 주소를 글쓰기 창 '링크' 버튼으로 붙여 영상 카드로 넣고, 이 회색 줄은 지워 주세요.</p>

{h2('마무리')}
<p>나라가 집을 지어 주는 도시는, 땅을 끝까지 나라가 쥔 도시였어요. 한국에도 땅은 공공이 갖고 건물만 파는 토지임대부 분양주택이 있죠. 집은 내 것이지만 땅은 나라 것이라면, 여러분은 그 집을 사시겠어요?</p>
<p>연표와 지도, 사진 출처를 더 자세히 담은 글은 브동산 홈페이지에 있어요: <a href="{URL}">{URL}</a></p>
{img('cbd', '싱가포르 중심 업무 지구', PX, True)}

<p> </p><p {GRAY}>출처: {'; '.join(t.split(' — ')[0] for t, u in S.SOURCES)}; VisitSingapore(피너클 앳 덕스턴 스카이브리지). 사진은 Wikimedia Commons(사진마다 저작자·라이선스 표기), Pexels 영상 캡처, 지도는 브동산 자체 제작 개략도(© OpenStreetMap contributors · Natural Earth)예요.</p>
<p {GRAY}>태그: {' '.join('#' + t for t in NTAGS.split(','))}</p>

</body></html>
'''
open(OUTN + f'{SLUG}-naver.html', 'w', encoding='utf-8').write(nv)
print('naver', len(nv))

used = set(re.findall(r'images/%s/([^"]+)' % SLUG, site)) | set(re.findall(r'%s([^"]+)' % re.escape(IMGURL), nv))
for f in os.listdir(IMG):
    if f not in used and f != 'thumb.jpg': os.remove(IMG + f)
print('kept images', len(os.listdir(IMG)))
