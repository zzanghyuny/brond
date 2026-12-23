# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.028 코펜하겐(덴마크) — 새 형식(2026.12.18 Paul).
질문: 코펜하겐은 왜 쓰레기 소각장 지붕에서 스키를 탈까?
  답 1(코펜힐): 도심 가까이 지은 소각장 — 시청에서 약 3km, 한 해 약 40만 톤
  답 2(지역난방): 냄새 대신 난방 — 약 15만 가구에 열, 코펜하겐 난방 수요의 98%가 지역난방
  답 3(지붕): 미움받는 시설을 공원으로 — 스키 슬로프 9,000㎡, 85m 인공 암벽, 490m 산책로
  반전: 소각로가 남아 쓰레기를 수입하기도 — 덴마크 쓰레기 수입의 약 40%가 영국산
  처음 자리로: 마포 신규 소각장(하루 1,000톤) 2026.2 항소심도 주민 승소
"""
PH = '/home/claude/media/photos_kh6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_kh6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 도식'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (12.50, 55.64, 12.66, 55.72)
STOPS = [('nyhavn', '뉘하운 항구'), ('copenhill', '코펜힐'), ('cityhall', '시청 광장')]
Q0 = '질문  왜 소각장 지붕에서 스키를'
Q1 = '질문 1  소각장은 어디에'
Q2 = '질문 2  왜 도심 가까이'
Q3 = '질문 3  누가 옆에 살고 싶을까'
Q4 = '반전  쓰레기가 모자라다'
Q5 = '다시 처음 자리'
HEAT = ('anim', 'bars', dict(title='코펜하겐 난방은 어디서', items=[('지역난방', 98, '98%', 'brass', 0), ('그 밖', 2, '2%', 'ink', 0)], src='출처  HOFOR(코펜하겐 에너지공사)'))
ROOF = ('anim', 'card', dict(title='코펜힐 지붕', items=[('9,000㎡', '스키 슬로프', 0), ('85m', '인공 암벽', 0)]))

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='소각장',
    story=['코펜하겐은 왜 쓰레기 소각장 지붕에서 스키를 탈까?',
           '→ 답 1: 소각장을 도심 가까이 지었다 — 시청에서 약 3km, 한 해 약 40만 톤 → 그런데 왜 하필 도심 가까이?',
           '→ 답 2: 쓰레기를 태운 열로 도시를 데운다 — 약 15만 가구, 코펜하겐 난방의 98%가 지역난방 → 그래도 누가 소각장 옆에 살고 싶을까?',
           '→ 답 3: 그래서 지붕을 공원으로 — 스키 슬로프 9,000㎡, 85m 인공 암벽, 산책로',
           '→ 반전: 소각로가 넉넉해 쓰레기를 수입하기도 — 덴마크 쓰레기 수입의 약 40%가 영국산',
           '답: 열이 필요해 도심에 지었고, 미움받지 않게 놀이터로 만들었기 때문 — 마포 소각장은 법정으로'],
    no=28, city='코펜하겐', country='덴마크', slug='copenhagen', key='kh', series_id='CITY-028-COPENHAGEN',
    title='코펜하겐은 왜 쓰레기 소각장 지붕에서 스키를 탈까', subtitle='코펜하겐을 걸으며 찾은 세 겹의 답',
    yt_title='코펜하겐은 왜 쓰레기 소각장 지붕에서 스키를 탈까 | 코펜하겐(덴마크) · 세계 도시 이야기',
    title_options=['코펜하겐은 왜 쓰레기 소각장 지붕에서 스키를 탈까 (추천)', '도심 3km 옆 쓰레기 소각장', '쓰레기로 데우는 도시', '소각장 지붕 위 스키장', '쓰레기를 수입하는 나라'],
    shorts={'S1': ('도심 옆', '쓰레기 소각장'), 'S2': ('쓰레기로', '데우는 도시'), 'S3': ('지붕 위', '스키장')},
    shorts_title={'S1': '도심 바로 옆 쓰레기 소각장 | 코펜하겐(덴마크) · 세계 도시 이야기',
                  'S2': '쓰레기로 데우는 도시 | 코펜하겐(덴마크) · 세계 도시 이야기',
                  'S3': '소각장 지붕 위 스키장 | 코펜하겐(덴마크) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_kh6/', geo='/home/claude/brond/scripts/dosi/ep28b-copenhagen/geo.json',
    work='/home/claude/work/ep28n/', center=(12.5900, 55.6780),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'copenhagen-ski-youtube', 'S1': 'copenhagen-ski-shorts-1', 'S2': 'copenhagen-ski-shorts-2', 'S3': 'copenhagen-ski-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/copenhagen-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License) — 스키·수거차 장면 일부는 코펜하겐이 아닌 비슷한 장면', '위성 사진 © Mapbox © Maxar',
                   'Kritzolina, 「Power plant with ski slope Amager Bakke」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'kallerna, 「Copenhill」「Amager Bakke Copenhagen」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Cabstarcz, 「COPENHILL」 · CC BY-SA 4.0 · Wikimedia Commons',
                   '「Amagerværket fra Vor Frelsers Kirke 2006」 · 퍼블릭 도메인 · Wikimedia Commons',
                   'Kristoffer Trolle, 「Aerial view of Copenhagen Harbour at dusk」 · CC BY 4.0 · Wikimedia Commons',
                   'Manfred Werner (Tsui), 「Flådens Leje København … Amager Bakke」 · CC BY-SA 4.0 · Wikimedia Commons'],
    yt_intro='덴마크 코펜하겐엔 쓰레기 소각장이 도심 가까이 있고, 그 지붕에선 사람들이 스키를 타요. 왜 그럴까요? 뉘하운 항구에서 코펜힐, 시청 광장까지 걸으며 답을 세 겹으로 찾아봤어요 — 도심 옆 소각장, 쓰레기로 데우는 도시, 그리고 놀이터가 된 지붕.',
    shorts_desc={'S1': '코펜하겐의 쓰레기 소각장 코펜힐은 시청에서 약 3km, 도심 바로 옆에 있어요. 한 해 약 40만 톤의 쓰레기를 태우죠.\n출처: Power Technology, Amager Ressourcecenter',
                 'S2': '코펜힐은 쓰레기를 태운 열로 약 15만 가구를 데워요. 코펜하겐 난방 수요의 98%가 이런 지역난방이에요.\n출처: HOFOR, Power Technology',
                 'S3': '소각장 옆에 살고 싶은 사람은 없죠. 그래서 지붕을 공원으로 만들었어요. 스키 슬로프 9,000㎡, 85m 인공 암벽까지 있어요.\n출처: BIG(Bjarke Ingels Group)'},
    thumbs=dict(LONG=dict(img=CM + 'kh6.jpg', cx=0.5, lines=['소각장 지붕에서', '왜 스키를', '탈까'], sub='스키 슬로프 ', accent='9,000㎡', credit='사진 kallerna · CC BY-SA 4.0'),
                LONG_B=dict(img=CM + 'kh1.jpg', cx=0.5, lines=['쓰레기로', '데우는 도시'], sub='지역난방 ', accent='98%', credit='사진 Kritzolina · CC BY-SA 4.0'),
                LONG_C=dict(img=CM + 'kh4.jpg', cx=0.5, lines=['소각장 벽에', '암벽 등반'], sub='높이 ', accent='85m', credit='사진 kallerna · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=FITS + 'kh15.jpg', credit='사진 Manfred Werner · CC BY-SA 4.0', cx=0.5, cy=0.5, big='3km', small='시청에서 소각장까지'),
                S2=dict(kind='photo', img=FITS + 'kh1.jpg', credit='사진 Kritzolina · CC BY-SA 4.0', cx=0.5, cy=0.5, big='98%', small='지역난방 비율'),
                S3=dict(kind='photo', img=FITS + 'kh6.jpg', credit='사진 kallerna · CC BY-SA 4.0', cx=0.5, cy=0.5, big='9,000㎡', small='지붕 스키 슬로프')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='nyhavn', label='뉘하운 항구', at=0, d=0.2, color='ink', r=7, off=(-1, -0.4), anchor='rm', lcolor='ink', size=24),
             dict(p='cityhall', label='시청 광장', at=0, d=0.7, color='ink', r=7, off=(-1, 0.4), anchor='rm', lcolor='ink', size=24),
             dict(p='copenhill', label='코펜힐(소각장)', at=0, d=1.1, color='brass', r=9, off=(1, -0.3), lcolor='brass', size=26)],
    side=dict(title=('코펜힐', 0), big=('약 3km', 0), sub=('시청에서 소각장까지', 0))))

LONG = [
  dict(chap=Q0, loc='nyhavn', title=True, attrib=PEX, shots=[('clip', '31121635', 2), ('clip', '36180074', 1)], lines=[
    ('덴마크 코펜하겐. 알록달록한 항구 집들과 자전거의 도시예요.', None),
    ('그런데 이 도시엔 이상한 스키장이 있어요. 쓰레기 소각장 지붕이죠.', None)]),
  dict(chap=Q0, loc='copenhill', attrib='코펜힐 · 사진 kallerna · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'kh6.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('굴뚝에서 김이 나오는 건물 위로, 사람들이 스키를 타고 내려와요.', None)]),
  dict(chap=Q0, loc='copenhagen', attrib=OSM, note='브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음', shots=[ARRIVE], lines=[
    ('코펜하겐은 왜 쓰레기 소각장 지붕에서 스키를 탈까요?', None),
    ('뉘하운 항구에서 시작해, 코펜힐을 지나 시청 광장까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='nyhavn', here=0, mm=True, attrib='코펜하겐 항구 · 사진 Manfred Werner(Tsui) · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'kh15.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 뉘하운 항구예요. 물 건너편으로 굴뚝 하나가 보이죠.', None)]),
  dict(chap=Q1, loc='copenhill', attrib=MBA, note='Power Technology · Amager Ressourcecenter', shots=[('ge', MB + 'm2_copenhill.jpg', 1.0, 1.3, 0.0, 0.0)], caption=dict(line=0, t1='약 3km', t2='시청에서 소각장까지'), lines=[
    ('저게 쓰레기 소각장 코펜힐이에요. 시청에서 약 3km, 도심 바로 옆이죠.', '저게 쓰레기 소각장 코펜힐이에요. 시청에서 약 삼 킬로미터, 도심 바로 옆이죠.'),
    ('주변 다섯 개 시의 쓰레기를, 한 해 약 40만 톤 태워요.', '주변 다섯 개 시의 쓰레기를, 한 해 약 사십만 톤 태워요.')]),
  dict(chap=Q1, loc='copenhill', attrib='옛 소각장 아마게르(2006) · 퍼블릭 도메인' + WC, shots=[('ge', FIT + 'kh12.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('이 자리엔 원래 50년 가까이 쓴 옛 소각장이 있었어요. 2019년 바로 옆에 새로 지은 거죠. 소각장은 도심 가까이, 이게 첫 번째 답이에요.', '이 자리엔 원래 오십 년 가까이 쓴 옛 소각장이 있었어요. 이천십구년 바로 옆에 새로 지은 거죠. 소각장은 도심 가까이, 이게 첫 번째 답이에요.')]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='copenhill', here=1, mm=True, attrib='코펜힐 · 사진 Kritzolina · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'kh1.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그런데 왜 하필 도심 가까이 지었을까요? 코펜힐 앞에 서 보면 답이 보여요.', None)]),
  dict(chap=Q2, loc='copenhill', attrib='코펜힐 굴뚝 · 사진 kallerna · CC BY-SA 4.0' + WC, note='Power Technology', shots=[('ge', FIT + 'kh5.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=0, t1='약 15만 가구', t2='쓰레기 열로 데우는 집'), lines=[
    ('여긴 쓰레기를 태운 열로 물을 데워, 관을 따라 약 15만 가구에 보내요. 전기도 만들죠.', '여긴 쓰레기를 태운 열로 물을 데워, 관을 따라 약 십오만 가구에 보내요. 전기도 만들죠.')]),
  dict(chap=Q2, loc='copenhill', attrib='HOFOR', shots=[HEAT], lines=[
    ('코펜하겐 난방 수요의 98%가 이런 지역난방이에요. 뜨거운 물은 멀리 보낼수록 식으니, 열을 쓸 집 가까이 지은 거예요. 이게 두 번째 답이에요.', '코펜하겐 난방 수요의 구십팔 퍼센트가 이런 지역난방이에요. 뜨거운 물은 멀리 보낼수록 식으니, 열을 쓸 집 가까이 지은 거예요. 이게 두 번째 답이에요.')]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='copenhill', attrib='코펜힐 지붕 · 사진 Cabstarcz · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'kh9.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그래도 소각장 옆에 살고 싶은 사람은 없겠죠? 지붕 위로 올라가 보면 답이 있어요.', None)]),
  dict(chap=Q3, loc='copenhill', attrib=SELF, note='BIG(Bjarke Ingels Group) · Architect Magazine', shots=[ROOF], lines=[
    ('설계를 맡은 건축가들은 지붕을 공원으로 만들었어요. 9,000㎡의 스키 슬로프, 85m 높이의 인공 암벽까지요.', '설계를 맡은 건축가들은 지붕을 공원으로 만들었어요. 구천 제곱미터의 스키 슬로프, 팔십오 미터 높이의 인공 암벽까지요.')]),
  dict(chap=Q3, loc='copenhill', attrib='코펜힐 암벽 · 사진 kallerna · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'kh4.jpg', 1.0, 1.12, 0.0, -0.1)], lines=[
    ('미움받던 시설이 동네 놀이터가 된 거예요. 이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='copenhill', attrib=PEX + ' · 비슷한 장면', shots=[('clip', '34421895', 2)], lines=[
    ('그런데 반전이 있어요. 덴마크는 쓰레기가 모자랄 때가 있어요.', None)]),
  dict(chap=Q4, loc='copenhill', attrib='코펜힐 · 사진 Kritzolina · CC BY-SA 4.0' + WC, note='letsrecycle.com · Amager Ressourcecenter', shots=[('ge', FIT + 'kh16.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=0, t1='약 40%', t2='덴마크 쓰레기 수입 중 영국산'), lines=[
    ('분리수거가 늘자 소각로가 남아, 다른 나라 쓰레기를 사 오기도 해요. 덴마크가 들여오는 쓰레기의 약 40%가 영국산이었죠.', '분리수거가 늘자 소각로가 남아, 다른 나라 쓰레기를 사 오기도 해요. 덴마크가 들여오는 쓰레기의 약 사십 퍼센트가 영국산이었죠.')]),
  # 처음 자리로
  dict(chap=Q5, loc='cityhall', here=2, mm=True, attrib='코펜하겐 항구 · 사진 Kristoffer Trolle · CC BY 4.0' + WC, shots=[('ge', FIT + 'kh14.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('다시 도심이에요.', None),
    ('코펜하겐이 소각장 지붕에서 스키를 타는 건, 열이 필요해 도심 가까이 지었고, 미움받지 않게 놀이터로 만들었기 때문이에요.', None)]),
  dict(chap=Q5, loc='mapo', attrib=MBA + ' · 서울 마포자원회수시설', note='서울고법(2026.2.12) · 뉴시스', shots=[('ge', MB + 'm7_mapo.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('서울은 마포에 하루 1,000톤짜리 소각장을 더 지으려다, 2026년 2월 항소심에서도 주민들에게 졌어요.', '서울은 마포에 하루 천 톤짜리 소각장을 더 지으려다, 이천이십육년 이월 항소심에서도 주민들에게 졌어요.'),
    ('우리 동네 소각장 지붕에 스키장이 생긴다면, 받아들일 수 있을까요?', None)]),
  dict(chap=Q5, loc='nyhavn', end=True, attrib=PEX, shots=[('clip', '39312668', 2)], lines=[
    ('다음 편은 이스탄불. 이스탄불은 왜 도시 절반을 다시 짓고 있을까요?', None)]),
]

S1 = [
  dict(tag='코펜하겐', loc='nyhavn', shots=[('clip', '31121635', 2)], lines=[
      ('코펜하겐엔 도심 옆에 소각장이 있어요.', None, '소각장')]),
  dict(tag='코펜힐', attrib='CC BY-SA 4.0 · Manfred Werner', loc='nyhavn', shots=[('ge', FITS + 'kh15.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('시청에서 약 3km 거리죠.', '시청에서 약 삼 킬로미터 거리죠.', '3km')]),
  dict(tag='코펜힐', loc='copenhill', shots=[('ge', MB + 'm3_copenhill_top.jpg', 1.0, 1.35, 0.0, 0.0)], lines=[
      ('한 해 약 40만 톤을 태워요.', '한 해 약 사십만 톤을 태워요.', '40만')]),
  dict(tag='코펜힐', attrib='CC BY-SA 4.0 · kallerna', loc='copenhill', shots=[('ge', FITS + 'kh5.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='소각장은', t2='도심 가까이'), lines=[
      ('일부러 가까이 지었어요.', None, '일부러')]),
  dict(tag='코펜하겐', loc='nyhavn', end=True, shots=[('clip', '36180074', 2)], lines=[('왜 가까이 지었을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='코펜힐', attrib='CC BY-SA 4.0 · Kritzolina', loc='copenhill', shots=[('ge', FITS + 'kh1.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('이 소각장은 도시를 데워요.', None, '데워')]),
  dict(tag='지역난방', loc='copenhill', shots=[('clip', '40259924', 2)], lines=[
      ('쓰레기 열로 약 15만 가구에 난방을 하죠.', '쓰레기 열로 약 십오만 가구에 난방을 하죠.', '15만')]),
  dict(tag='코펜하겐', loc='copenhill', shots=[HEAT], lines=[
      ('코펜하겐 난방의 98%가 지역난방이에요.', '코펜하겐 난방의 구십팔 퍼센트가 지역난방이에요.', '98%')]),
  dict(tag='코펜하겐', loc='nyhavn', shots=[('clip', '38206112', 2)], sticker=dict(line=0, delay=0.8, t1='열은', t2='멀리 못 간다'), lines=[
      ('뜨거운 물은 멀리 보내면 식거든요.', None, '식거든요')]),
  dict(tag='코펜힐', attrib='CC BY-SA 4.0 · Cabstarcz', loc='copenhill', end=True, shots=[('ge', FITS + 'kh9.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[('그래도 옆에 살고 싶을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='코펜힐', attrib='CC BY-SA 4.0 · kallerna', loc='copenhill', shots=[('ge', FITS + 'kh6.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('소각장 지붕은 스키장이에요.', None, '스키장')]),
  dict(tag='스키', loc='copenhill', shots=[('clip', '33065444', 2)], lines=[
      ('슬로프 넓이만 9,000㎡죠.', '슬로프 넓이만 구천 제곱미터죠.', '9,000')]),
  dict(tag='암벽', attrib='CC BY-SA 4.0 · kallerna', loc='copenhill', shots=[('ge', FITS + 'kh4.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('벽엔 85m 인공 암벽도 있어요.', '벽엔 팔십오 미터 인공 암벽도 있어요.', '85m')]),
  dict(tag='산책로', attrib='CC BY-SA 4.0 · Cabstarcz', loc='copenhill', shots=[('ge', FITS + 'kh10.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='미움받던 시설이', t2='놀이터로'), lines=[
      ('미움받던 시설이 놀이터가 됐죠.', None, '놀이터')]),
  dict(tag='코펜하겐', loc='nyhavn', end=True, shots=[('clip', '39312668', 2)], lines=[('그런데 쓰레기가 모자란대요. 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['코펜하겐', '덴마크', '코펜힐', '쓰레기소각장', '지역난방', '세계 도시 이야기', '도시의 비밀', '마포소각장', '도시이야기', '브동산']

SOURCES = [
    ('Power Technology — Amager Bakke(코펜힐), 한 해 약 40만 톤 처리, 약 15만 가구 난방·전기, 5개 시 공동 소유', 'https://www.power-technology.com/projects/amager-bakke-waste-energy-plant/'),
    ('World-Architects·Architect Magazine(BIG) — 2019년 개장, 약 50년 된 옆 소각장을 대체, 스키 지형 9,000㎡, 85m 인공 암벽, 490m 산책로', 'https://www.architectmagazine.com/project-gallery/copenhill_o/'),
    ('HOFOR(코펜하겐 에너지공사) — 지역난방이 코펜하겐 난방 수요의 98%', 'https://hofor.dk/english/hofor-utilities/district-heating'),
    ('letsrecycle.com — 덴마크 소각 시설 과잉, 재활용 가능 폐기물 수입의 약 40%가 영국산', 'https://www.letsrecycle.com/news/latest-news/copenhagen-waste-wonderful/'),
    ('머니투데이방송·뉴시스(2026.2) — 마포 신규 광역자원회수시설(하루 1,000톤) 입지결정 취소소송 항소심도 주민 승소', 'https://news.mtn.co.kr/news-detail/2026021216132477732'),
]
