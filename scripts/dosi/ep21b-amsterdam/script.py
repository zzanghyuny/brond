# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.021 암스테르담(네덜란드) — 새 형식(2026.12.18 Paul).
질문: 암스테르담 집은 왜 좁고 앞으로 기울어 있을까?
  답 1(운하 거리·가장 작은 집): 앞면 폭으로 매긴 세금 — 가장 작은 집 폭 2.02m, 가장 넓은 집 22m
  답 2: 계단이 가팔라 가구가 못 들어간다 → 지붕 꼭대기 갈고리로 창문에 넣는다
  답 3: 그래서 일부러 앞으로 기울였다(op de vlucht) — 19세기 초까지 건축 규정
  반전: 옆으로 기운 집은 의도가 아니다 — 무른 땅 위 나무 말뚝(집 한 채 약 10개, 왕궁 13,659개)
  처음 자리로: 운하 → 우리 아파트 사다리차
"""
PH = '/home/claude/media/photos_am6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_am6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 폭·축척과 다름'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (4.855, 52.355, 4.930, 52.385)
STOPS = [('gracht', '운하 거리'), ('oudehoog', '가장 작은 집'), ('dam', '담 광장')]
Q0 = '질문  암스테르담 집은 왜 좁고 기울었을까'
Q1 = '답 1  폭으로 매긴 세금'
Q2 = '질문 2  그럼 가구는 어떻게 넣지'
Q3 = '질문 3  왜 앞으로 기울였지'
Q4 = '반전  옆으로 기운 집'
Q5 = '다시 처음 자리'
CAN = dict(tax_labels=[('2.02m', 1, 'brass'), ('22m', 6, 'ink')])
def canal(steps, **kw):
    d = dict(CAN); d.update(steps=steps); d.update(kw); return ('anim', 'canal', d)

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='기울어',
    story=['암스테르담 집은 왜 좁고 앞으로 기울어 있을까?',
           '→ 답 1: 집 앞면 폭으로 세금을 매겼다고 전해진다 — 가장 작은 집 폭 2.02m, 가장 넓은 집 22m → 그럼 가구는 어떻게 넣지?',
           '→ 답 2: 계단이 가팔라 가구가 못 들어간다 — 지붕 꼭대기 갈고리로 밧줄을 내려 창문으로 넣는다 → 그런데 왜 앞으로 기울였지?',
           '→ 답 3: 매단 짐이 벽과 창에 부딪히지 않게 일부러 앞으로 — 19세기 초까지 건축 규정이 기울기를 정했다',
           '→ 반전: 옆으로 기운 집은 의도가 아니다 — 무른 땅 위 나무 말뚝(집 한 채 약 10개, 왕궁 13,659개)이 썩거나 움직이면 기운다',
           '답: 좁은 건 세금, 갈고리는 가구, 앞으로 기운 건 짐 때문 — 우리는 사다리차로 같은 문제를 푼다'],
    no=21, city='암스테르담', country='네덜란드', slug='amsterdam', key='am', series_id='CITY-021-AMSTERDAM',
    title='암스테르담 집은 왜 좁고 앞으로 기울어 있을까', subtitle='운하를 걸으며 찾은 세 겹의 답',
    yt_title='암스테르담 집은 왜 좁고 앞으로 기울어 있을까 | 암스테르담(네덜란드) · 세계 도시 이야기',
    title_options=['암스테르담 집은 왜 좁고 앞으로 기울어 있을까 (추천)', '폭 2.02m, 세금이 만든 집', '지붕 꼭대기 갈고리의 비밀', '일부러 기울인 집', '왕궁 아래 나무 말뚝 13,659개'],
    shorts={'S1': ('폭 2.02m', '세금이 만든 집'), 'S2': ('지붕 꼭대기', '갈고리의 비밀'), 'S3': ('일부러', '기울인 집')},
    shorts_title={'S1': '폭 2.02m, 세금이 만든 집 | 암스테르담(네덜란드) · 세계 도시 이야기',
                  'S2': '지붕 꼭대기 갈고리의 비밀 | 암스테르담(네덜란드) · 세계 도시 이야기',
                  'S3': '일부러 앞으로 기울인 집 | 암스테르담(네덜란드) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_am6/', geo='/home/claude/brond/scripts/dosi/ep21b-amsterdam/geo.json',
    work='/home/claude/work/ep21n/', center=(4.8952, 52.3702),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'amsterdam-lean-youtube', 'S1': 'amsterdam-lean-shorts-1', 'S2': 'amsterdam-lean-shorts-2', 'S3': 'amsterdam-lean-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/amsterdam-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'Het Kleinste Huis, 「Voorzijde kleinste huis van Amsterdam」 · CC BY-SA 3.0 nl · Wikimedia Commons',
                   'René Gerritsen, 「klokgevel met hijsbalk - Amsterdam - 20528910」 · CC BY-SA 4.0 · Rijksdienst voor het Cultureel Erfgoed · Wikimedia Commons',
                   'René Gerritsen, 「klokgevel met hijsbalk - Amsterdam - 20528908」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Mike Peel, 「Bikes and a leaning house in Amsterdam」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Matt Mechtley, 「buildings leaning against one another」 · CC BY-SA 2.0 · Wikimedia Commons',
                   'Diego Delso, 「Palacio Real, Ámsterdam」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Jan Hoynck van Papendrecht, 「Stoomheistelling in actie in een straat」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Willem van de Poll, 「Verhuizing」 · CC0 · Nationaal Archief · Wikimedia Commons'],
    yt_intro='암스테르담 운하를 따라 늘어선 집들은 폭이 좁고, 몇몇은 앞으로 기울어 있어요. 왜 그럴까요? 운하 거리에서 시내에서 가장 작은 집, 그리고 담 광장의 왕궁까지 걸으며 답을 세 겹으로 찾아봤어요 — 폭으로 매긴 세금, 지붕 꼭대기 갈고리, 그리고 일부러 기울인 앞면.',
    shorts_desc={'S1': '암스테르담은 집 앞면 폭으로 세금을 매겼다고 전해져요. 시내에서 가장 작은 집은 앞면 폭이 2.02m, 가장 넓은 트리펜하위스는 22m예요.\n출처: 암스테르담 관광청(I amsterdam), Wikipedia',
                 'S2': '좁은 집은 계단이 가팔라 가구가 안 들어가요. 그래서 지붕 꼭대기에 갈고리(히이스발크)를 달고, 밧줄로 짐을 매달아 창문으로 넣었죠.\n출처: DutchReview, Expatica',
                 'S3': '암스테르담 집이 앞으로 기운 건 일부러예요. 매단 짐이 벽과 창에 부딪히지 않게 앞으로 기울여 지었고, 19세기 초까지 건축 규정이 이를 정했어요.\n출처: Expatica'},
    thumbs=dict(LONG=dict(img=CM + 'am13.jpg', cx=0.5, lines=['암스테르담 집은', '왜 좁고', '기울어 있을까'], sub='가장 작은 집 폭 ', accent='2.02m', credit='사진 Tolga Bakı · CC BY 4.0'),
                LONG_B=dict(img=CM + 'am5.jpg', cx=0.5, lines=['지붕 꼭대기', '갈고리의', '비밀'], sub='창문으로 들어간 ', accent='가구', credit='사진 René Gerritsen · CC BY-SA 4.0'),
                LONG_C=dict(img=CM + 'am7.jpg', cx=0.5, lines=['일부러', '기울여 지은', '집'], sub='건축 규정 ', accent='앞으로', credit='사진 Mike Peel · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=FITS + 'am2.jpg', credit='사진 Het Kleinste Huis · CC BY-SA 3.0 nl', cx=0.5, cy=0.5, big='2.02m', small='세금이 만든 좁은 집'),
                S2=dict(kind='photo', img=FITS + 'am5.jpg', credit='사진 René Gerritsen · CC BY-SA 4.0', cx=0.5, cy=0.5, big='갈고리', small='창문으로 넣는 가구'),
                S3=dict(kind='photo', img=FITS + 'am7.jpg', credit='사진 Mike Peel · CC BY-SA 4.0', cx=0.5, cy=0.5, big='앞으로', small='일부러 기울인 집')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='gracht', label='운하 거리', at=0, d=0.2, color='brass', r=8, off=(-1, 0.3), anchor='rm', lcolor='brass', size=26),
             dict(p='oudehoog', label='가장 작은 집', at=0, d=0.7, color='ink', r=7, off=(1, 0.4), lcolor='ink', size=24),
             dict(p='dam', label='담 광장(왕궁)', at=0, d=1.2, color='ink', r=7, off=(-1, -0.4), anchor='rm', lcolor='ink', size=24)],
    side=dict(title=('운하의 도시', 0), big=('1,281', 0), sub=('다리 수(관광 안내)', 0))))

LONG = [
  dict(chap=Q0, loc='gracht', title=True, attrib=PEX, shots=[('clip', '31532147', 2), ('clip', '40319836', 1)], lines=[
    ('네덜란드 암스테르담. 운하를 따라 집들이 어깨를 붙이고 서 있어요.', None),
    ('그런데 집들이 하나같이 좁아요. 몇몇은 앞으로 기울어 있고요.', None)]),
  dict(chap=Q0, loc='gracht', attrib='사진 Mike Peel · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'am7.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('착시가 아니에요. 정말 앞으로 기울어 있어요.', None)]),
  dict(chap=Q0, loc='amsterdam', attrib=OSM, note=SELF, shots=[ARRIVE], lines=[
    ('암스테르담 집은 왜 좁고 앞으로 기울어 있을까요?', None),
    ('운하 거리에서 시작해, 시내에서 가장 작은 집을 지나 담 광장까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='gracht', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm3_gracht.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 운하 거리예요. 위에서 보면, 운하를 따라 좁은 땅이 줄지어 있죠.', None)]),
  dict(chap=Q1, loc='gracht', attrib=PEX, shots=[('clip', '40355845', 2), ('clip', '40319837', 2)], lines=[
    ('옛 암스테르담은, 집 앞면 폭으로 세금을 매겼다고 전해져요.', None),
    ('폭이 넓을수록 세금이 많으니, 집을 좁고 깊게 지은 거죠.', None)]),
  dict(chap=Q1, loc='oudehoog', here=1, mm=True, attrib='가장 작은 집 · 사진 Het Kleinste Huis · CC BY-SA 3.0 nl' + WC, note='암스테르담 관광청(I amsterdam)', shots=[('ge', FIT + 'am2.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='2.02m', t2='가장 작은 집의 앞면 폭'), lines=[
    ('골목 끝으로 가 보면, 시내에서 가장 작은 집이 있어요. 앞면 폭이 2.02m예요.', '골목 끝으로 가 보면, 시내에서 가장 작은 집이 있어요. 앞면 폭이 이 점 영이 미터예요.'),
    ('반대로 가장 넓은 집은 22m. 세금이 집의 폭을 정한 셈이죠. 이게 첫 번째 답이에요.', '반대로 가장 넓은 집은 이십이 미터. 세금이 집의 폭을 정한 셈이죠. 이게 첫 번째 답이에요.')]),
  dict(chap=Q1, loc='oudehoog', attrib='Expatica · I amsterdam', note=SELF, shots=[canal(dict(tax=0), side=dict(title=('가장 작은 집', 0), big=('2.02m', 0), sub=('가장 넓은 집 22m', 0)))], lines=[
    ('물론 좁은 땅이 먼저였는지, 세금이 먼저였는지는 의견이 갈려요. 그래도 좁은 집이 운하를 따라 더 많이 들어섰죠.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='gracht', attrib=PEX, shots=[('clip', '40319668', 2)], lines=[
    ('그런데 집이 좁으면 문제가 생겨요. 계단이 아주 가팔라서, 큰 가구가 안 들어가요.', None)]),
  dict(chap=Q2, loc='gracht', attrib='지붕 갈고리 · 사진 René Gerritsen · CC BY-SA 4.0' + WC, note='DutchReview', shots=[('ge', FIT + 'am5.jpg', 1.0, 1.18, 0.0, -0.3)], lines=[
    ('답은 지붕 꼭대기에 있어요. 바깥으로 튀어나온 이 나무 막대, 갈고리예요.', None)]),
  dict(chap=Q2, loc='gracht', note=SELF, shots=[canal(dict(tax=0, hoist=0), side=dict(title=('계단 대신', 0), big=('갈고리', 0), sub=('짐은 창문으로', 0)))], lines=[
    ('여기에 밧줄을 걸고, 짐을 매달아 끌어올린 다음, 창문으로 넣었어요. 이게 두 번째 답이에요.', None)]),
  dict(chap=Q2, loc='gracht', attrib='지붕 갈고리 · 사진 René Gerritsen · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'am6.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그래서 암스테르담 창문은 크고, 갈고리는 지금도 지붕 끝에 남아 있죠.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='gracht', attrib=PEX, shots=[('clip', '31532133', 3)], lines=[
    ('그럼 집은 왜 앞으로 기울어 있을까요? 짐을 매달아 올릴 때를 떠올려 보세요.', None)]),
  dict(chap=Q3, loc='gracht', note=SELF, shots=[canal(dict(tax=0, hoist=0, lean=0), side=dict(title=('일부러', 0), big=('앞으로', 0), sub=('짐이 벽에 안 닿게', 0)))], lines=[
    ('벽이 똑바르면, 흔들리는 짐이 벽과 창문에 부딪혀요.', None),
    ('그래서 앞면을 일부러 앞으로 기울여 지었어요. 짐과 벽 사이에 틈이 생기죠.', None)]),
  dict(chap=Q3, loc='gracht', attrib='사진 Matt Mechtley · CC BY-SA 2.0' + WC, note='Expatica', shots=[('ge', FIT + 'am8.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('19세기 초까지는 건축 규정이 아예 앞으로 기울라고 정했고, 얼마나 기울일지까지 적었대요. 이게 세 번째 답이에요.', '십구 세기 초까지는 건축 규정이 아예 앞으로 기울라고 정했고, 얼마나 기울일지까지 적었대요. 이게 세 번째 답이에요.')]),
  # 반전
  dict(chap=Q4, loc='gracht', attrib=PEX, shots=[('clip', '40319693', 2)], lines=[
    ('그런데 반전이 있어요. 옆으로 기운 집도 있죠. 이건 일부러가 아니에요.', None)]),
  dict(chap=Q4, loc='gracht', attrib='말뚝 박기 · 그림 Jan Hoynck van Papendrecht · CC BY-SA 3.0' + WC, shots=[('ge', FIT + 'am15.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('암스테르담은 무른 진흙 땅 위에 있어요. 그래서 땅속 모래층까지 나무 말뚝을 박고, 그 위에 집을 지었죠.', None)]),
  dict(chap=Q4, loc='dam', here=2, mm=True, attrib='왕궁 · 사진 Diego Delso · CC BY-SA 4.0' + WC, note='암스테르담 왕궁', shots=[('ge', FIT + 'am10.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='13,659개', t2='왕궁을 받친 나무 말뚝'), lines=[
    ('보통 집 한 채에 말뚝 약 10개. 담 광장의 왕궁은 1만 3,659개 위에 서 있어요.', '보통 집 한 채에 말뚝 약 열 개. 담 광장의 왕궁은 만 삼천육백오십구 개 위에 서 있어요.')]),
  dict(chap=Q4, loc='gracht', note=SELF, shots=[canal(dict(tax=0, hoist=0, lean=0, piles=0), side=dict(title=('말뚝이 썩으면', 0), big=('옆으로', 0), sub=('기울어진다', 0)))], lines=[
    ('이 말뚝이 썩거나 움직이면, 집이 옆으로 기울어요. 옆으로 기운 건, 땅이 만든 거예요.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='gracht', attrib=PEX, shots=[('clip', '31532146', 2)], lines=[
    ('다시 운하 거리예요.', None),
    ('암스테르담 집이 좁고 앞으로 기울어 있는 건, 세금과 가구와 짐 때문이었어요.', None),
    ('좁은 집에 살기 위해, 집이 몸을 기울인 셈이죠.', None)]),
  dict(chap=Q5, loc='gracht', attrib='이사 · 사진 Willem van de Poll · CC0' + WC, shots=[('ge', FIT + 'am12.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('우리 아파트도 이삿날이면, 사다리차가 창문으로 짐을 올리죠.', None),
    ('약 400년 전 암스테르담과 같은 답이에요. 우리 집 창문은 지금 몇 층에 있나요?', '약 사백 년 전 암스테르담과 같은 답이에요. 우리 집 창문은 지금 몇 층에 있나요?')]),
  dict(chap=Q5, loc='gracht', end=True, attrib=PEX, shots=[('clip', '40590424', 2)], lines=[
    ('다음 편은 파리. 파리 건물은 왜 다 같은 높이, 같은 색일까요?', None)]),
]

S1 = [
  dict(tag='암스테르담', loc='gracht', shots=[('clip', '40319681', 2)], lines=[
      ('암스테르담 집은 하나같이 폭이 좁아요.', None, '좁아요')]),
  dict(tag='세금', loc='gracht', shots=[('clip', '33673085', 2)], lines=[
      ('집 앞면 폭으로 세금을 매겼다고 전해지죠.', None, '세금')]),
  dict(tag='가장 작은 집', attrib='CC BY-SA 3.0 nl · Het Kleinste Huis', loc='oudehoog', shots=[('ge', FITS + 'am2.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('가장 작은 집은 앞면 폭 2.02m예요.', '가장 작은 집은 앞면 폭 이 점 영이 미터예요.', '2.02m')]),
  dict(tag='폭', loc='gracht', shots=[canal(dict(tax=0))], sticker=dict(line=0, delay=0.8, t1='가장 넓은 집', t2='22m'), lines=[
      ('가장 넓은 집은 22m고요.', '가장 넓은 집은 이십이 미터고요.', '22m')]),
  dict(tag='암스테르담', loc='gracht', end=True, shots=[('clip', '40319692', 2)], lines=[('그럼 가구는 어떻게 넣었을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='계단', loc='gracht', shots=[('clip', '40319828', 2)], lines=[
      ('좁은 집은 계단이 너무 가팔라요.', None, '가팔라')]),
  dict(tag='지붕 갈고리', attrib='CC BY-SA 4.0 · René Gerritsen', loc='gracht', shots=[('ge', FITS + 'am5.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('그래서 지붕 꼭대기에 갈고리를 달았어요.', None, '갈고리')]),
  dict(tag='갈고리', loc='gracht', shots=[canal(dict(hoist=0))], lines=[
      ('짐을 매달아 창문으로 넣었죠.', None, '창문')]),
  dict(tag='지붕 갈고리', attrib='CC BY-SA 4.0 · René Gerritsen', loc='gracht', shots=[('ge', FITS + 'am6.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='지금도', t2='지붕 끝에'), lines=[
      ('갈고리는 지금도 남아 있어요.', None, '지금도')]),
  dict(tag='암스테르담', loc='gracht', end=True, shots=[('clip', '40261959', 2)], lines=[('그런데 왜 앞으로 기울였을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='기운 집', attrib='CC BY-SA 4.0 · Mike Peel', loc='gracht', shots=[('ge', FITS + 'am7.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('암스테르담 집은 앞으로 기울어 있어요.', None, '기울어')]),
  dict(tag='일부러', loc='gracht', shots=[canal(dict(hoist=0, lean=0))], lines=[
      ('매단 짐이 벽에 부딪히지 않게 일부러요.', None, '일부러')]),
  dict(tag='건축 규정', loc='gracht', shots=[('clip', '40319681', 2)], lines=[
      ('19세기 초까지는 규정으로 정했죠.', '십구 세기 초까지는 규정으로 정했죠.', '규정')]),
  dict(tag='말뚝', loc='gracht', shots=[canal(dict(piles=0))], sticker=dict(line=0, delay=0.8, t1='옆으로 기운 집', t2='말뚝 탓'), lines=[
      ('옆으로 기운 건 썩은 말뚝 탓이고요.', None, '말뚝')]),
  dict(tag='암스테르담', loc='gracht', end=True, shots=[('clip', '33673085', 2)], lines=[('우리는 같은 문제를 어떻게 풀까요? 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['암스테르담', '네덜란드', '운하', '운하하우스', '기울어진 집', '세계 도시 이야기', '도시의 비밀', '도시이야기', '브동산']

SOURCES = [
    ('암스테르담 관광청(I amsterdam) — 가장 작은 집 오우더 호흐스트라트 22번지 앞면 폭 2.02m, 가장 넓은 집 트리펜하위스 22m', 'https://www.iamsterdam.com/en/see-and-do/things-to-do/attractions-and-sights/architecture/weird-wonderful-houses'),
    ('Wikipedia「Smallest house in Amsterdam」 — 폭 2.02m, 깊이 5m', 'https://en.wikipedia.org/wiki/Smallest_house_in_Amsterdam'),
    ('Expatica — 앞면 폭으로 매긴 세금(세금과 좁은 땅 중 무엇이 먼저였는지 논쟁), 땅 한 필지 5~7m, 19세기 초까지 건축 규정이 앞으로 기울기를 정함, 말뚝 상태로 옆으로 기욺', 'https://www.expatica.com/nl/about/culture-history/the-history-of-crooked-amsterdam-houses-are-they-safe-1126943/'),
    ('DutchReview — 좁은 집과 가파른 계단, 지붕 갈고리로 창문에 짐을 넣음', 'https://dutchreview.com/culture/amsterdam-canal-houses/'),
    ('암스테르담 왕궁 — 노르웨이 가문비나무 말뚝 13,659개', 'https://www.paleisamsterdam.nl/en/discover-palace/new-town-hall-amsterdam'),
    ('Clink Hostels 외 — 시내 옛 집 한 채에 말뚝 약 10개, 다리 1,281개', 'https://www.clinkhostels.com/city-tips/amsterdam-facts/'),
]
