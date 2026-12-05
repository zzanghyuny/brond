import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 — 도시의 비밀 No.010 (CITY-010-DUBAI)
땅이 서울의 6.8배인 두바이는 왜 바다에 야자수 섬을 만들었을까. 가로 본편(LONG) + 쇼츠 3편(S1·S2·S3).
2026.12.1 Paul 승인: 질문 사슬(제목 질문 하나 → 답이 다음 질문을 낳게) · 여성 목소리(선희) · 역사 장면은 기록사진만(AI 재현 없음).
6단: Hook(지난 편 → 바다 위 야자수·세계지도 → 땅은 넓다) → Context(면적·항로) → Origin(크릭 포구 → 1966 석유 → 1972·1979 항구)
     → 숨은 비밀(모자란 건 바닷가 70km → 2001 팜 주메이라 → 2002 프리홀드, 열 명 중 아홉이 외국인) → 반전(더 월드, 대부분 비어 있음)
     → 시사점(한국 새만금) → 시리즈 여정.
위성 화면은 Mapbox(© Mapbox © Maxar). 사이트 글에는 위성 이미지를 넣지 않는다.
shot: ('clip', pexels_id, start) | ('ge', 이미지, 시작배율, 끝배율, 가로이동, 세로이동) | ('anim', name, {opts})
line: (자막, 읽을 문장 또는 None) — 숫자는 읽을 문장에서 한글로 푼다.
"""
PH = '/home/claude/media/photos_db/'
CM = PH + 'cm/'
FIT = PH + 'fit/'
FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_db/'
MBA = '위성 © Mapbox © Maxar'
MM = (54.95, 24.93, 55.42, 25.33)            # '지금 여기' 미니맵 범위(두바이 해안 일대)
STOPS = [('creek', '두바이 크릭'), ('portrashid', '라시드항'), ('jebelali', '제벨알리항'), ('palm', '팜 주메이라'), ('world', '더 월드')]
EP = dict(
    voice='ko-KR-SunHiNeural',   # 2026.12.1 Paul: 도시이야기는 여성 목소리
    question_key='야자수 섬',     # 제목 질문의 열쇠말 — 처음·중간·끝에 다시 나온다(story_check.py)
    story=['땅이 서울의 6.8배인 두바이는, 왜 바다에 야자수 섬을 만들었을까? (뒤로는 사막이 끝없이 넓다)',
           '→ 1960년대 두바이는 크릭(바닷물이 드나드는 물길)을 따라 생긴 작은 포구, 1966년 앞바다에서 석유 발견 → 그런데 석유가 많지 않았다(지금 경제의 1% 미만). 석유 돈은 어디에 썼을까?',
           '→ 셰이크 라시드가 항구부터: 1972년 라시드항, 1979년 제벨알리항(사람이 만든 가장 큰 항구) — 물건이 오가는 길목이 됐다(제벨알리항 옆 바다는 뒤에서 다시) → 그럼 2000년대엔 무엇을 팔았을까, 왜 하필 바다였을까?',
           '→ 모자란 건 땅이 아니라 바닷가(원래 해안선 약 70km) → 2001년 팜 주메이라: 모래 9,400만㎥·바위 700만t, 콘크리트·철근 없이 560ha → 이 비싼 바닷가 집은 누가 샀을까?',
           '→ 2002년 외국인도 집을 영원히 소유(프리홀드), 2006년 법 — 열 명 중 아홉이 외국인, 2010년 828m 부르즈 할리파 → 섬을 만들면 정말 도시가 될까?',
           '→ 반전: 섬 300개로 그린 더 월드는 2008년 금융위기 뒤 대부분 아직 모래뿐 — 그래도 2023년 팜 제벨알리를 다시 짓는다',
           '답: 두바이는 모자란 땅이 아니라 모자란 바닷가를 바다에 그려 넣은 도시 — 한국 새만금(33.9km 방조제, 291㎢)과 비교 → 다음 편은 도쿄'],
    no=10, city='두바이', country='아랍에미리트', slug='dubai', key='db', series_id='CITY-010-DUBAI',
    title='땅이 넓은 두바이는 왜 바다에 야자수 섬을 만들었을까', subtitle='모자란 바닷가를 그려 넣은 도시',
    yt_title='땅이 넓은데 왜 바다에 야자수 섬을 만들었을까 | 두바이(아랍에미리트) · 세계 도시 이야기',
    title_options=['땅이 넓은데 왜 바다에 야자수 섬을 만들었을까 (추천)', '서울 6.8배 땅을 두고, 두바이가 바다를 메운 이유', '섬 300개 세계지도는 왜 아직 모래뿐일까, 두바이 더 월드',
                   '석유가 1%도 안 되는 두바이는 무엇을 팔았을까', '바닷가 70km를 300km 넘게 늘린 도시, 두바이'],
    shorts={'S1': ('바다 위에', '사람이 만든 야자수 섬'), 'S2': ('모자란 건', '땅이 아니라 바닷가'), 'S3': ('섬 300개', '대부분 아직 모래뿐')},
    shorts_title={'S1': '바다 위 야자수 섬, 콘크리트 없이 만들었다 | 두바이(아랍에미리트) · 세계 도시 이야기',
                  'S2': '땅이 서울 6.8배인데 왜 바다에 섬을 만들었을까 | 두바이(아랍에미리트) · 세계 도시 이야기',
                  'S3': '섬 300개로 그린 세계지도, 왜 아직 모래뿐일까 | 두바이(아랍에미리트) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_db/', geo='/home/claude/brond/scripts/dosi/ep10-dubai/geo.json',
    work='/home/claude/work/ep10/', center=(55.27, 25.20),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['palm', 'world'],
    minimap_layers=['palm', 'world'], minimap_rivers=[],
    names={'LONG': 'dubai-dosi-10-youtube', 'S1': 'dubai-dosi-10-shorts-palm', 'S2': 'dubai-dosi-10-shorts-coast',
           'S3': 'dubai-dosi-10-shorts-world'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(NASA · Imre Solt · Noor Ali · Patche99z 외)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/dubai-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)',
                   'NASA(2003), 「Palm Island ISS006-E-35516」 · Public domain · Wikimedia Commons',
                   'NASA(2010), 「Artificial Archipelagos, Dubai ISS022-E-024940」 · Public domain · Wikimedia Commons',
                   'Noor Ali(1960년대 중반), 「AlRas Deira Mid1960s」 · Public domain · Wikimedia Commons',
                   'Patche99z(1965), 「1965 Dubai airport」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Imre Solt(2007), 「Port Rashid on 1 May 2007」·「Port Jebel Ali on 1 May 2007」·「The World on 1 May 2007」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'NASA Goddard(Landsat), 「Landsat View, Dubai, United Arab Emirates」 · Public domain · Wikimedia Commons',
                   'Gavin from Dublin(2005), 「Burj Dubai as of Dec 2005」 · CC BY-SA 2.0 · Wikimedia Commons'],
    yt_intro='두바이는 땅이 4,114㎢, 서울의 약 6.8배예요. 그런데도 바다에 모래를 부어 야자수 모양 섬(팜 주메이라)과 섬 300개짜리 세계지도(더 월드)를 만들었죠. 크릭을 따라 생긴 작은 포구, 1966년 석유 발견과 1972년 라시드항·1979년 제벨알리항, 원래 70km쯤이던 바닷가, 2002년 외국인 프리홀드, 그리고 아직 대부분 모래뿐인 더 월드까지 — 땅이 넓은 도시가 왜 바다에 섬을 그렸는지 질문을 따라가 봤어요.',
    shorts_desc={'S1': '두바이 앞바다의 팜 주메이라는 2001년 6월 공사를 시작한 사람이 만든 섬이에요. 바닷모래 약 9,400만㎥와 바위 약 700만t을 쌓았고 콘크리트도 철근도 쓰지 않았어요. 그렇게 약 560ha(축구장 600개쯤) 새 땅이 생겼죠. 그런데 두바이 땅은 4,114㎢, 서울의 약 6.8배예요.\n출처: Nakheel(2007 보도자료, Zawya), The National(2023), 두바이 정부 포털(dubai.ae)',
                 'S2': '두바이는 땅이 서울의 약 6.8배인데도 바다에 섬을 만들었어요. 원래 해안선이 약 70km였거든요. 개발사 나킬은 섬과 물가 사업으로 바닷가를 300km 넘게 늘렸다고 밝혀요. 2002년부터 정해진 곳에선 외국인도 집을 소유할 수 있게 했고, 두바이 주민 10명 중 9명은 외국인이에요(2016년 91.3%).\n출처: Nakheel, dubai.ae, 두바이 통계센터(GLMM 인용), 두바이 토지부 법령',
                 'S3': '두바이 앞바다 더 월드는 섬 약 300개로 세계지도를 그린 곳이에요. 2003년 공사를 시작해 2008년까지 섬의 60%가 팔렸지만, 금융위기 뒤 지금도 섬 대부분이 비어 있어요. 한국 새만금은 33.9km 방조제 안에 291㎢ 땅을 만들고 있죠.\n출처: Gulf News, AGBI(2024), 국토교통부 새만금 Q&A'},
    thumbs=dict(LONG=dict(img=CM + 'px_palm.jpg', cx=0.5, lines=['땅이 넓은데', '왜 바다에', '섬을 만들었을까'], sub='두바이 땅 서울의 ', accent='6.8배', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'c02_world07a.jpg', cx=0.5, lines=['섬 300개', '세계지도는', '왜 아직 모래뿐일까'], sub='더 월드 · 2003년 착공 ', accent='300개', credit='사진 Imre Solt(2007) · CC BY-SA 3.0'),
                LONG_C=dict(img=CM + 'c06_alras60s.jpg', cx=0.5, lines=['작은 포구가', '바다에 섬을', '그리기까지'], sub='원래 바닷가 ', accent='약 70km', credit='사진 Noor Ali(1960년대) · Public domain'),
                S1=dict(kind='photo', img=CM + 'px_palm.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='야자수 섬', small='콘크리트 없이 모래로 만들었다'),
                S2=dict(kind='photo', img=CM + 'px_beach.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='약 70km', small='두바이의 원래 바닷가'),
                S3=dict(kind='photo', img=CM + 'c02_world07a.jpg', credit='사진 Imre Solt · CC BY-SA 3.0', cx=0.5, cy=0.5, big='300개', small='섬 대부분이 아직 모래뿐')),
)
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'

# 바닷가를 늘린 섬: 크릭 → 라시드항 → 제벨알리항, 그리고 바다에 그린 팜 주메이라·더 월드
COAST = ('anim', 'map', dict(bounds=(54.98, 24.96, 55.40, 25.31), city_land=True,
    layers=[dict(g='palm', color='brass', width=2.0, alpha=1.0, fill=0.55, at=1, label=('팜 주메이라(2001~)', 55.085, 25.140), lcolor='brass'),
            dict(g='world', color='brass', width=2.0, alpha=1.0, fill=0.55, at=1, d=0.6, label=('더 월드(2003~)', 55.150, 25.275), lcolor='brass')],
    markers=[dict(p='creek', label='크릭(옛 포구)', at=0, color='ink', r=6, off=(1, -0.9), anchor='lm', lcolor='ink', size=24),
             dict(p='jebelali', label='제벨알리항(1979)', at=0, color='ink', r=6, off=(1, 0.9), anchor='lm', lcolor='ink', size=24)],
    texts=[dict(s='페르시아만', p=(55.04, 25.25), at=0, size=26, color='soft', alpha=0.8), dict(s='사막', p=(55.30, 25.02), at=0, size=26, color='soft', alpha=0.8)],
    side=dict(title=('두바이의 원래 바닷가', 0), big=('약 70km', 0), sub=('섬과 물가로', 1), sub2=('300km 넘게 늘림(나킬)', 1))))

# 시리즈 여정(마무리 장면): 지금까지 나온 편과 다음 편
_SER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series', '')   # 편마다 썸네일 ep<N>.jpg(가로 640px)
SERIES = dict(bounds=(-180, -45, 182, 66), title='브동산 세계 도시 이야기', sub='지금까지 열 도시 · 다음은 No.011', tw=180,
    eps=[dict(no=1, name='호치민', lon=106.70, lat=10.78, thumb=_SER + 'ep1.jpg', off=(1, 0.2)),
         dict(no=2, name='충칭', lon=106.55, lat=29.56, thumb=_SER + 'ep2.jpg', off=(-0.75, -1)),
         dict(no=3, name='멕시코시티', lon=-99.13, lat=19.43, wrap=True, thumb=_SER + 'ep3.jpg', off=(0.6, 1)),
         dict(no=4, name='브라질리아', lon=-47.88, lat=-15.79, thumb=_SER + 'ep4.jpg', off=(1, 0.3)),
         dict(no=5, name='바쿠', lon=49.87, lat=40.38, thumb=_SER + 'ep5.jpg', off=(-0.6, -1)),
         dict(no=6, name='카트만두', lon=85.32, lat=27.71, thumb=_SER + 'ep6.jpg', off=(-0.8, 1)),
         dict(no=7, name='라스베이거스', lon=-115.14, lat=36.17, wrap=True, thumb=_SER + 'ep7.jpg', off=(1, -0.2)),
         dict(no=8, name='구룡성채', lon=114.19, lat=22.33, thumb=_SER + 'ep8.jpg', off=(1, -0.6)),
         dict(no=9, name='싱가포르', lon=103.82, lat=1.35, thumb=_SER + 'ep9.jpg', off=(-0.6, 1.2)),
         dict(no=10, name='두바이', lon=55.27, lat=25.20, thumb=_SER + 'ep10.jpg', off=(-1.4, 0.4))],
    next=dict(no=11, name='도쿄', country='일본', lon=139.69, lat=35.69, off=(-0.2, -1.7)))

LONG = [
  # 2026.12.1 Paul: 질문 사슬. 제목 질문 → 답이 다음 질문을 낳게, 장면 첫 줄은 앞 장면과 잇는 말로.
  # ── HOOK: 지난 편과 잇는 질문 → 바다 위 야자수 → 그런데 땅은 넓다 → 제목 질문(1회째)
  dict(chap='오프닝', loc='palm', title=True, shots=[('clip', '19444055', 0)], lines=[
    ('싱가포르는 나라가 땅을 쥐고 집을 지어 주는 도시였죠.', None),
    ('그럼 땅이 모자라자 바다에 땅을 그려 넣은 도시는, 어떤 모양일까요?', None)]),
  dict(chap='오프닝', loc='palm', attrib='국제우주정거장에서 본 두바이(2010) · NASA · Public domain' + WC, shots=[('ge', FIT + 'c10_iss2010.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='2010', t2='우주에서 본 두바이 앞바다'), lines=[
    ('그 답에 가장 가까운 곳이 두바이예요. 우주에서 보면, 바다 위에 야자수와 세계지도가 떠 있죠.', None),
    ('모두 사람이 모래를 부어 만든 섬이에요.', None)]),
  dict(chap='오프닝', loc='dubai', attrib=PEX, shots=[('clip', '8865773', 2), ('clip', '30062481', 3)], lines=[
    ('그런데 정말 땅이 모자랐을까요? 두바이 뒤로는, 사막이 끝없이 펼쳐져 있어요.', None)]),
  # ── CONTEXT: 질문을 키우는 정보만(얼마나 큰가 → 어디인가 → 제목 질문)
  dict(chap='오프닝', chapter='01  얼마나 큰 도시일까', attrib=OSM, note=SELF + ' · 면적 dubai.ae · 서울 605㎢ · 인구 두바이 데이터통계청(2025년 말)', shots=[('anim', 'overlay', dict(
      city='db', seoul_at=(55.42, 24.98), city_label='두바이 4,114㎢', city_label_at=(55.20, 24.62),
      side=dict(title=('두바이(토후국)', 0), big=('4,114㎢', 0), sub=('서울의 약 6.8배', 0), sub2=('인구 458만 명(2025년 말)', 1))))], lines=[
    ('먼저 크기부터 볼게요. 두바이 땅은 4,114㎢, 서울의 6.8배쯤이에요.', '먼저 크기부터 볼게요. 두바이 땅은 사천백십사 제곱킬로미터, 서울의 육 점 팔 배쯤이에요.'),
    ('여기에 458만 명이 살아요.', '여기에 사백오십팔만 명이 살아요.')]),
  dict(chap='오프닝', chapter='02  어디에 있을까', attrib=OSM, shots=[('anim', 'flight', dict(
      bounds=(46.0, 10.0, 134.0, 50.0), via=[], dest='dxb', dest_label='두바이',
      side=dict(title=('인천 → 두바이', 0), big=('약 9시간 반', 0), sub=('직항 9시간 30분 안팎', 0), sub2=('거리 약 6,730km', 0))))], lines=[
    ('그리고 인천에서 직항으로 9시간 반쯤, 페르시아만 바닷가에 있는 도시예요.', '그리고 인천에서 직항으로 아홉 시간 반쯤, 페르시아만 바닷가에 있는 도시예요.'),
    ('땅이 이렇게 넓은데, 두바이는 왜 바다에 야자수 섬을 만들었을까요?', None)]),
  dict(chap='오프닝', loc='creek', attrib='알라스·데이라 · 사진 Noor Ali(1960년대 중반) · Public domain' + WC, shots=[('ge', FIT + 'c06_alras60s.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=1, t1='1960년대', t2='크릭을 따라 생긴 포구'), lines=[
    ('답을 찾으려면, 섬이 생기기 훨씬 전으로 가 봐야 해요.', None),
    ('1960년대 두바이는, 바닷물이 드나드는 물길 크릭을 따라 생긴 작은 포구였어요.', '천구백육십 년대 두바이는, 바닷물이 드나드는 물길 크릭을 따라 생긴 작은 포구였어요.')]),
  # ── ORIGIN: 크릭 → 1966 석유 → 그런데 많지 않았다 → 석유 돈은 어디에?
  dict(chap='1  작은 포구는 어떻게 커졌을까', chapter='1 / 6  작은 포구는 어떻게 커졌을까', here=0, loc='creek', attrib=PEX, shots=[('clip', '14918327', 3)], lines=[
    ('그 크릭엔 지금도 작은 나무배가 사람을 실어 날라요.', None),
    ('배와 장사꾼이 오가던 이 물길이, 두바이의 시작이었죠.', None)]),
  dict(chap='1  작은 포구는 어떻게 커졌을까', loc='dubai', attrib='사진 Patche99z(1965) · CC BY-SA 3.0' + WC, shots=[('ge', FIT + 'c11_air1965.jpg', 1.0, 1.1, 0.0, 0.0)],
       caption=dict(line=0, t1='1965', t2='두바이 공항'), lines=[
    ('그때 두바이는 공항도 이랬어요. 1965년, 모래 위에 건물 몇 채뿐이었죠.', '그때 두바이는 공항도 이랬어요. 천구백육십오년, 모래 위에 건물 몇 채뿐이었죠.'),
    ('그런데 이듬해, 앞바다에서 석유가 나와요.', None)]),
  dict(chap='1  작은 포구는 어떻게 커졌을까', note='u.ae(UAE 정부 포털) · Gulf News · Zawya(셰이크 아흐메드 발언)', shots=[('anim', 'card', dict(title='두바이와 석유',
      items=[('1966', '앞바다 파테 유전 발견', 0), ('1969', '첫 원유 수출', 0), ('1% 미만', '지금 두바이 경제에서 석유', 1)],
      src='u.ae · Gulf News · Zawya'))], lines=[
    ('그 유전이 1966년에 찾은 파테 유전이에요. 1969년엔 첫 원유를 배에 실어 보냈죠.', '그 유전이 천구백육십육년에 찾은 파테 유전이에요. 천구백육십구년엔 첫 원유를 배에 실어 보냈죠.'),
    ('그런데 두바이 석유는 많지 않았어요. 지금은 경제에서 석유가 1%도 안 돼요.', '그런데 두바이 석유는 많지 않았어요. 지금은 경제에서 석유가 일 퍼센트도 안 돼요.')]),
  dict(chap='1  작은 포구는 어떻게 커졌을까', loc='creek', attrib=PEX, shots=[('clip', '30190667', 6)], lines=[
    ('그렇다면 많지 않은 석유 돈을, 두바이는 어디에 썼을까요?', None)]),
  # ── 숨은 비밀 1: 항구(1972 라시드항 → 1979 제벨알리항, 제벨알리 옆 바다 복선)
  dict(chap='2  석유 돈은 어디에 썼을까', chapter='2 / 6  석유 돈은 어디에 썼을까', here=1, loc='portrashid', attrib='라시드항 · 사진 Imre Solt(2007) · CC BY-SA 3.0' + WC,
       shots=[('ge', FIT + 'c04_rashid07.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=1, t1='1972', t2='라시드항 개항'), lines=[
    ('답은 항구예요. 당시 통치자 셰이크 라시드는, 석유 돈으로 항구부터 지었어요.', None),
    ('1972년, 크릭 입구 옆에 라시드항이 문을 열었죠.', '천구백칠십이년, 크릭 입구 옆에 라시드항이 문을 열었죠.')]),
  dict(chap='2  석유 돈은 어디에 썼을까', here=2, loc='jebelali', attrib='제벨알리항 · 사진 Imre Solt(2007) · CC BY-SA 3.0' + WC, shots=[('ge', FIT + 'c05_jebel07.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='1979.2.26', t2='제벨알리항 개항'), lines=[
    ('그리고 1979년 2월, 시내에서 40km 떨어진 바닷가에 제벨알리항이 문을 열었어요.', '그리고 천구백칠십구년 이월, 시내에서 사십 킬로미터 떨어진 바닷가에 제벨알리항이 문을 열었어요.'),
    ('사람이 만든 항구로는, 세계에서 가장 큰 항구예요.', None),
    ('이 항구 옆 바다는, 뒤에서 다시 나와요.', None)]),
  dict(chap='2  석유 돈은 어디에 썼을까', loc='jebelali', attrib=PEX, shots=[('clip', '11336233', 2), ('clip', '11336228', 3)], lines=[
    ('그렇게 두바이는, 바다를 고쳐 물건이 오가는 길목이 됐어요.', None),
    ('그리고 2000년대, 이번엔 바다에 섬을 그리기 시작해요. 땅이 넓은데, 왜 하필 바다였을까요?', '그리고 이천 년대, 이번엔 바다에 섬을 그리기 시작해요. 땅이 넓은데, 왜 하필 바다였을까요?')]),
  # ── 숨은 비밀 2: 모자란 건 바닷가(70km) → 팜 주메이라
  dict(chap='3  땅이 넓은데 왜 바다였을까', chapter='3 / 6  땅이 넓은데 왜 바다였을까', loc='palm', attrib=PEX, shots=[('clip', '10593888', 2)], lines=[
    ('사막 땅은 넓어도, 바닷가는 길지 않았거든요.', None),
    ('두바이의 원래 해안선은 70km쯤이에요.', '두바이의 원래 해안선은 칠십 킬로미터쯤이에요.')]),
  dict(chap='3  땅이 넓은데 왜 바다였을까', attrib=OSM, note=SELF + ' · 해안선 길이 나킬(Nakheel) 공식 소개', shots=[COAST], lines=[
    ('그래서 바닷가 집과 호텔을 더 지으려면, 바닷가부터 늘려야 했어요.', None),
    ('바다에 야자수 섬을 그린 이유예요. 잎이 많을수록, 바다에 닿는 땅이 길어지니까요.', None)]),
  dict(chap='3  땅이 넓은데 왜 바다였을까', here=3, loc='palm', attrib='국제우주정거장에서 본 공사 중인 팜 주메이라(2003) · NASA · Public domain' + WC, shots=[('ge', FIT + 'c01_iss2003.jpg', 1.0, 1.2, 0.0, 0.0)],
       caption=dict(line=0, t1='2001.6', t2='팜 주메이라 착공'), lines=[
    ('그 첫 섬이 팜 주메이라예요. 2001년 6월 공사를 시작했고, 이건 2003년 우주에서 찍은 모습이에요.', '그 첫 섬이 팜 주메이라예요. 이천일년 유월 공사를 시작했고, 이건 이천삼년 우주에서 찍은 모습이에요.')]),
  dict(chap='3  땅이 넓은데 왜 바다였을까', here=3, loc='palm', note='Nakheel 2007 보도자료(Zawya) · The National(2023)', shots=[('anim', 'card', dict(title='팜 주메이라는 무엇으로 만들었을까',
      items=[('9,400만㎥', '바닷모래', 0), ('700만t', '바위', 0), ('0', '콘크리트 · 철근', 1), ('560ha', '새로 생긴 땅(축구장 600개쯤)', 1)],
      src='Nakheel「The Palm Jumeirah background」(2007) · The National(2023)'))], lines=[
    ('그 섬엔 바닷모래 9,400만㎥와 바위 700만t을 쌓았는데, 콘크리트도 철근도 쓰지 않았어요.', '그 섬엔 바닷모래 구천사백만 세제곱미터와 바위 칠백만 톤을 쌓았는데, 콘크리트도 철근도 쓰지 않았어요.'),
    ('그렇게 축구장 600개쯤 되는 땅이 바다 위에 생겼죠.', '그렇게 축구장 육백 개쯤 되는 땅이 바다 위에 생겼죠.')]),
  dict(chap='3  땅이 넓은데 왜 바다였을까', loc='palm', attrib=PEX, shots=[('clip', '10518489', 2)], lines=[
    ('이제 야자수 잎마다 집이 늘어서, 집 앞이 곧 바닷가예요.', None),
    ('그런데 이 비싼 바닷가 집은, 누가 샀을까요?', None)]),
  # ── 숨은 비밀 3: 세계에 팔았다(2002 프리홀드 → 열 명 중 아홉이 외국인)
  dict(chap='4  누가 그 섬을 샀을까', chapter='4 / 6  누가 그 섬을 샀을까', loc='palm', attrib=PEX, shots=[('clip', '8396975', 2)], lines=[
    ('답은 세계예요. 2002년, 두바이는 정해진 곳에선 외국인도 땅과 집을 영원히 가질 수 있게 했어요.', '답은 세계예요. 이천이년, 두바이는 정해진 곳에선 외국인도 땅과 집을 영원히 가질 수 있게 했어요.'),
    ('이걸 프리홀드라고 해요. 2006년엔 법으로 정했죠.', '이걸 프리홀드라고 해요. 이천육년엔 법으로 정했죠.')]),
  dict(chap='4  누가 그 섬을 샀을까', note='두바이 법령 2006년 제7호(dlp.dubai.gov.ae) · 두바이 통계센터(2016, GLMM) · 두바이 데이터통계청(2025)', shots=[('anim', 'card', dict(title='두바이에 사는 사람',
      items=[('2002', '외국인 프리홀드 허용', 0), ('91.3%', '외국인 비율(2016)', 1), ('458만 명', '인구(2025년 말)', 0)],
      src='Law No. 7 of 2006 · Dubai Statistics Center(2016) · Dubai Data and Statistics Establishment'))], lines=[
    ('그래서 두바이는, 열 명 중 아홉이 외국인인 도시가 됐어요.', None)]),
  dict(chap='4  누가 그 섬을 샀을까', loc='dubai', attrib='공사 중인 부르즈 두바이 · 사진 Gavin from Dublin(2005) · CC BY-SA 2.0' + WC, shots=[('ge', FIT + 'c23_burj05.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='2010', t2='828m 부르즈 할리파 개장'), lines=[
    ('그리고 2010년엔 세계에서 가장 높은 828m 빌딩, 부르즈 할리파도 문을 열었죠.', '그리고 이천십년엔 세계에서 가장 높은 팔백이십팔 미터 빌딩, 부르즈 할리파도 문을 열었죠.'),
    ('그럼 섬을 만들면, 사람이 오고 도시가 되는 걸까요?', None)]),
  # ── 반전: 더 월드(300개 섬, 2008 금융위기 뒤 대부분 비어 있음) → 그래도 팜 제벨알리
  dict(chap='반전  섬을 만들면 도시가 될까', chapter='반전  섬을 만들면 도시가 될까', here=4, loc='world', attrib='더 월드 · 사진 Imre Solt(2007) · CC BY-SA 3.0' + WC,
       shots=[('ge', FIT + 'c02_world07a.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='2003~', t2='섬 300개로 그린 세계지도'), lines=[
    ('그 답은 바로 옆 바다에 있어요. 섬 300개로 세계지도를 그린, 더 월드예요.', '그 답은 바로 옆 바다에 있어요. 섬 삼백 개로 세계지도를 그린, 더 월드예요.'),
    ('2003년 공사를 시작해, 2008년까지 섬의 60%가 팔렸어요.', '이천삼년 공사를 시작해, 이천팔년까지 섬의 육십 퍼센트가 팔렸어요.')]),
  dict(chap='반전  섬을 만들면 도시가 될까', here=4, loc='world', attrib=MBA, shots=[('ge', MB + 'm2_world.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
    ('그런데 2008년, 세계 금융위기가 닥쳤어요.', '그런데 이천팔년, 세계 금융위기가 닥쳤어요.'),
    ('공사를 시작한 지 20년이 넘은 지금도, 섬 대부분은 모래뿐이에요.', '공사를 시작한 지 이십 년이 넘은 지금도, 섬 대부분은 모래뿐이에요.'),
    ('섬을 만든다고, 저절로 도시가 되진 않았던 거예요.', None)]),
  dict(chap='반전  섬을 만들면 도시가 될까', here=2, loc='jebelali', attrib=MBA, note='두바이 미디어오피스(2023.5.31)', shots=[('ge', MB + 'm3_jebelali.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='2023', t2='팜 제벨알리 새 계획'), lines=[
    ('그래도 두바이는 멈추지 않았어요. 앞에서 본 제벨알리항 옆, 2008년 멈췄던 야자수 섬을 다시 짓고 있죠.', '그래도 두바이는 멈추지 않았어요. 앞에서 본 제벨알리항 옆, 이천팔년 멈췄던 야자수 섬을 다시 짓고 있죠.'),
    ('바닷가를 110km 더 늘려, 3만 5천 가구가 살 섬이에요.', '바닷가를 백십 킬로미터 더 늘려, 삼만 오천 가구가 살 섬이에요.')]),
  # ── INSIGHT: 다녀온 곳 다시 보기 → 제목 질문의 답 → 한국과 연결 → 질문 → 다음 편(도쿄)
  dict(chap='마무리', chapter='마무리  두바이가 남긴 답', attrib=OSM, note=SELF, shots=[('anim', 'recap', dict(bounds=(54.98, 24.96, 55.40, 25.31), stops=STOPS, far=[],
      layers=[dict(g='palm', color='brass', width=1.4, alpha=0.9, fill=0.45), dict(g='world', color='brass', width=1.4, alpha=0.9, fill=0.45)],
      offsets={1: (1, -0.9), 2: (1, 0.9), 3: (1, 0.9), 4: (-1, 0.9), 5: (-1, -0.9)},
      side=dict(title=('두바이를 만든 것', 0), big=('다섯 곳', 0), sub=('크릭 → 더 월드', 0))))], lines=[
    ('이제 처음 질문으로 돌아가 볼게요.', None),
    ('크릭의 작은 포구, 라시드항과 제벨알리항, 야자수 섬, 그리고 아직 비어 있는 세계지도.', None)]),
  dict(chap='마무리', loc='palm', attrib=PEX, shots=[('clip', '11644547', 2)], lines=[
    ('결국 땅이 넓은 두바이가 바다에 야자수 섬을 만든 건, 석유 다음에 팔 바닷가를 만들기 위해서였어요.', None),
    ('두바이는 모자란 땅이 아니라, 모자란 바닷가를 그려 넣은 도시였죠.', None)]),
  dict(chap='마무리', note='국토교통부 새만금 Q&A · 서울 605㎢', shots=[('anim', 'card', dict(title='한국에도 바다를 막아 만든 땅',
      items=[('33.9km', '새만금 방조제', 0), ('291㎢', '새로 만드는 땅(서울의 약 절반)', 1), ('409㎢', '호수까지 합친 넓이(서울의 약 3분의 2)', 0)],
      src='국토교통부 새만금 Q&A'))], lines=[
    ('그럼 한국은 어떨까요. 한국에도 바다를 막아 만든 땅이 있죠. 새만금은 33.9km 방조제 안에, 서울 절반쯤 되는 땅을 만들고 있어요.', '그럼 한국은 어떨까요. 한국에도 바다를 막아 만든 땅이 있죠. 새만금은 삼십삼 점 구 킬로미터 방조제 안에, 서울 절반쯤 되는 땅을 만들고 있어요.'),
    ('바다를 메운 땅에 무엇이 들어서야, 도시가 될까요?', None)]),
  dict(chap='마무리', end=True, attrib='Natural Earth', note=SELF, shots=[('anim', 'series', SERIES)], lines=[
    ('브동산 세계 도시 이야기는 호치민에서 시작해 싱가포르를 지나, 열 번째 도시 두바이까지 왔어요.', None),
    ('다음 도시는, 일본의 수도 도쿄예요.', None)]),
]

# ───────── 쇼츠 3편 (1080×1920, 30~60초, 각각 혼자 봐도 이해되게). hl = 자막에서 황동색으로 칠할 말
S1 = [   # A: 바다 위 야자수 섬, 콘크리트 없이
  dict(tag='두바이 앞바다', attrib=PEX, loc='palm', shots=[('clip', '19444055', 2)], lines=[
      ('두바이 바다엔, 사람이 만든 야자수 섬이 있어요.', None, '야자수 섬')]),
  dict(tag='2010년 · 우주에서', attrib='NASA · Public domain', loc='palm', shots=[('ge', FITS + 'c10_iss2010.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('우주에서 보면, 야자수와 세계지도가 바다에 떠 있죠.', None, '세계지도')]),
  dict(tag='2003년 · 공사 중', attrib='NASA · Public domain', loc='palm', shots=[('ge', FITS + 'c01_iss2003.jpg', 1.0, 1.25, 0.0, 0.0)],
       bubble=dict(line=0, t1='2001.6', t2='팜 주메이라 착공'), lines=[
      ('공사는 2001년 6월에 시작됐어요.', '공사는 이천일년 유월에 시작됐어요.', '2001년')]),
  dict(tag='팜 주메이라', loc='palm', shots=[('anim', 'card', dict(title='무엇으로 만들었을까', items=[('9,400만㎥', '바닷모래', 0), ('700만t', '바위', 0), ('0', '콘크리트 · 철근', 1)],
       src='Nakheel(2007)'))], lines=[
      ('바닷모래 9,400만㎥와 바위 700만t, 콘크리트도 철근도 없이요.', '바닷모래 구천사백만 세제곱미터와 바위 칠백만 톤, 콘크리트도 철근도 없이요.', '콘크리트도 철근도')]),
  dict(tag='야자수 잎마다 집', attrib=PEX, loc='palm', shots=[('clip', '10518489', 3)],
       sticker=dict(line=0, delay=0.8, t1='축구장 600개', t2='바다 위에 생긴 땅'), lines=[
      ('그렇게 축구장 600개쯤 땅이 생겼고, 잎마다 집 앞이 바닷가예요.', '그렇게 축구장 육백 개쯤 땅이 생겼고, 잎마다 집 앞이 바닷가예요.', '600개')]),
  dict(tag='두바이 뒤엔 사막', attrib=PEX, loc='dubai', shots=[('clip', '8865817', 3)], lines=[
      ('그런데 두바이는, 땅이 서울의 6.8배나 되는 도시예요.', '그런데 두바이는, 땅이 서울의 육 점 팔 배나 되는 도시예요.', '6.8배')]),
  dict(tag='두바이', loc='palm', end=True, shots=[('clip', '8396975', 3)], lines=[('땅이 넓은데 왜 바다에 섬을 그렸을까, 본편에서 이어져요.', None, '본편')]),
]
S2 = [   # B: 모자란 건 땅이 아니라 바닷가
  dict(tag='두바이 · 사막', attrib=PEX, loc='dubai', shots=[('clip', '8865773', 3)], lines=[
      ('두바이는 땅이 서울의 6.8배인데도, 바다에 섬을 만들었어요.', '두바이는 땅이 서울의 육 점 팔 배인데도, 바다에 섬을 만들었어요.', '6.8배')]),
  dict(tag='두바이 바닷가', attrib=PEX, loc='palm', shots=[('clip', '10593888', 3)], lines=[
      ('모자란 건 땅이 아니라, 바닷가였거든요.', None, '바닷가')]),
  dict(tag='해안선', loc='palm', shots=[('anim', 'card', dict(title='두바이 바닷가', items=[('약 70km', '원래 해안선', 0), ('300km+', '섬과 물가로 늘린 바닷가', 1)],
       src='Nakheel 공식 소개'))], lines=[
      ('원래 해안선은 70km쯤. 섬을 만들어 300km 넘게 늘렸어요.', '원래 해안선은 칠십 킬로미터쯤. 섬을 만들어 삼백 킬로미터 넘게 늘렸어요.', '300km')]),
  dict(tag='석유 1% 미만', attrib=PEX, loc='creek', shots=[('clip', '7606888', 2)],
       bubble=dict(line=0, t1='1% 미만', t2='지금 두바이 경제에서 석유'), lines=[
      ('석유가 많지 않던 두바이는, 바닷가를 팔기로 한 거죠.', None, '바닷가를')]),
  dict(tag='2002년 · 프리홀드', attrib=PEX, loc='palm', shots=[('clip', '31676969', 3)], lines=[
      ('2002년부터는, 외국인도 섬의 집을 영원히 가질 수 있게 했어요.', '이천이년부터는, 외국인도 섬의 집을 영원히 가질 수 있게 했어요.', '외국인도')]),
  dict(tag='열 명 중 아홉', attrib=PEX, loc='dubai', shots=[('clip', '4407267', 2)], lines=[
      ('그래서 지금 두바이는, 열 명 중 아홉이 외국인이에요.', None, '열 명 중 아홉')]),
  dict(tag='두바이', loc='dubai', end=True, shots=[('clip', '11095788', 4)], lines=[('바닷가를 그려 넣은 도시 이야기, 본편에서 이어져요.', None, '본편')]),
]
S3 = [   # C: 섬을 만든다고 도시가 될까 — 반전·한국 비교
  dict(tag='더 월드 · 2007', attrib='사진 Imre Solt · CC BY-SA 3.0', loc='world', shots=[('ge', FITS + 'c02_world07a.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('두바이 바다엔, 섬 300개로 그린 세계지도가 있어요.', '두바이 바다엔, 섬 삼백 개로 그린 세계지도가 있어요.', '300개')]),
  dict(tag='2003년 착공', attrib='NASA Goddard(Landsat) · Public domain', loc='world', shots=[('ge', FITS + 'c14_landsat.jpg', 1.0, 1.4, 0.0, 0.0)],
       bubble=dict(line=0, t1='60%', t2='2008년까지 팔린 섬'), lines=[
      ('2003년 공사를 시작해, 2008년까지 섬의 60%가 팔렸죠.', '이천삼년 공사를 시작해, 이천팔년까지 섬의 육십 퍼센트가 팔렸죠.', '60%')]),
  dict(tag='2008년 금융위기', attrib=MBA, loc='world', shots=[('ge', MB + 'm2_world.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('그런데 2008년 금융위기가 닥쳤고,', '그런데 이천팔년 금융위기가 닥쳤고,', '2008년'),
      ('공사 20년이 넘은 지금도, 섬 대부분은 모래뿐이에요.', '공사 이십 년이 넘은 지금도, 섬 대부분은 모래뿐이에요.', '모래뿐')]),
  dict(tag='섬과 도시', attrib=PEX, loc='world', shots=[('clip', '10567966', 2)], lines=[
      ('섬을 만든다고, 저절로 도시가 되진 않은 거죠.', None, '저절로')]),
  dict(tag='한국은?', loc='dubai', shots=[('anim', 'card', dict(title='한국 새만금', items=[('33.9km', '방조제', 0), ('291㎢', '새로 만드는 땅', 1)],
       src='국토교통부 새만금 Q&A'))], lines=[
      ('한국 새만금도 33.9km 방조제 안에, 291㎢ 땅을 만들고 있어요.', '한국 새만금도 삼십삼 점 구 킬로미터 방조제 안에, 이백구십일 제곱킬로미터 땅을 만들고 있어요.', '291㎢'),
      ('서울의 절반쯤 되는 넓이예요.', None, '절반')]),
  dict(tag='두바이', loc='palm', end=True, shots=[('clip', '11644547', 3)], lines=[('바다를 메운 땅, 무엇이 들어서야 도시가 될까요?', None, '도시')]),
]

TAGS = ['두바이', '아랍에미리트', '세계 도시 이야기', '도시의 비밀', '팜 주메이라', '더 월드', '인공섬', '간척', '프리홀드', '제벨알리항',
        '부르즈 할리파', '새만금', '도시이야기', '브동산']

# 설명란·글에 쓰는 숫자 출처
SOURCES = [
    ('두바이 정부 포털(dubai.ae) 「Dubai fact sheet」 — 두바이 토후국 면적 4,114㎢', 'https://www.dubai.ae/'),
    ('두바이 데이터통계청(Dubai Data and Statistics Establishment) 발표(WAM·Gulf News 보도) — 2025년 말 인구 약 458만 명', 'https://gulfnews.com/uae'),
    ('두바이 통계센터(2016, GLMM 인용) — 두바이 거주자 중 외국인 91.3%', 'https://gulfmigration.grc.net/'),
    ('Emirates(emirates.com) — 인천→두바이 직항 약 9시간 30분', 'https://www.emirates.com/kr/korean/'),
    ('u.ae(아랍에미리트 정부 포털)·Gulf News — 1966년 파테 유전 발견, 1969년 9월 첫 원유 수출', 'https://u.ae/en/about-the-uae/the-uae-government'),
    ('Zawya — 두바이 경제에서 석유 비중 1% 미만(셰이크 아흐메드 빈 사이드 알 막툼 발언)', 'https://www.zawya.com/'),
    ('DEWA·Gulf News — 라시드항 1972년 10월 개항, 셰이크 라시드 통치 1958~1990', 'https://gulfnews.com/'),
    ('Gulf News·The National — 제벨알리항 1979년 2월 26일 개항(엘리자베스 2세 여왕), 시내에서 약 40km, 사람이 만든 가장 큰 항구', 'https://www.thenationalnews.com/'),
    ('Nakheel 공식 소개 — 두바이 원래 해안선 70km, 나킬의 물가 사업으로 300km 넘게 늘어남', 'https://nakheel.com/world-of-nakheel'),
    ('Nakheel 「The Palm Jumeirah background」(2007, Zawya) — 바닷모래 9,400만㎥·바위 700만t, 콘크리트·철근 없이', 'https://www.zawya.com/en/press-release/the-palm-jumeirah-background-qz6lhnmb'),
    ('The National(2023.6.16) 「Timeframe: When construction on Palm Jumeirah began 22 years ago」 — 2001년 6월 착공, 560ha(축구장 600개)', 'https://thenationalnews.com/weekend/2023/06/16/timeframe-when-construction-on-palm-jumeirah-began-22-years-ago'),
    ('Britannica 「Palm Jumeirah」 — 560ha 이상 새 땅, 지름 약 5km', 'https://www.britannica.com/topic/Palm-Jumeirah'),
    ('두바이 법령 2006년 제7호(부동산 등기법, dlp.dubai.gov.ae) · 2006년 규정 제3호(외국인 소유 허용 지역) — 2002년 5월 외국인 프리홀드 허용 이후 법제화', 'https://dlp.dubai.gov.ae/'),
    ('Guinness World Records 「Tallest building」 — 부르즈 할리파 828m, 2010년 1월 4일 개장', 'https://www.guinnessworldrecords.com/world-records/tallest-building'),
    ('Gulf News — 더 월드 섬 약 300개, 2003년 착공, 2008년까지 60% 판매', 'https://gulfnews.com/'),
    ('AGBI(2024.10) — 더 월드 섬 대부분 아직 비어 있음', 'https://www.agbi.com/'),
    ('두바이 미디어오피스(2023.5.31) — 팜 제벨알리 새 계획: 해안선 약 110km, 약 3만 5천 가구', 'https://www.mediaoffice.ae/en/news/2023/May/31-05/Mohammed-bin-Rashid-approves-new-futuristic-masterplan-for-Palm-Jebel-Ali'),
    ('국토교통부 새만금 Q&A — 방조제 33.9km, 매립지 291㎢ + 호소 118㎢ = 409㎢', 'https://www.molit.go.kr/'),
    ('서울 면적 605㎢ — 서울특별시 통계', 'https://data.seoul.go.kr/'),
]
