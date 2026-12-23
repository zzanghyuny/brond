# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.030 카이로(이집트) — 새 형식(2026.12.18 Paul).
질문: 카이로 사람들은 왜 무덤에 살까?
  답 1(북쪽 묘지): 무덤 안에 원래 방이 있었다 — 가족 묘는 방·마당 딸린 집 모양, 무덤지기가 대대로 살았다
  답 2(시타델에서 본 도시): 집이 모자란 도시 — 1952년 혁명 뒤 이주, 광역 인구 약 2,200만, 1992년 지진
  답 3(골목): 죽은 자의 도시가 산 동네가 됐다 — 길이 약 6km 묘지에 가게·학교, 몇 대째 사는 가족(주민 수 추정 수만~50만 명)
  반전: 2020년 17.5km 고속도로 공사로 무덤과 집을 허묾
  처음 자리로: 부산 아미동 비석마을 — 1906년 일본인 공동묘지 위 피란민 판잣집, 2022년 부산 첫 등록문화재
"""
PH = '/home/claude/media/photos_ca6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_ca6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 도식'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (31.22, 30.00, 31.31, 30.07)
STOPS = [('north', '북쪽 묘지'), ('citadel', '시타델'), ('road', '묘지 사이 새 도로')]
Q0 = '질문  왜 무덤에 살까'
Q1 = '질문 1  무덤에 방이 있나'
Q2 = '질문 2  왜 무덤까지 왔나'
Q3 = '질문 3  지금은 어떤 동네'
Q4 = '반전  무덤 사이로 고속도로'
Q5 = '다시 처음 자리'
TOMB = ('anim', 'card', dict(title='카이로의 가족 묘', items=[('방·마당', '찾아온 가족이 머무는 곳', 0), ('무덤지기', '대대로 곁에 산 사람', 0)]))
POP = ('anim', 'card', dict(title='카이로', items=[('약 2,200만 명', '광역 인구(2023)', 0), ('수만~50만 명', '무덤 동네 주민(추정)', 0)]))

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='무덤에',
    story=['카이로 사람들은 왜 무덤에 살까?',
           '→ 답 1: 무덤 안에 원래 방이 있었다 — 가족 묘는 방과 마당이 딸린 집 모양, 무덤지기가 대대로 곁에 살았다 → 그런데 왜 무덤지기가 아닌 사람까지 왔나?',
           '→ 답 2: 집이 모자란 도시 — 1952년 혁명 뒤 몰려온 사람들, 지금 광역 인구 약 2,200만, 1992년 지진 → 그럼 지금 그곳은 어떤 동네인가?',
           '→ 답 3: 죽은 자의 도시가 산 사람의 동네가 됐다 — 가게·학교, 몇 대째 사는 가족, 주민 추정 수만~50만 명',
           '→ 반전: 2020년 무덤 사이로 17.5km 고속도로 — 무덤도 집도 허물었다',
           '답: 무덤엔 방이 있었고, 도시엔 집이 모자랐기 때문 — 부산 아미동 비석마을도 무덤 위에 지은 동네'],
    no=30, city='카이로', country='이집트', slug='cairo', key='ca', series_id='CITY-030-CAIRO',
    title='카이로 사람들은 왜 무덤에 살까', subtitle='카이로를 걸으며 찾은 세 겹의 답',
    yt_title='카이로 사람들은 왜 무덤에 살까 | 카이로(이집트) · 세계 도시 이야기',
    title_options=['카이로 사람들은 왜 무덤에 살까 (추천)', '죽은 자의 도시에 사는 사람들', '무덤 안에 방이 있다', '2,200만 도시의 집 부족', '무덤 사이로 고속도로'],
    shorts={'S1': ('무덤 안에', '방이 있다'), 'S2': ('집이', '모자란 도시'), 'S3': ('죽은 자의 도시', '산 동네')},
    shorts_title={'S1': '무덤 안에 방이 있다 | 카이로(이집트) · 세계 도시 이야기',
                  'S2': '집이 모자라 무덤까지 | 카이로(이집트) · 세계 도시 이야기',
                  'S3': '죽은 자의 도시에 사는 사람들 | 카이로(이집트) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_ca6/', geo='/home/claude/brond/scripts/dosi/ep30b-cairo/geo.json',
    work='/home/claude/work/ep30n/', center=(31.2600, 30.0400),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'cairo-tombs-youtube', 'S1': 'cairo-tombs-shorts-1', 'S2': 'cairo-tombs-shorts-2', 'S3': 'cairo-tombs-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(기록사진·CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/cairo-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'Michal Huniewicz, 「City of the Dead Cairo」「Main the City of the Dead」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Casual Builder, 「Northern Cemetery tombs」「City of the Dead (south)」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'H. Hakan Atik, 「Looking over Qarafat Bâb al-Wazir to Cairo Citadel」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Bertramz, 「Cairo,Qarafa1」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Rgoogin, 「City-of-the-Dead」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Cornell University Library, 「Cairo. Citadel and Mamluk Tombs」 · 저작권 제한 없음 · Wikimedia Commons',
                   'Fouad GM, 「Pilgrims at the tomb of al-hafidh Ibn Hajar Al-Asqalani」 · CC BY 2.0 · Wikimedia Commons',
                   'Vyacheslav Argenberg, 「Cairo skyline, Panoramic view」 · CC BY 4.0 · Wikimedia Commons'],
    yt_intro='이집트 카이로 동쪽엔 길이 약 6km의 거대한 옛 묘지, 죽은 자의 도시가 있어요. 그런데 그 무덤 사이에서 사람들이 밥을 짓고 아이를 키워요. 왜 그럴까요? 북쪽 묘지에서 시타델, 묘지 사이 새 도로까지 걸으며 답을 세 겹으로 찾아봤어요 — 방이 있는 무덤, 집이 모자란 도시, 그리고 산 사람의 동네가 된 묘지.',
    shorts_desc={'S1': '카이로의 가족 묘는 방과 마당이 딸린 집 모양이에요. 명절이면 가족이 찾아와 머물렀고, 무덤을 지키는 무덤지기가 대대로 곁에 살았어요.\n출처: Al Jazeera, Apollo Magazine',
                 'S2': '1952년 혁명 뒤 일자리를 찾아 사람들이 몰려들었고, 지금 카이로 광역 인구는 약 2,200만 명이에요. 집이 모자라자 사람들은 무덤까지 왔어요.\n출처: Business Insider, EBSCO',
                 'S3': '죽은 자의 도시엔 가게와 학교가 있고, 몇 대째 사는 가족도 있어요. 주민 수는 수만에서 50만 명까지 추정이 엇갈려요.\n출처: National Geographic, Middle East Eye'},
    thumbs=dict(LONG=dict(img=CM + 'ca7.jpg', cx=0.5, lines=['카이로 사람들은', '왜 무덤에', '살까'], sub='', accent='죽은 자의 도시', credit='사진 Rgoogin · CC BY-SA 3.0'),
                LONG_B=dict(img=CM + 'ca5.jpg', cx=0.5, lines=['무덤 사이', '50만 명?'], sub='길이 약 ', accent='6km', credit='사진 H. Hakan Atik · CC BY-SA 4.0'),
                LONG_C=dict(img=CM + 'ca3.jpg', cx=0.5, lines=['무덤 안에', '방이 있다'], sub='', accent='무덤지기', credit='사진 Casual Builder · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=FITS + 'ca7.jpg', credit='사진 Rgoogin · CC BY-SA 3.0', cx=0.5, cy=0.5, big='방·마당', small='무덤 안의 집'),
                S2=dict(kind='photo', img=FITS + 'ca12.jpg', credit='사진 Vyacheslav Argenberg · CC BY 4.0', cx=0.5, cy=0.5, big='2,200만', small='카이로 광역 인구'),
                S3=dict(kind='photo', img=FITS + 'ca6.jpg', credit='사진 Bertramz · CC BY-SA 3.0', cx=0.5, cy=0.5, big='6km', small='죽은 자의 도시')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='north', label='북쪽 묘지', at=0, d=0.2, color='brass', r=9, off=(1, -0.3), lcolor='brass', size=26),
             dict(p='citadel', label='시타델', at=0, d=0.7, color='ink', r=7, off=(-1, 0.3), anchor='rm', lcolor='ink', size=24),
             dict(p='south', label='남쪽 묘지', at=0, d=1.1, color='ink', r=7, off=(1, 0.4), lcolor='ink', size=24)],
    side=dict(title=('죽은 자의 도시', 0), big=('약 6km', 0), sub=('카이로 동쪽 옛 묘지', 0))))

LONG = [
  dict(chap=Q0, loc='cairo', title=True, attrib=PEX, shots=[('clip', '41326764', 2), ('clip', '32537546', 1)], lines=[
    ('이집트 카이로. 광역 인구 약 2,200만 명이 사는 아프리카의 큰 도시예요.', '이집트 카이로. 광역 인구 약 이천이백만 명이 사는 아프리카의 큰 도시예요.'),
    ('그런데 이 도시 동쪽엔, 사람들이 무덤 사이에 사는 동네가 있어요.', None)]),
  dict(chap=Q0, loc='north', attrib='죽은 자의 도시 · 사진 Rgoogin · CC BY-SA 3.0' + WC, shots=[('ge', FIT + 'ca7.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('무덤 옆 문 앞에 스쿠터가 서 있고, 빨래가 널려 있죠. 이름도 죽은 자의 도시예요.', None)]),
  dict(chap=Q0, loc='cairo', attrib=OSM, note='브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음', shots=[ARRIVE], lines=[
    ('카이로 사람들은 왜 무덤에 살까요?', None),
    ('북쪽 묘지에서 시작해, 시타델에 올랐다가, 묘지 사이 새 도로까지 가 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='north', here=0, mm=True, attrib='북쪽 묘지 · 사진 Casual Builder · CC BY-SA 4.0' + WC, note='UNESCO 역사도시 카이로(1979)', shots=[('ge', FIT + 'ca3.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 북쪽 묘지예요. 13세기부터 15세기, 맘루크 왕조의 술탄들이 묻힌 곳이죠.', '먼저 도착한 곳은 북쪽 묘지예요. 십삼세기부터 십오세기, 맘루크 왕조의 술탄들이 묻힌 곳이죠.')]),
  dict(chap=Q1, loc='north', attrib=SELF, note='Al Jazeera(2023) · Apollo Magazine(2020)', shots=[TOMB], lines=[
    ('여기 가족 묘는 담장 안에 방과 마당이 있는, 작은 집 모양이에요. 명절이면 가족이 찾아와 머물렀죠.', None)]),
  dict(chap=Q1, loc='north', attrib='무덤 안 참배객 · 사진 Fouad GM · CC BY 2.0' + WC, shots=[('ge', FIT + 'ca15.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('그리고 무덤을 지키는 무덤지기가 대대로 그 곁에 살았어요. 무덤 안에 원래 방이 있었던 거예요. 이게 첫 번째 답이에요.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='citadel', here=1, mm=True, attrib=PEX, shots=[('clip', '41326867', 2)], lines=[
    ('그런데 왜 무덤지기가 아닌 사람들까지 왔을까요? 시타델에 올라 도시를 보면 답이 보여요.', None)]),
  dict(chap=Q2, loc='citadel', attrib='시타델에서 본 묘지 · 사진 H. Hakan Atik · CC BY-SA 4.0' + WC, note='Business Insider · EBSCO', shots=[('ge', FIT + 'ca5.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='1952년 이후', t2='도시로 몰려든 사람들'), lines=[
    ('1952년 혁명 뒤 공장이 늘자, 일자리를 찾아 시골 사람들이 몰려왔어요. 집은 턱없이 모자랐죠.', '천구백오십이년 혁명 뒤 공장이 늘자, 일자리를 찾아 시골 사람들이 몰려왔어요. 집은 턱없이 모자랐죠.')]),
  dict(chap=Q2, loc='citadel', attrib='카이로 · 사진 Vyacheslav Argenberg · CC BY 4.0' + WC, note='cairo360 · Apollo Magazine', shots=[('ge', FIT + 'ca12.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('1992년 지진으로 집을 잃은 사람들도 친척 무덤으로 옮겨 왔어요. 조용하고, 싸고, 물과 전기도 들어오는 곳이었거든요.', '천구백구십이년 지진으로 집을 잃은 사람들도 친척 무덤으로 옮겨 왔어요. 조용하고, 싸고, 물과 전기도 들어오는 곳이었거든요.'),
    ('도시에 집이 모자랐던 거예요. 이게 두 번째 답이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='north', attrib='묘지 골목 · 사진 Bertramz · CC BY-SA 3.0' + WC, shots=[('ge', FIT + 'ca6.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그럼 지금 그곳은 어떤 동네일까요? 묘지 골목으로 들어가 보면 답이 있어요.', None)]),
  dict(chap=Q3, loc='north', attrib='죽은 자의 도시 · 사진 Michal Huniewicz · CC BY-SA 4.0' + WC, note='National Geographic · Middle East Eye', shots=[('ge', FIT + 'ca2.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('길이 약 6km의 묘지 사이에 가게와 학교가 있고, 몇 대째 사는 가족도 있어요.', '길이 약 육 킬로미터의 묘지 사이에 가게와 학교가 있고, 몇 대째 사는 가족도 있어요.')]),
  dict(chap=Q3, loc='north', attrib='National Geographic · Middle East Eye · Business Insider', shots=[POP], lines=[
    ('몇 명이 사는지는 아무도 정확히 몰라요. 수만 명에서 50만 명까지 추정이 엇갈리죠. 죽은 자의 도시가 산 사람의 동네가 된 거예요. 이게 세 번째 답이에요.', '몇 명이 사는지는 아무도 정확히 몰라요. 수만 명에서 오십만 명까지 추정이 엇갈리죠. 죽은 자의 도시가 산 사람의 동네가 된 거예요. 이게 세 번째 답이에요.')]),
  # 반전
  dict(chap=Q4, loc='road', here=2, mm=True, attrib=MBA, note='Africanews · Al Jazeera(2020)', shots=[('ge', MB + 'm6_road.jpg', 1.0, 1.3, 0.0, 0.0)], caption=dict(line=0, t1='2020년', t2='17.5km 고속도로'), lines=[
    ('그런데 반전이 있어요. 2020년, 이 묘지 사이로 17.5km 고속도로를 내기 시작했어요.', '그런데 반전이 있어요. 이천이십년, 이 묘지 사이로 십칠 점 오 킬로미터 고속도로를 내기 시작했어요.')]),
  dict(chap=Q4, loc='road', attrib=PEX, note='The National(2023) · Atlantic Council', shots=[('clip', '32537547', 2)], lines=[
    ('불도저가 오래된 무덤을 허물었고, 무덤에 살던 사람들도 집을 잃었어요. 산 사람의 동네가, 길에 밀려난 거죠.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='north', attrib='해 질 녘 묘지 · 사진 Michal Huniewicz · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'ca1.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('다시 북쪽 묘지예요.', None),
    ('카이로 사람들이 무덤에 사는 건, 무덤엔 방이 있었고, 도시엔 집이 모자랐기 때문이에요.', None)]),
  dict(chap=Q5, loc='north', attrib='부산 아미동 · ' + MBA, note='부산시(2022.1.5) · 문화일보', shots=[('ge', MB + 'm7_amidong.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('부산 아미동 비석마을도 1906년 만든 일본인 공동묘지 위에, 한국전쟁 피란민들이 판잣집을 지은 동네예요.', '부산 아미동 비석마을도 천구백육년 만든 일본인 공동묘지 위에, 한국전쟁 피란민들이 판잣집을 지은 동네예요.'),
    ('2022년엔 부산의 첫 등록문화재가 됐죠. 무덤 위의 삶을, 우리는 어떻게 기억해야 할까요?', '이천이십이년엔 부산의 첫 등록문화재가 됐죠. 무덤 위의 삶을, 우리는 어떻게 기억해야 할까요?')]),
  dict(chap=Q5, loc='cairo', end=True, attrib=PEX, shots=[('clip', '41326763', 2)], lines=[
    ('다음 편은 로스앤젤레스. LA는 왜 끝없이 단독주택만 펼쳐질까요?', None)]),
]

S1 = [
  dict(tag='카이로', attrib='CC BY-SA 3.0 · Rgoogin', loc='north', shots=[('ge', FITS + 'ca7.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('카이로엔 무덤에 사는 사람들이 있어요.', None, '무덤')]),
  dict(tag='북쪽 묘지', attrib='CC BY-SA 4.0 · Casual Builder', loc='north', shots=[('ge', FITS + 'ca3.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('가족 묘가 작은 집 모양이거든요.', None, '집 모양')]),
  dict(tag='가족 묘', loc='north', shots=[TOMB], lines=[
      ('담장 안에 방과 마당이 있죠.', None, '방')]),
  dict(tag='무덤지기', attrib='CC BY 2.0 · Fouad GM', loc='north', shots=[('ge', FITS + 'ca15.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='무덤지기가', t2='대대로 살았다'), lines=[
      ('무덤지기가 대대로 그 곁에 살았어요.', None, '무덤지기')]),
  dict(tag='카이로', loc='citadel', end=True, shots=[('clip', '41326867', 2)], lines=[('다른 사람들은 왜 왔을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='카이로', attrib='CC BY 4.0 · Vyacheslav Argenberg', loc='citadel', shots=[('ge', FITS + 'ca12.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('카이로엔 집이 모자라요.', None, '집')]),
  dict(tag='1952년', loc='citadel', shots=[('clip', '37949898', 2)], lines=[
      ('1952년 혁명 뒤 사람들이 몰려왔죠.', '천구백오십이년 혁명 뒤 사람들이 몰려왔죠.', '1952년')]),
  dict(tag='카이로', loc='citadel', shots=[POP], lines=[
      ('지금 광역 인구는 약 2,200만 명이에요.', '지금 광역 인구는 약 이천이백만 명이에요.', '2,200만')]),
  dict(tag='시타델', attrib='CC BY-SA 4.0 · H. Hakan Atik', loc='citadel', shots=[('ge', FITS + 'ca5.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='집이 모자라', t2='무덤까지'), lines=[
      ('그래서 무덤까지 온 거예요.', None, '무덤까지')]),
  dict(tag='카이로', loc='north', end=True, shots=[('clip', '41629299', 2)], lines=[('지금은 어떤 동네일까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='죽은 자의 도시', attrib='CC BY-SA 3.0 · Bertramz', loc='north', shots=[('ge', FITS + 'ca6.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('이곳 이름은 죽은 자의 도시예요.', None, '죽은 자')]),
  dict(tag='죽은 자의 도시', attrib='CC BY-SA 4.0 · Michal Huniewicz', loc='north', shots=[('ge', FITS + 'ca2.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('그런데 가게와 학교가 있죠.', None, '가게')]),
  dict(tag='카이로', loc='north', shots=[POP], lines=[
      ('주민은 수만에서 50만 명까지 추정돼요.', '주민은 수만에서 오십만 명까지 추정돼요.', '50만')]),
  dict(tag='남쪽 묘지', attrib='CC BY-SA 4.0 · Casual Builder', loc='north', shots=[('ge', FITS + 'ca4.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='죽은 자의 도시가', t2='산 동네로'), lines=[
      ('죽은 자의 도시가 산 동네가 됐어요.', None, '산 동네')]),
  dict(tag='카이로', loc='road', end=True, shots=[('clip', '32537547', 2)], lines=[('그런데 고속도로가 들어왔대요. 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['카이로', '이집트', '죽은자의도시', '무덤', '주거난', '세계 도시 이야기', '도시의 비밀', '비석마을', '도시이야기', '브동산']

SOURCES = [
    ('allAfrica(The Conversation, 2026.4) — 모카탐 언덕 아래 약 4마일(약 6km) 중세 묘지, 여러 세대 가족이 묘를 생활공간으로', 'https://allafrica.com/stories/202604200088.html'),
    ('UNESCO 「Historic Cairo」(1979) / Apollo Magazine(2020) — 13~15세기 맘루크 묘역, 무덤지기·관리인 거주, 싼 집세·물·전기', 'https://apollo-magazine.com/?p=950644'),
    ('Al Jazeera(2023) — 가족 묘의 방·담장 마당을 생활공간으로 고쳐 씀 / Business Insider — 1952년 혁명 뒤 급격한 이주', 'https://www.aljazeera.com/features/longform/2023/6/7/battling-bulldozers-cairos-historic-necropolises-under-threat'),
    ('EBSCO — 카이로 인구 약 2,218만 명(2023) / cairo360 — 1992년 지진 뒤 친척 묘로 옮겨 온 주민', 'https://www.cairo360.com/?p=1589497'),
    ('National Geographic — 수만 명 / Middle East Eye — 최대 50만 명 추정(주민 수 추정 엇갈림)', 'https://www.nationalgeographic.com/travel/egypt/cairo-city-of-the-dead/'),
    ('Africanews(2020.8) — 17.5km 고속도로 공사로 묘·주거 철거 / The National(2023) — 도로망 공사로 무덤 철거', 'https://www.africanews.com/2020/08/09/residents-and-preservationists-protest-cairo-city-of-the-dead-cemetery-demolition/'),
    ('문화일보·부산시(2022.1.5) — 아미동 비석마을 피란민 주거지, 1906년 조성 일본인 공동묘지, 부산 첫 등록문화재', 'https://www.munhwa.com/article/11278476'),
]
