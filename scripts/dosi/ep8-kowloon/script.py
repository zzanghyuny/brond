import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 — 도시의 비밀 No.008 (CITY-008-KOWLOON)
축구장 4개도 안 되는 땅에 어떻게 3만 3천 명이 살았을까. 가로 본편(LONG) + 쇼츠 3편(S1·S2·S3).
2026.12.1 Paul 승인: 질문 사슬(제목 질문 하나 → 답이 다음 질문을 낳게) · 여성 목소리(선희) · 역사 장면은 기록사진만(AI 재현 없음).
6단: Hook → Context(밀도·항로·위치) → Origin(1847·1898·1899·1942) → 숨은 비밀(1948·1963·14층) → 반전(1987 철거) → 시사점 → 시리즈 여정.
구룡성채 안쪽 생활 사진(Greg Girard·Ian Lambot 책)은 저작권이 있어 쓰지 않는다 — 자유 이용 사진·모형·지도·위성으로 대신(README에 빈 곳 적음).
이번 편은 구글 어스 대신 Mapbox 위성(© Mapbox © Maxar)을 쓴다(브라우저 캡처가 안 되는 날, 2026.12.2).
shot: ('clip', pexels_id, start) | ('ge', 이미지, 시작배율, 끝배율, 가로이동, 세로이동) | ('anim', name, {opts})
line: (자막, 읽을 문장 또는 None) — 숫자는 읽을 문장에서 한글로 푼다.
"""
PH = '/home/claude/media/photos_kw/'
CM = PH + 'cm/'
FIT = PH + 'fit/'
FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_kw/'
MBA = '위성 © Mapbox © Maxar'
MM = (114.160, 22.300, 114.232, 22.348)            # '지금 여기' 미니맵 범위(구룡 북쪽 · 카이탁)
MMFAR = (112.95, 21.95, 114.55, 23.35)             # 광저우 사몐섬이 들어오는 넓은 범위(주강 삼각주)
STOPS = [('kwc', '성채 자리'), ('kaitak', '카이탁 활주로'), ('shamian', '광저우 사몐섬'), ('checker', '체커보드 언덕')]
EP = dict(
    voice='ko-KR-SunHiNeural',   # 2026.12.1 Paul: 도시이야기는 여성 목소리
    question_key='3만 3천',        # 제목 질문의 열쇠말 — 처음·중간·끝에 다시 나온다(story_check.py)
    story=['축구장 4개도 안 되는 땅에 어떻게 3만 3천 명이 살았을까?',
           '→ 1898년 조약이 이 성만 빼놓았다 → 그런데 지금 성벽은 어디로 갔을까?',
           '→ 1899년 청 관리가 물러나 아무도 다스리지 않는 땅, 일본군이 성벽 돌로 카이탁 활주로를 넓혔다 → 그럼 영국은 왜 손을 못 댔을까?',
           '→ 1948년 판잣집 철거에 광저우 영국 영사관이 불탔고, 1963년엔 베이징 항의로 또 멈췄다 → 허가 없이 올린 건물은 왜 모두 14층에서 멈췄을까?',
           '→ 남쪽 800m 카이탁 착륙 길(처음에 깔아 둔 비행기) — 남은 규칙은 하늘 길 하나 → 100년 가까이 다툰 이 땅은 어떻게 끝났을까?',
           '→ 반전: 이 땅을 두고 두 나라가 처음 함께 내린 결정은 철거(1987)',
           '답: 규칙이 사라져도 도시는 비지 않는다, 남은 규칙 하나를 따라 끝까지 빽빽해질 뿐 — 다음 편은 반대로 나라가 집을 지어 주는 싱가포르'],
    no=8, city='구룡성채', country='홍콩', slug='kowloon-walled-city', key='kw', series_id='CITY-008-KOWLOON',
    title='축구장 4개도 안 되는 땅에 어떻게 3만 3천 명이 살았을까', subtitle='규칙이 사라진 땅의 도시',
    yt_title='축구장 4개도 안 되는 땅에 어떻게 3만 3천 명이 살았을까 | 구룡성채(홍콩) · 세계 도시 이야기',
    title_options=['축구장 4개도 안 되는 땅에 어떻게 3만 3천 명이 살았을까 (추천)', '규칙이 하나도 없던 동네는 어떻게 자랐을까', '서울보다 80배 빽빽했던 홍콩 구룡성채',
                   '모든 건물이 14층에서 멈춘 이유', '100년 다툰 두 나라가 처음 함께 내린 결정은 철거였다'],
    shorts={'S1': ('서울보다 80배', '빽빽했던 동네'), 'S2': ('이 동네 건물은 왜', '모두 14층에서 멈췄을까'), 'S3': ('100년 다툰 두 나라가', '처음 합의한 일')},
    shorts_title={'S1': '서울보다 80배 빽빽했던 동네 | 구룡성채(홍콩) · 세계 도시 이야기',
                  'S2': '이 동네 건물이 모두 14층에서 멈춘 이유 | 구룡성채(홍콩) · 세계 도시 이야기',
                  'S3': '100년 다툰 두 나라가 처음 합의한 일 | 구룡성채(홍콩) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_kw/', geo='/home/claude/brond/scripts/dosi/ep8-kowloon/geo.json',
    work='/home/claude/work/ep8/', center=(114.19, 22.33),
    stops=STOPS, minimap_bounds=MM, minimap_far={2: MMFAR}, minimap_outline=['kwc', 'runway'], minimap_layers=['kwc', 'runway'], minimap_rivers=[],
    names={'LONG': 'kowloon-walled-city-dosi-8-youtube', 'S1': 'kowloon-walled-city-dosi-8-shorts-density', 'S2': 'kowloon-walled-city-dosi-8-shorts-14',
           'S3': 'kowloon-walled-city-dosi-8-shorts-treaty'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(Ian Lambot · Paul Rudolph · Ywchow 외)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/kowloon-walled-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)',
                   '위성 사진 © Mapbox © Maxar',
                   'Ian Lambot, 「Kowloon Walled City - 1989 Aerial」 · CC BY-SA 4.0 · https://commons.wikimedia.org/wiki/File:Kowloon_Walled_City_-_1989_Aerial.jpg',
                   'Paul Rudolph(1960~1980년), 「Kowloon Walled City, Kowloon, China」 · Public domain(미국 의회도서관) · https://commons.wikimedia.org/wiki/File:Kowloon_Walled_City,_Kowloon,_China_(Cropped).tif',
                   '「Kowloon-Walled-City-1898」(1898년) · Public domain · https://commons.wikimedia.org/wiki/File:Kowloon-Walled-City-1898.jpg',
                   'Ceeseven, 「Kowloon Walled City Early Stage Model in History Museum」 · CC BY-SA 3.0 · https://commons.wikimedia.org/wiki/File:Kowloon_Walled_City_Early_Stage_Model_in_History_Museum.jpg',
                   'Archangelselect, 「Kowloon Walled City Statue」(공원 입구 청동 모형) · CC BY-SA 3.0 · https://commons.wikimedia.org/wiki/File:Kowloon_Walled_City_Statue.jpg',
                   'Lord Jaraxxus, 「Streets in Kowloon Walled City」(1980년대 건물·골목 지도) · CC BY-SA 4.0 · https://commons.wikimedia.org/wiki/File:Streets_in_Kowloon_Walled_City.jpg',
                   'Cathouse116, 「Remnants of the South Gate of Kowloon Walled City in Hong Kong」 · CC BY-SA 3.0 · https://commons.wikimedia.org/wiki/File:Remnants_of_the_South_Gate_of_Kowloon_Walled_City_in_Hong_Kong.jpg',
                   'Abasaa, 「Kowloon Walled City Park 01·03」 · Public domain · https://commons.wikimedia.org/wiki/File:Kowloon_Walled_City_Park_03.JPG',
                   '姒姓賢寧, 「Kowloon Walled City Park in October 2025」(옛 관청 건물) · CC0 · https://commons.wikimedia.org/wiki/File:Kowloon_Walled_City_Park_in_October_2025.jpg',
                   'Ubahnverleih, 「Checkerboard Hill from Kowloon Walled City Park (2023)」 · CC0 · https://commons.wikimedia.org/wiki/File:Checkerboard_Hill_from_Kowloon_Walled_City_Park_(2023).jpg',
                   'Ywchow, 「A CX Final Approach to KaiTak」·「KaiTak CX Boeing 747 Final Approach」 · Public domain · https://commons.wikimedia.org/wiki/File:A_CX_Final_Approach_to_KaiTak.jpg',
                   'Gary Watt(1997), 「Cathay Pacific Airways Boeing 747-267B B-HIF」 · GFDL 1.2 · https://commons.wikimedia.org/wiki/File:Cathay_Pacific_Airways_Boeing_747-267B_B-HIF.jpg',
                   '「Approach Lights of Kai Tak Airport, 1960s」(1962년) · Public domain · https://commons.wikimedia.org/wiki/File:%E4%B9%9D%E9%BE%8D%E5%9F%8E_Kowloon_City_%E5%95%9F%E5%BE%B7%E6%A9%9F%E5%A0%B4%E9%80%B2%E8%BF%91%E7%87%88_Approach_Lights_of_Kai_Tak_Airport,_1960s.jpg'],
    yt_intro='축구장 4개도 안 되는 2.6헥타르 땅에 3만 3천 명(1987년 조사)이 살던 홍콩 구룡성채. 1898년 조약이 이 성만 빼놓은 일, 1899년 청 관리가 물러난 뒤 아무도 다스리지 않은 땅, 성벽 돌로 넓힌 카이탁 활주로, 1948년 광저우에서 불탄 영국 영사관, 그리고 남쪽 800m 착륙 길이 정한 13~14층 높이까지 — 규칙이 하나도 없던 땅이 어떻게 이렇게 빽빽해졌는지 질문을 따라가 봤어요.',
    shorts_desc={'S1': '홍콩 구룡성채엔 1987년 조사로 2.6헥타르(축구장 4개도 안 되는 넓이)에 3만 3천 명이 살았어요. 1㎢당 약 127만 명으로, 서울(2025년 1㎢당 15,432명)보다 80배쯤 빽빽했어요(브동산 계산). 1993~1994년 철거되고 1995년 공원이 됐어요.\n출처: Wikipedia(Kowloon Walled City), 홍콩 강체문화서비스처(LCSD), e-나라지표',
                 'S2': '구룡성채 건물은 허가 없이 지었지만 모두 13~14층에서 멈췄어요. 남쪽 약 800m에 카이탁 공항 활주로가 있어, 착륙하는 비행기가 동네 위를 낮게 지났거든요. 1998년 공항이 문을 닫자 이 일대의 높이 제한도 풀렸어요.\n출처: Wikipedia(Kowloon Walled City·Kai Tak Airport), South China Morning Post',
                 'S3': '1898년 영국이 홍콩 북쪽 땅을 빌리며 구룡성채만 뺐어요. 1948년 철거 시도엔 광저우 영국 영사관이 불탔고, 1963년엔 베이징의 항의로 멈췄어요. 1987년 1월 14일 두 정부가 함께 철거를 발표했고, 1993~1994년 허문 뒤 1995년 공원이 됐어요.\n출처: 영국 의회 기록(Hansard 1948), 미국 국무부 FRUS 1948, 홍콩 LCSD, Wikipedia'},
    thumbs=dict(LONG=dict(img=CM + 'c03_aerial1989.jpg', cx=0.55, lines=['축구장 4개 땅에', '3만 3천 명이', '살았다'], sub='1㎢당 ', accent='127만 명', credit='사진 Ian Lambot · CC BY-SA 4.0'),
                LONG_B=dict(img=CM + 'c02_rudolph.jpg', cx=0.5, lines=['규칙이', '하나도 없던', '동네'], sub='건물 높이 ', accent='14층', credit='사진 Paul Rudolph · Public domain'),
                LONG_C=dict(img=CM + 'c19_bronze.jpg', cx=0.5, lines=['서울보다', '80배', '빽빽했다'], sub='1987년 조사 ', accent='3만 3천 명', credit='청동 모형 · 사진 Archangelselect · CC BY-SA 3.0'),
                S1=dict(kind='photo', img=FITS + 'c03_aerial1989.jpg', credit='사진 Ian Lambot · CC BY-SA 4.0', cx=0.5, cy=0.5, big='80배', small='서울보다 빽빽했던 동네'),
                S2=dict(kind='photo', img=FITS + 'c02_rudolph.jpg', credit='사진 Paul Rudolph · Public domain', cx=0.5, cy=0.5, big='14층', small='모든 건물이 멈춘 높이'),
                S3=dict(kind='photo', img=FITS + 'c23_park2025.jpg', credit='사진 2025년 · CC0 · Wikimedia Commons', cx=0.5, cy=0.5, big='1987', small='두 나라가 함께 내린 결정')),
)
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'

# 성채가 있던 곳(구룡 북쪽): 앞바다를 메운 활주로가 복선
KOWLOON = ('anim', 'map', dict(bounds=(114.150, 22.290, 114.240, 22.358), city_land=True,
    layers=[dict(g='runway', color='soft', width=1.0, alpha=0.9, fill=0.55, at=1, label=('카이탁 활주로(1998년까지)', 114.2185, 22.3155), lcolor='soft'),
            dict(g='kwc', color='brass', width=2.4, alpha=1.0, fill=0.6, at=0)],
    markers=[dict(p='kwc', label='구룡성채', at=0, d=0.2, color='brass', r=8, off=(1, -0.9), lcolor='brass', size=32),
             dict(p='lionrock', label='사자산', at=0, d=0.6, color='soft', r=5, off=(1, -0.6), lcolor='soft')],
    texts=[dict(s='구룡만', p=(114.203, 22.304), at=0, size=26, color='soft', alpha=0.9), dict(s='빅토리아 항', p=(114.170, 22.293), at=0, size=24, color='soft', alpha=0.8)],
    side=dict(title=('구룡 북쪽, 사자산 아래', 0), big=('2.6ha', 0), sub=('옛 성채 넓이 · 지금은 공원', 0), sub2=('앞바다엔 카이탁 활주로', 1)),
    shrink=dict(bounds=MM, rect=(1480, 22, 400, 262))))

# 1948년 1월: 철거 열하루 만에 130km 떨어진 광저우에서
CANTON = ('anim', 'map', dict(bounds=(112.95, 21.95, 114.55, 23.35),
    layers=[dict(g='hk', color='soft', width=1.2, alpha=0.7, fill=0.08, at=0, label=('홍콩', 114.33, 22.47), lcolor='soft'),
            dict(g='kw_gz', color='brass', width=3.0, alpha=1.0, at=1, dash=(10, 7))],
    markers=[dict(p='kwc', label='구룡성채', at=0, d=0.2, color='brass', r=8, off=(-1, 0.9), anchor='rm', lcolor='brass', size=30),
             dict(p='shamian', label='광저우 사몐섬', at=1, d=0.4, color='ink', r=7, off=(1, -0.8), lcolor='ink', size=30)],
    texts=[dict(s='주강', p=(113.62, 22.55), at=0, size=26, color='soft', alpha=0.8)],
    side=dict(title=('1948년 1월', 0), big=('130km', 1), sub=('구룡성채 → 광저우 사몐섬', 1), sub2=('영국 영사관이 불탔어요', 1))))

# 착륙 길: 체커보드 언덕에서 꺾어 성채 옆을 지나 활주로로
APPROACH = ('anim', 'map', dict(bounds=(114.150, 22.300, 114.225, 22.350), city_land=True,
    layers=[dict(g='runway', color='soft', width=1.0, alpha=0.95, fill=0.6, at=0, label=('카이탁 활주로', 114.2135, 22.3135), lcolor='soft'),
            dict(g='kwc', color='brass', width=2.4, alpha=1.0, fill=0.6, at=0),
            dict(g='approach', color='brass', width=3.2, alpha=1.0, at=1, dash=(12, 8))],
    markers=[dict(p='kwc', label='구룡성채', at=0, color='brass', r=8, off=(1, -0.9), lcolor='brass', size=30),
             dict(p='checker', label='체커보드 언덕', at=1, d=0.4, color='ink', r=6, off=(-1, 0.9), anchor='rm', lcolor='ink')],
    texts=[dict(s='착륙 길(개략)', p=(114.162, 22.3445), at=1, size=24, color='brass', alpha=0.95)],
    side=dict(title=('비행기가 내려앉던 길', 0), big=('약 800m', 0), sub=('성채에서 활주로 끝까지', 0), sub2=('건물은 13~14층에서 멈췄어요', 1))))

# 시리즈 여정(마무리 장면): 지금까지 나온 편과 다음 편
_SER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series', '')   # 편마다 썸네일 ep<N>.jpg(가로 640px)
SERIES = dict(bounds=(-180, -45, 182, 66), title='브동산 세계 도시 이야기', sub='지금까지 여덟 도시 · 다음은 No.009', tw=190,
    eps=[dict(no=1, name='호치민', lon=106.70, lat=10.78, thumb=_SER + 'ep1.jpg', off=(0.6, 1)),
         dict(no=2, name='충칭', lon=106.55, lat=29.56, thumb=_SER + 'ep2.jpg', off=(-0.75, -1)),
         dict(no=3, name='멕시코시티', lon=-99.13, lat=19.43, wrap=True, thumb=_SER + 'ep3.jpg', off=(0.6, 1)),
         dict(no=4, name='브라질리아', lon=-47.88, lat=-15.79, thumb=_SER + 'ep4.jpg', off=(1, 0.3)),
         dict(no=5, name='바쿠', lon=49.87, lat=40.38, thumb=_SER + 'ep5.jpg', off=(-0.6, -1)),
         dict(no=6, name='카트만두', lon=85.32, lat=27.71, thumb=_SER + 'ep6.jpg', off=(-0.8, 1)),
         dict(no=7, name='라스베이거스', lon=-115.14, lat=36.17, wrap=True, thumb=_SER + 'ep7.jpg', off=(1, -0.2)),
         dict(no=8, name='구룡성채', lon=114.19, lat=22.33, thumb=_SER + 'ep8.jpg', off=(1, -0.6))],
    next=dict(no=9, name='싱가포르', country='싱가포르', lon=103.82, lat=1.35, off=(-1, 1.7)))

LONG = [
  # 2026.12.1 Paul: 질문 사슬. 제목 질문 → 답이 다음 질문을 낳게, 장면 첫 줄은 앞 장면과 잇는 말로.
  # ── HOOK: 지난 편과 잇는 질문 → 공원 → 1989년의 덩어리 → 제목 질문(1회째)
  dict(chap='오프닝', loc='hongkong', title=True, shots=[('clip', '37760048', 0)], lines=[
    ('라스베이거스는 규칙이 만든 도시였죠.', None),
    ('그럼 규칙이 하나도 없는 땅엔, 어떤 도시가 생길까요?', None)]),
  dict(chap='오프닝', loc='kwc', attrib='사진 Abasaa · Public domain / Ian Lambot(1989) · CC BY-SA 4.0' + WC,
       shots=[('ge', CM + 'c11_park03.jpg', 1.0, 1.12, 0.0, 0.0), ('ge', CM + 'c03_aerial1989.jpg', 1.0, 1.18, 0.0, 0.0)], caption=dict(line=1, t1='1989', t2='공원이 되기 전'), lines=[
    ('1995년 12월 22일, 홍콩 구룡에 공원 하나가 문을 열었어요.', '천구백구십오년 십이월 이십이일, 홍콩 구룡에 공원 하나가 문을 열었어요.'),
    ('그 자리엔 8년 전, 3만 3천 명이 사는 동네가 있었어요.', '그 자리엔 팔 년 전, 삼만 삼천 명이 사는 동네가 있었어요.')]),
  dict(chap='오프닝', loc='kwc', attrib='공원 입구 청동 모형 · 사진 Archangelselect · CC BY-SA 3.0' + WC, shots=[('ge', FIT + 'c19_bronze.jpg', 1.0, 1.1, 0.0, 0.0)], lines=[
    ('그런데 땅은 2.6ha, 축구장 4개도 안 되는 넓이였어요.', '그런데 땅은 이 점 육 헥타르, 축구장 네 개도 안 되는 넓이였어요.'),
    ('이 좁은 땅에, 어떻게 3만 3천 명이 살았을까요?', '이 좁은 땅에, 어떻게 삼만 삼천 명이 살았을까요?')]),
  # ── CONTEXT: 질문을 키우는 정보만(얼마나 빽빽한가 → 어디인가 → 비행기 복선 → 위치)
  dict(chap='오프닝', chapter='01  얼마나 빽빽했을까', note='브동산 계산', shots=[('anim', 'card', dict(title='구룡성채, 1987년 조사',
      items=[('3만 3천 명', '인구', 0), ('2.6ha', '면적 · 축구장 4개 미만', 0), ('약 127만 명', '1㎢당 인구', 0), ('1만 5,432명', '서울 1㎢당 인구(2025)', 1)],
      src='인구·면적 1987년 홍콩 정부 조사(Wikipedia) · 서울 e-나라지표 · 1㎢당 인구는 브동산 계산'))], lines=[
    ('1㎢로 바꾸면 약 127만 명이 사는 셈이에요.', '일 제곱킬로미터로 바꾸면 약 백이십칠만 명이 사는 셈이에요.'),
    ('서울과 비교하면, 80배쯤 빽빽해요.', '서울과 비교하면, 팔십 배쯤 빽빽해요.')]),
  dict(chap='오프닝', chapter='02  어디에 있었을까', attrib=OSM, shots=[('anim', 'flight', dict(
      bounds=(106.0, 17.5, 131.0, 40.5), via=[], dest='hkg', dest_label='홍콩',
      side=dict(title=('인천 → 홍콩', 0), big=('약 4시간', 0), sub=('직항 3시간 50분 안팎', 0), sub2=('거리 약 2,070km', 0))))], lines=[
    ('이 동네가 있던 곳은 홍콩 구룡, 인천에서 직항으로 4시간쯤이에요.', '이 동네가 있던 곳은 홍콩 구룡, 인천에서 직항으로 네 시간쯤이에요.'),
    ('지금 비행기는 바다를 메운 새 공항에 내리지만,', None)]),
  dict(chap='오프닝', loc='hkg', attrib=MBA + ' · 사진 1962년 · Public domain' + WC,
       shots=[('ge', MB + 'm7_chek_lap_kok.jpg', 1.0, 1.15, 0.0, 0.0), ('ge', FIT + 'c16_lights1962.jpg', 1.0, 1.08, 0.0, 0.0)], caption=dict(line=1, t1='1962', t2='지붕 위 착륙 유도등'), lines=[
    ('1998년까지는 시내 한가운데, 카이탁 공항에 내렸어요.', '천구백구십팔년까지는 시내 한가운데, 카이탁 공항에 내렸어요.'),
    ('그때 비행기는, 이 동네 바로 위로 내려앉았어요.', None)]),
  dict(chap='오프닝', chapter='03  성채는 어디에 있었을까', attrib=OSM, note=SELF, shots=[KOWLOON], lines=[
    ('그 동네, 구룡성채는 구룡반도 북쪽 사자산 아래 기슭에 있었어요.', None),
    ('앞바다를 메운 카이탁 활주로가, 이 이야기의 마지막 열쇠예요.', None)]),
  dict(chap='오프닝', loc='lionrock', attrib=PEX, shots=[('clip', '5349089', 2)], lines=[
    ('그런데 영국이 다스리던 홍콩 한가운데, 왜 이런 동네가 생겼을까요?', None),
    ('시작은 1847년, 청나라가 쌓은 작은 돌성이에요.', '시작은 천팔백사십칠년, 청나라가 쌓은 작은 돌성이에요.')]),
  # ── ORIGIN: 성 → (왜 이 성만 빠졌나) → 조약 → (성벽은 어디로?) → 1899 · 1942
  dict(chap='1  왜 이 땅만 빠졌을까', chapter='1 / 6  왜 이 땅만 빠졌을까', here=0, loc='kwc', attrib='홍콩역사박물관 모형 · 사진 Ceeseven · CC BY-SA 3.0' + WC,
       shots=[('ge', CM + 'c04_earlymodel.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=1, t1='1847', t2='청나라가 쌓은 돌성'), lines=[
    ('그때 홍콩섬을 영국에 내준 청나라는,', None),
    ('바다 건너 맞은편 구룡에 돌로 성을 쌓았어요.', None)]),
  dict(chap='1  왜 이 땅만 빠졌을까', here=0, loc='kwc', attrib='사진 1898년 · Public domain' + WC, shots=[('ge', FIT + 'c01_1898.jpg', 1.0, 1.08, 0.0, 0.0)],
       caption=dict(line=0, t1='1898', t2='이 성만 빠진 조약'), lines=[
    ('그리고 1898년, 영국은 홍콩 북쪽 땅을 99년 동안 빌렸어요.', '그리고 천팔백구십팔년, 영국은 홍콩 북쪽 땅을 구십구 년 동안 빌렸어요.'),
    ('그런데 그 조약은, 이 성만 빼놓았어요. 청나라 관리가 계속 다스린다는 조건이었죠.', None),
    ('그때 성 안엔 군인과 주민 700명쯤이 있었어요.', '그때 성 안엔 군인과 주민 칠백 명쯤이 있었어요.')]),
  dict(chap='1  왜 이 땅만 빠졌을까', here=0, loc='southgate', attrib='남문 터 · 사진 Cathouse116 · CC BY-SA 3.0' + WC, shots=[('ge', CM + 'c09_southgate.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그래서 이 성은, 영국 땅 한가운데 남은 청나라 땅이 됐어요.', None),
    ('그런데 지금 이곳엔 성벽이 없어요. 성벽은 어디로 갔을까요?', None)]),
  dict(chap='2  성벽은 어디로 갔을까', chapter='2 / 6  성벽은 어디로 갔을까', here=0, loc='kwc', attrib='사진 Abasaa · Public domain' + WC,
       shots=[('ge', CM + 'c10_park01.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=1, t1='1899', t2='청나라 관리가 물러난 해'), lines=[
    ('먼저 1899년, 영국군이 성에 들어왔고 청나라 관리들은 물러났어요.', '먼저 천팔백구십구년, 영국군이 성에 들어왔고 청나라 관리들은 물러났어요.'),
    ('하지만 중국은 끝까지, 이 땅은 중국 땅이라고 했죠.', None)]),
  dict(chap='2  성벽은 어디로 갔을까', here=0, loc='kwc', attrib=MBA, shots=[('ge', MB + 'm2_kwcp_tilt.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그래서 영국도 중국도 다스리지 않는 땅이 됐고, 성 안은 점점 비어 갔어요.', None),
    ('1940년쯤엔 관청과 학교, 집 한 채만 남았다고 해요.', '천구백사십년쯤엔 관청과 학교, 집 한 채만 남았다고 해요.')]),
  dict(chap='2  성벽은 어디로 갔을까', here=1, loc='runway_mid', attrib=MBA, shots=[('ge', MB + 'm3_kaitak_runway.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=1, t1='1942', t2='성벽 돌 → 카이탁 활주로'), lines=[
    ('그리고 일본군이 홍콩을 점령했을 때, 성벽을 허물었어요.', None),
    ('그 돌로, 근처 카이탁 공항의 활주로를 넓혔죠.', None)]),
  dict(chap='2  성벽은 어디로 갔을까', here=1, loc='runway_mid', attrib=PEX, shots=[('clip', '10709521', 2)], lines=[
    ('그렇게 성벽은 사라졌지만, 땅의 주인은 여전히 정해지지 않았어요.', None),
    ('그리고 전쟁이 끝나자, 이 빈 땅으로 사람들이 몰려왔어요.', None),
    ('그럼 영국은, 왜 이들을 내보내지 못했을까요?', None)]),
  # ── 숨은 비밀 1: 손댈 수 없는 땅(1948 광저우 → 1963 베이징) → 허가 없이 올린 건물
  dict(chap='3  영국은 왜 손을 못 댔을까', chapter='3 / 6  영국은 왜 손을 못 댔을까', attrib='Natural Earth · ' + OSM, note=SELF, shots=[CANTON], lines=[
    ('답은 1948년 1월에 나와요. 홍콩 정부가 성 안 판잣집을 헐자,', '답은 천구백사십팔년 일월에 나와요. 홍콩 정부가 성 안 판잣집을 헐자,'),
    ('130km 떨어진 광저우에서, 시위대가 영국 영사관에 불을 질렀어요.', '백삼십 킬로미터 떨어진 광저우에서, 시위대가 영국 영사관에 불을 질렀어요.')]),
  dict(chap='3  영국은 왜 손을 못 댔을까', note='영국 의회 기록(1948) · 미국 국무부 외교문서(FRUS 1948)', shots=[('anim', 'card', dict(title='1948년 1월, 열하루',
      items=[('1월 5일', '성 안 판잣집 철거', 0), ('1월 12일', '경찰과 주민 충돌', 0), ('1월 16일', '광저우 영국 영사관 불탐', 0)],
      src='Hansard 1948.1.20·3.4 · FRUS 1948 Vol.VII'))], lines=[
    ('철거 열하루 만에, 일이 국경 너머로 번진 거예요.', None)]),
  dict(chap='3  영국은 왜 손을 못 댔을까', here=0, loc='kwc', attrib='사진 Paul Rudolph(1960~1980년) · Public domain(미국 의회도서관)' + WC,
       shots=[('ge', CM + 'c02_rudolph.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='1963', t2='또 멈춘 철거'), lines=[
    ('그러다 1963년에 다시 헐려고 하자, 이번엔 베이징이 공식 항의했어요.', '그러다 천구백육십삼년에 다시 헐려고 하자, 이번엔 베이징이 공식 항의했어요.'),
    ('계획은 또 멈췄죠. 누구도 손댈 수 없는 땅이 된 거예요.', None)]),
  dict(chap='3  영국은 왜 손을 못 댔을까', here=0, loc='kwc', attrib='1980년대 건물·골목 지도 · 사진 Lord Jaraxxus · CC BY-SA 4.0' + WC,
       shots=[('ge', CM + 'c05_streetmap.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그래서 집은 허가 없이 지어졌어요. 빈 땅에 짓고, 땅이 다 차자 집 위에 또 올렸죠.', None),
    ('그런데 이상해요. 막는 규칙이 없는데, 건물 높이는 왜 다 비슷했을까요?', None)]),
  # ── 숨은 비밀 2: 14층 → 처음에 깔아 둔 비행기(복선 회수)
  dict(chap='4  왜 모두 14층에서 멈췄을까', chapter='4 / 6  왜 모두 14층에서 멈췄을까', shots=[('anim', 'stack', dict(title='구룡성채 건물 높이', floors=14,
      segs=[(1, 9, '처음엔 낮던 집', 'ink'), (10, 14, '1960~70년대에 올라간 층', 'brass')], label_at=[0, 0]))], lines=[
    ('1960~70년대, 건물은 빠르게 올라가 10층을 넘겼어요.', '천구백육십 년대에서 칠십 년대, 건물은 빠르게 올라가 십 층을 넘겼어요.'),
    ('그런데 모두 13~14층 언저리에서 멈췄어요.', '그런데 모두 십삼, 십사 층 언저리에서 멈췄어요.')]),
  dict(chap='4  왜 모두 14층에서 멈췄을까', attrib=OSM, note=SELF, shots=[APPROACH], lines=[
    ('답은 처음에 본 비행기예요. 성채 남쪽 약 800m에 카이탁 활주로 끝이 있었거든요.', '답은 처음에 본 비행기예요. 성채 남쪽 약 팔백 미터에 카이탁 활주로 끝이 있었거든요.'),
    ('착륙하는 비행기는, 바로 이 동네 위를 낮게 지나갔어요.', None)]),
  dict(chap='4  왜 모두 14층에서 멈췄을까', here=3, loc='checker', attrib='사진 Ubahnverleih(2023) · CC0' + WC, shots=[('ge', CM + 'c13_checker.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='체커보드 언덕', t2='착륙 직전 방향을 트는 표지'), lines=[
    ('그때 조종사들은 성채 서쪽, 이 바둑판 무늬 언덕을 보고 오른쪽으로 크게 꺾어 활주로에 맞췄어요.', None)]),
  dict(chap='4  왜 모두 14층에서 멈췄을까', here=3, loc='kwc', attrib='사진 Ywchow · Public domain' + WC,
       shots=[('ge', FIT + 'c15_cxfinal.jpg', 1.0, 1.08, 0.0, 0.0), ('ge', FIT + 'c14_cx747.jpg', 1.0, 1.08, 0.0, 0.0)], lines=[
    ('그러니 비행기 길보다 높이 지을 수는 없었죠.', None),
    ('아무 규칙도 없던 이 동네에, 남은 규칙은 딱 하나. 하늘 길이었어요.', None)]),
  dict(chap='4  왜 모두 14층에서 멈췄을까', loc='kaitak', attrib='사진 Gary Watt(1997) · GFDL 1.2' + WC, shots=[('ge', FIT + 'c17_cx_hif.jpg', 1.0, 1.1, 0.0, 0.0)], lines=[
    ('규칙이 하나뿐이니, 건물은 그 높이까지 꽉 차올랐어요.', None),
    ('그렇게 3만 3천 명이, 이 좁은 땅에 층층이 쌓였죠.', '그렇게 삼만 삼천 명이, 이 좁은 땅에 층층이 쌓였죠.'),
    ('그럼 100년 가까이 다툰 이 땅은, 어떻게 끝났을까요?', '그럼 백 년 가까이 다툰 이 땅은, 어떻게 끝났을까요?')]),
  # ── 반전: 이 땅을 두고 두 나라가 처음 함께 내린 결정은 철거
  dict(chap='반전  100년 다툼의 끝은', chapter='반전  100년 다툼의 끝은', loc='hongkong', attrib=PEX, shots=[('clip', '4463746', 1)], lines=[
    ('1984년, 영국과 중국은 홍콩을 1997년에 돌려주기로 합의했어요.', '천구백팔십사년, 영국과 중국은 홍콩을 천구백구십칠년에 돌려주기로 합의했어요.'),
    ('그리고 1987년 1월 14일, 두 정부가 함께 발표했죠. 구룡성채를 허문다고요.', '그리고 천구백팔십칠년 일월 십사일, 두 정부가 함께 발표했죠. 구룡성채를 허문다고요.')]),
  dict(chap='반전  100년 다툼의 끝은', shots=[('anim', 'card', dict(title='두 정부가 함께 내린 결정',
      items=[('1987.1.14', '철거 발표', 0), ('27억', '홍콩달러 · 주민 보상', 1), ('1993~94', '철거(1993.3~1994.4)', 1), ('1995.12.22', '공원 개장', 1)],
      src='Wikipedia · 홍콩 강체문화서비스처(LCSD) · South China Morning Post'))], lines=[
    ('이 땅을 두고 두 나라가 처음 함께 내린 결정이, 철거였던 거예요.', None),
    ('주민 보상에 27억 홍콩달러를 들였고, 1993년 3월부터 1년 남짓 걸려 허물었어요.', '주민 보상에 이십칠억 홍콩달러를 들였고, 천구백구십삼년 삼월부터 일 년 남짓 걸려 허물었어요.')]),
  dict(chap='반전  100년 다툼의 끝은', here=0, loc='yamen', attrib='옛 관청 건물 · 사진 2025년 · CC0' + WC, shots=[('ge', CM + 'c23_park2025.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그 자리엔 1995년 공원이 들어섰고, 옛 관청 건물과 남문 터만 남았어요.', '그 자리엔 천구백구십오년 공원이 들어섰고, 옛 관청 건물과 남문 터만 남았어요.'),
    ('그리고 3년 뒤, 카이탁 공항도 문을 닫았죠.', '그리고 삼 년 뒤, 카이탁 공항도 문을 닫았죠.')]),
  dict(chap='반전  100년 다툼의 끝은', loc='runway_mid', attrib=MBA, shots=[('ge', MB + 'm4_kwc_to_kaitak.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('하늘 길이 사라지자, 이 일대의 높이 제한도 풀렸어요.', None),
    ('지금 옛 활주로 자리엔, 새 아파트와 경기장이 들어섰어요.', None)]),
  # ── INSIGHT: 다녀온 곳 다시 보기 → 제목 질문의 답 → 한국과 연결 → 질문 → 다음 편(싱가포르)
  dict(chap='마무리', chapter='마무리  구룡성채가 남긴 답', attrib=OSM, note=SELF, shots=[('anim', 'recap', dict(bounds=(114.150, 22.296, 114.232, 22.352), stops=STOPS, far=[2],
      layers=[dict(g='runway', color='soft', width=1.0, alpha=0.7, fill=0.5), dict(g='kwc', color='brass', width=1.6, alpha=0.9, fill=0.5)],
      offsets={1: (1, -0.9), 2: (1, 0.9), 3: (1, 0.9), 4: (-1, -0.9)},
      side=dict(title=('구룡성채를 만든 것', 0), big=('네 곳', 0), sub=('성채 자리 → 체커보드 언덕', 0))))], lines=[
    ('이제 처음 질문으로 돌아가 볼게요.', None),
    ('조약이 빼놓은 땅, 활주로가 된 성벽, 불탄 영사관, 그리고 바둑판 언덕.', None)]),
  dict(chap='마무리', loc='hongkong', attrib=PEX, shots=[('clip', '4355373', 2), ('clip', '7009175', 3)], lines=[
    ('결국 축구장 4개도 안 되는 땅에 3만 3천 명이 산 건, 막는 규칙은 없고 하늘 길 하나만 높이를 정했기 때문이에요.', '결국 축구장 네 개도 안 되는 땅에 삼만 삼천 명이 산 건, 막는 규칙은 없고 하늘 길 하나만 높이를 정했기 때문이에요.'),
    ('규칙이 사라져도 도시는 비지 않아요. 남은 규칙 하나를 따라, 끝까지 빽빽해질 뿐이죠.', None)]),
  dict(chap='마무리', loc='hongkong', attrib=PEX, shots=[('clip', '9090266', 2)], lines=[
    ('우리도 마찬가지예요. 한국 아파트의 높이와 동 사이 간격도, 규칙이 정하죠.', None),
    ('규칙이 하나도 없다면, 우리 동네는 몇 층까지 올라갔을까요?', None)]),
  dict(chap='마무리', end=True, attrib='Natural Earth', note=SELF, shots=[('anim', 'series', SERIES)], lines=[
    ('브동산 세계 도시 이야기는 호치민에서 시작해 라스베이거스를 지나, 여덟 번째 도시 구룡성채까지 왔어요.', None),
    ('다음 도시는, 이번엔 반대로 나라가 집을 지어 주는 곳. 싱가포르예요.', None)]),
]

# ───────── 쇼츠 3편 (1080×1920, 30~60초, 각각 혼자 봐도 이해되게). hl = 자막에서 황동색으로 칠할 말
S1 = [   # A: 서울보다 80배 빽빽했던 동네
  dict(tag='구룡성채 · 1989년', attrib='사진 Ian Lambot · CC BY-SA 4.0', loc='kwc', shots=[('ge', FITS + 'c03_aerial1989.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('홍콩에, 서울보다 80배 빽빽한 동네가 있었어요.', '홍콩에, 서울보다 팔십 배 빽빽한 동네가 있었어요.', '80배')]),
  dict(tag='2.6ha', attrib='청동 모형 · 사진 Archangelselect · CC BY-SA 3.0', loc='kwc', shots=[('ge', FITS + 'c19_bronze.jpg', 1.0, 1.25, 0.0, 0.0)],
       bubble=dict(line=0, t1='2.6ha', t2='축구장 4개도 안 되는 땅'), lines=[
      ('축구장 4개도 안 되는 땅에, 3만 3천 명이 살았죠.', '축구장 네 개도 안 되는 땅에, 삼만 삼천 명이 살았죠.', '3만 3천 명')]),
  dict(tag='1㎢당 인구', loc='kwc', shots=[('anim', 'card', dict(title='1㎢당 인구', items=[('약 127만 명', '구룡성채(1987)', 0), ('1만 5,432명', '서울(2025)', 0)],
       src='Wikipedia · e-나라지표 · 브동산 계산'))], lines=[
      ('1㎢로 치면 약 127만 명. 서울은 1만 5천 명쯤이에요.', '일 제곱킬로미터로 치면 약 백이십칠만 명. 서울은 만 오천 명쯤이에요.', '127만 명')]),
  dict(tag='허가 없는 건물', attrib='1980년대 지도 · Lord Jaraxxus · CC BY-SA 4.0', loc='kwc', shots=[('ge', FITS + 'c05_streetmap.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('누구도 다스리지 않는 땅이라, 허가 없이 집 위에 집을 올렸어요.', None, '허가 없이')]),
  dict(tag='1960~70년대', attrib='사진 Paul Rudolph · Public domain', loc='kwc', shots=[('ge', FITS + 'c02_rudolph.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('건물 350채쯤이 서로 붙어, 하나의 덩어리가 됐죠.', '건물 삼백오십 채쯤이 서로 붙어, 하나의 덩어리가 됐죠.', '350채')]),
  dict(tag='1995년 · 공원', attrib='사진 Abasaa · Public domain', loc='kwc', shots=[('ge', FITS + 'c11_park03.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('지금 그 자리는, 조용한 공원이 됐어요.', None, '공원')]),
  dict(tag='홍콩', loc='hongkong', end=True, shots=[('clip', '37760048', 3)], lines=[('규칙 없는 땅이 어떻게 자랐는지, 본편에서 이어져요.', None, '본편')]),
]
S2 = [   # B: 이 동네 건물이 모두 14층에서 멈춘 이유
  dict(tag='구룡성채', attrib='사진 Paul Rudolph · Public domain', loc='kwc', shots=[('ge', FITS + 'c02_rudolph.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('홍콩 구룡성채의 건물은 허가 없이 지었는데도,', None, '허가 없이'), ('모두 13~14층에서 멈췄어요.', '모두 십삼, 십사 층에서 멈췄어요.', '14층')]),
  dict(tag='카이탁 공항', loc='kwc', shots=[('anim', 'map', dict(APPROACH[2], side=dict(title=('성채 → 활주로 끝', 0), big=('약 800m', 0), sub=('착륙하는 비행기 길', 0))))], lines=[
      ('남쪽 약 800m에, 카이탁 공항 활주로가 있었거든요.', '남쪽 약 팔백 미터에, 카이탁 공항 활주로가 있었거든요.', '800m')]),
  dict(tag='체커보드 언덕', attrib='사진 Ubahnverleih · CC0', loc='checker', shots=[('ge', FITS + 'c13_checker.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('비행기는 이 언덕을 보고 꺾어, 동네 위를 낮게 지나 내려앉았죠.', None, '언덕')]),
  dict(tag='착륙하는 747', attrib='사진 Ywchow · Public domain', loc='kwc', shots=[('ge', FITS + 'c15_cxfinal.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
      ('비행기 길보다 높이 지을 순 없으니,', None, '비행기 길')]),
  dict(tag='하늘 길', attrib='사진 Ywchow · Public domain', loc='kwc', shots=[('ge', FITS + 'c14_cx747.jpg', 1.0, 1.2, 0.0, 0.0)],
       sticker=dict(line=0, delay=0.8, t1='남은 규칙 하나', t2='하늘 길'), lines=[
      ('규칙 없는 동네에 남은 규칙은 딱 하나, 하늘 길이었어요.', None, '하늘 길')]),
  dict(tag='옛 카이탁 활주로', attrib=MBA, loc='runway_mid', shots=[('ge', MB + 'm3_kaitak_runway.jpg', 1.0, 1.35, 0.0, 0.0)], lines=[
      ('1998년 공항이 문을 닫자, 이 일대 높이 제한도 풀렸어요.', '천구백구십팔년 공항이 문을 닫자, 이 일대 높이 제한도 풀렸어요.', '1998년')]),
  dict(tag='홍콩', loc='hongkong', end=True, shots=[('clip', '4355301', 3)], lines=[('하늘 길이 만든 동네 이야기, 본편에서 이어져요.', None, '본편')]),
]
S3 = [   # C: 100년 다툰 두 나라가 처음 합의한 일
  dict(tag='1898년', attrib='사진 1898년 · Public domain', loc='kwc', shots=[('ge', FITS + 'c01_1898.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
      ('1898년, 영국은 홍콩 북쪽 땅을 빌리면서 이 성만 빼놓았어요.', '천팔백구십팔년, 영국은 홍콩 북쪽 땅을 빌리면서 이 성만 빼놓았어요.', '이 성만')]),
  dict(tag='남문 터', attrib='사진 Cathouse116 · CC BY-SA 3.0', loc='southgate', shots=[('ge', FITS + 'c09_southgate.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('그 뒤 100년 가까이, 누구 땅인지 정해지지 않았죠.', '그 뒤 백 년 가까이, 누구 땅인지 정해지지 않았죠.', '100년')]),
  dict(tag='1948년 1월', loc='kwc', shots=[('anim', 'map', dict(CANTON[2], side=dict(title=('1948년 1월', 0), big=('130km', 0), sub=('광저우 영국 영사관이 불탔어요', 0))))], lines=[
      ('1948년 판잣집을 헐자, 광저우의 영국 영사관이 불탔고,', '천구백사십팔년 판잣집을 헐자, 광저우의 영국 영사관이 불탔고,', '영사관')]),
  dict(tag='1963년', attrib='사진 Paul Rudolph · Public domain', loc='kwc', shots=[('ge', FITS + 'c02_rudolph.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('1963년엔 베이징의 항의로 또 멈췄어요.', '천구백육십삼년엔 베이징의 항의로 또 멈췄어요.', '1963년')]),
  dict(tag='1987년 1월 14일', attrib='청동 모형 · 사진 Archangelselect · CC BY-SA 3.0', loc='kwc', shots=[('ge', FITS + 'c19_bronze.jpg', 1.0, 1.25, 0.0, 0.0)],
       bubble=dict(line=0, t1='1987.1.14', t2='두 정부의 공동 발표'), lines=[
      ('그러다 1987년, 두 정부가 함께 발표했어요. 허문다고요.', '그러다 천구백팔십칠년, 두 정부가 함께 발표했어요. 허문다고요.', '허문다고요')]),
  dict(tag='구룡성채 공원', attrib='사진 2025년 · CC0', loc='yamen', shots=[('ge', FITS + 'c23_park2025.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('이 땅을 두고 처음 함께 내린 결정이, 철거였던 거예요.', None, '철거')]),
  dict(tag='홍콩', loc='hongkong', end=True, shots=[('clip', '2856781', 3)], lines=[('100년 다툰 땅의 이야기, 본편에서 이어져요.', '백 년 다툰 땅의 이야기, 본편에서 이어져요.', '본편')]),
]

TAGS = ['구룡성채', '홍콩', '세계 도시 이야기', '도시의 비밀', '카이탁 공항', '구룡', '체커보드 언덕', '인구 밀도', '중영 공동선언', '도시 구조',
        '구룡성채 공원', '홍콩 역사', '도시이야기', '브동산']

# 설명란·글에 쓰는 숫자 출처
SOURCES = [
    ('Wikipedia, Kowloon Walled City — 1847년 성벽 완공, 1898년 조약에서 제외(당시 약 700명), 1987년 조사 2.6ha에 3만 3천 명, 13~14층 높이 제한(카이탁 착륙 길), 1987년 철거 결정, 보상 27억 홍콩달러, 1993년 3월~1994년 4월 철거', 'https://en.wikipedia.org/wiki/Kowloon_Walled_City'),
    ('Wikipedia(2021년 판, Wayback Machine) — 1940년엔 관청·학교·집 한 채만 남음, 카이탁 공항은 성채 남쪽 0.8km', 'https://webcf.waybackmachine.org/web/20211018210359/https://en.wikipedia.org/wiki/Kowloon_Walled_City'),
    ('홍콩 강체문화서비스처(LCSD), 구룡성채 공원 역사 — 1898년 신계 99년 조차 뒤에도 청 관리 주둔, 1899년 영국군이 들어와 청 관리·군인을 내보냄, 1995년 12월 22일 공원 개장', 'https://www.lcsd.gov.hk/en/parks/kwcp/historical.html'),
    ('Wikipedia, Kowloon Walled City Park — 공원 넓이 3.10ha, 1995년 12월 22일 개장', 'https://en.wikipedia.org/wiki/Kowloon_Walled_City_Park'),
    ('홍콩 메모리(Hong Kong Memory) — 1898년 성 안 군인 500여 명·주민 200명', 'https://www.hkmemory.org/kowloonwalk/klnwalk_en/forword2.html'),
    ('中國文化研究院(chiculture) — 1847년 청나라가 구룡에 돌성을 쌓음, 1899년 영국군이 청 관리·군인을 내보냄', 'https://chiculture.org.hk/en/photo-story/1202'),
    ('Wikipedia, Kai Tak Airport — 1942년 일본군이 카이탁을 넓히며 구룡성채 성벽을 허물어 재료로 씀, 활주로 13/31(진북 134°), 1998년 7월 6일 폐쇄, 13번 활주로 착륙 때 체커보드 언덕을 보고 오른쪽으로 47° 꺾음', 'https://en.wikipedia.org/wiki/Kai_Tak_Airport'),
    ('영국 하원 기록(Hansard) 1948.1.20 — 광저우 군중이 구룡성채 퇴거 소식에 영국 영사관을 약탈·방화', 'https://api.parliament.uk/historic-hansard/commons/1948/jan/20/china-anti-british-demonstration'),
    ('영국 하원 서면 답변(Hansard) 1948.3.4 — 1월 5일 판잣집 54채 철거, 1월 12일 경찰과 충돌', 'https://api.parliament.uk/historic-hansard/written-answers/1948/mar/04/disorders-kowloon'),
    ('미국 국무부 외교문서 FRUS 1948 Vol.VII — 1948년 1월 16일 광저우 사몐섬 영국 영사관 사건', 'https://history.state.gov/historicaldocuments/frus1948v07/d27'),
    ('영국 식민성 기록 CO129(HK in Texts) — 1963년 1월 홍콩 정부의 철거 움직임에 중국 정부가 공식 항의', 'https://hkintexts.histsyn.com/page/1325167'),
    ('City of Darkness(Greg Girard·Ian Lambot) — 1947년·1963년 철거 시도가 두 번 다 막힘', 'https://cityofdarkness.co.uk/?p=791'),
    ('South China Morning Post — 1987년 1월 15일 철거 확정 보도, 1993년 3월 23일 철거 시작', 'https://www.scmp.com/magazines/post-magazine/short-reads/article/2127786/when-death-knell-sounded-kowloon-walled-city'),
    ('South China Morning Post — 카이탁 공항이 문을 닫으며 주변 높이 제한이 풀림', 'https://www.scmp.com/article/355453/skys-limit-strict-former-restrictions-go-kai-tak-airport'),
    ('e-나라지표, 지역별 인구 및 인구밀도 — 2025년 서울 인구 934만 명, 1㎢당 15,432명', 'https://www.index.go.kr/unity/potal/main/EachDtlPageDetail.do?idx_cd=1007'),
    ('KAYAK — 인천→홍콩 직항 3시간 50분 안팎', 'https://www.kayak.co.kr/항공권/서울-인천국제공항-ICN/홍콩국제공항-HKG'),
]
