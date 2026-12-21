# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.025 뭄바이(인도) — 새 형식(2026.12.18 Paul).
질문: 세계에서 가장 비싼 집 옆에, 왜 거대한 판자촌이 있을까?
  답 1(기찻길·도심): 일자리는 도시에 — 2011년 뭄바이 1,244만 명 중 약 500만 명이 슬럼에
  답 2(다라비·마힘): 도시 끝 늪이 도시 한가운데로 — 1884년 공해 공장을 내쫓은 맹그로브 늪, 지금은 업무지구 바로 옆
  답 3(다라비 골목): 판자촌이 곧 공장 — 아래층 작업장 위층 집, 작은 공장 수천 곳, 연 매출 약 10억 달러(추산)
  반전: 2022년 아다니 그룹 재개발(5,069크로르) — 2000년 이전 주민만 새 집, 공장은?
  처음 자리로: 다라비 → 구룡마을 2029년 약 3,800세대
"""
PH = '/home/claude/media/photos_mu6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_mu6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 도식'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (72.79, 18.94, 72.90, 19.08)
STOPS = [('antilia', '남뭄바이'), ('mahim', '마힘 기찻길'), ('dharavi', '다라비')]
Q0 = '질문  가장 비싼 집 옆에 왜 판자촌이'
Q1 = '답 1  일자리는 도시에'
Q2 = '질문 2  왜 하필 그 땅에'
Q3 = '질문 3  판자촌은 어떻게 사나'
Q4 = '반전  다라비를 다시 짓는다'
Q5 = '다시 처음 자리'
WORK = ('anim', 'card', dict(title='다라비의 집 한 채', items=[('위층', '가족이 사는 방', 0), ('아래층', '작업장(가죽·옷·그릇)', 0)]))

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='판자촌',
    story=['세계에서 가장 비싼 집 옆에, 왜 거대한 판자촌이 있을까?',
           '→ 답 1: 일자리는 도시에 — 2011년 뭄바이 1,244만 명 중 약 500만 명이 슬럼에 → 그런데 왜 하필 그 땅에?',
           '→ 답 2: 도시 끝 늪이 도시 한가운데가 됐다 — 1884년 공해 공장을 내쫓은 맹그로브 늪, 지금은 업무지구 바로 옆 → 그 사람들은 무엇으로 사나?',
           '→ 답 3: 판자촌이 곧 공장 — 아래층 작업장 위층 집, 작은 공장 수천 곳, 연 매출 약 10억 달러(추산)',
           '→ 반전: 2022년 아다니 그룹이 재개발을 맡았다 — 2000년 이전 주민만 새 집, 아래층 공장은 어디로?',
           '답: 일터가 도시에 있고, 도시가 판자촌을 감쌌고, 판자촌이 일터이기 때문 — 우리 구룡마을은 2029년 아파트로'],
    no=25, city='뭄바이', country='인도', slug='mumbai', key='mu', series_id='CITY-025-MUMBAI',
    title='세계에서 가장 비싼 집 옆에, 왜 거대한 판자촌이 있을까', subtitle='뭄바이를 걸으며 찾은 세 겹의 답',
    yt_title='세계에서 가장 비싼 집 옆에, 왜 거대한 판자촌이 있을까 | 뭄바이(인도) · 세계 도시 이야기',
    title_options=['세계에서 가장 비싼 집 옆에, 왜 거대한 판자촌이 있을까 (추천)', '뭄바이 사람 10명 중 4명은 슬럼에', '도시 끝 늪이 한가운데가 되다', '판자촌이 곧 공장, 연 매출 10억 달러', '다라비를 다시 짓는다'],
    shorts={'S1': ('10명 중 4명', '슬럼에 산다'), 'S2': ('도시 끝 늪이', '한가운데로'), 'S3': ('판자촌이', '곧 공장')},
    shorts_title={'S1': '뭄바이 사람 10명 중 4명은 슬럼에 | 뭄바이(인도) · 세계 도시 이야기',
                  'S2': '도시 끝 늪이 한가운데가 되다, 다라비 | 뭄바이(인도) · 세계 도시 이야기',
                  'S3': '판자촌이 곧 공장 | 뭄바이(인도) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_mu6/', geo='/home/claude/brond/scripts/dosi/ep25b-mumbai/geo.json',
    work='/home/claude/work/ep25n/', center=(72.8536, 19.0420),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'mumbai-slum-youtube', 'S1': 'mumbai-slum-shorts-1', 'S2': 'mumbai-slum-shorts-2', 'S3': 'mumbai-slum-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/mumbai-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License) — 작업장 장면 일부는 다라비가 아닌 비슷한 장면', '위성 사진 © Mapbox © Maxar',
                   'A.Savin, 「Mumbai 03-2016 19 Antilia Tower」「Mumbai 03-2016 52 Dharavi near Mahim Junction」 · 자유 예술 라이선스(FAL) · Wikimedia Commons',
                   'Goodtrance, 「Dharavi Mumbai India」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Everhard van Eimeren, 「Dharavi industry cleaning metal barrels」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'SriChinnu, 「Kumbharwada」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Mark Hillary, 「Dharavi slum in Mumbai, India August 2009」 · CC BY 2.0 · Wikimedia Commons',
                   'N. Vivekananthamoorthy, 「Bandra-Kurla-Complex-Mumbai」 · CC BY 4.0 · Wikimedia Commons',
                   'Aaaatu, 「Guryong village overview」「Guryong village alley」 · CC BY-SA 4.0 · Wikimedia Commons'],
    yt_intro='뭄바이 남쪽엔 세계에서 가장 비싼 개인 집으로 꼽힌 27층 집이 있고, 같은 도시 북쪽엔 2km² 남짓에 약 100만 명이 사는 다라비가 있어요. 세계에서 가장 비싼 집 옆에, 왜 거대한 판자촌이 있을까요? 남뭄바이에서 마힘 기찻길, 다라비 골목까지 걸으며 답을 세 겹으로 찾아봤어요 — 일자리, 도시가 감싼 늪, 그리고 공장이 된 판자촌.',
    shorts_desc={'S1': '2011년 인구조사에서 뭄바이 인구 1,244만 명 가운데 약 500만 명이 슬럼에 살았어요. 일자리가 도시에 몰려 있기 때문이죠.\n출처: 인도 인구조사 2011(뭄바이시), Statista',
                 'S2': '다라비는 1884년 도시 끝 맹그로브 늪이었어요. 영국 식민 정부가 공해 공장과 주민을 도심 밖으로 내보낸 곳이었죠. 도시가 커지며 지금은 업무지구 바로 옆, 도시 한가운데가 됐어요.\n출처: Wikipedia(Dharavi), 뭄바이 슬럼재개발청',
                 'S3': '다라비는 판자촌이자 공장이에요. 아래층은 가죽·옷·그릇 작업장, 위층은 집. 작은 공장 수천 곳의 한 해 매출은 약 10억 달러로 추산돼요.\n출처: 세계경제포럼, Business Today'},
    thumbs=dict(LONG=dict(img=CM + 'mu1.jpg', cx=0.5, lines=['가장 비싼 집', '옆에 왜', '판자촌이'], sub='2km²에 약 ', accent='100만 명', credit='사진 A.Savin · FAL'),
                LONG_B=dict(img=CM + 'mu9.jpg', cx=0.5, lines=['27층짜리', '한 가족의', '집'], sub='높이 ', accent='173m', credit='사진 A.Savin · FAL'),
                LONG_C=dict(img=CM + 'mu5.jpg', cx=0.5, lines=['판자촌이', '곧 공장'], sub='연 매출 약 ', accent='10억 달러', credit='사진 Everhard van Eimeren · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=FITS + 'mu1.jpg', credit='사진 A.Savin · FAL', cx=0.5, cy=0.5, big='500만', small='뭄바이 슬럼 인구(2011)'),
                S2=dict(kind='photo', img=FITS + 'mu8.jpg', credit='사진 Mark Hillary · CC BY 2.0', cx=0.5, cy=0.5, big='1884년', small='도시 끝 늪에서'),
                S3=dict(kind='photo', img=FITS + 'mu6.jpg', credit='사진 SriChinnu · CC BY-SA 4.0', cx=0.5, cy=0.5, big='10억$', small='한 해 매출(추산)')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='antilia', label='남뭄바이(27층 집)', at=0, d=0.2, color='ink', r=7, off=(1, 0.3), lcolor='ink', size=24),
             dict(p='mahim', label='마힘 기찻길', at=0, d=0.7, color='ink', r=7, off=(-1, -0.4), anchor='rm', lcolor='ink', size=24),
             dict(p='dharavi', label='다라비', at=0, d=1.1, color='brass', r=9, off=(1, 0.3), lcolor='brass', size=26),
             dict(p='bkc', label='업무지구(BKC)', at=0, d=1.5, color='ink', r=7, off=(1, -0.4), lcolor='ink', size=24)],
    side=dict(title=('다라비', 0), big=('약 2km²', 0), sub=('약 100만 명(추정)', 0))))

LONG = [
  dict(chap=Q0, loc='antilia', title=True, attrib=PEX, shots=[('clip', '41123231', 2), ('clip', '41169975', 1)], lines=[
    ('인도 뭄바이. 바다를 따라 고층 빌딩이 솟은 도시예요.', None),
    ('남쪽 부자 동네엔 27층짜리 한 가족의 집이 있어요. 2014년 포브스가 세계에서 가장 비싼 개인 집으로 꼽은 곳이죠.', '남쪽 부자 동네엔 이십칠 층짜리 한 가족의 집이 있어요. 이천십사년 포브스가 세계에서 가장 비싼 개인 집으로 꼽은 곳이죠.')]),
  dict(chap=Q0, loc='dharavi', attrib='다라비 · 사진 A.Savin · FAL' + WC, note='Wikipedia(Dharavi)', shots=[('ge', FIT + 'mu1.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그런데 같은 도시 북쪽엔 다라비가 있어요. 2km² 남짓한 땅에, 약 100만 명이 사는 것으로 추정되는 판자촌이에요.', '그런데 같은 도시 북쪽엔 다라비가 있어요. 이 제곱킬로미터 남짓한 땅에, 약 백만 명이 사는 것으로 추정되는 판자촌이에요.')]),
  dict(chap=Q0, loc='mumbai', attrib=OSM, note='브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음', shots=[ARRIVE], lines=[
    ('세계에서 가장 비싼 집 옆에, 왜 거대한 판자촌이 있을까요?', None),
    ('남뭄바이에서 시작해, 마힘 기찻길을 지나 다라비 골목까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='antilia', here=0, mm=True, attrib='27층 집 · 사진 A.Savin · FAL' + WC, note='CTBUH · Forbes(2014)', shots=[('ge', FIT + 'mu9.jpg', 1.0, 1.15, 0.0, -0.2)], caption=dict(line=0, t1='173m', t2='27층, 한 가족의 집'), lines=[
    ('먼저 도착한 곳은 남뭄바이예요. 이 집은 높이 173m. 뭄바이엔 이런 부가 몰려 있어요.', '먼저 도착한 곳은 남뭄바이예요. 이 집은 높이 백칠십삼 미터. 뭄바이엔 이런 부가 몰려 있어요.')]),
  dict(chap=Q1, loc='antilia', attrib=PEX, shots=[('clip', '30279179', 2), ('clip', '30811848', 1)], lines=[
    ('돈이 몰리는 곳엔 일자리가 몰리고, 일자리를 찾아 사람이 몰려요.', None)]),
  dict(chap=Q1, loc='antilia', attrib='인도 인구조사 2011(뭄바이시) · Statista', shots=[('anim', 'card', dict(title='뭄바이(2011년 인구조사)', items=[('1,244만 명', '뭄바이 인구', 0), ('약 500만 명', '슬럼에 사는 사람', 0)]))], lines=[
    ('2011년 뭄바이 인구 1,244만 명 가운데, 약 500만 명이 슬럼에 살았어요. 10명 중 4명꼴이죠.', '이천십일년 뭄바이 인구 천이백사십사만 명 가운데, 약 오백만 명이 슬럼에 살았어요. 열 명 중 네 명꼴이죠.'),
    ('일하러 온 사람들이 살 곳이 모자랐던 거예요. 이게 첫 번째 답이에요.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='mahim', here=1, mm=True, attrib=PEX, shots=[('clip', '39256495', 2)], lines=[
    ('그런데 왜 하필 그 땅에 판자촌이 생겼을까요? 마힘 기찻길로 가 보면, 다라비가 시작돼요.', None)]),
  dict(chap=Q2, loc='mahim', attrib=MBA, shots=[('ge', MB + 'm7_mahim.jpg', 1.0, 1.3, 0.0, 0.0)], note='Wikipedia(Dharavi) · 뭄바이 슬럼재개발청', caption=dict(line=0, t1='1884년', t2='도시 끝 맹그로브 늪'), lines=[
    ('1884년, 다라비는 도시 끝 맹그로브 늪이었어요.', '천팔백팔십사년, 다라비는 도시 끝 맹그로브 늪이었어요.'),
    ('영국 식민 정부가 냄새나는 가죽 공장과 주민을, 도심 밖 이 늪으로 내보냈죠.', None)]),
  dict(chap=Q2, loc='mahim', attrib='업무지구 BKC · 사진 N. Vivekananthamoorthy · CC BY 4.0' + WC, shots=[('ge', FIT + 'mu12.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그런데 도시가 커지면서, 다라비를 빙 둘러 감쌌어요. 지금은 인도에서 손꼽히는 업무지구가 바로 옆이에요.', None),
    ('도시 끝 늪이 도시 한가운데가 된 거죠. 이게 두 번째 답이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='dharavi', here=2, mm=True, attrib=PEX, shots=[('clip', '37011387', 2)], lines=[
    ('그럼 이 사람들은 무엇으로 살까요? 다라비 골목으로 들어가 보면, 답이 보여요.', None)]),
  dict(chap=Q3, loc='dharavi', attrib='다라비 작업장 · 사진 Everhard van Eimeren · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'mu5.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('다라비는 판자촌이자 공장이에요. 가죽을 다듬고, 옷을 짓고, 그릇을 굽고, 버린 드럼통을 닦아 다시 팔죠.', None)]),
  dict(chap=Q3, loc='dharavi', note=SELF, shots=[WORK], lines=[
    ('집 한 채의 아래층은 작업장, 위층은 가족이 사는 방이에요. 일터와 집이 붙어 있으니, 출근할 필요가 없죠.', None)]),
  dict(chap=Q3, loc='dharavi', attrib='쿰바르와다 · 사진 SriChinnu · CC BY-SA 4.0' + WC, note='세계경제포럼 · Business Today', shots=[('ge', FIT + 'mu6.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='약 10억 달러', t2='한 해 매출(추산)'), lines=[
    ('이런 작은 공장 수천 곳의 한 해 매출은, 약 10억 달러로 추산돼요. 판자촌이 곧 공장, 이게 세 번째 답이에요.', '이런 작은 공장 수천 곳의 한 해 매출은, 약 십억 달러로 추산돼요. 판자촌이 곧 공장, 이게 세 번째 답이에요.')]),
  # 반전
  dict(chap=Q4, loc='dharavi', attrib=PEX, shots=[('clip', '35213736', 2)], lines=[
    ('그런데 반전이 있어요. 이 다라비를 통째로 다시 짓기로 했어요.', None)]),
  dict(chap=Q4, loc='dharavi', attrib='Business Standard · Business Today(2026)', shots=[('anim', 'card', dict(title='다라비 재개발', items=[('2022년', '아다니 그룹이 맡음', 0), ('약 32㎡', '2000년 이전 주민의 새 집', 0)]))], lines=[
    ('2022년 인도 아다니 그룹이 재개발을 따냈어요. 2000년 이전부터 산 주민은, 다라비 안에 약 32㎡ 새 집을 받아요.', '이천이십이년 인도 아다니 그룹이 재개발을 따냈어요. 이천년 이전부터 산 주민은, 다라비 안에 약 삼십이 제곱미터 새 집을 받아요.')]),
  dict(chap=Q4, loc='dharavi', attrib='다라비 · 사진 Mark Hillary · CC BY 2.0' + WC, note='퓰리처센터', shots=[('ge', FIT + 'mu8.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그런데 아래층 작업장은 어떻게 될까요? 주민들은 집보다, 일터를 잃을까 걱정해요.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='dharavi', attrib=PEX, shots=[('clip', '35213732', 2)], lines=[
    ('다시 다라비예요.', None),
    ('세계에서 가장 비싼 집 옆에 판자촌이 있는 건, 일터가 도시에 있고, 도시가 판자촌을 감쌌고, 판자촌이 곧 일터이기 때문이에요.', None)]),
  dict(chap=Q5, loc='dharavi', attrib='구룡마을 · 사진 Aaaatu · CC BY-SA 4.0' + WC, note='서울시(2025.3)', shots=[('ge', FIT + 'mu16.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('서울 강남의 구룡마을도 1970~80년대 철거민들이 모여 생긴 판자촌이에요.', '서울 강남의 구룡마을도 천구백칠십에서 팔십년대 철거민들이 모여 생긴 판자촌이에요.'),
    ('2029년까지 약 3,800세대 아파트로 바뀔 예정이죠. 새 집에 살 사람은, 누가 될까요?', '이천이십구년까지 약 삼천팔백 세대 아파트로 바뀔 예정이죠. 새 집에 살 사람은, 누가 될까요?')]),
  dict(chap=Q5, loc='dharavi', end=True, attrib=PEX, shots=[('clip', '41169414', 2)], lines=[
    ('다음 편은 로테르담. 로테르담엔 왜 이상한 건물이 이렇게 많을까요?', None)]),
]

S1 = [
  dict(tag='뭄바이', loc='antilia', shots=[('clip', '28955423', 2)], lines=[
      ('뭄바이엔 세계에서 가장 비싼 집이 있어요.', None, '가장 비싼')]),
  dict(tag='다라비', attrib='FAL · A.Savin', loc='dharavi', shots=[('ge', FITS + 'mu1.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('같은 도시엔 거대한 판자촌도 있죠.', None, '판자촌')]),
  dict(tag='뭄바이 슬럼', loc='antilia', shots=[('anim', 'card', dict(title='뭄바이(2011)', items=[('1,244만', '인구', 0), ('약 500만', '슬럼 인구', 0)]))], lines=[
      ('1,244만 명 중 약 500만 명이 슬럼에 살아요.', '천이백사십사만 명 중 약 오백만 명이 슬럼에 살아요.', '500만')]),
  dict(tag='뭄바이', loc='antilia', shots=[('clip', '31672642', 2)], sticker=dict(line=0, delay=0.8, t1='일자리는', t2='도시에'), lines=[
      ('일자리가 도시에 몰려 있거든요.', None, '일자리')]),
  dict(tag='뭄바이', loc='antilia', end=True, shots=[('clip', '30279179', 2)], lines=[('그런데 왜 하필 그 땅일까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='다라비', attrib='CC BY 2.0 · Mark Hillary', loc='dharavi', shots=[('ge', FITS + 'mu8.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('다라비는 원래 도시 끝 늪이었어요.', None, '늪')]),
  dict(tag='1884년', loc='mahim', shots=[('ge', MB + 'm7_mahim.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('1884년, 가죽 공장을 이곳으로 내보냈죠.', '천팔백팔십사년, 가죽 공장을 이곳으로 내보냈죠.', '1884년')]),
  dict(tag='업무지구', attrib='CC BY 4.0 · N. Vivekananthamoorthy', loc='mahim', shots=[('ge', FITS + 'mu12.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('지금은 업무지구가 바로 옆이에요.', None, '업무지구')]),
  dict(tag='뭄바이', loc='mahim', shots=[('clip', '39256495', 2)], sticker=dict(line=0, delay=0.8, t1='도시 끝이', t2='한가운데로'), lines=[
      ('도시 끝이 한가운데가 된 거죠.', None, '한가운데')]),
  dict(tag='다라비', loc='dharavi', end=True, shots=[('clip', '37011387', 2)], lines=[('그 사람들은 무엇으로 살까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='다라비', attrib='CC BY-SA 4.0 · Everhard van Eimeren', loc='dharavi', shots=[('ge', FITS + 'mu5.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('다라비는 판자촌이자 공장이에요.', None, '공장')]),
  dict(tag='작업장', loc='dharavi', shots=[('clip', '40979110', 2)], lines=[
      ('아래층은 작업장, 위층은 집이죠.', None, '작업장')]),
  dict(tag='쿰바르와다', attrib='CC BY-SA 4.0 · SriChinnu', loc='dharavi', shots=[('ge', FITS + 'mu6.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('한 해 매출은 약 10억 달러로 추산돼요.', '한 해 매출은 약 십억 달러로 추산돼요.', '10억')]),
  dict(tag='다라비', loc='dharavi', shots=[('clip', '37832936', 2)], sticker=dict(line=0, delay=0.8, t1='판자촌이', t2='곧 공장'), lines=[
      ('그래서 쉽게 떠날 수 없어요.', None, '떠날')]),
  dict(tag='다라비', loc='dharavi', end=True, shots=[('clip', '35213737', 2)], lines=[('그런데 이곳을 다시 짓는대요. 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['뭄바이', '인도', '다라비', '판자촌', '슬럼', '세계 도시 이야기', '도시의 비밀', '구룡마을', '도시이야기', '브동산']

SOURCES = [
    ('Business Standard(Forbes 2014 인용) — 세계에서 가장 비싼 개인 집 / CTBUH — 27층, 높이 173m', 'https://www.business-standard.com/article/companies/ambani-s-antilia-most-expensive-billionaire-home-114051500272_1.html'),
    ('Wikipedia「Dharavi」 — 1884년 형성, 맹그로브 늪·콜리 어촌, 공해 공장 이전(첫 가죽 공장 1887년), 면적 약 2.1~2.4km², 인구 추정 약 100만 명(추정치 엇갈림), 업무지구 BKC 옆', 'https://en.wikipedia.org/wiki/Dharavi'),
    ('뭄바이시(MCGM) 2011년 인구조사 — 뭄바이 1,244만 2,373명 / Statista — 2011년 뭄바이 슬럼 인구 약 500만 명', 'https://www.statista.com/statistics/1399410/india-urban-slum-population-by-city/'),
    ('세계경제포럼 — 다라비 작은 사업체들의 한 해 매출 약 10억 달러(추산) / Dawn — 단칸 공장 약 5,000곳', 'https://www.weforum.org/stories/2016/10/the-thriving-economy-of-one-of-asias-biggest-slums/'),
    ('Business Standard(2022.11) — 아다니 그룹 5,069크로르로 다라비 재개발 낙찰 / Business Today(2026.7) — 2000년 이전 주민에게 350제곱피트(약 32㎡) 집', 'https://www.businesstoday.in/real-estate/story/dharavi-redevelopment-project-gains-pace-10000-homes-to-be-delivered-in-phase-1-says-cm-fadnavis-542562-2026-07-13'),
    ('퓰리처센터 — 주민들의 일터(작업장) 상실 우려', 'https://pulitzercenter.org/node/37082'),
    ('서울시(더팩트 2025.3) — 구룡마을, 1970~80년대 철거민 판자촌, 2029년 약 3,800세대', 'https://news.tf.co.kr/read/life/2192915.htm'),
]
