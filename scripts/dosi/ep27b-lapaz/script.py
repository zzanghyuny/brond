# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.027 라파스(볼리비아) — 새 형식(2026.12.18 Paul).
질문: 라파스는 왜 부자가 아래, 가난한 사람이 위에 살까?
  답 1(엘알토): 높을수록 숨쉬기 힘들고 춥다 — 엘알토 평균 해발 약 4,000m, 남쪽 동네 약 3,200m
  답 2(도심 협곡): 협곡 아래 평평하고 따뜻한 땅은 좁아 비싸다 — 새로 온 사람들은 비탈을 올라 고원으로
  답 3(케이블카): 2014년 미 텔레페리코 — 10개 노선 30km 넘는 세계 최장 도시 케이블카망이 위와 아래를 이음
  반전: 위가 다 가난하진 않다 — 아이마라 상인들의 화려한 '촐레', 프레디 마마니 2005년부터 60채 넘게
  처음 자리로: 부산 산복도로(피란민 산동네) — 2016년 168계단 모노레일
"""
PH = '/home/claude/media/photos_lp6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_lp6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 도식'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (-68.24, -16.58, -68.04, -16.46)
STOPS = [('elalto', '엘알토'), ('lapaz', '도심 협곡'), ('zonasur', '남쪽 동네')]
Q0 = '질문  왜 부자가 아래에 살까'
Q1 = '질문 1  위와 아래는 뭐가 다른가'
Q2 = '질문 2  왜 위로 올라갔나'
Q3 = '질문 3  위아래를 무엇이 잇나'
Q4 = '반전  위가 다 가난할까'
Q5 = '다시 처음 자리'
CL = dict(rich='남쪽 동네 약 3,200m', poor='엘알토 약 4,000m', center='도심 약 3,640m', cable='케이블카')
CAN = lambda st: ('anim', 'canyon', dict(steps=st, labels=CL))

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='부자가 아래',
    story=['라파스는 왜 부자가 아래, 가난한 사람이 위에 살까?',
           '→ 답 1: 높을수록 숨쉬기 힘들고 춥다 — 엘알토 약 4,000m, 남쪽 동네 약 3,200m → 그런데 왜 사람들은 위로 올라갔나?',
           '→ 답 2: 협곡 아래 평평하고 따뜻한 땅은 좁아 비싸다 — 새로 온 사람들은 비탈을 올라 고원으로 → 그럼 위와 아래는 어떻게 오가나?',
           '→ 답 3: 2014년 케이블카 — 10개 노선, 30km 넘는 세계 최장 도시 케이블카망',
           '→ 반전: 위에 사는 사람이 다 가난하진 않다 — 엘알토 상인들의 화려한 저택 촐레',
           '답: 높이가 곧 땅값이었고, 위로 밀려난 사람들이 그 위에서 자랐기 때문 — 부산 산복도로도 같은 비탈의 이야기'],
    no=27, city='라파스', country='볼리비아', slug='lapaz', key='lp', series_id='CITY-027-LAPAZ',
    title='라파스는 왜 부자가 아래, 가난한 사람이 위에 살까', subtitle='라파스를 걸으며 찾은 세 겹의 답',
    yt_title='라파스는 왜 부자가 아래, 가난한 사람이 위에 살까 | 라파스(볼리비아) · 세계 도시 이야기',
    title_options=['라파스는 왜 부자가 아래, 가난한 사람이 위에 살까 (추천)', '해발 4,000m 위의 도시', '높을수록 땅값이 싼 도시', '출근길이 하늘을 나는 도시', '엘알토의 화려한 저택, 촐레'],
    shorts={'S1': ('높을수록', '숨이 찬다'), 'S2': ('아래 땅은', '좁고 비싸다'), 'S3': ('출근은', '케이블카로')},
    shorts_title={'S1': '해발 4,000m, 위로 갈수록 숨이 찬 도시 | 라파스(볼리비아) · 세계 도시 이야기',
                  'S2': '협곡 아래 땅이 비싼 이유 | 라파스(볼리비아) · 세계 도시 이야기',
                  'S3': '출근은 케이블카로, 30km 하늘길 | 라파스(볼리비아) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_lp6/', geo='/home/claude/brond/scripts/dosi/ep27b-lapaz/geo.json',
    work='/home/claude/work/ep27n/', center=(-68.1330, -16.4955),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'lapaz-upside-youtube', 'S1': 'lapaz-upside-shorts-1', 'S2': 'lapaz-upside-shorts-2', 'S3': 'lapaz-upside-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/lapaz-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'Rodrigo Achá, 「Panorama ciudad de La Paz Bolivia」 · CC BY 2.0 · Wikimedia Commons',
                   'Matthew Straubmuller, 「Zona Sur area of La Paz, Bolivia」 · CC BY 2.0 · Wikimedia Commons',
                   'Russland345, 「Calacoto La Paz, Bolivia」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Alex Proimos, 「The Hillside from Plaza San Francisco, La Paz」 · CC BY 2.0 · Wikimedia Commons',
                   'EEJCC, 「Línea Roja de Mi Teleférico en La Paz」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Arabsalam, 「Teleférico La Paz - El Alto Bolivia」 · CC BY 4.0 · Wikimedia Commons',
                   'ValBellC, 「Cholet en la ciudad de El Alto」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Jgbmac, 「Arquitectura Cholet en El Alto」 · CC BY-SA 4.0 · Wikimedia Commons'],
    yt_intro='볼리비아 라파스는 협곡에 들어앉은 도시예요. 그런데 다른 도시와 거꾸로, 부자는 아래에 살고 가난한 사람은 위에 살아요. 왜 그럴까요? 해발 약 4,000m 엘알토에서 도심 협곡, 남쪽 동네까지 내려가며 답을 세 겹으로 찾아봤어요 — 높이와 숨, 좁고 비싼 아래 땅, 그리고 하늘을 나는 출근길.',
    shorts_desc={'S1': '라파스는 거꾸로 된 도시예요. 해발 약 4,000m 엘알토는 숨이 차고 추워요. 약 800m 아래 남쪽 동네엔 부자들이 살죠.\n출처: Wikipedia(El Alto, La Paz)',
                 'S2': '라파스는 강이 깎은 협곡 안에 있어요. 아래의 평평하고 따뜻한 땅은 좁아서 비쌌고, 새로 온 사람들은 비탈을 올라 고원에 집을 지었어요.\n출처: Wikipedia(La Paz), Brittanica',
                 'S3': '2014년 문을 연 미 텔레페리코는 10개 노선, 길이 30km가 넘는 세계 최장 도시 케이블카망이에요. 엘알토와 라파스를 하늘길로 이어요.\n출처: Mi Teleférico, Wikipedia'},
    thumbs=dict(LONG=dict(img=CM + 'lp9.jpg', cx=0.5, lines=['라파스는 왜', '부자가 아래', '살까'], sub='해발 ', accent='4,000m', credit='사진 Arabsalam · CC BY 4.0'),
                LONG_B=dict(img=CM + 'lp2.jpg', cx=0.5, lines=['아래로 갈수록', '비싼 동네'], sub='남쪽 동네 약 ', accent='3,200m', credit='사진 Matthew Straubmuller · CC BY 2.0'),
                LONG_C=dict(img=CM + 'lp12.jpg', cx=0.5, lines=['엘알토의', '화려한 저택'], sub='', accent='촐레', credit='사진 ValBellC · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=FITS + 'lp10.jpg', credit='사진 Arabsalam · CC BY 4.0', cx=0.5, cy=0.5, big='4,000m', small='엘알토 평균 해발'),
                S2=dict(kind='photo', img=FITS + 'lp2.jpg', credit='사진 Matthew Straubmuller · CC BY 2.0', cx=0.5, cy=0.5, big='3,200m', small='아래 부자 동네'),
                S3=dict(kind='photo', img=FITS + 'lp7.jpg', credit='사진 EEJCC · CC BY-SA 4.0', cx=0.5, cy=0.5, big='30km', small='도시 케이블카망')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='elalto', label='엘알토(약 4,000m)', at=0, d=0.2, color='ink', r=7, off=(-1, -0.4), anchor='rm', lcolor='ink', size=24),
             dict(p='lapaz', label='도심(약 3,640m)', at=0, d=0.7, color='ink', r=7, off=(1, -0.4), lcolor='ink', size=24),
             dict(p='zonasur', label='남쪽 동네(약 3,200m)', at=0, d=1.1, color='brass', r=9, off=(1, 0.4), lcolor='brass', size=26)],
    side=dict(title=('라파스', 0), big=('약 800m', 0), sub=('위아래 높이 차이', 0))))

LONG = [
  dict(chap=Q0, loc='lapaz', title=True, attrib=PEX, shots=[('clip', '29684855', 2), ('clip', '31146385', 1)], lines=[
    ('볼리비아 라파스. 안데스 산맥 사이, 강이 깎은 협곡 안에 들어앉은 도시예요.', None),
    ('그런데 이 도시는 거꾸로예요. 부자는 아래에 살고, 가난한 사람은 위에 살아요.', None)]),
  dict(chap=Q0, loc='lapaz', attrib='라파스 비탈 · 사진 Alex Proimos · CC BY 2.0' + WC, shots=[('ge', FIT + 'lp5.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('보통은 높은 곳 전망 좋은 집이 비싸잖아요.', None)]),
  dict(chap=Q0, loc='lapaz', attrib=OSM, note='브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음', shots=[ARRIVE], lines=[
    ('라파스는 왜 부자가 아래, 가난한 사람이 위에 살까요?', None),
    ('맨 위 엘알토에서 시작해, 도심 협곡을 지나 남쪽 동네까지 내려가 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='elalto', here=0, mm=True, attrib='엘알토에서 본 라파스 · 사진 Arabsalam · CC BY 4.0' + WC, note='Wikipedia(El Alto)', shots=[('ge', FIT + 'lp10.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='약 4,000m', t2='엘알토 평균 해발'), lines=[
    ('먼저 도착한 곳은 엘알토예요. 평균 해발 약 4,000m, 세계에서 가장 높은 대도시로 꼽혀요.', '먼저 도착한 곳은 엘알토예요. 평균 해발 약 사천 미터, 세계에서 가장 높은 대도시로 꼽혀요.')]),
  dict(chap=Q1, loc='elalto', attrib=PEX, shots=[('clip', '38970370', 2)], lines=[
    ('이 높이에선 공기가 옅어서 숨이 차고, 바람이 차가워요.', None)]),
  dict(chap=Q1, loc='elalto', attrib=SELF + ' · 실제 축척과 다름', note='Wikipedia(La Paz · El Alto)', shots=[CAN(dict(alt=0, poor=0, rich=1))], lines=[
    ('도심은 약 3,640m, 남쪽 동네는 약 3,200m. 내려갈수록 숨쉬기 편하고 따뜻하죠.', '도심은 약 삼천육백사십 미터, 남쪽 동네는 약 삼천이백 미터. 내려갈수록 숨쉬기 편하고 따뜻하죠.'),
    ('그래서 부자가 아래에 살아요. 아래가 살기 좋은 동네니까요. 이게 첫 번째 답이에요.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='lapaz', here=1, mm=True, attrib=PEX, shots=[('clip', '31146383', 2)], lines=[
    ('그런데 사람들은 왜 숨찬 위로 올라갔을까요? 도심 협곡으로 내려가 보면 답이 보여요.', None)]),
  dict(chap=Q2, loc='lapaz', attrib=MBA, shots=[('ge', MB + 'm4_canyon.jpg', 1.0, 1.3, 0.0, 0.0)], note='Wikipedia(La Paz)', lines=[
    ('라파스는 초케야푸 강이 깎은 좁은 협곡이에요. 아래 평평한 땅은 금세 찼고, 그만큼 비싸졌어요.', None)]),
  dict(chap=Q2, loc='lapaz', attrib='라파스 파노라마 · 사진 Rodrigo Achá · CC BY 2.0' + WC, shots=[('ge', FIT + 'lp1.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('일자리를 찾아 시골에서 온 사람들은 비탈을 따라 위로, 위로 집을 지었어요. 그 꼭대기 고원이 엘알토예요.', None),
    ('땅값이 사람을 위로 밀어 올린 거죠. 이게 두 번째 답이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='zonasur', here=2, mm=True, attrib='케이블카 · 사진 Arabsalam · CC BY 4.0' + WC, shots=[('ge', FIT + 'lp9.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그럼 위와 아래는 어떻게 오갈까요? 하늘을 올려다보면 답이 있어요.', None)]),
  dict(chap=Q3, loc='zonasur', attrib=SELF + ' · 실제 축척과 다름', note='Mi Teleférico · Wikipedia', shots=[CAN(dict(alt=0, poor=0, rich=0, cable=0))], caption=dict(line=0, t1='2014년', t2='미 텔레페리코'), lines=[
    ('2014년 문을 연 케이블카, 미 텔레페리코예요. 지금은 10개 노선, 길이 30km가 넘어요.', '이천십사년 문을 연 케이블카, 미 텔레페리코예요. 지금은 열 개 노선, 길이 삼십 킬로미터가 넘어요.')]),
  dict(chap=Q3, loc='zonasur', attrib='레드 라인 · 사진 EEJCC · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'lp7.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('세계에서 가장 긴 도시 케이블카망이죠. 막히는 비탈길 대신, 하늘로 출근하는 거예요. 이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='elalto', attrib=PEX, shots=[('clip', '30417906', 2)], lines=[
    ('그런데 반전이 있어요. 다시 엘알토로 올라가 보면, 이상한 집들이 보여요.', None)]),
  dict(chap=Q4, loc='elalto', attrib='촐레 · 사진 ValBellC · CC BY-SA 4.0' + WC, note='Neo-Andean(Wikipedia) · Inside Story', shots=[('ge', FIT + 'lp12.jpg', 1.0, 1.15, 0.0, -0.1)], caption=dict(line=0, t1='촐레', t2='엘알토 상인들의 저택'), lines=[
    ('알록달록한 저택, 촐레예요. 장사로 돈을 번 아이마라 상인들이 짓기 시작했어요.', None)]),
  dict(chap=Q4, loc='elalto', attrib='촐레 · 사진 Jgbmac · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'lp13.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('건축가 프레디 마마니는 2005년부터 이런 건물을 60채 넘게 지었어요. 위가 다 가난한 건 아니었던 거죠.', '건축가 프레디 마마니는 이천오년부터 이런 건물을 육십 채 넘게 지었어요. 위가 다 가난한 건 아니었던 거죠.')]),
  # 처음 자리로
  dict(chap=Q5, loc='lapaz', attrib=PEX, shots=[('clip', '29684856', 2)], lines=[
    ('다시 협곡이에요.', None),
    ('라파스에서 부자가 아래 사는 건, 높이가 곧 살기 좋음이었고, 땅값이 사람들을 위로 밀어 올렸기 때문이에요.', None)]),
  dict(chap=Q5, loc='busan168', attrib=MBA + ' · 부산 초량동', note='부산시 · 문화체육관광부', shots=[('ge', MB + 'm8_168.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('부산 산복도로도 한국전쟁 피란민들이 산비탈에 지은 동네예요. 2016년엔 가파른 168계단 옆에 모노레일이 놓였죠.', '부산 산복도로도 한국전쟁 피란민들이 산비탈에 지은 동네예요. 이천십육년엔 가파른 백육십팔 계단 옆에 모노레일이 놓였죠.'),
    ('우리 동네 언덕 위엔, 누가 살고 있나요?', None)]),
  dict(chap=Q5, loc='lapaz', end=True, attrib=PEX, shots=[('clip', '40369341', 2)], lines=[
    ('다음 편은 코펜하겐. 코펜하겐은 왜 쓰레기 소각장 지붕에서 스키를 탈까요?', None)]),
]

S1 = [
  dict(tag='라파스', loc='lapaz', shots=[('clip', '29684857', 2)], lines=[
      ('라파스는 부자가 아래에 살아요.', None, '아래')]),
  dict(tag='엘알토', attrib='CC BY 4.0 · Arabsalam', loc='elalto', shots=[('ge', FITS + 'lp10.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('맨 위 엘알토는 해발 약 4,000m.', '맨 위 엘알토는 해발 약 사천 미터.', '4,000m')]),
  dict(tag='엘알토', loc='elalto', shots=[('clip', '38970370', 2)], lines=[
      ('숨이 차고 추운 높이죠.', None, '숨')]),
  dict(tag='라파스', loc='lapaz', shots=[CAN(dict(alt=0, poor=0, rich=0))], sticker=dict(line=0, delay=0.8, t1='내려갈수록', t2='살기 좋다'), lines=[
      ('남쪽 동네는 약 3,200m, 훨씬 따뜻해요.', '남쪽 동네는 약 삼천이백 미터, 훨씬 따뜻해요.', '3,200m')]),
  dict(tag='라파스', loc='lapaz', end=True, shots=[('clip', '31146384', 2)], lines=[('그럼 왜 위로 올라갔을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='협곡', loc='lapaz', shots=[('ge', MB + 'm4_canyon.jpg', 1.0, 1.35, 0.0, 0.0)], lines=[
      ('라파스는 좁은 협곡 안에 있어요.', None, '협곡')]),
  dict(tag='남쪽 동네', attrib='CC BY 2.0 · Matthew Straubmuller', loc='zonasur', shots=[('ge', FITS + 'lp2.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('아래 평평한 땅은 좁고 비쌌죠.', None, '비쌌')]),
  dict(tag='라파스 비탈', attrib='CC BY 2.0 · Alex Proimos', loc='lapaz', shots=[('ge', FITS + 'lp5.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('새로 온 사람들은 비탈을 올랐어요.', None, '비탈')]),
  dict(tag='엘알토', loc='elalto', shots=[('clip', '38970364', 2)], sticker=dict(line=0, delay=0.8, t1='땅값이', t2='위로 밀었다'), lines=[
      ('땅값이 사람을 위로 밀어 올린 거죠.', None, '땅값')]),
  dict(tag='라파스', loc='lapaz', end=True, shots=[('clip', '37195939', 2)], lines=[('위아래는 어떻게 오갈까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='케이블카', attrib='CC BY 4.0 · Arabsalam', loc='zonasur', shots=[('ge', FITS + 'lp9.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('라파스 사람들은 하늘로 출근해요.', None, '하늘')]),
  dict(tag='2014년', loc='lapaz', shots=[('clip', '30417906', 2)], lines=[
      ('2014년 문을 연 케이블카 덕분이죠.', '이천십사년 문을 연 케이블카 덕분이죠.', '2014년')]),
  dict(tag='미 텔레페리코', attrib='CC BY-SA 4.0 · EEJCC', loc='lapaz', shots=[('ge', FITS + 'lp7.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('10개 노선, 30km가 넘어요.', '열 개 노선, 삼십 킬로미터가 넘어요.', '30km')]),
  dict(tag='라파스', loc='lapaz', shots=[('clip', '39059851', 2)], sticker=dict(line=0, delay=0.8, t1='세계 최장', t2='도시 케이블카'), lines=[
      ('세계에서 가장 긴 도시 케이블카망이에요.', None, '가장 긴')]),
  dict(tag='엘알토', attrib='CC BY-SA 4.0 · ValBellC', loc='elalto', end=True, shots=[('ge', FITS + 'lp12.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[('그런데 위엔 이런 저택도 있어요. 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['라파스', '볼리비아', '엘알토', '케이블카', '미텔레페리코', '세계 도시 이야기', '도시의 비밀', '산복도로', '도시이야기', '브동산']

SOURCES = [
    ('Wikipedia「El Alto」 — 평균 해발 약 4,000m, 세계에서 가장 높은 대도시, 볼리비아 2위 도시', 'https://en.wikipedia.org/wiki/El_Alto'),
    ('Wikipedia「La Paz」 — 도심 해발 3,640m, 초케야푸 강이 만든 협곡 / 남쪽 동네 약 3,100~3,200m', 'https://en.wikipedia.org/wiki/La_Paz'),
    ('Wikipedia「Mi Teleférico」·Rohde & Schwarz — 2014년 5월 30일 개통, 10개 노선, 약 30.6km, 세계 최장 도시 케이블카망', 'https://en.wikipedia.org/wiki/Mi_Telef%C3%A9rico'),
    ('Wikipedia「Neo-Andean」·Quartz·Inside Story — 프레디 마마니, 2005년부터 60채 넘는 촐레, 아이마라 상인 고객', 'https://en.wikipedia.org/wiki/Neo-Andean'),
    ('부산시·임시수도기념관 — 한국전쟁 피란민 산동네(산복도로) / 문화체육관광부 — 168 모노레일 2016년 8월 운영', 'https://www.busan.go.kr/news/storyreport/view?dataNo=63202'),
]
