# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.020 빈(오스트리아) — 새 형식(2026.12.18 Paul).
질문: 살기 좋은 도시 1위, 빈은 왜 월세가 쌀까?
  답 1(도심): 시가 집주인 — 시영주택 약 22만 채·50만 명 넘게, 시민 네 명 중 한 명
  답 2(카를 마르크스 호프): 100년 전 주택세 — 1923년, 가장 비싼 0.5%가 44.5%를 냈다 → 1930년 1.1km·1,382가구
  답 3: 사회주택이 빈 집의 43% — 민간 월세도 붙잡는다
  반전: 2004년을 끝으로 시영주택이 끊겼다가 2015년 다시 짓기로, 2019년 바바라 프라머 호프(120가구)
  처음 자리로: 도심 → 한국 장기공공임대 193만 호·8.42%(2024말)
"""
PH = '/home/claude/media/photos_vi6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_vi6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (16.25, 48.12, 16.55, 48.29)
STOPS = [('center', '도심'), ('kmh', '카를 마르크스 호프'), ('bph', '바바라 프라머 호프')]
Q0 = '질문  살기 좋은 도시 1위, 빈은 왜 월세가 쌀까'
Q1 = '답 1  시가 집주인'
Q2 = '질문 2  그 많은 집, 돈은 어디서'
Q3 = '질문 3  지금도 월세를 붙잡을까'
Q4 = '반전  빈도 멈춘 적이 있다'
Q5 = '다시 처음 자리'
RENT = ('anim', 'bars', dict(title='㎡당 평균 월세(2023)', items=[('빈', 10.5, '10.5유로', 'brass', 0), ('베를린', 17.2, '17.2유로', 'ink', 0), ('파리', 31.3, '31.3유로', 'ink', 0), ('런던', 33.8, '33.8유로', 'ink', 0)], src='출처  Deloitte(바덴뷔르템베르크 정치교육원 인용)'))

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='월세',
    story=['살기 좋은 도시 1위, 빈은 왜 월세가 쌀까?',
           '→ 답 1: 시가 집주인 — 시영주택 약 22만 채에 50만 명 넘게, 시민 네 명 중 한 명 → 그 많은 집, 돈은 어디서?',
           '→ 답 2: 100년 전 주택세 — 1923년 집 짓는 데만 쓰는 세금, 가장 비싼 0.5%가 44.5%를 냈고 1930년 카를 마르크스 호프 1.1km·1,382가구 → 지금도 월세를 붙잡을까?',
           '→ 답 3: 시영·비영리 사회주택이 빈 집의 43%, 민간 월세도 마음대로 못 올린다',
           '→ 반전: 2004년을 끝으로 새 시영주택이 끊겼다가 월세가 오르자 2015년 다시 짓기로, 2019년 바바라 프라머 호프 120가구',
           '답: 시가 세금으로 집을 짓고 지금도 짓기 때문에 월세가 싸다 — 우리 장기공공임대는 2024년 말 193만 호, 8.42%'],
    no=20, city='빈', country='오스트리아', slug='vienna', key='vi', series_id='CITY-020-VIENNA',
    title='살기 좋은 도시 1위, 빈은 왜 월세가 쌀까', subtitle='빈을 걸으며 찾은 세 겹의 답',
    yt_title='살기 좋은 도시 1위, 빈은 왜 월세가 쌀까 | 빈(오스트리아) · 세계 도시 이야기',
    title_options=['살기 좋은 도시 1위, 빈은 왜 월세가 쌀까 (추천)', '시민 넷 중 하나가 시영주택에 사는 도시', '100년 전 세금이 지은 집', '길이 1.1km 아파트', '런던의 3분의 1 월세'],
    shorts={'S1': ('런던의 3분의 1', '빈의 월세'), 'S2': ('100년 전 세금이', '지은 집'), 'S3': ('멈췄다가', '다시 짓는 집')},
    shorts_title={'S1': '런던의 3분의 1, 빈의 월세 | 빈(오스트리아) · 세계 도시 이야기',
                  'S2': '100년 전 세금이 지은 1.1km 아파트 | 빈(오스트리아) · 세계 도시 이야기',
                  'S3': '멈췄다가 다시 짓는 시영주택 | 빈(오스트리아) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_vi6/', geo='/home/claude/brond/scripts/dosi/ep20b-vienna/geo.json',
    work='/home/claude/work/ep20n/', center=(16.3731, 48.2085),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'vienna-rent-youtube', 'S1': 'vienna-rent-shorts-1', 'S2': 'vienna-rent-shorts-2', 'S3': 'vienna-rent-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/vienna-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'Austriantraveler, 「Gemeindebau III - Riesgasse 4」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Herbert Josl, 「Bieler-Hof Wien 21., Gedenktafel」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Thomas Ledl, 「Karl Marx Hof」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Clemens Mosch, 「Barbaraprammerhof」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Gugerell, 「Wien 22 Seestadt Aspern」 · CC0 · Wikimedia Commons'],
    yt_intro='오스트리아 빈은 2022년부터 3년 연속 세계에서 가장 살기 좋은 도시로 꼽혔는데, 월세는 ㎡당 평균 10.5유로로 런던의 3분의 1 수준이에요. 빈은 왜 월세가 쌀까요? 도심에서 카를 마르크스 호프, 그리고 새 시영주택까지 걸으며 답을 세 겹으로 찾아봤어요 — 시가 집주인, 100년 전 주택세, 그리고 빈 집의 43%.',
    shorts_desc={'S1': '빈의 월세는 2023년 ㎡당 평균 10.5유로로, 런던(33.8유로)의 3분의 1 수준이에요. 빈시가 가진 시영주택만 약 22만 채, 시민 네 명 중 한 명이 살아요.\n출처: Deloitte, 빈시 주택공사(Wiener Wohnen)',
                 'S2': '빈은 1923년 집 짓는 데만 쓰는 주택세를 만들었어요. 가장 비싼 집 0.5%가 세금의 44.5%를 냈고, 그 돈으로 1930년 길이 1.1km, 1,382가구의 카를 마르크스 호프를 지었죠.\n출처: Austria-Forum, Wikipedia',
                 'S3': '빈도 2004년을 끝으로 새 시영주택이 끊겼었어요. 월세가 오르자 2015년 다시 짓기로 했고, 2019년 바바라 프라머 호프 120가구가 문을 열었죠.\n출처: 빈시 사회주택(socialhousing.wien), ORF'},
    thumbs=dict(LONG=dict(img=CM + 'vi2.jpg', cx=0.5, lines=['살기 좋은 도시 1위', '빈은 왜', '월세가 쌀까'], sub='㎡당 월세 ', accent='10.5유로', credit='사진 Thomas Ledl · CC BY-SA 4.0'),
                LONG_B=dict(img=CM + 'vi26.jpg', cx=0.5, lines=['100년 전', '세금이', '지은 집'], sub='1923년 ', accent='주택세', credit='사진 Herbert Josl · CC BY-SA 3.0'),
                LONG_C=dict(img=CM + 'pxf_17138404.jpg', cx=0.5, lines=['시민 넷 중', '하나가', '시영주택에'], sub='시가 가진 집 ', accent='22만 채', credit='영상 Pexels'),
                S1=dict(kind='photo', img=CM + 'pxf_17138404.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='10.5유로', small='빈의 ㎡당 월세'),
                S2=dict(kind='photo', img=FITS + 'vi2.jpg', credit='사진 Thomas Ledl · CC BY-SA 4.0', cx=0.5, cy=0.5, big='1.1km', small='100년 전 세금이 지은 집'),
                S3=dict(kind='photo', img=FITS + 'vi9.jpg', credit='사진 Clemens Mosch · CC BY-SA 4.0', cx=0.5, cy=0.5, big='2015년', small='다시 짓는 시영주택')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='center', label='도심', at=0, d=0.2, color='brass', r=8, off=(1, 0.3), lcolor='brass', size=26),
             dict(p='kmh', label='카를 마르크스 호프', at=0, d=0.7, color='ink', r=7, off=(-1, -0.4), anchor='rm', lcolor='ink', size=24),
             dict(p='bph', label='바바라 프라머 호프', at=0, d=1.2, color='ink', r=7, off=(1, 0.3), lcolor='ink', size=24),
             dict(p='seestadt', label='제슈타트 아스페른', at=0, d=1.5, color='ink', r=6, off=(0, -1.1), anchor='mm', lcolor='soft', size=22)],
    texts=[dict(s='도나우강', p=(16.44, 48.205), at=0, size=22, color='soft', alpha=0.7)],
    side=dict(title=('살기 좋은 도시 1위', 0), big=('3년 연속', 0), sub=('2022~2024년(EIU)', 0))))

LONG = [
  dict(chap=Q0, loc='center', title=True, attrib=PEX, shots=[('clip', '17138404', 2), ('clip', '17138411', 1)], lines=[
    ('오스트리아 빈. 2022년부터 3년 연속, 세계에서 가장 살기 좋은 도시로 꼽혔어요.', '오스트리아 빈. 이천이십이년부터 삼 년 연속, 세계에서 가장 살기 좋은 도시로 꼽혔어요.'),
    ('그런데 이 도시는, 월세도 싸요.', None)]),
  dict(chap=Q0, loc='center', attrib='Deloitte(바덴뷔르템베르크 정치교육원 인용)', shots=[RENT], lines=[
    ('2023년 빈의 월세는 ㎡당 평균 10.5유로. 런던의 3분의 1 수준이에요.', '이천이십삼년 빈의 월세는 제곱미터당 평균 십 점 오 유로. 런던의 삼분의 일 수준이에요.')]),
  dict(chap=Q0, loc='vienna', attrib=OSM, note=SELF, shots=[ARRIVE], lines=[
    ('살기 좋은 도시 1위, 빈은 왜 월세가 쌀까요?', '살기 좋은 도시 일 위, 빈은 왜 월세가 쌀까요?'),
    ('답을 찾아 도심에서 시작해, 카를 마르크스 호프를 지나 새 시영주택까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='center', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm3_center.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 빈 도심이에요.', None),
    ('궁전과 성당 사이로, 오래된 집들이 빼곡하죠.', None)]),
  dict(chap=Q1, loc='center', attrib=PEX, shots=[('clip', '17138419', 2)], lines=[
    ('그런데 이 도시엔, 아주 큰 집주인이 하나 있어요. 바로 빈시예요.', None)]),
  dict(chap=Q1, loc='center', attrib='빈시 주택공사(Wiener Wohnen) · Wikipedia', shots=[('anim', 'card', dict(title='빈 시영주택(게마인데바우)', items=[('22만 채', '시가 가진 집', 0), ('4명 중 1명', '시영주택에 사는 시민', 1)]))], lines=[
    ('빈시가 직접 가진 집만 약 22만 채, 50만 명 넘게 살아요.', '빈시가 직접 가진 집만 약 이십이만 채, 오십만 명 넘게 살아요.'),
    ('시민 네 명 중 한 명이, 시가 집주인인 집에 사는 거죠. 이게 첫 번째 답이에요.', None)]),
  dict(chap=Q1, loc='center', attrib='시영주택 · 사진 Austriantraveler · CC BY-SA 3.0' + WC, note='바덴뷔르템베르크 정치교육원', shots=[('ge', FIT + 'vi16.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('보증금도, 중개 수수료도 없이, 기한 없는 계약으로 살 수 있어요.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='center', attrib=PEX, shots=[('clip', '17138408', 3)], lines=[
    ('그런데 그 많은 집을 지은 돈은, 어디서 났을까요?', None)]),
  dict(chap=Q2, loc='center', attrib='주택세 기념판 · 사진 Herbert Josl · CC BY-SA 3.0' + WC, note='ORF · 빈시 사회주택', shots=[('ge', FIT + 'vi26.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='1923년', t2='집 짓는 데만 쓰는 세금'), lines=[
    ('답은 100년 전 세금이에요. 1923년 빈은, 집 짓는 데만 쓰는 주택세를 만들었어요.', '답은 백 년 전 세금이에요. 천구백이십삼년 빈은, 집 짓는 데만 쓰는 주택세를 만들었어요.'),
    ('건물 벽엔 지금도, 주택세로 지었다는 글귀가 남아 있죠.', None)]),
  dict(chap=Q2, loc='center', attrib='Austria-Forum', shots=[('anim', 'bars', dict(title='1923년 주택세, 누가 냈나', items=[('가장 비싼 0.5% 집', 44.5, '44.5%', 'brass', 0), ('나머지 99.5% 집', 55.5, '55.5%', 'ink', 0)], src='출처  Austria-Forum',
        side=dict(title=('가장 비싼 0.5%가', 0), big=('44.5%', 0), sub=('세금의 거의 절반', 0))))], lines=[
    ('세금은 가장 비싼 집 0.5%가, 전체의 44.5%를 냈어요.', '세금은 가장 비싼 집 영 점 오 퍼센트가, 전체의 사십사 점 오 퍼센트를 냈어요.'),
    ('큰 저택과 사치품에 세금을 매겨, 노동자의 집을 지은 거죠. 이게 두 번째 답이에요.', None)]),
  dict(chap=Q2, loc='kmh', here=1, mm=True, attrib=MBA, shots=[('ge', MB + 'm1_kmh.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('그렇게 지은 대표 집이, 카를 마르크스 호프예요.', None)]),
  dict(chap=Q2, loc='kmh', attrib='카를 마르크스 호프 · 사진 Thomas Ledl · CC BY-SA 4.0' + WC, note='Wikipedia · Designing Buildings', shots=[('ge', FIT + 'vi2.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='1.1km', t2='1,382가구'), lines=[
    ('1930년에 완공된 이 집은, 길이가 1.1km. 1,382가구가 살 수 있게 지었어요.', '천구백삼십년에 완공된 이 집은, 길이가 일 점 일 킬로미터. 천삼백팔십이 가구가 살 수 있게 지었어요.'),
    ('땅의 18.5%에만 건물을 짓고, 나머지는 마당과 놀이터로 남겼죠.', '땅의 십팔 점 오 퍼센트에만 건물을 짓고, 나머지는 마당과 놀이터로 남겼죠.')]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='center', attrib=PEX, shots=[('clip', '37635021', 2)], lines=[
    ('그럼 지금도, 이런 집들이 월세를 붙잡고 있을까요?', None)]),
  dict(chap=Q3, loc='center', attrib='The International(2025)', shots=[('anim', 'bars', dict(title='빈의 집, 누가 빌려주나', items=[('사회주택(시영·비영리)', 43, '43%', 'brass', 0), ('민간 임대', 33, '33%', 'ink', 0)], src='출처  The International(빈 주택 재고 기준)',
        side=dict(title=('사회주택', 0), big=('43%', 0), sub=('시영주택 + 비영리 조합', 0))))], lines=[
    ('네. 시영주택에 비영리 조합이 지은 사회주택까지 합치면, 빈 집의 43%예요.', '네. 시영주택에 비영리 조합이 지은 사회주택까지 합치면, 빈 집의 사십삼 퍼센트예요.'),
    ('싼 집이 이만큼 많으니, 민간 집주인도 월세를 마음대로 올리기 어렵죠. 이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='center', attrib=PEX, shots=[('clip', '37125720', 3)], lines=[
    ('그런데 반전이 있어요. 빈도 한때, 시영주택 짓기를 멈췄어요.', None)]),
  dict(chap=Q4, loc='center', attrib='빈시 사회주택(socialhousing.wien)', shots=[('anim', 'card', dict(title='빈 시영주택, 멈췄다가 다시', items=[('2004년', '마지막 새 시영주택', 0), ('2015년', '다시 짓기로(4,000채)', 1)]))], lines=[
    ('2004년을 끝으로 새 시영주택이 끊겼고, 그사이 월세는 올랐어요.', '이천사년을 끝으로 새 시영주택이 끊겼고, 그사이 월세는 올랐어요.'),
    ('그래서 2015년, 시영주택 4,000채를 다시 짓기로 했죠.', '그래서 이천십오년, 시영주택 사천 채를 다시 짓기로 했죠.')]),
  dict(chap=Q4, loc='bph', here=2, mm=True, attrib='바바라 프라머 호프 · 사진 Clemens Mosch · CC BY-SA 4.0' + WC, note='ORF(2019)', shots=[('ge', FIT + 'vi9.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='120가구', t2='15년 만의 새 시영주택'), lines=[
    ('2019년, 15년 만의 새 시영주택 바바라 프라머 호프가 문을 열었어요. 120가구예요.', '이천십구년, 십오 년 만의 새 시영주택 바바라 프라머 호프가 문을 열었어요. 백이십 가구예요.')]),
  dict(chap=Q4, loc='seestadt', attrib='제슈타트 아스페른 · 사진 Gugerell · CC0' + WC, note='IBA Wien', shots=[('ge', FIT + 'vi36.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('지금도 새 동네가 생기면, 그 안에 시영주택이 다시 들어서고 있어요.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='center', attrib=PEX, shots=[('clip', '37635022', 2)], lines=[
    ('다시 도심이에요.', None),
    ('빈의 월세가 싼 건, 100년 전 세금으로 시가 집을 짓고, 지금도 짓기 때문이에요.', '빈의 월세가 싼 건, 백 년 전 세금으로 시가 집을 짓고, 지금도 짓기 때문이에요.'),
    ('살기 좋은 도시는, 집을 시장에만 맡기지 않은 도시였죠.', None)]),
  dict(chap=Q5, loc='center', attrib='e-나라지표 임대주택 재고(국토교통부)', shots=[('anim', 'card', dict(title='우리의 장기공공임대(2024년 말)', items=[('193만 호', '장기공공임대 재고', 0), ('8.42%', '전체 주택 중', 0)]))], lines=[
    ('우리 장기공공임대주택은 2024년 말 193만 호, 전체 주택의 8.42%예요.', '우리 장기공공임대주택은 이천이십사년 말 백구십삼만 호, 전체 주택의 팔 점 사이 퍼센트예요.'),
    ('빈은 네 명 중 한 명이 시영주택에 살아요. 우리는 그 길의 어디쯤 와 있을까요?', None)]),
  dict(chap=Q5, loc='center', end=True, attrib=PEX, shots=[('clip', '17138410', 2)], lines=[
    ('다음 편은 암스테르담. 암스테르담 집은 왜 좁고 앞으로 기울어 있을까요?', None)]),
]

S1 = [
  dict(tag='빈', loc='center', shots=[('clip', '17138404', 2)], lines=[
      ('살기 좋은 도시 1위였던 빈은 월세도 싸요.', '살기 좋은 도시 일 위였던 빈은 월세도 싸요.', '월세')]),
  dict(tag='㎡당 월세', loc='center', shots=[RENT], lines=[
      ('㎡당 10.5유로, 런던의 3분의 1이죠.', '제곱미터당 십 점 오 유로, 런던의 삼분의 일이죠.', '10.5유로')]),
  dict(tag='시영주택', attrib='CC BY-SA 3.0 · Austriantraveler', loc='center', shots=[('ge', FITS + 'vi16.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('빈시가 가진 집만 약 22만 채예요.', '빈시가 가진 집만 약 이십이만 채예요.', '22만 채')]),
  dict(tag='빈', loc='center', shots=[('clip', '17138419', 2)], sticker=dict(line=0, delay=0.8, t1='시민 넷 중 하나', t2='시가 집주인'), lines=[
      ('시민 네 명 중 한 명이 시영주택에 살죠.', None, '네 명')]),
  dict(tag='빈', loc='center', end=True, shots=[('clip', '17138408', 3)], lines=[('그 돈은 어디서 났을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='주택세', attrib='CC BY-SA 3.0 · Herbert Josl', loc='center', shots=[('ge', FITS + 'vi26.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('빈은 1923년 집 짓는 데만 쓰는 세금을 만들었어요.', '빈은 천구백이십삼년 집 짓는 데만 쓰는 세금을 만들었어요.', '1923년')]),
  dict(tag='주택세', loc='center', shots=[('anim', 'bars', dict(title='1923년 주택세', items=[('가장 비싼 0.5%', 44.5, '44.5%', 'brass', 0), ('나머지 99.5%', 55.5, '55.5%', 'ink', 0)]))], lines=[
      ('가장 비싼 집 0.5%가 44.5%를 냈죠.', '가장 비싼 집 영 점 오 퍼센트가 사십사 점 오 퍼센트를 냈죠.', '44.5%')]),
  dict(tag='카를 마르크스 호프', attrib='CC BY-SA 4.0 · Thomas Ledl', loc='kmh', shots=[('ge', FITS + 'vi2.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('그 돈으로 길이 1.1km 집을 지었어요.', '그 돈으로 길이 일 점 일 킬로미터 집을 지었어요.', '1.1km')]),
  dict(tag='1930년', loc='kmh', shots=[('ge', MB + 'm1_kmh.jpg', 1.0, 1.3, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='1,382가구', t2='100년 전 세금으로'), lines=[
      ('1,382가구, 1930년 완공이에요.', '천삼백팔십이 가구, 천구백삼십년 완공이에요.', '1,382')]),
  dict(tag='빈', loc='center', end=True, shots=[('clip', '37635021', 2)], lines=[('지금도 월세를 붙잡을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='빈', loc='center', shots=[('clip', '37125720', 3)], lines=[
      ('빈도 한때 시영주택 짓기를 멈췄어요.', None, '멈췄')]),
  dict(tag='시영주택', loc='center', shots=[('anim', 'card', dict(title='멈췄다가 다시', items=[('2004년', '마지막 새 시영주택', 0), ('2015년', '다시 짓기로', 0)]))], lines=[
      ('2004년에 끊겼다가, 2015년 다시 짓기로 했죠.', '이천사년에 끊겼다가, 이천십오년 다시 짓기로 했죠.', '2015년')]),
  dict(tag='바바라 프라머 호프', attrib='CC BY-SA 4.0 · Clemens Mosch', loc='bph', shots=[('ge', FITS + 'vi9.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('2019년 15년 만의 새 시영주택이 열렸어요.', '이천십구년 십오 년 만의 새 시영주택이 열렸어요.', '15년')]),
  dict(tag='제슈타트 아스페른', attrib='CC0 · Gugerell', loc='seestadt', shots=[('ge', FITS + 'vi36.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='지금도', t2='다시 짓는다'), lines=[
      ('새 동네마다 다시 들어서고 있죠.', None, '새 동네')]),
  dict(tag='빈', loc='center', end=True, shots=[('clip', '37635022', 2)], lines=[('우리 공공임대는 어디쯤일까요? 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['빈', '비엔나', '오스트리아', '시영주택', '사회주택', '세계 도시 이야기', '도시의 비밀', '월세', '공공임대', '도시이야기', '브동산']

SOURCES = [
    ('CNN(KEYT 전재, 2025.6.16) — EIU 살기 좋은 도시 빈 2022~2024년 3년 연속 1위, 2025년 공동 2위', 'https://keyt.com/news/2025/06/16/worlds-most-liveable-city-for-2025-revealed/'),
    ('바덴뷔르템베르크 정치교육원(Deloitte 인용) — 2023년 ㎡당 월세 빈 10.5·런던 33.8·파리 31.3·베를린 17.2유로, 시영주택은 기한 없는 계약·중개수수료·보증금 없음', 'https://www.lpb-bw.de/wohnen-vorbild-wien'),
    ('Wikipedia「List of Gemeindebauten in Vienna」 — 빈시 약 22만 채, 2,300여 단지, 50만 명 넘게', 'https://en.wikipedia.org/wiki/List_of_Gemeindebauten_in_Vienna'),
    ('빈시 주택공사(Wiener Wohnen) — 2021년 시민 네 명 중 한 명이 시영주택에', 'https://www.wienerwohnen.at/dam/jcr:5168c464-cbe2-47bf-a8b5-51ef7d42ae0e/WW10720-Wiener-Gemeindebau-WEB-english.pdf'),
    ('Austria-Forum — 1923년 주택세, 가장 비싼 0.5%가 세금의 44.5%', 'https://austria-forum.org/af/AustriaWiki/Gemeindebau'),
    ('Wikipedia「Karl-Marx-Hof」 — 1927~1930, 1,382가구, 대지의 18.5%만 건물 / Designing Buildings — 길이 1,100m', 'https://en.wikipedia.org/wiki/Karl-Marx-Hof'),
    ('The International — 빈 주택의 43%가 사회주택, 33%가 민간 임대', 'https://www.theinternational.at/?p=9302'),
    ('빈시 사회주택(socialhousing.wien) — 마지막 시영주택 2004년, 2015년 4,000채 다시 짓기로', 'https://socialhousing.wien/city-profile/history'),
    ('ORF(2019) — 첫 새 시영주택 바바라 프라머 호프 120가구', 'https://wien.orf.at/stories/3020259/'),
    ('e-나라지표(국토교통부) — 장기공공임대 재고 193.1만 호, 총주택 대비 8.42%(2024년 말)', 'https://www.index.go.kr/unify/idx-info.do?idxCd=1232'),
]
