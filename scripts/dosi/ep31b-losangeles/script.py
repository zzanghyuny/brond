# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.031 로스앤젤레스(미국) — 새 형식(2026.12.18 Paul).
질문: LA는 왜 끝없이 단독주택만 펼쳐질까?
  답 1(밴나이스): 규칙 — LA시 주거용 땅의 74%는 단독주택만 허용
  답 2(1928년 농장 → 405번): 물과 길 — 1913년 수로, 1915년 편입, 고속도로, 인구 15만 → 85만
  답 3(언덕에서 본 도시): 지켜 냄 — 1960년 1천만 명 그릇이 1990년 약 400만 명으로
  반전: 뒷마당 집(ADU) — 2025년 주택 허가의 41%
  처음 자리로: 한국의 제1종전용주거지역(평창동), 집 100채 중 66채가 아파트
"""
PH = '/home/claude/media/photos_la6/'
MB = '/home/claude/media/mapbox_la6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 도식'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
def ph(n, z=1.15): return [('ge', FIT + n + '.jpg', 1.0, z, 0.0, 0.0)]
def phs(n, z=1.25): return [('ge', FITS + n + '.jpg', 1.0, z, 0.0, 0.0)]
def mb(n, z=1.3): return [('ge', MB + n + '.jpg', 1.0, z, 0.0, 0.0)]
MM = (-118.72, 33.92, -118.12, 34.36)
STOPS = [('valley', '샌퍼낸도 밸리'), ('interchange', '405·101 인터체인지'), ('valley', '밸리의 뒷마당')]
Q0 = '질문  왜 단독주택만 펼쳐질까'
Q1 = '질문 1  이 땅엔 무엇을 짓나'
Q2 = '질문 2  집은 언제 들어왔나'
Q3 = '질문 3  왜 그대로일까'
Q4 = '반전  뒷마당에 집이 생긴다'
Q5 = '다시 처음 자리'
ZONE = ('anim', 'yards', dict(steps=dict(zone=0), side=dict(title=('LA시 주거용 땅', 0), big=('74%', 0), sub=('단독주택만 허용', 0))))
ADU = ('anim', 'yards', dict(steps=dict(zone=0, adu=0), side=dict(title=('2025년 LA 주택 허가', 0), big=('41%', 0), sub=('뒷마당 집(ADU)', 0))))
POP = ('anim', 'bars', dict(title='샌퍼낸도 밸리 인구', items=[('1940년', 15, '15만 명', 'ink', 0), ('1960년', 85, '85만 명', 'brass', 0)]))
CAP = ('anim', 'bars', dict(title='LA가 담을 수 있게 계획한 인구', items=[('1960년', 1000, '약 1,000만 명', 'ink', 0), ('1990년', 400, '약 400만 명', 'brass', 0)]))

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True, question_key='단독주택',
    story=['LA는 왜 끝없이 단독주택만 펼쳐질까?',
           '→ 답 1: 규칙 — LA시 주거용 땅의 74%는 단독주택만 허용 → 그런데 그 많은 집은 언제, 어떻게 들어왔나?',
           '→ 답 2: 물과 길 — 1913년 수로와 고속도로가 농장을 주택가로, 인구 15만 → 85만 → 그럼 사람이 늘었는데 왜 높은 집으로 바뀌지 않았나?',
           '→ 답 3: 지켜 냈다 — 집주인들이 나서 1천만 명 그릇을 약 400만 명으로 줄였다',
           '→ 반전: 2025년 LA 주택 허가의 41%가 뒷마당 집 — 안에서부터 채워진다',
           '답: 그렇게만 짓게 한 규칙, 물과 길, 그걸 지킨 집주인 — 한국은 집 100채 중 66채가 아파트'],
    no=31, city='로스앤젤레스', country='미국', slug='losangeles', key='la', series_id='CITY-031-LOSANGELES',
    title='LA는 왜 끝없이 단독주택만 펼쳐질까', subtitle='샌퍼낸도 밸리를 걸으며 찾은 세 겹의 답',
    yt_title='LA는 왜 끝없이 단독주택만 펼쳐질까 | 로스앤젤레스(미국) · 세계 도시 이야기',
    title_options=['LA는 왜 끝없이 단독주택만 펼쳐질까 (추천)', '아파트를 못 짓는 땅 74%', '닭 농장이 85만 명 주택가로', '1천만 명 도시를 400만으로 줄인 사람들', 'LA 뒷마당에 집이 생긴다'],
    shorts={'S1': ('아파트를', '못 짓는 땅'), 'S2': ('농장이', '주택가로'), 'S3': ('단독주택을', '지킨 사람들')},
    shorts_title={'S1': '아파트를 못 짓는 땅 74% | LA(미국) · 세계 도시 이야기',
                  'S2': '닭 농장이 85만 명 주택가로 | LA(미국) · 세계 도시 이야기',
                  'S3': 'LA가 일부러 작아진 이유 | LA(미국) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_la6/', geo='/home/claude/brond/scripts/dosi/ep31b-losangeles/geo.json',
    work='/home/claude/work/ep31n/', center=(-118.4000, 34.1000),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'losangeles-house-youtube', 'S1': 'losangeles-house-shorts-1', 'S2': 'losangeles-house-shorts-2', 'S3': 'losangeles-house-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(기록사진·CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/losangeles-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   '미국 국립문서기록관리청(NARA), 「San Fernando Valley, Chicken and Rabbit Ranches」(1928) · 퍼블릭 도메인 · Wikimedia Commons',
                   'Federal Highway Administration, 「CA 23 I405 NARA 1963」 · 퍼블릭 도메인 · Wikimedia Commons',
                   'Los Angeles Times, 「View of hills and part of the Owens Valley aqueduct called the Cascades」 · CC BY 4.0 · Wikimedia Commons',
                   'Goodyear Tire and Rubber Company, 「Construction work for the interchange joining Arroyo Seco, Harbor, Hollywood and Santa Ana freeways」 · CC BY 4.0 · Wikimedia Commons',
                   'JGKlein, 「Suburban neighborhood, Van Nuys, CA」 · 퍼블릭 도메인 · Wikimedia Commons',
                   'Michael Adams, 「San Fernando Valley 12 16 2016」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'SnapADU, 「Exterior of a Snap ADU Build」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Korea.net, 「KOCIS Korea Pyeongchang dong Snow 01」 · CC BY-SA 2.0 · Wikimedia Commons',
                   'Alfred Twu, 「South-Los-Angeles-subdivision-houses」 · CC0 · Wikimedia Commons'],
    yt_intro='미국 로스앤젤레스, 하늘에서 보면 단독주택이 지평선까지 이어져요. 왜 그럴까요? 샌퍼낸도 밸리에서 405번 고속도로를 지나 다시 밸리의 뒷마당까지 걸으며 답을 세 겹으로 찾아봤어요 — 단독주택만 짓게 한 규칙, 농장을 바꾼 물과 길, 그리고 그걸 지켜 낸 집주인들.',
    shorts_desc={'S1': 'LA시 주거용 땅의 74%는 단독주택만 지을 수 있게 정해진 땅이에요. 규칙이 도시의 모양을 정했어요.\n출처: UC버클리 OBI(2022), LAist',
                 'S2': '1928년 샌퍼낸도 밸리는 닭과 토끼를 키우던 농장이었어요. 수로와 고속도로가 놓이며 인구가 1940년 15만에서 1960년 85만 명이 됐어요.\n출처: NARA, SCA Roadside',
                 'S3': '1960년 LA는 약 1천만 명이 살 수 있게 계획됐지만, 집주인들이 나서며 1990년엔 그 그릇이 약 400만 명으로 줄었어요.\n출처: UC버클리 터너센터, LA시 도시계획국'},
    thumbs=dict(LONG=dict(img=CM + 'la12.jpg', cx=0.45, lines=['LA는 왜', '단독주택만', '펼쳐질까'], sub='단독주택만 짓는 땅 ', accent='74%', credit='사진 Alfred Twu · CC0'),
                LONG_B=dict(img=CM + 'la6.jpg', cx=0.5, lines=['닭 농장이', '주택가로'], sub='1928년 ', accent='샌퍼낸도 밸리', credit='사진 NARA · 퍼블릭 도메인'),
                LONG_C=dict(img=CM + 'la8.jpg', cx=0.6, lines=['산을 넘어온', '고속도로'], sub='인구 15만 → ', accent='85만', credit='사진 FHWA · 퍼블릭 도메인'),
                S1=dict(kind='photo', img=FITS + 'la12.jpg', credit='사진 Alfred Twu · CC0', cx=0.5, cy=0.5, big='74%', small='단독주택만 허용'),
                S2=dict(kind='photo', img=FITS + 'la6.jpg', credit='사진 NARA · 퍼블릭 도메인', cx=0.5, cy=0.5, big='85만 명', small='1960년 밸리 인구'),
                S3=dict(kind='photo', img=FITS + 'la1.jpg', credit='사진 Michael Adams · CC BY-SA 3.0', cx=0.5, cy=0.5, big='1천만→400만', small='LA가 담을 인구')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='valley', label='샌퍼낸도 밸리', at=0, d=0.2, color='brass', r=9, off=(-1, -0.4), anchor='rm', lcolor='brass', size=26),
             dict(p='interchange', label='405·101 인터체인지', at=0, d=0.7, color='ink', r=7, off=(-1, 0.4), anchor='rm', lcolor='ink', size=24),
             dict(p='la', label='LA 도심', at=0, d=1.1, color='ink', r=7, off=(1, 0.3), lcolor='ink', size=24)],
    side=dict(title=('로스앤젤레스시', 0), big=('약 390만 명', 0), sub=('그중 약 180만 명이 밸리에', 0))))

LONG = [
  dict(chap=Q0, loc='la', title=True, attrib=PEX, shots=[('clip', '4566146', 2), ('clip', '35178012', 6)], lines=[
    ('미국 로스앤젤레스. 약 390만 명이 사는, 미국에서 두 번째로 큰 도시예요.', '미국 로스앤젤레스. 약 삼백구십만 명이 사는, 미국에서 두 번째로 큰 도시예요.'),
    ('그런데 조금만 올라가서 보면, 끝도 없이 단독주택이에요.', None)]),
  dict(chap=Q0, loc='la', attrib=PEX, shots=[('clip', '34078411', 8)], lines=[
    ('집 한 채에 마당 하나, 차고 하나. 이런 블록이 지평선까지 이어지죠.', None)]),
  dict(chap=Q0, loc='valley', attrib=OSM, note='브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음', shots=[ARRIVE], lines=[
    ('LA는 왜 끝없이 단독주택만 펼쳐질까요?', '엘에이는 왜 끝없이 단독주택만 펼쳐질까요?'),
    ('샌퍼낸도 밸리에서 시작해, 고속도로 인터체인지를 지나, 다시 밸리의 뒷마당까지 가 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='valley', here=0, mm=True, attrib='밴나이스 주택가 · 사진 JGKlein · 퍼블릭 도메인' + WC, shots=ph('la11'), lines=[
    ('먼저 도착한 곳은 샌퍼낸도 밸리, 밴나이스의 주택가예요. 가로수 뒤로 낮은 집들이 줄지어 있어요.', None)]),
  dict(chap=Q1, loc='valley', attrib=PEX, shots=[('clip', '30144383', 2)], lines=[
    ('언덕에 올라 보면 반듯한 격자예요. 약 180만 명이 사는 넓은 골짜기가 이런 집으로 가득 찼죠.', '언덕에 올라 보면 반듯한 격자예요. 약 백팔십만 명이 사는 넓은 골짜기가 이런 집으로 가득 찼죠.')]),
  dict(chap=Q1, loc='valley', attrib=SELF, note='UC버클리 OBI(2022) · LAist', shots=[ZONE], lines=[
    ('이유는 규칙이에요. LA시 주거용 땅의 74%는, 단독주택만 지을 수 있게 정해 놓은 땅이거든요.', '이유는 규칙이에요. 엘에이시 주거용 땅의 칠십사 퍼센트는, 단독주택만 지을 수 있게 정해 놓은 땅이거든요.'),
    ('땅 주인이 원해도 아파트를 올릴 수 없었어요. 규칙이 도시의 모양을 정한 거예요. 이게 첫 번째 답이에요.', None)]),
  # 답 2
  dict(chap=Q2, loc='valley', attrib='1928년 샌퍼낸도 밸리 · 사진 NARA · 퍼블릭 도메인' + WC, shots=ph('la6'), caption=dict(line=0, t1='1928년', t2='같은 골짜기'), lines=[
    ('그런데 그 많은 집은 언제 들어섰을까요? 이건 1928년 이곳이에요. 닭과 토끼를 키우던 농장이었죠.', '그런데 그 많은 집은 언제 들어섰을까요? 이건 천구백이십팔년 이곳이에요. 닭과 토끼를 키우던 농장이었죠.')]),
  dict(chap=Q2, loc='cascades', attrib='LA 수로 캐스케이즈(뒤에 찍은 모습) · 사진 Los Angeles Times · CC BY 4.0' + WC, note='LA Almanac', shots=ph('la9'), caption=dict(line=0, t1='1913년', t2='물이 먼저 왔다'), lines=[
    ('먼저 온 건 물이에요. 1913년, 먼 산골 오언스 밸리의 물이 수로를 타고 이 비탈로 쏟아져 내렸어요.', '먼저 온 건 물이에요. 천구백십삼년, 먼 산골 오언스 밸리의 물이 수로를 타고 이 비탈로 쏟아져 내렸어요.')]),
  dict(chap=Q2, loc='valley', attrib='샌퍼낸도 밸리 · ' + MBA, note='waterandpower.org', shots=mb('m1_valley'), lines=[
    ('그 물을 쓰려고, 밸리 주민들은 1915년 투표로 LA에 들어왔어요. 681 대 25였죠.', '그 물을 쓰려고, 밸리 주민들은 천구백십오년 투표로 엘에이에 들어왔어요. 육백팔십일 대 이십오였죠.')]),
  dict(chap=Q2, loc='la', attrib='고속도로 입체교차로 공사 · 사진 Goodyear · CC BY 4.0' + WC, shots=ph('la10'), lines=[
    ('그다음은 길이에요. 시내에 고속도로가 놓이자, 멀리 살아도 차로 출근할 수 있게 됐어요.', None)]),
  dict(chap=Q2, loc='interchange', attrib='1963년 405번 고속도로 · 사진 FHWA · 퍼블릭 도메인' + WC, note='cahighways.org', shots=ph('la8'), caption=dict(line=0, t1='1962년 12월', t2='산을 넘은 405번'), lines=[
    ('1962년엔 산을 깎아 만든 405번 고속도로가, 밸리와 산 너머 서쪽 동네를 이었죠.', '천구백육십이년엔 산을 깎아 만든 사백오번 고속도로가, 밸리와 산 너머 서쪽 동네를 이었죠.')]),
  dict(chap=Q2, loc='valley', attrib=SELF, note='SCA Roadside(San Fernando Valley at Midcentury)', shots=[POP], lines=[
    ('밸리 인구는 1940년 15만 명에서 1960년 85만 명이 됐어요. 물과 길이 농장을 주택가로 바꾼 거예요. 이게 두 번째 답이에요.', '밸리 인구는 천구백사십년 십오만 명에서 천구백육십년 팔십오만 명이 됐어요. 물과 길이 농장을 주택가로 바꾼 거예요. 이게 두 번째 답이에요.')]),
  # 답 3
  dict(chap=Q3, loc='interchange', here=1, mm=True, attrib='405·101 인터체인지 · ' + MBA, shots=mb('m4_interchange'), lines=[
    ('그럼 사람이 이렇게 늘었는데, 왜 높은 집으로 바뀌지 않았을까요?', None)]),
  dict(chap=Q3, loc='la', attrib=PEX, note='UC버클리 터너센터 · Morrow(UCLA, 2013)', shots=[('clip', '4196555', 6)], lines=[
    ('사실 1960년의 LA는, 약 1천만 명까지 살 수 있게 계획된 도시였어요.', '사실 천구백육십년의 엘에이는, 약 천만 명까지 살 수 있게 계획된 도시였어요.')]),
  dict(chap=Q3, loc='la', attrib=PEX, note='LA시 「Historic Housing and Land Use Study」', shots=[('clip', '30670726', 5)], lines=[
    ('그런데 1970년대부터 집주인들이, 우리 동네가 빽빽해지는 건 싫다며 나섰어요. 지을 수 있는 집의 수를 계속 줄여 갔죠.', '그런데 천구백칠십년대부터 집주인들이, 우리 동네가 빽빽해지는 건 싫다며 나섰어요. 지을 수 있는 집의 수를 계속 줄여 갔죠.')]),
  dict(chap=Q3, loc='la', attrib=SELF, note='UC버클리 터너센터 · LA시 도시계획국', shots=[CAP], lines=[
    ('1990년엔 그 그릇이 약 400만 명으로 줄었어요. 단독주택 도시는 저절로 된 게 아니라, 지켜 낸 거예요. 이게 세 번째 답이에요.', '천구백구십년엔 그 그릇이 약 사백만 명으로 줄었어요. 단독주택 도시는 저절로 된 게 아니라, 지켜 낸 거예요. 이게 세 번째 답이에요.')]),
  # 반전
  dict(chap=Q4, loc='valley', here=2, mm=True, attrib=PEX, shots=[('clip', '16546700', 2)], lines=[
    ('그런데 반전이 있어요. 요즘 이 조용한 단독주택 동네의 뒷마당이 바뀌고 있어요.', None)]),
  dict(chap=Q4, loc='valley', attrib='캘리포니아의 뒷마당 집 · 사진 SnapADU · CC BY-SA 4.0' + WC, shots=ph('la13'), lines=[
    ('마당에 작은 집을 한 채 더 짓는 거예요. 캘리포니아주가 법을 바꾸면서 허가받기가 쉬워졌거든요.', None)]),
  dict(chap=Q4, loc='valley', attrib=SELF, note='LA Business Journal · Backyard Stack(주 정부 자료 집계, 2025)', shots=[ADU], lines=[
    ('2025년 LA에서 허가받은 집의 41%, 7,400여 채가 이런 뒷마당 집이었어요. 단독주택 동네가 안에서부터 채워지고 있는 거죠.', '이천이십오년 엘에이에서 허가받은 집의 사십일 퍼센트, 칠천사백여 채가 이런 뒷마당 집이었어요. 단독주택 동네가 안에서부터 채워지고 있는 거죠.')]),
  # 처음 자리로
  dict(chap=Q5, loc='valley', attrib='샌퍼낸도 밸리 · 사진 Michael Adams · CC BY-SA 3.0' + WC, shots=ph('la1'), lines=[
    ('다시 밸리의 언덕이에요.', None),
    ('LA에 단독주택만 펼쳐지는 건, 그렇게만 짓게 한 규칙과 물과 길, 그리고 그걸 지킨 집주인들 때문이에요.', '엘에이에 단독주택만 펼쳐지는 건, 그렇게만 짓게 한 규칙과 물과 길, 그리고 그걸 지킨 집주인들 때문이에요.')]),
  dict(chap=Q5, loc='pyeongchang', attrib='서울 평창동 · 사진 Korea.net · CC BY-SA 2.0' + WC, note='국토계획법 시행령 별표 2', shots=ph('la14'), lines=[
    ('우리나라에도 단독주택 위주로만 짓는 땅이 있어요. 제1종전용주거지역, 서울 평창동 산자락 같은 곳이죠.', '우리나라에도 단독주택 위주로만 짓는 땅이 있어요. 제일종 전용주거지역, 서울 평창동 산자락 같은 곳이죠.')]),
  dict(chap=Q5, loc='pyeongchang', attrib='서울 한강변 · ' + MBA, note='2025 인구주택총조사 아파트 65.8%', shots=[('ge', '/home/claude/media/mapbox_ko6/m2_seoul_han.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('하지만 우리는 집 100채 중 66채가 아파트예요. 마당 있는 집이 이어지는 도시와 높은 집이 모인 도시, 여러분은 어디에 살고 싶으세요?', '하지만 우리는 집 백 채 중 육십육 채가 아파트예요. 마당 있는 집이 이어지는 도시와 높은 집이 모인 도시, 여러분은 어디에 살고 싶으세요?')]),
  dict(chap=Q5, loc='la', end=True, attrib=PEX, shots=[('clip', '7005445', 4)], lines=[
    ('다음 편은 콜롬비아 메데인. 위험한 산동네는 어떻게 에스컬레이터 마을이 됐을까요?', None)]),
]

S1 = [
  dict(tag='LA', loc='la', shots=[('clip', '35178012', 14)], lines=[('LA는 왜 단독주택만 끝없이 이어질까요?', '엘에이는 왜 단독주택만 끝없이 이어질까요?', '단독주택')]),
  dict(tag='LA', attrib='CC0 · Alfred Twu', loc='la', shots=phs('la12'), lines=[('사람들이 마당을 좋아해서만은 아니에요.', None, '마당')]),
  dict(tag='LA 주거용 땅', loc='valley', shots=[ZONE], lines=[('주거용 땅의 74%가 단독주택만 되는 땅이거든요.', '주거용 땅의 칠십사 퍼센트가 단독주택만 되는 땅이거든요.', '74%')]),
  dict(tag='밴나이스', attrib='퍼블릭 도메인 · JGKlein', loc='valley', shots=phs('la11'), sticker=dict(line=0, delay=0.8, t1='아파트를', t2='못 짓는 땅'), lines=[('땅 주인이 원해도 아파트는 못 올렸어요.', None, '아파트')]),
  dict(tag='LA', loc='valley', shots=[('clip', '34709657', 1)], lines=[('규칙이 도시의 모양을 정한 거예요.', None, '규칙')]),
  dict(tag='LA', loc='valley', end=True, shots=[('clip', '30144383', 6)], lines=[('그런데 이 집들은 언제 생겼을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='1928년', attrib='퍼블릭 도메인 · NARA', loc='valley', shots=phs('la6'), lines=[('1928년 LA의 샌퍼낸도 밸리예요.', '천구백이십팔년 엘에이의 샌퍼낸도 밸리예요.', '1928년')]),
  dict(tag='샌퍼낸도 밸리', loc='valley', shots=[('ge', MB + 'm1_valley.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[('닭과 토끼를 키우던 농장이 이렇게 바뀌었어요.', None, '농장')]),
  dict(tag='1913년', attrib='CC BY 4.0 · Los Angeles Times', loc='cascades', shots=phs('la9'), lines=[('먼저 수로를 타고 물이 왔고,', None, '물')]),
  dict(tag='405번 고속도로', attrib='퍼블릭 도메인 · FHWA', loc='interchange', shots=phs('la8'), sticker=dict(line=0, delay=0.6, t1='산을 넘은', t2='고속도로'), lines=[('다음엔 산을 넘어 고속도로가 왔죠.', None, '고속도로')]),
  dict(tag='밸리 인구', loc='valley', shots=[POP], lines=[('20년 만에 15만 명이 85만 명이 됐어요.', '이십 년 만에 십오만 명이 팔십오만 명이 됐어요.', '85만')]),
  dict(tag='LA', loc='interchange', end=True, shots=[('clip', '14388545', 10)], lines=[('왜 아파트는 안 들어섰을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='LA', loc='la', shots=[('clip', '4196555', 20)], lines=[('LA는 일부러 작아진 도시예요.', '엘에이는 일부러 작아진 도시예요.', '일부러')]),
  dict(tag='1960년', loc='la', shots=[('clip', '4566146', 10)], lines=[('1960년엔 1천만 명까지 살 수 있게 계획됐거든요.', '천구백육십년엔 천만 명까지 살 수 있게 계획됐거든요.', '1천만')]),
  dict(tag='LA 언덕', loc='la', shots=[('clip', '30670726', 20)], lines=[('그런데 집주인들이 빽빽한 동네는 싫다고 나섰어요.', None, '집주인')]),
  dict(tag='LA가 담을 인구', loc='la', shots=[CAP], lines=[('1990년엔 그 그릇이 약 400만 명으로 줄었죠.', '천구백구십년엔 그 그릇이 약 사백만 명으로 줄었죠.', '400만')]),
  dict(tag='샌퍼낸도 밸리', attrib='CC BY-SA 3.0 · Michael Adams', loc='valley', shots=phs('la1'), sticker=dict(line=0, delay=0.8, t1='저절로가 아니라', t2='지켜 낸 것'), lines=[('단독주택 도시는 지켜 낸 결과예요.', None, '지켜 낸')]),
  dict(tag='LA', loc='valley', end=True, shots=[('clip', '16546700', 6)], lines=[('그런데 요즘 뒷마당이 바뀐대요. 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['LA', '로스앤젤레스', '미국', '단독주택', '용도지역', '샌퍼낸도밸리', '세계 도시 이야기', '도시의 비밀', '도시이야기', '브동산']

SOURCES = [
    ('LAist(UC버클리 OBI 연구 보도, 2022) — LA시 주거용 땅의 74%가 단독주택 전용(광역권은 77.7%)', 'https://laist.com/news/housing-homelessness/heres-how-las-suburban-style-zoning-contributes-to-racial-disparities-uc-berkeley-study'),
    ('NARA 사진 원본 표기 — 1928년 3월 샌퍼낸도 밸리 「Chicken and Rabbit Ranches」', 'https://commons.wikimedia.org/wiki/File:California_-_San_Fernando_Valley_-_NARA_-_23935175.jpg'),
    ('LA Almanac — 1913년 11월 5일 LA 수로 개통 / waterandpower.org — 1915년 3월 29일 밸리 편입 투표 681 대 25', 'https://waterandpower.org/museum/Early_Views_of_the_San_Fernando_Valley_3_of_10.html'),
    ('cahighways.org — 1962년 12월 21일 샌디에이고 고속도로(405) 밸리~웨스트LA 구간 개통', 'https://cahighways.org/wordpress/?p=4333'),
    ('SCA Roadside 「San Fernando Valley at Midcentury」 — 밸리 인구 1940년 15만 → 20년 뒤 85만', 'https://sca-roadside.org/?p=7440'),
    ('waterandpower.org — 밸리 현재 인구 약 180만 명', 'https://waterandpower.org/museum/Community_Name_Origins_SFV.html'),
    ('UC버클리 터너센터(Morrow 2013 인용) — 계획 수용 인구 1960년 약 1,000만 → 1990년 약 400만(다른 UCLA 논문은 약 395만~450만)', 'https://ternercenter.berkeley.edu/wp-content/uploads/2023/04/MLM-Built-Out-Cities-2020.pdf'),
    ('LA시 도시계획국 「Historic Housing and Land Use Study」 — 1960~70년대 집주인 운동과 수용 인구 축소', 'https://planning.lacity.gov/odocument/3eaaa5ce-d96c-4325-a1b8-557218bbd0f5/Historic_Housing_and_Land_Use_Study.pdf'),
    ('The Cool Down·LA Business Journal(2026) — 2025년 LA시 ADU 허가 7,439건, 전체 주택 허가 18,057건의 41%', 'https://www.thecooldown.com/green-home/los-angeles-backyard-home-permits-california/'),
    ('찾기쉬운 생활법령 — 제1종전용주거지역 건축 제한(단독주택 중심, 연립·다세대는 조례로) / 국가데이터처 2025 인구주택총조사 — 아파트 65.8%', 'https://www.easylaw.go.kr/CSA/template/hwp/csm/2602/1-2-1-1/parsed/content.view.html'),
]
