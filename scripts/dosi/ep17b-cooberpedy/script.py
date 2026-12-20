# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.017 쿠버페디(호주) — 새 형식(2026.12.18 Paul).
질문: 사막 사람들은 왜 땅속에 집을 지을까?
  답 1(오팔 광산): 오팔을 캐던 구멍 — 1915년 소년이 오팔 발견, 일대가 세계 오팔의 85%
  답 2(마을): 더위 — 여름 40℃ 넘는 날이 흔한데 땅속은 늘 23℃ 안팎, 4m 넘게 파야 안전
  답 3(땅속 교회): 집만이 아니다 — 교회·호텔·가게까지 땅속
  반전: 땅속은 공짜로 시원하지만 물은 23km 밖 짠 지하수를 걸러 써 남호주에서 가장 비싸다, 사람은 줄었다
  처음 자리로: 마을 → 한국 지하·반지하 32만 7천 가구(2020)
"""
PH = '/home/claude/media/photos_cp6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_cp6/'
MBA = '위성 © Mapbox © Maxar'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels(호주 내륙 사막)'
WC = ' (Wikimedia Commons)'
MM = (134.66, -29.06, 134.80, -28.94)
STOPS = [('mines', '오팔 광산'), ('town', '쿠버페디 마을'), ('church', '땅속 교회')]
Q0 = '질문  사막 사람들은 왜 땅속에 집을 지을까'
Q1 = '답 1  오팔을 캐던 구멍'
Q2 = '질문 2  왜 그 구멍에 살았을까'
Q3 = '질문 3  땅속엔 집만 있을까'
Q4 = '반전  땅속은 시원하지만'
Q5 = '다시 처음 자리'
DG = dict(hot='40℃ 넘는 날', cool='늘 23℃ 안팎', room_label='땅속 집', church_label='땅속 교회')

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='땅속',
    story=['사막 사람들은 왜 땅속에 집을 지을까?',
           '→ 답 1: 오팔을 캐던 구멍 — 1915년 소년이 오팔을 줍고 사람들이 땅을 팠다, 일대가 세계 오팔의 85% → 왜 그 구멍에 살았을까?',
           '→ 답 2: 더위 — 여름 40℃ 넘는 날이 흔한데 땅속은 늘 23℃ 안팎, 1차대전에서 돌아온 군인들이 언덕을 파 집을 지었다 → 땅속엔 집만 있을까?',
           '→ 답 3: 교회·호텔·가게까지 땅속',
           '→ 반전: 땅속은 공짜로 시원하지만 물은 23km 밖 짠 지하수를 1985년부터 걸러 써 남호주에서 가장 비싸다',
           '답: 사막의 더위가 오팔 구멍을 가장 좋은 집으로 만들었다 — 우리에겐 땅 아래가 가장 싼 집, 지하·반지하 32만 7천 가구'],
    no=17, city='쿠버페디', country='호주', slug='cooberpedy', key='cp', series_id='CITY-017-COOBERPEDY',
    title='사막 사람들은 왜 땅속에 집을 지을까', subtitle='쿠버페디를 걸으며 찾은 세 겹의 답',
    yt_title='사막 사람들은 왜 땅속에 집을 지을까 | 쿠버페디(호주) · 세계 도시 이야기',
    title_options=['사막 사람들은 왜 땅속에 집을 지을까 (추천)', '주민 열에 여섯이 땅속에 사는 마을', '바깥 40℃, 땅속 23℃', '오팔 구멍이 집이 된 마을', '교회도 땅속에 있는 마을'],
    shorts={'S1': ('주민 열에 여섯이', '땅속에 산다'), 'S2': ('바깥 40℃', '땅속 23℃'), 'S3': ('교회도', '땅속에 있다')},
    shorts_title={'S1': '주민 열에 여섯이 땅속에 사는 마을 | 쿠버페디(호주) · 세계 도시 이야기',
                  'S2': '바깥 40℃, 땅속 23℃ | 쿠버페디(호주) · 세계 도시 이야기',
                  'S3': '교회도 땅속에 있는 마을 | 쿠버페디(호주) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_cp6/', geo='/home/claude/brond/scripts/dosi/ep17b-cooberpedy/geo.json',
    work='/home/claude/work/ep17n/', center=(134.7544, -29.0135),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=[], minimap_layers=[], minimap_rivers=[],
    names={'LONG': 'cooberpedy-underground-youtube', 'S1': 'cooberpedy-underground-shorts-1', 'S2': 'cooberpedy-underground-shorts-2', 'S3': 'cooberpedy-underground-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels(호주 내륙 사막) · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/cooberpedy-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License, 호주 내륙 사막 풍경)', '위성 사진 © Mapbox © Maxar',
                   'Rob Chandler, 「Coober Pedy, South Australia - town」 · CC BY 2.0 · Wikimedia Commons',
                   'Eric Spenle, 「Opal mine shafts, Coober Pedy」 · CC BY 3.0 · Wikimedia Commons',
                   'Thomas Schoch, 「Coober Pedy Mines」「Coober Pedy Australia」 · CC BY-SA 2.5 · Wikimedia Commons',
                   'Guji, 「Coober Pedy Warning sign」 · 퍼블릭 도메인 · Wikimedia Commons',
                   'Pavel Špindler, 「Coober Pedy」 · CC BY 3.0 · Wikimedia Commons', 'qwesy qwesy, 「Coober Pedy」 · CC BY 3.0 · Wikimedia Commons',
                   'Robert Link, 「Serbian Orthodox Church in Coober Pedy」 · CC BY-SA 2.0 · Wikimedia Commons'],
    yt_intro='호주 사막 한가운데 쿠버페디는 주민 열 명 중 여섯이 땅속에 판 집에 사는 마을이에요. 사막 사람들은 왜 땅속에 집을 지을까요? 오팔 광산에서 마을, 그리고 땅속 교회까지 걸으며 답을 세 겹으로 찾아봤어요 — 오팔을 캐던 구멍, 바깥 40℃와 땅속 23℃, 그리고 땅속으로 들어간 마을.',
    shorts_desc={'S1': '호주 사막 마을 쿠버페디는 주민 약 60%가 언덕을 파서 만든 땅속 집(더그아웃)에 살아요.\n출처: 남호주 주정부',
                 'S2': '쿠버페디는 여름에 40℃가 넘는 날이 흔하지만, 땅속은 1년 내내 23℃ 안팎이에요. 무너지지 않게 4m 넘게 파고 들어가죠.\n출처: 남호주 주립도서관, Outlook Traveller',
                 'S3': '쿠버페디엔 교회와 호텔도 땅속에 있어요. 하지만 물은 23km 밖 짠 지하수를 걸러 써서, 물값이 남호주에서 가장 비싸요.\n출처: Country Airstrips, Wikipedia'},
    thumbs=dict(LONG=dict(img=CM + 'cp2_4.jpg', cx=0.5, lines=['사막 사람들은', '왜 땅속에', '집을 지을까'], sub='땅속에 사는 주민 ', accent='약 60%', credit='사진 Rob Chandler · CC BY 2.0'),
                LONG_B=dict(img=CM + 'cp0.jpg', cx=0.5, lines=['교회도', '땅속에', '있는 마을'], sub='땅속은 늘 ', accent='23℃', credit='사진 Robert Link · CC BY-SA 2.0'),
                LONG_C=dict(img=CM + 'cp3.jpg', cx=0.5, lines=['오팔 구멍이', '집이 된', '마을'], sub='세계 오팔의 ', accent='85%', credit='사진 Eric Spenle · CC BY 3.0'),
                S1=dict(kind='photo', img=FITS + 'cp2_4.jpg', credit='사진 Rob Chandler · CC BY 2.0', cx=0.5, cy=0.5, big='60%', small='땅속에 사는 주민'),
                S2=dict(kind='photo', img=CM + 'pxf_13831210.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='23℃', small='늘 시원한 땅속'),
                S3=dict(kind='photo', img=FITS + 'cp0.jpg', credit='사진 Robert Link · CC BY-SA 2.0', cx=0.5, cy=0.5, big='땅속 교회', small='집만이 아니다')),
)

ARRIVE = ('anim', 'map', dict(bounds=(126.0, -38.5, 143.0, -21.0),
    markers=[dict(p='town', label='쿠버페디', at=0, d=0.2, color='brass', r=9, off=(1, 0), lcolor='brass', size=28),
             dict(p='adelaide', label='애들레이드', at=0, d=0.7, color='ink', r=7, off=(1, 0.4), lcolor='ink', size=24),
             dict(p='alice', label='앨리스스프링스', at=0, d=1.0, color='ink', r=7, off=(1, 0), lcolor='ink', size=24)],
    side=dict(title=('애들레이드에서 북쪽 약', 0), big=('850km', 0), sub=('호주 사막 한가운데', 0))))

LONG = [
  dict(chap=Q0, loc='town', title=True, attrib=PEX, shots=[('clip', '40688559', 2), ('clip', '855559', 2)], lines=[
    ('호주 사막 한가운데, 쿠버페디라는 작은 마을이 있어요.', None),
    ('그런데 이 마을엔, 땅 위에 집이 잘 보이지 않아요.', None),
    ('보이는 건 붉은 흙과, 하얀 흙더미뿐이죠.', None)]),
  dict(chap=Q0, loc='town', attrib='쿠버페디 마을 · 사진 Rob Chandler · CC BY 2.0' + WC, note='남호주 주정부', shots=[('ge', FIT + 'cp2_4.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='약 60%', t2='땅속에 사는 주민'), lines=[
    ('주민 열 명 중 여섯은, 땅속에 판 집에 살거든요.', None)]),
  dict(chap=Q0, loc='town', attrib='© OpenStreetMap contributors · Natural Earth', note=SELF, shots=[ARRIVE], lines=[
    ('사막 사람들은 왜 땅속에 집을 지을까요?', None),
    ('답을 찾아 오팔 광산에서 시작해, 마을과 땅속 교회까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='mines', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm2_mines.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 마을 밖 오팔 광산이에요.', None),
    ('하얀 흙더미가 끝없이 점처럼 찍혀 있죠.', None)]),
  dict(chap=Q1, loc='mines', attrib='쿠버페디 광산 · 사진 Thomas Schoch · CC BY-SA 2.5' + WC, shots=[('ge', FIT + 'cp2.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('광부들은 땅을 파고 흙을 퍼 올려, 구멍 옆에 쌓았어요.', None),
    ('그 흙더미 하나하나가, 지금의 이상한 풍경을 만들었죠.', None)]),
  dict(chap=Q1, loc='mines', attrib='오팔 광산 수직갱 · 사진 Eric Spenle · CC BY 3.0' + WC, note='남호주 주립도서관 · Wikipedia', shots=[('ge', FIT + 'cp3.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='1915년', t2='처음 발견한 오팔'), lines=[
    ('1915년, 금을 찾던 열네 살 소년이 이곳에서 오팔을 주웠어요.', '천구백십오년, 금을 찾던 열네 살 소년이 이곳에서 오팔을 주웠어요.'),
    ('그 뒤로 사람들이 몰려와, 땅에 구멍을 파기 시작했죠.', None)]),
  dict(chap=Q1, loc='mines', attrib='브동산 자체 제작 도식', note='cooberpedy.com(쿠버페디·안다무카·민타비 합계)', shots=[('anim', 'dugout', dict(steps=dict(shaft=0), **DG,
        side=dict(title=('세계 오팔의', 0), big=('85%', 0), sub=('근처 광산까지 합쳐', 0))))], lines=[
    ('근처 광산까지 합치면, 세계 오팔의 85%가 이 일대에서 나와요.', '근처 광산까지 합치면, 세계 오팔의 팔십오 퍼센트가 이 일대에서 나와요.'),
    ('사람들은 오팔을 찾아, 땅에 구멍을 내고 또 냈어요. 이게 첫 번째 답이에요.', None)]),
  dict(chap=Q1, loc='town', attrib='쿠버페디 경고 표지판 · 사진 Guji · 퍼블릭 도메인' + WC, shots=[('ge', FIT + 'cp5.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('지금도 곳곳에 수직갱이 뚫려 있어, 뒷걸음질 조심하라는 표지판이 서 있어요.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='town', attrib=PEX, shots=[('clip', '13831210', 2)], lines=[
    ('그런데 사람들은 왜, 그 구멍 속에 살게 됐을까요?', None)]),
  dict(chap=Q2, loc='town', attrib='브동산 자체 제작 도식', note='남호주 주립도서관 · Wikipedia', shots=[('anim', 'dugout', dict(steps=dict(temp=0, rooms=1), **DG,
        side=dict(title=('땅속은', 0), big=('늘 23℃', 0), sub=('바깥은 40℃ 넘는 날이 흔하다', 0))))], lines=[
    ('답은 더위예요. 여름엔 40℃가 넘는 날이 흔한데, 땅속은 1년 내내 23℃ 안팎이에요.', '답은 더위예요. 여름엔 사십 도가 넘는 날이 흔한데, 땅속은 일 년 내내 이십삼 도 안팎이에요.'),
    ('냉방기 없이도 시원한, 공짜 냉방인 셈이죠.', None)]),
  dict(chap=Q2, loc='town', here=1, mm=True, attrib=MBA, shots=[('ge', MB + 'm1_town.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('마을로 들어가 보면, 언덕마다 문만 빼꼼 나와 있어요.', None)]),
  dict(chap=Q2, loc='town', attrib='쿠버페디 · 사진 Pavel Špindler · CC BY 3.0' + WC, note='남호주 주립도서관', shots=[('ge', FIT + 'cp2_5.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('1차 세계대전에서 돌아온 군인들이, 이 언덕을 파서 집을 짓기 시작했대요.', None),
    ('광산을 파던 솜씨로, 집도 파서 만든 거죠.', None)]),
  dict(chap=Q2, loc='town', attrib='쿠버페디 · 사진 qwesy qwesy · CC BY 3.0' + WC, note='The Week', shots=[('ge', FIT + 'cp2_6.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('쿠버페디라는 이름도, 원주민 말로 구멍 속 백인이라는 뜻으로 전해져요.', None),
    ('구멍을 파고 사는 낯선 사람들이, 그만큼 눈에 띄었던 거죠.', None)]),
  dict(chap=Q2, loc='town', attrib='브동산 자체 제작 도식', note='Outlook Traveller', shots=[('anim', 'dugout', dict(steps=dict(rooms=0, temp=0), **DG,
        side=dict(title=('무너지지 않으려면', 0), big=('4m 넘게', 0), sub=('깊이 파고 든다', 0))))], lines=[
    ('집은 무너지지 않게 4m 넘게 깊이 파고 들어가요.', '집은 무너지지 않게 사 미터 넘게 깊이 파고 들어가요.'),
    ('방이 더 필요하면, 벽을 조금 더 파내면 되죠. 이게 두 번째 답이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='mines', attrib=PEX, shots=[('clip', '16652271', 3)], lines=[
    ('그럼 땅속에 있는 건, 집뿐일까요?', None)]),
  dict(chap=Q3, loc='church', here=2, mm=True, attrib='쿠버페디 세르비아 정교회 · 사진 Robert Link · CC BY-SA 2.0' + WC, shots=[('ge', FIT + 'cp0.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('아니에요. 교회도 땅속에 있어요.', None),
    ('사암을 깎아 만든, 세르비아 정교회 성당이죠.', None)]),
  dict(chap=Q3, loc='church', attrib='브동산 자체 제작 도식', note='Smithsonian · Outlook Traveller', shots=[('anim', 'dugout', dict(steps=dict(rooms=0, church=0, temp=0), **DG,
        side=dict(title=('땅속에', 0), big=('교회·호텔', 0), sub=('가게와 박물관까지', 0))))], lines=[
    ('호텔도, 가게도, 박물관도 땅속에 들어갔어요.', None),
    ('사막의 더위가, 마을 전체를 땅 밑으로 끌어내린 거예요. 이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='town', attrib=PEX, shots=[('clip', '8854665', 1)], lines=[
    ('그런데 반전이 있어요. 땅속은 공짜로 시원하지만, 물은 공짜가 아니에요.', None)]),
  dict(chap=Q4, loc='town', attrib='쿠버페디 · 사진 Thomas Schoch · CC BY-SA 2.5' + WC, note='Country Airstrips · Wikipedia', shots=[('ge', FIT + 'cp6.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='23km', t2='물을 끌어오는 거리'), lines=[
    ('마실 물은 23km 떨어진 우물에서 짠 지하수를 끌어와, 1985년부터 소금을 걸러 써요.', '마실 물은 이십삼 킬로미터 떨어진 우물에서 짠 지하수를 끌어와, 천구백팔십오년부터 소금을 걸러 써요.'),
    ('그래서 물값이 남호주에서 가장 비싸죠.', None)]),
  dict(chap=Q4, loc='town', attrib=PEX, note='Domain', shots=[('clip', '40479319', 2)], lines=[
    ('광산이 줄며 사람도 줄어, 지금은 호주에서 집값이 가장 싼 마을로 꼽히기도 해요.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='town', attrib=PEX, shots=[('clip', '17207185', 3)], lines=[
    ('다시 마을이에요.', None),
    ('쿠버페디 사람들은 오팔을 캐던 구멍에서, 더위를 피할 집을 찾았어요.', None),
    ('이 마을에선 땅속이, 가장 좋은 집이었죠.', None)]),
  dict(chap=Q5, loc='town', attrib='통계청 2020 인구주택총조사', shots=[('anim', 'card', dict(title='우리의 땅 아래 집(2020)', items=[('32만 7천', '지하·반지하 가구', 0), ('96%', '수도권에', 0)]))], lines=[
    ('우리에겐 땅 아래 집이, 가장 싼 집이에요. 2020년 지하·반지하에 사는 가구가 32만 7천이었죠.', '우리에겐 땅 아래 집이, 가장 싼 집이에요. 이천이십년 지하 반지하에 사는 가구가 삼십이만 칠천이었죠.'),
    ('같은 땅 아래인데, 한쪽은 가장 좋은 집이고 한쪽은 가장 힘든 집이에요.', None)]),
  dict(chap=Q5, loc='town', end=True, attrib=PEX, shots=[('clip', '40652017', 2)], lines=[
    ('다음 편은 베네치아. 베네치아 사람들은 왜 베네치아를 떠날까요?', None)]),
]

S1 = [
  dict(tag='쿠버페디', attrib='CC BY 2.0 · Rob Chandler', loc='town', shots=[('ge', FITS + 'cp2_4.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('호주 사막 마을 쿠버페디엔 땅 위 집이 잘 안 보여요.', None, '사막')]),
  dict(tag='땅속 집', loc='town', shots=[('anim', 'dugout', dict(steps=dict(rooms=0), **DG))], lines=[
      ('주민 열 명 중 여섯이 땅속에 판 집에 살거든요.', None, '땅속')]),
  dict(tag='쿠버페디', attrib='CC BY 3.0 · Pavel Špindler', loc='town', shots=[('ge', FITS + 'cp2_5.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('언덕 옆구리를 파서, 방을 만들죠.', None, '언덕')]),
  dict(tag='오팔 광산', attrib='CC BY 3.0 · Eric Spenle', loc='mines', shots=[('ge', FITS + 'cp3.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='시작은', t2='오팔 구멍'), lines=[
      ('시작은 오팔을 캐던 구멍이었어요.', None, '오팔')]),
  dict(tag='쿠버페디', loc='town', end=True, shots=[('clip', '13831210', 2)], lines=[('왜 구멍에 살았을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='호주 사막', loc='town', shots=[('clip', '13831210', 2)], lines=[
      ('쿠버페디는 여름에 40℃ 넘는 날이 흔해요.', '쿠버페디는 여름에 사십 도 넘는 날이 흔해요.', '40℃')]),
  dict(tag='땅속', loc='town', shots=[('anim', 'dugout', dict(steps=dict(temp=0, rooms=0), **DG))], lines=[
      ('그런데 땅속은 1년 내내 23℃ 안팎이죠.', '그런데 땅속은 일 년 내내 이십삼 도 안팎이죠.', '23℃')]),
  dict(tag='4m 넘게', loc='town', shots=[('anim', 'dugout', dict(steps=dict(rooms=0, shaft=0), **DG))], lines=[
      ('무너지지 않게 4m 넘게 파고 들어가요.', '무너지지 않게 사 미터 넘게 파고 들어가요.', '4m')]),
  dict(tag='표지판', attrib='퍼블릭 도메인 · Guji', loc='town', shots=[('ge', FITS + 'cp5.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='공짜', t2='냉방'), lines=[
      ('냉방기 없는 공짜 냉방인 셈이에요.', None, '냉방')]),
  dict(tag='쿠버페디', loc='town', end=True, shots=[('clip', '16652271', 3)], lines=[('땅속엔 집만 있을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='땅속 교회', attrib='CC BY-SA 2.0 · Robert Link', loc='church', shots=[('ge', FITS + 'cp0.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('쿠버페디엔 교회도 땅속에 있어요.', None, '교회')]),
  dict(tag='땅속', loc='church', shots=[('anim', 'dugout', dict(steps=dict(rooms=0, church=0), **DG))], lines=[
      ('호텔도, 가게도 땅 밑으로 들어갔죠.', None, '호텔')]),
  dict(tag='쿠버페디', attrib='CC BY-SA 2.5 · Thomas Schoch', loc='town', shots=[('ge', FITS + 'cp6.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('그런데 물은 23km 밖에서 끌어와 소금을 걸러 써요.', '그런데 물은 이십삼 킬로미터 밖에서 끌어와 소금을 걸러 써요.', '23km')]),
  dict(tag='호주 사막', loc='town', shots=[('clip', '8854665', 1)], sticker=dict(line=0, delay=0.8, t1='남호주에서', t2='가장 비싼 물값'), lines=[
      ('시원한 땅속, 비싼 물값이죠.', None, '물값')]),
  dict(tag='쿠버페디', loc='town', end=True, shots=[('clip', '17207185', 3)], lines=[('우리의 땅 아래 집은요? 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['쿠버페디', '호주', '땅속 집', '오팔', '더그아웃', '세계 도시 이야기', '도시의 비밀', '반지하', '사막 마을', '도시이야기', '브동산']

SOURCES = [
    ('남호주 주정부(아동보호부) — 주민 60%가 땅속 더그아웃에 산다, 애들레이드에서 북쪽 약 850km', 'https://childprotection.sa.gov.au/work-with-us/working-in-regional-south-australia/coober-pedy'),
    ('남호주 주립도서관 SA Memory — 1915년 소년이 오팔 발견, 1차대전 귀환 군인들이 더그아웃을 짓기 시작, 땅속 약 23℃', 'https://www.samemory.sa.gov.au/site/page.cfm?u=237'),
    ('Wikipedia「Coober Pedy」 — 1915년 2월 1일 발견, 여름 40℃ 넘는 날이 흔함, 물값 남호주 최고, 2021년 인구 1,437명', 'https://en.wikipedia.org/wiki/Coober_Pedy'),
    ('cooberpedy.com — 쿠버페디·안다무카·민타비가 세계 오팔의 85%, 1985년부터 역삼투 담수화', 'https://www.cooberpedy.com/?p=1038'),
    ('Country Airstrips — 원수는 23km 떨어진 60m 깊이 지하수정', 'https://countryairstrips.com.au/?p=8435'),
    ('Outlook Traveller — 더그아웃은 무너지지 않게 4m 이상 파야, 그 깊이에서 약 23℃', 'https://www.outlooktraveller.com/amp/story/News/destinations/international/exploring-coober-pedy-australias-underground-town-of-opals-and-dugouts'),
    ('The Week — 이름은 원주민 말로 \'구멍 속 백인\'이라는 뜻으로 전해짐', 'https://theweek.com/uk/news/world-news/962095/coober-pedy-australian-town-people-live-underground'),
    ('Smithsonian — 땅속 교회·서점 등', 'https://www.smithsonianmag.com/travel/unearthing-coober-pedy-australias-hidden-city-180958162/'),
    ('Domain — 호주에서 가장 싼 동네로 꼽힘', 'https://domain.com.au/news/the-cheapest-place-to-buy-a-house-in-australia-where-the-median-house-price-is-68000-but-you-might-have-to-live-in-a-cave-1161595'),
    ('서울시 미디어허브 — 2020년 지하·반지하 32만 7천 가구, 수도권 96% 이상', 'https://mediahub.seoul.go.kr/archives/2005497'),
]
