# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.018 베네치아 — 새 형식(2026.12.18 Paul).
질문: 베네치아 사람들은 왜 베네치아를 떠날까?
  답 1(리알토): 물 위의 생활 — 모든 짐이 배로, 바닷물이 차오르는 날, 2002년 6만 4천 → 20년 새 1만 4천 명 감소
  답 2(카나레조): 비운 집이 관광 숙소가 됐다 — 2023년 관광객 침대 4만 9,693개 > 주민 4만 9,304명
  답 3(기차역): 입장료 — 2024년 세계 처음 5유로, 2025년 54일·늦으면 10유로
  반전: 2025년 72만 3천 명이 내 540만 유로, 절반 가까이는 10유로를 내고도 왔다 — 주민은 4만 8천 명 아래로
  처음 자리로: 리알토 → 서울 북촌 관광 시간 제한(2024.11)·과태료 10만 원(2025.3)
"""
PH = '/home/claude/media/photos_vn6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_vn6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (12.305, 45.426, 12.358, 45.450)
STOPS = [('rialto', '리알토 다리'), ('cannaregio', '카나레조'), ('station', '기차역')]
Q0 = '질문  베네치아 사람들은 왜 떠날까'
Q1 = '답 1  물 위의 생활'
Q2 = '질문 2  비운 집엔 누가 들어올까'
Q3 = '질문 3  도시는 어떻게 막을까'
Q4 = '반전  입장료로도 못 막는 것'
Q5 = '다시 처음 자리'

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='떠나',
    story=['베네치아 사람들은 왜 베네치아를 떠날까?',
           '→ 답 1: 물 위의 생활 — 짐도 빨래도 배로 옮기고 바닷물이 차오르는 날도 있다, 2002년 6만 4천 명에서 20년 새 1만 4천 명이 떠났다 → 비운 집엔 누가 들어올까?',
           '→ 답 2: 관광객 — 2023년 관광객 침대 4만 9,693개가 주민 4만 9,304명보다 많아졌다 → 도시는 어떻게 막을까?',
           '→ 답 3: 입장료 — 2024년 세계 처음 당일 방문객 5유로, 2025년 54일로 늘리고 늦으면 10유로',
           '→ 반전: 2025년 72만 3천 명이 내 540만 유로를 거뒀지만 절반 가까이는 10유로를 내고도 왔고, 주민은 4만 8천 명 아래로',
           '답: 물 위의 불편함에 사람이 떠나고 비운 집은 관광객의 침대가 됐다 — 서울 북촌도 관광 시간을 제한하기 시작했다'],
    no=18, city='베네치아', country='이탈리아', slug='venice', key='vn', series_id='CITY-018-VENICE',
    title='베네치아 사람들은 왜 베네치아를 떠날까', subtitle='베네치아를 걸으며 찾은 세 겹의 답',
    yt_title='베네치아 사람들은 왜 베네치아를 떠날까 | 베네치아(이탈리아) · 세계 도시 이야기',
    title_options=['베네치아 사람들은 왜 베네치아를 떠날까 (추천)', '주민보다 관광객 침대가 많은 도시', '입장료를 받는 도시', '17만 명이 5만 명이 된 섬', '빨래도 택배도 배로 오는 도시'],
    shorts={'S1': ('빨래도 택배도', '배로 오는 도시'), 'S2': ('주민보다', '침대가 많다'), 'S3': ('입장료를', '받는 도시')},
    shorts_title={'S1': '빨래도 택배도 배로 오는 도시 | 베네치아(이탈리아) · 세계 도시 이야기',
                  'S2': '주민보다 관광객 침대가 많은 도시 | 베네치아(이탈리아) · 세계 도시 이야기',
                  'S3': '입장료를 받는 도시 | 베네치아(이탈리아) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_vn6/', geo='/home/claude/brond/scripts/dosi/ep18b-venice/geo.json',
    work='/home/claude/work/ep18n/', center=(12.3359, 45.4380),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'venice-leaving-youtube', 'S1': 'venice-leaving-shorts-1', 'S2': 'venice-leaving-shorts-2', 'S3': 'venice-leaving-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/venice-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'Paul Harrison, 「Hotel Laundry Service by Canal Boat Venice」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Marco Ober(2019), 「Acqua alta in Venice, Fondamenta del Squero」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'GodeNehler, 「Venedig Acqua alta」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Murray Foubister, 「Venice city scenes」 · CC BY-SA 2.0 · Wikimedia Commons'],
    yt_intro='1952년 17만 4천 명이 넘게 살던 베네치아 역사 지구에, 지금은 5만 명도 남지 않았어요. 베네치아 사람들은 왜 베네치아를 떠날까요? 리알토 다리에서 주민들의 동네 카나레조, 그리고 기차역까지 걸으며 답을 세 겹으로 찾아봤어요 — 물 위의 생활, 관광객의 침대, 그리고 세계 첫 입장료.',
    shorts_desc={'S1': '베네치아에선 빨래도 택배도 장 본 짐도 배로 옮겨요. 바닷물이 차오르는 날도 있죠. 2002년 6만 4천 명이던 역사 지구 주민은 20년 새 1만 4천 명 줄었어요.\n출처: ANSA(2022)',
                 'S2': '2023년 베네치아 역사 지구의 관광객 침대는 4만 9,693개로, 주민 4만 9,304명보다 많아졌어요.\n출처: The Guardian(2023.9.12)',
                 'S3': '베네치아는 2024년 세계 처음으로 당일 방문객 입장료 5유로를 받았고, 2025년엔 54일로 늘리며 늦게 예약하면 10유로를 받았어요. 72만 3천 명이 냈지만 절반 가까이는 10유로를 내고도 왔죠.\n출처: Lonely Planet, Euronews(2025.9.8)'},
    thumbs=dict(LONG=dict(img=CM + 'pxf_36704636.jpg', cx=0.5, lines=['베네치아 사람들은', '왜 베네치아를', '떠날까'], sub='남은 주민 ', accent='5만 명 아래', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'vn2_1.jpg', cx=0.5, lines=['주민보다', '관광객 침대가', '많은 도시'], sub='2023년 침대 ', accent='4만 9,693', credit='사진 Murray Foubister · CC BY-SA 2.0'),
                LONG_C=dict(img=CM + 'vn22.jpg', cx=0.5, lines=['빨래도 택배도', '배로 오는', '도시'], sub='입장료 ', accent='최대 10유로', credit='사진 Paul Harrison · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=FITS + 'vn22.jpg', credit='사진 Paul Harrison · CC BY-SA 4.0', cx=0.5, cy=0.5, big='배로', small='빨래도 택배도'),
                S2=dict(kind='photo', img=FITS + 'vn2_1.jpg', credit='사진 Murray Foubister · CC BY-SA 2.0', cx=0.5, cy=0.5, big='4만 9,693', small='주민보다 많은 침대'),
                S3=dict(kind='photo', img=CM + 'pxf_19718378.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='10유로', small='입장료를 받는 도시')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='rialto', label='리알토 다리', at=0, d=0.2, color='brass', r=8, off=(1, 0.4), lcolor='brass', size=26),
             dict(p='cannaregio', label='카나레조', at=0, d=0.7, color='ink', r=7, off=(1, -0.6), lcolor='ink', size=24),
             dict(p='station', label='기차역', at=0, d=1.2, color='ink', r=7, off=(-1, 0), anchor='rm', lcolor='ink', size=24),
             dict(p='sanmarco', label='산마르코 광장', at=0, d=1.5, color='ink', r=6, off=(1, 0.5), lcolor='soft', size=22)],
    texts=[dict(s='석호', p=(12.348, 45.428), at=0, size=24, color='soft', alpha=0.7)],
    side=dict(title=('역사 지구 주민', 0), big=('5만 명↓', 0), sub=('2022년부터', 0))))

LONG = [
  dict(chap=Q0, loc='sanmarco', title=True, attrib=PEX, shots=[('clip', '19718378', 6), ('clip', '36704636', 2)], lines=[
    ('물 위의 도시, 베네치아. 대운하와 산마르코 광장이 있는 곳이죠.', None),
    ('1952년엔 17만 4천 명이 넘게 살던 이 섬에, 지금은 5만 명도 남지 않았어요.', '천구백오십이년엔 십칠만 사천 명이 넘게 살던 이 섬에, 지금은 오만 명도 남지 않았어요.')]),
  dict(chap=Q0, loc='rialto', attrib=PEX, shots=[('clip', '36328559', 2)], lines=[
    ('사람들은 왜, 이 아름다운 도시를 떠나는 걸까요?', None)]),
  dict(chap=Q0, loc='venice', attrib=OSM, note=SELF, shots=[ARRIVE], lines=[
    ('답을 찾아 리알토 다리에서 시작해, 주민들이 사는 카나레조를 지나 기차역까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='rialto', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm1_rialto.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 리알토 다리예요.', None),
    ('베네치아에선 길이 물이고, 버스가 배죠.', None)]),
  dict(chap=Q1, loc='rialto', attrib='운하로 나르는 호텔 빨래 · 사진 Paul Harrison · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'vn22.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('빨래도, 택배도, 장 본 짐도 모두 배로 옮겨요.', None),
    ('물건 하나 옮기는 데도, 배와 손수레가 필요하죠.', None)]),
  dict(chap=Q1, loc='rialto', attrib='아쿠아 알타(2019) · 사진 Marco Ober · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'vn8.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('바닷물이 차오르는 날엔, 골목과 1층이 물에 잠기기도 해요.', None)]),
  dict(chap=Q1, loc='rialto', attrib=PEX, note='ANSA(2022.8.11)', shots=[('clip', '37819437', 1)], caption=dict(line=1, t1='1만 4천 명', t2='20년 새 줄어든 주민'), lines=[
    ('뭍보다 번거롭고 돈도 더 드는 섬. 사람들은 하나둘 다리 건너 육지로 떠났어요.', None),
    ('2002년 6만 4천 명이던 주민이, 20년 만에 1만 4천 명 줄었죠. 이게 첫 번째 답이에요.', '이천이년 육만 사천 명이던 주민이, 이십 년 만에 만 사천 명 줄었죠. 이게 첫 번째 답이에요.')]),
  dict(chap=Q1, loc='mestre', attrib=MBA, note='Courthouse News', shots=[('ge', MB + 'm3_wide.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('다리 건너 육지까지 합친 베네치아시엔, 약 25만 8천 명이 살아요.', '다리 건너 육지까지 합친 베네치아시엔, 약 이십오만 팔천 명이 살아요.'),
    ('섬보다 살기 편한 육지 쪽에, 사람들이 더 많이 모여 사는 거죠.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='cannaregio', attrib=PEX, shots=[('clip', '36328569', 3)], lines=[
    ('그럼 떠난 사람들의 집엔, 누가 들어올까요?', None)]),
  dict(chap=Q2, loc='cannaregio', here=1, mm=True, attrib=MBA, shots=[('ge', MB + 'm2_cannaregio.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('주민들이 많이 사는 동네, 카나레조예요.', None)]),
  dict(chap=Q2, loc='cannaregio', attrib='The Guardian(2023.9.12)', shots=[('anim', 'bars', dict(title='베네치아 역사 지구(2023)', items=[('관광객 침대', 49693, '4만 9,693개', 'brass', 0), ('주민', 49304, '4만 9,304명', 'ink', 0)], src='출처  The Guardian(2023.9.12)',
        side=dict(title=('처음으로', 0), big=('침대>주민', 0), sub=('관광객이 잘 자리가 더 많다', 0))))], lines=[
    ('답은 관광객이에요. 2023년, 관광객이 잘 수 있는 침대가 4만 9,693개로 주민 4만 9,304명보다 많아졌어요.', '답은 관광객이에요. 이천이십삼년, 관광객이 잘 수 있는 침대가 사만 구천육백구십삼 개로 주민 사만 구천삼백사 명보다 많아졌어요.'),
    ('빈집이 하나둘, 관광객 숙소가 된 거죠.', None)]),
  dict(chap=Q2, loc='sanmarco', attrib=PEX, note='SBS Dateline', shots=[('clip', '856082', 0)], caption=dict(line=0, t1='100배+', t2='주민보다 많은 관광객'), lines=[
    ('한 해에 찾아오는 관광객은, 주민보다 100배 넘게 많대요.', '한 해에 찾아오는 관광객은, 주민보다 백 배 넘게 많대요.')]),
  dict(chap=Q2, loc='rialto', attrib='베네치아 거리 · 사진 Murray Foubister · CC BY-SA 2.0' + WC, shots=[('ge', FIT + 'vn2_1.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('숙소가 늘면 관광객이 늘고, 동네 가게는 기념품 가게로 바뀌어요.', None),
    ('그럼 주민은 또 떠나죠. 이게 두 번째 답이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='rialto', attrib=PEX, shots=[('clip', '36328757', 3)], lines=[
    ('그럼 도시는, 어떻게 사람을 지킬까요?', None)]),
  dict(chap=Q3, loc='station', here=2, mm=True, attrib=MBA, shots=[('ge', MB + 'm4_station.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('베네치아로 들어오는 문, 기차역 앞이에요.', None)]),
  dict(chap=Q3, loc='station', attrib='Lonely Planet · Travel Daily News', shots=[('anim', 'card', dict(title='당일 방문객 입장료', items=[('5유로', '2024년 세계 처음(29일)', 0), ('10유로', '2025년 늦게 예약하면(54일)', 1)]))], lines=[
    ('베네치아는 2024년, 세계에서 처음으로 당일 방문객에게 입장료를 받았어요. 5유로였죠.', '베네치아는 이천이십사년, 세계에서 처음으로 당일 방문객에게 입장료를 받았어요. 오 유로였죠.'),
    ('2025년엔 54일로 늘리고, 늦게 예약하면 10유로를 받았어요.', '이천이십오년엔 오십사 일로 늘리고, 늦게 예약하면 십 유로를 받았어요.')]),
  dict(chap=Q3, loc='station', attrib=PEX, shots=[('clip', '29913630', 3)], lines=[
    ('하루만 들렀다 가는 사람을 줄여, 도시가 숨 쉬게 하겠다는 거예요. 이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='rialto', attrib=PEX, note='Euronews(2025.9.8)', shots=[('clip', '36328561', 3)], caption=dict(line=0, t1='72만 3천 명', t2='2025년 입장료를 낸 사람'), lines=[
    ('그런데 반전이 있어요. 2025년 입장료를 낸 사람은 72만 3천 명, 거둔 돈은 540만 유로가 넘었어요.', '그런데 반전이 있어요. 이천이십오년 입장료를 낸 사람은 칠십이만 삼천 명, 거둔 돈은 오백사십만 유로가 넘었어요.'),
    ('그중 절반 가까이는, 10유로를 내고도 왔죠.', '그중 절반 가까이는, 십 유로를 내고도 왔죠.')]),
  dict(chap=Q4, loc='rialto', attrib='ANSA · Wanted in Rome', shots=[('anim', 'bars', dict(title='역사 지구 주민', items=[('1952년', 174, '17만 4천 명', 'ink', 0), ('2002년', 64, '6만 4천 명', 'ink', 0), ('지금', 48, '4만 8천 명 아래', 'brass', 0)], src='출처  Courthouse News · ANSA · Wanted in Rome',
        side=dict(title=('남은 사람', 0), big=('4분의 1', 0), sub=('1952년과 견주면', 0))))], lines=[
    ('입장료는 관광객을 막지 못했고, 주민은 4만 8천 명 아래로 더 줄었어요.', '입장료는 관광객을 막지 못했고, 주민은 사만 팔천 명 아래로 더 줄었어요.'),
    ('돈은 걷혔지만, 떠나는 사람은 붙잡지 못한 거예요.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='rialto', attrib=PEX, shots=[('clip', '36328564', 3)], lines=[
    ('다시 대운하예요.', None),
    ('베네치아 사람들은 물 위의 불편함에 지쳐 떠났고, 비운 집은 관광객의 침대가 됐어요.', None),
    ('도시가 아름다울수록, 살기는 더 어려워진 거죠.', None)]),
  dict(chap=Q5, loc='rialto', attrib='서울시 · 종로구', shots=[('anim', 'card', dict(title='서울 북촌 레드존', items=[('2024.11', '관광 시간 제한(10~17시)', 0), ('10만 원', '2025.3부터 과태료', 0)]))], lines=[
    ('서울 북촌도 2024년 11월부터, 관광객은 오전 10시부터 오후 5시까지만 다니게 했어요.', '서울 북촌도 이천이십사년 십일월부터, 관광객은 오전 열 시부터 오후 다섯 시까지만 다니게 했어요.'),
    ('사는 사람이 떠나지 않게, 우리도 선을 긋기 시작한 거죠.', None)]),
  dict(chap=Q5, loc='rialto', end=True, attrib=PEX, shots=[('clip', '34903117', 1)], lines=[
    ('다음 편은 중국 선전. 이웃집과 악수할 수 있는 건물은 왜 생겼을까요?', None)]),
]

S1 = [
  dict(tag='운하 배달', attrib='CC BY-SA 4.0 · Paul Harrison', loc='rialto', shots=[('ge', FITS + 'vn22.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('베네치아에선 빨래도 택배도 배로 옮겨요.', None, '배로')]),
  dict(tag='아쿠아 알타', attrib='CC BY-SA 4.0 · Marco Ober', loc='rialto', shots=[('ge', FITS + 'vn8.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('바닷물이 차오르면 골목이 잠기기도 하죠.', None, '바닷물')]),
  dict(tag='대운하', loc='rialto', shots=[('clip', '37819437', 1)], lines=[
      ('그래서 사람들은 하나둘 섬을 떠났어요.', None, '떠났')]),
  dict(tag='베네치아', loc='rialto', shots=[('clip', '36704636', 2)], sticker=dict(line=0, delay=0.8, t1='20년 새', t2='1만 4천 명 감소'), lines=[
      ('20년 새 주민 1만 4천 명이 줄었죠.', '이십 년 새 주민 만 사천 명이 줄었죠.', '1만 4천')]),
  dict(tag='베네치아', loc='cannaregio', end=True, shots=[('clip', '36328569', 3)], lines=[('비운 집엔 누가 살까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='베네치아', loc='rialto', shots=[('clip', '36328559', 2)], lines=[
      ('베네치아 사람들이 떠난 집엔 누가 들어올까요?', None, '떠난')]),
  dict(tag='2023년', loc='cannaregio', shots=[('anim', 'bars', dict(title='베네치아(2023)', items=[('관광객 침대', 49693, '4만 9,693', 'brass', 0), ('주민', 49304, '4만 9,304', 'ink', 0)]))], lines=[
      ('2023년, 관광객 침대가 주민보다 많아졌어요.', '이천이십삼년, 관광객 침대가 주민보다 많아졌어요.', '침대')]),
  dict(tag='베네치아 거리', attrib='CC BY-SA 2.0 · Murray Foubister', loc='rialto', shots=[('ge', FITS + 'vn2_1.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('빈집이 관광객 숙소가 된 거죠.', None, '숙소')]),
  dict(tag='카나레조', loc='cannaregio', shots=[('ge', MB + 'm2_cannaregio.jpg', 1.0, 1.3, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='숙소가 늘면', t2='주민은 또 떠난다'), lines=[
      ('그럼 주민은 또 떠나요.', None, '주민')]),
  dict(tag='베네치아', loc='station', end=True, shots=[('clip', '36328757', 3)], lines=[('도시는 어떻게 막을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='기차역', loc='station', shots=[('ge', MB + 'm4_station.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('베네치아는 들어오는 사람에게 돈을 받아요.', None, '돈')]),
  dict(tag='입장료', loc='station', shots=[('anim', 'card', dict(title='당일 방문객 입장료', items=[('5유로', '2024년 세계 처음', 0), ('10유로', '2025년 늦게 예약하면', 0)]))], lines=[
      ('2024년 세계 처음 5유로, 늦으면 10유로죠.', '이천이십사년 세계 처음 오 유로, 늦으면 십 유로죠.', '10유로')]),
  dict(tag='베네치아', loc='rialto', shots=[('clip', '36328561', 3)], lines=[
      ('2025년 72만 3천 명이 냈어요.', '이천이십오년 칠십이만 삼천 명이 냈어요.', '72만')]),
  dict(tag='베네치아', loc='rialto', shots=[('clip', '19718378', 6)], sticker=dict(line=0, delay=0.8, t1='절반 가까이', t2='10유로 내고도 왔다'), lines=[
      ('절반 가까이는 10유로를 내고도 왔죠.', '절반 가까이는 십 유로를 내고도 왔죠.', '절반')]),
  dict(tag='베네치아', loc='rialto', end=True, shots=[('clip', '36328564', 3)], lines=[('주민은 붙잡았을까요? 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['베네치아', '이탈리아', '오버투어리즘', '관광세', '입장료', '세계 도시 이야기', '도시의 비밀', '북촌', '인구 감소', '도시이야기', '브동산']

SOURCES = [
    ('Courthouse News — 1952년 역사 지구 17만 4천 명 넘게', 'https://www.courthousenews.com/its-back-to-normal-in-venice-but-for-venetians-thats-also-a-gloomy-prospect/'),
    ('ANSA(2022.8.11) — 역사 지구 인구 5만 명 아래, 2002년 6만 4천 명·20년 새 1만 4천 명 감소', 'https://ansa.it/english/news/general_news/2022/08/11/venice-population-falls-below-50000-for-first-time_faccce8c-6ea9-4da9-9b9a-9722d6551576.html'),
    ('The Guardian(2023.9.12) — 관광객 침대 4만 9,693개 > 주민 4만 9,304명', 'https://www.pressreader.com/usa/the-guardian-usa/20230912/281831468326042'),
    ('SBS Dateline — 관광객이 주민보다 100배 넘게 많다', 'https://www.sbs.com.au/news/dateline/article/how-mass-tourism-is-ruining-one-of-europes-most-popular-cities-according-to-its-residents/sq0ikdnzy'),
    ('Courthouse News — 육지 메스트레 포함 베네치아시 약 25만 8천 명', 'https://www.courthousenews.com/its-back-to-normal-in-venice-but-for-venetians-thats-also-a-gloomy-prospect/'),
    ('Travel Daily News — 2024년 세계 첫 의무 입장료, 29일 → 2025년 54일·늦으면 10유로', 'https://www.traveldailynews.com/destinations/venice-doubles-access-fee-for-day-visitors-to-e10/'),
    ('Euronews(2025.9.8) — 2025년 72만 3,497명 납부, 541만 유로, 절반 가까이 10유로', 'https://www.euronews.com/2025/09/08/venices-daytripper-fee-raised-5-million-in-2025-but-did-it-curb-overtourism'),
    ('Wanted in Rome — 역사 지구 주민 4만 8천 명 아래', 'https://www.wantedinrome.com/news/venice-population-city-centre-continues-to-drop.html'),
    ('서울시 — 북촌 특별관리지역 레드존 관광 시간 제한(2024.11.1 시범, 2025.3.1 과태료 10만 원)', 'https://news.seoul.go.kr/culture/archives/526017'),
]
