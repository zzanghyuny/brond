# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.015 자카르타 — 새 형식(2026.12.18 Paul): 질문 하나를 들고 한 동네를 걷는다.
질문: 수도는 왜 통째로 이사를 갈까?
  답 1(북자카르타 바닷가): 땅이 가라앉는다 — 북쪽은 해마다 최대 약 11cm, 도시의 약 40%가 바닷물 높이보다 낮다
  답 2(땅 밑): 수돗물이 닿는 곳은 약 64% — 나머지는 우물로 지하수를 퍼 올려 땅이 내려앉는다
  답 3(옛 도심 → 보르네오): 약 1,200km 떨어진 숲에 새 수도 누산타라를 2022년부터 짓는다
  반전: 수도를 옮겨도 1,090만 명은 남는다 — 법으로는 아직 자카르타가 수도, 바다 장벽과 지하수 규제
  처음 자리로: 모나스 → 한국 세종시(2012)
"""
PH = '/home/claude/media/photos_jk6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_jk6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (106.74, -6.22, 106.90, -6.08)
STOPS = [('muarabaru', '북자카르타 바닷가'), ('kotatua', '코타 투아'), ('monas', '모나스')]
Q0 = '질문  수도는 왜 통째로 이사를 갈까'
Q1 = '답 1  땅이 가라앉는다'
Q2 = '질문 2  땅은 왜 가라앉을까'
Q3 = '질문 3  그래서 무엇을 했나'
Q4 = '반전  수도를 옮겨도 남는 사람들'
Q5 = '다시 처음 자리'
SK = dict(sea_label='바닷물 높이', aq_label='지하수', pipe_label='수도관')

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='수도',
    story=['수도는 왜 통째로 이사를 갈까?',
           '→ 답 1: 땅이 가라앉는다 — 북자카르타는 해마다 최대 약 11cm, 도시 땅의 약 40%가 바닷물 높이보다 낮다 → 땅은 왜 가라앉을까?',
           '→ 답 2: 수돗물이 닿는 곳이 약 64%뿐이라 나머지는 우물로 지하수를 퍼 올리고, 물 빠진 땅이 내려앉는다 → 그래서 무엇을 했나?',
           '→ 답 3: 약 1,200km 떨어진 보르네오섬 숲에 새 수도 누산타라를 2022년부터 짓는다',
           '→ 반전: 수도를 옮겨도 1,090만 명은 남는다 — 법으로는 아직 자카르타가 수도, 바다 장벽과 지하수 규제',
           '답: 가라앉는 땅을 피해 수도는 떠나도 도시는 남아 땅을 붙잡아야 한다 — 우리도 2012년 세종시를 만들었지만 사람은 서울 곁에 남았다'],
    no=15, city='자카르타', country='인도네시아', slug='jakarta', key='jk', series_id='CITY-015-JAKARTA',
    title='수도는 왜 통째로 이사를 갈까', subtitle='자카르타를 걸으며 찾은 세 겹의 답',
    yt_title='수도는 왜 통째로 이사를 갈까 | 자카르타(인도네시아) · 세계 도시 이야기',
    title_options=['수도는 왜 통째로 이사를 갈까 (추천)', '해마다 땅이 가라앉는 수도', '우물이 수도를 옮겼다', '1,200km 떨어진 숲에 새 수도를 짓는 나라', '수도는 떠나도 1,090만 명은 남는다'],
    shorts={'S1': ('해마다 땅이', '가라앉는 수도'), 'S2': ('우물 하나가', '도시를 끌어내렸다'), 'S3': ('수도는 떠나도', '사람은 남는다')},
    shorts_title={'S1': '해마다 땅이 가라앉는 수도 | 자카르타(인도네시아) · 세계 도시 이야기',
                  'S2': '우물 하나가 도시를 끌어내렸다 | 자카르타(인도네시아) · 세계 도시 이야기',
                  'S3': '수도는 떠나도 사람은 남는다 | 자카르타(인도네시아) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_jk6/', geo='/home/claude/brond/scripts/dosi/ep15b-jakarta/geo.json',
    work='/home/claude/work/ep15n/', center=(106.8272, -6.1754),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'jakarta-capital-youtube', 'S1': 'jakarta-capital-shorts-1', 'S2': 'jakarta-capital-shorts-2', 'S3': 'jakarta-capital-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/jakarta-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'Cun Cun(2020), 「Banjir Jakarta Perumahan di Tanjung Duren」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'musnahterinjak, 「Pluit dan Dermaga Pantai Festival」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Seika N, 「Sunset at Taman Waduk Pluit, Jakarta」 · CC BY 3.0 · Wikimedia Commons',
                   'IndoDroneMan, 「DJI 0123 - Kota Tua Jakarta」 · CC BY-SA 4.0 · Wikimedia Commons'],
    yt_intro='인도네시아는 1천만 명이 넘게 사는 수도 자카르타를 두고, 바다 건너 보르네오섬 숲에 새 수도를 짓고 있어요. 수도는 왜 통째로 이사를 갈까요? 북자카르타 바닷가에서 옛 도심 코타 투아, 그리고 모나스까지 걸으며 답을 세 겹으로 찾아봤어요 — 가라앉는 땅, 집집마다 판 우물, 그리고 1,200km 떨어진 새 수도.',
    shorts_desc={'S1': '자카르타는 땅이 가라앉는 도시예요. 북자카르타는 해마다 많게는 약 11cm씩 내려간다는 측정이 있고, 도시 땅의 약 40%는 이미 바닷물 높이보다 낮아요.\n출처: The Jakarta Post(2018, UI 연구), National Geographic',
                 'S2': '자카르타에서 수돗물이 닿는 곳은 약 64%. 나머지는 우물로 지하수를 퍼 올려 쓰고, 물이 빠진 땅속 흙이 눌려 땅이 내려앉아요.\n출처: MDPI Water(2022), The Jakarta Post',
                 'S3': '인도네시아는 약 1,200km 떨어진 보르네오섬에 새 수도 누산타라를 짓고 있어요. 하지만 1,090만 명은 자카르타에 남고, 법으로는 아직 자카르타가 수도예요.\n출처: The Star(2026.11), The Jakarta Post(2026.5)'},
    thumbs=dict(LONG=dict(img=CM + 'pxf_16891597.jpg', cx=0.5, lines=['수도는 왜', '통째로', '이사를 갈까'], sub='새 수도까지 ', accent='1,200km', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'jk10.jpg', cx=0.5, lines=['해마다', '땅이 가라앉는', '수도'], sub='바닷물보다 낮은 땅 ', accent='40%', credit='사진 Cun Cun · CC BY-SA 4.0'),
                LONG_C=dict(img=CM + 'pxf_19535631.jpg', cx=0.5, lines=['우물 하나가', '도시를', '끌어내렸다'], sub='수돗물 보급 ', accent='64%', credit='영상 Pexels'),
                S1=dict(kind='photo', img=FITS + 'jk10.jpg', credit='사진 Cun Cun · CC BY-SA 4.0', cx=0.5, cy=0.5, big='11cm', small='해마다 가라앉는 땅'),
                S2=dict(kind='photo', img=CM + 'pxf_19535630.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='64%', small='수돗물이 닿는 곳'),
                S3=dict(kind='photo', img=CM + 'pxf_16891597.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='1,200km', small='새 수도까지')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='muarabaru', label='북자카르타 바닷가', at=0, d=0.2, color='brass', r=8, off=(1, -0.6), lcolor='brass', size=26),
             dict(p='kotatua', label='코타 투아', at=0, d=0.7, color='ink', r=7, off=(-1, 0.4), anchor='rm', lcolor='ink', size=24),
             dict(p='monas', label='모나스', at=0, d=1.2, color='ink', r=7, off=(1, 0), lcolor='ink', size=24)],
    texts=[dict(s='자바해', p=(106.84, -6.095), at=0, size=26, color='soft', alpha=0.8)],
    side=dict(title=('자카르타', 0), big=('1,090만', 0), sub=('사는 사람(2022)', 0))))
MOVE = ('anim', 'map', dict(bounds=(104.5, -8.2, 119.0, 2.6),
    markers=[dict(p='monas', label='자카르타', at=0, d=0.2, color='ink', r=8, off=(1, 0.5), lcolor='ink', size=26),
             dict(p='nusantara', label='새 수도 누산타라', at=0, d=0.8, color='brass', r=9, off=(-1, -0.6), anchor='rm', lcolor='brass', size=26)],
    side=dict(title=('새 수도까지 약', 0), big=('1,200km', 0), sub=('보르네오섬 동칼리만탄', 0), sub2=('2022년부터 건설', 1))))
MOVE_S = ('anim', 'map', dict(MOVE[2], side=None))

LONG = [
  dict(chap=Q0, loc='monas', title=True, attrib=PEX, shots=[('clip', '16891597', 3), ('clip', '19535633', 2)], lines=[
    ('인도네시아의 수도 자카르타. 1천만 명이 넘게 사는 도시예요.', None),
    ('그런데 인도네시아는 이 수도를, 바다 건너 보르네오섬으로 옮기고 있어요.', None)]),
  dict(chap=Q0, loc='monas', attrib=PEX, shots=[('clip', '19535631', 3)], lines=[
    ('이 큰 도시를 두고 수도를 통째로 옮긴다니, 왜일까요?', None)]),
  dict(chap=Q0, loc='jakarta', attrib=OSM, note=SELF, shots=[ARRIVE], lines=[
    ('답을 찾아 북쪽 바닷가에서 시작해, 옛 도심 코타 투아를 거쳐 모나스까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='muarabaru', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm1_muarabaru.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 북자카르타 바닷가예요.', None),
    ('바다와 동네 사이를, 높은 둑이 막고 있죠.', None)]),
  dict(chap=Q1, loc='muarabaru', attrib='브동산 자체 제작 도식', note='The Jakarta Post(2018.12, 인도네시아대 연구)', shots=[('anim', 'sink', dict(steps=dict(drop=0), **SK,
        side=dict(title=('북자카르타 해마다 최대', 0), big=('11cm', 0), sub=('땅이 내려간다', 0))))], lines=[
    ('이 동네는 땅이 가라앉아요. 북자카르타는 해마다 많게는 11cm씩 내려간다는 측정도 있죠.', '이 동네는 땅이 가라앉아요. 북자카르타는 해마다 많게는 십일 센티미터씩 내려간다는 측정도 있죠.'),
    ('땅이 바다보다 낮아지니, 둑을 더 높이 쌓을 수밖에요.', None)]),
  dict(chap=Q1, loc='muarabaru', attrib='자카르타 홍수(2020) · 사진 Cun Cun · CC BY-SA 4.0' + WC, note='National Geographic', shots=[('ge', FIT + 'jk10.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='약 40%', t2='바닷물보다 낮은 땅'), lines=[
    ('지금 자카르타 땅의 약 40%는, 이미 바닷물 높이보다 낮아요.', '지금 자카르타 땅의 약 사십 퍼센트는, 이미 바닷물 높이보다 낮아요.'),
    ('큰비가 오면 물이 빠져나갈 곳이 없죠.', None)]),
  dict(chap=Q1, loc='muarabaru', attrib='플루잇 저수지 · 사진 Seika N · CC BY 3.0' + WC, shots=[('ge', FIT + 'jk2_15.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그래서 바닷가 동네 안쪽엔 이렇게 큰 저수지를 만들어 두었어요.', None),
    ('비가 오면 물을 모았다가, 펌프로 둑 너머 바다에 퍼내는 거죠.', None)]),
  dict(chap=Q1, loc='cilincing', attrib=PEX, note='인도네시아 반둥공대 연구(1925~2015)', shots=[('clip', '12669300', 6)], caption=dict(line=0, t1='1.5m', t2='2015년까지 내려앉은 땅'), lines=[
    ('동쪽 바닷가 마룬다와 칠린칭은, 2015년까지 땅이 1.5m나 내려앉았어요.', '동쪽 바닷가 마룬다와 칠린칭은, 이천십오년까지 땅이 일 점 오 미터나 내려앉았어요.'),
    ('사람 키만큼 땅이 꺼진 셈이에요.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='muarabaru', attrib=PEX, shots=[('clip', '6616475', 4)], lines=[
    ('그런데 땅은 왜 이렇게 가라앉을까요?', None)]),
  dict(chap=Q2, loc='muarabaru', attrib='브동산 자체 제작 도식', note='MDPI Water(2022) · The Jakarta Post', shots=[('anim', 'sink', dict(steps=dict(drop=0, pipe=0, wells=1), pipe_share=0.64, **SK,
        side=dict(title=('수돗물이 닿는 곳', 0), big=('약 64%', 0), sub=('나머지는 우물로 지하수', 1))))], lines=[
    ('답은 땅 밑에 있어요. 수돗물이 닿는 곳은 약 64%뿐이라, 나머지는 우물로 지하수를 퍼 올려 써요.', '답은 땅 밑에 있어요. 수돗물이 닿는 곳은 약 육십사 퍼센트뿐이라, 나머지는 우물로 지하수를 퍼 올려 써요.'),
    ('물이 빠진 땅속 흙이 눌리면서, 그 위 도시도 함께 내려앉는 거죠.', None)]),
  dict(chap=Q2, loc='muarabaru', attrib=PEX, shots=[('clip', '19535630', 3)], lines=[
    ('집집마다 판 우물 하나하나가 모여, 도시 전체를 끌어내린 셈이에요.', None)]),
  dict(chap=Q2, loc='monas', attrib=PEX, note='자카르타 산업에너지국(The Jakarta Post 2018)', shots=[('clip', '2450250', 4)], caption=dict(line=0, t1='4,231곳', t2='지하수를 쓰는 큰 건물'), lines=[
    ('큰 건물도 마찬가지예요. 호텔과 사무실 같은 큰 건물 4,231곳이 지하수를 쓴다는 조사도 있었죠.', '큰 건물도 마찬가지예요. 호텔과 사무실 같은 큰 건물 사천이백삼십일 곳이 지하수를 쓴다는 조사도 있었죠.'),
    ('무거운 빌딩이 누르고, 아래에선 물을 빼니 땅은 더 빨리 내려앉아요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='kotatua', here=1, mm=True, attrib=MBA, shots=[('ge', MB + 'm2_kotatua.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('바다 가까운 옛 도심, 코타 투아도 낮은 땅에 있어요.', None)]),
  dict(chap=Q3, loc='kotatua', attrib='코타 투아 자카르타 · 사진 IndoDroneMan · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'jk21.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('네덜란드 시절부터 도시의 중심이던 이곳도, 물과 싸워 왔죠.', None),
    ('그래서 인도네시아가 내놓은 답이, 바로 수도를 옮기는 거예요.', None)]),
  dict(chap=Q3, loc='jakarta', attrib='© OpenStreetMap contributors · Natural Earth', note=SELF, shots=[MOVE], lines=[
    ('자카르타에서 약 1,200km 떨어진 보르네오섬 숲에, 새 수도 누산타라를 2022년부터 짓고 있어요.', '자카르타에서 약 천이백 킬로미터 떨어진 보르네오섬 숲에, 새 수도 누산타라를 이천이십이년부터 짓고 있어요.'),
    ('가라앉는 땅을 떠나, 단단한 땅으로 가겠다는 거죠.', None),
    ('숲 한가운데엔 대통령궁과 정부 청사가 먼저 들어서고 있어요.', None)]),
  # 반전
  dict(chap=Q4, loc='monas', attrib=PEX, shots=[('clip', '19535632', 2)], caption=dict(line=1, t1='1,090만 명', t2='자카르타에 남는 사람'), lines=[
    ('그런데 반전이 있어요. 수도를 옮겨도, 자카르타 사람들은 그대로 남아요.', None),
    ('1,090만 명이 함께 이사 갈 수는 없으니까요.', '천구십만 명이 함께 이사 갈 수는 없으니까요.')]),
  dict(chap=Q4, loc='muarabaru', attrib='해 질 녘 바닷가 · 사진 Yohaneshsh7342 · CC BY-SA 4.0' + WC, note='The Jakarta Post(2026.5.15) · Bloomberg(2025.6.12)', shots=[('ge', FIT + 'jk2_11.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('새 수도는 2028년에 정치 수도가 되는 게 목표지만, 법으로는 아직 자카르타가 수도예요.', '새 수도는 이천이십팔년에 정치 수도가 되는 게 목표지만, 법으로는 아직 자카르타가 수도예요.'),
    ('그래서 남은 도시를 지키려고, 바다에 더 큰 장벽을 쌓는 계획도 나왔죠.', None)]),
  dict(chap=Q4, loc='muarabaru', attrib='브동산 자체 제작 도식', note='The Conversation(2026) · China Daily(2026.1)', shots=[('anim', 'sink', dict(steps=dict(drop=0, wells=0, wall=1), **SK,
        side=dict(title=('땅을 붙잡는 법', 0), big=('장벽', 0), sub=('그리고 지하수 덜 쓰기', 1), sub2=('2023년부터 지하수 규제', 1))))], lines=[
    ('하지만 장벽보다 먼저, 지하수를 덜 퍼 올려야 땅이 멈춰요.', None),
    ('그래서 2023년부터는 건물의 지하수 쓰기도 규제하고 있어요.', '그래서 이천이십삼년부터는 건물의 지하수 쓰기도 규제하고 있어요.')]),
  # 처음 자리로
  dict(chap=Q5, loc='monas', here=2, mm=True, attrib=PEX, shots=[('clip', '12668358', 2)], lines=[
    ('다시 모나스예요.', None),
    ('수도는 가라앉는 땅을 피해 떠나지만, 도시는 남아서 땅을 붙잡아야 해요.', None),
    ('집집마다 판 우물이, 결국 나라의 수도를 옮긴 거죠.', None)]),
  dict(chap=Q5, loc='monas', attrib='세종특별자치시 · 행정중심복합도시건설청', shots=[('anim', 'card', dict(title='우리의 행정수도', items=[('2012년', '세종시 출범', 0), ('서울', '여전히 수도', 0)]))], lines=[
    ('우리도 2012년 세종시를 만들어 정부 부처를 옮겼어요.', '우리도 이천십이년 세종시를 만들어 정부 부처를 옮겼어요.'),
    ('그래도 사람과 일자리는 서울 곁에 남았죠. 수도를 옮기는 건, 건물을 옮기는 것보다 훨씬 어려워요.', None)]),
  dict(chap=Q5, loc='monas', end=True, attrib=PEX, shots=[('clip', '20513186', 2)], lines=[
    ('다음 편은 디트로이트. 집이 남아도는 도시는, 왜 집을 허물까요?', None)]),
]

S1 = [
  dict(tag='북자카르타', loc='muarabaru', shots=[('ge', MB + 'm1_muarabaru.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('자카르타 바닷가엔 동네를 막은 높은 둑이 있어요.', None, '둑')]),
  dict(tag='땅이 가라앉는다', loc='muarabaru', shots=[('anim', 'sink', dict(steps=dict(drop=0), **SK))], lines=[
      ('땅이 해마다 많게는 11cm씩 가라앉거든요.', '땅이 해마다 많게는 십일 센티미터씩 가라앉거든요.', '11cm')]),
  dict(tag='2020년 홍수', attrib='CC BY-SA 4.0 · Cun Cun', loc='muarabaru', shots=[('ge', FITS + 'jk10.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('도시 땅의 약 40%가 이미 바닷물보다 낮아요.', '도시 땅의 약 사십 퍼센트가 이미 바닷물보다 낮아요.', '40%')]),
  dict(tag='자카르타', loc='monas', shots=[('clip', '19535633', 2)], sticker=dict(line=0, delay=0.8, t1='그래서', t2='수도를 옮긴다'), lines=[
      ('그래서 인도네시아는 수도를 옮기기로 했어요.', None, '수도')]),
  dict(tag='자카르타', loc='monas', end=True, shots=[('clip', '6616475', 4)], lines=[('땅은 왜 가라앉을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='자카르타', loc='muarabaru', shots=[('clip', '19535630', 3)], lines=[
      ('자카르타 땅이 가라앉는 이유는 땅 밑에 있어요.', None, '땅 밑')]),
  dict(tag='수돗물', loc='muarabaru', shots=[('anim', 'sink', dict(steps=dict(pipe=0), pipe_share=0.64, **SK))], lines=[
      ('수돗물이 닿는 곳은 약 64%뿐이거든요.', '수돗물이 닿는 곳은 약 육십사 퍼센트뿐이거든요.', '64%')]),
  dict(tag='우물', loc='muarabaru', shots=[('anim', 'sink', dict(steps=dict(pipe=0, wells=0, drop=1), pipe_share=0.64, **SK))], lines=[
      ('나머지는 우물로 지하수를 퍼 올리고, 물 빠진 땅이 내려앉아요.', None, '지하수')]),
  dict(tag='자카르타', loc='monas', shots=[('clip', '19535631', 3)], sticker=dict(line=0, delay=0.8, t1='우물 하나가', t2='도시를 끌어내렸다'), lines=[
      ('집집마다 판 우물이 도시를 끌어내린 셈이죠.', None, '우물')]),
  dict(tag='자카르타', loc='monas', end=True, shots=[('clip', '2297498', 3)], lines=[('그래서 무엇을 했을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='새 수도', loc='jakarta', shots=[MOVE_S], lines=[
      ('인도네시아는 약 1,200km 떨어진 숲에 새 수도를 짓고 있어요.', '인도네시아는 약 천이백 킬로미터 떨어진 숲에 새 수도를 짓고 있어요.', '1,200km')]),
  dict(tag='자카르타', loc='monas', shots=[('clip', '16891597', 3)], lines=[
      ('그런데 자카르타 사람 1,090만 명은 그대로 남아요.', '그런데 자카르타 사람 천구십만 명은 그대로 남아요.', '1,090만')]),
  dict(tag='해 질 녘 바닷가', attrib='CC BY-SA 4.0 · Yohaneshsh7342', loc='muarabaru', shots=[('ge', FITS + 'jk2_11.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('법으로는 아직 자카르타가 수도예요.', None, '수도')]),
  dict(tag='땅을 붙잡는 법', loc='muarabaru', shots=[('anim', 'sink', dict(steps=dict(drop=0, wall=0), **SK))], sticker=dict(line=0, delay=0.8, t1='남은 도시는', t2='땅을 붙잡아야'), lines=[
      ('남은 도시는 둑을 쌓고, 지하수를 덜 써야 하죠.', None, '둑')]),
  dict(tag='자카르타', loc='monas', end=True, shots=[('clip', '12668358', 2)], lines=[('우리 세종시와는 뭐가 같을까요? 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['자카르타', '인도네시아', '누산타라', '수도 이전', '지반 침하', '세계 도시 이야기', '도시의 비밀', '지하수', '세종시', '도시이야기', '브동산']

SOURCES = [
    ('MDPI Water(2022.10) — 자카르타 인구 1,090만 명, 수돗물 보급률 64%', 'https://mdpi.com/2073-4441/14/20/3197'),
    ('The Jakarta Post(2018.12.5) / Inquirer — 북자카르타 해마다 약 11cm 침하(인도네시아대 연구), 마룬다·칠린칭 1.5m', 'https://newsinfo.inquirer.net/1060256/jakarta-sinking-fast-experts/'),
    ('National Geographic — 자카르타 땅의 약 40%가 해수면보다 낮다', 'https://www.nationalgeographic.com/environment/article/indonesias-giant-capital-city-is-sinking-can-the-governments-plan-save-it'),
    ('The Conversation(2026) — 지하수 규제 2021년 도입·2023년 시행, 북부 해안 연 최대 7cm(2016~24 모델)', 'https://theconversation.com/cities-are-sinking-but-citywide-averages-hide-the-real-problem-294213'),
    ('The Star(2026.11.27) — 누산타라 2022년 착공, 2028년 정치 수도 목표, 대통령령 전까지 자카르타가 수도', 'https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/27/indonesias-nusantara-capital-project-faces-fresh-doubts'),
    ('The Jakarta Post(2026.5.15) — 헌법재판소: 대통령령 전까지 자카르타가 수도', 'https://www.thejakartapost.com/indonesia/2026/05/15/court-ruling-raises-further-questions-over-nusantaras-future.html'),
    ('Bloomberg(2025.6.12) — 자와 북부 해안 거대 방조제 착공 발표', 'https://www.bloomberg.com/news/articles/2025-06-12/indonesia-s-prabowo-to-start-building-85-billion-giant-sea-wall'),
    ('거리 약 1,200km — 자카르타(모나스)~누산타라 대권거리, 브동산 계산', ''),
    ('세종특별자치시 — 2012년 7월 1일 출범', 'https://www.sejong.go.kr'),
]
