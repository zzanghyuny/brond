import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 — 도시의 비밀 No.014 (CITY-014-MONACO)
여의도보다 작은 나라, 모나코는 땅을 어디로 넓혔을까. 가로 본편(LONG) + 쇼츠 3편(S1·S2·S3).
2026.12.1 Paul 승인: 질문 사슬 · 여성 목소리(선희) · 역사 장면은 기록사진만(AI 재현 없음).
6단: Hook(지난 편 뉴욕 → 하늘도 바다도 땅으로 쓰는 나라 → 여의도보다 작다) → Context(크기·가는 길)
     → Origin(절벽과 바다 사이 3.4km 띠) → 숨은 비밀 1(위·아래로: 1904년 역 엘리베이터 → 공공 엘리베이터 80대)
     → 숨은 비밀 2(바다로: 1907년부터 40ha, 퐁비에유 22ha 1966~1973) → 반전(2024년 마레테라 6ha — 아마 마지막 바다 넓히기)
     → 반전 2(누가 사나: 3만 8천 명 중 모나코 국민 23.9%) → 시사점(한국 주택 65.8%가 아파트) → 시리즈 여정(다음 자카르타).
위성 화면은 Mapbox(© Mapbox © Maxar). 사이트 글에는 위성 이미지를 넣지 않는다.
"""
PH = '/home/claude/media/photos_mc/'
CM = PH + 'cm/'
FIT = PH + 'fit/'
FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_mc/'
MBA = '위성 © Mapbox © Maxar'
MM = (7.405, 43.722, 7.445, 43.752)
STOPS = [('rock', '모나코빌(바위 위 옛 마을)'), ('casino', '몬테카를로'), ('fontvieille', '퐁비에유'), ('mareterra', '마레테라')]
EP = dict(
    voice='ko-KR-SunHiNeural',
    question_key='넓',
    story=['뉴욕은 하늘을 규칙으로 나누고 사고파는 도시였다. 그럼 하늘도 바다도 땅으로 써야 하는 나라는? → 여의도보다 작은 나라, 모나코는 땅을 어디로 넓혔을까?',
           '→ 나라 전체가 2.08㎢(여의도 2.9㎢보다 작다), 절벽과 바다 사이 길이 3.4km·폭 350~1,140m의 띠 → 옆으로는 못 간다 → 그럼 어디로?',
           '→ 위아래로: 1904년 기차역 엘리베이터 → 지금 공공 엘리베이터 80대·에스컬레이터 37대·무빙워크 8대, 절벽에 붙어 오르는 빌딩 → 그래도 모자라면?',
           '→ 바다로: 1907년부터 일곱 번 40ha를 바다에서 얻었다, 퐁비에유 22ha(1966~1973) → 바다는 끝없이 메울 수 있을까?',
           '→ 반전: 2024년 마레테라 6ha(국토 3%) — 환경 규제로 아마 마지막 바다 넓히기',
           '→ 반전 2: 그렇게 넓힌 땅에 누가 사나 — 3만 8,367명 중 모나코 국민은 23.9%',
           '답: 모나코는 옆으로 갈 수 없어 위로, 아래로, 바다로 땅을 넓힌 나라 → 한국 주택 65.8%가 아파트(2025) → 다음 편은 반대로 땅이 바다로 가라앉는 도시, 자카르타'],
    no=14, city='모나코', country='모나코', slug='monaco', key='mc', series_id='CITY-014-MONACO',
    title='여의도보다 작은 나라, 모나코는 땅을 어디로 넓혔을까', subtitle='옆으로 갈 수 없어 위로, 아래로, 바다로 넓힌 나라',
    yt_title='여의도보다 작은 나라, 모나코는 땅을 어디로 넓혔을까 | 모나코 · 세계 도시 이야기',
    title_options=['여의도보다 작은 나라, 모나코는 땅을 어디로 넓혔을까 (추천)', '엘리베이터 80대로 오가는 나라, 모나코', '바다를 메워 국토 3%를 늘린 모나코의 마지막 땅',
                   '2.08㎢에 3만 8천 명, 모나코는 어떻게 살까', '절벽과 바다 사이 3.4km, 모나코가 위로 자란 이유'],
    shorts={'S1': ('엘리베이터 80대', '오르내리는 나라'), 'S2': ('바다를 메워', '넓힌 땅'), 'S3': ('여의도보다', '작은 나라')},
    shorts_title={'S1': '공공 엘리베이터만 80대, 모나코는 왜 오르내릴까 | 모나코 · 세계 도시 이야기',
                  'S2': '바다를 메워 국토를 넓힌 나라, 모나코 | 모나코 · 세계 도시 이야기',
                  'S3': '여의도보다 작은 나라에 3만 8천 명, 모나코 | 모나코 · 세계 도시 이야기'},
    px='/home/claude/media/pexels_mc/', geo='/home/claude/brond/scripts/dosi/ep14-monaco/geo.json',
    work='/home/claude/work/ep14/', center=(7.4246, 43.7384),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'],
    minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'monaco-dosi-14-youtube', 'S1': 'monaco-dosi-14-shorts-lifts', 'S2': 'monaco-dosi-14-shorts-sea',
           'S3': 'monaco-dosi-14-shorts-yeouido'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(공개 도메인 기록사진 · Renek78 · Benoît Prieur · Resilentos · Pierre Blaché · Diego Delso · Nik · Kent Wang)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/monaco-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)',
                   '「General view of the principality, Monaco, Riviera」·「Monte Carlo Casino」(1890~1900, Photochrom) · Public domain(미국 의회도서관) · Wikimedia Commons',
                   '「Ascenseur de la gare, Monte-Carlo」(1904) · 제한 없음(Bibliothèque de Toul) · Wikimedia Commons',
                   '「Monte-Carlo. - Ascenseur」(1903년쯤 엽서) · Public domain · Wikimedia Commons',
                   'Renek78(2020), 「Le Portier, Monaco」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Benoît Prieur(2021), 「Le Portier (chantier) à Monaco」 · CC0 · Wikimedia Commons',
                   'Resilentos(2023), 「Le Portier in 2023」 · CC BY 3.0 · Wikimedia Commons',
                   'Pierre Blaché(2019), 「Monaco Fontvieille」 · CC0 · Wikimedia Commons',
                   'Diego Delso(2016), 「Vista de Mónaco」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Nik(2022), 「Monaco 2022」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Kent Wang(2020), 「Tête de Chien」 · CC BY-SA 2.0 · Wikimedia Commons'],
    yt_intro='모나코는 나라 전체가 2.08㎢, 여의도(2.9㎢)보다 작아요. 절벽과 바다 사이 길이 3.4km의 띠에 3만 8천 명이 살죠. 옆으로 갈 수 없는 나라는 엘리베이터로 위아래를 잇고, 1907년부터 바다를 메워 40ha를 얻었어요. 1960~70년대 퐁비에유 22ha, 그리고 2024년 국토의 3%를 늘린 마레테라 6ha까지 — 여의도보다 작은 나라, 모나코는 땅을 어디로 넓혔을까, 질문을 따라가 봤어요.',
    shorts_desc={'S1': '모나코에는 공공 엘리베이터 80대, 에스컬레이터 37대, 무빙워크 8대가 있어요. 절벽과 바다 사이에 자리한 나라라, 동네와 동네를 위아래로 잇는 거죠. 1904년 사진에도 기차역 엘리베이터가 남아 있어요.\n출처: 모나코 관광청, 모나코 정부',
                 'S2': '모나코는 1907년부터 일곱 번에 걸쳐 바다에서 40ha를 얻었어요. 1966~1973년 퐁비에유 22ha, 2024년 마레테라 6ha(국토의 약 3%)가 대표적이죠. 마레테라는 환경 규제 때문에 아마 마지막 바다 넓히기가 될 거래요.\n출처: La Libre(2024.12.4), Monaco Now, Domus(2025.1)',
                 'S3': '모나코는 나라 전체가 2.08㎢로, 여의도(2.9㎢)보다 작아요. 2023년 인구는 3만 8,367명, 그중 모나코 국민은 23.9%예요. 한국은 2025년 주택의 65.8%가 아파트예요.\n출처: 모나코 통계청(IMSEE), 한국민족문화대백과, 국가데이터처 2025 인구주택총조사'},
    thumbs=dict(LONG=dict(img=CM + 'px_harbor.jpg', cx=0.5, lines=['여의도보다', '작은 나라는', '땅을 어디로 넓혔을까'], sub='나라 전체 ', accent='2.08㎢', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'c08_portier2023.jpg', cx=0.5, lines=['바다를 메워', '국토를', '3% 넓혔다'], sub='2024년 ', accent='6ha', credit='사진 Resilentos · CC BY 3.0'),
                LONG_C=dict(img=CM + 'c05_lift_postcard.jpg', cx=0.5, lines=['엘리베이터로', '오르내리는', '나라'], sub='공공 엘리베이터 ', accent='80대', credit='엽서 Wikimedia Commons · Public domain'),
                S1=dict(kind='photo', img=CM + 'c05_lift_postcard.jpg', credit='엽서 Wikimedia Commons · Public domain', cx=0.5, cy=0.5, big='80대', small='공공 엘리베이터'),
                S2=dict(kind='photo', img=CM + 'c09_fontvieille.jpg', credit='사진 Pierre Blaché · CC0', cx=0.5, cy=0.5, big='40ha', small='바다에서 얻은 땅'),
                S3=dict(kind='photo', img=CM + 'px_harbor.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='2.08㎢', small='여의도보다 작은 나라')),
)
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'

STRIP = ('anim', 'map', dict(bounds=(7.395, 43.715, 7.455, 43.760), city_land=True,
    layers=[dict(g='db', color='brass', width=2.0, alpha=1.0, fill=0.2, at=0)],
    markers=[dict(p='rock', label='모나코빌', at=0, color='ink', r=8, off=(-1, 0.9), anchor='rm', lcolor='ink', size=24),
             dict(p='casino', label='몬테카를로', at=1, color='brass', r=8, off=(1, 0.9), anchor='lm', lcolor='ink', size=24)],
    texts=[dict(s='지중해', p=(7.44, 43.725), at=0, size=26, color='soft', alpha=0.8), dict(s='프랑스', p=(7.405, 43.752), at=0, size=24, color='soft', alpha=0.8)],
    side=dict(title=('모나코', 0), big=('3.4km', 0), sub=('바닷가를 따라 길게', 0), sub2=('폭 350~1,140m', 1))))

_SER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series', '')
SERIES = dict(bounds=(-180, -45, 182, 66), title='브동산 세계 도시 이야기', sub='지금까지 열네 도시 · 다음은 No.015', tw=160,
    eps=[dict(no=1, name='호치민', lon=106.70, lat=10.78, thumb=_SER + 'ep1.jpg', off=(1, 0.2)),
         dict(no=2, name='충칭', lon=106.55, lat=29.56, thumb=_SER + 'ep2.jpg', off=(-0.75, -1)),
         dict(no=3, name='멕시코시티', lon=-99.13, lat=19.43, wrap=True, thumb=_SER + 'ep3.jpg', off=(0.6, 1)),
         dict(no=4, name='브라질리아', lon=-47.88, lat=-15.79, thumb=_SER + 'ep4.jpg', off=(1, 0.3)),
         dict(no=5, name='바쿠', lon=49.87, lat=40.38, thumb=_SER + 'ep5.jpg', off=(-0.6, -1)),
         dict(no=6, name='카트만두', lon=85.32, lat=27.71, thumb=_SER + 'ep6.jpg', off=(-0.8, 1)),
         dict(no=7, name='라스베이거스', lon=-115.14, lat=36.17, wrap=True, thumb=_SER + 'ep7.jpg', off=(1, -0.2)),
         dict(no=8, name='구룡성채', lon=114.19, lat=22.33, thumb=_SER + 'ep8.jpg', off=(1, -0.6)),
         dict(no=9, name='싱가포르', lon=103.82, lat=1.35, thumb=_SER + 'ep9.jpg', off=(-0.6, 1.2)),
         dict(no=10, name='두바이', lon=55.27, lat=25.20, thumb=_SER + 'ep10.jpg', off=(-1.4, 0.4)),
         dict(no=11, name='도쿄', lon=139.69, lat=35.69, thumb=_SER + 'ep11.jpg', off=(-0.3, 1.5)),
         dict(no=12, name='바르셀로나', lon=2.17, lat=41.39, thumb=_SER + 'ep12.jpg', off=(0.4, -1.7)),
         dict(no=13, name='뉴욕', lon=-74.0, lat=40.71, thumb=_SER + 'ep13.jpg', off=(1.1, -0.9)),
         dict(no=14, name='모나코', lon=7.42, lat=43.74, thumb=_SER + 'ep14.jpg', off=(-1.3, -0.6))],
    next=dict(no=15, name='자카르타', country='인도네시아', lon=106.85, lat=-6.21, off=(-1.2, 0.8)))

LONG = [
  # ── HOOK
  dict(chap='오프닝', loc='monaco', title=True, shots=[('clip', '12890562', 0)], lines=[
    ('뉴욕은 하늘을 규칙으로 나누고, 사고파는 도시였죠.', None),
    ('그럼 하늘도 바다도 땅으로 써야 하는 나라는, 어떤 모습일까요?', None)]),
  dict(chap='오프닝', loc='monaco', attrib=PEX, shots=[('clip', '11957603', 1)], lines=[
    ('지중해의 작은 나라 모나코예요. 산비탈부터 바닷가까지 건물이 빽빽하죠.', None),
    ('바다 위엔 요트가 가득하고, 언덕엔 아파트가 층층이 붙어 있어요.', None)]),
  dict(chap='오프닝', loc='monaco', attrib=PEX, shots=[('clip', '39497373', 0)], lines=[
    ('이 나라는 서울 여의도보다도 작아요.', None),
    ('여의도보다 작은 나라, 모나코는 땅을 어디로 넓혔을까요?', None)]),
  # ── CONTEXT
  dict(chap='오프닝', chapter='01  얼마나 작은 나라일까', note='Alain Bottaro(In Situ) — 2.08㎢ · 한국민족문화대백과 — 여의도 2.9㎢ · 모나코 통계청(IMSEE) 2023 인구', shots=[('anim', 'card', dict(title='모나코',
      items=[('2.08㎢', '나라 전체 · 여의도 2.9㎢보다 작다', 1), ('3만 8,367명', '사는 사람(2023)', 0)],
      src='In Situ · 한국민족문화대백과 · IMSEE(2023)'))], lines=[
    ('먼저 크기부터 볼게요. 모나코는 나라 전체가 2.08㎢, 여의도 2.9㎢보다 작아요.', '먼저 크기부터 볼게요. 모나코는 나라 전체가 이 점 영팔 제곱킬로미터, 여의도 이 점 구 제곱킬로미터보다 작아요.'),
    ('그 땅에 3만 8천 명쯤이 살죠.', '그 땅에 삼만 팔천 명쯤이 살죠.')]),
  dict(chap='오프닝', chapter='02  어떻게 갈까', attrib=OSM, shots=[('anim', 'flight', dict(
      bounds=(-12.0, 25.0, 132.0, 62.0), via=['cdg'], via_label='파리', dest='nce', dest_label='니스(모나코)',
      side=dict(title=('인천 → 모나코', 0), big=('직항 없음', 0), sub=('유럽에서 갈아타 니스 공항으로', 0), sub2=('니스에서 동쪽으로 약 20km', 0))))], lines=[
    ('그리고 한국에서 가는 직항은 없어요. 유럽에서 갈아타 프랑스 니스 공항에 내린 뒤, 동쪽으로 20km쯤 가야 하죠.', '그리고 한국에서 가는 직항은 없어요. 유럽에서 갈아타 프랑스 니스 공항에 내린 뒤, 동쪽으로 이십 킬로미터쯤 가야 하죠.'),
    ('이 나라가 땅을 넓힌 이야기는, 생김새에서 시작해요.', None)]),
  # ── ORIGIN: 절벽과 바다 사이 띠
  dict(chap='1  절벽과 바다 사이', chapter='1 / 6  왜 옆으로는 넓힐 수 없을까', attrib=OSM, note=SELF + ' · Alain Bottaro(In Situ) — 길이 3.4km, 폭 350~1,140m', shots=[STRIP], lines=[
    ('먼저 모양이에요. 모나코는 바닷가를 따라 3.4km쯤 이어진, 좁은 띠 모양이에요.', '먼저 모양이에요. 모나코는 바닷가를 따라 삼 점 사 킬로미터쯤 이어진, 좁은 띠 모양이에요.'),
    ('폭은 가장 좁은 곳이 350m쯤, 넓은 곳도 1.1km쯤이죠.', '폭은 가장 좁은 곳이 삼백오십 미터쯤, 넓은 곳도 일 점 일 킬로미터쯤이죠.')]),
  dict(chap='1  절벽과 바다 사이', attrib='「General view of the principality, Monaco」(1890~1900) · Photochrom · Public domain(미국 의회도서관)' + WC,
       shots=[('ge', FIT + 'c02_photochrom_view.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=0, t1='1890~1900', t2='모나코 전경'), lines=[
    ('뒤로는 가파른 산, 앞으로는 바다예요. 국경 너머는 프랑스고요.', None),
    ('그래서 모나코는 옆으로는 땅을 넓힐 수 없어요.', None)]),
  dict(chap='1  절벽과 바다 사이', here=0, loc='rock', attrib=MBA, shots=[('ge', MB + 'm2_rock.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
    ('옛 마을은 바다로 튀어나온 바위 위에 자리 잡았어요.', None),
    ('이 바위 위 마을이, 모나코가 시작된 곳이에요.', None),
    ('그럼 옆으로 갈 수 없는 나라는, 어디로 가야 할까요?', None)]),
  # ── 숨은 비밀 1: 위아래로
  dict(chap='2  위로, 아래로', chapter='2 / 6  옆으로 못 가면 어디로 갈까', here=1, loc='casino', attrib='몬테카를로 카지노(1890~1900) · Photochrom · Public domain(미국 의회도서관)' + WC,
       shots=[('ge', FIT + 'c03_casino_photochrom.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('답은 위아래였어요. 몬테카를로는 바닷가 언덕 위에 자리 잡은 동네예요.', None),
    ('바닷가 기차역에서 언덕 위까지는, 걸어 오르기엔 가팔랐죠.', None)]),
  dict(chap='2  위로, 아래로', here=1, loc='gare', attrib='「Ascenseur de la gare, Monte-Carlo」(1904) · 제한 없음(Bibliothèque de Toul)' + WC,
       shots=[('ge', FIT + 'c04b_lift1904.jpg', 1.0, 1.1, 0.0, 0.0)], caption=dict(line=0, t1='1904', t2='몬테카를로 기차역 엘리베이터'), lines=[
    ('그래서 1904년 사진에도, 기차역과 언덕을 잇는 엘리베이터가 보여요.', '그래서 천구백사 년 사진에도, 기차역과 언덕을 잇는 엘리베이터가 보여요.')]),
  dict(chap='2  위로, 아래로', here=1, loc='gare', attrib='「Monte-Carlo. - Ascenseur」(1903년쯤 엽서) · Public domain' + WC, shots=[('ge', FIT + 'c05_lift_postcard.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('엽서에 실릴 만큼, 엘리베이터는 이 동네의 자랑이었죠.', None)]),
  dict(chap='2  위로, 아래로', note='모나코 관광청 · 모나코 정부(Monaco Malin) — 공공 엘리베이터 80대(79대), 에스컬레이터 37대, 무빙워크 8대', shots=[('anim', 'card', dict(title='지금 모나코의 오르내리는 길',
      items=[('80대', '공공 엘리베이터', 1), ('37대', '에스컬레이터', 0), ('8대', '무빙워크', 0)],
      src='모나코 관광청 · 모나코 정부'))], lines=[
    ('지금 모나코에는 공공 엘리베이터가 80대, 에스컬레이터가 37대 있어요.', '지금 모나코에는 공공 엘리베이터가 팔십 대, 에스컬레이터가 서른일곱 대 있어요.'),
    ('길이 아니라 엘리베이터로, 동네와 동네를 위아래로 잇는 거죠.', None),
    ('이걸 이어 타면, 나라 동쪽 끝에서 서쪽 끝까지 걸어서 45분쯤이래요.', '이걸 이어 타면, 나라 동쪽 끝에서 서쪽 끝까지 걸어서 사십오 분쯤이래요.')]),
  dict(chap='2  위로, 아래로', here=1, loc='casino', attrib='오데옹 타워 일대(2022) · 사진 Nik · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c11_odeon2022.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('건물도 절벽에 기대어 위로, 위로 올라갔어요.', None),
    ('그래도 땅이 모자라면, 이번엔 어디로 갈까요?', None)]),
  # ── 숨은 비밀 2: 바다로
  dict(chap='3  바다로', chapter='3 / 6  바다는 땅이 될 수 있을까', here=2, loc='fontvieille', attrib='퐁비에유(2019) · 사진 Pierre Blaché · CC0' + WC, shots=[('ge', FIT + 'c09_fontvieille.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='1966~1973', t2='바다를 메운 퐁비에유'), note='Monaco Now — 퐁비에유 22ha 이상, 1966~1973', lines=[
    ('답은 바다였어요. 이 동네, 퐁비에유는 원래 바다였던 곳이에요.', None),
    ('1966년부터 1973년까지, 바다를 막고 메워 22ha를 얻었죠.', '천구백육십육 년부터 천구백칠십삼 년까지, 바다를 막고 메워 이십이 헥타르를 얻었죠.')]),
  dict(chap='3  바다로', here=2, loc='fontvieille', attrib=MBA, shots=[('ge', MB + 'm3_fontvieille.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
    ('지금은 축구장과 항구, 아파트가 들어선 동네가 됐어요.', None),
    ('발아래 땅이, 반세기 전엔 바다였던 거죠.', None)]),
  dict(chap='3  바다로', note='La Libre(2024.12.4) — 1907년부터 일곱 번, 바다에서 40ha', shots=[('anim', 'card', dict(title='바다에서 얻은 모나코의 땅',
      items=[('40ha', '1907년부터 일곱 번', 1), ('22ha', '퐁비에유(1966~1973)', 0)],
      src='La Libre(2024.12.4) · Monaco Now'))], lines=[
    ('모나코는 1907년부터 일곱 번, 바다에서 40ha를 얻었어요.', '모나코는 천구백칠 년부터 일곱 번, 바다에서 사십 헥타르를 얻었어요.'),
    ('그럼 바다는, 끝없이 메울 수 있을까요?', None)]),
  # ── 반전: 마레테라 — 아마 마지막
  dict(chap='반전  마지막 바다', chapter='반전  바다는 끝없이 메울 수 있을까', here=3, loc='mareterra', attrib='마레테라 공사(2021) · 사진 Benoît Prieur · CC0' + WC, shots=[('ge', FIT + 'c07_portier2021.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='2021', t2='마레테라 공사'), lines=[
    ('2010년대 끝 무렵, 모나코는 다시 바다를 메우기 시작했어요.', '이천십 년대 끝 무렵, 모나코는 다시 바다를 메우기 시작했어요.'),
    ('프랑스 마르세유에서 만든 거대한 콘크리트 상자를 배로 끌어와, 바다에 둘러 세웠죠.', None)]),
  dict(chap='반전  마지막 바다', here=3, loc='mareterra', attrib='마레테라(2023) · 사진 Resilentos · CC BY 3.0' + WC, shots=[('ge', FIT + 'c08_portier2023.jpg', 1.0, 1.12, 0.0, 0.0)],
       note='Designboom · Domus(2025.1) — 6ha, 국토의 약 3%, 2024년 12월 개장', lines=[
    ('2024년 문을 연 마레테라는 6ha, 나라 땅을 3%쯤 늘렸죠.', '이천이십사 년 문을 연 마레테라는 육 헥타르, 나라 땅을 삼 퍼센트쯤 늘렸죠.'),
    ('그런데 정부는 이것이 아마 마지막 바다 넓히기일 거라고 했어요. 환경과 도시 규제가 점점 엄격해졌거든요.', None)]),
  dict(chap='반전  마지막 바다', loc='monaco', attrib=PEX, shots=[('clip', '11957605', 2)], lines=[
    ('위로도, 아래로도, 바다로도 넓혀 온 나라가, 이제 끝에 다다른 거예요.', None),
    ('그럼 그렇게 넓힌 땅에는, 누가 살고 있을까요?', None)]),
  # ── 반전 2: 누가 사나
  dict(chap='반전 2  누가 사는 땅일까', chapter='반전 2  넓힌 땅엔 누가 살까', loc='monaco', attrib=PEX, shots=[('clip', '3960019', 1), ('clip', '39400508', 2)], lines=[
    ('모나코는 세계 부자들이 모여드는 나라로 알려져 있어요.', None),
    ('항구엔 요트가 줄지어 있죠.', None)]),
  dict(chap='반전 2  누가 사는 땅일까', note='모나코 통계청(IMSEE) 2023 인구조사 — 3만 8,367명, 모나코 국민 23.9%(9,179명)', shots=[('anim', 'card', dict(title='모나코에 사는 사람(2023)',
      items=[('3만 8,367명', '전체 주민', 0), ('23.9%', '그중 모나코 국민', 1)],
      src='모나코 통계청(IMSEE) 2023 인구조사'))], lines=[
    ('2023년 주민 3만 8,367명 가운데, 모나코 국민은 23.9%예요.', '이천이십삼 년 주민 삼만 팔천삼백육십칠 명 가운데, 모나코 국민은 이십삼 점 구 퍼센트예요.'),
    ('넷 중 셋은, 다른 나라에서 온 사람들이죠.', None)]),
  # ── INSIGHT
  dict(chap='마무리', chapter='마무리  모나코가 남긴 답', attrib=OSM, note=SELF, shots=[('anim', 'recap', dict(bounds=(7.395, 43.715, 7.455, 43.760), stops=STOPS, far=[],
      layers=[dict(g='db', color='brass', width=1.4, alpha=0.9, fill=0.2)],
      offsets={1: (-1, 0.9), 2: (1, -0.9), 3: (-1, -0.9), 4: (1, 0.9)},
      side=dict(title=('모나코에서 본 것', 0), big=('네 곳', 0), sub=('바위 위 옛 마을 → 마레테라', 0))))], lines=[
    ('이제 처음 질문으로 돌아가 볼게요.', None),
    ('바위 위 옛 마을, 엘리베이터로 오르는 몬테카를로, 바다를 메운 퐁비에유, 그리고 마지막 바다 마레테라까지요.', None)]),
  dict(chap='마무리', loc='monaco', attrib='모나코 전경(2016) · 사진 Diego Delso · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c10_view2016.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('결국 모나코는 옆으로 갈 수 없어서, 위로, 아래로, 바다로 땅을 넓힌 나라였어요.', None),
    ('땅이 모자라면 도시는, 어디로든 길을 내는 거죠.', None)]),
  dict(chap='마무리', note='국가데이터처 2025 인구주택총조사(2026.7.28) — 주택 중 아파트 65.8%', shots=[('anim', 'card', dict(title='한국의 집(2025)',
      items=[('65.8%', '전체 주택 중 아파트', 1), ('2,018만 호', '총주택', 0)],
      src='국가데이터처 2025 인구주택총조사'))], lines=[
    ('그럼 한국은 어떨까요. 2025년 우리나라 주택의 65.8%가 아파트예요.', '그럼 한국은 어떨까요. 이천이십오 년 우리나라 주택의 육십오 점 팔 퍼센트가 아파트예요.'),
    ('우리도 매일 엘리베이터로 집에 가죠. 땅이 모자랄 때, 우리 도시는 다음엔 어디로 넓혀 갈까요?', None)]),
  dict(chap='마무리', end=True, attrib='Natural Earth', note=SELF, shots=[('anim', 'series', SERIES)], lines=[
    ('브동산 세계 도시 이야기는 호치민에서 시작해 뉴욕을 지나, 열네 번째 도시 모나코까지 왔어요.', None),
    ('다음 도시는 반대로 땅이 바다로 가라앉는 도시, 인도네시아의 자카르타예요.', None)]),
]

S1 = [   # A: 엘리베이터 80대
  dict(tag='모나코', attrib=PEX, loc='monaco', shots=[('clip', '11957604', 1)], lines=[
      ('지중해의 작은 나라 모나코는, 산비탈에 붙은 나라예요.', None, '산비탈')]),
  dict(tag='오르내리는 길', loc='casino', shots=[('anim', 'card', dict(title='모나코의 공공 시설', items=[('80대', '공공 엘리베이터', 1), ('37대', '에스컬레이터', 0)],
       src='모나코 관광청'))], lines=[
      ('그래서 공공 엘리베이터가 80대, 에스컬레이터가 37대나 있어요.', '그래서 공공 엘리베이터가 팔십 대, 에스컬레이터가 서른일곱 대나 있어요.', '80대'),
      ('이어 타면 나라 끝에서 끝까지, 걸어서 45분쯤이래요.', '이어 타면 나라 끝에서 끝까지, 걸어서 사십오 분쯤이래요.', '45분')]),
  dict(tag='1904년', attrib='제한 없음 · Bibliothèque de Toul', loc='gare', shots=[('ge', FITS + 'c04b_lift1904.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1904년 사진에도, 기차역 엘리베이터가 보여요.', '천구백사 년 사진에도, 기차역 엘리베이터가 보여요.', '1904년')]),
  dict(tag='엽서 속 엘리베이터', attrib='Public domain', loc='gare', shots=[('ge', FITS + 'c05_lift_postcard.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('엽서에 실릴 만큼 자랑거리였죠.', None, '자랑거리')]),
  dict(tag='위로 자란 도시', attrib='CC BY-SA 4.0 · Nik', loc='casino', shots=[('ge', FITS + 'c11_odeon2022.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('옆으로 넓힐 땅이 없으니, 위아래로 잇는 거예요.', None, '위아래로'),
      ('건물도 절벽에 기대어 위로 올라갔고요.', None, '위로')]),
  dict(tag='모나코', loc='monaco', end=True, shots=[('clip', '12890562', 6)], lines=[('그래도 모자란 땅은 어디서 찾았을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [   # B: 바다를 메워 넓힌 땅
  dict(tag='퐁비에유', attrib='CC0 · Pierre Blaché', loc='fontvieille', shots=[('ge', FITS + 'c09_fontvieille.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('모나코의 이 동네, 원래는 바다였어요.', None, '바다')]),
  dict(tag='1966~1973', loc='fontvieille', shots=[('anim', 'card', dict(title='바다에서 얻은 땅', items=[('22ha', '퐁비에유(1966~1973)', 1), ('40ha', '1907년부터 일곱 번', 0)],
       src='Monaco Now · La Libre'))], lines=[
      ('1966년부터 바다를 메워, 22ha를 얻었죠.', '천구백육십육 년부터 바다를 메워, 이십이 헥타르를 얻었죠.', '22ha'),
      ('1907년부터 모두 40ha예요.', '천구백칠 년부터 모두 사십 헥타르예요.', '40ha')]),
  dict(tag='마레테라', attrib='CC0 · Benoît Prieur', loc='mareterra', shots=[('ge', FITS + 'c07_portier2021.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('2024년엔 마레테라 6ha가 생겼어요.', '이천이십사 년엔 마레테라 육 헥타르가 생겼어요.', '6ha'),
      ('마르세유에서 끌어온 콘크리트 상자로 바다를 둘렀죠.', None, '콘크리트')]),
  dict(tag='국토 3%', attrib='CC BY 3.0 · Resilentos', loc='mareterra', shots=[('ge', FITS + 'c08_portier2023.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('나라 땅이 3%쯤 늘어난 거죠.', '나라 땅이 삼 퍼센트쯤 늘어난 거죠.', '3%')]),
  dict(tag='마지막 바다', attrib=PEX, loc='monaco', shots=[('clip', '39497373', 3)], lines=[
      ('하지만 환경 규제로, 아마 이게 마지막 바다 넓히기래요.', None, '마지막')]),
  dict(tag='모나코', loc='monaco', end=True, shots=[('clip', '11957603', 6)], lines=[('바다까지 넓힌 나라의 이야기, 본편에서 이어져요.', None, '본편')]),
]
S3 = [   # C: 여의도보다 작은 나라 — 한국 비교
  dict(tag='모나코', attrib=PEX, loc='monaco', shots=[('clip', '20411783', 1)], lines=[
      ('지중해 바닷가, 산비탈에 붙은 작은 나라 모나코.', None, '작은'),
      ('나라 전체가 2.08㎢예요.', '나라 전체가 이 점 영팔 제곱킬로미터예요.', '2.08㎢')]),
  dict(tag='여의도보다 작다', loc='monaco', shots=[('anim', 'card', dict(title='모나코와 여의도', items=[('2.08㎢', '모나코 전체', 1), ('2.9㎢', '서울 여의도', 0)],
       src='In Situ · 한국민족문화대백과'))], lines=[
      ('서울 여의도 2.9㎢보다도 작죠.', '서울 여의도 이 점 구 제곱킬로미터보다도 작죠.', '여의도')]),
  dict(tag='3만 8천 명', attrib='CC BY-SA 4.0 · Diego Delso', loc='monaco', shots=[('ge', FITS + 'c10_view2016.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('이 땅에 3만 8천 명쯤이 살아요.', '이 땅에 삼만 팔천 명쯤이 살아요.', '3만 8천 명'),
      ('모나코 국민은 그중 넷에 하나꼴이고요.', None, '넷에 하나')]),
  dict(tag='위로 사는 나라', attrib=PEX, loc='monaco', shots=[('clip', '3960019', 4)], lines=[
      ('그래서 위로, 바다로 땅을 넓혔죠.', None, '위로'),
      ('공공 엘리베이터만 80대가 오르내리는 나라예요.', '공공 엘리베이터만 팔십 대가 오르내리는 나라예요.', '80대')]),
  dict(tag='한국은?', loc='monaco', shots=[('anim', 'card', dict(title='한국의 집(2025)', items=[('65.8%', '주택 중 아파트', 1)],
       src='국가데이터처 2025 인구주택총조사'))], lines=[
      ('한국도 주택의 65.8%가 아파트예요.', '한국도 주택의 육십오 점 팔 퍼센트가 아파트예요.', '65.8%')]),
  dict(tag='모나코', loc='monaco', end=True, shots=[('clip', '11957605', 6)], lines=[('우리 도시는 다음엔 어디로 넓혀 갈까요?', None, '어디로')]),
]

TAGS = ['모나코', '세계 도시 이야기', '도시의 비밀', '몬테카를로', '퐁비에유', '마레테라', '간척', '공공 엘리베이터', '여의도',
        '도시이야기', '브동산']

SOURCES = [
    ('Alain Bottaro, 「Monaco\'s public stairways」(In Situ) — 길이 3.4km, 폭 350~1,140m, 면적 2.08㎢', 'https://journals.openedition.org/insitu/49638'),
    ('한국민족문화대백과 「여의도」 — 면적 2.9㎢', 'https://encykorea.aks.ac.kr/Article/E0036448'),
    ('모나코 통계청(IMSEE) 2023 인구조사 — 3만 8,367명, 모나코 국민 23.9%', 'https://www.monacostatistics.mc/switchlanguage/to/imsee_eng/Population-and-employment/Population-census'),
    ('Monaco Tribune(2024.7) — 모나코 국민 9,179명(23.9%)', 'https://monaco-tribune.com/en/2024/07/how-many-people-live-in-monaco'),
    ('모나코 관광청 — 공공 엘리베이터 80대, 에스컬레이터 37대, 무빙워크 8대', 'https://cvb.visitmonaco.com/en/our-commitments/soft-mobility-in-monaco'),
    ('모나코 정부(Monaco Malin) — 엘리베이터 79대, 에스컬레이터 35대, 무빙워크 8대', 'https://monservicepublic.gouv.mc/en/themes/transport-and-mobility/access-traffic-and-parking/getting-around/how-to-get-about-on-foot-in-the-principality'),
    ('La Libre(2024.12.4) — 1907년부터 일곱 번 바다에서 40ha', 'https://www.lalibre.be/international/europe/2024/12/04/monaco-elargit-son-territoire-en-grignotant-six-hectares-sur-la-mer-54R345QJJ5BCBAEB7VZHBN5E4A/'),
    ('Monaco Now — 퐁비에유 22ha 이상, 1966~1973', 'https://monaconow.com/?p=8329'),
    ('Designboom(2024.12) — 마레테라 6ha, 국토 약 3%, 2024년 12월 개장', 'https://www.designboom.com/architecture/mareterra-ecodistrict-monaco-renzo-piano-valode-pistre-land-reclamation-12-05-2024/'),
    ('Domus(2025.1) — 마레테라는 환경·도시 규제 때문에 아마 마지막 바다 확장', 'https://domusweb.it/en/architecture/gallery/2025/01/07/monte-carlo-mareterra-artificial-peninsula-renzo-piano-tadao-ando.html'),
    ('Hello Monaco — 엘리베이터·에스컬레이터를 이어 타면 동쪽 끝에서 서쪽 끝까지 걸어서 약 45분', 'https://www.hellomonaco.com/sightseeing/facts-about-monaco/did-you-know-about-monacos-extensive-and-unique-pedestrian-network/'),
    ('Europe Diplomatic — 마레테라 둘레 콘크리트 케이슨, 마르세유에서 배로 끌어옴(2019)', 'https://europe-diplomatic.eu/society/mareterra-a-majestic-island-out-of-the-sea/'),
    ('뉴스1(2026.7.28) — 국가데이터처 2025 인구주택총조사, 아파트 비중 65.8%, 총주택 2,018만 호', 'https://www.news1.kr/amp/economy/trend/6241227'),
]
