# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.029 이스탄불(튀르키예) — 새 형식(2026.12.18 Paul).
질문: 이스탄불은 왜 도시 절반을 다시 짓고 있을까?
  답 1(카드쾨이·마르마라해): 지진대 위의 도시 — 북아나톨리아 단층, 1999년 이즈미트 지진(규모 7.6) 1만 7천 명 넘게 숨짐
  답 2(옛 게제콘두 동네): '하룻밤 집'에 허가 없이 층을 올림 — 1950년대부터 이주민, 단층집이 4~5층으로
  답 3(피키르테페): 2012년 재난위험지역법 — 이스탄불에서 약 80만 가구 새로, 위험 가구 약 150만, 해마다 약 1만 동 철거
  반전: 다시 짓기의 비용 — 새 아파트는 더 높고 비싸져, 지진보다 개발이 먼저라는 비판
  처음 자리로: 우리 내진설계 의무 1988년 시작·2017년 2층 이상(신축만), 30년 넘은 주택 30.6%
"""
PH = '/home/claude/media/photos_is6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_is6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 도식'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (28.80, 40.92, 29.15, 41.10)
STOPS = [('kadikoy', '카드쾨이 부두'), ('dense', '옛 하룻밤 집 동네'), ('fikirtepe', '피키르테페')]
Q0 = '질문  왜 도시 절반을 다시 짓나'
Q1 = '질문 1  이 땅엔 무엇이 있나'
Q2 = '질문 2  왜 집이 약한가'
Q3 = '질문 3  그래서 어떻게 하나'
Q4 = '반전  다시 짓기의 비용'
Q5 = '다시 처음 자리'
RISK = ('anim', 'bars', dict(title='이스탄불 집 다시 짓기', items=[('2012년 이후 새로 지음', 80, '약 80만 가구', 'ink', 0), ('아직 위험한 집', 150, '약 150만 가구', 'brass', 0)], src='출처  튀르키예 환경도시부 장관(2023) · Hürriyet Daily News'))
GROW = lambda st: ('anim', 'grow', dict(steps=st, labels=dict(night='하룻밤에 지은 단층집', up='허가 없이 층을 올림', base='기초는 그대로', crack='지진이 오면')))

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='다시 짓',
    story=['이스탄불은 왜 도시 절반을 다시 짓고 있을까?',
           '→ 답 1: 지진대 위의 도시 — 남쪽 바다 밑 북아나톨리아 단층, 1999년 이즈미트 지진 1만 7천 명 넘게 숨짐 → 그런데 왜 이스탄불 집이 특히 위험한가?',
           '→ 답 2: 하룻밤에 지은 집 게제콘두에 허가 없이 층을 올렸다 — 단층집이 4~5층으로 → 그럼 어떻게 하나?',
           '→ 답 3: 통째로 허물고 다시 짓는다 — 2012년 재난위험지역법, 약 80만 가구 새로, 아직 약 150만 가구',
           '→ 반전: 다시 짓기의 비용 — 새 아파트는 더 높고 비싸져, 원래 살던 사람이 돌아오기 어렵다는 비판',
           '답: 지진대 위에, 약하게 지은 집이 너무 많기 때문 — 우리 내진설계는 1988년에야 시작'],
    no=29, city='이스탄불', country='튀르키예', slug='istanbul', key='is', series_id='CITY-029-ISTANBUL',
    title='이스탄불은 왜 도시 절반을 다시 짓고 있을까', subtitle='이스탄불을 걸으며 찾은 세 겹의 답',
    yt_title='이스탄불은 왜 도시 절반을 다시 짓고 있을까 | 이스탄불(튀르키예) · 세계 도시 이야기',
    title_options=['이스탄불은 왜 도시 절반을 다시 짓고 있을까 (추천)', '지진대 위의 1,500만 도시', '하룻밤에 지은 집, 게제콘두', '위험한 집 150만 가구', '다시 짓기의 비용'],
    shorts={'S1': ('도시 아래', '지진대'), 'S2': ('하룻밤에', '지은 집'), 'S3': ('위험한 집', '150만 가구')},
    shorts_title={'S1': '바다 밑 지진대 위의 도시 | 이스탄불(튀르키예) · 세계 도시 이야기',
                  'S2': '하룻밤에 지은 집, 게제콘두 | 이스탄불(튀르키예) · 세계 도시 이야기',
                  'S3': '위험한 집 150만 가구를 다시 짓는다 | 이스탄불(튀르키예) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_is6/', geo='/home/claude/brond/scripts/dosi/ep29b-istanbul/geo.json',
    work='/home/claude/work/ep29n/', center=(29.0000, 41.0100),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'istanbul-rebuild-youtube', 'S1': 'istanbul-rebuild-shorts-1', 'S2': 'istanbul-rebuild-shorts-2', 'S3': 'istanbul-rebuild-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(기록사진·CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/istanbul-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'NOAA National Geophysical Data Center, 「August 17, 1999 Izmit earthquake」 · 퍼블릭 도메인 · Wikimedia Commons',
                   'dysturb, 「Gecekondu street」「Gecekondu Istanbul」 · CC BY 2.0 · Wikimedia Commons',
                   'Maurice Flesier, 「A squatter\'s house in Istanbul」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Antoloji, 「Fikirtepe inşaat halinde 2023」「Fikirtepe inşaatları 2024」 · CC0 · Wikimedia Commons',
                   'Metuboy, 「Fikirtepe Residencial Area」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Nevit Dilmen, 「Istanbul Kentsel donusum」 · CC BY-SA 3.0 · Wikimedia Commons'],
    yt_intro='튀르키예 이스탄불 곳곳에서 낡은 집을 허물고 새로 짓는 공사가 한창이에요. 위험한 집이 약 150만 가구, 도시 절반을 다시 짓는 셈이죠. 왜 그럴까요? 카드쾨이 부두에서 옛 하룻밤 집 동네, 피키르테페 공사장까지 걸으며 답을 세 겹으로 찾아봤어요 — 바다 밑 지진대, 허가 없이 올린 층, 그리고 통째로 다시 짓기.',
    shorts_desc={'S1': '이스탄불 남쪽 바다 밑엔 북아나톨리아 단층이 지나요. 1999년 동쪽 약 90km 이즈미트에서 규모 7.6 지진이 나 1만 7천 명 넘게 숨졌어요.\n출처: bianet, Al Jazeera',
                 'S2': '1950년대부터 시골에서 온 사람들은 하룻밤에 집을 지었어요. 게제콘두죠. 단층집 위로 허가 없이 층을 올려 4~5층이 됐지만, 기초는 그대로였어요.\n출처: The World(PRI), Harvard International Review',
                 'S3': '튀르키예는 2012년 재난위험지역법을 만들었어요. 이스탄불에서 약 80만 가구를 새로 지었지만, 아직 약 150만 가구가 위험해요.\n출처: 튀르키예 환경도시부, Hürriyet Daily News'},
    thumbs=dict(LONG=dict(img=CM + 'is9.jpg', cx=0.5, lines=['이스탄불은 왜', '도시 절반을', '다시 지을까'], sub='위험한 집 ', accent='150만 가구', credit='사진 Antoloji · CC0'),
                LONG_B=dict(img=CM + 'is4.jpg', cx=0.5, lines=['하룻밤에', '지은 집'], sub='', accent='게제콘두', credit='사진 dysturb · CC BY 2.0'),
                LONG_C=dict(img=CM + 'is2.jpg', cx=0.5, lines=['바다 밑', '지진대'], sub='1999년 규모 ', accent='7.6', credit='사진 NOAA · 퍼블릭 도메인'),
                S1=dict(kind='photo', img=FITS + 'is2.jpg', credit='사진 NOAA · 퍼블릭 도메인', cx=0.5, cy=0.5, big='7.6', small='1999년 이즈미트 지진'),
                S2=dict(kind='photo', img=FITS + 'is4.jpg', credit='사진 dysturb · CC BY 2.0', cx=0.5, cy=0.5, big='하룻밤', small='게제콘두'),
                S3=dict(kind='photo', img=FITS + 'is9.jpg', credit='사진 Antoloji · CC0', cx=0.5, cy=0.5, big='150만', small='아직 위험한 집')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='kadikoy', label='카드쾨이 부두', at=0, d=0.2, color='ink', r=7, off=(-1, 0.4), anchor='rm', lcolor='ink', size=24),
             dict(p='dense', label='옛 하룻밤 집 동네', at=0, d=0.7, color='ink', r=7, off=(1, -0.4), lcolor='ink', size=24),
             dict(p='fikirtepe', label='피키르테페', at=0, d=1.1, color='brass', r=9, off=(1, 0.3), lcolor='brass', size=26)],
    side=dict(title=('이스탄불', 0), big=('150만', 0), sub=('아직 위험한 집(가구)', 0))))

LONG = [
  dict(chap=Q0, loc='istanbul', title=True, attrib=PEX, shots=[('clip', '33703980', 2), ('clip', '31670527', 1)], lines=[
    ('튀르키예 이스탄불. 바다를 사이에 두고 유럽과 아시아에 걸친 도시예요.', None),
    ('그런데 이 도시는 지금 공사 중이에요. 곳곳에서 낡은 집을 허물고, 다시 짓고 있죠.', None)]),
  dict(chap=Q0, loc='fikirtepe', attrib='피키르테페(2024) · 사진 Antoloji · CC0' + WC, shots=[('ge', FIT + 'is9.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('아직 위험한 집만 약 150만 가구. 한때는 이스탄불 집의 절반이 넘게 위험하다는 분석까지 나왔죠.', '아직 위험한 집만 약 백오십만 가구. 한때는 이스탄불 집의 절반이 넘게 위험하다는 분석까지 나왔죠.')]),
  dict(chap=Q0, loc='istanbul', attrib=OSM, note='브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음', shots=[ARRIVE], lines=[
    ('이스탄불은 왜 도시 절반을 다시 짓고 있을까요?', None),
    ('아시아 쪽 카드쾨이 부두에서 시작해, 옛 하룻밤 집 동네를 지나 피키르테페까지 가 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='kadikoy', here=0, mm=True, attrib=PEX, shots=[('clip', '41665807', 2)], lines=[
    ('먼저 도착한 곳은 카드쾨이 부두예요. 눈앞에 마르마라해가 펼쳐지죠.', None)]),
  dict(chap=Q1, loc='kadikoy', attrib=MBA, note='bianet · Al Jazeera', shots=[('ge', MB + 'm4_marmara.jpg', 1.0, 1.3, 0.0, 0.0)], caption=dict(line=0, t1='북아나톨리아 단층', t2='바다 밑을 지나는 지진대'), lines=[
    ('그런데 이 바다 밑으로, 커다란 지진대 북아나톨리아 단층이 지나가요.', None)]),
  dict(chap=Q1, loc='izmit', attrib='1999년 이즈미트 지진 · NOAA · 퍼블릭 도메인' + WC, shots=[('ge', FIT + 'is2.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='1999.8.17', t2='규모 7.6'), lines=[
    ('1999년 8월, 동쪽으로 약 90km 떨어진 이즈미트에서 규모 7.6 지진이 났어요. 1만 7천 명 넘게 숨졌죠.', '천구백구십구년 팔월, 동쪽으로 약 구십 킬로미터 떨어진 이즈미트에서 규모 칠 점 육 지진이 났어요. 만 칠천 명 넘게 숨졌죠.'),
    ('이스탄불은 다음 차례를 기다리는 지진대 위의 도시예요. 이게 첫 번째 답이에요.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='dense', here=1, mm=True, attrib=PEX, shots=[('clip', '34672854', 2)], lines=[
    ('그런데 왜 이스탄불 집이 특히 위험할까요? 오래된 주택가로 가 보면 답이 보여요.', None)]),
  dict(chap=Q2, loc='dense', attrib='게제콘두 · 사진 dysturb · CC BY 2.0' + WC, note='Harvard International Review', shots=[('ge', FIT + 'is4.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='게제콘두', t2='하룻밤에 지은 집'), lines=[
    ('1950년대부터 일자리를 찾아 온 사람들은 하룻밤 사이에 집을 지었어요. 이름도 하룻밤에 지은 집, 게제콘두예요.', '천구백오십년대부터 일자리를 찾아 온 사람들은 하룻밤 사이에 집을 지었어요. 이름도 하룻밤에 지은 집, 게제콘두예요.')]),
  dict(chap=Q2, loc='dense', attrib=SELF + ' · 실제 축척과 다름', note='The World(PRI, 2016)', shots=[GROW(dict(night=0, up=1))], lines=[
    ('식구가 늘면 단층집 위로 허가 없이 층을 올렸어요. 4층, 5층이 됐지만, 기초는 그대로였죠.', '식구가 늘면 단층집 위로 허가 없이 층을 올렸어요. 사 층, 오 층이 됐지만, 기초는 그대로였죠.'),
    ('약하게 지은 집이 너무 많은 거예요. 이게 두 번째 답이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='fikirtepe', here=2, mm=True, attrib='피키르테페(2023) · 사진 Antoloji · CC0' + WC, shots=[('ge', FIT + 'is8.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그럼 어떻게 할까요? 피키르테페에 가 보면 답이 있어요. 동네 전체가 공사장이죠.', None)]),
  dict(chap=Q3, loc='fikirtepe', attrib='철거 현장 · 사진 Nevit Dilmen · CC BY-SA 3.0' + WC, note='Avery Review · Oxford Business Group', shots=[('ge', FIT + 'is11.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=0, t1='2012년', t2='재난위험지역법'), lines=[
    ('튀르키예는 2012년 재난위험지역법을 만들어, 위험한 건물을 통째로 허물고 다시 짓기 시작했어요.', '튀르키예는 이천십이년 재난위험지역법을 만들어, 위험한 건물을 통째로 허물고 다시 짓기 시작했어요.')]),
  dict(chap=Q3, loc='fikirtepe', attrib='튀르키예 환경도시부(2023) · Hürriyet', shots=[RISK], lines=[
    ('이스탄불에서만 약 80만 가구를 새로 지었지만, 아직 약 150만 가구가 위험해요. 해마다 약 1만 동을 허물죠. 이게 세 번째 답이에요.', '이스탄불에서만 약 팔십만 가구를 새로 지었지만, 아직 약 백오십만 가구가 위험해요. 해마다 약 만 동을 허물죠. 이게 세 번째 답이에요.')]),
  # 반전
  dict(chap=Q4, loc='fikirtepe', attrib='피키르테페 · 사진 Metuboy · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'is10.jpg', 1.0, 1.12, 0.0, -0.1)], lines=[
    ('그런데 반전이 있어요. 다시 지은 자리엔, 예전보다 훨씬 높은 아파트가 서요.', None)]),
  dict(chap=Q4, loc='fikirtepe', attrib=PEX, note='bianet · Al Jazeera', shots=[('clip', '28750650', 2)], lines=[
    ('공사비를 대려면 더 높이, 더 비싸게 지어야 하거든요. 그래서 원래 살던 사람은 돌아오기 어렵고, 지진보다 개발이 먼저라는 비판도 나와요.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='kadikoy', attrib=PEX, shots=[('clip', '31093441', 2)], lines=[
    ('다시 카드쾨이 부두예요.', None),
    ('이스탄불이 도시 절반을 다시 짓는 건, 지진대 위에 약하게 지은 집이 너무 많기 때문이에요.', None)]),
  dict(chap=Q5, loc='kadikoy', attrib='서울 · ' + MBA, note='건축법 · 국가데이터처 2025 인구주택총조사', shots=[('ge', '/home/claude/media/mapbox_ko6/m2_seoul_han.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('우리나라는 1988년에야 내진설계를 처음 의무로 정했고, 2017년 2층 이상까지 넓혔어요. 새로 짓는 건물에만요.', '우리나라는 천구백팔십팔년에야 내진설계를 처음 의무로 정했고, 이천십칠년 이 층 이상까지 넓혔어요. 새로 짓는 건물에만요.'),
    ('30년 넘은 집이 30.6%인 우리 동네는, 지진에 얼마나 버틸까요?', '삼십 년 넘은 집이 삼십 점 육 퍼센트인 우리 동네는, 지진에 얼마나 버틸까요?')]),
  dict(chap=Q5, loc='istanbul', end=True, attrib=PEX, shots=[('clip', '31822001', 2)], lines=[
    ('다음 편은 카이로. 카이로 사람들은 왜 무덤에 살까요?', None)]),
]

S1 = [
  dict(tag='이스탄불', loc='istanbul', shots=[('clip', '33703980', 2)], lines=[
      ('이스탄불은 지금 다시 짓는 중이에요.', None, '다시')]),
  dict(tag='마르마라해', loc='kadikoy', shots=[('ge', MB + 'm4_marmara.jpg', 1.0, 1.35, 0.0, 0.0)], lines=[
      ('바다 밑으로 큰 지진대가 지나거든요.', None, '지진대')]),
  dict(tag='1999년', attrib='퍼블릭 도메인 · NOAA', loc='izmit', shots=[('ge', FITS + 'is2.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1999년 규모 7.6 지진이 났죠.', '천구백구십구년 규모 칠 점 육 지진이 났죠.', '7.6')]),
  dict(tag='1999년', attrib='퍼블릭 도메인 · NOAA', loc='izmit', shots=[('ge', FITS + 'is1.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='1만 7천 명', t2='넘게 숨져'), lines=[
      ('1만 7천 명 넘게 숨졌어요.', '만 칠천 명 넘게 숨졌어요.', '1만 7천')]),
  dict(tag='이스탄불', loc='istanbul', end=True, shots=[('clip', '31670527', 2)], lines=[('왜 이스탄불 집이 위험할까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='게제콘두', attrib='CC BY 2.0 · dysturb', loc='dense', shots=[('ge', FITS + 'is4.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('하룻밤에 지은 집, 게제콘두예요.', None, '하룻밤')]),
  dict(tag='게제콘두', attrib='CC BY-SA 4.0 · Maurice Flesier', loc='dense', shots=[('ge', FITS + 'is6.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1950년대부터 이렇게 지었어요.', '천구백오십년대부터 이렇게 지었어요.', '1950')]),
  dict(tag='게제콘두', loc='dense', shots=[GROW(dict(night=0, up=0))], lines=[
      ('그 위로 허가 없이 층을 올렸죠.', None, '허가 없이')]),
  dict(tag='이스탄불', loc='dense', shots=[GROW(dict(night=0, up=0, crack=0))], sticker=dict(line=0, delay=0.8, t1='기초는', t2='그대로'), lines=[
      ('기초는 그대로인 채로요.', None, '기초')]),
  dict(tag='이스탄불', loc='dense', end=True, shots=[('clip', '34672857', 2)], lines=[('그럼 어떻게 할까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='피키르테페', attrib='CC0 · Antoloji', loc='fikirtepe', shots=[('ge', FITS + 'is8.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('동네 전체가 공사장이에요.', None, '공사장')]),
  dict(tag='2012년', attrib='CC BY-SA 3.0 · Nevit Dilmen', loc='fikirtepe', shots=[('ge', FITS + 'is11.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('2012년부터 통째로 허물고 있죠.', '이천십이년부터 통째로 허물고 있죠.', '2012년')]),
  dict(tag='이스탄불', loc='fikirtepe', shots=[RISK], lines=[
      ('아직 약 150만 가구가 위험해요.', '아직 약 백오십만 가구가 위험해요.', '150만')]),
  dict(tag='이스탄불', loc='fikirtepe', shots=[('clip', '28750650', 2)], sticker=dict(line=0, delay=0.8, t1='해마다', t2='약 1만 동 철거'), lines=[
      ('해마다 약 1만 동을 허물어요.', '해마다 약 만 동을 허물어요.', '1만')]),
  dict(tag='피키르테페', attrib='CC BY-SA 4.0 · Metuboy', loc='fikirtepe', end=True, shots=[('ge', FITS + 'is10.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[('그런데 반전이 있어요. 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['이스탄불', '튀르키예', '지진', '게제콘두', '도시재생', '세계 도시 이야기', '도시의 비밀', '내진설계', '도시이야기', '브동산']

SOURCES = [
    ('bianet(2023) — 1999년 8월 17일 이스탄불 동쪽 약 90km 이즈미트 규모 7.6 지진, 1만 7천 명 넘게 숨짐', 'https://bianet.org/haber/february-6-earthquakes-reinvoke-fears-about-istanbul-s-potential-big-one-274211'),
    ('The World(PRI, 2016) — 1960~80년대 이주민, 단층집이 허술한 기초 위 4~5층으로 / Harvard International Review — 게제콘두(하룻밤에 지은 집)', 'https://theworld.org/stories/2016/07/31/turkey-preparing-big-one'),
    ('Oxford Business Group(2013) — 이스탄불 주택 약 400만 채 중 절반 넘게 위험하다는 분석', 'https://oxfordbusinessgroup.com/analysis/urban-transformation-taking-steps-prepare-earthquake'),
    ('Avery Review·Oxford Business Group — 2012년 5월 법률 제6306호 재난위험지역 변환법', 'https://averyreview.com/issues/72/risk-with-benefits'),
    ('Daily Sabah(2023) — 2012년 이후 이스탄불 약 80만 독립 세대 새로, 약 150만 세대 여전히 위험', 'https://dailysabah.com/turkiye/ministry-crafts-4-phase-plan-for-istanbuls-special-earthquake-law/news'),
    ('Hürriyet Daily News — 이스탄불 해마다 약 1만 동 철거, 위험 주택 약 150만 중 약 60만 붕괴 위험', 'https://www.hurriyetdailynews.com/amp/istanbul-tears-down-10-000-structures-a-year-for-urban-transformation-225658'),
    ('bianet·Al Jazeera — "임대(이익) 변환"이라는 비판, 지진이 재개발의 명분이 된다는 지적', 'https://www.aljazeera.com/news/2014/4/19/turkey-braces-for-next-major-earthquake'),
    ('뉴데일리(2024) — 건축법 내진설계 의무 1988년 시작, 2015년 3층·2017년 2층 이상, 신축에만 적용 / 2025 인구주택총조사 — 30년 이상 주택 30.6%', 'https://biz.newdaily.co.kr/site/data/html/2024/04/24/2024042400224.amp.html'),
]
