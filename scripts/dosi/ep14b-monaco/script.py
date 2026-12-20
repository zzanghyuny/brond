import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.014 모나코 — 새 형식(2026.12.18 Paul): 질문 하나를 들고 한 동네를 걷는다.
질문: 땅이 없는 나라는 집을 어디로 늘릴까?
  답 1(라 콘다민): 위로 — 2015년 오데온 타워 49층·170m
  답 2(절벽 엘리베이터): 아래로·위아래로 — 1904년 첫 엘리베이터, 지금 공공 엘리베이터 80대·에스컬레이터 37대, 오데온 타워 땅속 10층
  답 3(퐁비에유·마레테라): 바다로 — 1907년부터 일곱 번 40ha, 퐁비에유 22ha(1966~1973), 마레테라 6ha(2024)
  반전: 마레테라는 아마 마지막 바다 넓히기 — 그리고 넓힌 땅에 사는 사람 중 모나코 국민은 23.9%
  처음 자리로: 라 콘다민 → 한국 주택 65.8%가 아파트(2025)
"""
PH = '/home/claude/media/photos_mc/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_mc/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (7.405, 43.722, 7.445, 43.752)
STOPS = [('gare', '라 콘다민'), ('fontvieille', '퐁비에유'), ('mareterra', '마레테라')]
Q0 = '질문  땅이 없는 나라는 집을 어디로 늘릴까'
Q1 = '답 1  위로'
Q2 = '질문 2  절벽 위아래는 어떻게 이을까'
Q3 = '질문 3  그래도 모자라면'
Q4 = '반전  바다도 끝이 있다'
Q5 = '다시 처음 자리'
SEC_L = [('절벽', (0.10, 0.04), 0), ('좁은 평지', (0.26, 0.66), 0), ('바다', (0.84, 0.75), 0)]

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='땅',
    story=['땅이 없는 나라는 집을 어디로 늘릴까?',
           '→ 답 1: 위로 — 나라 전체가 2.08㎢, 절벽과 바다 사이 좁은 띠라 2015년 오데온 타워는 49층·170m → 절벽 위아래 동네는 어떻게 이을까?',
           '→ 답 2: 아래로·위아래로 — 1904년 첫 엘리베이터, 지금 공공 엘리베이터 80대·에스컬레이터 37대, 오데온 타워는 땅속 10층 → 그래도 모자라면?',
           '→ 답 3: 바다로 — 1907년부터 일곱 번 바다에서 40ha, 퐁비에유 22ha, 2024년 마레테라 6ha',
           '→ 반전: 마레테라는 아마 마지막 바다 넓히기, 그리고 넓힌 땅에 사는 사람 중 모나코 국민은 23.9%',
           '답: 옆으로 갈 수 없는 나라는 위로, 아래로, 바다로 땅을 늘렸다 — 우리도 땅이 귀해 주택의 65.8%가 아파트'],
    no=14, city='모나코', country='모나코', slug='monaco', key='mc', series_id='CITY-014-MONACO',
    title='땅이 없는 나라는 집을 어디로 늘릴까', subtitle='모나코를 걸으며 찾은 세 겹의 답',
    yt_title='땅이 없는 나라는 집을 어디로 늘릴까 | 모나코 · 세계 도시 이야기',
    title_options=['땅이 없는 나라는 집을 어디로 늘릴까 (추천)', '여의도보다 작은 나라의 땅 넓히기', '모나코는 바다에 땅을 만든다',
                   '절벽을 오르는 공공 엘리베이터 80대', '위로, 아래로, 바다로 — 모나코의 집'],
    shorts={'S1': ('여의도보다 작은 나라', '위로 쌓다'), 'S2': ('절벽을 오르는', '엘리베이터 80대'), 'S3': ('바다를 메워', '만든 땅 40ha')},
    shorts_title={'S1': '여의도보다 작은 나라는 위로 쌓았다 | 모나코 · 세계 도시 이야기',
                  'S2': '절벽을 오르는 공공 엘리베이터 80대 | 모나코 · 세계 도시 이야기',
                  'S3': '바다를 메워 만든 땅 40ha | 모나코 · 세계 도시 이야기'},
    px='/home/claude/media/pexels_mc/', geo='/home/claude/brond/scripts/dosi/ep14b-monaco/geo.json',
    work='/home/claude/work/ep14n/', center=(7.4246, 43.7384),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'monaco-land-youtube', 'S1': 'monaco-land-shorts-1', 'S2': 'monaco-land-shorts-2', 'S3': 'monaco-land-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(기록 엽서·CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/monaco-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   '「Ascenseur de la gare, Monte-Carlo」(1904) · 제한 없음(Bibliothèque de Toul) · Wikimedia Commons',
                   'Benoît Prieur(2021), 「Le Portier (chantier) à Monaco」 · CC0 · Wikimedia Commons',
                   'Resilentos(2023), 「Le Portier in 2023」 · CC BY 3.0 · Wikimedia Commons',
                   'Pierre Blaché(2019), 「Monaco Fontvieille」 · CC0 · Wikimedia Commons',
                   'Nik(2022), 「Monaco 2022」 · CC BY-SA 4.0 · Wikimedia Commons'],
    yt_intro='모나코는 나라 전체가 2.08㎢로 여의도보다 작아요. 절벽과 바다 사이 좁은 띠에서, 땅이 없는 나라는 집을 어디로 늘렸을까요? 항구 마을 라 콘다민에서 절벽 엘리베이터, 바다를 메운 퐁비에유와 마레테라까지 걸으며 답을 세 겹으로 찾아봤어요 — 위로, 아래로, 그리고 바다로.',
    shorts_desc={'S1': '모나코는 나라 전체가 2.08㎢, 여의도(2.9㎢)보다 작아요. 옆으로 넓힐 땅이 없어 위로 쌓았죠. 2015년 문을 연 오데온 타워는 49층, 높이 170m예요.\n출처: Alain Bottaro(In Situ), CTBUH',
                 'S2': '절벽 위아래로 나뉜 모나코는 1904년부터 엘리베이터를 놓았고, 지금은 공공 엘리베이터 80대·에스컬레이터 37대·무빙워크 8대가 동네를 이어요. 오데온 타워는 땅속으로도 10층을 팠어요.\n출처: 모나코 관광청, VINCI Construction',
                 'S3': '모나코는 1907년부터 일곱 번 바다를 메워 40ha를 얻었어요. 퐁비에유는 1966~1973년에 22ha, 마레테라는 2024년에 6ha를 더했죠. 마레테라는 아마 마지막 바다 넓히기가 될 거래요.\n출처: La Libre(2024.12.4), Monaco Now, Domus(2025.1)'},
    thumbs=dict(LONG=dict(img=CM + 'pxf_11957605.jpg', cx=0.5, lines=['땅이 없는 나라는', '집을 어디로', '늘릴까'], sub='나라 전체 ', accent='2.08㎢', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'c07_portier2021.jpg', cx=0.5, lines=['바다를 메워', '만든', '나라 땅'], sub='1907년부터 ', accent='40ha', credit='사진 Benoît Prieur · CC0'),
                LONG_C=dict(img=CM + 'c04b_lift1904.jpg', cx=0.5, lines=['절벽을 오르는', '공공', '엘리베이터'], sub='지금 ', accent='80대', credit='엽서 1904년 · 제한 없음(Bibliothèque de Toul)'),
                S1=dict(kind='photo', img=CM + 'pxf_11957605.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='49층', small='땅이 없으면 위로'),
                S2=dict(kind='photo', img=FITS + 'c04b_lift1904.jpg', credit='엽서 1904년 · 제한 없음', cx=0.5, cy=0.5, big='80대', small='절벽을 오르는 엘리베이터'),
                S3=dict(kind='photo', img=FITS + 'c07_portier2021.jpg', credit='사진 Benoît Prieur · CC0', cx=0.5, cy=0.5, big='40ha', small='바다에서 얻은 땅')),
)

ARRIVE = ('anim', 'map', dict(bounds=(7.405, 43.722, 7.445, 43.752), city_land=True,
    markers=[dict(p='gare', label='라 콘다민', at=0, d=0.2, color='brass', r=8, off=(-1, 0), anchor='rm', lcolor='brass', size=28),
             dict(p='odeon', label='오데온 타워', at=0, d=0.7, color='ink', r=7, off=(1, -0.6), lcolor='ink', size=24),
             dict(p='fontvieille', label='퐁비에유', at=0, d=1.2, color='ink', r=7, off=(-1, 0.6), anchor='rm', lcolor='ink', size=24),
             dict(p='mareterra', label='마레테라', at=0, d=1.7, color='ink', r=7, off=(1, 0.6), lcolor='ink', size=24)],
    texts=[dict(s='지중해', p=(7.435, 43.728), at=0, size=26, color='soft', alpha=0.8), dict(s='프랑스', p=(7.415, 43.748), at=0, size=24, color='soft', alpha=0.6)],
    side=dict(title=('모나코', 0), big=('2.08㎢', 0), sub=('여의도(2.9㎢)보다 작은 나라', 0))))

LONG = [
  dict(chap=Q0, loc='gare', title=True, attrib=PEX, shots=[('clip', '11957604', 2), ('clip', '11957605', 3)], lines=[
    ('모나코는 나라 전체가 2.08㎢, 여의도보다 작아요.', '모나코는 나라 전체가 이 점 영팔 제곱킬로미터, 여의도보다 작아요.'),
    ('절벽과 바다 사이 좁은 띠에, 3만 8천여 명이 살죠.', '절벽과 바다 사이 좁은 띠에, 삼만 팔천여 명이 살죠.'),
    ('항구 하나, 바위산 하나, 그리고 절벽. 그게 나라의 전부예요.', None)]),
  dict(chap=Q0, loc='gare', attrib=PEX, shots=[('clip', '20411783', 3)], lines=[
    ('옆으로는 넓힐 땅이 한 뼘도 없는 나라. 집은 어디로 늘렸을까요?', None)]),
  dict(chap=Q0, loc='monaco', attrib=OSM, note=SELF, shots=[ARRIVE], lines=[
    ('답을 찾아 항구 마을 라 콘다민에서 시작해, 절벽을 오르고, 바다를 메운 동네까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='gare', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm6_condamine.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 항구 마을 라 콘다민이에요.', None),
    ('뒤로는 바로 절벽, 앞은 바다예요.', None)]),
  dict(chap=Q1, loc='odeon', attrib='브동산 자체 제작 도식', note='CTBUH Skyscraper Center · VINCI Construction', shots=[('anim', 'section', dict(steps=dict(towers=0), labels=SEC_L,
        side=dict(title=('오데온 타워(2015)', 0), big=('49층', 0), sub=('높이 170m', 0), sub2=('옆으로 못 가면 위로', 1))))], lines=[
    ('그래서 모나코는 위로 쌓았어요. 2015년 문을 연 오데온 타워는 49층, 높이 170m예요.', '그래서 모나코는 위로 쌓았어요. 이천십오년 문을 연 오데온 타워는 사십구 층, 높이 백칠십 미터예요.'),
    ('옆으로 못 가면 위로. 이게 첫 번째 답이에요.', None)]),
  dict(chap=Q1, loc='odeon', attrib='모나코(2022) · 사진 Nik · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c11_odeon2022.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('빌딩들이 절벽에 등을 붙이고, 바다를 향해 층층이 서 있죠.', None),
    ('앞집에 가리지 않고 바다를 보려면, 더 높이 올라갈 수밖에 없었어요.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='gare', attrib=PEX, shots=[('clip', '36086878', 8)], lines=[
    ('그런데 절벽 위아래로 나뉜 동네는, 어떻게 오갈까요?', None)]),
  dict(chap=Q2, loc='gare', attrib='「Ascenseur de la gare, Monte-Carlo」(1904) · 제한 없음(Bibliothèque de Toul)' + WC, shots=[('ge', FIT + 'c04b_lift1904.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='1904년', t2='기차역 엘리베이터'), lines=[
    ('모나코는 1904년부터 절벽에 엘리베이터를 놓았어요.', '모나코는 천구백사년부터 절벽에 엘리베이터를 놓았어요.'),
    ('기차역에서 절벽 위 동네까지, 걸어 오르기 힘든 길을 기계가 대신 오른 거죠.', None)]),
  dict(chap=Q2, loc='gare', attrib='브동산 자체 제작 도식', note='모나코 관광청 · VINCI Construction(오데온 타워 지하 10층)', shots=[('anim', 'section', dict(steps=dict(towers=0, lift=0, under=1), labels=SEC_L,
        side=dict(title=('공공 엘리베이터', 0), big=('80대', 0), sub=('에스컬레이터 37대 · 무빙워크 8대', 0), sub2=('오데온 타워는 땅속 10층', 1))))], lines=[
    ('지금은 공공 엘리베이터 80대와 에스컬레이터 37대가, 절벽 위아래 동네를 잇고 있어요.', '지금은 공공 엘리베이터 팔십 대와 에스컬레이터 삼십칠 대가, 절벽 위아래 동네를 잇고 있어요.'),
    ('오데온 타워도 땅속으로 10층을 팠죠. 위로 모자라면 아래로, 이게 두 번째 답이에요.', '오데온 타워도 땅속으로 열 층을 팠죠. 위로 모자라면 아래로, 이게 두 번째 답이에요.')]),
  dict(chap=Q2, loc='rock', attrib=PEX, shots=[('clip', '3960019', 2)], caption=dict(line=0, t1='약 45분', t2='걸어서 나라 끝에서 끝까지'), lines=[
    ('엘리베이터를 이어 타면, 나라 끝에서 끝까지 걸어서 45분이면 돼요.', '엘리베이터를 이어 타면, 나라 끝에서 끝까지 걸어서 사십오 분이면 돼요.')]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='gare', attrib=PEX, shots=[('clip', '39497373', 2)], lines=[
    ('그래도 땅은 모자랐어요. 그럼 남은 곳은 어디일까요?', None)]),
  dict(chap=Q3, loc='fontvieille', here=1, mm=True, attrib=MBA, shots=[('ge', MB + 'm3_fontvieille.jpg', 1.3, 1.0, 0.0, 0.0)], lines=[
    ('답은 바위산 너머 서쪽, 퐁비에유에 있어요.', None)]),
  dict(chap=Q3, loc='fontvieille', attrib='모나코 퐁비에유(2019) · 사진 Pierre Blaché · CC0' + WC, shots=[('ge', FIT + 'c09_fontvieille.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='22ha', t2='바다에서 얻은 동네(1966~1973)'), lines=[
    ('이 동네는 원래 바다였어요. 1966년부터 7년 동안 바다를 메워, 22ha를 얻었죠.', '이 동네는 원래 바다였어요. 천구백육십육년부터 칠 년 동안 바다를 메워, 이십이 헥타르를 얻었죠.'),
    ('지금은 집과 경기장, 항구가 들어선 어엿한 동네예요.', None)]),
  dict(chap=Q3, loc='fontvieille', attrib='브동산 자체 제작 도식', note='La Libre(2024.12.4) · Monaco Now', shots=[('anim', 'section', dict(steps=dict(towers=0, fill=1), labels=SEC_L,
        side=dict(title=('바다로', 0), big=('40ha', 0), sub=('1907년부터 일곱 번', 0), sub2=('위로, 아래로, 바다로', 1))))], lines=[
    ('모나코는 1907년부터 일곱 번, 바다에서 모두 40ha를 얻었어요.', '모나코는 천구백칠년부터 일곱 번, 바다에서 모두 사십 헥타르를 얻었어요.'),
    ('위로, 아래로, 그리고 바다로. 이게 세 번째 답이에요.', None)]),
  dict(chap=Q3, loc='mareterra', here=2, mm=True, attrib=MBA, shots=[('ge', MB + 'm4_mareterra.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('가장 최근에 생긴 땅은, 동쪽 바닷가 마레테라예요.', None)]),
  dict(chap=Q3, loc='mareterra', attrib='마레테라 공사(2021) · 사진 Benoît Prieur · CC0' + WC, shots=[('ge', FIT + 'c07_portier2021.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='6ha', t2='마레테라(2024년 12월)'), lines=[
    ('콘크리트 상자를 바다에 빙 둘러 세우고 그 안을 채워, 2024년 6ha를 만들었어요.', '콘크리트 상자를 바다에 빙 둘러 세우고 그 안을 채워, 이천이십사년 육 헥타르를 만들었어요.'),
    ('나라 땅의 약 3%가 한 번에 늘어난 거예요.', '나라 땅의 약 삼 퍼센트가 한 번에 늘어난 거예요.')]),
  # 반전
  dict(chap=Q4, loc='mareterra', attrib='마레테라(2023) · 사진 Resilentos · CC BY 3.0' + WC, shots=[('ge', FIT + 'c08_portier2023.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그런데 반전이 있어요. 마레테라는 아마 마지막 바다 넓히기가 될 거래요.', None),
    ('바다 생태계와 도시를 지키는 규칙 때문에, 더는 메우기 어렵거든요.', None)]),
  dict(chap=Q4, loc='monaco', attrib=PEX, note='모나코 통계청(IMSEE) 2023 인구조사', shots=[('clip', '18953493', 6)], caption=dict(line=0, t1='23.9%', t2='사는 사람 중 모나코 국민'), lines=[
    ('그리고 그렇게 넓힌 땅에 사는 사람 중, 모나코 국민은 23.9%뿐이에요.', '그리고 그렇게 넓힌 땅에 사는 사람 중, 모나코 국민은 이십삼 점 구 퍼센트뿐이에요.'),
    ('땅을 늘릴수록, 그 땅은 더 비싸졌죠.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='gare', attrib=PEX, shots=[('clip', '11957603', 3)], lines=[
    ('다시 라 콘다민 항구예요.', None),
    ('모나코는 옆으로 갈 수 없어, 위로, 아래로, 바다로 땅을 늘린 나라였어요.', None),
    ('절벽을 오르는 엘리베이터도, 바다 위 새 동네도, 모두 같은 질문에서 나온 답이었죠.', None)]),
  dict(chap=Q5, loc='monaco', attrib='국가데이터처 2025 인구주택총조사', shots=[('anim', 'card', dict(title='한국의 집(2025)', items=[('65.8%', '주택 중 아파트', 0), ('2,018만 호', '전체 주택', 0)]))], lines=[
    ('우리도 땅이 귀해 위로 쌓았어요. 2025년 우리나라 주택의 65.8%가 아파트예요.', '우리도 땅이 귀해 위로 쌓았어요. 이천이십오년 우리나라 주택의 육십오 점 팔 퍼센트가 아파트예요.'),
    ('모나코에게 바다가 그랬듯, 우리에겐 하늘이 마지막 땅인 셈이죠.', None)]),
  dict(chap=Q5, loc='monaco', end=True, attrib=PEX, shots=[('clip', '9898101', 1)], lines=[
    ('다음 편은 자카르타. 수도는 왜 통째로 이사를 갈까요?', None)]),
]

S1 = [
  dict(tag='모나코', loc='gare', shots=[('clip', '11957604', 2)], lines=[
      ('모나코는 나라 전체가 2.08㎢, 여의도보다 작아요.', '모나코는 나라 전체가 이 점 영팔 제곱킬로미터, 여의도보다 작아요.', '2.08㎢')]),
  dict(tag='절벽과 바다 사이', loc='gare', shots=[('clip', '20411783', 3)], lines=[
      ('옆으로는 넓힐 땅이 없죠.', None, '땅')]),
  dict(tag='오데온 타워', loc='odeon', shots=[('anim', 'section', dict(steps=dict(towers=0), labels=SEC_L, side=dict(title=('오데온 타워', 0), big=('49층', 0))))], lines=[
      ('그래서 위로 쌓았어요. 오데온 타워는 49층, 170m예요.', '그래서 위로 쌓았어요. 오데온 타워는 사십구 층, 백칠십 미터예요.', '49층')]),
  dict(tag='2022년', attrib='CC BY-SA 4.0 · Nik', loc='odeon', shots=[('ge', FITS + 'c11_odeon2022.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='옆으로 못 가면', t2='위로'), lines=[
      ('빌딩들이 절벽에 등을 붙이고 섰죠.', None, '절벽')]),
  dict(tag='모나코', loc='gare', end=True, shots=[('clip', '36086878', 8)], lines=[('절벽 위아래는 어떻게 이을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='1904년', attrib='제한 없음(Bibliothèque de Toul)', loc='gare', shots=[('ge', FITS + 'c04b_lift1904.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('모나코는 1904년부터 절벽에 엘리베이터를 놓았어요.', '모나코는 천구백사년부터 절벽에 엘리베이터를 놓았어요.', '엘리베이터')]),
  dict(tag='공공 엘리베이터', loc='gare', shots=[('anim', 'section', dict(steps=dict(towers=0, lift=0, under=9), labels=SEC_L, side=dict(title=('공공 엘리베이터', 0), big=('80대', 0))))], lines=[
      ('지금은 공공 엘리베이터만 80대예요.', '지금은 공공 엘리베이터만 팔십 대예요.', '80대')]),
  dict(tag='땅속 10층', loc='odeon', shots=[('anim', 'section', dict(steps=dict(towers=0, under=0), labels=SEC_L, side=dict(title=('오데온 타워', 0), big=('땅속 10층', 0))))], lines=[
      ('오데온 타워는 땅속으로도 10층을 팠죠.', '오데온 타워는 땅속으로도 열 층을 팠죠.', '10층')]),
  dict(tag='걸어서 45분', loc='rock', shots=[('clip', '3960019', 2)], sticker=dict(line=0, delay=0.8, t1='엘리베이터로', t2='나라 끝까지 45분'), lines=[
      ('이어 타면 나라 끝까지 걸어서 45분이에요.', '이어 타면 나라 끝까지 걸어서 사십오 분이에요.', '45분')]),
  dict(tag='모나코', loc='gare', end=True, shots=[('clip', '39497373', 2)], lines=[('그래도 모자라면? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='퐁비에유', attrib='CC0 · Pierre Blaché', loc='fontvieille', shots=[('ge', FITS + 'c09_fontvieille.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('이 동네는 원래 바다였어요.', None, '바다')]),
  dict(tag='1907년부터', loc='fontvieille', shots=[('anim', 'section', dict(steps=dict(towers=0, fill=0), labels=SEC_L, side=dict(title=('바다에서 얻은 땅', 0), big=('40ha', 0))))], lines=[
      ('모나코는 1907년부터 바다에서 40ha를 얻었죠.', '모나코는 천구백칠년부터 바다에서 사십 헥타르를 얻었죠.', '40ha')]),
  dict(tag='마레테라 공사', attrib='CC0 · Benoît Prieur', loc='mareterra', shots=[('ge', FITS + 'c07_portier2021.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('2024년엔 콘크리트 상자로 바다를 둘러 6ha를 더했어요.', '이천이십사년엔 콘크리트 상자로 바다를 둘러 육 헥타르를 더했어요.', '6ha')]),
  dict(tag='마레테라', attrib='CC BY 3.0 · Resilentos', loc='mareterra', shots=[('ge', FITS + 'c08_portier2023.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='아마 마지막', t2='바다 넓히기'), lines=[
      ('그런데 아마 이게 마지막이래요.', None, '마지막')]),
  dict(tag='모나코', loc='gare', end=True, shots=[('clip', '11957603', 3)], lines=[('왜 마지막일까요? 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['모나코', '모나코 여행', '오데온 타워', '퐁비에유', '마레테라', '인공섬', '세계 도시 이야기', '도시의 비밀', '엘리베이터', '아파트', '도시이야기', '브동산']

SOURCES = [
    ('Alain Bottaro, 「Monaco\'s public stairways」(In Situ) — 면적 2.08㎢, 길이 3.4km·폭 350~1,140m', 'https://journals.openedition.org/insitu/49638'),
    ('한국민족문화대백과 「여의도」 — 면적 2.9㎢', 'https://encykorea.aks.ac.kr/Article/E0036448'),
    ('모나코 통계청(IMSEE) 2023 인구조사 — 3만 8,367명, 모나코 국민 23.9%', 'https://www.monacostatistics.mc/switchlanguage/to/imsee_eng/Population-and-employment/Population-census'),
    ('CTBUH Skyscraper Center — 오데온 타워 170m·49층(2015)', 'https://www.skyscrapercenter.com/building/wd/2728'),
    ('VINCI Construction — 오데온 타워 지하 주차 10개 층 위에 섬, 2009.11~2015.9 공사', 'https://www.vinci-construction-projets.com/en/?p=6207'),
    ('모나코 관광청 — 공공 엘리베이터 80대, 에스컬레이터 37대, 무빙워크 8대', 'https://cvb.visitmonaco.com/en/our-commitments/soft-mobility-in-monaco'),
    ('Hello Monaco — 엘리베이터·에스컬레이터를 이어 타면 동쪽 끝에서 서쪽 끝까지 걸어서 약 45분', 'https://www.hellomonaco.com/sightseeing/facts-about-monaco/did-you-know-about-monacos-extensive-and-unique-pedestrian-network/'),
    ('La Libre(2024.12.4) — 1907년부터 일곱 번 바다에서 40ha', 'https://www.lalibre.be/international/europe/2024/12/04/monaco-elargit-son-territoire-en-grignotant-six-hectares-sur-la-mer-54R345QJJ5BCBAEB7VZHBN5E4A/'),
    ('Monaco Now — 퐁비에유 22ha 이상, 1966~1973', 'https://monaconow.com/?p=8329'),
    ('Designboom(2024.12) — 마레테라 6ha, 국토 약 3%, 2024년 12월 개장', 'https://www.designboom.com/architecture/mareterra-ecodistrict-monaco-renzo-piano-valode-pistre-land-reclamation-12-05-2024/'),
    ('Europe Diplomatic — 마레테라 둘레 콘크리트 케이슨', 'https://europe-diplomatic.eu/society/mareterra-a-majestic-island-out-of-the-sea/'),
    ('Domus(2025.1) — 마레테라는 환경·도시 규제 때문에 아마 마지막 바다 확장', 'https://domusweb.it/en/architecture/gallery/2025/01/07/monte-carlo-mareterra-artificial-peninsula-renzo-piano-tadao-ando.html'),
    ('뉴스1(2026.7.28) — 국가데이터처 2025 인구주택총조사, 아파트 비중 65.8%, 총주택 2,018만 호', 'https://www.news1.kr/amp/economy/trend/6241227'),
]
