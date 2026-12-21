# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.022 파리(프랑스) — 새 형식(2026.12.18 Paul).
질문: 파리 건물은 왜 다 같은 높이, 같은 색일까?
  답 1(마레 → 오페라 거리): 오스만 대개조(1853~1870) — 넓은 길도 5m이던 골목을 밀고 대로를 냄
  답 2(오스만 대로): 길 폭이 높이를 정함 — 1859년 규칙, 길 폭 20m 넘으면 앞면 높이 20m, 지붕은 45도 선 안
  답 3: 같은 색은 같은 돌 — 루테티아 석회암 '파리의 돌', 파리 땅 밑 옛 채석장 약 300km
  반전: 1973년 몽파르나스 타워 210m → 1977년 높이 제한 → 2010년 완화 → 2023년 다시 37m
  처음 자리로: 오스만 대로 → 서울은 2023년 '35층 룰'을 없앴다
"""
PH = '/home/claude/media/photos_pa6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_pa6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 축척과 다름'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (2.29, 48.83, 2.38, 48.885)
STOPS = [('marais', '마레'), ('opera', '오페라 거리'), ('haussmann', '오스만 대로'), ('montparnasse', '몽파르나스')]
Q0 = '질문  파리 건물은 왜 다 같은 높이일까'
Q1 = '답 1  한꺼번에 다시 지은 도시'
Q2 = '질문 2  높이는 누가 정했지'
Q3 = '질문 3  색은 왜 같지'
Q4 = '반전  선을 넘은 탑'
Q5 = '다시 처음 자리'
def gab(steps, **kw):
    d = dict(steps=steps); d.update(kw); return ('anim', 'gabarit', d)

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='같은 높이',
    story=['파리 건물은 왜 다 같은 높이, 같은 색일까?',
           '→ 답 1: 한꺼번에 다시 지은 도시 — 오스만 대개조(1853~1870), 넓은 길도 5m이던 골목을 밀고 대로를 냈다 → 그럼 높이는 누가 정했지?',
           '→ 답 2: 길 폭이 높이를 정했다 — 1859년 규칙, 길 폭 20m 넘으면 앞면 20m, 지붕은 45도 선 안 → 그럼 색은 왜 같지?',
           '→ 답 3: 같은 돌 — 파리 땅에서 캔 루테티아 석회암 \'파리의 돌\', 땅 밑엔 옛 채석장 약 300km',
           '→ 반전: 1973년 210m 몽파르나스 타워가 선을 넘자 1977년 높이 제한, 2010년 풀었다가 2023년 다시 37m',
           '답: 한 번에 다시 짓고, 길 폭으로 높이를 정하고, 같은 돌을 썼다 — 서울은 같은 해 35층 룰을 없앴다'],
    no=22, city='파리', country='프랑스', slug='paris', key='pa', series_id='CITY-022-PARIS',
    title='파리 건물은 왜 다 같은 높이, 같은 색일까', subtitle='파리를 걸으며 찾은 세 겹의 답',
    yt_title='파리 건물은 왜 다 같은 높이, 같은 색일까 | 파리(프랑스) · 세계 도시 이야기',
    title_options=['파리 건물은 왜 다 같은 높이, 같은 색일까 (추천)', '길 폭 20m, 높이 20m', '파리 땅 밑 300km의 비밀', '선을 넘은 탑, 몽파르나스', '파리는 왜 고층을 다시 막았나'],
    shorts={'S1': ('한꺼번에', '다시 지은 도시'), 'S2': ('길 폭 20m', '높이 20m'), 'S3': ('파리 땅 밑', '300km')},
    shorts_title={'S1': '한꺼번에 다시 지은 도시, 파리 | 파리(프랑스) · 세계 도시 이야기',
                  'S2': '길 폭 20m면 높이 20m | 파리(프랑스) · 세계 도시 이야기',
                  'S3': '파리 건물이 같은 색인 이유, 땅 밑 300km | 파리(프랑스) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_pa6/', geo='/home/claude/brond/scripts/dosi/ep22b-paris/geo.json',
    work='/home/claude/work/ep22n/', center=(2.3400, 48.8640),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'paris-height-youtube', 'S1': 'paris-height-shorts-1', 'S2': 'paris-height-shorts-2', 'S3': 'paris-height-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(기록사진·CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/paris-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'Charles Marville, 「Rue Tirechape」(1853~70) · 퍼블릭 도메인 · Wikimedia Commons',
                   'Charles Marville, 「Rue Tiquetonne」 · CC0(Paris Musées) · Wikimedia Commons',
                   'Charles Marville, 「Percement de l\'avenue de l\'Opéra」 · CC0(Paris Musées) · Wikimedia Commons',
                   'Chabe01, 「Immeuble 59 boulevard Haussmann」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Pierre-Henry Muller, 「Mineralogical double staircase in the catacombs of Paris」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Holomanga, 「Tour Montparnasse 20250513」 · CC0 · Wikimedia Commons',
                   'Thbz, 「Remote view of the Tour Montparnasse & Eiffel Tower」 · CC BY-SA 3.0 · Wikimedia Commons'],
    yt_intro='하늘에서 본 파리는 건물들이 거의 같은 높이, 같은 크림색이에요. 왜 그럴까요? 옛 골목이 남은 마레에서 오페라 거리, 오스만 대로, 그리고 몽파르나스까지 걸으며 답을 세 겹으로 찾아봤어요 — 한꺼번에 다시 지은 도시, 길 폭이 정한 높이, 그리고 땅 밑에서 캔 같은 돌.',
    shorts_desc={'S1': '170여 년 전 파리는 넓은 길도 폭 5m 남짓인 골목 도시였어요. 1853~1870년 오스만 대개조로 골목을 밀고 대로를 내며 도시를 한꺼번에 다시 지었죠.\n출처: Wikipedia(Haussmann\'s renovation of Paris), Charles Marville 기록사진',
                 'S2': '1859년 파리 규칙은 길 폭이 20m 넘는 길에서 건물 앞면을 20m까지 허용했고, 지붕은 45도 선 안에 두게 했어요. 그래서 처마 높이가 나란히 맞춰졌죠.\n출처: 파리 도시계획 규정(1859년 7월 27일 규칙)',
                 'S3': '파리 건물의 크림색은 파리 땅에서 캔 루테티아 석회암, \'파리의 돌\'이에요. 파리 땅 밑엔 그 돌을 캔 옛 채석장이 약 300km 남아 있어요.\n출처: 파리 카타콤, Sortiraparis'},
    thumbs=dict(LONG=dict(img=CM + 'pa5.jpg', cx=0.5, lines=['파리 건물은', '왜 다 같은', '높이일까'], sub='길 폭 20m = ', accent='높이 20m', credit='사진 Chabe01 · CC BY-SA 4.0'),
                LONG_B=dict(img=CM + 'pa3.jpg', cx=0.5, lines=['골목을 밀고', '다시 지은', '도시'], sub='1853~1870 ', accent='오스만', credit='사진 Charles Marville · CC0'),
                LONG_C=dict(img=CM + 'pa10.jpg', cx=0.5, lines=['파리 땅 밑', '300km의', '비밀'], sub='같은 색, ', accent='같은 돌', credit='사진 Pierre-Henry Muller · CC BY-SA 3.0'),
                S1=dict(kind='photo', img=FITS + 'pa1.jpg', credit='사진 Charles Marville · 퍼블릭 도메인', cx=0.5, cy=0.5, big='5m', small='옛 파리의 골목 폭'),
                S2=dict(kind='photo', img=FITS + 'pa5.jpg', credit='사진 Chabe01 · CC BY-SA 4.0', cx=0.5, cy=0.5, big='20m', small='길 폭만큼의 높이'),
                S3=dict(kind='photo', img=FITS + 'pa10.jpg', credit='사진 Pierre-Henry Muller · CC BY-SA 3.0', cx=0.5, cy=0.5, big='300km', small='땅 밑 옛 채석장')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='marais', label='마레', at=0, d=0.2, color='brass', r=8, off=(1, 0.3), lcolor='brass', size=26),
             dict(p='opera', label='오페라 거리', at=0, d=0.6, color='ink', r=7, off=(1, -0.4), lcolor='ink', size=24),
             dict(p='haussmann', label='오스만 대로', at=0, d=1.0, color='ink', r=7, off=(-1, -0.4), anchor='rm', lcolor='ink', size=24),
             dict(p='montparnasse', label='몽파르나스', at=0, d=1.4, color='ink', r=7, off=(1, 0.3), lcolor='ink', size=24)],
    texts=[dict(s='센강', p=(2.335, 48.857), at=0, size=22, color='soft', alpha=0.7)],
    side=dict(title=('오스만 대개조', 0), big=('17년', 0), sub=('1853~1870년', 0))))

LONG = [
  dict(chap=Q0, loc='opera', title=True, attrib=PEX, shots=[('clip', '34320654', 2), ('clip', '35317706', 1)], lines=[
    ('프랑스 파리. 하늘에서 보면, 건물들이 거의 같은 높이예요.', None),
    ('색도 비슷하죠. 크림색 벽에, 회색 지붕.', None)]),
  dict(chap=Q0, loc='opera', attrib=PEX, shots=[('clip', '40802983', 2)], lines=[
    ('파리 건물은 왜 다 같은 높이, 같은 색일까요?', None)]),
  dict(chap=Q0, loc='paris', attrib=OSM, note=SELF, shots=[ARRIVE], lines=[
    ('옛 골목이 남은 마레에서 시작해, 오페라 거리와 오스만 대로를 지나 몽파르나스까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='marais', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm7_marais.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 마레예요. 길이 구불구불하고 좁죠. 170여 년 전 파리는 대부분 이랬어요.', '먼저 도착한 곳은 마레예요. 길이 구불구불하고 좁죠. 백칠십여 년 전 파리는 대부분 이랬어요.')]),
  dict(chap=Q1, loc='marais', attrib='옛 파리 골목 · 사진 Charles Marville · 퍼블릭 도메인' + WC, note='Wikipedia(Haussmann\'s renovation of Paris)', shots=[('ge', FIT + 'pa1.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='5m', t2='넓은 길도 이 정도'), lines=[
    ('당시 기록을 보면, 시내 한복판은 넓은 길도 폭 5m 남짓이었어요.', '당시 기록을 보면, 시내 한복판은 넓은 길도 폭 오 미터 남짓이었어요.'),
    ('마차가 겨우 지나가고, 햇빛도 잘 들지 않았죠. 사진가 샤를 마르빌이, 사라지기 전 이 골목들을 찍어 남겼어요.', None)]),
  dict(chap=Q1, loc='opera', here=1, mm=True, attrib='오페라 거리 공사 · 사진 Charles Marville · CC0' + WC, shots=[('ge', FIT + 'pa3.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그래서 1853년부터 17년 동안, 센 지사 오스만이 도시를 크게 뜯어고쳤어요.', '그래서 천팔백오십삼년부터 십칠 년 동안, 센 지사 오스만이 도시를 크게 뜯어고쳤어요.'),
    ('골목을 밀고, 그 자리에 곧고 넓은 대로를 냈죠.', None)]),
  dict(chap=Q1, loc='opera', attrib=MBA, shots=[('ge', MB + 'm3_etoile.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
    ('대로를 따라 새 건물이 한꺼번에 들어섰어요. 한 번에 다시 지은 도시라 닮을 수밖에 없죠. 이게 첫 번째 답이에요.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='haussmann', here=2, mm=True, attrib=PEX, shots=[('clip', '35317708', 2)], lines=[
    ('그런데 한꺼번에 지었다고, 높이까지 똑같아질까요? 높이는 누가 정했을까요?', None)]),
  dict(chap=Q2, loc='haussmann', note=SELF, attrib='파리 도시계획 규정(1859)', shots=[gab(dict(old=0, wide=0, rule=1), side=dict(title=('높이 = 길 폭', 0), big=('20m', 1), sub=('1859년 규칙', 1)))], lines=[
    ('답은 길 폭이에요. 길이 넓을수록 건물을 높이 지을 수 있었어요.', None),
    ('1859년 규칙은, 폭 20m가 넘는 길에서 건물 앞면을 20m까지 허용했어요. 지붕은 45도 선 안에 두게 했고요.', '천팔백오십구년 규칙은, 폭 이십 미터가 넘는 길에서 건물 앞면을 이십 미터까지 허용했어요. 지붕은 사십오 도 선 안에 두게 했고요.')]),
  dict(chap=Q2, loc='haussmann', attrib='오스만 대로 건물 · 사진 Chabe01 · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'pa5.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그래서 같은 길의 처마 높이가 나란히 맞춰졌어요. 발코니 줄까지 이어지죠. 이게 두 번째 답이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='haussmann', attrib=PEX, shots=[('clip', '35317701', 2)], lines=[
    ('그럼 색은 왜 같을까요? 답은 땅 밑에 있어요.', None)]),
  dict(chap=Q3, loc='montparnasse', note=SELF, attrib='파리 카타콤 · Sortiraparis', shots=[gab(dict(wide=0, rule=0, stone=0), side=dict(title=('땅 밑 채석장', 0), big=('300km', 0), sub=('옛 갱도', 0)))], lines=[
    ('파리 건물은 대부분 같은 돌로 지었어요. 파리 땅에서 캔 석회암, 파리의 돌이에요.', None),
    ('파리 땅 밑엔 그 돌을 캐낸 옛 채석장이 약 300km나 남아 있어요.', '파리 땅 밑엔 그 돌을 캐낸 옛 채석장이 약 삼백 킬로미터나 남아 있어요.')]),
  dict(chap=Q3, loc='montparnasse', attrib='카타콤 계단 · 사진 Pierre-Henry Muller · CC BY-SA 3.0' + WC, shots=[('ge', FIT + 'pa10.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그 일부가 지금의 카타콤이에요. 도시를 지은 돌이 도시 아래에서 나왔으니, 색이 같을 수밖에 없죠. 이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='montparnasse', here=3, mm=True, attrib='몽파르나스 타워 · 사진 Holomanga · CC0' + WC, note='파리시', shots=[('ge', FIT + 'pa8.jpg', 1.0, 1.15, 0.0, -0.2)], caption=dict(line=0, t1='210m', t2='1973년 몽파르나스 타워'), lines=[
    ('그런데 반전이 있어요. 1973년, 이 선을 크게 넘은 건물이 섰어요. 높이 210m, 몽파르나스 타워예요.', '그런데 반전이 있어요. 천구백칠십삼년, 이 선을 크게 넘은 건물이 섰어요. 높이 이백십 미터, 몽파르나스 타워예요.')]),
  dict(chap=Q4, loc='montparnasse', attrib=PEX, shots=[('clip', '40802987', 2)], lines=[
    ('파리 사람들은 이 탑을 좋아하지 않았어요. 그래서 1977년, 시내 건물 높이를 다시 묶었죠.', '파리 사람들은 이 탑을 좋아하지 않았어요. 그래서 천구백칠십칠년, 시내 건물 높이를 다시 묶었죠.')]),
  dict(chap=Q4, loc='montparnasse', attrib='Dezeen · Euronews(2023)', shots=[('anim', 'card', dict(title='파리 새 건물 높이 제한', items=[('1977년', '높이 제한', 0), ('2010년', '풀었다가', 0), ('2023년', '다시 37m', 0)]))], lines=[
    ('2010년엔 잠시 풀었지만, 2023년 다시 37m로 되돌렸어요.', '이천십년엔 잠시 풀었지만, 이천이십삼년 다시 삼십칠 미터로 되돌렸어요.')]),
  # 처음 자리로
  dict(chap=Q5, loc='haussmann', attrib=PEX, shots=[('clip', '34743889', 2)], lines=[
    ('다시 오스만 대로예요.', None),
    ('파리 건물이 다 같은 높이, 같은 색인 건, 한 번에 다시 짓고, 길 폭으로 높이를 정하고, 같은 돌을 썼기 때문이에요.', None),
    ('그리고 지금도, 그 선을 지키기로 했고요.', None)]),
  dict(chap=Q5, loc='haussmann', attrib='위성 © Mapbox © Maxar · 서울시', shots=[('ge', MB + 'm9_seoul.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
    ('서울은 같은 해, 아파트를 35층 넘게 못 짓게 하던 이른바 35층 룰을 없앴어요.', '서울은 같은 해, 아파트를 삼십오 층 넘게 못 짓게 하던 이른바 삼십오 층 룰을 없앴어요.'),
    ('한 도시는 선을 다시 긋고, 한 도시는 선을 지웠죠. 우리 동네 스카이라인은 어느 쪽이 좋을까요?', None)]),
  dict(chap=Q5, loc='haussmann', end=True, attrib=PEX, shots=[('clip', '36492321', 2)], lines=[
    ('다음 편은 중국 캉바시. 100만 명을 위해 지은 신도시는 왜 비었을까요?', '다음 편은 중국 캉바시. 백만 명을 위해 지은 신도시는 왜 비었을까요?')]),
]

S1 = [
  dict(tag='파리', loc='opera', shots=[('clip', '35206148', 2)], lines=[
      ('파리 건물은 다 같은 높이예요.', None, '같은 높이')]),
  dict(tag='옛 파리', attrib='퍼블릭 도메인 · Charles Marville', loc='marais', shots=[('ge', FITS + 'pa1.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('170여 년 전엔 폭 5m 골목 도시였죠.', '백칠십여 년 전엔 폭 오 미터 골목 도시였죠.', '5m')]),
  dict(tag='오스만', attrib='CC0 · Charles Marville', loc='opera', shots=[('ge', FITS + 'pa3.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1853년부터 오스만이 골목을 밀었어요.', '천팔백오십삼년부터 오스만이 골목을 밀었어요.', '오스만')]),
  dict(tag='대로', loc='opera', shots=[('clip', '35317708', 2)], sticker=dict(line=0, delay=0.8, t1='한꺼번에', t2='다시 지은 도시'), lines=[
      ('대로를 내고 한꺼번에 다시 지었죠.', None, '한꺼번에')]),
  dict(tag='파리', loc='opera', end=True, shots=[('clip', '39654082', 2)], lines=[('그럼 높이는 누가 정했을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='오스만 대로', loc='haussmann', shots=[('clip', '32382197', 2)], lines=[
      ('파리 처마는 나란히 맞춰져 있어요.', None, '처마')]),
  dict(tag='1859년 규칙', loc='haussmann', shots=[gab(dict(wide=0, rule=0))], lines=[
      ('길 폭 20m 넘으면 높이 20m까지였죠.', '길 폭 이십 미터 넘으면 높이 이십 미터까지였죠.', '20m')]),
  dict(tag='지붕', loc='haussmann', attrib='CC BY-SA 4.0 · Chabe01', shots=[('ge', FITS + 'pa5.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('지붕은 45도 선 안에 두게 했고요.', '지붕은 사십오 도 선 안에 두게 했고요.', '45도')]),
  dict(tag='파리', loc='haussmann', shots=[('clip', '35813309', 2)], sticker=dict(line=0, delay=0.8, t1='길 폭이', t2='높이를 정했다'), lines=[
      ('길 폭이 높이를 정한 거예요.', None, '길 폭')]),
  dict(tag='파리', loc='haussmann', end=True, shots=[('clip', '35206148', 4)], lines=[('그럼 색은 왜 같을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='파리', loc='montparnasse', shots=[('clip', '39654082', 3)], lines=[
      ('파리 건물은 색도 같아요.', None, '색')]),
  dict(tag='파리의 돌', loc='montparnasse', shots=[gab(dict(stone=0))], lines=[
      ('파리 땅에서 캔 같은 석회암이거든요.', None, '석회암')]),
  dict(tag='카타콤', attrib='CC BY-SA 3.0 · Pierre-Henry Muller', loc='montparnasse', shots=[('ge', FITS + 'pa10.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('땅 밑엔 옛 채석장이 약 300km예요.', '땅 밑엔 옛 채석장이 약 삼백 킬로미터예요.', '300km')]),
  dict(tag='몽파르나스', attrib='CC0 · Holomanga', loc='montparnasse', shots=[('ge', FITS + 'pa8.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='1973년', t2='선을 넘은 탑'), lines=[
      ('그런데 이 선을 넘은 탑이 하나 있죠.', None, '탑')]),
  dict(tag='파리', loc='montparnasse', end=True, shots=[('clip', '32382197', 3)], lines=[('그 뒤 파리는 어떻게 했을까요? 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['파리', '프랑스', '오스만', '파리 건축', '몽파르나스', '세계 도시 이야기', '도시의 비밀', '높이 제한', '도시이야기', '브동산']

SOURCES = [
    ('Wikipedia「Haussmann\'s renovation of Paris」 — 대개조 이전 시내 넓은 길도 폭 약 5m, 1853~1870년 오스만 대개조', 'https://en.wikipedia.org/wiki/Haussmann%27s_renovation_of_Paris'),
    ('파리 도시계획 규정(1859년 7월 27일 규칙) — 폭 20m 넘는 길 앞면 높이 20m, 지붕은 45도 선 안', 'https://www.techno-science.net/fr/definitions/reglements-d-urbanisme-de-paris'),
    ('Wikipedia「Baron Haussmann」 — 대로변 건물은 같은 높이·비슷한 양식·크림색 돌로', 'https://en.wikipedia.org/wiki/Georges-Eug%C3%A8ne_Haussmann'),
    ('파리 카타콤 — 루테티아 석회암(\'파리의 돌\')이 20세기 초까지 건축 돌의 대부분', 'https://www.catacombes.paris.fr/en/history/geology-and-quarries'),
    ('Sortiraparis — 파리 땅 밑 옛 채석장 약 300km, 1777년부터 채석장 감독청', 'https://www.sortiraparis.com/en/what-to-visit-in-paris/history-heritage/articles/251018-under-paris-a-team-surveys-300-kilometres-of-tunnels-to-avert-collapses'),
    ('파리시 — 몽파르나스 타워 1973년 6월, 높이 210m', 'https://www.paris.fr/pages/la-tour-montparnasse-fete-ses-50-ans-24034'),
    ('Dezeen·Euronews(2023.6) — 1977년 높이 제한, 2010년 완화(주거 50m·사무 180m), 2023년 다시 37m', 'https://www.dezeen.com/2023/06/06/paris-skyscraper-ban/'),
    ('서울시(2023.2) — 2040 서울도시기본계획으로 35층 높이 규제 전면 폐지', 'https://mediahub.seoul.go.kr/archives/2006916'),
]
