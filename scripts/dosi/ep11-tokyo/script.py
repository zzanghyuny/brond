import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 — 도시의 비밀 No.011 (CITY-011-TOKYO)
서울만 한 땅에 973만 명이 사는 도쿄는 왜 멀쩡한 집을 자꾸 허물고 새로 지을까. 가로 본편(LONG) + 쇼츠 3편(S1·S2·S3).
2026.12.1 Paul 승인: 질문 사슬 · 여성 목소리(선희) · 역사 장면은 기록사진만(AI 재현 없음).
6단: Hook(지난 편 두바이 → 새 집이 계속 들어서는 도쿄 → 서울만 한 땅) → Context(면적·항로) → Origin(세법 22년·47년, 건물 값은 왜 0에 가깝나)
     → 숨은 비밀 1(불: 1923 화재·구획정리·1945 공습) → 숨은 비밀 2(지진: 1924·1981 신내진, 고베 76%·3%)
     → 반전(1927 철근콘크리트 아오야마 아파트가 76년 버티고도 헐린 이유 = 땅) → 반전 2(도쿄 밖 빈집 900만 호)
     → 시사점(서울 30년 넘은 아파트 약 30%·재건축 안전진단 면제) → 시리즈 여정(다음 바르셀로나).
위성 화면은 Mapbox(© Mapbox © Maxar). 사이트 글에는 위성 이미지를 넣지 않는다.
shot: ('clip', pexels_id, start) | ('ge', 이미지, 시작배율, 끝배율, 가로이동, 세로이동) | ('anim', name, {opts})
line: (자막, 읽을 문장 또는 None) — 숫자는 읽을 문장에서 한글로 푼다.
"""
PH = '/home/claude/media/photos_tk/'
CM = PH + 'cm/'
FIT = PH + 'fit/'
FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_tk/'
MBA = '위성 © Mapbox © Maxar'
MM = (139.45, 35.52, 140.02, 35.84)            # '지금 여기' 미니맵 범위(도쿄 23구 일대)
STOPS = [('sumida', '스미다강 일대'), ('marunouchi', '마루노우치'), ('aoyama', '아오야마'), ('suginami', '스기나미')]
EP = dict(
    voice='ko-KR-SunHiNeural',   # 2026.12.1 Paul: 도시이야기는 여성 목소리
    question_key='허물',          # 제목 질문의 열쇠말 — 처음·중간·끝에 다시 나온다(story_check.py)
    story=['서울만 한 땅에 973만 명이 사는 도쿄는, 왜 멀쩡한 집을 자꾸 허물고 새로 지을까? (골목마다 새 집이 들어서고 있다)',
           '→ 집이 정말 낡아서일까? 세법은 목조 주택을 22년, 철근콘크리트를 47년 쓰는 걸로 본다 → 건물 값은 그쯤 사실상 없어진다 → 그런데 왜 집의 수명을 이렇게 짧게 잡을까?',
           '→ 도쿄는 불에 탄 도시다: 1923년 관동대지진 때 도시 44%가 불탔고, 불탄 땅의 약 90%를 구획정리로 다시 짰다, 1945년 공습으로 또 무너졌다 → 불에 탄 도시가 허물고 새로 짓는 걸 배웠다면, 흔들리는 땅은?',
           '→ 지진: 1924년 첫 내진 기준, 1981년 6월 1일 신내진 기준 → 고베 지진(1995)에서 무너진 건물 76%가 1971년 이전, 1981년 이후 건물은 3% → 그럼 튼튼하게 지은 집은 안 헐까?',
           '→ 반전: 1927년 철근콘크리트 아오야마 아파트는 76년을 버텼는데도 2003년 헐렸다 → 건물은 멀쩡해도 땅이 더 비싸서 → 그럼 땅값이 안 오르는 곳은?',
           '→ 반전 2: 도쿄 밖은 빈집 900만 호(13.8%) — 헐고 새로 짓는 일은 땅이 비싼 곳에서만 일어난다',
           '답: 도쿄는 건물을 쓰고 버리는 도시가 아니라, 땅을 지키려고 건물을 갈아 끼우는 도시 — 서울 30년 넘은 아파트 약 30%·재건축 안전진단 면제(2025.6.4)와 비교 → 다음 편은 바르셀로나'],
    no=11, city='도쿄', country='일본', slug='tokyo', key='tk', series_id='CITY-011-TOKYO',
    title='도쿄는 왜 멀쩡한 집을 허물고 새로 지을까', subtitle='땅을 지키려고 건물을 갈아 끼우는 도시',
    yt_title='도쿄는 왜 멀쩡한 집을 허물고 새로 지을까 | 도쿄(일본) · 세계 도시 이야기',
    title_options=['도쿄는 왜 멀쩡한 집을 허물고 새로 지을까 (추천)', '22년이면 집값이 0원? 일본 집이 짧게 사는 이유', '76년 버틴 아파트도 헐린 도쿄, 진짜 이유는 땅',
                   '서울만 한 땅에 973만 명, 도쿄는 집을 어떻게 갈아 끼웠나', '불에 탄 도시 도쿄는 왜 건물을 계속 새로 지을까'],
    shorts={'S1': ('22년이면', '집값이 0에 가깝다'), 'S2': ('불에 탄 도시', '그래서 새로 짓는다'), 'S3': ('76년 버텨도', '헐린 아파트')},
    shorts_title={'S1': '일본 집은 22년이면 값이 0에 가깝다고? | 도쿄(일본) · 세계 도시 이야기',
                  'S2': '불에 탄 도시 도쿄는 왜 집을 계속 새로 지을까 | 도쿄(일본) · 세계 도시 이야기',
                  'S3': '76년 버틴 아파트도 헐린 도쿄, 진짜 이유는 | 도쿄(일본) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_tk/', geo='/home/claude/brond/scripts/dosi/ep11-tokyo/geo.json',
    work='/home/claude/work/ep11/', center=(139.69, 35.69),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'],
    minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'tokyo-dosi-11-youtube', 'S1': 'tokyo-dosi-11-shorts-22years', 'S2': 'tokyo-dosi-11-shorts-fire',
           'S3': 'tokyo-dosi-11-shorts-aoyama'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(공개 도메인 기록사진 · PhantomII.Rider 외)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/tokyo-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)',
                   '1923년 관동대지진 당시 기록사진 3점(스미다강 일대 엽서·마루노우치 화재·도쿄제국대학) · Public domain · Wikimedia Commons',
                   '1945년 도쿄 공습 뒤 모습 · Public domain · Wikimedia Commons',
                   'PhantomII.Rider(2002), 「Aoyama Apartment in 2002」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'おむこさん志望, 「Omotesando hills - aoyama apartment replica」 · CC BY 2.5 · Wikimedia Commons'],
    yt_intro='도쿄 23구는 627.51㎢, 서울(605㎢)과 비슷한 땅에 973만 명이 살아요. 그런데 세법은 목조 주택을 22년, 철근콘크리트를 47년 쓰는 걸로 보고, 76년을 버틴 아파트도 헐렸죠. 1923년 관동대지진과 1945년 공습, 1981년 신내진 기준, 그리고 땅값이 건물을 갈아 끼우게 만드는 이유, 도쿄 밖에 쌓이는 빈집 900만 호까지 — 도쿄는 왜 멀쩡한 집을 허물고 새로 지을까, 질문을 따라가 봤어요.',
    shorts_desc={'S1': '일본 세법은 목조 주택을 22년, 철근콘크리트 집을 47년 쓰는 걸로 봐요(법정 내용연수). 그래서 일본에서는 건물 값이 그쯤 사실상 없어지는 일이 많죠. 집이 22년 만에 무너진다는 뜻은 아니에요. 도쿄 23구는 627.51㎢, 서울과 비슷한 땅에 973만 명이 사는 곳이에요.\n출처: UCLA Lewis Center(2021), 도시마구 도쿄도 지역별 인구(2025.1.1)',
                 'S2': '도쿄는 불에 탄 도시예요. 1923년 관동대지진 때 도시 44%가 불탔고, 불탄 땅의 약 90%를 구획정리로 다시 짰어요. 1981년 6월 1일에는 신내진 기준이 생겼죠. 고베 지진(1995)에서 무너진 건물 중 76%는 1971년 이전, 1981년 이후 건물은 3%였어요.\n출처: 도쿄 레질리언스 본부, 요코하마시, World Bank GPSS',
                 'S3': '1927년에 지은 철근콘크리트 아오야마 아파트는 76년을 버텼지만 2003년에 헐렸고, 그 자리엔 오모테산도 힐즈가 들어섰어요. 건물이 멀쩡해도 땅이 더 비싸면 헐고 올리는 도시가 도쿄예요. 한국은 서울 아파트의 약 30%가 준공 30년이 넘었고, 2025년 6월 4일부터 준공 30년 이상 재건축은 안전진단을 면제해요.\n출처: Wikipedia Dōjunkai, 파이낸셜뉴스(2026.4.8), 뉴시스(2025.5.27)'},
    thumbs=dict(LONG=dict(img=CM + 'px_shibuya.jpg', cx=0.5, lines=['도쿄는 왜', '멀쩡한 집을', '허물고 새로 지을까'], sub='목조 주택 세법 수명 ', accent='22년', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'px_demo.jpg', cx=0.5, lines=['76년 버틴', '아파트도', '헐린 이유는 땅'], sub='1927년 지은 아파트 ', accent='76년', credit='영상 Pexels'),
                LONG_C=dict(img=CM + 'c04_bomb1945.jpg', cx=0.5, lines=['불에 탄 도시는', '왜 집을 계속', '새로 지을까'], sub='1923년 도시 ', accent='44% 불탐', credit='사진 Wikimedia Commons · Public domain'),
                S1=dict(kind='photo', img=CM + 'px_frame.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='22년', small='집값이 0에 가까워지는 나라'),
                S2=dict(kind='photo', img=CM + 'c02_marunouchi1923.jpg', credit='사진 Wikimedia Commons · Public domain', cx=0.5, cy=0.5, big='44%', small='1923년 불에 탄 도시'),
                S3=dict(kind='photo', img=CM + 'c07_aoyama2002.jpg', credit='사진 PhantomII.Rider · CC BY-SA 4.0', cx=0.5, cy=0.5, big='76년', small='버텨도 헐린 아파트')),
)
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'

# 불에 탄 곳과 다시 지은 곳: 스미다강 일대 → 마루노우치 → 아오야마 → 스기나미
FIRE = ('anim', 'map', dict(bounds=(139.55, 35.52, 139.95, 35.84), city_land=True,
    layers=[dict(g='db', color='brass', width=2.0, alpha=1.0, fill=0.18, at=0)],
    markers=[dict(p='sumida', label='스미다강 일대', at=1, color='brass', r=7, off=(1, -0.9), anchor='lm', lcolor='ink', size=24),
             dict(p='marunouchi', label='마루노우치', at=1, color='brass', r=7, off=(-1, -0.9), anchor='rm', lcolor='ink', size=24)],
    texts=[dict(s='도쿄만', p=(139.86, 35.57), at=0, size=26, color='soft', alpha=0.8)],
    side=dict(title=('1923년 관동대지진', 0), big=('44%', 0), sub=('도시가 불탔다', 1), sub2=('불탄 땅 약 90% 구획정리', 1))))

# 시리즈 여정(마무리 장면): 지금까지 나온 편과 다음 편
_SER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series', '')   # 편마다 썸네일 ep<N>.jpg(가로 640px)
SERIES = dict(bounds=(-180, -45, 182, 66), title='브동산 세계 도시 이야기', sub='지금까지 열한 도시 · 다음은 No.012', tw=180,
    eps=[dict(no=1, name='호치민', lon=106.70, lat=10.78, thumb=_SER + 'ep1.jpg', off=(1, 0.2)),
         dict(no=2, name='충칭', lon=106.55, lat=29.56, thumb=_SER + 'ep2.jpg', off=(-0.75, -1)),
         dict(no=3, name='멕시코시티', lon=-99.13, lat=19.43, wrap=True, thumb=_SER + 'ep3.jpg', off=(0.6, 1)),
         dict(no=4, name='브라질리아', lon=-47.88, lat=-15.79, thumb=_SER + 'ep4.jpg', off=(1, 0.3)),
         dict(no=5, name='바쿠', lon=49.87, lat=40.38, thumb=_SER + 'ep5.jpg', off=(-0.6, -1)),
         dict(no=6, name='카트만두', lon=85.32, lat=27.71, thumb=_SER + 'ep6.jpg', off=(-0.8, 1)),
         dict(no=7, name='라스베이거스', lon=-115.14, lat=36.17, wrap=True, thumb=_SER + 'ep7.jpg', off=(1, -0.2)),
         dict(no=8, name='구룡성채', lon=114.19, lat=22.33, thumb=_SER + 'ep8.jpg', off=(1, -0.6)),
         dict(no=9, name='싱가포르', lon=103.82, lat=1.35, thumb=_SER + 'ep9.jpg', off=(-0.6, 1.2)),
         dict(no=10, name='두바이', lon=55.27, lat=25.20, thumb=_SER + 'ep10.jpg', off=(-1.4, 0.4)),
         dict(no=11, name='도쿄', lon=139.69, lat=35.69, thumb=_SER + 'ep11.jpg', off=(-0.3, 1.5))],
    next=dict(no=12, name='바르셀로나', country='스페인', lon=2.17, lat=41.39, off=(-0.4, -1.7)))

LONG = [
  # 2026.12.1 Paul: 질문 사슬. 제목 질문 → 답이 다음 질문을 낳게, 장면 첫 줄은 앞 장면과 잇는 말로.
  # ── HOOK: 지난 편과 잇는 질문 → 새 집이 계속 들어서는 도쿄 → 서울만 한 땅 → 제목 질문(1회째)
  dict(chap='오프닝', loc='tokyo', title=True, shots=[('clip', '31025079', 0)], lines=[
    ('두바이는 바다에 새 땅을 그려 넣은 도시였죠.', None),
    ('그럼 이미 지은 집을 허물고, 같은 땅에 다시 짓는 도시는 어떤 곳일까요?', None)]),
  dict(chap='오프닝', loc='tokyo', attrib=PEX, shots=[('clip', '40178944', 3), ('clip', '31980662', 1)], lines=[
    ('도쿄 골목에선 멀쩡해 보이는 집이 헐리고, 그 자리에 새 집이 올라가요.', None),
    ('일본에서는 흔한 풍경이죠.', None)]),
  dict(chap='오프닝', loc='tokyo', attrib=PEX, shots=[('clip', '35462656', 4), ('clip', '12304263', 5)], lines=[
    ('그런데 도쿄는 땅이 넉넉한 도시가 아니에요. 서울만 한 땅에, 사람이 가득 살아요.', None)]),
  # ── CONTEXT: 질문을 키우는 정보만(얼마나 큰가 → 어디인가 → 제목 질문)
  dict(chap='오프닝', chapter='01  얼마나 큰 도시일까', attrib=OSM, note=SELF + ' · 면적 도쿄도 23구 627.51㎢(2025.7.1) · 서울 605㎢ · 인구 도시마구 「도쿄도의 지역별 인구」(2025.1.1)', shots=[('anim', 'overlay', dict(
      city='db', seoul_at=(139.80, 35.68), city_label='도쿄 23구 627.51㎢', city_label_at=(139.64, 35.51),
      side=dict(title=('도쿄 23구', 0), big=('627.51㎢', 0), sub=('서울의 약 1.04배', 0), sub2=('973만 명(2025.1.1)', 1))))], lines=[
    ('이 땅의 크기부터 볼게요. 도쿄 중심 23구는 627.51㎢, 서울의 1.04배쯤이에요.', '이 땅의 크기부터 볼게요. 도쿄 중심 이십삼 구는 육백이십칠 점 오일 제곱킬로미터, 서울의 일 점 영사 배쯤이에요.'),
    ('이 땅에 973만 명이 살아요.', '이 땅에 구백칠십삼만 명이 살아요.')]),
  dict(chap='오프닝', chapter='02  어디에 있을까', attrib=OSM, shots=[('anim', 'flight', dict(
      bounds=(124.0, 32.0, 142.0, 39.0), via=[], dest='tyo', dest_label='도쿄',
      side=dict(title=('인천 → 도쿄', 0), big=('약 2시간 반', 0), sub=('직선거리 약 1,200km', 0), sub2=('일본의 수도', 0))))], lines=[
    ('그리고 인천에서 비행기로 두 시간 반쯤, 직선으로 1,200km쯤 떨어진 일본의 수도예요.', '그리고 인천에서 비행기로 두 시간 반쯤, 직선으로 천이백 킬로미터쯤 떨어진 일본의 수도예요.'),
    ('이렇게 붐비는 도시가, 왜 멀쩡한 집을 허물고 새로 지을까요?', None)]),
  dict(chap='오프닝', loc='tokyo', attrib=PEX, shots=[('clip', '6971150', 6)], lines=[
    ('그럼 집이 정말 낡아서인지부터 살펴볼게요.', None)]),
  # ── ORIGIN: 세법 22년·47년 → 건물 값이 사라진다 → 왜 수명을 짧게 잡을까
  dict(chap='1  집은 정말 낡았을까', chapter='1 / 6  집은 정말 낡았을까', loc='suginami', here=3, attrib=MBA, shots=[('ge', MB + 'm5_suginami.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
    ('먼저 세법 이야기예요. 일본 세법은 집의 수명을 정해 놓았어요. 목조 주택은 22년, 철근콘크리트 집은 47년이에요.', '먼저 세법 이야기예요. 일본 세법은 집의 수명을 정해 놓았어요. 목조 주택은 이십이 년, 철근콘크리트 집은 사십칠 년이에요.')]),
  dict(chap='1  집은 정말 낡았을까', note='UCLA Lewis Center(2021, Jiro Yoshida) · 세법상 법정 내용연수', shots=[('anim', 'card', dict(title='일본 세법이 보는 집의 수명',
      items=[('22년', '목조 주택', 0), ('47년', '철근콘크리트 집', 0), ('세법 숫자', '집이 무너지는 때가 아니다', 1)],
      src='UCLA Lewis Center(2021) · 법정 내용연수'))], lines=[
    ('이건 세금을 매기려고 정한 숫자예요. 집이 그때 무너진다는 뜻은 아니죠.', None),
    ('그래도 중고 시장에서는, 건물 값을 그쯤 거의 없는 걸로 치는 경우가 많아요.', None)]),
  dict(chap='1  집은 정말 낡았을까', loc='suginami', attrib=PEX, shots=[('clip', '6773728', 10)], lines=[
    ('그렇다면 건물이 멀쩡해도, 땅만 남는 셈이에요.', None),
    ('그런데 도쿄는 왜 집의 수명을, 이렇게 짧게 잡게 됐을까요?', None)]),
  # ── 숨은 비밀 1: 불에 탄 도시 — 1923·1945
  dict(chap='2  불에 탄 도시', chapter='2 / 6  불에 탄 도시', here=0, loc='sumida', attrib='1923년 관동대지진 · Public domain' + WC, shots=[('ge', FIT + 'c01_sumida1923.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='1923.9.1', t2='관동대지진'), lines=[
    ('답은 도쿄가 불에 탄 도시라는 데 있어요. 1923년 9월 1일, 관동대지진이 일어났죠.', '답은 도쿄가 불에 탄 도시라는 데 있어요. 천구백이십삼 년 구월 일 일, 관동대지진이 일어났죠.'),
    ('나무로 지은 집들이, 큰불로 번졌어요.', None)]),
  dict(chap='2  불에 탄 도시', here=1, loc='marunouchi', attrib='1923년 마루노우치 일대 화재 · Public domain' + WC, shots=[('ge', FIT + 'c02_marunouchi1923.jpg', 1.0, 1.12, 0.0, 0.0)],
       note='도쿄 레질리언스 본부 「관동대지진」 — 불탄 면적 3,465ha(도시의 44%)', lines=[
    ('그 불로 도시의 44%가 탔어요.', '그 불로 도시의 사십사 퍼센트가 탔어요.'),
    ('도시 곳곳이 불길에 휩싸였어요.', None)]),
  dict(chap='2  불에 탄 도시', attrib=OSM, note=SELF + ' · 도쿄 레질리언스 본부(불탄 땅 약 90% 구획정리, 약 3,117ha)', shots=[FIRE], lines=[
    ('도쿄는 불탄 땅의 90%쯤을 구획정리로 다시 짰어요.', '도쿄는 불탄 땅의 구십 퍼센트쯤을 구획정리로 다시 짰어요.'),
    ('길을 넓히고 땅을 반듯하게 나눠서, 새로 짓는 도시로 만든 거죠.', None)]),
  dict(chap='2  불에 탄 도시', loc='fukagawa', attrib='1945년 공습 뒤 도쿄 · Public domain' + WC, shots=[('ge', FIT + 'c04_bomb1945.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='1945', t2='공습으로 다시 무너진 도시'), note='도쿄도 도시정비국 자료', lines=[
    ('그리고 1945년, 공습으로 도시는 다시 크게 무너졌어요.', '그리고 천구백사십오 년, 공습으로 도시는 다시 크게 무너졌어요.'),
    ('불에 탄 도시는 허물고 새로 짓는 일에 익숙해졌어요. 그럼 흔들리는 땅은 어땠을까요?', None)]),
  # ── 숨은 비밀 2: 지진 — 1924·1981 신내진 → 고베 76%·3%
  dict(chap='3  흔들리는 땅', chapter='3 / 6  흔들리는 땅', loc='tokyo', attrib=PEX, shots=[('clip', '16381232', 12)], lines=[
    ('일본은 지진이 잦은 나라예요. 그래서 집을 짓는 기준도, 지진을 따라 바뀌었죠.', None)]),
  dict(chap='3  흔들리는 땅', loc='tokyo', attrib='1923년 도쿄제국대학 · Public domain' + WC, shots=[('ge', FIT + 'c06_univ1923.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='1924', t2='처음 생긴 내진 기준'), note='GFDRR(세계은행) — 1924년 첫 국가 내진 기준', lines=[
    ('1924년, 일본은 처음으로 건물에 내진 기준을 세웠어요.', '천구백이십사 년, 일본은 처음으로 건물에 내진 기준을 세웠어요.'),
    ('그리고 1981년 6월 1일, 훨씬 엄격한 신내진 기준이 시작돼요.', '그리고 천구백팔십일 년 유월 일 일, 훨씬 엄격한 신내진 기준이 시작돼요.')]),
  dict(chap='3  흔들리는 땅', note='World Bank GPSS(2019) · 요코하마시(신내진 1981.6.1)', shots=[('anim', 'card', dict(title='1995년 고베 지진, 무너진 건물',
      items=[('76%', '1971년 이전에 지은 건물', 1), ('3%', '1981년 이후에 지은 건물', 0)],
      src='World Bank GPSS(2019) · 요코하마시'))], lines=[
    ('1995년 고베 지진에서 무너진 건물 중 76%는 1971년 이전에 지은 집이었고,', '천구백구십오 년 고베 지진에서 무너진 건물 중 칠십육 퍼센트는 천구백칠십일 년 이전에 지은 집이었고,'),
    ('1981년 이후 지은 집은 3%뿐이었어요.', '천구백팔십일 년 이후 지은 집은 삼 퍼센트뿐이었어요.')]),
  dict(chap='3  흔들리는 땅', loc='suginami', attrib=PEX, shots=[('clip', '17506766', 1), ('clip', '31025079', 8)], lines=[
    ('그래서 옛 집은 허물고, 새 기준에 맞춰 다시 짓는 쪽이 안전했어요.', None),
    ('그럼 기준에 맞게 튼튼히 지은 집은, 계속 쓰면 될까요?', None)]),
  # ── 반전: 1927 아오야마 아파트 — 76년 버텨도 헐렸다
  dict(chap='반전  76년을 버텨도 헐린 집', chapter='반전  76년을 버텨도 헐린 집', here=2, loc='aoyama', attrib='도준카이 아오야마 아파트(2002) · 사진 PhantomII.Rider · CC BY-SA 4.0' + WC,
       shots=[('ge', FIT + 'c07_aoyama2002.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=0, t1='1927', t2='철근콘크리트 아오야마 아파트'), note='Wikipedia · 도준카이 아오야마 아파트', lines=[
    ('도쿄 아오야마에는 1927년에 지은 철근콘크리트 아파트가 있었어요.', '도쿄 아오야마에는 천구백이십칠 년에 지은 철근콘크리트 아파트가 있었어요.'),
    ('세법이 47년을 말하는 집이, 76년을 버텼죠.', '세법이 사십칠 년을 말하는 집이, 칠십육 년을 버텼죠.')]),
  dict(chap='반전  76년을 버텨도 헐린 집', here=2, loc='aoyama', attrib=PEX, shots=[('clip', '40178716', 1), ('clip', '38835421', 1)], lines=[
    ('그런데 이 아파트는 2003년부터 헐리기 시작했어요.', '그런데 이 아파트는 이천삼 년부터 헐리기 시작했어요.'),
    ('그 자리에는 오모테산도 힐즈가 들어섰죠.', None)]),
  dict(chap='반전  76년을 버텨도 헐린 집', here=2, loc='aoyama', attrib='오모테산도 힐즈 안의 옛 아파트 재현동 · 사진 Wikimedia Commons 이용자 · CC BY 2.5' + WC,
       shots=[('ge', FIT + 'c05_aoyama.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=0, t1='지금', t2='옛 아파트 한 동을 본뜬 건물'), lines=[
    ('지금은 그 한쪽에, 옛 아파트 한 동을 본뜬 건물만 남아 있어요.', None)]),
  dict(chap='반전  76년을 버텨도 헐린 집', here=2, loc='roppongi', attrib=MBA, shots=[('ge', MB + 'm3_roppongi.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
    ('건물이 낡아서라기보다, 땅이 훨씬 비싸졌기 때문이에요.', None),
    ('땅값이 건물 값보다 훨씬 크면, 헐고 높이 올리는 쪽이 이득이거든요.', None)]),
  dict(chap='반전  76년을 버텨도 헐린 집', loc='shibuya', attrib=PEX, shots=[('clip', '34777477', 3), ('clip', '38298405', 4)], lines=[
    ('도쿄 도심에서는 건물 값이 줄어도, 땅값은 오래 이어져요.', None),
    ('그럼 땅값이 힘을 쓰지 못하는 곳은, 어떨까요?', None)]),
  # ── 반전 2: 도쿄 밖 빈집 900만 호
  dict(chap='반전 2  땅이 힘을 잃은 곳', chapter='반전 2  땅이 힘을 잃은 곳', loc='suginami', attrib=PEX, shots=[('clip', '30226809', 5)], lines=[
    ('도쿄 밖으로 나가면 이야기가 달라져요.', None),
    ('땅값이 오르지 않으면, 헐고 새로 짓는 일도 줄어들죠.', None)]),
  dict(chap='반전 2  땅이 힘을 잃은 곳', note='일본 국토교통성·총무성 주택·토지통계조사(2023) — 빈집 900만 호, 13.8%', shots=[('anim', 'card', dict(title='일본의 빈집(2023)',
      items=[('900만 호', '비어 있는 집', 1), ('13.8%', '전체 주택 중 비율', 0)],
      src='총무성 주택·토지통계조사(2023) · 국토교통성'))], lines=[
    ('일본 전체로는 빈집이 900만 호예요. 집 일곱 채 중 한 채쯤은 비어 있어요.', '일본 전체로는 빈집이 구백만 호예요. 집 일곱 채 중 한 채쯤은 비어 있어요.'),
    ('헐고 새로 짓는 도시와, 비어 가는 동네가 함께 있는 거죠.', None)]),
  # ── INSIGHT: 다녀온 곳 다시 보기 → 제목 질문의 답 → 한국과 연결 → 질문 → 다음 편(바르셀로나)
  dict(chap='마무리', chapter='마무리  도쿄가 남긴 답', attrib=OSM, note=SELF, shots=[('anim', 'recap', dict(bounds=(139.55, 35.52, 139.95, 35.84), stops=STOPS, far=[],
      layers=[dict(g='db', color='brass', width=1.4, alpha=0.9, fill=0.2)],
      offsets={1: (1, -0.9), 2: (1, 0.9), 3: (-1, 0.9), 4: (-1, -0.9)},
      side=dict(title=('도쿄에서 본 것', 0), big=('네 곳', 0), sub=('스미다강 → 스기나미', 0))))], lines=[
    ('이제 처음 질문으로 돌아가 볼게요.', None),
    ('불에 탄 스미다강 일대와 마루노우치, 헐린 아오야마 아파트, 그리고 빈집이 늘어나는 동네까지요.', None)]),
  dict(chap='마무리', loc='tokyo', attrib=PEX, shots=[('clip', '35611750', 3)], lines=[
    ('결국 도쿄가 멀쩡한 집을 허물고 새로 짓는 건, 집이 아까워서가 아니라 땅을 지키기 위해서였어요.', None),
    ('도쿄는 건물을 쓰고 버리는 도시가 아니라, 땅을 지키려고 건물을 갈아 끼우는 도시였죠.', None)]),
  dict(chap='마무리', note='파이낸셜뉴스(2026.4.8) · 뉴시스(2025.5.27, 2025.6.4 시행)', shots=[('anim', 'card', dict(title='한국 서울의 오래된 아파트',
      items=[('약 30%', '서울 아파트 중 준공 30년 넘은 비율', 1), ('2025.6.4', '준공 30년 이상 재건축 안전진단 면제 시행', 0)],
      src='파이낸셜뉴스(2026.4.8) · 뉴시스(2025.5.27)'))], lines=[
    ('그럼 한국은 어떨까요. 서울 아파트의 약 30%가 지은 지 30년이 넘었어요.', '그럼 한국은 어떨까요. 서울 아파트의 약 삼십 퍼센트가 지은 지 삼십 년이 넘었어요.'),
    ('2025년 6월부터는 준공 30년 이상 재건축의 안전진단도 면제해요. 우리는 왜 허물고, 무엇을 지키려는 걸까요?', '이천이십오 년 유월부터는 준공 삼십 년 이상 재건축의 안전진단도 면제해요. 우리는 왜 허물고, 무엇을 지키려는 걸까요?')]),
  dict(chap='마무리', end=True, attrib='Natural Earth', note=SELF, shots=[('anim', 'series', SERIES)], lines=[
    ('브동산 세계 도시 이야기는 호치민에서 시작해 두바이를 지나, 열한 번째 도시 도쿄까지 왔어요.', None),
    ('다음 도시는, 스페인의 바르셀로나예요.', None)]),
]

# ───────── 쇼츠 3편 (1080×1920, 30~60초, 각각 혼자 봐도 이해되게). hl = 자막에서 황동색으로 칠할 말
S1 = [   # A: 22년이면 집값이 0에 가깝다
  dict(tag='도쿄 골목', attrib=PEX, loc='tokyo', shots=[('clip', '40178944', 3)], lines=[
      ('도쿄에선 멀쩡한 집이 허물리고, 그 자리에 새 집이 올라가요.', None, '허물리고')]),
  dict(tag='일본 세법', loc='tokyo', shots=[('anim', 'card', dict(title='세법이 보는 집의 수명', items=[('22년', '목조 주택', 1), ('47년', '철근콘크리트 집', 0)],
       src='UCLA Lewis Center(2021)'))], lines=[
      ('세법은 목조 주택을 22년, 콘크리트 집을 47년 쓰는 걸로 봐요.', '세법은 목조 주택을 이십이 년, 콘크리트 집을 사십칠 년 쓰는 걸로 봐요.', '22년')]),
  dict(tag='건물 값', attrib=PEX, loc='suginami', shots=[('clip', '31980662', 1)], lines=[
      ('그래서 건물 값은 그쯤 거의 없는 걸로 치는 경우가 많죠.', None, '거의 없는')]),
  dict(tag='집의 수명?', attrib=PEX, loc='suginami', shots=[('clip', '31025079', 6)], lines=[
      ('집이 그때 무너진다는 뜻은 아니에요. 세금용 숫자일 뿐이죠.', None, '세금용')]),
  dict(tag='도쿄 23구', attrib=PEX, loc='tokyo', shots=[('clip', '35462656', 6)], sticker=dict(line=0, delay=0.8, t1='973만 명', t2='서울만 한 땅'), lines=[
      ('그런데 이 땅은 서울만 한데, 973만 명이 살아요.', '그런데 이 땅은 서울만 한데, 구백칠십삼만 명이 살아요.', '973만 명')]),
  dict(tag='그래서', attrib=PEX, loc='shibuya', shots=[('clip', '12304263', 8)], lines=[
      ('땅이 귀하니 건물을 갈아 끼우는 거죠.', None, '갈아 끼우는')]),
  dict(tag='도쿄', loc='tokyo', end=True, shots=[('clip', '18662635', 0)], lines=[('도쿄가 집을 허무는 진짜 이유, 본편에서 이어져요.', None, '본편')]),
]
S2 = [   # B: 불에 탄 도시
  dict(tag='1923년 9월 1일', attrib='Public domain' + WC, loc='sumida', shots=[('ge', FITS + 'c01_sumida1923.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1923년 9월 1일, 관동대지진이 도쿄를 덮쳤어요.', '천구백이십삼 년 구월 일 일, 관동대지진이 도쿄를 덮쳤어요.', '관동대지진')]),
  dict(tag='큰불', attrib='Public domain' + WC, loc='marunouchi', shots=[('ge', FITS + 'c02_marunouchi1923.jpg', 1.0, 1.25, 0.0, 0.0)],
       bubble=dict(line=0, t1='44%', t2='불에 탄 도시'), lines=[
      ('큰불이 번져 도시의 44%가 탔어요.', '큰불이 번져 도시의 사십사 퍼센트가 탔어요.', '44%')]),
  dict(tag='다시 짜기', loc='tokyo', shots=[('anim', 'card', dict(title='불탄 땅을 다시 짜다', items=[('약 90%', '불탄 땅의 구획정리 비율', 1), ('약 3,117ha', '구획정리 면적', 0)],
       src='도쿄 레질리언스 본부'))], lines=[
      ('불탄 땅의 90%쯤을, 구획정리로 다시 짰죠.', '불탄 땅의 구십 퍼센트쯤을, 구획정리로 다시 짰죠.', '90%')]),
  dict(tag='1945년', attrib='Public domain' + WC, loc='fukagawa', shots=[('ge', FITS + 'c04_bomb1945.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1945년엔 공습으로, 도시가 다시 크게 무너졌고요.', '천구백사십오 년엔 공습으로, 도시가 다시 크게 무너졌고요.', '1945년')]),
  dict(tag='1981년 신내진', attrib=PEX, loc='tokyo', shots=[('clip', '16381232', 20)], lines=[
      ('1981년 6월 1일엔, 훨씬 엄격한 내진 기준이 생겼어요.', '천구백팔십일 년 유월 일 일엔, 훨씬 엄격한 내진 기준이 생겼어요.', '내진 기준')]),
  dict(tag='고베 지진', loc='tokyo', shots=[('anim', 'card', dict(title='1995년 고베 지진, 무너진 건물', items=[('76%', '1971년 이전 건물', 1), ('3%', '1981년 이후 건물', 0)],
       src='World Bank GPSS(2019)'))], lines=[
      ('무너진 건물의 76%는 1971년 이전 집, 1981년 이후 집은 3%였죠.', '무너진 건물의 칠십육 퍼센트는 천구백칠십일 년 이전 집, 천구백팔십일 년 이후 집은 삼 퍼센트였죠.', '3%')]),
  dict(tag='도쿄', loc='tokyo', end=True, shots=[('clip', '34978141', 0)], lines=[('불에 탄 도시가 새로 짓는 이유, 본편에서 이어져요.', None, '본편')]),
]
S3 = [   # C: 76년 버텨도 헐린 아파트 — 반전·한국 비교
  dict(tag='1927년 아오야마', attrib='2002년 · 사진 PhantomII.Rider · CC BY-SA 4.0', loc='aoyama', shots=[('ge', FITS + 'c07_aoyama2002.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1927년에 지은 철근콘크리트 아파트가, 도쿄 아오야마에 있었어요.', '천구백이십칠 년에 지은 철근콘크리트 아파트가, 도쿄 아오야마에 있었어요.', '1927년')]),
  dict(tag='76년', loc='aoyama', shots=[('anim', 'card', dict(title='세법 수명과 실제 수명', items=[('47년', '세법이 보는 콘크리트 집의 수명', 0), ('76년', '아오야마 아파트가 버틴 시간', 1)],
       src='UCLA Lewis Center · Wikipedia'))], lines=[
      ('세법이 말하는 47년을 넘어, 76년을 버텼죠.', '세법이 말하는 사십칠 년을 넘어, 칠십육 년을 버텼죠.', '76년')]),
  dict(tag='그런데', attrib=PEX, loc='aoyama', shots=[('clip', '40178716', 1)], lines=[
      ('그런데 2003년부터 헐렸고, 그 자리엔 오모테산도 힐즈가 들어섰어요.', '그런데 이천삼 년부터 헐렸고, 그 자리엔 오모테산도 힐즈가 들어섰어요.', '2003년')]),
  dict(tag='진짜 이유', attrib=MBA, loc='roppongi', shots=[('ge', MB + 'm3_roppongi.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('건물보다 땅이 훨씬 비싸졌으니까, 헐고 올리는 게 이득이었던 거죠.', None, '땅이')]),
  dict(tag='한국은?', loc='tokyo', shots=[('anim', 'card', dict(title='한국 서울', items=[('약 30%', '준공 30년 넘은 서울 아파트', 1), ('2025.6.4', '30년 이상 재건축 안전진단 면제', 0)],
       src='파이낸셜뉴스 · 뉴시스'))], lines=[
      ('서울 아파트의 약 30%가 지은 지 30년이 넘었고,', '서울 아파트의 약 삼십 퍼센트가 지은 지 삼십 년이 넘었고,', '30%'),
      ('2025년 6월부터 재건축 안전진단도 면제해요.', '이천이십오 년 유월부터 재건축 안전진단도 면제해요.', '면제')]),
  dict(tag='도쿄', loc='tokyo', end=True, shots=[('clip', '35611750', 3)], lines=[('우리는 무엇을 지키려고 허물까요?', None, '지키려고')]),
]

TAGS = ['도쿄', '일본', '세계 도시 이야기', '도시의 비밀', '관동대지진', '신내진 기준', '법정 내용연수', '재건축', '일본 빈집',
        '도준카이 아파트', '오모테산도 힐즈', '도시이야기', '브동산']

# 설명란·글에 쓰는 숫자 출처
SOURCES = [
    ('도시마구 「도쿄도의 지역별 인구」(2025.1.1) — 도쿄 23구 인구 약 973만 명', 'https://www.city.toshima.lg.jp/documents/51117/1-4-r6.pdf'),
    ('東京都区部(위키백과, 2025.7.1 기준) — 도쿄 23구 면적 627.51㎢', 'https://ja.wikipedia.org/wiki/東京都区部'),
    ('서울 면적 605㎢ — 서울특별시 통계', 'https://data.seoul.go.kr/'),
    ('UCLA Lewis Center(2021) 「Japanese housing with Jiro Yoshida」 — 목조 22년·철근콘크리트 47년 법정 내용연수', 'https://www.lewis.ucla.edu/2021/12/08/16-japanese-housing-with-jiro-yoshisa/'),
    ('도쿄 레질리언스 본부 「관동대지진」 — 1923.9.1, 불탄 면적 3,465ha(도시의 44%), 불탄 땅 약 90%(약 3,117ha) 구획정리', 'https://tokyo-resilience.metro.tokyo.lg.jp/en/kanto-daishinsai/'),
    ('도쿄도 도시정비국 도시만들기 자료 — 1945년 공습으로 도시 다시 크게 파괴', 'https://www.toshiseibi.metro.tokyo.lg.jp/keikaku_chousa_singikai/pdf/tokyotoshizukuri/en_2_00.pdf'),
    ('GFDRR(세계은행) — 1924년 일본 첫 국가 내진 기준', 'https://www.gfdrr.org/'),
    ('요코하마시 — 1981년 6월 1일 신내진 기준', 'https://en.city.yokohama.lg.jp/kurashi/machizukuri-kankyo/kenchiku/sodan/chishiki/jisin.html'),
    ('World Bank GPSS(2019) — 고베 지진(1995) 붕괴 건물 중 76%는 1971년 이전, 3%는 1981년 이후 건물', 'https://gpss.worldbank.org/sites/gpss/files/knowledge_products/2019/HubTokyo-Convertingdisaster-experience-into-a-safer-built-environment_0.pdf'),
    ('Wikipedia 「Dōjunkai」·「Omotesando Hills」 — 1927년 도준카이 아오야마 아파트, 2003년 철거, 오모테산도 힐즈 조성', 'https://en.wikipedia.org/wiki/Omotesando_Hills'),
    ('총무성 주택·토지통계조사(2023)·국토교통성(nippon.com 보도) — 일본 빈집 약 900만 호, 13.8%', 'https://www.mlit.go.jp/common/001036700.pdf'),
    ('파이낸셜뉴스(2026.4.8) — 서울 준공 30년 초과 아파트 약 30%', 'https://www.fnnews.com/news/202604081041338590'),
    ('뉴시스(2025.5.27) — 2025.6.4부터 준공 30년 이상 재건축 안전진단 면제', 'https://mobile.newsis.com/view/NISX20250527_0003191418'),
    ('인천~도쿄 직항 소요 약 2시간 30분(항공사 시간표 기준)', 'https://www.koreanair.com/'),
]
