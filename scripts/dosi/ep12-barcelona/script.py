import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 — 도시의 비밀 No.012 (CITY-012-BARCELONA)
바르셀로나 블록은 왜 모서리가 잘려 있을까. 가로 본편(LONG) + 쇼츠 3편(S1·S2·S3).
2026.12.1 Paul 승인: 질문 사슬 · 여성 목소리(선희) · 역사 장면은 기록사진만(AI 재현 없음).
6단: Hook(지난 편 도쿄 → 모서리가 잘린 블록 → 제목 질문) → Context(크기·항로) → Origin(성벽에 갇힌 도시, 1854 철거)
     → 숨은 비밀 1(1859 세르다 계획: 113.3m 블록·20m 길·45도로 자른 모서리 — 마차와 기차가 돌도록)
     → 숨은 비밀 2(비어 있어야 할 안뜰이 채워졌다, 1987년부터 되찾기) → 반전(모서리가 광장이 된다: 슈퍼블록 2016·2018, 녹색 거리 21·광장 21)
     → 반전 2(사람이 살기 좋아지자 집값 — 관광 아파트 10,101곳 2028년 면허 종료) → 시사점(서울 보행 개선) → 시리즈 여정(다음 뉴욕).
위성 화면은 Mapbox(© Mapbox © Maxar). 사이트 글에는 위성 이미지를 넣지 않는다.
shot: ('clip', pexels_id, start) | ('ge', 이미지, 시작배율, 끝배율, 가로이동, 세로이동) | ('anim', name, {opts})
line: (자막, 읽을 문장 또는 None) — 숫자는 읽을 문장에서 한글로 푼다.
"""
PH = '/home/claude/media/photos_bc/'
CM = PH + 'cm/'
FIT = PH + 'fit/'
FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_bc/'
MBA = '위성 © Mapbox © Maxar'
MM = (2.08, 41.34, 2.23, 41.44)            # '지금 여기' 미니맵 범위(바르셀로나 시가지)
STOPS = [('oldcity', '고딕 지구(옛 성벽 안)'), ('pgracia', '그라시아 거리'), ('balmes', '발메스 거리'), ('santantoni', '산안토니')]
EP = dict(
    voice='ko-KR-SunHiNeural',
    question_key='모서리',
    story=['도쿄는 땅을 지키려고 건물을 갈아 끼우는 도시였다. 그럼 도시를 처음부터 자로 그어 설계한 곳은? → 바르셀로나 블록은 왜 모서리가 잘려 있을까? (하늘에서 보면 팔각형 블록이 끝없이 이어진다)',
           '→ 시작은 성벽: 1854년까지 성벽 안에 갇힌 도시, 1802년 11만 5천 명 → 1850년 18만 7천 명 → 1854~1856년 성벽 철거 → 빈 들판에 어떤 도시를 그릴까?',
           '→ 1859년 세르다 계획: 113.3m 블록, 20m 길, 모든 모서리를 45도로 자른다 → 마차와 기차가 돌고 멀리 보이도록(부분 답) → 그럼 블록 안은?',
           '→ 블록은 두 면만 짓고 안뜰은 정원으로 비울 계획 → 땅 주인들이 네 면을 다 짓고 안뜰까지 채웠다 → 1987년부터 안뜰 되찾기(공개 정원 약 50곳) → 잘라 낸 모서리는 지금 누구 차지일까?',
           '→ 반전: 모서리는 차가 차지했다 → 2016년 포블레노우·2018년 산안토니 슈퍼블록 → 에이샴플라에 녹색 거리 21개·교차로 광장 21개(2030년까지) — 차를 위해 자른 모서리가 사람의 광장이 된다',
           '→ 반전 2: 살기 좋은 도시가 되자 사람이 밀려난다 — 10년 새 월세 68% 상승, 관광 아파트 10,101곳 면허 2028년 11월 종료',
           '답: 바르셀로나는 150년 전 자로 그은 선을 버리지 않고 고쳐 쓰는 도시 — 차가 돌라고 자른 모서리가 사람이 머무는 광장이 됐다 → 서울 2025년 보도 85km 정비·보행환경 9곳 → 다음 편은 모서리를 자르지 않은 바둑판, 뉴욕'],
    no=12, city='바르셀로나', country='스페인', slug='barcelona', key='bc', series_id='CITY-012-BARCELONA',
    title='바르셀로나 블록은 왜 모서리가 잘려 있을까', subtitle='차를 위해 자른 모서리가 사람의 광장이 되는 도시',
    yt_title='바르셀로나 블록은 왜 모서리가 잘려 있을까 | 바르셀로나(스페인) · 세계 도시 이야기',
    title_options=['바르셀로나 블록은 왜 모서리가 잘려 있을까 (추천)', '하늘에서 보면 팔각형, 바르셀로나 바둑판의 비밀', '성벽을 허물고 자로 그은 도시, 바르셀로나',
                   '차를 위해 자른 모서리가 광장이 되다, 바르셀로나 슈퍼블록', '살기 좋아지자 사람이 밀려난 도시, 바르셀로나'],
    shorts={'S1': ('모서리가 잘린', '팔각형 블록'), 'S2': ('성벽을 허물고', '자로 그은 도시'), 'S3': ('차의 모서리가', '사람의 광장으로')},
    shorts_title={'S1': '바르셀로나 블록은 왜 모서리가 잘려 있을까 | 바르셀로나(스페인) · 세계 도시 이야기',
                  'S2': '성벽에 갇힌 도시는 어떻게 바둑판이 됐을까 | 바르셀로나(스페인) · 세계 도시 이야기',
                  'S3': '차를 위해 자른 모서리, 지금은 누구 차지일까 | 바르셀로나(스페인) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_bc/', geo='/home/claude/brond/scripts/dosi/ep12-barcelona/geo.json',
    work='/home/claude/work/ep12/', center=(2.165, 41.39),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'],
    minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'barcelona-dosi-12-youtube', 'S1': 'barcelona-dosi-12-shorts-corner', 'S2': 'barcelona-dosi-12-shorts-walls',
           'S3': 'barcelona-dosi-12-shorts-square'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(공개 도메인 기록사진 · Cataleirxs)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/barcelona-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)',
                   'Juli Vintró i Casallachs(1909년쯤), 「Muralla de les Drassanes」 · Public domain(AFCEC) · Wikimedia Commons',
                   '「Reproducció d\'un dibuix de les torres d\'entrada al carrer de Santa Anna」(1882~1929) · Public domain · Wikimedia Commons',
                   'Ramon Martí Alsina(1878), 일데폰스 세르다 초상 · Public domain · Wikimedia Commons',
                   'Ildefons Cerdà(1859), 「Plano de los alrededores de la ciudad de Barcelona y proyecto de su reforma y ensanche」 · Public domain(BnF) · Wikimedia Commons',
                   'Màrius Aguirre i Serrat-Calvó(1902), 그라시아 거리 · 발메스 거리 증기기차(1888~1910) · Public domain(AFCEC) · Wikimedia Commons',
                   'Cataleirxs(2023), 콘셀 데 센트 녹색 거리 · 산안토니 슈퍼블록 · CC BY-SA 4.0 · Wikimedia Commons'],
    yt_intro='하늘에서 바르셀로나를 보면 모서리가 잘린 팔각형 블록이 끝없이 이어져요. 1854년까지 성벽 안에 갇혀 있던 도시는 성벽을 허물고, 1859년 일데폰스 세르다의 계획으로 113.3m 블록과 20m 길, 45도로 자른 모서리를 얻었죠. 그런데 비어 있어야 할 안뜰은 채워지고, 잘라 낸 모서리는 차가 차지했어요. 지금 바르셀로나는 그 모서리를 사람의 광장으로 되돌리고 있어요 — 바르셀로나 블록은 왜 모서리가 잘려 있을까, 질문을 따라가 봤어요.',
    shorts_desc={'S1': '바르셀로나 에이샴플라의 블록은 한 변이 113.3m이고, 모든 모서리가 45도로 잘려 있어요. 1859년 일데폰스 세르다의 계획이에요. 모퉁이에서 마차와 기차가 쉽게 돌고 멀리 보이도록 한 거죠.\n출처: 바르셀로나대학교, Wikipedia 「Cerdà Plan」, Geography Fieldwork 「The Eixample」',
                 'S2': '바르셀로나는 1854년까지 성벽 안에 갇힌 도시였어요. 1802년 11만 5천 명이던 인구가 1850년 18만 7천 명으로 늘었죠. 1854~1856년 성벽을 허물고, 1859년 세르다의 바둑판 계획이 승인됐어요.\n출처: 바르셀로나대학교, Wikipedia 「Cerdà Plan」',
                 'S3': '바르셀로나는 2016년 포블레노우, 2018년 산안토니에서 슈퍼블록을 시작했어요. 에이샴플라에는 2030년까지 녹색 거리 21개와 교차로 광장 21개(한 곳 약 2,000㎡)를 만들어요. 차를 위해 자른 모서리가 사람의 광장이 되는 거죠.\n출처: 바르셀로나시 「Superilla Barcelona」'},
    thumbs=dict(LONG=dict(img=CM + 'px_grid.jpg', cx=0.5, lines=['바르셀로나 블록은', '왜 모서리가', '잘려 있을까'], sub='한 변 ', accent='113.3m', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'c10_santantoni.jpg', cx=0.5, lines=['차를 위해 자른', '모서리가', '광장이 됐다'], sub='녹색 거리 ', accent='21개', credit='사진 Cataleirxs · CC BY-SA 4.0'),
                LONG_C=dict(img=CM + 'c06_balmes_train.jpg', cx=0.5, lines=['성벽을 허물고', '자로 그은', '도시'], sub='1859년 ', accent='세르다 계획', credit='사진 Wikimedia Commons · Public domain'),
                S1=dict(kind='photo', img=CM + 'px_grid.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='45도', small='모서리를 자른 블록'),
                S2=dict(kind='photo', img=CM + 'c01_wall1909.jpg', credit='사진 Wikimedia Commons · Public domain', cx=0.5, cy=0.5, big='1854', small='성벽을 허문 해'),
                S3=dict(kind='photo', img=CM + 'c08_consell_cent.jpg', credit='사진 Cataleirxs · CC BY-SA 4.0', cx=0.5, cy=0.5, big='21곳', small='모서리가 광장으로')),
)
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
AF = ' · Public domain(AFCEC)' + WC

# 성벽 안 옛 도시와 그 밖에 그은 바둑판
WALLS = ('anim', 'map', dict(bounds=(2.11, 41.36, 2.22, 41.42), city_land=True,
    layers=[dict(g='db', color='brass', width=2.0, alpha=1.0, fill=0.12, at=0)],
    markers=[dict(p='oldcity', label='옛 성벽 안 도시', at=0, color='ink', r=8, off=(1, 0.9), anchor='lm', lcolor='ink', size=24),
             dict(p='pgracia', label='성벽 밖 들판(에이샴플라)', at=1, color='brass', r=8, off=(1, -0.9), anchor='lm', lcolor='ink', size=24)],
    texts=[dict(s='지중해', p=(2.205, 41.372), at=0, size=26, color='soft', alpha=0.8)],
    side=dict(title=('성벽 안 인구', 0), big=('18만 7천 명', 0), sub=('1850년', 0), sub2=('1854~1856년 성벽 철거', 1))))

_SER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series', '')
SERIES = dict(bounds=(-180, -45, 182, 66), title='브동산 세계 도시 이야기', sub='지금까지 열두 도시 · 다음은 No.013', tw=170,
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
         dict(no=11, name='도쿄', lon=139.69, lat=35.69, thumb=_SER + 'ep11.jpg', off=(-0.3, 1.5)),
         dict(no=12, name='바르셀로나', lon=2.17, lat=41.39, thumb=_SER + 'ep12.jpg', off=(0.4, -1.7))],
    next=dict(no=13, name='뉴욕', country='미국', lon=-74.0, lat=40.71, off=(1.1, -0.9)))

LONG = [
  # ── HOOK
  dict(chap='오프닝', loc='barcelona', title=True, shots=[('clip', '3143890', 0)], lines=[
    ('도쿄는 땅을 지키려고 건물을 갈아 끼우는 도시였죠.', None),
    ('그럼 도시를 처음부터 자로 그어 설계한 곳은, 어떤 모습일까요?', None)]),
  dict(chap='오프닝', loc='pgracia', attrib=MBA, shots=[('ge', MB + 'm2_eixample.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
    ('하늘에서 바르셀로나를 보면, 똑같은 블록이 끝없이 이어져요.', None),
    ('그런데 자세히 보면, 블록마다 네 모서리가 비스듬히 잘려 있어요.', None)]),
  dict(chap='오프닝', loc='pgracia', attrib=PEX, shots=[('clip', '37277254', 2)], lines=[
    ('길모퉁이에 서 보면, 건물 벽이 모퉁이를 비스듬히 감싸고 있죠.', None),
    ('바르셀로나 블록은, 왜 모서리가 잘려 있을까요?', None)]),
  # ── CONTEXT
  dict(chap='오프닝', chapter='01  얼마나 큰 도시일까', note='바르셀로나시 면적 101.4㎢ · 인구 INE(2024.11) · 서울 605㎢', shots=[('anim', 'card', dict(title='바르셀로나시',
      items=[('101.4㎢', '시 면적 · 서울의 약 6분의 1', 0), ('약 170만 명', '사는 사람(2024)', 1)],
      src='바르셀로나시 통계 · INE(2024.11)'))], lines=[
    ('먼저 크기부터 볼게요. 바르셀로나시는 101.4㎢, 서울의 6분의 1쯤이에요.', '먼저 크기부터 볼게요. 바르셀로나시는 백일 점 사 제곱킬로미터, 서울의 육분의 일쯤이에요.'),
    ('이 작은 땅에 170만 명쯤이 살아요.', '이 작은 땅에 백칠십만 명쯤이 살아요.')]),
  dict(chap='오프닝', chapter='02  어디에 있을까', attrib=OSM, shots=[('anim', 'flight', dict(
      bounds=(-12.0, 22.0, 132.0, 62.0), via=[], dest='bcn', dest_label='바르셀로나',
      side=dict(title=('인천 → 바르셀로나', 0), big=('약 14시간', 0), sub=('직선거리 약 9,600km', 0), sub2=('스페인 카탈루냐', 0))))], lines=[
    ('그리고 인천에서 직항으로 14시간쯤, 직선으로 9,600km쯤 떨어진 스페인 지중해의 도시예요.', '그리고 인천에서 직항으로 열네 시간쯤, 직선으로 구천육백 킬로미터쯤 떨어진 스페인 지중해의 도시예요.'),
    ('이 도시의 모서리가 왜 잘렸는지 알려면, 먼저 성벽부터 봐야 해요.', None)]),
  # ── ORIGIN: 성벽에 갇힌 도시
  dict(chap='1  성벽에 갇힌 도시', chapter='1 / 6  성벽 안에는 몇 명이 살았을까', here=0, loc='oldcity', attrib=PEX, shots=[('clip', '28115463', 0), ('clip', '28115459', 2)], lines=[
    ('먼저 성벽 이야기예요. 바르셀로나는 1854년까지, 중세 성벽 안에 갇힌 도시였어요.', '먼저 성벽 이야기예요. 바르셀로나는 천팔백오십사 년까지, 중세 성벽 안에 갇힌 도시였어요.'),
    ('지금의 고딕 지구, 좁은 골목이 그때의 흔적이에요.', None)]),
  dict(chap='1  성벽에 갇힌 도시', here=0, loc='oldcity', attrib='옛 성문 탑을 그린 그림(1882~1929 복제) · Public domain' + WC, shots=[('ge', FIT + 'c02_gate_drawing.jpg', 1.0, 1.12, 0.0, 0.0)],
       note='Wikipedia 「Cerdà Plan」 — 인구 1802년 11만 5천 명, 1850년 18만 7천 명', lines=[
    ('그런데 성벽 안 사람은 1802년 11만 5천 명에서, 1850년 18만 7천 명으로 늘었어요.', '그런데 성벽 안 사람은 천팔백이 년 십일만 오천 명에서, 천팔백오십 년 십팔만 칠천 명으로 늘었어요.'),
    ('하수도도 물도 모자란 좁은 성벽 안에, 사람만 늘어난 거죠.', None)]),
  dict(chap='1  성벽에 갇힌 도시', attrib=OSM, note=SELF + ' · 바르셀로나대학교(성벽 철거 1854~1856)', shots=[WALLS], lines=[
    ('결국 1854년부터 1856년까지, 시민들의 요구로 성벽을 허물었어요.', '결국 천팔백오십사 년부터 천팔백오십육 년까지, 시민들의 요구로 성벽을 허물었어요.'),
    ('성벽 밖에는 넓은 들판이 남았죠.', None)]),
  dict(chap='1  성벽에 갇힌 도시', loc='oldcity', attrib='1909년쯤 남은 성벽 · 사진 Juli Vintró' + AF, shots=[('ge', FIT + 'c01_wall1909.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='1854', t2='성벽을 허물다'), lines=[
    ('그래서 지금은 바닷가 쪽에 성벽이 한 조각 남아 있을 뿐이에요.', None),
    ('그럼 빈 들판에는, 어떤 도시를 그렸을까요?', None)]),
  # ── 숨은 비밀 1: 자로 그은 도시
  dict(chap='2  자로 그은 도시', chapter='2 / 6  빈 들판에 어떤 도시를 그렸을까', attrib='일데폰스 세르다 초상(1878) · 그림 Ramon Martí Alsina · Public domain' + WC,
       shots=[('ge', FIT + 'c03_cerda_portrait.jpg', 1.0, 1.1, 0.0, 0.0)], lines=[
    ('답을 그린 사람은 토목 기술자 일데폰스 세르다예요.', None)]),
  dict(chap='2  자로 그은 도시', attrib='세르다의 확장 계획 지도(1859) · Public domain(BnF)' + WC, shots=[('ge', CM + 'c04b_plan_zoom.jpg', 1.0, 1.3, 0.0, 0.0)],
       caption=dict(line=0, t1='1859', t2='세르다 계획 승인'), note='바르셀로나대학교 — 1859년 왕령으로 승인', lines=[
    ('1859년 승인된 그의 계획은, 들판 전체에 같은 크기의 블록을 바둑판처럼 깔았어요.', '천팔백오십구 년 승인된 그의 계획은, 들판 전체에 같은 크기의 블록을 바둑판처럼 깔았어요.')]),
  dict(chap='2  자로 그은 도시', note='Wikipedia 「Cerdà Plan」 · Geography Fieldwork 「The Eixample」', shots=[('anim', 'card', dict(title='세르다가 그은 선',
      items=[('113.3m', '블록 한 변', 0), ('20m', '기본 길 너비', 0), ('45도', '잘라 낸 모서리', 1)],
      src='Wikipedia 「Cerdà Plan」 · Geography Fieldwork'))], lines=[
    ('그 블록 한 변은 113.3m, 기본 길 너비는 20m예요.', '그 블록 한 변은 백십삼 점 삼 미터, 기본 길 너비는 이십 미터예요.'),
    ('그리고 모든 블록의 모서리를, 45도로 잘라 냈죠.', '그리고 모든 블록의 모서리를, 사십오 도로 잘라 냈죠.')]),
  dict(chap='2  자로 그은 도시', here=1, loc='pgracia', attrib=MBA, shots=[('ge', MB + 'm3_corner.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
    ('그런데 모서리를 자른 까닭은 길 위의 탈것 때문이에요.', None),
    ('네거리마다 마차와 기차가 쉽게 돌고, 멀리까지 내다보이게 한 거죠.', None)]),
  dict(chap='2  자로 그은 도시', here=2, loc='balmes', attrib='발메스 거리를 지나는 증기기차(1888~1910) · 사진 Màrius Aguirre' + AF,
       shots=[('ge', FIT + 'c06_balmes_train.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=0, t1='1888~1910', t2='발메스 거리의 증기기차'), lines=[
    ('실제로 이 블록들 사이로, 증기기차가 지나다녔어요.', None),
    ('잘린 모서리는 처음부터 탈것을 위한 자리였죠.', None)]),
  dict(chap='2  자로 그은 도시', here=1, loc='pgracia', attrib='그라시아 거리(1902) · 사진 Màrius Aguirre' + AF, shots=[('ge', FIT + 'c05_pgracia1902.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('그렇게 새 도시, 에이샴플라가 성벽 밖에 생겨났어요.', None),
    ('그럼 블록의 안쪽은, 어떻게 쓰려고 했을까요?', None)]),
  # ── 숨은 비밀 2: 비어 있어야 할 안뜰
  dict(chap='3  비어 있어야 할 안뜰', chapter='3 / 6  블록 안은 왜 비어 있지 않을까', loc='santantoni', attrib=MBA, shots=[('ge', MB + 'm5_santantoni.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
    ('세르다는 블록의 두 면에만 건물을 짓고, 가운데는 정원으로 비워 두려 했어요.', None),
    ('햇빛과 바람이 모든 집에 들게 하려고요.', None)]),
  dict(chap='3  비어 있어야 할 안뜰', loc='pgracia', attrib=PEX, shots=[('clip', '3143827', 6), ('clip', '3143825', 3)],
       note='바르셀로나시 BCN Metròpolis — 처음엔 두 면만, 결국 네 면 모두 짓도록 허용', lines=[
    ('하지만 땅 주인들은 네 면을 모두 짓고, 안뜰까지 건물로 채웠어요.', None),
    ('하늘에서 보면, 블록마다 꽉 차 있죠.', None)]),
  dict(chap='3  비어 있어야 할 안뜰', loc='santantoni', attrib=PEX, shots=[('clip', '19699325', 0), ('clip', '7809653', 4)],
       note='바르셀로나시 — 1987년부터 블록 안뜰 되찾기, 공개 정원 약 50곳', lines=[
    ('그래서 시는 1987년부터 안뜰을 하나씩 되찾고 있어요. 지금 공개된 안뜰 정원이 50곳쯤이에요.', '그래서 시는 천구백팔십칠 년부터 안뜰을 하나씩 되찾고 있어요. 지금 공개된 안뜰 정원이 오십 곳쯤이에요.'),
    ('그런데 잘라 낸 모서리는, 지금 누구 차지일까요?', None)]),
  # ── 반전: 모서리가 광장이 된다
  dict(chap='반전  모서리는 누구의 것일까', chapter='반전  모서리는 누구의 것일까', loc='pgracia', attrib=PEX, shots=[('clip', '29218982', 1), ('clip', '28663640', 2)], lines=[
    ('기차가 사라진 자리를 차가 채웠어요.', None),
    ('넓은 모서리는 차가 돌고, 서고, 세워 두는 곳이 됐죠.', None)]),
  dict(chap='반전  모서리는 누구의 것일까', here=3, loc='santantoni', attrib='산안토니 슈퍼블록(2023) · 사진 Cataleirxs · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c10_santantoni.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='2018', t2='산안토니 슈퍼블록'), note='WHO · 바르셀로나시 — 2016년 포블레노우, 2018년 산안토니', lines=[
    ('그러다 2016년, 바르셀로나는 블록 몇 개를 묶어 차를 줄이는 슈퍼블록을 시작했어요.', '그러다 이천십육 년, 바르셀로나는 블록 몇 개를 묶어 차를 줄이는 슈퍼블록을 시작했어요.'),
    ('2018년 산안토니에서는, 모서리 교차로가 벤치와 나무가 있는 광장이 됐죠.', '이천십팔 년 산안토니에서는, 모서리 교차로가 벤치와 나무가 있는 광장이 됐죠.')]),
  dict(chap='반전  모서리는 누구의 것일까', note='바르셀로나시 「Superilla Barcelona」 — 녹색 거리 21개, 교차로 광장 21개(한 곳 약 2,000㎡), 2030년까지', shots=[('anim', 'card', dict(title='에이샴플라 슈퍼블록 계획',
      items=[('21개', '녹색 거리', 0), ('21곳', '교차로 광장(한 곳 약 2,000㎡)', 1), ('2030년', '완성 목표', 0)],
      src='바르셀로나시 「Superilla Barcelona」'))], lines=[
    ('에이샴플라에는 2030년까지 녹색 거리 21개와, 교차로 광장 21곳을 만들어요.', '에이샴플라에는 이천삼십 년까지 녹색 거리 스물한 개와, 교차로 광장 스물한 곳을 만들어요.'),
    ('광장 한 곳이 2,000㎡쯤, 바로 잘라 낸 모서리들이 모인 자리예요.', '광장 한 곳이 이천 제곱미터쯤, 바로 잘라 낸 모서리들이 모인 자리예요.')]),
  dict(chap='반전  모서리는 누구의 것일까', here=3, loc='consell', attrib='콘셀 데 센트 녹색 거리(2023) · 사진 Cataleirxs · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c08_consell_cent.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('차가 돌라고 자른 모서리가, 150년 만에 사람이 머무는 자리가 된 거예요.', '차가 돌라고 자른 모서리가, 백오십 년 만에 사람이 머무는 자리가 된 거예요.'),
    ('그런데 도시가 살기 좋아지면, 그 도시엔 누가 살게 될까요?', None)]),
  # ── 반전 2: 사람이 밀려난다
  dict(chap='반전 2  누가 살 수 있을까', chapter='반전 2  누가 이 도시에 살 수 있을까', loc='oldcity', attrib=PEX, shots=[('clip', '1088376', 3), ('clip', '29219088', 2)], lines=[
    ('바르셀로나는 스페인에서 외국인 관광객이 가장 많이 찾는 도시예요.', None),
    ('관광객에게 빌려주는 집이 늘면서, 사는 사람의 집값이 올랐어요.', None)]),
  dict(chap='반전 2  누가 살 수 있을까', note='Reuters·Irish Times(2024.6.22) — 콜보니 시장 발표', shots=[('anim', 'card', dict(title='바르셀로나의 집 문제',
      items=[('68%', '10년 새 오른 월세', 1), ('10,101곳', '면허가 끝날 관광 아파트', 0), ('2028.11', '면허 종료 시점', 0)],
      src='Reuters · Irish Times(2024.6.22)'))], lines=[
    ('그래서 시장은 10년 새 월세가 68% 올랐다고 밝혔어요.', '그래서 시장은 십 년 새 월세가 육십팔 퍼센트 올랐다고 밝혔어요.'),
    ('그리고 관광 아파트 10,101곳의 면허를, 2028년 11월에 모두 끝내겠다고 했죠.', '그리고 관광 아파트 만백한 곳의 면허를, 이천이십팔 년 십일월에 모두 끝내겠다고 했죠.')]),
  # ── INSIGHT
  dict(chap='마무리', chapter='마무리  바르셀로나가 남긴 답', attrib=OSM, note=SELF, shots=[('anim', 'recap', dict(bounds=(2.11, 41.36, 2.22, 41.42), stops=STOPS, far=[],
      layers=[dict(g='db', color='brass', width=1.4, alpha=0.9, fill=0.15)],
      offsets={1: (1, 0.9), 2: (1, -0.9), 3: (-1, -0.9), 4: (-1, 0.9)},
      side=dict(title=('바르셀로나에서 본 것', 0), big=('네 곳', 0), sub=('고딕 지구 → 산안토니', 0))))], lines=[
    ('이제 처음 질문으로 돌아가 볼게요.', None),
    ('성벽 안 고딕 지구, 바둑판의 그라시아 거리, 기차가 달리던 발메스 거리, 그리고 광장이 된 산안토니까지요.', None)]),
  dict(chap='마무리', loc='barcelona', attrib=PEX, shots=[('clip', '40445601', 4)], lines=[
    ('결국 바르셀로나 블록의 모서리는, 마차와 기차가 돌라고 잘라 낸 자리였어요.', None),
    ('그리고 150년 뒤, 그 모서리는 사람이 머무는 광장이 되고 있죠. 바르셀로나는 처음 그은 선을 버리지 않고, 고쳐 쓰는 도시예요.', '그리고 백오십 년 뒤, 그 모서리는 사람이 머무는 광장이 되고 있죠. 바르셀로나는 처음 그은 선을 버리지 않고, 고쳐 쓰는 도시예요.')]),
  dict(chap='마무리', note='서울시 미디어허브(2025) · 서울시 교통 누리집(2025.3.11)', shots=[('anim', 'card', dict(title='한국 서울의 길',
      items=[('약 85km', '2025년 정비하는 보도', 1), ('9곳', '2025년 보행환경 개선·보행자 우선도로', 0)],
      src='서울시 미디어허브 · 서울시 교통 누리집(2025)'))], lines=[
    ('그럼 서울은 어떨까요. 서울도 2025년에 보도 85km를 고치고, 9곳을 걷기 좋은 길로 바꿔요.', '그럼 서울은 어떨까요. 서울도 이천이십오 년에 보도 팔십오 킬로미터를 고치고, 아홉 곳을 걷기 좋은 길로 바꿔요.'),
    ('우리 동네 길모퉁이는, 지금 누구를 위한 자리일까요?', None)]),
  dict(chap='마무리', end=True, attrib='Natural Earth', note=SELF, shots=[('anim', 'series', SERIES)], lines=[
    ('브동산 세계 도시 이야기는 호치민에서 시작해 도쿄를 지나, 열두 번째 도시 바르셀로나까지 왔어요.', None),
    ('다음 도시는 모서리를 자르지 않은 바둑판, 미국의 뉴욕이에요.', None)]),
]

S1 = [   # A: 모서리가 잘린 팔각형 블록
  dict(tag='하늘에서 본 바르셀로나', attrib=PEX, loc='barcelona', shots=[('clip', '3143890', 2)], lines=[
      ('하늘에서 바르셀로나를 보면, 블록마다 모서리가 잘려 있어요.', None, '모서리')]),
  dict(tag='세르다 계획', loc='pgracia', shots=[('anim', 'card', dict(title='1859년 세르다 계획', items=[('113.3m', '블록 한 변', 0), ('45도', '잘라 낸 모서리', 1)],
       src='Wikipedia 「Cerdà Plan」'))], lines=[
      ('1859년 세르다가 그은 블록은, 한 변이 113.3m예요.', '천팔백오십구 년 세르다가 그은 블록은, 한 변이 백십삼 점 삼 미터예요.', '113.3m')]),
  dict(tag='모서리를 자른 이유', attrib=MBA, loc='pgracia', shots=[('ge', MB + 'm3_corner.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('모서리는 45도로 잘랐어요. 마차와 기차가 쉽게 돌고, 멀리 보이게요.', '모서리는 사십오 도로 잘랐어요. 마차와 기차가 쉽게 돌고, 멀리 보이게요.', '45도')]),
  dict(tag='1888~1910', attrib='Public domain' + WC, loc='balmes', shots=[('ge', FITS + 'c06_balmes_train.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('실제로 블록 사이로 증기기차가 다녔죠.', None, '증기기차')]),
  dict(tag='그라시아 거리', attrib=PEX, loc='pgracia', shots=[('clip', '37277254', 4)], lines=[
      ('그래서 네거리마다, 건물이 모퉁이를 비스듬히 감싸요.', None, '비스듬히')]),
  dict(tag='지금은', attrib=PEX, loc='pgracia', shots=[('clip', '29218982', 4)], lines=[
      ('그런데 그 넓은 모서리, 지금은 누가 차지했을까요?', None, '누가')]),
  dict(tag='바르셀로나', loc='barcelona', end=True, shots=[('clip', '3143824', 0)], lines=[('잘린 모서리의 다음 이야기, 본편에서 이어져요.', None, '본편')]),
]
S2 = [   # B: 성벽을 허물고 자로 그은 도시
  dict(tag='1854년까지', attrib=PEX, loc='oldcity', shots=[('clip', '28115459', 0)], lines=[
      ('바르셀로나는 1854년까지, 성벽 안에 갇힌 도시였어요.', '바르셀로나는 천팔백오십사 년까지, 성벽 안에 갇힌 도시였어요.', '성벽')]),
  dict(tag='늘어난 사람', loc='oldcity', shots=[('anim', 'card', dict(title='성벽 안 인구', items=[('11만 5천 명', '1802년', 0), ('18만 7천 명', '1850년', 1)],
       src='Wikipedia 「Cerdà Plan」'))], lines=[
      ('성벽 안 사람은 1850년, 18만 7천 명까지 늘었죠.', '성벽 안 사람은 천팔백오십 년, 십팔만 칠천 명까지 늘었죠.', '18만 7천 명')]),
  dict(tag='성벽을 허물다', attrib='Public domain(AFCEC)', loc='oldcity', shots=[('ge', FITS + 'c01_wall1909.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('결국 1854년부터 성벽을 허물었어요.', '결국 천팔백오십사 년부터 성벽을 허물었어요.', '허물었어요')]),
  dict(tag='1859년 세르다 계획', attrib='Public domain(BnF)', loc='pgracia', shots=[('ge', FITS + 'c04_cerda_plan1859.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('빈 들판에는 1859년, 세르다의 바둑판이 그려졌죠.', '빈 들판에는 천팔백오십구 년, 세르다의 바둑판이 그려졌죠.', '바둑판')]),
  dict(tag='안뜰은 정원으로', attrib=PEX, loc='pgracia', shots=[('clip', '3143825', 2)], lines=[
      ('블록 가운데는 정원으로 비우려 했는데,', None, '정원'),
      ('땅 주인들이 결국 안뜰까지 채웠어요.', None, '채웠어요')]),
  dict(tag='되찾는 안뜰', attrib=PEX, loc='santantoni', shots=[('clip', '19699325', 1)], lines=[
      ('그래서 1987년부터 안뜰을 되찾고 있어요.', '그래서 천구백팔십칠 년부터 안뜰을 되찾고 있어요.', '되찾고')]),
  dict(tag='바르셀로나', loc='barcelona', end=True, shots=[('clip', '3143901', 0)], lines=[('자로 그은 도시의 비밀, 본편에서 이어져요.', None, '본편')]),
]
S3 = [   # C: 차의 모서리가 사람의 광장으로 — 반전·한국 비교
  dict(tag='네거리의 모서리', attrib=PEX, loc='pgracia', shots=[('clip', '28663640', 3)], lines=[
      ('바르셀로나는 블록 모서리를 잘라, 차가 돌 자리를 만들었어요.', None, '모서리'),
      ('네거리마다 넓은 빈자리가 생겼죠.', None, '넓은')]),
  dict(tag='2016년부터', attrib='CC BY-SA 4.0 · Cataleirxs', loc='santantoni', shots=[('ge', FITS + 'c10_santantoni.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('그런데 2016년부터, 차를 줄이는 슈퍼블록을 만들었죠.', '그런데 이천십육 년부터, 차를 줄이는 슈퍼블록을 만들었죠.', '슈퍼블록')]),
  dict(tag='녹색 거리 21개', loc='santantoni', shots=[('anim', 'card', dict(title='에이샴플라 계획(2030년까지)', items=[('21개', '녹색 거리', 0), ('21곳', '교차로 광장', 1)],
       src='바르셀로나시 「Superilla Barcelona」'))], lines=[
      ('2030년까지 녹색 거리 21개와 교차로 광장 21곳을 만들어요.', '이천삼십 년까지 녹색 거리 스물한 개와 교차로 광장 스물한 곳을 만들어요.', '21곳')]),
  dict(tag='모서리가 광장으로', attrib='CC BY-SA 4.0 · Cataleirxs', loc='consell', shots=[('ge', FITS + 'c08_consell_cent.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('차를 위해 자른 모서리가, 사람의 광장이 되는 거예요.', None, '광장')]),
  dict(tag='한국은?', loc='barcelona', shots=[('anim', 'card', dict(title='한국 서울(2025)', items=[('약 85km', '정비하는 보도', 1), ('9곳', '보행환경 개선', 0)],
       src='서울시(2025)'))], lines=[
      ('서울도 2025년, 보도 85km를 고치고 9곳을 걷기 좋은 길로 바꿔요.', '서울도 이천이십오 년, 보도 팔십오 킬로미터를 고치고 아홉 곳을 걷기 좋은 길로 바꿔요.', '85km')]),
  dict(tag='바르셀로나', loc='barcelona', end=True, shots=[('clip', '40445601', 10)], lines=[('우리 동네 모퉁이는 누구를 위한 자리일까요?', None, '누구를')]),
]

TAGS = ['바르셀로나', '스페인', '세계 도시 이야기', '도시의 비밀', '에이샴플라', '세르다 계획', '슈퍼블록', '바둑판 도시', '도시계획',
        '관광 아파트', '도시이야기', '브동산']

SOURCES = [
    ('바르셀로나시 통계·Wikipedia 「Barcelona」 — 시 면적 101.4㎢', 'https://en.wikipedia.org/wiki/Barcelona'),
    ('idealista(INE 2024.11 인구) — 바르셀로나시 인구 1,702,547명', 'https://www.idealista.com/en/news/lifestyle-in-spain/2025/03/27/834965-what-is-the-population-of-barcelona-in-2025'),
    ('서울 면적 605㎢ — 서울특별시 통계', 'https://data.seoul.go.kr/'),
    ('트립스토어 — 인천~바르셀로나 직항 약 14시간', 'https://www.tripstore.kr/blog/%EC%8A%A4%ED%8E%98%EC%9D%B8-%ED%95%AD%EA%B3%B5-%EB%B9%84%ED%96%89%EC%8B%9C%EA%B0%84-%EA%B0%80%EA%B2%A9-%EB%B9%84%EA%B5%90'),
    ('바르셀로나대학교 「The old city and the walls」 — 성벽 철거 1854~1856', 'https://www.ub.edu/visitavirtual/visitavirtualEH/index.php/en/get-to-know-the-university-of-barcelona/the-city-in-the-nineteenth-century/the-old-city-and-the-walls'),
    ('Wikipedia 「Cerdà Plan」 — 인구 1802년 11만 5천, 1850년 18만 7천 · 블록 113.3m · 길 20m', 'https://en.wikipedia.org/wiki/Cerd%C3%A0_Plan'),
    ('바르셀로나대학교 「The Cerdà Plan」 — 1859년 승인, 두 면 건물과 가운데 정원', 'https://www.ub.edu/visitavirtual/visitavirtualEH/index.php/en/get-to-know-the-university-of-barcelona/the-city-in-the-nineteenth-century/the-eixample-and-the-historic-building/399-the-cerda-plan'),
    ('Geography Fieldwork 「The Eixample」 — 45도 모서리(차플란)는 탈것(대중교통)이 쉽게 돌도록', 'https://geographyfieldwork.com/Eixample.htm'),
    ('바르셀로나시 BCN Metròpolis 「Petits paradisos」 — 네 면 건축 허용, 공개 안뜰 정원 약 50곳', 'https://www.barcelona.cat/bcnmetropolis/2007-2017/en/calaixera/reports/petits-paradisos-jardins-ocults-als-interiors-dilla-de-leixample/'),
    ('Barcelona Bus Turístic — 1987년부터 블록 안뜰 되찾기', 'https://www.barcelonabusturistic.cat/en/eixample-block-interiors'),
    ('WHO — 2016년 첫 슈퍼블록(포블레노우), 산안토니', 'https://www.who.int/news-room/feature-stories/detail/barcelona-using-urban-design-to-improve-urban-health'),
    ('바르셀로나시 「Turning Barcelona into a big superblock」 — 녹색 거리 21개, 교차로 광장 21곳(약 2,000㎡)', 'https://ajuntament.barcelona.cat/dretssocials/en/noticia/1005852'),
    ('바르셀로나시 Superilles — 2030년까지 녹색 거리 21개·광장 21곳', 'https://ajuntament.barcelona.cat/superilles/en/noticia/1144357'),
    ('Irish Times·Reuters(2024.6.22) — 관광 아파트 10,101곳 면허 2028년 11월 종료, 10년 새 월세 68% 상승', 'https://www.irishtimes.com/world/europe/2024/06/22/barcelona-to-ban-apartment-rentals-to-tourists-by-2028-in-bid-to-tackle-soaring-housing-costs'),
    ('서울시 미디어허브(2025) — 2025년 보도 약 85km 정비', 'https://mediahub.seoul.go.kr/archives/2013104'),
    ('서울시 교통 누리집(2025.3.11) — 2025년 보행환경 개선 9곳', 'https://news.seoul.go.kr/traffic/archives/513806'),
]
