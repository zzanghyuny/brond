# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.024 헬싱키(핀란드) — 새 형식(2026.12.18 Paul).
질문: 헬싱키엔 왜 노숙인이 거의 없을까?
  답 1(도심): 조건 없이 먼저 집 — 2008년 국가 계획(PAAVO), '계단' 대신 집부터(하우징 퍼스트)
  답 2(칼리오 알프피카투 25): 쉼터를 집으로 — 헬싱키 쉼터 침대 2008년 약 600개 → 쉼터 한 곳 52개, 구세군 숙소가 81가구 임대 아파트로
  답 3: 오히려 돈이 덜 든다 — 한 사람에 해마다 1만 5천 유로 넘게 절약
  반전: 2024년 12년 만에 다시 늘고, 2025년 4,579명 — 역대 가장 큰 증가
  처음 자리로: 도심 → 우리 노숙인 8,956명 중 82%는 생활시설에(2021)
"""
PH = '/home/claude/media/photos_hs6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_hs6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 도식'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (24.90, 60.150, 24.99, 60.200)
STOPS = [('senate', '도심 원로원 광장'), ('alppikatu', '칼리오 알프피카투 25')]
Q0 = '질문  헬싱키엔 왜 노숙인이 거의 없을까'
Q1 = '답 1  조건 없이 먼저 집'
Q2 = '질문 2  그 집은 어디서'
Q3 = '질문 3  돈은 감당이 될까'
Q4 = '반전  다시 늘기 시작했다'
Q5 = '다시 처음 자리'
FIN = ('anim', 'bars', dict(title='핀란드 노숙인(혼자 사는 사람)', items=[('1987년', 17110, '1만 7,110명', 'ink', 0), ('2024년', 3806, '3,806명', 'brass', 0)], src='출처  핀란드 주택금융개발센터(ARA·Varke)'))

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='노숙인이 거의',
    story=['헬싱키엔 왜 노숙인이 거의 없을까?',
           '→ 답 1: 조건 없이 먼저 집 — 2008년 국가 계획, 술을 끊거나 일을 구해야 집을 주던 계단 대신 집부터 → 그 많은 집은 어디서 났지?',
           '→ 답 2: 쉼터를 집으로 — 헬싱키 쉼터 침대 2008년 약 600개가 쉼터 한 곳 52개로, 구세군 숙소는 81가구 임대 아파트로 → 그 돈은 감당이 될까?',
           '→ 답 3: 오히려 돈이 덜 든다 — 응급실·쉼터·경찰에 드는 돈이 줄어 한 사람에 해마다 1만 5천 유로 넘게 절약',
           '→ 반전: 2024년 12년 만에 다시 늘었고, 2025년 4,579명 — 역대 가장 큰 증가',
           '답: 집을 먼저 주고, 쉼터를 집으로 바꿔, 계속 집을 대 왔기 때문 — 우리 노숙인 10명 중 8명은 아직 시설에'],
    no=24, city='헬싱키', country='핀란드', slug='helsinki', key='hs', series_id='CITY-024-HELSINKI',
    title='헬싱키엔 왜 노숙인이 거의 없을까', subtitle='헬싱키를 걸으며 찾은 세 겹의 답',
    yt_title='헬싱키엔 왜 노숙인이 거의 없을까 | 헬싱키(핀란드) · 세계 도시 이야기',
    title_options=['헬싱키엔 왜 노숙인이 거의 없을까 (추천)', '조건 없이 먼저 집', '쉼터를 집으로 바꾼 도시', '집을 주는 게 더 싸다', '노숙인이 다시 늘기 시작했다'],
    shorts={'S1': ('조건 없이', '먼저 집'), 'S2': ('쉼터를', '집으로'), 'S3': ('집을 주는 게', '더 싸다')},
    shorts_title={'S1': '조건 없이 먼저 집을 주는 나라 | 헬싱키(핀란드) · 세계 도시 이야기',
                  'S2': '쉼터를 집으로 바꾼 도시 | 헬싱키(핀란드) · 세계 도시 이야기',
                  'S3': '집을 주는 게 더 싸다 | 헬싱키(핀란드) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_hs6/', geo='/home/claude/brond/scripts/dosi/ep24b-helsinki/geo.json',
    work='/home/claude/work/ep24n/', center=(24.9450, 60.1700),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'helsinki-home-youtube', 'S1': 'helsinki-home-shorts-1', 'S2': 'helsinki-home-shorts-2', 'S3': 'helsinki-home-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/helsinki-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   '「Castreninkatu 24-26. Alppikatu 25」(구세군 재단 건물) · CC BY 4.0 · 헬싱키 시립박물관 · Wikimedia Commons',
                   'Abc10, 「Alppikatu (2), Kallio」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Timo Noko, 「Kallio from air」 · CC BY 2.0 · Wikimedia Commons',
                   'Ximonic(Simo Räsänen), 「View towards Agricolankatu street from Kallio Church」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Veikko Kivilahti, 「Asunnottomien yö Helsinki 2018」 · CC BY 4.0 · Wikimedia Commons'],
    yt_intro='핀란드의 노숙인은 1987년 1만 7천 명에서 2024년 3,806명으로 줄었어요. 헬싱키엔 왜 노숙인이 거의 없을까요? 도심에서 칼리오의 옛 구세군 숙소까지 걸으며 답을 세 겹으로 찾아봤어요 — 조건 없이 먼저 주는 집, 쉼터를 바꾼 집, 그리고 오히려 덜 드는 돈.',
    shorts_desc={'S1': '핀란드는 2008년부터 노숙인에게 술을 끊거나 일을 구하라는 조건 없이 먼저 집을 줬어요(하우징 퍼스트). 노숙인은 1987년 1만 7천여 명에서 2024년 3,806명으로 줄었죠.\n출처: 핀란드 주택금융개발센터(ARA·Varke), Y재단',
                 'S2': '헬싱키는 쉼터를 집으로 바꿨어요. 2008년 약 600개였던 쉼터·숙소 침대는 쉼터 한 곳 52개로 줄었고, 구세군 숙소였던 알프피카투 25는 81가구 임대 아파트가 됐죠.\n출처: OECD Observer(Y재단 유하 카키넨), 세계경제포럼',
                 'S3': '집을 주는 게 오히려 돈이 덜 들어요. 응급 의료·쉼터·사법 비용이 줄어, 한 사람에 해마다 1만 5천 유로 넘게 아낀다는 핀란드 연구가 있어요.\n출처: 핀란드 정부(finland.fi), CBC'},
    thumbs=dict(LONG=dict(img=CM + 'hs8.jpg', cx=0.5, lines=['헬싱키엔 왜', '노숙인이', '거의 없을까'], sub='2024년 ', accent='3,806명', credit='사진 Ximonic · CC BY-SA 4.0'),
                LONG_B=dict(img=CM + 'hs1.jpg', cx=0.5, lines=['쉼터를', '집으로', '바꾼 도시'], sub='81가구 ', accent='임대 아파트', credit='사진 헬싱키 시립박물관 · CC BY 4.0'),
                LONG_C=dict(img=CM + 'hs5.jpg', cx=0.5, lines=['집을 주는 게', '더 싸다'], sub='1인당 해마다 ', accent='1.5만 유로', credit='사진 Timo Noko · CC BY 2.0'),
                S1=dict(kind='photo', img=FITS + 'hs8.jpg', credit='사진 Ximonic · CC BY-SA 4.0', cx=0.5, cy=0.5, big='집 먼저', small='조건 없이'),
                S2=dict(kind='photo', img=FITS + 'hs1.jpg', credit='사진 헬싱키 시립박물관 · CC BY 4.0', cx=0.5, cy=0.5, big='81가구', small='쉼터가 아파트로'),
                S3=dict(kind='photo', img=FITS + 'hs5.jpg', credit='사진 Timo Noko · CC BY 2.0', cx=0.5, cy=0.5, big='1.5만€', small='1인당 해마다 절약')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='senate', label='도심(원로원 광장)', at=0, d=0.2, color='brass', r=8, off=(1, 0.3), lcolor='brass', size=26),
             dict(p='alppikatu', label='칼리오 알프피카투 25', at=0, d=0.8, color='ink', r=7, off=(1, -0.4), lcolor='ink', size=24)],
    side=dict(title=('2024년 헬싱키', 0), big=('786명', 0), sub=('혼자 사는 노숙인', 0))))

LONG = [
  dict(chap=Q0, loc='senate', title=True, attrib=PEX, shots=[('clip', '27554840', 2), ('clip', '38948131', 1)], lines=[
    ('핀란드 헬싱키. 겨울이면 영하로 떨어지는 도시예요.', None),
    ('그런데 이 도시 거리엔, 노숙하는 사람이 거의 보이지 않아요.', None)]),
  dict(chap=Q0, loc='senate', attrib='핀란드 주택금융개발센터(ARA·Varke)', shots=[FIN], lines=[
    ('1987년 핀란드엔 혼자 사는 노숙인이 1만 7천 명 넘게 있었어요. 2024년엔 3,806명이에요.', '천구백팔십칠년 핀란드엔 혼자 사는 노숙인이 만 칠천 명 넘게 있었어요. 이천이십사년엔 삼천팔백육 명이에요.')]),
  dict(chap=Q0, loc='helsinki', attrib=OSM, note='브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음', shots=[ARRIVE], lines=[
    ('헬싱키엔 왜 노숙인이 거의 없을까요?', None),
    ('도심에서 시작해, 칼리오의 옛 구세군 숙소까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='senate', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm5_senate.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 도심 원로원 광장이에요. 답은 집을 주는 순서에 있었어요.', None)]),
  dict(chap=Q1, loc='senate', note=SELF, attrib='Y재단 · 핀란드 정부', shots=[('anim', 'stairs', dict(steps=dict(stairs=0, first=1), labels=['거리', '쉼터', '임시 숙소', '술 끊기·일 구하기', '집'], side=dict(title=('2008년부터', 1), big=('집 먼저', 1), sub=('하우징 퍼스트', 1))))], lines=[
    ('예전엔 계단을 오르듯 했어요. 쉼터, 임시 숙소, 술 끊기와 일 구하기를 거쳐야 마지막에 집을 줬죠.', None),
    ('2008년 핀란드는 순서를 뒤집었어요. 조건 없이, 집부터 먼저 줬죠.', '이천팔년 핀란드는 순서를 뒤집었어요. 조건 없이, 집부터 먼저 줬죠.'),
    ('하룻밤 침대가 아니라, 정식 임대 계약을 맺은 내 집이에요.', None)]),
  dict(chap=Q1, loc='senate', attrib=PEX, shots=[('clip', '25792544', 2)], lines=[
    ('집이 생기면 술을 끊고 일을 구하는 것도 그다음에 할 수 있다는 생각이에요. 이게 첫 번째 답이에요.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='alppikatu', here=1, mm=True, attrib=MBA, shots=[('ge', MB + 'm2_alppikatu.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('그런데 노숙인이 거의 없으려면, 집이 아주 많이 있어야 하죠. 그 집은 어디서 났을까요? 칼리오 언덕으로 올라가 보면, 이 건물이 있어요.', None)]),
  dict(chap=Q2, loc='alppikatu', attrib='알프피카투 25 · 헬싱키 시립박물관 · CC BY 4.0' + WC, note='세계경제포럼(Y재단)', shots=[('ge', FIT + 'hs1.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='81가구', t2='쉼터가 임대 아파트로'), lines=[
    ('알프피카투 25. 예전엔 구세군이 운영하던 남성 노숙인 숙소였어요. 지금은 81가구 임대 아파트예요.', '알프피카투 이십오. 예전엔 구세군이 운영하던 남성 노숙인 숙소였어요. 지금은 팔십일 가구 임대 아파트예요.')]),
  dict(chap=Q2, loc='alppikatu', attrib='OECD Observer(Y재단 유하 카키넨)', shots=[('anim', 'bars', dict(title='헬싱키 쉼터·숙소 침대', items=[('2008년', 600, '약 600개', 'ink', 0), ('지금(쉼터 한 곳)', 52, '52개', 'brass', 0)], src='출처  OECD Observer(Y재단)',
        side=dict(title=('쉼터 침대', 0), big=('600→52', 0), sub=('나머지는 집으로', 0))))], lines=[
    ('2008년 헬싱키엔 쉼터와 숙소 침대가 약 600개 있었어요. 지금 쉼터는 한 곳, 침대 52개뿐이에요.', '이천팔년 헬싱키엔 쉼터와 숙소 침대가 약 육백 개 있었어요. 지금 쉼터는 한 곳, 침대 오십이 개뿐이에요.'),
    ('나머지는 문 잠그는 내 집으로 바꿨어요. 쉼터를 집으로, 이게 두 번째 답이에요.', None)]),
  dict(chap=Q2, loc='alppikatu', attrib='칼리오 · 사진 Timo Noko · CC BY 2.0' + WC, shots=[('ge', FIT + 'hs5.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('비영리 Y재단은 동네마다 집을 사서, 노숙인에게 세를 줬어요. 한 동네에 몰지 않고 섞어서요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='alppikatu', attrib=PEX, shots=[('clip', '29121161', 2)], lines=[
    ('그럼 그 돈은 감당이 될까요? 놀랍게도, 집을 주는 쪽이 돈이 덜 들어요.', None)]),
  dict(chap=Q3, loc='alppikatu', attrib='핀란드 정부(finland.fi) · CBC', shots=[('anim', 'card', dict(title='집을 준 사람 한 명당', items=[('1만 5천 유로+', '해마다 줄어든 사회 비용', 0), ('응급실·쉼터·경찰', '덜 쓰게 된 곳', 0)]))], lines=[
    ('집이 생기면 응급실, 쉼터, 경찰에 드는 돈이 줄어요.', None),
    ('핀란드 연구로는, 한 사람에 해마다 1만 5천 유로 넘게 아꼈어요. 이게 세 번째 답이에요.', '핀란드 연구로는, 한 사람에 해마다 만 오천 유로 넘게 아꼈어요. 이게 세 번째 답이에요.')]),
  # 반전
  dict(chap=Q4, loc='senate', attrib=PEX, shots=[('clip', '38948120', 2)], lines=[
    ('그런데 반전이 있어요. 핀란드 노숙인이 다시 늘기 시작했어요.', None)]),
  dict(chap=Q4, loc='senate', attrib='Varke(2025) · Y재단', shots=[('anim', 'bars', dict(title='핀란드 노숙인(혼자 사는 사람)', items=[('2023년', 3429, '3,429명', 'ink', 0), ('2024년', 3806, '3,806명', 'ink', 0), ('2025년', 4579, '4,579명', 'brass', 0)], src='출처  Varke(핀란드 국가보조주택건설센터)',
        side=dict(title=('2025년', 0), big=('+20%', 0), sub=('역대 가장 큰 증가', 0))))], lines=[
    ('2024년, 12년 만에 처음 늘었고, 2025년엔 4,579명. 기록이 시작된 뒤 가장 크게 늘었어요.', '이천이십사년, 십이 년 만에 처음 늘었고, 이천이십오년엔 사천오백칠십구 명. 기록이 시작된 뒤 가장 크게 늘었어요.')]),
  dict(chap=Q4, loc='alppikatu', attrib='칼리오 · 사진 Ximonic · CC BY-SA 4.0' + WC, note='Y재단', shots=[('ge', FIT + 'hs8.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('집을 잃는 사람이 늘자, 집을 대 주는 속도가 따라가지 못한 거예요. 집 먼저도, 집이 있어야 하죠.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='senate', attrib=PEX, shots=[('clip', '34841434', 2)], lines=[
    ('다시 도심이에요.', None),
    ('헬싱키에 노숙인이 거의 없는 건, 조건 없이 먼저 집을 주고, 쉼터를 집으로 바꿔, 그 집을 계속 대 왔기 때문이에요.', None)]),
  dict(chap=Q5, loc='senate', attrib='보건복지부 2021년 노숙인 등의 실태조사', shots=[('anim', 'card', dict(title='우리 노숙인(2021)', items=[('8,956명', '전국 노숙인', 0), ('82%', '생활시설에 입소', 0)]))], lines=[
    ('우리 노숙인은 2021년 8,956명. 10명 중 8명은 생활시설에 살아요.', '우리 노숙인은 이천이십일년 팔천구백오십육 명. 열 명 중 여덟 명은 생활시설에 살아요.'),
    ('우리는 아직 쉼터가 먼저예요. 집이 먼저인 날은 올까요?', None)]),
  dict(chap=Q5, loc='senate', end=True, attrib=PEX, shots=[('clip', '29121159', 2)], lines=[
    ('다음 편은 인도 뭄바이. 세계에서 가장 비싼 집 옆에, 왜 거대한 판자촌이 있을까요?', None)]),
]

S1 = [
  dict(tag='헬싱키', loc='senate', shots=[('clip', '29237213', 2)], lines=[
      ('헬싱키엔 노숙인이 거의 없어요.', None, '노숙인')]),
  dict(tag='예전 방식', loc='senate', shots=[('anim', 'stairs', dict(steps=dict(stairs=0), labels=['거리', '쉼터', '임시 숙소', '술 끊기', '집']))], lines=[
      ('예전엔 조건을 다 채워야 집을 줬죠.', None, '조건')]),
  dict(tag='집 먼저', loc='senate', shots=[('anim', 'stairs', dict(steps=dict(stairs=0, first=0), labels=['거리', '쉼터', '임시 숙소', '술 끊기', '집']))], lines=[
      ('2008년부터는 집부터 먼저 줘요.', '이천팔년부터는 집부터 먼저 줘요.', '먼저')]),
  dict(tag='핀란드', loc='senate', shots=[FIN], sticker=dict(line=0, delay=0.8, t1='1987년 → 2024년', t2='1만 7천 → 3,806'), lines=[
      ('노숙인은 3,806명까지 줄었어요.', '노숙인은 삼천팔백육 명까지 줄었어요.', '3,806')]),
  dict(tag='헬싱키', loc='senate', end=True, shots=[('clip', '25792544', 2)], lines=[('그 집은 어디서 났을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='알프피카투 25', attrib='CC BY 4.0 · 헬싱키 시립박물관', loc='alppikatu', shots=[('ge', FITS + 'hs1.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('이 건물은 노숙인 숙소였어요.', None, '숙소')]),
  dict(tag='임대 아파트', attrib='CC BY 4.0 · 헬싱키 시립박물관', loc='alppikatu', shots=[('ge', FITS + 'hs1.jpg', 1.15, 1.35, 0.0, 0.0)], lines=[
      ('지금은 81가구 아파트예요.', '지금은 팔십일 가구 아파트예요.', '81가구')]),
  dict(tag='쉼터 침대', loc='alppikatu', shots=[('anim', 'bars', dict(title='헬싱키 쉼터 침대', items=[('2008년', 600, '약 600개', 'ink', 0), ('지금', 52, '52개', 'brass', 0)]))], lines=[
      ('쉼터 침대는 600개에서 52개로 줄었죠.', '쉼터 침대는 육백 개에서 오십이 개로 줄었죠.', '52개')]),
  dict(tag='칼리오', attrib='CC BY 2.0 · Timo Noko', loc='alppikatu', shots=[('ge', FITS + 'hs5.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='쉼터를', t2='집으로'), lines=[
      ('쉼터를 집으로 바꾼 거예요.', None, '집으로')]),
  dict(tag='헬싱키', loc='alppikatu', end=True, shots=[('clip', '29121161', 2)], lines=[('그 돈은 감당이 될까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='헬싱키', loc='senate', shots=[('clip', '38948131', 2)], lines=[
      ('집을 그냥 주면 돈이 많이 들까요?', None, '돈')]),
  dict(tag='사회 비용', loc='senate', shots=[('clip', '27554840', 2)], lines=[
      ('응급실, 쉼터, 경찰 비용이 줄어요.', None, '줄어요')]),
  dict(tag='한 사람당', loc='senate', shots=[('anim', 'card', dict(title='집을 준 사람 한 명당', items=[('1만 5천 유로+', '해마다 아낀 돈', 0)]))], lines=[
      ('한 사람에 해마다 1만 5천 유로 넘게요.', '한 사람에 해마다 만 오천 유로 넘게요.', '1만 5천')]),
  dict(tag='헬싱키', loc='senate', shots=[('clip', '32917330', 2)], sticker=dict(line=0, delay=0.8, t1='집을 주는 게', t2='더 싸다'), lines=[
      ('집을 주는 게 더 싼 거죠.', None, '더 싼')]),
  dict(tag='헬싱키', loc='senate', end=True, shots=[('clip', '34841434', 2)], lines=[('그런데 반전이 있어요. 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['헬싱키', '핀란드', '하우징퍼스트', '노숙인', '주거복지', '세계 도시 이야기', '도시의 비밀', '임대주택', '도시이야기', '브동산']

SOURCES = [
    ('Varke(핀란드 국가보조주택건설센터) — 2024년 혼자 사는 노숙인 3,806명(+377, 2012년 이후 첫 증가), 헬싱키 786명', 'https://www.varke.fi/en/statistics/homelessness/homeless-people-2024'),
    ('Varke — 2025년 4,579명(+773, +20%) / Y재단(2026.3) — 기록 이래 가장 큰 증가', 'https://www.varke.fi/en/statistics/homelessness/homeless-people-2025'),
    ('FEANTSA(유럽노숙인단체연합) 학술지 — 1987년 혼자 사는 노숙인 1만 7,110명·가구 1,370', 'https://feantsa.org/download/feantsa-ejh2009-evaluation-17348504052953189228.pdf?force=true'),
    ('OECD Observer(Y재단 유하 카키넨) — 2008년 국가 계획(PAAVO), 2008년 헬싱키 쉼터·숙소 침대 약 600개 → 쉼터 한 곳 52개', 'https://www.oecd.org/economics/housing-first-how-finland-is-ending-homelessness_aa39e88f-en'),
    ('세계경제포럼(2019) — 구세군 숙소였던 알프피카투 25, 81가구 임대 아파트', 'https://www.weforum.org/stories/2019/04/how-finland-is-tackling-homelessness/'),
    ('핀란드 정부(finland.fi) · CBC — 한 사람에 해마다 1만 5천 유로 이상 절약', 'https://finland.fi/?p=101177'),
    ('보건복지부 2021년 노숙인 등의 실태조사 — 노숙인 8,956명, 생활시설 입소 7,361명(82.2%)', 'https://newstomato.com/ReadNews.aspx?no=1115918'),
]
