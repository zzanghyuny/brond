# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.026 로테르담(네덜란드) — 새 형식(2026.12.18 Paul).
질문: 로테르담엔 왜 이상한 건물이 이렇게 많을까?
  답 1(라우렌스 교회): 1940년 5월 14일 폭격 — 역사 도심이 사라짐(약 8만 명 집 잃음, 집 약 2만 5천 채)
  답 2(레인반): 옛 모습을 복원하지 않고 처음부터 새로 — 1946 기본계획, 1953 보행자 상가 거리
  답 3(블라크): 비어 있는 도심이 실험실이 됨 — 1984 큐브하우스(38채), 2014 마르크트할(228가구)
  반전: 가장 새 건물이 도시가 시작된 자리에(마르크트할 = 1270년 로테강 둑) / 이상한 건물은 사실 집
  처음 자리로: 한국 주택의 65.8%가 아파트(2025 인구주택총조사)
"""
PH = '/home/claude/media/photos_rd6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_rd6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 도식'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (4.44, 51.89, 4.52, 51.94)
STOPS = [('laurens', '라우렌스 교회'), ('lijnbaan', '레인반 거리'), ('blaak', '블라크')]
Q0 = '질문  왜 이상한 건물이 많을까'
Q1 = '질문 1  옛 도심은 어디로'
Q2 = '질문 2  왜 옛날처럼 안 지었나'
Q3 = '질문 3  빈 도심엔 무엇을'
Q4 = '반전  이상한 건물은 사실'
Q5 = '다시 처음 자리'
BLITZ = ('anim', 'card', dict(title='1940년 5월 14일 로테르담', items=[('약 13분', '폭격이 이어진 시간', 0), ('약 8만 명', '집을 잃은 사람', 0)]))
HOMES = ('anim', 'card', dict(title='이상한 건물 = 집', items=[('38채', '큐브하우스(1984)', 0), ('228가구', '마르크트할 아치(2014)', 0)]))

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='이상한 건물',
    story=['로테르담엔 왜 이상한 건물이 이렇게 많을까?',
           '→ 답 1: 1940년 5월 14일 폭격으로 역사 도심이 사라졌다 — 약 8만 명이 집을 잃음 → 그럼 왜 옛날처럼 다시 짓지 않았나?',
           '→ 답 2: 처음부터 새로 그렸다 — 1946년 기본계획, 1953년 보행자 상가 거리 레인반 → 빈 도심엔 무엇이 들어섰나?',
           '→ 답 3: 도시가 실험실이 됐다 — 1984년 큐브하우스, 2014년 마르크트할',
           '→ 반전: 이상한 건물은 사실 집이다 — 큐브하우스 38채, 마르크트할 228가구. 가장 새 건물이 도시가 시작된 자리에',
           '답: 도심이 한 번 사라졌고, 옛것을 복원하는 대신 새로 실험했기 때문 — 우리는 주택의 65.8%가 아파트'],
    no=26, city='로테르담', country='네덜란드', slug='rotterdam', key='rd', series_id='CITY-026-ROTTERDAM',
    title='로테르담엔 왜 이상한 건물이 이렇게 많을까', subtitle='로테르담을 걸으며 찾은 세 겹의 답',
    yt_title='로테르담엔 왜 이상한 건물이 이렇게 많을까 | 로테르담(네덜란드) · 세계 도시 이야기',
    title_options=['로테르담엔 왜 이상한 건물이 이렇게 많을까 (추천)', '13분 만에 사라진 도심', '옛날처럼 다시 짓지 않은 도시', '기울어진 정육면체 집 38채', '이상한 건물은 사실 집이다'],
    shorts={'S1': ('13분 만에', '사라진 도심'), 'S2': ('옛날처럼', '안 지었다'), 'S3': ('이상한 건물은', '사실 집')},
    shorts_title={'S1': '13분 만에 사라진 도심 | 로테르담(네덜란드) · 세계 도시 이야기',
                  'S2': '옛날처럼 다시 짓지 않은 도시 | 로테르담(네덜란드) · 세계 도시 이야기',
                  'S3': '이상한 건물은 사실 집이다 | 로테르담(네덜란드) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_rd6/', geo='/home/claude/brond/scripts/dosi/ep26b-rotterdam/geo.json',
    work='/home/claude/work/ep26n/', center=(4.4800, 51.9200),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'rotterdam-odd-youtube', 'S1': 'rotterdam-odd-shorts-1', 'S2': 'rotterdam-odd-shorts-2', 'S3': 'rotterdam-odd-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(기록사진·CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/rotterdam-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   '「Rotterdam, Laurenskerk, na bombardement van mei 1940」 · 퍼블릭 도메인 · Wikimedia Commons',
                   'E.H. Flörke, 「De verwoeste omgeving van de Delftsevaart … 1940」 · CC0 · Wikimedia Commons(로테르담 시립기록보관소)',
                   'Willem Nijholt, 「Zicht op de verwoeste omgeving van het Hofplein … 1940-1941」 · CC BY 4.0 · Wikimedia Commons',
                   'KLM Aerocarto, 「Luchtopname van de wederopbouw … 1950」 · CC0 · Wikimedia Commons',
                   'Herbert Behrens / Anefo, 「Verlichte Lijnbaan」 · CC0 · Wikimedia Commons(네덜란드 국립기록원)',
                   'Andy Li, 「Lijnbaan, Rotterdam 2024-12-02」「Markthal Rotterdam 2024-12-02」 · CC0 · Wikimedia Commons',
                   'Jan Geerling, 「1503 Kubuswoningen, Rotterdam」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Fred Romero, 「Rotterdam - Markthal (7)」 · CC BY 2.0 · Wikimedia Commons',
                   'Michielverbeek, 「Rotterdam, de Sint Laurenskerk」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Ox1997cow, 「Wide view of Nowon-gu Apartment buildings」 · CC BY-SA 3.0 · Wikimedia Commons'],
    yt_intro='네덜란드 로테르담엔 기울어진 정육면체 집, 아치 모양 시장, 백조 다리처럼 이상한 건물이 가득해요. 왜 그럴까요? 라우렌스 교회에서 레인반 거리, 블라크의 큐브하우스까지 걸으며 답을 세 겹으로 찾아봤어요 — 13분 만에 사라진 도심, 처음부터 새로 그린 도시, 그리고 실험실이 된 빈 땅.',
    shorts_desc={'S1': '1940년 5월 14일, 로테르담 역사 도심은 약 13분 동안의 폭격으로 사라졌어요. 약 8만 명이 집을 잃었죠. 살아남은 건 라우렌스 교회 정도였어요.\n출처: 네덜란드 해양박물관, 로테르담 시립기록보관소',
                 'S2': '로테르담은 무너진 도심을 옛 모습대로 복원하지 않았어요. 1946년 기본계획으로 길부터 새로 그렸고, 1953년엔 보행자 전용 상가 거리 레인반을 열었죠.\n출처: TU Delft, 네덜란드 국가문화유산청',
                 'S3': '로테르담의 이상한 건물은 사실 대부분 집이에요. 큐브하우스는 정육면체 집 38채, 마르크트할 아치엔 228가구가 살아요.\n출처: Wikipedia(Cube house), MVRDV'},
    thumbs=dict(LONG=dict(img=CM + 'rd10.jpg', cx=0.5, lines=['로테르담엔 왜', '이상한 건물이', '많을까'], sub='기울어진 집 ', accent='38채', credit='사진 Jan Geerling · CC BY-SA 4.0'),
                LONG_B=dict(img=CM + 'rd1.jpg', cx=0.5, lines=['13분 만에', '사라진', '도심'], sub='1940년 5월 ', accent='14일', credit='사진 작가 미상 · 퍼블릭 도메인'),
                LONG_C=dict(img=CM + 'rd13.jpg', cx=0.5, lines=['이상한 건물은', '사실 집'], sub='아치 안에 ', accent='228가구', credit='사진 Andy Li · CC0'),
                S1=dict(kind='photo', img=FITS + 'rd1.jpg', credit='사진 작가 미상 · 퍼블릭 도메인', cx=0.5, cy=0.5, big='13분', small='1940년 5월 14일 폭격'),
                S2=dict(kind='photo', img=FITS + 'rd7.jpg', credit='사진 Herbert Behrens/Anefo · CC0', cx=0.5, cy=0.5, big='1953년', small='처음부터 새로 그린 거리'),
                S3=dict(kind='photo', img=FITS + 'rd11.jpg', credit='사진 Choinowski · CC BY-SA 4.0', cx=0.5, cy=0.5, big='38채', small='정육면체 집')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='laurens', label='라우렌스 교회', at=0, d=0.2, color='ink', r=7, off=(-1, -0.4), anchor='rm', lcolor='ink', size=24),
             dict(p='lijnbaan', label='레인반 거리', at=0, d=0.7, color='ink', r=7, off=(-1, 0.4), anchor='rm', lcolor='ink', size=24),
             dict(p='blaak', label='블라크(큐브하우스)', at=0, d=1.1, color='brass', r=9, off=(1, -0.3), lcolor='brass', size=26),
             dict(p='erasmus', label='에라스뮈스 다리', at=0, d=1.5, color='ink', r=7, off=(1, 0.4), lcolor='ink', size=24)],
    side=dict(title=('로테르담', 0), big=('1940년', 0), sub=('도심이 사라진 해', 0))))

LONG = [
  dict(chap=Q0, loc='rotterdam', title=True, attrib=PEX, shots=[('clip', '32326466', 2), ('clip', '40284349', 1)], lines=[
    ('네덜란드 로테르담. 강을 따라 고층 빌딩과 하얀 다리가 서 있는 항구 도시예요.', None),
    ('그런데 이 도시엔 이상한 건물이 많아요. 기울어진 정육면체 집, 아치 모양의 시장까지요.', None)]),
  dict(chap=Q0, loc='blaak', attrib='큐브하우스 · 사진 Jan Geerling · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'rd10.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('같은 나라 암스테르담의 옛 운하 집들과는 전혀 다르죠.', None)]),
  dict(chap=Q0, loc='rotterdam', attrib=OSM, note='브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음', shots=[ARRIVE], lines=[
    ('로테르담엔 왜 이상한 건물이 이렇게 많을까요?', None),
    ('라우렌스 교회에서 시작해, 레인반 거리를 지나 블라크까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='laurens', here=0, mm=True, attrib='라우렌스 교회 · 사진 Michielverbeek · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'rd16.jpg', 1.0, 1.15, 0.0, -0.1)], lines=[
    ('먼저 도착한 곳은 라우렌스 교회예요. 로테르담 도심에 남은, 거의 유일한 중세 건물이죠.', None)]),
  dict(chap=Q1, loc='laurens', attrib='1940년 5월 · 작가 미상 · 퍼블릭 도메인' + WC, note='로테르담 시립기록보관소', shots=[('ge', FIT + 'rd1.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='1940.5.14', t2='약 13분의 폭격'), lines=[
    ('왜 거의 유일할까요? 1940년 5월 14일, 독일군 폭격기가 약 13분 동안 도심에 폭탄을 쏟아부었어요.', '왜 거의 유일할까요? 천구백사십년 오월 십사일, 독일군 폭격기가 약 십삼 분 동안 도심에 폭탄을 쏟아부었어요.')]),
  dict(chap=Q1, loc='laurens', attrib='네덜란드 해양박물관 · TU Delft', shots=[BLITZ], lines=[
    ('불길이 번지며 역사 도심이 통째로 사라졌고, 약 8만 명이 집을 잃었어요.', '불길이 번지며 역사 도심이 통째로 사라졌고, 약 팔만 명이 집을 잃었어요.')]),
  dict(chap=Q1, loc='laurens', attrib='1940년 · 사진 E.H. Flörke · CC0' + WC, shots=[('ge', FIT + 'rd3.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('옛 도심이 한 번에 비어 버린 거예요. 이게 첫 번째 답이에요.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='lijnbaan', here=1, mm=True, attrib='1940~41년 · 사진 Willem Nijholt · CC BY 4.0' + WC, shots=[('ge', FIT + 'rd4.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('그런데 왜 옛날처럼 다시 짓지 않았을까요? 레인반 거리로 가 보면 답이 보여요.', None)]),
  dict(chap=Q2, loc='lijnbaan', attrib='1950년 재건 중인 도심 · KLM Aerocarto · CC0' + WC, note='TU Delft · 로테르담 시립기록보관소', shots=[('ge', FIT + 'rd6.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='1946년', t2='도심 기본계획'), lines=[
    ('로테르담은 옛 모습을 복원하는 대신, 1946년 기본계획으로 길과 블록부터 새로 그렸어요.', '로테르담은 옛 모습을 복원하는 대신, 천구백사십육년 기본계획으로 길과 블록부터 새로 그렸어요.')]),
  dict(chap=Q2, loc='lijnbaan', attrib='레인반 · Herbert Behrens/Anefo · CC0' + WC, note='네덜란드 국가문화유산청', shots=[('ge', FIT + 'rd7.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('1953년에 문을 연 레인반은 차 없이 걷는 상가 거리였어요. 유럽에서 손꼽히게 이른 보행자 거리죠.', '천구백오십삼년에 문을 연 레인반은 차 없이 걷는 상가 거리였어요. 유럽에서 손꼽히게 이른 보행자 거리죠.')]),
  dict(chap=Q2, loc='lijnbaan', attrib='레인반(2024) · 사진 Andy Li · CC0' + WC, shots=[('ge', FIT + 'rd9.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('옛것을 되살리기보다 새것을 고른 거예요. 이게 두 번째 답이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='blaak', here=2, mm=True, attrib=PEX, shots=[('clip', '30538834', 2)], lines=[
    ('그럼 비어 있던 도심엔 무엇이 들어섰을까요? 옛 항구 블라크로 가 보면 답이 있어요.', None)]),
  dict(chap=Q3, loc='blaak', attrib='큐브하우스 · 사진 Choinowski · CC BY-SA 4.0' + WC, note='Wikipedia(Cube house) · ArchDaily', shots=[('ge', FIT + 'rd11.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='1984년', t2='큐브하우스'), lines=[
    ('1984년 건축가 피트 블롬이 기울어진 정육면체 집을 지었어요. 집 한 채가 나무 한 그루, 모이면 숲이라는 생각이었죠.', '천구백팔십사년 건축가 피트 블롬이 기울어진 정육면체 집을 지었어요. 집 한 채가 나무 한 그루, 모이면 숲이라는 생각이었죠.')]),
  dict(chap=Q3, loc='blaak', attrib=PEX, shots=[('clip', '33073382', 2)], lines=[
    ('2014년엔 바로 옆에 아치 모양의 시장, 마르크트할이 섰어요.', '이천십사년엔 바로 옆에 아치 모양의 시장, 마르크트할이 섰어요.'),
    ('비어 있던 도심이 건축가들의 실험실이 된 거죠. 이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='blaak', attrib=SELF, note='Wikipedia(Cube house) · MVRDV', shots=[HOMES], lines=[
    ('그런데 반전이 있어요. 이 이상한 건물들은 구경거리가 아니라, 사실 집이에요.', None),
    ('큐브하우스엔 정육면체 집 38채, 마르크트할 아치엔 228가구가 살아요.', '큐브하우스엔 정육면체 집 서른여덟 채, 마르크트할 아치엔 이백이십팔 가구가 살아요.')]),
  dict(chap=Q4, loc='blaak', attrib='마르크트할 · 사진 Andy Li · CC0' + WC, note='Architectural Record(2014)', shots=[('ge', FIT + 'rd13.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그리고 마르크트할이 선 자리는, 1270년 로테강에 둑을 쌓으며 로테르담이 처음 시작된 곳이에요. 가장 새 건물이 가장 오래된 자리에 선 셈이죠.', '그리고 마르크트할이 선 자리는, 천이백칠십년 로테강에 둑을 쌓으며 로테르담이 처음 시작된 곳이에요. 가장 새 건물이 가장 오래된 자리에 선 셈이죠.')]),
  # 처음 자리로
  dict(chap=Q5, loc='rotterdam', attrib=PEX, shots=[('clip', '32326461', 2)], lines=[
    ('다시 강가예요.', None),
    ('로테르담에 이상한 건물이 많은 건, 도심이 한 번 사라졌고, 옛것을 복원하는 대신 새로 실험했기 때문이에요.', None)]),
  dict(chap=Q5, loc='rotterdam', attrib='서울 노원구 · 사진 Ox1997cow · CC BY-SA 3.0' + WC, note='국가데이터처 2025 인구주택총조사', shots=[('ge', FIT + 'ko2.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('우리나라는 반대예요. 2025년 인구주택총조사에서 주택의 65.8%가 아파트였죠.', '우리나라는 반대예요. 이천이십오년 인구주택총조사에서 주택의 육십오 점 팔 퍼센트가 아파트였죠.'),
    ('우리 동네에 이상한 집 한 채가 들어선다면, 반가울까요?', None)]),
  dict(chap=Q5, loc='rotterdam', end=True, attrib=PEX, shots=[('clip', '32326469', 2)], lines=[
    ('다음 편은 라파스. 라파스는 왜 부자가 아래, 가난한 사람이 위에 살까요?', None)]),
]

S1 = [
  dict(tag='로테르담', loc='rotterdam', shots=[('clip', '27495951', 2)], lines=[
      ('로테르담엔 이상한 건물이 많아요.', None, '이상한')]),
  dict(tag='1940년', attrib='퍼블릭 도메인', loc='laurens', shots=[('ge', FITS + 'rd1.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1940년, 약 13분의 폭격으로 도심이 사라졌거든요.', '천구백사십년, 약 십삼 분의 폭격으로 도심이 사라졌거든요.', '13분')]),
  dict(tag='1940년', loc='laurens', shots=[BLITZ], lines=[
      ('약 8만 명이 집을 잃었어요.', '약 팔만 명이 집을 잃었어요.', '8만')]),
  dict(tag='라우렌스 교회', attrib='CC BY-SA 4.0 · Michielverbeek', loc='laurens', shots=[('ge', FITS + 'rd16.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='살아남은', t2='거의 유일한 건물'), lines=[
      ('남은 건 이 교회 정도였죠.', None, '교회')]),
  dict(tag='로테르담', loc='rotterdam', end=True, shots=[('clip', '32326463', 2)], lines=[('그럼 왜 옛날처럼 안 지었을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='1950년', attrib='CC0 · KLM Aerocarto', loc='lijnbaan', shots=[('ge', FITS + 'rd6.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('로테르담은 옛 모습을 복원하지 않았어요.', None, '복원')]),
  dict(tag='1946년', attrib='CC BY 4.0 · Willem Nijholt', loc='lijnbaan', shots=[('ge', FITS + 'rd4.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1946년, 길부터 새로 그렸죠.', '천구백사십육년, 길부터 새로 그렸죠.', '새로')]),
  dict(tag='레인반', attrib='CC0 · Herbert Behrens/Anefo', loc='lijnbaan', shots=[('ge', FITS + 'rd7.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1953년엔 차 없는 상가 거리가 열렸어요.', '천구백오십삼년엔 차 없는 상가 거리가 열렸어요.', '차 없는')]),
  dict(tag='레인반', attrib='CC0 · Andy Li', loc='lijnbaan', shots=[('ge', FITS + 'rd9.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='옛것 대신', t2='새것을'), lines=[
      ('옛것 대신 새것을 고른 거죠.', None, '새것')]),
  dict(tag='로테르담', loc='blaak', end=True, shots=[('clip', '30538834', 2)], lines=[('빈 도심엔 무엇이 섰을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='큐브하우스', attrib='CC BY-SA 4.0 · Jan Geerling', loc='blaak', shots=[('ge', FITS + 'rd10.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('기울어진 정육면체, 사실 집이에요.', None, '집')]),
  dict(tag='큐브하우스', loc='blaak', shots=[('clip', '39226311', 2)], lines=[
      ('1984년, 집 38채가 숲처럼 모였죠.', '천구백팔십사년, 집 서른여덟 채가 숲처럼 모였죠.', '38채')]),
  dict(tag='마르크트할', loc='blaak', shots=[('clip', '33073382', 2)], lines=[
      ('이 아치 시장에도 228가구가 살아요.', '이 아치 시장에도 이백이십팔 가구가 살아요.', '228')]),
  dict(tag='마르크트할', attrib='CC0 · Andy Li', loc='blaak', shots=[('ge', FITS + 'rd13.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='이상한 건물은', t2='사실 집'), lines=[
      ('이상한 건물은 사실 집이었어요.', None, '집')]),
  dict(tag='로테르담', loc='rotterdam', end=True, shots=[('clip', '32326459', 2)], lines=[('우리 동네라면 어떨까요? 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['로테르담', '네덜란드', '큐브하우스', '마르크트할', '건축', '세계 도시 이야기', '도시의 비밀', '도시재건', '도시이야기', '브동산']

SOURCES = [
    ('네덜란드 해양박물관 — 1940년 5월 14일, 약 13분의 폭격으로 역사 도심 상당 부분 파괴, 약 8만 명 집 잃음', 'https://maritiemmuseum.nl/en/stories/bombardement'),
    ('TU Delft 리포지터리 — 주택 약 2만 5천 채 파괴, 1946년 반 트라 기본계획(Basisplan), 라우렌스 교회 등 일부만 남음', 'https://repository.tudelft.nl/'),
    ('Wikipedia「German bombing of Rotterdam」 — 2022년 공식 명단 기준 사망자, 8만 5천 명 이재민(출처마다 8만~8만 5천)', 'https://en.wikipedia.org/wiki/Rotterdam_Blitz'),
    ('네덜란드 국가문화유산청(RCE) — 레인반, 1953년 개장한 보행자 전용 상가 거리', 'https://monumentenregister.cultureelerfgoed.nl/'),
    ('Wikipedia「Cube house」·ArchDaily — 피트 블롬, 1984년 완공, 정육면체 집 38채와 슈퍼큐브 2채', 'https://en.wikipedia.org/wiki/Cube_house'),
    ('MVRDV「Markthal」 — 2014년 개장, 아치 안 아파트 228가구 / Architectural Record — 1270년 로테강 둑 자리', 'https://mvrdv.com/projects/115/markthal'),
    ('국가데이터처 2025년 인구주택총조사(2026.7.28 발표) — 아파트 비중 65.8%', 'https://www.news1.kr/amp/economy/trend/6241227'),
]
