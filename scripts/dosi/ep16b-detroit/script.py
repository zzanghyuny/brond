# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.016 디트로이트 — 새 형식(2026.12.18 Paul).
질문: 집이 남아도는 도시, 디트로이트는 왜 집을 허물까?
  답 1(패커드 공장): 공장이 떠났다 — 1950년 185만 명 → 2020년 63만 9천 명
  답 2(동쪽 주택가): 빈집 — 2014년 시 토지은행 빈집 4만 7천 채, 2014년부터 주택 3만 채 넘게 철거
  답 3(빈 땅): 옆집에 100달러(2만 1천 필지+), 텃밭·도시 농장 2,000곳+
  반전: 2023년 1957년 이후 첫 인구 증가 — 그리고 허문 집 한 채마다 인구 두 명씩 빼고 센 통계
  처음 자리로: 강가 → 한국 사람이 살지 않는 집 172만 호(8.5%)
"""
PH = '/home/claude/media/photos_dt6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_dt6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (-83.12, 42.31, -82.95, 42.42)
STOPS = [('packard', '패커드 공장'), ('eastside', '동쪽 주택가'), ('brushpark', '브러시 파크')]
Q0 = '질문  집이 남는데 왜 집을 허물까'
Q1 = '답 1  공장이 떠났다'
Q2 = '질문 2  사람이 떠나면 집은'
Q3 = '질문 3  허문 땅은 어떻게 할까'
Q4 = '반전  다시 늘기 시작한 사람'
Q5 = '다시 처음 자리'
LG = [('빈집', 'dim', 0), ('옆집 마당', 'brass', 0), ('텃밭', 'gold', 0)]

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='집',
    story=['집이 남아도는 도시, 디트로이트는 왜 집을 허물까?',
           '→ 답 1: 공장이 떠났다 — 자동차 공장이 떠나며 1950년 185만 명이 2020년 63만 9천 명으로 → 사람이 떠나면 집은?',
           '→ 답 2: 빈집이 된다 — 2014년 시 토지은행 빈집만 4만 7천 채, 무너지고 불나는 빈집을 2014년부터 3만 채 넘게 허물었다 → 허문 땅은?',
           '→ 답 3: 옆집에 100달러에 팔아 마당으로(2만 1천 필지+), 텃밭·도시 농장 2,000곳+',
           '→ 반전: 2023년 1957년 이후 처음 인구가 늘었다 — 그리고 허문 집 한 채마다 인구 두 명씩 빼고 센 통계와 다퉜다',
           '답: 사람이 떠난 도시는 남는 집을 허물고 땅을 이웃에게 돌려주며 작아지는 법을 배웠다 — 우리도 사람이 살지 않는 집이 172만 호'],
    no=16, city='디트로이트', country='미국', slug='detroit', key='dt', series_id='CITY-016-DETROIT',
    title='집이 남아도는 도시, 디트로이트는 왜 집을 허물까', subtitle='디트로이트를 걸으며 찾은 세 겹의 답',
    yt_title='집이 남는데 왜 집을 허물까 | 디트로이트(미국) · 세계 도시 이야기',
    title_options=['집이 남는데 왜 집을 허물까 (추천)', '집 3만 채를 허문 도시', '185만 명이 63만 명이 된 도시', '빈 땅을 100달러에 파는 도시', '허문 집마다 사람이 두 명씩 지워졌다'],
    shorts={'S1': ('집 3만 채를', '허문 도시'), 'S2': ('185만 명이', '63만 명이 됐다'), 'S3': ('빈 땅을', '100달러에 판다')},
    shorts_title={'S1': '집 3만 채를 허문 도시 | 디트로이트(미국) · 세계 도시 이야기',
                  'S2': '185만 명이 63만 명이 된 도시 | 디트로이트(미국) · 세계 도시 이야기',
                  'S3': '빈 땅을 100달러에 파는 도시 | 디트로이트(미국) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_dt6/', geo='/home/claude/brond/scripts/dosi/ep16b-detroit/geo.json',
    work='/home/claude/work/ep16n/', center=(-83.0458, 42.3314),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'detroit-houses-youtube', 'S1': 'detroit-houses-shorts-1', 'S2': 'detroit-houses-shorts-2', 'S3': 'detroit-houses-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(기록 사진·CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/detroit-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   '「Packard plant」(1903, The Motor World) · 퍼블릭 도메인 · Wikimedia Commons',
                   'Arthur S. Siegel(1942), 「Woodward Ave Detroit」 · 퍼블릭 도메인(미국 의회도서관) · Wikimedia Commons',
                   'Albert duce, 「Abandoned Packard Automobile Factory Detroit」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'PDru2014, 「Detroit」 · CC BY 2.0 · Wikimedia Commons',
                   'University of Michigan SNRE(2013), 「Crane and St Paul Streets Detroit」 · CC BY 2.0 · Wikimedia Commons',
                   'Michipedian, 「MUFI」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Elisa.rolle, 「Brush Park, Detroit, MI」 · CC BY-SA 4.0 · Wikimedia Commons', 'w_lemay, 「Brush Street, Brush Park」 · CC BY-SA 2.0 · Wikimedia Commons'],
    yt_intro='디트로이트는 2014년부터 주택 3만 채 넘게를 허물었어요. 집이 모자란 게 아니라 남아돌았는데, 왜 집을 허물었을까요? 옛 패커드 자동차 공장에서 동쪽 주택가, 그리고 도심 옆 브러시 파크까지 걸으며 답을 세 겹으로 찾아봤어요 — 떠난 공장, 남은 빈집, 그리고 이웃에게 돌아간 땅.',
    shorts_desc={'S1': '디트로이트는 2014년부터 주택 3만 채 넘게를 허물었어요. 2014년 시 토지은행이 떠안은 빈집만 4만 7천 채였거든요.\n출처: 디트로이트시',
                 'S2': '1950년 185만 명이 살던 디트로이트는 자동차 공장이 떠나며 2020년 63만 9천 명이 됐어요. 70년 만에 3분의 1로 줄었죠.\n출처: 미국 인구조사국, The Week',
                 'S3': '디트로이트는 허문 빈집 땅을 옆집에 100달러에 팔아 마당을 넓히게 했어요. 2만 1천 필지가 넘게 팔렸고, 텃밭과 도시 농장도 2,000곳이 넘어요.\n출처: 디트로이트 토지은행, Keep Growing Detroit'},
    thumbs=dict(LONG=dict(img=CM + 'pxf_31302812.jpg', cx=0.5, lines=['집이 남는데', '왜 집을', '허물까'], sub='허문 집 ', accent='3만 채', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'dt8.jpg', cx=0.5, lines=['공장이 떠난', '자동차', '도시'], sub='인구 ', accent='3분의 1', credit='사진 Albert duce · CC BY-SA 3.0'),
                LONG_C=dict(img=CM + 'dt14.jpg', cx=0.5, lines=['빈 땅을', '100달러에', '판다'], sub='팔린 땅 ', accent='2만 1천 필지', credit='사진 Michipedian · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=CM + 'pxf_31302812.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='3만 채', small='허문 집'),
                S2=dict(kind='photo', img=FITS + 'dt8.jpg', credit='사진 Albert duce · CC BY-SA 3.0', cx=0.5, cy=0.5, big='185만→63만', small='떠난 사람'),
                S3=dict(kind='photo', img=FITS + 'dt14.jpg', credit='사진 Michipedian · CC BY-SA 4.0', cx=0.5, cy=0.5, big='100달러', small='옆집에 파는 빈 땅')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='packard', label='패커드 공장', at=0, d=0.2, color='brass', r=8, off=(1, -0.6), lcolor='brass', size=26),
             dict(p='eastside', label='동쪽 주택가', at=0, d=0.7, color='ink', r=7, off=(-1, -0.6), anchor='rm', lcolor='ink', size=24),
             dict(p='brushpark', label='브러시 파크', at=0, d=1.2, color='ink', r=7, off=(1, 0), lcolor='ink', size=24)],
    texts=[dict(s='디트로이트강', p=(-83.02, 42.322), at=0, size=24, color='soft', alpha=0.8), dict(s='캐나다', p=(-82.99, 42.305), at=0, size=22, color='soft', alpha=0.6)],
    side=dict(title=('디트로이트', 0), big=('63만 9천', 0), sub=('사는 사람(2020)', 0))))

LONG = [
  dict(chap=Q0, loc='downtown', title=True, attrib=PEX, shots=[('clip', '30022653', 2), ('clip', '34223663', 2)], lines=[
    ('미국 자동차의 도시, 디트로이트.', None),
    ('이 도시는 2014년부터 집을 3만 채 넘게 허물었어요.', '이 도시는 이천십사년부터 집을 삼만 채 넘게 허물었어요.')]),
  dict(chap=Q0, loc='downtown', attrib=PEX, shots=[('clip', '31302812', 2)], lines=[
    ('집이 모자란 게 아니라 남아돌았는데, 왜 집을 허물었을까요?', None)]),
  dict(chap=Q0, loc='detroit', attrib=OSM, note=SELF, shots=[ARRIVE], lines=[
    ('답을 찾아 옛 자동차 공장에서 시작해, 동쪽 주택가를 지나 도심 옆 브러시 파크까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='packard', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm1_packard.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 옛 패커드 자동차 공장 자리예요.', None),
    ('한때 고급차를 만들던 거대한 공장이었죠.', None)]),
  dict(chap=Q1, loc='packard', attrib='「Packard plant」(1903) · 퍼블릭 도메인' + WC, shots=[('ge', FIT + 'dt9.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='1903년', t2='패커드 공장'), lines=[
    ('1903년 그림 속 이 공장처럼, 디트로이트는 자동차 공장과 함께 컸어요.', '천구백삼년 그림 속 이 공장처럼, 디트로이트는 자동차 공장과 함께 컸어요.')]),
  dict(chap=Q1, loc='downtown', attrib='우드워드 거리(1942) · 사진 Arthur S. Siegel · 퍼블릭 도메인' + WC, note='The Week · 미국 인구조사국', shots=[('ge', FIT + 'dt2_8.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='185만 명', t2='1950년 디트로이트'), lines=[
    ('1950년엔 185만 명이 살아, 미국에서 네 번째로 큰 도시였죠.', '천구백오십년엔 백팔십오만 명이 살아, 미국에서 네 번째로 큰 도시였죠.')]),
  dict(chap=Q1, loc='packard', attrib='버려진 패커드 공장 · 사진 Albert duce · CC BY-SA 3.0' + WC, shots=[('ge', FIT + 'dt8.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그런데 공장들이 하나둘 도시 밖과 다른 지역으로 떠났어요.', None),
    ('일자리가 떠나자, 사람도 따라 떠났죠. 이게 첫 번째 답이에요.', None)]),
  dict(chap=Q1, loc='downtown', attrib='미국 인구조사국', shots=[('anim', 'bars', dict(title='디트로이트 인구', items=[('1950년', 185, '185만 명', 'ink', 0), ('2020년', 63.9, '63만 9천 명', 'brass', 0)], src='출처  미국 인구조사국',
        side=dict(title=('70년 만에', 0), big=('3분의 1', 0), sub=('남은 사람', 0))))], lines=[
    ('2020년 인구는 63만 9천 명. 70년 만에 3분의 1로 줄었어요.', '이천이십년 인구는 육십삼만 구천 명. 칠십 년 만에 삼분의 일로 줄었어요.')]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='eastside', attrib=PEX, shots=[('clip', '32831945', 1)], lines=[
    ('사람이 떠나면, 남은 집은 어떻게 될까요?', None)]),
  dict(chap=Q2, loc='eastside', here=1, mm=True, attrib='크레인·세인트폴 거리(2013) · 사진 University of Michigan SNRE · CC BY 2.0' + WC, shots=[('ge', FIT + 'dt33.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('동쪽 주택가로 가 보면, 집 사이사이가 텅 비어 있어요.', None)]),
  dict(chap=Q2, loc='eastside', attrib='브동산 자체 제작 도식', note='디트로이트시(2025)', shots=[('anim', 'lots', dict(steps=dict(empty=0), legend=LG[:1],
        side=dict(title=('시 토지은행 빈집(2014년)', 0), big=('4만 7천', 0), sub=('채', 0))))], lines=[
    ('2014년, 시 토지은행이 떠안은 빈집만 4만 7천 채였어요.', '이천십사년, 시 토지은행이 떠안은 빈집만 사만 칠천 채였어요.'),
    ('주인 없는 빈집은 무너지고, 불이 나고, 범죄의 자리가 됐죠.', None)]),
  dict(chap=Q2, loc='eastside', attrib='디트로이트 빈집 · 사진 PDru2014 · CC BY 2.0' + WC, shots=[('ge', FIT + 'dt7.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그래서 디트로이트는 빈집을 허물기로 했어요. 남는 집이 바로 문제였던 거예요.', None)]),
  dict(chap=Q2, loc='eastside', attrib='브동산 자체 제작 도식', note='디트로이트시(2024·2025)', shots=[('anim', 'lots', dict(steps=dict(empty=0, demo=0), legend=LG[:1],
        side=dict(title=('허문 집', 0), big=('3만 채+', 0), sub=('2014년부터', 0), sub2=('고쳐서 판 빈집 1만 2천 채', 1))))], lines=[
    ('2014년부터 허문 집이 3만 채를 넘고, 고쳐서 다시 판 빈집도 1만 2천 채예요.', '이천십사년부터 허문 집이 삼만 채를 넘고, 고쳐서 다시 판 빈집도 만 이천 채예요.'),
    ('살릴 집은 살리고, 못 살릴 집은 허문 거죠. 이게 두 번째 답이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='eastside', attrib=PEX, shots=[('clip', '15046672', 3)], lines=[
    ('그럼 허문 자리엔 무엇이 들어설까요?', None)]),
  dict(chap=Q3, loc='eastside', attrib='브동산 자체 제작 도식', note='디트로이트 토지은행 · Building Excellence', shots=[('anim', 'lots', dict(steps=dict(empty=0, demo=0, side=0), legend=LG[:2],
        side=dict(title=('옆집에 파는 빈 땅', 0), big=('100달러', 0), sub=('2만 1천 필지 넘게', 1))))], lines=[
    ('답은 이웃이에요. 빈 땅을 옆집에 단돈 100달러에 팔아, 마당을 넓히게 했죠.', '답은 이웃이에요. 빈 땅을 옆집에 단돈 백 달러에 팔아, 마당을 넓히게 했죠.'),
    ('이렇게 팔린 땅이 2만 1천 필지가 넘어요.', '이렇게 팔린 땅이 이만 천 필지가 넘어요.')]),
  dict(chap=Q3, loc='northend', attrib='미시간 도시농업 이니셔티브 · 사진 Michipedian · CC BY-SA 4.0' + WC, note='Keep Growing Detroit', shots=[('ge', FIT + 'dt14.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=1, t1='2,000곳+', t2='텃밭과 도시 농장'), lines=[
    ('어떤 빈 땅은 밭이 됐어요.', None),
    ('도시 안 텃밭과 농장이 2,000곳 넘게 생겼죠. 빈집 자리를 이웃과 밭에 돌려준 거예요.', '도시 안 텃밭과 농장이 이천 곳 넘게 생겼죠. 빈집 자리를 이웃과 밭에 돌려준 거예요.')]),
  dict(chap=Q3, loc='eastside', attrib='브동산 자체 제작 도식', shots=[('anim', 'lots', dict(steps=dict(empty=0, demo=0, side=0, garden=0), legend=LG))], lines=[
    ('빈 땅이 마당이 되고, 밭이 되며 동네가 다시 촘촘해졌어요. 이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='brushpark', here=2, mm=True, attrib=MBA, shots=[('ge', MB + 'm3_brushpark.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('이제 도심 옆 브러시 파크예요.', None)]),
  dict(chap=Q4, loc='brushpark', attrib='브러시 파크 · 사진 Elisa.rolle · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'dt22.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('백 년 전 부자들의 저택이 늘어섰던 동네인데, 한동안은 저택 사이가 텅 빈 집터였어요.', None)]),
  dict(chap=Q4, loc='brushpark', attrib='브러시 거리 · 사진 w_lemay · CC BY-SA 2.0' + WC, note='The Week(2024)', shots=[('ge', FIT + 'dt25.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그런데 반전이 있어요. 2023년, 디트로이트 인구가 1957년 이후 처음으로 늘었어요.', '그런데 반전이 있어요. 이천이십삼년, 디트로이트 인구가 천구백오십칠년 이후 처음으로 늘었어요.'),
    ('빈 집터였던 이곳에도, 새 집들이 들어서고 있죠.', None)]),
  dict(chap=Q4, loc='downtown', attrib=PEX, note='The Week(2024) · 디트로이트시 소송', shots=[('clip', '37104372', 2)], caption=dict(line=0, t1='한 채에 2명', t2='통계에서 빠진 사람'), lines=[
    ('그리고 시는 인구 통계와 다퉜어요. 허문 집 한 채마다 인구를 두 명씩 빼고 셌다는 거예요.', None),
    ('빈집을 허물었더니, 통계 속 사람까지 지워진 셈이었죠.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='downtown', attrib=PEX, shots=[('clip', '30172863', 0)], lines=[
    ('다시 디트로이트 강가예요.', None),
    ('디트로이트는 집이 남아서 허물었고, 허문 땅은 이웃과 밭에 돌려줬어요.', None),
    ('사람이 떠난 도시가, 작아지는 법을 배운 거죠.', None)]),
  dict(chap=Q5, loc='downtown', attrib='국가데이터처 2025 인구주택총조사', shots=[('anim', 'card', dict(title='우리의 빈집(2025)', items=[('172만 호', '사람이 살지 않는 집', 0), ('8.5%', '전체 주택 중', 0)]))], lines=[
    ('우리도 2025년, 사람이 살지 않는 집이 172만 호예요. 전체 주택의 8.5%죠.', '우리도 이천이십오년, 사람이 살지 않는 집이 백칠십이만 호예요. 전체 주택의 팔 점 오 퍼센트죠.'),
    ('빈집을 허물지, 고쳐 쓸지, 이웃에게 돌려줄지. 우리도 곧 정해야 해요.', None)]),
  dict(chap=Q5, loc='downtown', end=True, attrib=PEX, shots=[('clip', '20786539', 1)], lines=[
    ('다음 편은 호주 사막의 쿠버페디. 사막 사람들은 왜 땅속에 집을 지을까요?', None)]),
]

S1 = [
  dict(tag='디트로이트', loc='eastside', shots=[('clip', '31302812', 2)], lines=[
      ('디트로이트는 2014년부터 집을 3만 채 넘게 허물었어요.', '디트로이트는 이천십사년부터 집을 삼만 채 넘게 허물었어요.', '3만 채')]),
  dict(tag='빈집', loc='eastside', shots=[('anim', 'lots', dict(steps=dict(empty=0), legend=LG[:1]))], lines=[
      ('집이 남아돌았거든요. 빈집만 4만 7천 채였죠.', '집이 남아돌았거든요. 빈집만 사만 칠천 채였죠.', '4만 7천')]),
  dict(tag='빈집', attrib='CC BY 2.0 · PDru2014', loc='eastside', shots=[('ge', FITS + 'dt7.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='빈집은', t2='무너지고 불나고'), lines=[
      ('주인 없는 빈집은 무너지고 불이 났어요.', None, '빈집')]),
  dict(tag='철거', loc='eastside', shots=[('anim', 'lots', dict(steps=dict(empty=0, demo=0), legend=LG[:1]))], lines=[
      ('그래서 살릴 집은 고치고, 나머지는 허물었죠.', None, '허물')]),
  dict(tag='디트로이트', loc='downtown', end=True, shots=[('clip', '15046672', 3)], lines=[('허문 땅은 어떻게 했을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='1942년', attrib='퍼블릭 도메인 · Arthur S. Siegel', loc='downtown', shots=[('ge', FITS + 'dt2_8.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1950년 디트로이트엔 185만 명이 살았어요.', '천구백오십년 디트로이트엔 백팔십오만 명이 살았어요.', '185만')]),
  dict(tag='패커드 공장', attrib='CC BY-SA 3.0 · Albert duce', loc='packard', shots=[('ge', FITS + 'dt8.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('그런데 자동차 공장들이 떠났죠.', None, '공장')]),
  dict(tag='인구', loc='downtown', shots=[('anim', 'bars', dict(title='디트로이트 인구', items=[('1950년', 185, '185만', 'ink', 0), ('2020년', 63.9, '63만 9천', 'brass', 0)]))], lines=[
      ('2020년엔 63만 9천 명, 3분의 1로 줄었어요.', '이천이십년엔 육십삼만 구천 명, 삼분의 일로 줄었어요.', '3분의 1')]),
  dict(tag='디트로이트', loc='downtown', shots=[('clip', '34223663', 2)], sticker=dict(line=0, delay=0.8, t1='2023년', t2='첫 인구 증가'), lines=[
      ('그러다 2023년, 66년 만에 처음 늘었어요.', '그러다 이천이십삼년, 육십육 년 만에 처음 늘었어요.', '2023년')]),
  dict(tag='디트로이트', loc='downtown', end=True, shots=[('clip', '30022653', 2)], lines=[('남은 집은 어떻게 됐을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='빈 땅', loc='eastside', shots=[('anim', 'lots', dict(steps=dict(empty=0, demo=0, side=0), legend=LG[:2]))], lines=[
      ('디트로이트는 빈 땅을 옆집에 100달러에 팔아요.', '디트로이트는 빈 땅을 옆집에 백 달러에 팔아요.', '100달러')]),
  dict(tag='크레인 거리', attrib='CC BY 2.0 · UM SNRE', loc='eastside', shots=[('ge', FITS + 'dt33.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('마당이 넓어진 땅이 2만 1천 필지가 넘죠.', '마당이 넓어진 땅이 이만 천 필지가 넘죠.', '2만 1천')]),
  dict(tag='도시 농장', attrib='CC BY-SA 4.0 · Michipedian', loc='northend', shots=[('ge', FITS + 'dt14.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('텃밭과 도시 농장도 2,000곳 넘게 생겼어요.', '텃밭과 도시 농장도 이천 곳 넘게 생겼어요.', '2,000곳')]),
  dict(tag='텃밭', loc='eastside', shots=[('anim', 'lots', dict(steps=dict(empty=0, demo=0, side=0, garden=0), legend=LG))], sticker=dict(line=0, delay=0.8, t1='빈집 자리를', t2='이웃에게'), lines=[
      ('빈집 자리를 이웃과 밭에 돌려준 거죠.', None, '이웃')]),
  dict(tag='디트로이트', loc='downtown', end=True, shots=[('clip', '30172863', 0)], lines=[('그런데 반전이 있어요. 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['디트로이트', '미국', '빈집', '철거', '도시 축소', '세계 도시 이야기', '도시의 비밀', '도시 농장', '빈집 정책', '도시이야기', '브동산']

SOURCES = [
    ('디트로이트시(2024) — 2014년 이후 주택 철거 3만 채 넘게, 빈집 1만 2천 채 매각·수리', 'https://detroitmi.gov/news/mayor-community-celebrate-8000th-proposal-n-demolition-led-construction-and-demolition-department'),
    ('디트로이트시(2025) — 2014년 토지은행 빈집 4만 7천 채 → 942채', 'https://detroitmi.gov/index%2Ephp/node/101396'),
    ('미국 인구조사국 QuickFacts — 2020년 63만 9,111명', 'https://census.gov/quickfacts/fact/table/detroitcitymichigan/PST120224'),
    ('The Week — 1950년 185만 명·미국 4위, 2023년 1957년 이후 첫 증가, 철거 한 채당 약 2명 차감 소송', 'https://theweek.com/articles/461968/rise-fall-detroit-timeline'),
    ('Building Excellence — 옆집 100달러 매각(side lot), 2014년 이후 2만 1천 필지 넘게', 'https://acppubs.com/BE/article/BFE47706-the-detroit-demolition-department-aids-redevelopment-and-enhances-safety-in-neighborhoods-throughout-the-city'),
    ('Keep Growing Detroit(MOCAD 소개) — 텃밭·도시 농장 2,000곳 넘게 지원', 'https://mocadetroit.org/?p=51080'),
    ('뉴시스(2026.7.28) — 국가데이터처 2025 인구주택총조사, 미거주 주택 172만 2천 호(8.5%)', 'https://www.newsis.com/view/NISX20260728_0003726109'),
]
