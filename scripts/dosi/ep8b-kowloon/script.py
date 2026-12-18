import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.008 구룡성채 — 다시 만든 판(2026.12.18 Paul 새 형식 첫 적용)
'질문 하나를 들고 한 동네를 걷는다. 답을 하나 찾을 때마다 더 깊은 질문이 나온다.'
질문: 법이 닿지 않던 동네, 건물은 왜 14층에서 딱 멈췄을까?
  답 1(공원 남쪽 하늘): 800m 앞 카이탁 공항 — 비행기 길
  답 2(남쪽 옛 활주로 쪽으로): 다른 건 다 눈감아도 높이만은 정부가 단속 — 이 선을 넘으면 정부가 들어온다
  답 3(다시 공원 안 옛 관청): 수도관 8개·우편·주민회 — 법 대신 '말 없는 약속'으로 돌아간 동네, 14층은 그 약속이 보이는 선
  반전: 1987 철거 결정 → 1994 성채 사라짐 → 1998 공항도 떠남 / 처음 자리로 돌아와 빈 하늘 → 김포공항 옆 강서구(13층 수준)
새 형식: 장 번호 카드·서울 면적 비교·인천 항로·세계지도 여정 없음. 위 띠 왼쪽에 '지금 붙든 질문'이 계속 뜬다. 숫자는 장면당 하나. 4분 안팎.
shot: ('clip', pexels_id, start) | ('ge', 이미지, 시작배율, 끝배율, 가로이동, 세로이동) | ('anim', name, {opts})
"""
PH = '/home/claude/media/photos_kw/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_kw/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (114.160, 22.300, 114.232, 22.348)
STOPS = [('kwc', '성채 자리(지금 공원)'), ('runway_mid', '옛 카이탁 활주로'), ('yamen', '공원 안 옛 관청')]
Q0 = '질문  법 없는 동네, 왜 14층에서 멈췄을까'
Q1 = '답 1  비행기 길'
Q2 = '질문 2  왜 이 선 하나만은 지켰을까'
Q3 = '질문 3  정부는 정말 손을 놓았을까'
Q4 = '반전  선을 그은 것도, 지킨 것도'
Q5 = '다시 처음 자리'

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,   # 위 띠 '지금 붙든 질문'을 크게(2026.12.18)
    question_key='14층',
    story=['법이 닿지 않던 동네, 건물은 왜 14층에서 딱 멈췄을까?',
           '→ 답 1: 남쪽 800m 카이탁 공항, 비행기가 지붕 위로 내려앉았다 → 그런데 허가도 없이 짓던 동네가 왜 이 선 하나만 지켰을까?',
           '→ 답 2: 다른 건 눈감아도 높이만은 정부가 비행 안전을 이유로 단속했다 — 이 선을 넘으면 정부가 들어올 명분이 된다 → 그럼 정부는 정말 손을 놓고 있었을까?',
           '→ 답 3: 수도관 8개·우편, 주민회(1963) — 법 대신 말 없는 약속으로 돌아간 동네, 14층은 그 약속이 보이는 선',
           '→ 반전: 1987 두 정부 철거 발표, 1994 성채 사라짐, 1998 공항도 떠남 — 선을 그은 것도 지킨 것도 함께 사라졌다',
           '답: 14층은 비행기만이 아니라 서로 넘지 않기로 한 선 — 서울 강서구도 김포공항 때문에 13층 수준으로 묶여 왔다'],
    no=8, city='구룡성채', country='홍콩', slug='kowloon-walled-city', key='kw', series_id='CITY-008-KOWLOON',
    title='법 없는 동네, 건물은 왜 14층에서 멈췄을까', subtitle='구룡성채를 걸으며 찾은 세 겹의 답',
    yt_title='법 없는 동네, 건물은 왜 14층에서 멈췄을까 | 구룡성채(홍콩) · 세계 도시 이야기',
    title_options=['법 없는 동네, 건물은 왜 14층에서 멈췄을까 (추천)', '허가 없이 쌓은 동네가 지킨 단 하나의 선', '이 선을 넘으면 정부가 들어온다',
                   '법이 없던 동네의 진짜 규칙', '구룡성채가 14층에서 멈춘 세 가지 이유'],
    shorts={'S1': ('법 없는 동네,', '왜 다 14층?'), 'S2': ('이 선을 넘으면', '생기는 일'), 'S3': ('법이 없던 동네의', '진짜 규칙')},
    shorts_title={'S1': '법 없는 동네, 건물은 왜 다 14층에서 멈췄을까 | 구룡성채(홍콩) · 세계 도시 이야기',
                  'S2': '허가 없이 쌓은 동네가 지킨 단 하나의 선 | 구룡성채(홍콩) · 세계 도시 이야기',
                  'S3': '법이 없던 동네의 진짜 규칙 | 구룡성채(홍콩) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_kw/', geo='/home/claude/brond/scripts/dosi/ep8-kowloon/geo.json',
    work='/home/claude/work/ep8n/', center=(114.19, 22.33),
    stops=STOPS, minimap_bounds=MM, minimap_outline=['kwc', 'runway'], minimap_layers=['kwc', 'runway'], minimap_rivers=[],
    names={'LONG': 'kowloon-walled-city-14f-youtube', 'S1': 'kowloon-walled-city-14f-shorts-1', 'S2': 'kowloon-walled-city-14f-shorts-2', 'S3': 'kowloon-walled-city-14f-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(Ian Lambot · Paul Rudolph · Ywchow 외)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/kowloon-walled-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)',
                   '위성 사진 © Mapbox © Maxar',
                   'Ian Lambot, 「Kowloon Walled City - 1989 Aerial」 · CC BY-SA 4.0 · https://commons.wikimedia.org/wiki/File:Kowloon_Walled_City_-_1989_Aerial.jpg',
                   'Paul Rudolph(1960~1980년), 「Kowloon Walled City, Kowloon, China」 · Public domain(미국 의회도서관) · https://commons.wikimedia.org/wiki/File:Kowloon_Walled_City,_Kowloon,_China_(Cropped).tif',
                   '「Kowloon-Walled-City-1898」(1898년) · Public domain · https://commons.wikimedia.org/wiki/File:Kowloon-Walled-City-1898.jpg',
                   'Archangelselect, 「Kowloon Walled City Statue」(공원 입구 청동 모형) · CC BY-SA 3.0 · https://commons.wikimedia.org/wiki/File:Kowloon_Walled_City_Statue.jpg',
                   'Lord Jaraxxus, 「Streets in Kowloon Walled City」(1980년대 건물·골목 지도) · CC BY-SA 4.0 · https://commons.wikimedia.org/wiki/File:Streets_in_Kowloon_Walled_City.jpg',
                   'Cathouse116, 「Remnants of the South Gate of Kowloon Walled City in Hong Kong」 · CC BY-SA 3.0 · https://commons.wikimedia.org/wiki/File:Remnants_of_the_South_Gate_of_Kowloon_Walled_City_in_Hong_Kong.jpg',
                   'Abasaa, 「Kowloon Walled City Park 01·03」 · Public domain · https://commons.wikimedia.org/wiki/File:Kowloon_Walled_City_Park_03.JPG',
                   '姒姓賢寧, 「Kowloon Walled City Park in October 2025」(옛 관청 건물) · CC0 · https://commons.wikimedia.org/wiki/File:Kowloon_Walled_City_Park_in_October_2025.jpg',
                   'Ubahnverleih, 「Checkerboard Hill from Kowloon Walled City Park (2023)」 · CC0 · https://commons.wikimedia.org/wiki/File:Checkerboard_Hill_from_Kowloon_Walled_City_Park_(2023).jpg',
                   'Ywchow, 「A CX Final Approach to KaiTak」·「KaiTak CX Boeing 747 Final Approach」 · Public domain · https://commons.wikimedia.org/wiki/File:A_CX_Final_Approach_to_KaiTak.jpg',
                   'Gary Watt(1997), 「Cathay Pacific Airways Boeing 747-267B B-HIF」 · GFDL 1.2 · https://commons.wikimedia.org/wiki/File:Cathay_Pacific_Airways_Boeing_747-267B_B-HIF.jpg',
                   '「Approach Lights of Kai Tak Airport, 1960s」(1962년) · Public domain · https://commons.wikimedia.org/wiki/File:%E4%B9%9D%E9%BE%8D%E5%9F%8E_Kowloon_City_%E5%95%9F%E5%BE%B7%E6%A9%9F%E5%A0%B4%E9%80%B2%E8%BF%91%E7%87%88_Approach_Lights_of_Kai_Tak_Airport,_1960s.jpg'],
    yt_intro='허가도 없이 집 위에 집을 쌓던 홍콩 구룡성채. 그런데 이상하게 모든 건물이 13~14층에서 멈췄어요. 공원이 된 성채 자리에서 남쪽 옛 카이탁 공항까지 걸으며, 이 질문의 답을 세 겹으로 따라가 봤어요 — 비행기 길, 정부가 끝까지 지킨 단 하나의 단속, 그리고 법 대신 동네를 굴린 말 없는 약속.',
    shorts_desc={'S1': '허가 없이 짓던 홍콩 구룡성채의 건물은 모두 13~14층에서 멈췄어요. 남쪽 약 800m에 카이탁 공항이 있어, 착륙하는 비행기가 동네 위를 낮게 지났거든요.\n출처: Wikipedia(Kowloon Walled City), University of Hong Kong 논문',
                 'S2': '구룡성채에서 꾸준히 지켜진 규칙은 공항 높이 제한 하나였어요. 홍콩 정부는 다른 건 손대기 어려웠지만 높이만은 비행 안전을 이유로 엄하게 단속했고, 이 선을 넘으면 정부가 들어올 명분이 됐어요.\n출처: Metropolis Magazine, University of Hong Kong 논문',
                 'S3': '구룡성채는 법이 없던 동네로 알려졌지만, 정부는 공용 수도관 8개로 물을 대고 우편을 배달했어요. 1963년 철거에 맞서 만든 주민 모임은 주민회가 돼 정부와 이야기했죠.\n출처: Wikipedia, University of Hong Kong 논문, City of Darkness(cityofdarkness.co.uk)'},
    thumbs=dict(LONG=dict(img=CM + 'c02_rudolph.jpg', cx=0.5, lines=['법 없는 동네', '왜 다 같은', '높이일까'], sub='건물이 멈춘 곳 ', accent='14층', credit='사진 Paul Rudolph · Public domain'),
                LONG_B=dict(img=CM + 'c03_aerial1989.jpg', cx=0.55, lines=['이 선을', '넘으면', '안 됐다'], sub='구룡성채 ', accent='14층', credit='사진 Ian Lambot · CC BY-SA 4.0'),
                LONG_C=dict(img=CM + 'c19_bronze.jpg', cx=0.5, lines=['허가 없이', '쌓았는데', '왜 멈췄나'], sub='남쪽 800m ', accent='공항', credit='청동 모형 · 사진 Archangelselect · CC BY-SA 3.0'),
                S1=dict(kind='photo', img=FITS + 'c02_rudolph.jpg', credit='사진 Paul Rudolph · Public domain', cx=0.5, cy=0.5, big='14층', small='법 없는 동네가 멈춘 높이'),
                S2=dict(kind='photo', img=FITS + 'c15_cxfinal.jpg', credit='사진 Ywchow · Public domain', cx=0.5, cy=0.5, big='단 하나', small='이 동네가 지킨 선'),
                S3=dict(kind='photo', img=FITS + 'c23_park2025.jpg', credit='사진 2025년 · CC0 · Wikimedia Commons', cx=0.5, cy=0.5, big='약속', small='법이 없던 동네의 진짜 규칙')),
)

# 도착: 구룡 북쪽, 성채 자리 — 활주로가 앞바다에
KOWLOON = ('anim', 'map', dict(bounds=(114.150, 22.290, 114.240, 22.358), city_land=True,
    layers=[dict(g='runway', color='soft', width=1.0, alpha=0.9, fill=0.55, at=1, label=('카이탁 활주로(1998년까지)', 114.2185, 22.3155), lcolor='soft'),
            dict(g='kwc', color='brass', width=2.4, alpha=1.0, fill=0.6, at=0)],
    markers=[dict(p='kwc', label='구룡성채 자리', at=0, d=0.2, color='brass', r=8, off=(1, -0.9), lcolor='brass', size=32)],
    texts=[dict(s='구룡만', p=(114.203, 22.304), at=0, size=26, color='soft', alpha=0.9), dict(s='빅토리아 항', p=(114.170, 22.293), at=0, size=24, color='soft', alpha=0.8)],
    side=dict(title=('홍콩 구룡 북쪽', 0), big=('2.6ha', 0), sub=('옛 성채 넓이 · 지금은 공원', 0), sub2=('남쪽 앞바다엔 옛 활주로', 1))))

# 착륙 길: 비행기가 실제로 지나간다
APPROACH = ('anim', 'map', dict(bounds=(114.150, 22.300, 114.225, 22.350), city_land=True,
    layers=[dict(g='runway', color='soft', width=1.0, alpha=0.95, fill=0.6, at=0, label=('카이탁 활주로', 114.2135, 22.3135), lcolor='soft'),
            dict(g='kwc', color='brass', width=2.4, alpha=1.0, fill=0.6, at=0),
            dict(g='approach', color='brass', width=3.2, alpha=0.8, at=0, d=0.3, dash=(12, 8))],
    planes=[dict(g='approach', at=0, d=0.3, span=2.6, repeat=3, size=2.2)],
    markers=[dict(p='kwc', label='구룡성채', at=0, color='brass', r=8, off=(1, -0.9), lcolor='brass', size=30)],
    texts=[dict(s='착륙 길(개략)', p=(114.162, 22.3445), at=0, d=0.5, size=24, color='brass', alpha=0.95)],
    side=dict(title=('성채에서 활주로 끝까지', 0), big=('약 800m', 0), sub=('비행기가 지붕 위로 내려앉던 길', 1))))

LONG = [
  # ── 질문: 1989년의 덩어리 → 같은 높이 → 질문(1)
  dict(chap=Q0, loc='kwc', title=True, attrib='사진 Ian Lambot(1989) · CC BY-SA 4.0' + WC,
       shots=[('ge', CM + 'c03_aerial1989.jpg', 1.25, 1.0, 0.3, -0.2)], lines=[
    ('1989년 홍콩, 축구장 4개 크기 땅에 3만 3천 명이 살던 동네예요.', '천구백팔십구년 홍콩, 축구장 네 개 크기 땅에 삼만 삼천 명이 살던 동네예요.'),
    ('허가도 없이, 집 위에 집을 쌓아 올렸죠.', None)]),
  dict(chap=Q0, loc='kwc', attrib='공원 입구 청동 모형 · 사진 Archangelselect · CC BY-SA 3.0' + WC,
       shots=[('ge', FIT + 'c19_bronze.jpg', 1.0, 1.18, -0.4, 0.0)], ceiling=dict(y=0.30, t='모두 이 높이에서 멈췄어요', line=1, d=0.2), lines=[
    ('그런데 이 동네를 옆에서 보면, 이상한 게 있어요.', None),
    ('막는 사람이 없었는데, 건물들이 자로 잰 듯 같은 높이에서 멈춰 있어요.', None)]),
  dict(chap=Q0, loc='kwc', attrib='사진 Paul Rudolph(1960~1980년) · Public domain(미국 의회도서관)' + WC,
       shots=[('ge', CM + 'c02_rudolph.jpg', 1.0, 1.2, 0.0, 0.5)], caption=dict(line=0, t1='13~14층', t2='모든 건물이 멈춘 높이'), lines=[
    ('법이 닿지 않던 동네, 건물은 왜 14층에서 딱 멈췄을까요?', '법이 닿지 않던 동네, 건물은 왜 십사 층에서 딱 멈췄을까요?')]),
  # ── 도착: 어디인가(지도 한 번) → 지금 공원
  dict(chap=Q0, attrib=OSM, note=SELF, shots=[KOWLOON], lines=[
    ('이 동네, 구룡성채가 있던 곳은 홍콩 구룡반도 북쪽이에요.', None),
    ('지금은 공원이 된 이곳에서, 답을 찾아 걸어가 볼게요.', None)]),
  dict(chap=Q0, loc='kwc', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm2_kwcp_tilt.jpg', 1.3, 1.0, -0.2, 0.2), ('clip', '4355302', 2)], lines=[
    ('도착해 보면, 성채가 있던 자리는 지금 이렇게 나무가 우거진 공원이에요.', None),
    ('주변은 여전히 빽빽한 구룡 시내고요.', None)]),
  # ── 답 1: 하늘 — 유도등 → 착륙 길(비행기 이동) → 지붕 위 747
  dict(chap=Q1, loc='kwc', attrib='사진 1962년 · Public domain' + WC, shots=[('ge', FIT + 'c16_lights1962.jpg', 1.0, 1.15, 0.0, -0.4)],
       caption=dict(line=0, t1='1962', t2='지붕 위 착륙 유도등'), lines=[
    ('답의 첫 단서는 하늘에 있어요. 1960년대 이 근처 지붕 위엔, 이런 철탑이 서 있었어요.', '답의 첫 단서는 하늘에 있어요. 천구백육십 년대 이 근처 지붕 위엔, 이런 철탑이 서 있었어요.'),
    ('비행기에게 내려앉을 길을 알려 주던 불빛이에요.', None)]),
  dict(chap=Q1, attrib=OSM, note=SELF, shots=[APPROACH], lines=[
    ('성채 남쪽 약 800m에, 카이탁 공항 활주로 끝이 있었거든요.', '성채 남쪽 약 팔백 미터에, 카이탁 공항 활주로 끝이 있었거든요.'),
    ('착륙하는 비행기는, 바로 이 동네 위를 낮게 지나갔어요.', None)]),
  dict(chap=Q1, loc='kwc', attrib='사진 Ywchow · Public domain' + WC, shots=[('ge', FIT + 'c15_cxfinal.jpg', 1.12, 1.0, 0.0, 0.0), ('ge', FIT + 'c14_cx747.jpg', 1.0, 1.15, 0.0, -0.3)], lines=[
    ('그래서 이 일대엔 높이 제한이 걸렸어요.', None),
    ('비행기 길보다 높이 지을 순 없었던 거죠. 첫 번째 답은, 하늘 길이었어요.', None)]),
  # ── 질문 2: 왜 이 선만 지켰나 → 남쪽으로 걸으며 → 땅의 사정 → 정부가 지킨 단 하나
  dict(chap=Q2, loc='kwc', attrib='1980년대 건물·골목 지도 · 사진 Lord Jaraxxus · CC BY-SA 4.0' + WC, shots=[('ge', CM + 'c05_streetmap.jpg', 1.0, 1.25, 0.3, 0.1)], lines=[
    ('그런데 이상하지 않나요?', None),
    ('건물 350채쯤을 모두 허가 없이 지은 동네예요.', '건물 삼백오십 채쯤을 모두 허가 없이 지은 동네예요.'),
    ('다른 규칙은 다 무시했는데, 왜 이 선 하나만은 지켰을까요?', None)]),
  dict(chap=Q2, loc='runway_mid', here=1, mm=True, attrib=PEX, shots=[('clip', '30440562', 1), ('clip', '6112093', 3)], lines=[
    ('답을 찾아 남쪽, 옛 공항 쪽으로 걸어가 볼게요.', None),
    ('먼저 알아 둘 게 있어요. 이 동네가 법 밖에 있었던 이유예요.', None)]),
  dict(chap=Q2, loc='kwc', attrib='사진 1898년 · Public domain' + WC, shots=[('ge', FIT + 'c01_1898.jpg', 1.0, 1.15, 0.3, 0.0)],
       caption=dict(line=0, t1='1898', t2='이 성만 빠진 조약'), lines=[
    ('1898년 영국이 홍콩 북쪽 땅을 빌릴 때, 이 성만 빼놓았거든요.', '천팔백구십팔년 영국이 홍콩 북쪽 땅을 빌릴 때, 이 성만 빼놓았거든요.'),
    ('그 뒤로 홍콩 정부가 성 안을 헐려고 할 때마다, 중국이 반발했어요.', None)]),
  dict(chap=Q2, loc='runway_mid', attrib=MBA, shots=[('ge', MB + 'm3_kaitak_runway.jpg', 1.0, 1.3, 0.4, -0.2)], lines=[
    ('그래서 홍콩 정부도 성 안의 일엔 손대기 어려웠죠.', None),
    ('하지만 하늘은 달랐어요. 저 활주로에 내리는 비행기가 걸린 일이니까요.', None)]),
  dict(chap=Q2, loc='hkg', attrib=PEX + ' · 지금의 홍콩 국제공항', shots=[('clip', '32568336', 1), ('clip', '37084018', 6)], lines=[
    ('높이만큼은, 정부가 비행 안전을 이유로 엄하게 단속했어요.', None),
    ('이 선을 넘는 건, 정부가 들어와도 된다는 초대장이었던 셈이죠.', None)]),
  dict(chap=Q2, loc='kaitak', attrib='사진 Gary Watt(1997) · GFDL 1.2' + WC, shots=[('ge', FIT + 'c17_cx_hif.jpg', 1.0, 1.2, -0.3, 0.0)], lines=[
    ('그래서 짓는 사람들도 알았어요. 다른 건 다 해도, 이 선은 넘으면 안 된다는 걸요.', None),
    ('그러니까 14층은 동네를 지키는 선이었어요. 이게 두 번째 답이에요.', '그러니까 십사 층은 동네를 지키는 선이었어요. 이게 두 번째 답이에요.')]),
  # ── 질문 3: 정부는 손을 놓았나 → 다시 공원 안 → 물·우편·주민회 → 말 없는 약속
  dict(chap=Q3, loc='kwc', attrib=PEX, shots=[('clip', '4355373', 2), ('clip', '9090266', 4)], lines=[
    ('그렇다면 홍콩 정부는, 이 동네를 정말 내버려 뒀을까요?', None),
    ('다시 공원 안으로 돌아가 볼게요.', None)]),
  dict(chap=Q3, loc='yamen', here=2, mm=True, attrib='옛 관청 건물 · 사진 2025년 · CC0' + WC, shots=[('ge', CM + 'c23_park2025.jpg', 1.2, 1.0, 0.0, 0.2)], lines=[
    ('돌아온 곳은 공원 한가운데 남은 옛 관청 건물이에요.', None),
    ('이 건물 주변엔, 바깥과 이어진 끈이 몇 가닥 있었어요.', None)]),
  dict(chap=Q3, shots=[('anim', 'card', dict(title='법 없는 동네와 바깥을 잇던 끈',
      items=[('8개', '정부 공용 수도관', 0), ('우편', '정부가 배달', 0), ('1963', '주민 모임 → 주민회', 1)],
      src='Wikipedia(Kowloon Walled City) · HKU 논문 · City of Darkness'))], lines=[
    ('먼저 물이에요. 정부는 공용 수도관 8개로 물을 댔고, 우편도 배달했어요.', '먼저 물이에요. 정부는 공용 수도관 여덟 개로 물을 댔고, 우편도 배달했어요.'),
    ('주민들은 1963년 철거에 맞서 모임을 만들었고, 이 모임이 주민회가 돼 정부와 이야기했죠.', '주민들은 천구백육십삼년 철거에 맞서 모임을 만들었고, 이 모임이 주민회가 돼 정부와 이야기했죠.')]),
  dict(chap=Q3, loc='southgate', attrib='남문 터 · 사진 Cathouse116 · CC BY-SA 3.0' + WC, shots=[('ge', CM + 'c09_southgate.jpg', 1.0, 1.2, -0.3, 0.2)], lines=[
    ('그러니까 법이 아예 없던 게 아니에요.', None),
    ('누구도 끝까지 책임지지 않는 대신, 서로 넘지 않을 선을 지킨 동네였어요.', None)]),
  dict(chap=Q3, loc='kwc', attrib=PEX, shots=[('clip', '4355303', 3)], caption=dict(line=0, t1='14층', t2='말 없는 약속이 보이는 선'), lines=[
    ('결국 14층은, 그 말 없는 약속이 눈에 보이는 선이었어요. 이게 세 번째 답이에요.', '결국 십사 층은, 그 말 없는 약속이 눈에 보이는 선이었어요. 이게 세 번째 답이에요.')]),
  # ── 반전: 함께 사라짐
  dict(chap=Q4, loc='kwc', attrib='사진 Abasaa · Public domain' + WC, shots=[('ge', CM + 'c11_park03.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='1987', t2='두 정부의 철거 발표'), lines=[
    ('그런데 1987년, 영국과 중국 두 정부가 함께 철거를 발표했어요.', '그런데 천구백팔십칠년, 영국과 중국 두 정부가 함께 철거를 발표했어요.'),
    ('1994년 성채가 사라지고, 4년 뒤엔 카이탁 공항도 문을 닫았죠.', '천구백구십사년 성채가 사라지고, 사 년 뒤엔 카이탁 공항도 문을 닫았죠.')]),
  dict(chap=Q4, loc='runway_mid', attrib=MBA, shots=[('ge', MB + 'm4_kwc_to_kaitak.jpg', 1.0, 1.25, 0.4, 0.2)], lines=[
    ('선을 그은 비행기도, 그 선을 지킨 동네도 함께 사라진 거예요.', None),
    ('지금 옛 활주로 자리엔 새 아파트와 경기장이 들어섰어요.', None)]),
  # ── 처음 자리로: 빈 하늘 → 답 → 우리 이야기 → 다음 편
  dict(chap=Q5, loc='kwc', attrib='사진 Abasaa · Public domain' + WC, shots=[('ge', CM + 'c10_park01.jpg', 1.15, 1.0, 0.0, -0.3)], lines=[
    ('다시 처음 자리예요. 지금 공원 위엔, 빈 하늘만 남았어요.', None),
    ('법 없는 동네가 14층에서 멈춘 건, 비행기 때문만이 아니었어요. 서로 넘지 않기로 한 선이었죠.', '법 없는 동네가 십사 층에서 멈춘 건, 비행기 때문만이 아니었어요. 서로 넘지 않기로 한 선이었죠.')]),
  dict(chap=Q5, loc='hongkong', attrib=PEX, note='서울신문(2014) · 국제민간항공기구 기준', shots=[('clip', '7009242', 3)], lines=[
    ('서울에도 하늘길이 층수를 정하는 동네가 있어요.', None),
    ('김포공항 옆 강서구는 오랫동안, 아파트 13층 수준 높이로 묶여 왔거든요.', '김포공항 옆 강서구는 오랫동안, 아파트 십삼 층 수준 높이로 묶여 왔거든요.')]),
  dict(chap=Q5, loc='hongkong', end=True, attrib=PEX, shots=[('clip', '2856781', 3)], lines=[
    ('다음 편은 싱가포르. 이번엔 반대로, 나라가 집을 지어 주는 도시예요.', None)]),
]

# ───────── 쇼츠 3편 = 세 겹의 답 (각각 혼자 봐도 이해되게, 끝은 본편으로)
S1 = [   # 답 1: 비행기 길
  dict(tag='구룡성채 · 1960~80년', attrib='사진 Paul Rudolph · Public domain', loc='kwc', shots=[('ge', FITS + 'c02_rudolph.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('허가 없이 짓던 동네인데, 건물이 다 같은 높이에서 멈췄어요.', None, '같은 높이')]),
  dict(tag='13~14층', attrib='청동 모형 · 사진 Archangelselect · CC BY-SA 3.0', loc='kwc', shots=[('ge', FITS + 'c19_bronze.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('홍콩 구룡성채, 모든 건물이 14층 언저리에서 멈췄죠.', '홍콩 구룡성채, 모든 건물이 십사 층 언저리에서 멈췄죠.', '14층')]),
  dict(tag='1962년 · 지붕 위 유도등', attrib='사진 1962년 · Public domain', loc='kwc', shots=[('ge', FITS + 'c16_lights1962.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('단서는 하늘에 있어요. 지붕 위에 착륙 유도등이 서 있었거든요.', None, '착륙 유도등')]),
  dict(tag='카이탁 공항', loc='kwc', shots=[('anim', 'map', dict(APPROACH[2], side=dict(title=('성채 → 활주로 끝', 0), big=('약 800m', 0), sub=('착륙하는 비행기 길', 0))))], lines=[
      ('남쪽 약 800m에 공항이 있어, 비행기가 동네 위로 내려앉았어요.', '남쪽 약 팔백 미터에 공항이 있어, 비행기가 동네 위로 내려앉았어요.', '800m')]),
  dict(tag='착륙하는 747', attrib='사진 Ywchow · Public domain', loc='kwc', shots=[('ge', FITS + 'c15_cxfinal.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
      ('비행기 길보다 높이 지을 순 없었던 거죠.', None, '비행기 길')]),
  dict(tag='홍콩', loc='hongkong', end=True, shots=[('clip', '37760048', 3)], lines=[('그런데 이게 답의 전부가 아니에요. 본편에서 이어져요.', None, '본편')]),
]
S2 = [   # 답 2: 이 선을 넘으면 정부가 들어온다
  dict(tag='1980년대 골목 지도', attrib='Lord Jaraxxus · CC BY-SA 4.0', loc='kwc', shots=[('ge', FITS + 'c05_streetmap.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('건물 350채를 모두 허가 없이 지은 동네가 있었어요.', '건물 삼백오십 채를 모두 허가 없이 지은 동네가 있었어요.', '허가 없이')]),
  dict(tag='구룡성채', attrib='사진 Paul Rudolph · Public domain', loc='kwc', shots=[('ge', FITS + 'c02_rudolph.jpg', 1.0, 1.3, 0.0, 0.3)], lines=[
      ('그런데 딱 하나, 14층 높이 선만은 꼭 지켰죠.', '그런데 딱 하나, 십사 층 높이 선만은 꼭 지켰죠.', '14층')]),
  dict(tag='1898년', attrib='사진 1898년 · Public domain', loc='kwc', shots=[('ge', FITS + 'c01_1898.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
      ('이 땅은 조약에서 빠져, 정부가 손대기 어려운 곳이었어요.', None, '손대기 어려운')]),
  dict(tag='지금의 홍콩 공항', attrib='영상 Pexels', loc='hkg', shots=[('clip', '32568336', 1)], lines=[
      ('하지만 비행기가 걸린 높이만은, 정부가 엄하게 단속했어요.', None, '높이만은')]),
  dict(tag='하늘 길', attrib='사진 Ywchow · Public domain', loc='kwc', shots=[('ge', FITS + 'c14_cx747.jpg', 1.0, 1.2, 0.0, 0.0)],
       sticker=dict(line=0, delay=0.8, t1='이 선을 넘으면', t2='정부가 들어온다'), lines=[
      ('이 선을 넘는 건, 정부를 불러들이는 일이었던 거예요.', None, '불러들이는')]),
  dict(tag='홍콩', loc='hongkong', end=True, shots=[('clip', '4355301', 3)], lines=[('그럼 정부는 정말 손을 놓았을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [   # 답 3: 말 없는 약속
  dict(tag='구룡성채 · 1989년', attrib='사진 Ian Lambot · CC BY-SA 4.0', loc='kwc', shots=[('ge', FITS + 'c03_aerial1989.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('법이 없는 무법지대로 알려진 홍콩 구룡성채.', None, '무법지대')]),
  dict(tag='정부 공용 수도관', loc='kwc', shots=[('anim', 'card', dict(title='바깥과 잇던 끈', items=[('8개', '정부 공용 수도관', 0), ('우편', '정부가 배달', 0)],
       src='Wikipedia · HKU 논문'))], lines=[
      ('그런데 정부는 수도관 8개로 물을 대고, 우편도 배달했어요.', '그런데 정부는 수도관 여덟 개로 물을 대고, 우편도 배달했어요.', '8개')]),
  dict(tag='1963년', attrib='사진 2025년 · CC0', loc='yamen', shots=[('ge', FITS + 'c23_park2025.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('주민들은 철거에 맞서 주민회를 만들고, 정부와 이야기했죠.', None, '주민회')]),
  dict(tag='남문 터', attrib='사진 Cathouse116 · CC BY-SA 3.0', loc='southgate', shots=[('ge', FITS + 'c09_southgate.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('법 대신, 서로 넘지 않을 선을 지킨 동네였던 거예요.', None, '선')]),
  dict(tag='13~14층', attrib='청동 모형 · 사진 Archangelselect · CC BY-SA 3.0', loc='kwc', shots=[('ge', FITS + 'c19_bronze.jpg', 1.0, 1.3, 0.0, 0.0)],
       sticker=dict(line=0, delay=0.8, t1='말 없는 약속', t2='14층'), lines=[
      ('모든 건물이 멈춘 14층은, 그 약속이 보이는 선이었죠.', '모든 건물이 멈춘 십사 층은, 그 약속이 보이는 선이었죠.', '14층')]),
  dict(tag='홍콩', loc='hongkong', end=True, shots=[('clip', '2856781', 3)], lines=[('이 동네가 어떻게 끝났는지, 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['구룡성채', '홍콩', '세계 도시 이야기', '도시의 비밀', '카이탁 공항', '구룡', '고도제한', '14층', '구룡성채 공원', '홍콩 역사',
        '도시 구조', '김포공항 고도제한', '도시이야기', '브동산']

# 설명란·글에 쓰는 숫자 출처
SOURCES = [
    ('Wikipedia, Kowloon Walled City — 1987년 조사 2.6ha에 3만 3천 명, 13~14층 높이 제한(카이탁 착륙 길), 공용 수도관 8개, 1963년 철거 반대 위원회 → 주민회(카이퐁회), 1987년 1월 14일 두 정부 철거 발표, 1993~1994년 철거', 'https://en.wikipedia.org/wiki/Kowloon_Walled_City'),
    ('University of Hong Kong 논문 — 정부가 비행 안전(카이탁)을 이유로 건물 높이를 엄하게 단속하고 우편을 배달함', 'https://repository.hku.hk/bitstream/10722/259448/1/Content.pdf'),
    ('Metropolis Magazine — 꾸준히 지켜진 유일한 제약은 카이탁 높이 제한, 이를 어기면 정부가 나설 수밖에 없다는 것을 건축업자도 알았음', 'https://metropolismag.com/projects/how-hong-kongs-vertical-village-came-be/'),
    ('City of Darkness — 1964년 카이퐁회의 물 부족 호소, 정부 공용 수도관', 'https://cityofdarkness.co.uk/?p=1032'),
    ('Discover Magazine — 건물 약 350채, 대부분 10~14층', 'https://www.discovermagazine.com/the-sciences/the-lasting-legacy-of-hong-kongs-kowloon-walled-city'),
    ('홍콩 강체문화서비스처(LCSD), 구룡성채 공원 역사 — 1898년 조약에서 성이 빠짐', 'https://www.lcsd.gov.hk/en/parks/kwcp/historical.html'),
    ('Wikipedia, Kai Tak Airport — 성채 남쪽 약 0.8km, 1998년 7월 6일 폐쇄', 'https://en.wikipedia.org/wiki/Kai_Tak_Airport'),
    ('서울신문(2014.3.12) — 김포공항 활주로 반경 4km 안 해발 57.86m 미만(아파트 13층 수준), 강서구 면적 64.7%', 'https://m.go.seoul.co.kr/news/2014/03/12/20140312028018'),
]
