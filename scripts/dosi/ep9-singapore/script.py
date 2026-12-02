import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 — 도시의 비밀 No.009 (CITY-009-SINGAPORE)
왜 싱가포르 사람 10명 중 8명은 나라가 지은 아파트에 살까. 가로 본편(LONG) + 쇼츠 3편(S1·S2·S3).
2026.12.1 Paul 승인: 질문 사슬(제목 질문 하나 → 답이 다음 질문을 낳게) · 여성 목소리(선희) · 역사 장면은 기록사진만(AI 재현 없음).
6단: Hook(지난 편 → 10명 중 8명, 1959년엔 9%) → Context(면적·항로·반듯한 해안선 복선) → Origin(1960 HDB·스털링 로드·1961 부킷호스위 화재)
     → 숨은 비밀(1966 토지수용법·간척 / 1964 주택 소유·1968 CPF / 1989 민족 비율) → 반전(99년 뒤 나라로) → 시사점(한국 토지임대부) → 시리즈 여정.
위성 화면은 Mapbox(© Mapbox © Maxar). 사이트 글에는 위성 이미지를 넣지 않는다.
shot: ('clip', pexels_id, start) | ('ge', 이미지, 시작배율, 끝배율, 가로이동, 세로이동) | ('anim', name, {opts})
line: (자막, 읽을 문장 또는 None) — 숫자는 읽을 문장에서 한글로 푼다.
"""
PH = '/home/claude/media/photos_sg/'
CM = PH + 'cm/'
FIT = PH + 'fit/'
FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_sg/'
MBA = '위성 © Mapbox © Maxar'
MM = (103.60, 1.20, 104.05, 1.48)            # '지금 여기' 미니맵 범위(싱가포르 섬 전체)
STOPS = [('stirling', '스털링 로드'), ('bhs', '부킷호스위'), ('marina', '마리나 베이'), ('tampines', '탐피네스')]
EP = dict(
    voice='ko-KR-SunHiNeural',   # 2026.12.1 Paul: 도시이야기는 여성 목소리
    question_key='10명 중 8명',     # 제목 질문의 열쇠말 — 처음·중간·끝에 다시 나온다(story_check.py)
    story=['왜 싱가포르 사람 10명 중 8명은 나라가 지은 아파트에 살까? (1959년엔 9%뿐)',
           '→ 1960년 HDB, 그해 10월 첫 아파트 세 동, 1961년 부킷호스위 화재로 1만 6천 명이 집을 잃자 9개월 만에 새 아파트로 → 그런데 그 많은 집을 지을 땅은 어디서 났을까?',
           '→ 1966년 토지수용법으로 나라 땅 44% → 약 90%, 모자라면 바다를 메웠다(581.5㎢ → 744.3㎢, 처음에 본 반듯한 해안선) → 그럼 사람들은 왜 세 들지 않고 샀을까?',
           '→ 1964년 주택 소유 제도, 1968년 연금 저축(CPF)으로 집값을 내게 해 열 집 중 아홉이 집주인 → 그런데 이 동네 이웃은 왜 모두 섞여 살까?',
           '→ 1989년 민족 비율 상한(한 동에 중국계 87%·말레이계 25%·인도계와 기타 15%) — 나라가 지은 집이라 이웃 구성까지 정했다 → 그럼 이 집은 정말 영원히 내 것일까?',
           '→ 반전: HDB 아파트는 99년짜리 — 기간이 끝나면 집과 땅은 나라로 돌아간다',
           '답: 나라가 집을 지어 주는 도시는, 땅을 끝까지 나라가 쥔 도시 — 한국의 토지임대부 분양주택과 비교 → 다음 편은 바다를 메워 섬을 만든 두바이'],
    no=9, city='싱가포르', country='싱가포르', slug='singapore', key='sg', series_id='CITY-009-SINGAPORE',
    title='왜 싱가포르 사람 10명 중 8명은 나라가 지은 아파트에 살까', subtitle='나라가 집을 지어 주는 도시',
    yt_title='왜 10명 중 8명은 나라가 지은 아파트에 살까 | 싱가포르 · 세계 도시 이야기',
    title_options=['왜 10명 중 8명은 나라가 지은 아파트에 살까 (추천)', '나라가 집을 지어 주는 도시는 어떤 모양일까', '99년 뒤 나라로 돌아가는 내 집, 싱가포르 HDB',
                   '판잣집 9%에서 집주인 91%까지, 싱가포르는 어떻게 했을까', '아파트 한 동에 민족 비율 상한이 있는 나라'],
    shorts={'S1': ('10명 중 8명이', '나라가 지은 아파트에'), 'S2': ('이 아파트엔', '민족 비율 상한이 있다'), 'S3': ('99년 뒤', '나라로 돌아가는 내 집')},
    shorts_title={'S1': '10명 중 8명이 나라가 지은 아파트에 사는 나라 | 싱가포르 · 세계 도시 이야기',
                  'S2': '아파트 한 동에 민족 비율 상한이 있는 이유 | 싱가포르 · 세계 도시 이야기',
                  'S3': '99년 뒤 나라로 돌아가는 내 집, 사시겠어요? | 싱가포르 · 세계 도시 이야기'},
    px='/home/claude/media/pexels_sg/', geo='/home/claude/brond/scripts/dosi/ep9-singapore/geo.json',
    work='/home/claude/work/ep9/', center=(103.82, 1.35),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['queenstown', 'toapayoh', 'tampines', 'punggol'],
    minimap_layers=['queenstown', 'tampines'], minimap_rivers=[],
    names={'LONG': 'singapore-dosi-9-youtube', 'S1': 'singapore-dosi-9-shorts-hdb', 'S2': 'singapore-dosi-9-shorts-eip',
           'S3': 'singapore-dosi-9-shorts-lease'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(Don Christie · Seloloving · Littlemisshy · Someformofhuman · Zairon 외)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/singapore-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)',
                   '「The Straits Times」 1961년 5월 27일 1면(부킷호스위 화재) · Public domain · https://commons.wikimedia.org/wiki/File:ST27May1961.jpg',
                   'Don Christie(1964), 「Kampong in Singapore」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Don Christie(1963), 「Braddell Road, Singapore」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Don Christie(1965), 「Chinatown Singapore 1965」 01·03·05 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Seloloving(2021), 「Block 45 Stirling Road」·「Blocks 48 and 49 Stirling Road」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Littlemisshy, 「7-storey slab blocks」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'ProjectManhattan, 「Void deck」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Someformofhuman(2010), 「Pinnacle@Duxton」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Zairon, 「Pinnacle@Duxton」 · CC BY-SA 4.0 · Wikimedia Commons'],
    yt_intro='싱가포르는 10명 중 8명이 나라(HDB)가 지은 아파트에 살고, 열 집 중 아홉 집이 자기 집에 살아요(2025년 91.2%). 1959년엔 공공주택에 사는 사람이 9%뿐이었죠. 1961년 부킷호스위 화재와 9개월 만의 재입주, 1966년 토지수용법과 바다를 메운 땅, 1964년 주택 소유 제도와 1968년 CPF, 1989년 민족 비율 상한, 그리고 99년이 지나면 나라로 돌아가는 집까지 — 나라가 집을 지어 주는 도시가 어떤 모양인지 질문을 따라가 봤어요.',
    shorts_desc={'S1': '싱가포르는 국민 약 80%가 HDB(주택개발청) 아파트에 살고, 2025년 자기 집에 사는 가구가 91.2%예요. 1959년엔 공공주택 거주가 9%뿐이었죠. 1961년 5월 25일 부킷호스위 화재로 약 1만 6천 명이 집을 잃자, 나라는 불탄 땅을 사들여 아파트를 짓고 9개월 만에 이들을 새 집으로 옮겼어요.\n출처: BiblioAsia(국립도서관), NLB Infopedia, 싱가포르 통계청 General Household Survey 2025',
                 'S2': '싱가포르 HDB 아파트엔 1989년부터 민족 비율 상한이 있어요(한 동 기준 중국계 87%·말레이계 25%·인도계와 기타 15%). 1980년대 베독·탐피네스에 말레이계가 30%로 몰린 게 계기였죠. 비율이 차면 집을 팔 때도 같은 민족에게만 팔 수 있어요.\n출처: gov.sg, sg101.gov.sg, 싱가포르국립대 리콴유 공공정책대학원(LKYSPP)',
                 'S3': '싱가포르 HDB 아파트는 99년 임차예요. 기간이 끝나면 집은 나라로 돌아가요(2018년 리셴룽 총리 국경일 연설). 나라 땅이 약 90%라 가능한 방식이죠. 한국에도 땅은 공공이 갖고 건물만 파는 토지임대부 분양주택이 있어요.\n출처: 싱가포르 국가개발부(MND)·gov.sg, Land Portal, 주택법'},
    thumbs=dict(LONG=dict(img=CM + 'c11_pinnacle.jpg', cx=0.5, lines=['10명 중 8명이', '나라가 지은', '아파트에 산다'], sub='싱가포르 HDB 거주 ', accent='약 80%', credit='사진 Someformofhuman · CC BY-SA 3.0'),
                LONG_B=dict(img=CM + 'c13_braddell.jpg', cx=0.5, lines=['판잣집 나라가', '집주인 나라가', '되기까지'], sub='1959년 공공주택 ', accent='9%', credit='사진 Don Christie(1963) · CC BY-SA 4.0'),
                LONG_C=dict(img=CM + 'c06_stirling45.jpg', cx=0.5, lines=['99년이 지나면', '내 집이 나라로', '돌아간다'], sub='HDB 아파트 ', accent='99년', credit='사진 Seloloving · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=FITS + 'c11_pinnacle.jpg', credit='사진 Someformofhuman · CC BY-SA 3.0', cx=0.5, cy=0.5, big='10명 중 8명', small='나라가 지은 아파트에 산다'),
                S2=dict(kind='photo', img=FITS + 'c10_voiddeck.jpg', credit='사진 ProjectManhattan · CC BY-SA 3.0', cx=0.5, cy=0.5, big='87%', small='한 동에 한 민족 상한'),
                S3=dict(kind='photo', img=FITS + 'c12_pinnacle04.jpg', credit='사진 Zairon · CC BY-SA 4.0', cx=0.5, cy=0.5, big='99년', small='그 뒤엔 나라로 돌아가는 집')),
)
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'

# 나라가 사들인 땅에 새 동네(HDB 타운): 첫 아파트(스털링 로드) → 토아파요(1966) → 탐피네스·펑골
TOWNS = ('anim', 'map', dict(bounds=(103.64, 1.22, 104.02, 1.46), city_land=True,
    layers=[dict(g='queenstown', color='soft', width=1.2, alpha=0.95, fill=0.35, at=0, label=('퀸스타운', 103.770, 1.332), lcolor='soft'),
            dict(g='toapayoh', color='brass', width=2.0, alpha=1.0, fill=0.45, at=0, d=0.6, label=('토아파요(1966)', 103.861, 1.352), lcolor='brass'),
            dict(g='tampines', color='brass', width=2.0, alpha=1.0, fill=0.45, at=1, label=('탐피네스', 103.957, 1.388), lcolor='brass'),
            dict(g='punggol', color='brass', width=2.0, alpha=1.0, fill=0.45, at=1, d=0.4, label=('펑골', 103.905, 1.432), lcolor='brass')],
    markers=[dict(p='stirling', label='첫 HDB 아파트(1960)', at=0, color='ink', r=6, off=(-1, 0.9), anchor='rm', lcolor='ink', size=24)],
    texts=[dict(s='조호르 해협', p=(103.76, 1.452), at=0, size=24, color='soft', alpha=0.8), dict(s='싱가포르 해협', p=(103.90, 1.245), at=0, size=24, color='soft', alpha=0.8)],
    side=dict(title=('나라가 사들인 땅에', 0), big=('새 동네', 0), sub=('1966년 토아파요부터', 0), sub2=('섬 동쪽·북쪽으로', 1))))

# 시리즈 여정(마무리 장면): 지금까지 나온 편과 다음 편
_SER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series', '')   # 편마다 썸네일 ep<N>.jpg(가로 640px)
SERIES = dict(bounds=(-180, -45, 182, 66), title='브동산 세계 도시 이야기', sub='지금까지 아홉 도시 · 다음은 No.010', tw=180,
    eps=[dict(no=1, name='호치민', lon=106.70, lat=10.78, thumb=_SER + 'ep1.jpg', off=(1, 0.2)),
         dict(no=2, name='충칭', lon=106.55, lat=29.56, thumb=_SER + 'ep2.jpg', off=(-0.75, -1)),
         dict(no=3, name='멕시코시티', lon=-99.13, lat=19.43, wrap=True, thumb=_SER + 'ep3.jpg', off=(0.6, 1)),
         dict(no=4, name='브라질리아', lon=-47.88, lat=-15.79, thumb=_SER + 'ep4.jpg', off=(1, 0.3)),
         dict(no=5, name='바쿠', lon=49.87, lat=40.38, thumb=_SER + 'ep5.jpg', off=(-0.6, -1)),
         dict(no=6, name='카트만두', lon=85.32, lat=27.71, thumb=_SER + 'ep6.jpg', off=(-0.8, 1)),
         dict(no=7, name='라스베이거스', lon=-115.14, lat=36.17, wrap=True, thumb=_SER + 'ep7.jpg', off=(1, -0.2)),
         dict(no=8, name='구룡성채', lon=114.19, lat=22.33, thumb=_SER + 'ep8.jpg', off=(1, -0.6)),
         dict(no=9, name='싱가포르', lon=103.82, lat=1.35, thumb=_SER + 'ep9.jpg', off=(-0.6, 1.2))],
    next=dict(no=10, name='두바이', country='아랍에미리트', lon=55.27, lat=25.20, off=(-0.9, 1.3)))

LONG = [
  # 2026.12.1 Paul: 질문 사슬. 제목 질문 → 답이 다음 질문을 낳게, 장면 첫 줄은 앞 장면과 잇는 말로.
  # ── HOOK: 지난 편과 잇는 질문 → 나라가 지은 아파트 → 9% → 제목 질문(1회째)
  dict(chap='오프닝', loc='singapore', title=True, shots=[('clip', '14372130', 0)], lines=[
    ('구룡성채는 규칙이 하나도 없어 빽빽해진 동네였죠.', None),
    ('그럼 나라가 집을 지어 주는 도시는, 어떤 모양일까요?', None)]),
  dict(chap='오프닝', loc='singapore', attrib=PEX, shots=[('clip', '14371851', 1), ('clip', '11903966', 4)], lines=[
    ('그 답에 가장 가까운 곳이 싱가포르예요. 이 나라에선 10명 중 8명이, 나라가 지은 아파트에 살아요.', '그 답에 가장 가까운 곳이 싱가포르예요. 이 나라에선 열 명 중 여덟 명이, 나라가 지은 아파트에 살아요.'),
    ('주택개발청, HDB가 지은 아파트죠. 그리고 열 집 중 아홉 집은 자기 집에 살아요.', '주택개발청, 에이치디비가 지은 아파트죠. 그리고 열 집 중 아홉 집은 자기 집에 살아요.')]),
  dict(chap='오프닝', note='BiblioAsia(싱가포르 국립도서관) · 싱가포르 통계청 General Household Survey 2025', shots=[('anim', 'card', dict(title='싱가포르, 나라가 지은 집',
      items=[('9%', '1959년 · 공공주택에 사는 사람', 0), ('약 80%', '지금 · HDB 아파트에 사는 사람', 1), ('91.2%', '자기 집에 사는 가구(2025)', 1)],
      src='BiblioAsia 2018 · Civil Service College · SingStat GHS 2025'))], lines=[
    ('그런데 1959년엔, 나라가 지은 집에 사는 사람이 9%뿐이었어요.', '그런데 천구백오십구년엔, 나라가 지은 집에 사는 사람이 구 퍼센트뿐이었어요.'),
    ('몇십 년 만에, 어떻게 10명 중 8명이 나라가 지은 아파트에 살게 됐을까요?', '몇십 년 만에, 어떻게 열 명 중 여덟 명이 나라가 지은 아파트에 살게 됐을까요?')]),
  # ── CONTEXT: 질문을 키우는 정보만(얼마나 큰가 → 어디인가 → 반듯한 해안선 복선)
  dict(chap='오프닝', chapter='01  얼마나 큰 나라일까', attrib=OSM, note=SELF + ' · 면적 SingStat(2025년 말) · 서울 605㎢', shots=[('anim', 'overlay', dict(
      city='sg', seoul_at=(103.83, 1.36), city_label='싱가포르 744㎢', city_label_at=(104.06, 1.475),
      side=dict(title=('싱가포르', 0), big=('744㎢', 0), sub=('서울의 약 1.2배', 0), sub2=('인구 611만 명(2025)', 1))))], lines=[
    ('먼저 크기부터 볼게요. 싱가포르는 나라 전체가 744㎢, 서울보다 조금 커요.', '먼저 크기부터 볼게요. 싱가포르는 나라 전체가 칠백사십사 제곱킬로미터, 서울보다 조금 커요.'),
    ('이 좁은 땅에 611만 명이 살아요.', '이 좁은 땅에 육백십일만 명이 살아요.')]),
  dict(chap='오프닝', chapter='02  어디에 있을까', attrib=OSM, shots=[('anim', 'flight', dict(
      bounds=(92.0, -4.0, 138.0, 41.0), via=[], dest='sin', dest_label='싱가포르',
      side=dict(title=('인천 → 싱가포르', 0), big=('약 6시간 반', 0), sub=('직항 6시간 25분~45분', 0), sub2=('거리 약 4,630km', 0))))], lines=[
    ('이 섬은 인천에서 직항으로 6시간 반쯤, 적도 바로 위에 있어요.', '이 섬은 인천에서 직항으로 여섯 시간 반쯤, 적도 바로 위에 있어요.'),
    ('그리고 착륙 직전 창밖을 보면, 이상한 게 하나 보여요.', None)]),
  dict(chap='오프닝', loc='sin', attrib=MBA, shots=[('ge', MB + 'm7_changi.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('바다 쪽 해안선이, 자로 그은 듯 반듯하다는 거예요.', None),
    ('이 반듯한 땅은 뒤에서 다시 나와요.', None)]),
  dict(chap='오프닝', loc='singapore', attrib='사진 Don Christie(1963) · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c13_braddell.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='1963', t2='시내 가까운 판잣집 마을'), lines=[
    ('그 이야기를 하기 전에, 1959년으로 거슬러 올라가 볼게요. 싱가포르가 영국에서 자치를 얻은 해예요.', '그 이야기를 하기 전에, 천구백오십구년으로 거슬러 올라가 볼게요. 싱가포르가 영국에서 자치를 얻은 해예요.'),
    ('그때 많은 사람이 이런 판잣집 마을이나, 비좁은 셋집에 살았어요.', None),
    ('이 많던 판잣집 마을은, 어떻게 사라졌을까요?', None)]),
  # ── ORIGIN: 1960 HDB → 첫 아파트 → 1961 화재 → 9개월 → 땅은 어디서?
  dict(chap='1  판잣집 마을은 어떻게 사라졌을까', chapter='1 / 6  판잣집 마을은 어떻게 사라졌을까', here=0, loc='stirling', attrib='블록 45 · 사진 Seloloving(2021) · CC BY-SA 4.0' + WC,
       shots=[('ge', FIT + 'c06_stirling45.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=1, t1='1960.10', t2='HDB가 처음 다 지은 아파트'), lines=[
    ('시작은 1960년 2월, 나라가 집을 짓는 기관 HDB가 생기면서예요.', '시작은 천구백육십년 이월, 나라가 집을 짓는 기관, 에이치디비가 생기면서예요.'),
    ('그해 10월, 퀸스타운 스털링 로드에 7층짜리 아파트 세 동이 완공됐어요.', '그해 시월, 퀸스타운 스털링 로드에 칠 층짜리 아파트 세 동이 완공됐어요.')]),
  dict(chap='1  판잣집 마을은 어떻게 사라졌을까', here=1, loc='bhs', attrib='「The Straits Times」 1961.5.27 · Public domain' + WC, shots=[('ge', FIT + 'c01_st1961.jpg', 1.0, 1.1, 0.0, 0.0)],
       caption=dict(line=0, t1='1961.5.25', t2='부킷호스위 화재'), lines=[
    ('그런데 이듬해 5월 25일, 부킷호스위 판잣집 마을에 큰불이 났어요.', '그런데 이듬해 오월 이십오일, 부킷호스위 판잣집 마을에 큰불이 났어요.'),
    ('1만 6천 명쯤이 하루아침에 집을 잃었죠.', '만 육천 명쯤이 하루아침에 집을 잃었죠.')]),
  dict(chap='1  판잣집 마을은 어떻게 사라졌을까', here=1, loc='bhs', attrib=MBA, shots=[('ge', MB + 'm3_bukithoswee.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그러자 나라는 불탄 땅을 사들여, 그 자리에 아파트를 짓기로 했어요.', None),
    ('그리고 9개월 만에, 집 잃은 사람들을 새 아파트로 옮겼죠.', '그리고 구 개월 만에, 집 잃은 사람들을 새 아파트로 옮겼죠.')]),
  dict(chap='1  판잣집 마을은 어떻게 사라졌을까', loc='singapore', attrib='7층 판상형 아파트 · 사진 Littlemisshy · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c08_slab.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('이 일을 계기로, 1965년까지 아파트 5만 4천여 채가 섬 곳곳에 올라갔어요.', '이 일을 계기로, 천구백육십오년까지 아파트 오만 사천여 채가 섬 곳곳에 올라갔어요.'),
    ('그런데 이상하죠. 땅이 모자란 섬에서, 이 많은 집을 지을 땅은 어디서 났을까요?', None)]),
  # ── 숨은 비밀 1: 땅(1966 토지수용법 → 새 동네 → 바다를 메운 땅, 반듯한 해안선 복선 회수)
  dict(chap='2  그 많은 땅은 어디서 났을까', chapter='2 / 6  그 많은 땅은 어디서 났을까', note='NLB Infopedia · Land Portal(2021)', shots=[('anim', 'card', dict(title='나라가 가진 땅',
      items=[('1966', '토지수용법 통과(10월 26일)', 0), ('약 3분의 1', '1959~84년에 나라가 사들인 땅', 1), ('44% → 약 90%', '나라 땅 비율(1960 → 지금)', 1)],
      src='NLB Infopedia「Land Acquisition Act 1966」 · Land Portal(2021)'))], lines=[
    ('답은 법이에요. 1966년, 나라가 땅을 사들일 수 있게 한 토지수용법이 통과됐어요.', '답은 법이에요. 천구백육십육년, 나라가 땅을 사들일 수 있게 한 토지수용법이 통과됐어요.'),
    ('1960년 44%였던 나라 땅은, 지금 90%쯤이에요.', '천구백육십년 사십사 퍼센트였던 나라 땅은, 지금 구십 퍼센트쯤이에요.')]),
  dict(chap='2  그 많은 땅은 어디서 났을까', attrib=OSM, note=SELF, shots=[TOWNS], lines=[
    ('그 땅엔 학교와 시장까지 갖춘 새 동네, HDB 타운이 들어섰어요.', None),
    ('1966년 토아파요를 시작으로, 동네는 섬 동쪽과 북쪽으로 퍼져 나갔죠.', '천구백육십육년 토아파요를 시작으로, 동네는 섬 동쪽과 북쪽으로 퍼져 나갔죠.')]),
  dict(chap='2  그 많은 땅은 어디서 났을까', here=2, loc='marina', attrib=MBA, shots=[('ge', MB + 'm1_marina.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그래도 모자라면, 바다를 메웠어요. 처음에 본 반듯한 해안선이 그 흔적이에요.', None),
    ('지금의 마리나 베이 일대도, 1970년대부터 바다를 메운 땅이에요.', '지금의 마리나 베이 일대도, 천구백칠십 년대부터 바다를 메운 땅이에요.')]),
  dict(chap='2  그 많은 땅은 어디서 났을까', here=2, loc='marina', note='SingStat · 싱가포르 국토청(SLA) · 브동산 계산', shots=[('anim', 'card', dict(title='싱가포르 땅 넓이',
      items=[('581.5㎢', '1960년', 0), ('744.3㎢', '2025년 말', 0), ('+28%', '65년 동안 넓어진 땅', 1)],
      src='Land Area (As At December) · SingStat/SLA · 증가율은 브동산 계산'))], lines=[
    ('그렇게 1960년 581㎢였던 땅은, 2025년 말 744㎢. 4분의 1 넘게 넓어졌어요.', '그렇게 천구백육십년 오백팔십일 제곱킬로미터였던 땅은, 이천이십오년 말 칠백사십사 제곱킬로미터. 사분의 일 넘게 넓어졌어요.')]),
  dict(chap='2  그 많은 땅은 어디서 났을까', here=2, loc='marina', attrib=PEX, shots=[('clip', '34862468', 2)], lines=[
    ('이렇게 나라가 땅을 쥐었으니, 10명 중 8명이 살 만큼 집을 지을 수 있었어요.', '이렇게 나라가 땅을 쥐었으니, 열 명 중 여덟 명이 살 만큼 집을 지을 수 있었어요.'),
    ('그런데 사람들은 왜, 세 들지 않고 이 집을 샀을까요?', None)]),
  # ── 숨은 비밀 2: 세 대신 집주인(1964 주택 소유 제도 → 1968 CPF)
  dict(chap='3  왜 세 들지 않고 샀을까', chapter='3 / 6  왜 세 들지 않고 샀을까', loc='stirling', attrib='블록 48·49 · 사진 Seloloving(2021) · CC BY-SA 4.0' + WC,
       shots=[('ge', FIT + 'c07_stirling48.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=0, t1='1964', t2='주택 소유 제도'), lines=[
    ('1964년, 나라는 HDB 아파트를 세 주는 데서 그치지 않고 팔기 시작했어요. 주택 소유 제도예요.', '천구백육십사년, 나라는 에이치디비 아파트를 세 주는 데서 그치지 않고 팔기 시작했어요. 주택 소유 제도예요.'),]),
  dict(chap='3  왜 세 들지 않고 샀을까', note='NLB Infopedia · CPF · SingStat GHS 2025', shots=[('anim', 'card', dict(title='집값은 어떻게 냈을까',
      items=[('1964', '주택 소유 제도 시작', 0), ('1968', '연금 저축(CPF)으로 집값 납부', 0), ('91.2%', '자기 집에 사는 가구(2025)', 1)],
      src='NLB Infopedia「Housing and Development Board」 · CPF Board · SingStat GHS 2025'))], lines=[
    ('그리고 1968년, 월급에서 떼어 모으는 연금 저축 CPF로 집값을 낼 수 있게 했어요.', '그리고 천구백육십팔년, 월급에서 떼어 모으는 연금 저축, 씨피에프로 집값을 낼 수 있게 했어요.'),
    ('월급이 곧 집이 되는 길이 열린 거죠. 그래서 지금 열 집 중 아홉 집이 집주인이에요.', None)]),
  dict(chap='3  왜 세 들지 않고 샀을까', loc='singapore', attrib=PEX, shots=[('clip', '7905702', 2), ('clip', '17257780', 2)], lines=[
    ('그렇게 집주인이 된 이웃들에겐 특이한 점이 있어요. 중국계, 말레이계, 인도계가 한 동에 섞여 살죠.', None),
    ('왜 싱가포르 아파트에선, 이웃이 모두 섞여 살까요?', None)]),
  # ── 숨은 비밀 3: 민족 비율 상한(1989 EIP)
  dict(chap='4  왜 이웃은 섞여 살까', chapter='4 / 6  왜 이웃은 섞여 살까', here=3, loc='tampines', attrib='보이드 덱(1층 빈 공간) · 사진 ProjectManhattan · CC BY-SA 3.0' + WC,
       shots=[('ge', FIT + 'c10_voiddeck.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('그건 우연이 아니에요. 1980년대, 같은 민족끼리 한 동네에 몰리기 시작했거든요.', '그건 우연이 아니에요. 천구백팔십 년대, 같은 민족끼리 한 동네에 몰리기 시작했거든요.'),
    ('베독과 탐피네스엔 말레이계가 30%, 전국 평균의 두 배쯤이었어요.', '베독과 탐피네스엔 말레이계가 삼십 퍼센트, 전국 평균의 두 배쯤이었어요.')]),
  dict(chap='4  왜 이웃은 섞여 살까', note='gov.sg · sg101.gov.sg · 현재 기준', shots=[('anim', 'card', dict(title='1989년 2월 16일, 한 동의 민족 비율 상한',
      items=[('87%', '중국계', 0), ('25%', '말레이계', 0), ('15%', '인도계 · 기타', 0)],
      src='Ethnic Integration Policy · gov.sg(2025.3) · 동네 단위는 84 · 22 · 12%'))], lines=[
    ('그래서 1989년, 아파트 한 동에 한 민족이 일정 비율을 넘지 못하게 했어요.', '그래서 천구백팔십구년, 아파트 한 동에 한 민족이 일정 비율을 넘지 못하게 했어요.'),
    ('지금은 중국계 87%, 말레이계 25%, 인도계와 기타 15%까지예요.', '지금은 중국계 팔십칠 퍼센트, 말레이계 이십오 퍼센트, 인도계와 기타 십오 퍼센트까지예요.')]),
  dict(chap='4  왜 이웃은 섞여 살까', loc='tampines', attrib=PEX, shots=[('clip', '32342756', 1), ('clip', '32118512', 1)], lines=[
    ('그 결과 비율이 다 찬 동에선, 집을 팔 때도 같은 민족에게만 팔 수 있어요.', None),
    ('나라가 지은 집이라, 이웃 구성까지 정할 수 있었던 거예요.', None),
    ('그렇다면 이렇게 산 집은, 정말 영원히 내 것일까요?', None)]),
  # ── 반전: 99년이 지나면 집은 나라로
  dict(chap='반전  99년 뒤 이 집은', chapter='반전  99년 뒤 이 집은', loc='singapore', attrib=PEX, shots=[('clip', '35082431', 3)], lines=[
    ('답은 아니에요. HDB 아파트는 99년짜리 집이에요.', '답은 아니에요. 에이치디비 아파트는 구십구 년짜리 집이에요.'),
    ('99년이 지나면, 집은 나라로 돌아가요. 땅은 처음부터 나라 것이니까요.', '구십구 년이 지나면, 집은 나라로 돌아가요. 땅은 처음부터 나라 것이니까요.')]),
  dict(chap='반전  99년 뒤 이 집은', note='MND · gov.sg · 99.co(국가개발부 장관 발언 인용)', shots=[('anim', 'card', dict(title='HDB 아파트, 99년 뒤',
      items=[('99년', '집을 가질 수 있는 기간', 0), ('나라로', '기간이 끝나면 돌아감', 0)],
      src='리셴룽 총리 국경일 연설(2018.8.19) · gov.sg'))], lines=[
    ('리셴룽 총리는 2018년, 다음 세대도 새 집을 사려면 땅을 돌려써야 한다고 설명했어요.', '리셴룽 총리는 이천십팔년, 다음 세대도 새 집을 사려면 땅을 돌려써야 한다고 설명했어요.')]),
  dict(chap='반전  99년 뒤 이 집은', loc='pinnacle', attrib='피너클 앳 덕스턴 · 사진 Zairon · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c12_pinnacle04.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='50층', t2='HDB의 첫 50층 아파트(2009)'), lines=[
    ('시내 한가운데 이 50층 아파트도 HDB예요.', '시내 한가운데 이 오십 층 아파트도 에이치디비예요.'),
    ('이 집도, 99년이 지나면 나라로 돌아가요.', '이 집도, 구십구 년이 지나면 나라로 돌아가요.')]),
  # ── INSIGHT: 다녀온 곳 다시 보기 → 제목 질문의 답 → 한국과 연결 → 질문 → 다음 편(두바이)
  dict(chap='마무리', chapter='마무리  싱가포르가 남긴 답', attrib=OSM, note=SELF, shots=[('anim', 'recap', dict(bounds=(103.74, 1.24, 104.00, 1.39), stops=STOPS, far=[],
      layers=[dict(g='queenstown', color='soft', width=1.0, alpha=0.6, fill=0.3), dict(g='toapayoh', color='soft', width=1.0, alpha=0.6, fill=0.3),
              dict(g='tampines', color='brass', width=1.4, alpha=0.9, fill=0.4)],
      offsets={1: (-1, -0.9), 2: (-1, 0.9), 3: (1, 0.9), 4: (1, -0.9)},
      side=dict(title=('싱가포르를 만든 것', 0), big=('네 곳', 0), sub=('스털링 로드 → 탐피네스', 0))))], lines=[
    ('이제 처음 질문으로 돌아가 볼게요.', None),
    ('스털링 로드의 첫 아파트 세 동, 불탄 판잣집 마을, 바다를 메운 땅, 그리고 섞여 사는 동네.', None)]),
  dict(chap='마무리', loc='singapore', attrib=PEX, shots=[('clip', '14372139', 2), ('clip', '14371866', 3)], lines=[
    ('결국 10명 중 8명이 나라가 지은 아파트에 사는 건, 나라가 땅을 쥐고 집을 지어 99년씩 팔았기 때문이에요.', '결국 열 명 중 여덟 명이 나라가 지은 아파트에 사는 건, 나라가 땅을 쥐고 집을 지어 구십구 년씩 팔았기 때문이에요.'),
    ('나라가 집을 지어 주는 도시는, 땅을 끝까지 나라가 쥔 도시였죠.', None)]),
  dict(chap='마무리', loc='singapore', attrib=PEX, shots=[('clip', '37231578', 3)], lines=[
    ('한국에도 땅은 공공이 갖고 건물만 파는, 토지임대부 분양주택이 있죠.', None),
    ('집은 내 것이지만 땅은 나라 것이라면, 여러분은 그 집을 사시겠어요?', None)]),
  dict(chap='마무리', end=True, attrib='Natural Earth', note=SELF, shots=[('anim', 'series', SERIES)], lines=[
    ('브동산 세계 도시 이야기는 호치민에서 시작해 구룡성채를 지나, 아홉 번째 도시 싱가포르까지 왔어요.', None),
    ('다음 도시는, 사막 앞바다를 메워 섬을 만든 곳. 두바이예요.', None)]),
]

# ───────── 쇼츠 3편 (1080×1920, 30~60초, 각각 혼자 봐도 이해되게). hl = 자막에서 황동색으로 칠할 말
S1 = [   # A: 10명 중 8명이 나라가 지은 아파트에 사는 나라
  dict(tag='싱가포르 HDB', attrib='사진 Someformofhuman · CC BY-SA 3.0', loc='pinnacle', shots=[('ge', FITS + 'c11_pinnacle.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
      ('싱가포르에선 10명 중 8명이, 나라가 지은 아파트에 살아요.', '싱가포르에선 열 명 중 여덟 명이, 나라가 지은 아파트에 살아요.', '10명 중 8명')]),
  dict(tag='1963년 · 판잣집 마을', attrib='사진 Don Christie · CC BY-SA 4.0', loc='singapore', shots=[('ge', FITS + 'c13_braddell.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('그런데 1959년엔, 9%뿐이었어요.', '그런데 천구백오십구년엔, 구 퍼센트뿐이었어요.', '9%'),
      ('많은 사람이 판잣집 마을이나 비좁은 셋집에 살았죠.', None, '판잣집')]),
  dict(tag='1961.5.25', attrib='The Straits Times 1961 · Public domain', loc='bhs', shots=[('ge', FITS + 'c01_st1961.jpg', 1.0, 1.15, 0.0, 0.0)],
       bubble=dict(line=0, t1='1만 6천 명', t2='하루아침에 집을 잃었다'), lines=[
      ('1961년 판잣집 마을에 불이 나, 1만 6천 명이 집을 잃자,', '천구백육십일년 판잣집 마을에 불이 나, 만 육천 명이 집을 잃자,', '1만 6천 명')]),
  dict(tag='첫 HDB 아파트', attrib='사진 Seloloving · CC BY-SA 4.0', loc='stirling', shots=[('ge', FITS + 'c06_stirling45.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('나라는 9개월 만에 이들을 새 아파트로 옮겼어요.', '나라는 구 개월 만에 이들을 새 아파트로 옮겼어요.', '9개월')]),
  dict(tag='나라 땅 약 90%', loc='singapore', shots=[('anim', 'card', dict(title='싱가포르의 땅과 집', items=[('약 90%', '나라 땅(1960년 44%)', 0), ('91.2%', '자기 집에 사는 가구(2025)', 0)],
       src='Land Portal(2021) · SingStat GHS 2025'))], lines=[
      ('땅을 나라가 쥐고, 집은 세 주지 않고 팔았죠.', None, '팔았죠')]),
  dict(tag='HDB 아파트', attrib=PEX, loc='singapore', shots=[('clip', '11903966', 4)], lines=[
      ('그래서 지금은 열 집 중 아홉 집이 집주인이에요.', None, '열 집 중 아홉')]),
  dict(tag='싱가포르', loc='marina', end=True, shots=[('clip', '20117175', 2)], lines=[('나라가 집을 지어 주는 도시 이야기, 본편에서 이어져요.', None, '본편')]),
]
S2 = [   # B: 아파트 한 동에 민족 비율 상한이 있는 이유
  dict(tag='보이드 덱', attrib='사진 ProjectManhattan · CC BY-SA 3.0', loc='singapore', shots=[('ge', FITS + 'c10_voiddeck.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('싱가포르 아파트엔, 이웃의 민족 비율 상한이 있어요.', None, '비율 상한')]),
  dict(tag='중국계 · 말레이계 · 인도계', attrib=PEX, loc='singapore', shots=[('clip', '7905702', 1)], lines=[
      ('중국계, 말레이계, 인도계가 함께 사는 나라인데요.', None, '함께')]),
  dict(tag='1980년대 · 탐피네스', attrib=PEX, loc='tampines', shots=[('clip', '32118512', 1)],
       bubble=dict(line=0, t1='30%', t2='베독·탐피네스의 말레이계'), lines=[
      ('1980년대 베독과 탐피네스에 말레이계가 30%로 몰렸어요. 전국 평균의 두 배쯤이죠.', '천구백팔십 년대 베독과 탐피네스에 말레이계가 삼십 퍼센트로 몰렸어요. 전국 평균의 두 배쯤이죠.', '30%')]),
  dict(tag='1989년', loc='singapore', shots=[('anim', 'card', dict(title='한 동의 민족 비율 상한', items=[('87%', '중국계', 0), ('25%', '말레이계', 0), ('15%', '인도계 · 기타', 0)],
       src='Ethnic Integration Policy(1989) · gov.sg'))], lines=[
      ('그래서 1989년, 한 동에 중국계 87%, 말레이계 25%, 인도계와 기타 15%까지로 정했어요.', '그래서 천구백팔십구년, 한 동에 중국계 팔십칠 퍼센트, 말레이계 이십오 퍼센트, 인도계와 기타 십오 퍼센트까지로 정했어요.', '87%')]),
  dict(tag='HDB 단지', attrib=PEX, loc='singapore', shots=[('clip', '32342756', 1)],
       sticker=dict(line=0, delay=0.8, t1='비율이 차면', t2='같은 민족에게만 판다'), lines=[
      ('비율이 찬 동에선, 집을 팔 때도 같은 민족에게만 팔 수 있어요.', None, '같은 민족')]),
  dict(tag='HDB 타운', attrib=PEX, loc='singapore', shots=[('clip', '14372134', 2)], lines=[
      ('나라가 지은 집이라, 이웃 구성까지 정할 수 있었던 거예요.', None, '이웃 구성')]),
  dict(tag='싱가포르', loc='singapore', end=True, shots=[('clip', '14371866', 3)], lines=[('섞여 사는 동네가 생긴 이유, 본편에서 이어져요.', None, '본편')]),
]
S3 = [   # C: 99년 뒤 나라로 돌아가는 내 집 — 반전·한국 비교
  dict(tag='싱가포르 HDB', attrib='사진 Zairon · CC BY-SA 4.0', loc='pinnacle', shots=[('ge', FITS + 'c12_pinnacle04.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
      ('싱가포르는 열 집 중 아홉 집이 집주인인데요.', None, '집주인')]),
  dict(tag='HDB 아파트', attrib=PEX, loc='singapore', shots=[('clip', '35082431', 3)], lines=[
      ('나라가 지은 HDB 아파트는, 99년 동안만 내 집이에요.', '나라가 지은 에이치디비 아파트는, 구십구 년 동안만 내 집이에요.', '99년')]),
  dict(tag='99년 뒤', loc='singapore', shots=[('anim', 'card', dict(title='HDB 아파트, 99년 뒤', items=[('99년', '집을 가질 수 있는 기간', 0), ('나라로', '기간이 끝나면 돌아감', 0)],
       src='리셴룽 총리 국경일 연설(2018.8.19)'))], lines=[
      ('기간이 끝나면, 집은 나라로 돌아가요.', None, '나라로')]),
  dict(tag='피너클 앳 덕스턴 · 50층', attrib='사진 Someformofhuman · CC BY-SA 3.0', loc='pinnacle', shots=[('ge', FITS + 'c11_pinnacle.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('시내 한가운데 50층 아파트도 마찬가지죠.', '시내 한가운데 오십 층 아파트도 마찬가지죠.', '50층')]),
  dict(tag='나라 땅 약 90%', attrib=MBA, loc='marina', shots=[('ge', MB + 'm1_marina.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('나라가 땅의 90%쯤을 가진 나라라서 가능한 일이에요.', '나라가 땅의 구십 퍼센트쯤을 가진 나라라서 가능한 일이에요.', '90%')]),
  dict(tag='한국은?', attrib=PEX, loc='singapore', shots=[('clip', '37231578', 3)], lines=[
      ('한국에도 땅은 공공이 갖고 건물만 파는, 토지임대부 분양주택이 있어요.', None, '토지임대부'),
      ('집은 내 것이지만, 땅은 공공의 것이죠.', None, '땅')]),
  dict(tag='싱가포르', loc='marina', end=True, shots=[('clip', '14372137', 2)], lines=[('99년 뒤 돌려줘야 하는 집, 여러분은 사시겠어요?', '구십구 년 뒤 돌려줘야 하는 집, 여러분은 사시겠어요?', '사시겠어요')]),
]

TAGS = ['싱가포르', 'HDB', '세계 도시 이야기', '도시의 비밀', '싱가포르 공공주택', '주택개발청', '99년 임차', '토지수용법', '간척', '민족 통합 정책',
        '토지임대부 분양주택', '공공분양', '도시이야기', '브동산']

# 설명란·글에 쓰는 숫자 출처
SOURCES = [
    ('BiblioAsia(싱가포르 국립도서관) 2018 「Our Home Sweet Home」 — HDB 1960년 2월 1일 설립, HDB 거주 비율 1960년 9% → 1970년 35% → 1980년 67%, 1985년부터 80% 넘음', 'https://biblioasia.nlb.gov.sg/vol-14/issue-2/jul-sep-2018/our-home-sweet-home/'),
    ('싱가포르 공무원대학(Civil Service College) Ethos — 1959년 자치 때 공공주택 거주 9%', 'https://knowledge.csc.gov.sg/ethos-issue-02/public-housing-in-singapore/'),
    ('싱가포르 통계청 General Household Survey 2025 — 자기 집에 사는 가구 2020년 87.9% → 2025년 91.2%', 'https://www.singstat.gov.sg/publication-resources/general-household-survey-2025'),
    ('roots.gov.sg(국가유산위원회) — 스털링 로드 45·48·49동, 1960년 10월 완공(7층 세 동, HDB 설립 몇 달 뒤)', 'https://www.roots.gov.sg/places/places-landing/Places/landmarks/my-queenstown-heritage-trail/the-first-hdb-blocks-the-hdb-terraces'),
    ('NLB Infopedia 「Bukit Ho Swee fire」 — 1961년 5월 25일, 약 0.4㎢, 집 2,800채, 약 1만 6천 명 집 잃음, 4명 사망', 'https://eresources.nlb.gov.sg/infopedia/articles/SIP_825_2004-12-30.html'),
    ('sg101.gov.sg — 부킷호스위 화재, 1967년까지 새 아파트 단지로 재개발', 'https://www.sg101.gov.sg/resources/archives/bukithosweefire/'),
    ('The Straits Times 1961년 5월 27일 1면 — "Govt. to acquire razed land for houses"(불탄 땅을 사들여 집을 짓기로)', 'https://commons.wikimedia.org/wiki/File:ST27May1961.jpg'),
    ('Wikipedia 「Housing and Development Board」 — 1965년까지 54,430채', 'https://en.wikipedia.org/wiki/Housing_and_Development_Board'),
    ('NLB Infopedia 「Land Acquisition Act 1966」 — 1966년 10월 26일 통과, 1959~1984년 43,713에이커(국토의 약 3분의 1) 수용', 'https://eresources.nlb.gov.sg/infopedia/articles/SIP_2014-04-09_112938.html'),
    ('Land Portal(2021, 싱가포르국립대 검토) — 나라 땅 1960년 44% → 지금 90%', 'https://landportal.org/node/217945'),
    ('docomomo Singapore 「HDB Public Housing 1960–1980」 — 1966년 토아파요 1단계 완공, HDB가 처음부터 계획한 첫 신도시', 'https://www.docomomo.sg/happenings/hdb-public-housing-1960-1980-the-first-two-decades'),
    ('data.gov.sg 「Land Area (As At December)」(SingStat·싱가포르 국토청) — 1960년 581.5㎢ → 2025년 말 744.3㎢', 'https://data.gov.sg/datasets/d_0b2c034da121ef8efc71949af1694b4d/view'),
    ('URA(도시재개발청) — 마리나 베이 간척은 1970년대 시작', 'https://www.ura.gov.sg/place-management/placemaking/marina-bay/'),
    ('NLB Infopedia 「Housing and Development Board」 — 1964년 주택 소유 제도, 1968년 CPF로 HDB 집값 납부 허용', 'https://eresources.nlb.gov.sg/infopedia/articles/SIP_1589_2009-10-26.html'),
    ('리콴유 장관 연설(2009.12.13, 국가기록원) — 50년 동안 지은 HDB 90만 채가 모두 임대였다면 다른 사회가 됐을 것', 'https://nas.gov.sg/archivesonline/data/pdfdoc/20091221001.htm'),
    ('sg101.gov.sg 「HDB Ethnic Integration Policy (1989)」 — 1989년 도입, 2010년 인도계·기타 상한 조정', 'https://www.sg101.gov.sg/society/examples/hdb/'),
    ('gov.sg 「HDB’s Ethnic Integration Policy」(2025.3) — 상한이 차면 같은 민족끼리만 거래', 'https://www.gov.sg/article/hdbs-ethnic-integration-policy-why-it-still-matters'),
    ('99.co — 현재 상한(동네/동): 중국계 84/87%, 말레이계 22/25%, 인도계·기타 12/15%', 'https://www.99.co/singapore/insider/ethnic-integration-policy-eip-hdb/'),
    ('싱가포르국립대 리콴유 공공정책대학원(LKYSPP) 2025 — 1989년 도입 배경: 베독·탐피네스 말레이계 30%(전국 약 15%)', 'https://lkyspp.nus.edu.sg/gia/article/a-home-and-a-community-for-every-singaporean'),
    ('국가개발부(MND) 「PM Lee 2018 국경일 연설 발췌」 — 99년 임차, 기간 끝나면 반환', 'https://www.mnd.gov.sg/newsroom/speeches/view/extract-of-speech-by-pm-lee-hsien-loong-at-the-national-day-rally-2018'),
    ('gov.sg 「A home for everyone」 — 99년 임차는 다음 세대를 위해 땅을 돌려쓰기 위한 것, 1967년부터 민간 주거 용지도 99년 이하 임차', 'https://www.gov.sg/article/a-home-for-everyone-maintaining-the-quality-and-value-of-your-flat'),
    ('99.co — VERS: 약 70년 된 단지 대상 주민 투표 매입, 첫 사업 2030년대 초(국가개발부 장관 2025.8.5 발언)', 'https://www.99.co/singapore/insider/vers-sers-chee-hong-tat-2030s/'),
    ('Wikipedia 「The Pinnacle@Duxton」 — 50층, 2009년 12월 13일 완공, HDB', 'https://en.wikipedia.org/wiki/The_Pinnacle@Duxton'),
    ('싱가포르 통계청 Population Trends 2025 — 총인구 611만 명', 'https://www.singstat.gov.sg/publication-resources/population-trends'),
    ('서울 면적 605㎢ — 서울특별시 통계', 'https://data.seoul.go.kr/'),
    ('KAYAK(kayak.co.kr) — 인천→싱가포르 직항 6시간 25분~45분 안팎', 'https://www.kayak.co.kr/'),
    ('주택법 제2조(토지임대부 분양주택 정의) — 국가법령정보센터', 'https://www.law.go.kr/법령/주택법'),
]
