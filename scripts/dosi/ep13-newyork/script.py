import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 — 도시의 비밀 No.013 (CITY-013-NEWYORK)
뉴욕 빌딩은 왜 위로 갈수록 계단처럼 좁아질까. 가로 본편(LONG) + 쇼츠 3편(S1·S2·S3).
2026.12.1 Paul 승인: 질문 사슬 · 여성 목소리(선희) · 역사 장면은 기록사진만(AI 재현 없음).
6단: Hook(지난 편 바르셀로나 → 모서리를 자르지 않은 바둑판 → 계단처럼 좁아지는 빌딩) → Context(크기·항로)
     → Origin(1811 바둑판: 반듯한 집이 가장 싸다) → 숨은 비밀 1(좁고 비싼 땅 → 위로, 1915 에퀴터블 빌딩의 그림자 약 7에이커)
     → 숨은 비밀 2(1916 첫 조닝: 올라갈수록 물러나라 → 계단 모양, 1931 엠파이어 스테이트) → 반전(높이 대신 바닥 면적 — 공중권을 사서 435m 연필 빌딩)
     → 반전 2(그림자가 돌아왔다 — 센트럴파크) → 시사점(서울 일조권 정북 사선제한) → 시리즈 여정(다음 모나코).
위성 화면은 Mapbox(© Mapbox © Maxar). 사이트 글에는 위성 이미지를 넣지 않는다.
"""
PH = '/home/claude/media/photos_ny/'
CM = PH + 'cm/'
FIT = PH + 'fit/'
FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_ny/'
MBA = '위성 © Mapbox © Maxar'
MM = (-74.03, 40.70, -73.93, 40.80)
STOPS = [('equitable', '로어 맨해튼(에퀴터블 빌딩)'), ('esb', '미드타운(엠파이어 스테이트)'), ('w57', '57번가'), ('cpark', '센트럴파크')]
EP = dict(
    voice='ko-KR-SunHiNeural',
    question_key='계단',
    story=['바르셀로나는 차를 위해 자른 모서리가 광장이 된 도시였다. 그럼 모서리를 자르지 않은 바둑판은? → 뉴욕 빌딩은 왜 위로 갈수록 계단처럼 좁아질까? (엠파이어 스테이트 빌딩도 층층이 물러난다)',
           '→ 시작은 1811년 바둑판: 155개 거리 × 12개 대로, "반듯하고 직각인 집이 가장 싸게 짓는다" → 땅을 네모로 잘라 팔았다 → 좁고 비싼 땅에선 어디로 지을까?',
           '→ 위로: 1913년 울워스, 1915년 에퀴터블 빌딩(약 164m) → 그림자가 약 7에이커(2.8ha)를 덮었다 → 거리의 햇빛은 누가 지킬까?',
           '→ 1916년 미국 첫 종합 조닝: 높이 올라갈수록 길에서 물러나라 → 그래서 계단 모양(부분 답), 1931년 엠파이어 스테이트 → 그럼 지금 빌딩은 왜 계단이 아닐까?',
           '→ 반전: 1961년 새 조닝 — 높이 대신 바닥 면적을 제한 → 옆 건물의 남은 바닥 면적(공중권)을 사서 위로 → 435m, 폭 대 높이 1:24 연필 빌딩',
           '→ 반전 2: 그림자가 돌아왔다 — 57번가 초고층의 그림자가 센트럴파크로 약 1.2km',
           '답: 계단은 거리에 햇빛을 남기려는 규칙이 깎아 낸 모양 — 뉴욕은 하늘을 규칙으로 나누고 사고파는 도시 → 서울 일조권 정북 사선제한(10m 이하 1.5m, 초과 높이의 1/2) → 다음 편은 하늘도 바다도 땅으로 쓰는 나라, 모나코'],
    no=13, city='뉴욕', country='미국', slug='newyork', key='ny', series_id='CITY-013-NEWYORK',
    title='뉴욕 빌딩은 왜 위로 갈수록 계단처럼 좁아질까', subtitle='거리의 햇빛을 지키려고 하늘을 깎은 도시',
    yt_title='뉴욕 빌딩은 왜 위로 갈수록 계단처럼 좁아질까 | 뉴욕(미국) · 세계 도시 이야기',
    title_options=['뉴욕 빌딩은 왜 위로 갈수록 계단처럼 좁아질까 (추천)', '그림자 하나가 만든 법, 뉴욕 계단 빌딩의 비밀', '하늘을 사고파는 도시, 뉴욕 공중권 이야기',
                   '높이 435m 폭 18m, 뉴욕 연필 빌딩은 어떻게 섰을까', '1811년 바둑판에서 시작된 뉴욕 스카이라인'],
    shorts={'S1': ('위로 갈수록', '계단처럼'), 'S2': ('빌딩 하나의 그림자', '법이 되다'), 'S3': ('하늘을 사서', '올린 빌딩')},
    shorts_title={'S1': '뉴욕 빌딩은 왜 위로 갈수록 계단처럼 좁아질까 | 뉴욕(미국) · 세계 도시 이야기',
                  'S2': '빌딩 하나의 그림자가 법을 바꿨다고? | 뉴욕(미국) · 세계 도시 이야기',
                  'S3': '하늘을 사서 435m를 올렸다, 뉴욕 연필 빌딩 | 뉴욕(미국) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_ny/', geo='/home/claude/brond/scripts/dosi/ep13-newyork/geo.json',
    work='/home/claude/work/ep13/', center=(-73.97, 40.76),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'],
    minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'newyork-dosi-13-youtube', 'S1': 'newyork-dosi-13-shorts-setback', 'S2': 'newyork-dosi-13-shorts-shadow',
           'S3': 'newyork-dosi-13-shorts-airrights'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(공개 도메인 기록사진 · Percival Kestreltail)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/newyork-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)',
                   'John Randel(1811, 1821 출판), 「Commissioners\' Plan of 1811」 · Public domain · Wikimedia Commons',
                   '에퀴터블 빌딩(1915) · Public domain(미국 의회도서관) · Wikimedia Commons',
                   'Commission on Building Districts(1916), 「Examples of set back zoning」 · Public domain · Wikimedia Commons',
                   'Lewis Hine(1930~1931), 엠파이어 스테이트 빌딩 공사 · Public domain(NARA) · Wikimedia Commons',
                   '뉴욕항 항공사진(1932) · Public domain(NARA) · Wikimedia Commons',
                   'Irving Underhill(1913), 울워스 빌딩에서 본 뉴욕 · Public domain · Wikimedia Commons',
                   'Percival Kestreltail(2023), 「111 West 57th Street from Top of the Rock」 · CC BY-SA 4.0 · Wikimedia Commons'],
    yt_intro='뉴욕의 오래된 빌딩들은 위로 갈수록 계단처럼 좁아져요. 1811년 맨해튼에 그은 바둑판, 1915년 약 7에이커를 그늘로 덮은 에퀴터블 빌딩, 그리고 1916년 미국 첫 종합 조닝까지 — 계단 모양은 거리에 햇빛을 남기려는 규칙이 깎아 낸 모양이었어요. 그런데 지금은 남의 하늘을 사서 435m 연필 빌딩을 올리고, 그 그림자가 센트럴파크로 다시 드리워요. 뉴욕 빌딩은 왜 위로 갈수록 계단처럼 좁아질까, 질문을 따라가 봤어요.',
    shorts_desc={'S1': '엠파이어 스테이트 빌딩처럼 뉴욕의 옛 빌딩은 위로 갈수록 계단처럼 좁아져요. 1916년 뉴욕이 만든 미국 첫 종합 조닝이 높이 올라갈수록 길에서 물러나도록 했기 때문이에요. 거리에 햇빛과 바람이 들게 하려는 규칙이었죠.\n출처: Wikipedia 「1916 Zoning Resolution」, Structurae',
                 'S2': '1915년 로어 맨해튼에 선 에퀴터블 빌딩(약 164m)은 약 7에이커(2.8ha)를 그늘로 덮었어요. 이 그림자가 이듬해 1916년 뉴욕의 첫 조닝 결의를 끌어냈죠. 바닥 면적은 땅의 12배까지로 묶였어요(에퀴터블은 30배).\n출처: AIA New York, Structurae, American Heritage',
                 'S3': '111 웨스트 57번가 빌딩은 높이 435m, 폭 대 높이가 1:24예요. 옆 스타인웨이 홀의 남은 공중권을 사서 올렸죠. 한국은 주거지역에서 정북 방향 대지 경계로부터 높이 10m 이하 부분은 1.5m 이상, 10m 넘는 부분은 높이의 절반 이상 띄워야 해요(건축법 시행령 제86조, 2023.9.12 개정).\n출처: CTBUH, Architizer, 국가법령정보'},
    thumbs=dict(LONG=dict(img=CM + 'px_esb.jpg', cx=0.5, lines=['뉴욕 빌딩은 왜', '위로 갈수록', '계단처럼 좁아질까'], sub='1916년 ', accent='첫 조닝', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'c02_equitable1915.jpg', cx=0.5, lines=['빌딩 하나의', '그림자가', '법이 되다'], sub='그림자 ', accent='약 7에이커', credit='사진 Wikimedia Commons · Public domain'),
                LONG_C=dict(img=CM + 'c08_111w57.jpg', cx=0.5, lines=['하늘을 사서', '올린', '연필 빌딩'], sub='높이 ', accent='435m', credit='사진 Percival Kestreltail · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=CM + 'px_esb.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='1916', small='계단 빌딩이 시작된 해'),
                S2=dict(kind='photo', img=CM + 'c02_equitable1915.jpg', credit='사진 Wikimedia Commons · Public domain', cx=0.5, cy=0.4, big='7에이커', small='빌딩 하나의 그림자'),
                S3=dict(kind='photo', img=CM + 'c08_111w57.jpg', credit='사진 Percival Kestreltail · CC BY-SA 4.0', cx=0.5, cy=0.3, big='1:24', small='하늘을 사서 올린 빌딩')),
)
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'

GRID = ('anim', 'map', dict(bounds=(-74.05, 40.69, -73.90, 40.82), city_land=True,
    layers=[dict(g='db', color='brass', width=2.0, alpha=1.0, fill=0.14, at=0)],
    markers=[dict(p='equitable', label='로어 맨해튼(옛 길)', at=0, color='ink', r=8, off=(-1, 0.9), anchor='rm', lcolor='ink', size=24),
             dict(p='esb', label='1811년 바둑판이 시작된 곳 위로', at=1, color='brass', r=8, off=(1, -0.9), anchor='lm', lcolor='ink', size=24)],
    texts=[dict(s='허드슨강', p=(-74.03, 40.76), at=0, size=24, color='soft', alpha=0.8), dict(s='이스트강', p=(-73.955, 40.735), at=0, size=24, color='soft', alpha=0.8)],
    side=dict(title=('1811년 계획', 0), big=('155 × 12', 0), sub=('거리 155개 · 대로 12개', 0), sub2=('모서리를 자르지 않은 네모', 1))))

_SER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series', '')
SERIES = dict(bounds=(-180, -45, 182, 66), title='브동산 세계 도시 이야기', sub='지금까지 열세 도시 · 다음은 No.014', tw=165,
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
         dict(no=13, name='뉴욕', lon=-74.0, lat=40.71, thumb=_SER + 'ep13.jpg', off=(1.1, -0.9))],
    next=dict(no=14, name='모나코', country='모나코', lon=7.42, lat=43.74, off=(-1.3, -0.6)))

LONG = [
  # ── HOOK
  dict(chap='오프닝', loc='newyork', title=True, shots=[('clip', '37493550', 0)], lines=[
    ('바르셀로나는 차를 위해 자른 모서리가, 사람의 광장이 된 도시였죠.', None),
    ('그럼 모서리를 자르지 않은 바둑판 도시는, 어떻게 자랐을까요?', None)]),
  dict(chap='오프닝', loc='esb', attrib=PEX, shots=[('clip', '5828446', 1)], lines=[
    ('뉴욕 맨해튼의 엠파이어 스테이트 빌딩을 보면, 위로 갈수록 층층이 안으로 물러나요.', None),
    ('옛 빌딩 상당수가 이렇게, 계단 모양이에요.', None)]),
  dict(chap='오프닝', loc='esb', attrib=PEX, shots=[('clip', '39542621', 0), ('clip', '12728188', 4)], lines=[
    ('뉴욕 빌딩은 왜, 위로 갈수록 계단처럼 좁아질까요?', None)]),
  # ── CONTEXT
  dict(chap='오프닝', chapter='01  얼마나 큰 섬일까', note='미국 인구조사국(2020) — 맨해튼 육지 22.66제곱마일(약 58.7㎢), 169만 4,251명 · 서울 605㎢', shots=[('anim', 'card', dict(title='맨해튼',
      items=[('약 59㎢', '육지 면적 · 서울의 약 10분의 1', 0), ('169만 명', '사는 사람(2020)', 1)],
      src='미국 인구조사국(2020)'))], lines=[
    ('먼저 크기부터 볼게요. 맨해튼 섬은 육지가 59㎢쯤, 서울의 10분의 1쯤이에요.', '먼저 크기부터 볼게요. 맨해튼 섬은 육지가 오십구 제곱킬로미터쯤, 서울의 십분의 일쯤이에요.'),
    ('그 좁은 섬에 169만 명이 살아요.', '그 좁은 섬에 백육십구만 명이 살아요.')]),
  dict(chap='오프닝', chapter='02  어디에 있을까', attrib=OSM, shots=[('anim', 'flight', dict(
      bounds=(110.0, 15.0, 300.0, 62.0), via=[], dest='jfk360', dest_label='뉴욕',
      side=dict(title=('인천 → 뉴욕', 0), big=('약 14시간', 0), sub=('직선거리 약 11,000km', 0), sub2=('미국 동부', 0))))], lines=[
    ('그리고 인천에서 직항으로 14시간쯤, 직선으로 11,000km쯤 떨어진 미국 동부의 도시예요.', '그리고 인천에서 직항으로 열네 시간쯤, 직선으로 만천 킬로미터쯤 떨어진 미국 동부의 도시예요.'),
    ('계단 빌딩의 비밀은, 이 섬에 그은 바둑판에서 시작해요.', None)]),
  # ── ORIGIN: 1811 바둑판
  dict(chap='1  네모로 자른 섬', chapter='1 / 6  왜 섬 전체를 바둑판으로 그었을까', attrib='「Commissioners\' Plan of 1811」(1821 출판) · Public domain' + WC,
       shots=[('ge', FIT + 'c01_plan1811.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='1811', t2='맨해튼 바둑판 계획'), note='뉴욕시립박물관 「The Greatest Grid」 · NYPL', lines=[
    ('먼저 1811년 이야기예요. 뉴욕은 아직 비어 있던 섬 위쪽 전체에, 바둑판을 그었어요.', '먼저 천팔백십일 년 이야기예요. 뉴욕은 아직 비어 있던 섬 위쪽 전체에, 바둑판을 그었어요.'),
    ('번호를 붙인 거리 155개와, 남북으로 달리는 대로 12개였죠.', '번호를 붙인 거리 백오십오 개와, 남북으로 달리는 대로 열두 개였죠.')]),
  dict(chap='1  네모로 자른 섬', attrib=OSM, note=SELF + ' · 뉴욕시립박물관 「The Greatest Grid」', shots=[GRID], lines=[
    ('계획을 만든 위원들은 이렇게 적었어요. 반듯하고 직각인 집이, 가장 싸게 짓고 살기 편하다고요.', None),
    ('그래서 바르셀로나와 달리, 모서리를 자르지 않았어요. 땅을 네모로 잘라 팔기 좋게 한 거죠.', None)]),
  dict(chap='1  네모로 자른 섬', here=1, loc='esb', attrib=MBA, shots=[('ge', MB + 'm2_grid.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
    ('지금 하늘에서 봐도, 섬은 네모 블록으로 빽빽해요.', None),
    ('그럼 좁고 비싼 네모 땅에서는, 어디로 지어야 할까요?', None)]),
  # ── 숨은 비밀 1: 위로 — 에퀴터블 빌딩의 그림자
  dict(chap='2  위로 쌓은 땅', chapter='2 / 6  빌딩 하나가 무엇을 가렸을까', here=0, loc='woolworth', attrib='울워스 빌딩에서 본 뉴욕(1913) · 사진 Irving Underhill · Public domain' + WC,
       shots=[('ge', FIT + 'c07_woolworth1913.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=0, t1='1913', t2='울워스 빌딩에서 본 뉴욕'), lines=[
    ('답은 위로였어요. 1913년 무렵 로어 맨해튼은, 이미 빌딩 숲이 됐죠.', '답은 위로였어요. 천구백십삼 년 무렵 로어 맨해튼은, 이미 빌딩 숲이 됐죠.')]),
  dict(chap='2  위로 쌓은 땅', here=0, loc='equitable', attrib='에퀴터블 빌딩(1915) · Public domain(미국 의회도서관)' + WC, shots=[('ge', FIT + 'c02_equitable1915.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='1915', t2='에퀴터블 빌딩'), note='AIA New York · Structurae — 높이 538피트(약 164m), 그림자 약 7에이커(약 2.8ha)', lines=[
    ('그리고 1915년, 에퀴터블 빌딩이 섰어요. 높이 164m쯤, 그때 세상에서 가장 큰 사무실 빌딩이었죠.', '그리고 천구백십오 년, 에퀴터블 빌딩이 섰어요. 높이 백육십사 미터쯤, 그때 세상에서 가장 큰 사무실 빌딩이었죠.'),
    ('그런데 이 빌딩 하나가, 약 7에이커를 그늘로 덮었어요.', '그런데 이 빌딩 하나가, 약 칠 에이커를 그늘로 덮었어요.')]),
  dict(chap='2  위로 쌓은 땅', note='AIA New York · Structurae · American Heritage', shots=[('anim', 'card', dict(title='에퀴터블 빌딩(1915)',
      items=[('약 164m', '높이(538피트)', 0), ('약 7에이커', '그늘이 덮은 땅(약 2.8ha)', 1), ('30배', '땅 면적 대비 바닥 면적', 0)],
      src='AIA New York · Structurae · American Heritage'))], lines=[
    ('2.8ha쯤, 축구장 네 개쯤 되는 땅이죠. 바닥 면적은 땅의 30배나 됐어요.', '이 점 팔 헥타르쯤, 축구장 네 개쯤 되는 땅이죠. 바닥 면적은 땅의 삼십 배나 됐어요.'),
    ('옆 건물들은 햇빛을 잃고, 값도 떨어졌죠. 그럼 거리의 햇빛은, 누가 지켜야 할까요?', None)]),
  # ── 숨은 비밀 2: 1916 조닝 → 계단
  dict(chap='3  햇빛을 지키는 규칙', chapter='3 / 6  거리의 햇빛은 누가 지킬까', attrib='「Examples of set back zoning」(1916) · Public domain' + WC, shots=[('ge', FIT + 'c03_zoning1916.jpg', 1.0, 1.1, 0.0, 0.0)],
       caption=dict(line=0, t1='1916', t2='미국 첫 종합 조닝'), note='Wikipedia 「1916 Zoning Resolution」 · MCNY', lines=[
    ('답은 법이었어요. 1916년, 뉴욕은 미국 최초의 종합 조닝 규칙을 만들었어요.', '답은 법이었어요. 천구백십육 년, 뉴욕은 미국 최초의 종합 조닝 규칙을 만들었어요.'),
    ('높이 올라갈수록, 건물이 길에서 물러나야 한다는 규칙이었죠.', None)]),
  dict(chap='3  햇빛을 지키는 규칙', note='American Heritage — 바닥 면적은 땅의 12배까지(에퀴터블은 30배)', shots=[('anim', 'card', dict(title='1916년 조닝이 정한 것',
      items=[('물러나기', '높이 올라갈수록 길에서 뒤로', 1), ('12배', '바닥 면적 한도(땅 면적 대비)', 0)],
      src='Wikipedia · American Heritage'))], lines=[
    ('그래서 빌딩은 한 단 올라갈 때마다, 안으로 한 걸음씩 물러났어요.', None),
    ('계단 모양은, 거리에 햇빛과 바람이 들게 하려고 깎아 낸 모양이었던 거예요.', None)]),
  dict(chap='3  햇빛을 지키는 규칙', here=1, loc='esb', attrib='엠파이어 스테이트 빌딩 공사(1930) · 사진 Lewis Hine · Public domain(NARA)' + WC,
       shots=[('ge', FIT + 'c05_hine_esb.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=0, t1='1930~1931', t2='엠파이어 스테이트 빌딩 공사'), lines=[
    ('1931년에 완공된 엠파이어 스테이트 빌딩도, 이 규칙을 따라 계단처럼 올라갔죠.', '천구백삼십일 년에 완공된 엠파이어 스테이트 빌딩도, 이 규칙을 따라 계단처럼 올라갔죠.')]),
  dict(chap='3  햇빛을 지키는 규칙', here=1, loc='esb', attrib=PEX, shots=[('clip', '6755997', 2), ('clip', '35305477', 3)], lines=[
    ('그렇게 뉴욕의 스카이라인은, 층층이 물러난 계단으로 채워졌어요.', None),
    ('그런데 요즘 새로 올라가는 빌딩은, 왜 계단이 아닐까요?', None)]),
  # ── 반전: 하늘을 사고판다
  dict(chap='반전  하늘을 사고파는 도시', chapter='반전  요즘 빌딩은 왜 계단이 아닐까', here=2, loc='w57', attrib=PEX, shots=[('clip', '4954316', 6), ('clip', '5827628', 1)], lines=[
    ('1961년, 뉴욕은 새 조닝으로 바꿨어요. 높이보다 바닥 면적을 따지는 규칙이었죠.', '천구백육십일 년, 뉴욕은 새 조닝으로 바꿨어요. 높이보다 바닥 면적을 따지는 규칙이었죠.'),
    ('그러자 옆 건물이 쓰지 않은 바닥 면적, 공중권을 사서 위로 올리는 길이 열렸어요.', None)]),
  dict(chap='반전  하늘을 사고파는 도시', here=2, loc='w57', attrib='111 웨스트 57번가(2023) · 사진 Percival Kestreltail · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c08_111w57.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='435m', t2='111 웨스트 57번가'), note='CTBUH · Architizer — 높이 435m, 폭 대 높이 약 1:24, 스타인웨이 홀 공중권', lines=[
    ('57번가의 이 빌딩은 높이가 435m인데, 폭 대 높이가 1대 24예요. 세상에서 가장 가는 초고층이죠.', '오십칠 번가의 이 빌딩은 높이가 사백삼십오 미터인데, 폭 대 높이가 일 대 이십사예요. 세상에서 가장 가는 초고층이죠.'),
    ('바로 옆 스타인웨이 홀의 공중권을 사서, 이렇게 올렸어요.', None)]),
  dict(chap='반전  하늘을 사고파는 도시', here=2, loc='w57', attrib=MBA, shots=[('ge', MB + 'm6_57th.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
    ('계단으로 깎던 하늘이, 이제는 사고파는 물건이 된 거예요.', None),
    ('그럼 이렇게 높아진 빌딩의 그림자는, 어디로 갈까요?', None)]),
  # ── 반전 2: 그림자가 돌아왔다
  dict(chap='반전 2  그림자가 돌아왔다', chapter='반전 2  그림자는 어디로 갈까', here=3, loc='cpark', attrib=MBA, shots=[('ge', MB + 'm5_cpark.jpg', 1.0, 1.2, 0.0, 0.0)],
       note='뉴욕 시립예술협회(MAS) 「The Accidental Skyline」(2013) · Dezeen(2015)', lines=[
    ('57번가 바로 위에는, 센트럴파크가 있어요.', None),
    ('뉴욕 시립예술협회는 초고층의 긴 그림자가, 공원 남쪽을 덮는다고 경고했어요.', None)]),
  dict(chap='반전 2  그림자가 돌아왔다', note='Dezeen(2015) — 그림자가 공원 안으로 약 4분의 3마일(약 1.2km)', shots=[('anim', 'card', dict(title='센트럴파크로 드리운 그림자',
      items=[('약 1.2km', '공원 안으로 뻗는 그림자', 1), ('1915 → 지금', '같은 문제가 돌아왔다', 0)],
      src='MAS 「The Accidental Skyline」 · Dezeen'))], lines=[
    ('그림자가 공원 안으로 1.2km쯤 뻗는다는 거죠.', '그림자가 공원 안으로 일 점 이 킬로미터쯤 뻗는다는 거죠.'),
    ('1915년 에퀴터블 빌딩의 그림자 문제가, 백 년 만에 돌아온 셈이에요.', '천구백십오 년 에퀴터블 빌딩의 그림자 문제가, 백 년 만에 돌아온 셈이에요.')]),
  # ── INSIGHT
  dict(chap='마무리', chapter='마무리  뉴욕이 남긴 답', attrib=OSM, note=SELF, shots=[('anim', 'recap', dict(bounds=(-74.05, 40.69, -73.90, 40.82), stops=STOPS, far=[],
      layers=[dict(g='db', color='brass', width=1.4, alpha=0.9, fill=0.15)],
      offsets={1: (-1, 0.9), 2: (1, 0.9), 3: (-1, -0.9), 4: (1, -0.9)},
      side=dict(title=('뉴욕에서 본 것', 0), big=('네 곳', 0), sub=('로어 맨해튼 → 센트럴파크', 0))))], lines=[
    ('이제 처음 질문으로 돌아가 볼게요.', None),
    ('그림자를 만든 로어 맨해튼, 계단으로 올라간 엠파이어 스테이트, 하늘을 사서 올린 57번가, 그리고 그늘이 드리운 센트럴파크까지요.', None)]),
  dict(chap='마무리', loc='newyork', attrib=PEX, shots=[('clip', '11422401', 4)], lines=[
    ('결국 뉴욕 빌딩의 계단은, 거리에 햇빛을 남기려는 규칙이 깎아 낸 모양이었어요.', None),
    ('뉴욕은 하늘을 규칙으로 나누고, 사고파는 도시예요.', None)]),
  dict(chap='마무리', note='건축법 시행령 제86조(2023.9.12 개정)', shots=[('anim', 'card', dict(title='한국의 일조권(정북 방향)',
      items=[('1.5m', '높이 10m 이하 부분 · 대지 경계에서 띄울 거리', 0), ('높이의 1/2', '10m 넘는 부분 · 띄울 거리', 1)],
      src='건축법 시행령 제86조(2023.9.12 개정)'))], lines=[
    ('그럼 한국은 어떨까요. 우리도 주거지역에선 북쪽 이웃의 햇빛을 위해, 높이 10m가 넘는 부분은 그 높이의 절반만큼 띄워 지어요.', '그럼 한국은 어떨까요. 우리도 주거지역에선 북쪽 이웃의 햇빛을 위해, 높이 십 미터가 넘는 부분은 그 높이의 절반만큼 띄워 지어요.'),
    ('동네 빌라 윗층이 비스듬히 깎인 이유죠. 우리 동네 계단 지붕은, 누구의 햇빛을 지키고 있을까요?', None)]),
  dict(chap='마무리', end=True, attrib='Natural Earth', note=SELF, shots=[('anim', 'series', SERIES)], lines=[
    ('브동산 세계 도시 이야기는 호치민에서 시작해 바르셀로나를 지나, 열세 번째 도시 뉴욕까지 왔어요.', None),
    ('다음 도시는 하늘도 바다도 땅으로 쓰는 나라, 모나코예요.', None)]),
]

S1 = [   # A: 계단 빌딩
  dict(tag='엠파이어 스테이트', attrib=PEX, loc='esb', shots=[('clip', '5828446', 2)], lines=[
      ('뉴욕의 옛 빌딩은, 위로 갈수록 계단처럼 좁아져요.', None, '계단처럼')]),
  dict(tag='왜 계단일까', attrib=PEX, loc='esb', shots=[('clip', '39542621', 1)], lines=[
      ('멋을 부린 게 아니라, 법 때문이에요.', None, '법')]),
  dict(tag='1916년', attrib='Public domain', loc='equitable', shots=[('ge', FITS + 'c03_zoning1916.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1916년, 뉴욕은 미국 첫 종합 조닝을 만들었어요.', '천구백십육 년, 뉴욕은 미국 첫 종합 조닝을 만들었어요.', '1916년')]),
  dict(tag='물러나라', loc='esb', shots=[('anim', 'card', dict(title='1916년 조닝', items=[('물러나기', '높이 올라갈수록 길에서 뒤로', 1), ('12배', '바닥 면적 한도', 0)],
       src='Wikipedia 「1916 Zoning Resolution」'))], lines=[
      ('높이 올라갈수록, 길에서 물러나라는 규칙이었죠.', None, '물러나라'),
      ('한 단 올라갈 때마다, 안으로 한 걸음씩 들어간 거죠.', None, '한 걸음씩')]),
  dict(tag='햇빛과 바람', attrib='Public domain(NARA)', loc='esb', shots=[('ge', FITS + 'c05_hine_esb.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('거리에 햇빛과 바람이 들게 하려고요.', None, '햇빛')]),
  dict(tag='1931년', attrib=PEX, loc='esb', shots=[('clip', '6755997', 4)], lines=[
      ('엠파이어 스테이트 빌딩도 이 규칙대로 층층이 물러났어요.', None, '층층이')]),
  dict(tag='뉴욕', loc='newyork', end=True, shots=[('clip', '37493550', 10)], lines=[('그 규칙이 생긴 사연, 본편에서 이어져요.', None, '본편')]),
]
S2 = [   # B: 그림자 하나가 법이 되다
  dict(tag='1915년', attrib='Public domain', loc='equitable', shots=[('ge', FITS + 'c02_equitable1915.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1915년, 뉴욕에 에퀴터블 빌딩이 섰어요.', '천구백십오 년, 뉴욕에 에퀴터블 빌딩이 섰어요.', '에퀴터블')]),
  dict(tag='그림자', loc='equitable', shots=[('anim', 'card', dict(title='에퀴터블 빌딩', items=[('약 164m', '높이', 0), ('약 7에이커', '그늘이 덮은 땅', 1)],
       src='AIA New York · Structurae'))], lines=[
      ('이 빌딩 하나가, 약 7에이커를 그늘로 덮었어요.', '이 빌딩 하나가, 약 칠 에이커를 그늘로 덮었어요.', '7에이커')]),
  dict(tag='축구장 네 개', attrib='Public domain', loc='woolworth', shots=[('ge', FITS + 'c07_woolworth1913.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('축구장 네 개쯤 되는 땅이, 햇빛을 잃은 거죠.', None, '햇빛'),
      ('바닥 면적은 땅의 30배나 됐고요.', '바닥 면적은 땅의 삼십 배나 됐고요.', '30배')]),
  dict(tag='1916년', attrib='Public domain', loc='equitable', shots=[('ge', FITS + 'c03_zoning1916.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('이듬해 1916년, 뉴욕은 높이 올라갈수록 물러나라는 법을 만들었어요.', '이듬해 천구백십육 년, 뉴욕은 높이 올라갈수록 물러나라는 법을 만들었어요.', '물러나라')]),
  dict(tag='계단 빌딩', attrib=PEX, loc='esb', shots=[('clip', '35305477', 2)], lines=[
      ('그래서 뉴욕엔 계단 빌딩이 가득해졌죠.', None, '계단'),
      ('빌딩 하나의 그림자가, 도시 전체의 모양을 바꾼 거예요.', None, '그림자')]),
  dict(tag='뉴욕', loc='newyork', end=True, shots=[('clip', '11422401', 8)], lines=[('그 그림자가 돌아온 이야기, 본편에서 이어져요.', None, '본편')]),
]
S3 = [   # C: 하늘을 사서 올린 빌딩 — 반전·한국 비교
  dict(tag='57번가', attrib=PEX, loc='w57', shots=[('clip', '5827628', 2)], lines=[
      ('뉴욕 57번가에는, 연필처럼 가는 초고층이 있어요.', None, '연필처럼')]),
  dict(tag='435m', attrib='CC BY-SA 4.0 · Percival Kestreltail', loc='w57', shots=[('ge', FITS + 'c08_111w57.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
      ('높이 435m에, 폭 대 높이가 1대 24예요.', '높이 사백삼십오 미터에, 폭 대 높이가 일 대 이십사예요.', '1대 24')]),
  dict(tag='공중권', attrib=PEX, loc='w57', shots=[('clip', '4954316', 10)], lines=[
      ('옆 건물이 쓰지 않은 하늘, 공중권을 사서 올렸죠.', None, '공중권'),
      ('계단으로 깎던 하늘을, 이제는 사고파는 거예요.', None, '사고파는')]),
  dict(tag='그림자', attrib=MBA, loc='cpark', shots=[('ge', MB + 'm5_cpark.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('그 그림자는 센트럴파크로 1.2km쯤 뻗어요.', '그 그림자는 센트럴파크로 일 점 이 킬로미터쯤 뻗어요.', '1.2km')]),
  dict(tag='한국은?', loc='newyork', shots=[('anim', 'card', dict(title='한국의 일조권', items=[('1.5m', '높이 10m 이하 · 띄울 거리', 0), ('높이의 1/2', '10m 넘는 부분', 1)],
       src='건축법 시행령 제86조'))], lines=[
      ('한국은 북쪽 이웃 햇빛을 위해, 10m 넘는 부분을 높이의 절반만큼 띄워요.', '한국은 북쪽 이웃 햇빛을 위해, 십 미터 넘는 부분을 높이의 절반만큼 띄워요.', '절반')]),
  dict(tag='뉴욕', loc='newyork', end=True, shots=[('clip', '7068551', 2)], lines=[('우리 동네 빌라 지붕이 깎인 이유, 이제 보이시나요?', None, '깎인')]),
]

TAGS = ['뉴욕', '미국', '맨해튼', '세계 도시 이야기', '도시의 비밀', '조닝', '공중권', '엠파이어 스테이트 빌딩', '일조권',
        '초고층', '도시이야기', '브동산']

SOURCES = [
    ('미국 인구조사국 QuickFacts(2020) — 맨해튼(뉴욕 카운티) 육지 22.66제곱마일, 인구 169만 4,251명', 'https://www.census.gov/quickfacts/newyorkcountynewyork'),
    ('서울 면적 605㎢ — 서울특별시 통계', 'https://data.seoul.go.kr/'),
    ('KAYAK — 인천~뉴욕(JFK) 직항 평균 약 14시간', 'https://www.kayak.co.kr/flight-routes/Seoul-Incheon-Intl-ICN/New-York-John-F-Kennedy-Intl-JFK'),
    ('뉴욕시립박물관 「The Greatest Grid」·NYPL — 1811년 계획, 거리 155개, "직각인 집이 가장 싸게 짓고 살기 편하다"', 'https://thegreatestgrid.mcny.org/greatest-grid/making-the-plan/13'),
    ('Oxford University Press 블로그(2022) — 위원들의 설명, 100피트 대로 12개', 'https://blog.oup.com/2022/03/new-york-city-the-grid/'),
    ('AIA New York 「100 Years of Zoning」 — 에퀴터블 빌딩 538피트, 7에이커 그림자', 'https://www.aiany.org/membership/special-projects/article/zoning-100/100-years-of-zoning/'),
    ('Structurae — 에퀴터블 빌딩 그림자 약 7에이커(28,000㎡), 1916년 조닝으로 높이 제한·후퇴 규정', 'https://structurae.net/en/structures/equitable-building-1915-new-york'),
    ('American Heritage — 1916년 조닝 바닥 면적 땅의 12배까지(에퀴터블 30배)', 'https://americanheritage.com/1916-seventy-five-years-ago-1'),
    ('Wikipedia 「1916 Zoning Resolution」 — 미국 첫 도시 전체 조닝, 1961년 새 조닝', 'https://en.wikipedia.org/wiki/1916_Zoning_Resolution'),
    ('CTBUH Skyscraper Center — 111 West 57th Street 높이 435.3m', 'https://www.skyscrapercenter.com/building/111-west-57th-street/14320'),
    ('Architizer — 폭 대 높이 약 1:24, 스타인웨이 홀 공중권 사용', 'https://architizer.com/blog/inspiration/industry/worlds-thinnest-skyscraper-facts/'),
    ('뉴욕 시립예술협회(MAS) 「The Accidental Skyline」(2013) — 초고층 그림자가 센트럴파크 남쪽을 덮음', 'https://www.mas.org/ourwork/accidental-skyline/'),
    ('Dezeen(2015) — 그림자가 공원 안으로 약 4분의 3마일(1.2km)', 'https://www.dezeen.com/2015/11/11/supertall-skinny-skyscrapers-towers-manhattan-new-york-shop-architects-robert-stern-rafaely-vinoly-jean-nouvel-portzamparc-controversy-protest/'),
    ('6sqft — 뉴욕시는 높이가 아니라 바닥 면적(FAR)만 제한', 'https://www.6sqft.com/mas-new-accidental-skyline-report-offers-10-point-plan-to-keep-supertalls-in-check/'),
    ('건축법 시행령 제86조(2023.9.12 개정) — 정북 방향 높이 10m 이하 1.5m, 10m 초과 높이의 1/2 이상', 'https://www.easylaw.go.kr/CSA/template/hwp/csm/1409/1-2-2-6/parsed/content.view.html'),
]
