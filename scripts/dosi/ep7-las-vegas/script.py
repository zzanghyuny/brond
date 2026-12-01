import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 — 도시의 비밀 No.007 (CITY-007-LASVEGAS)
라스베이거스 스트립은 왜 라스베이거스에 없을까. 가로 본편(LONG) + 쇼츠 3편(S1·S2·S3).
2026.12.1 Paul 승인 기획(세계 도시 이야기 — 도시의 비밀): 본편은 작업지시서의 6단 구조
Hook(0:00~0:15) → Context(~0:45: 면적 비교·항로·지형) → Origin(~1:40) → Discovery(~3:00) → Twist(~4:20) → Insight(~5:00) → 시리즈 여정.
표현 방식(나라 표기·면적 비교·항로·지형→'지금 여기' 미니맵·장소별 구글 어스→드론→사진·다녀온 곳 다시 보기·세계지도 여정)은 바쿠·카트만두 편 그대로.
역사 장면은 기록사진만(AI 재현 없음, Paul 2026.12.1).
shot: ('clip', pexels_id, start) | ('ge', 이미지, 시작배율, 끝배율, 가로이동, 세로이동) | ('anim', name, {opts})
line: (자막, 읽을 문장 또는 None) — 숫자는 읽을 문장에서 한글로 푼다.
"""
GE = '/home/claude/media/gearth_lv/'
PH = '/home/claude/media/photos_lv/'
PX = PH + 'px/'
CM = PH + 'cm/'
GEA = 'Google Earth · 2026 이미지'
GEV = 'Google Earth'
MM = (-115.36, 35.97, -114.90, 36.30)            # '지금 여기' 미니맵 범위(라스베이거스 골짜기)
MMFAR = (-115.30, 35.93, -114.68, 36.26)         # 후버 댐·미드호가 들어오는 넓은 범위
STOPS = [('springs', '샘과 철도'), ('hoover', '댐과 도박'), ('sahara', '시 경계 밖 스트립'),
         ('intake', '강물 1.8%'), ('wash', '돌아오는 물'), ('edge', '정부 땅의 끝')]
EP = dict(
    voice='ko-KR-SunHiNeural',   # 2026.12.1 Paul: 목소리를 여성으로
    question_key='시 밖',          # 제목 질문의 열쇠말 — 처음·중간·끝에 다시 나온다(story_check.py)
    story=['스트립은 왜 라스베이거스시 밖에 있을까?',
           '→ 사막의 샘을 철도가 골라 마을이 섰다 → 그런데 철도 마을이 어떻게 도박의 도시가?',
           '→ 댐 공사 8일 뒤 도박 합법화, 노동자 마을은 도박 금지 → 그런데 카지노는 왜 시 밖에?',
           '→ 시 세금·규제를 피해 경계 밖에 섰고, 합병을 막으려 파라다이스를 만들었다',
           '→ 하지만 사막의 규칙(물)은 못 피한다: 강물 1.8% → 쓴 물을 되돌려 한 번 더 → 결국 잔디 금지(반전)',
           '→ 물만이 아니다: 처음에 깔아 둔 정부 땅 85%가 도시의 끝을 정한다',
           '답: 스트립이 시 밖에 있는 것도, 집이 사막에서 끊기는 것도 규칙이 정했다 — 다음 편은 그 반대, 규칙이 없던 구룡성채'],
    no=7, city='라스베이거스', country='미국', slug='las-vegas', key='lv', series_id='CITY-007-LASVEGAS',
    title='라스베이거스 스트립은 왜 라스베이거스에 없을까', subtitle='사막 위에 규칙으로 세운 도시',
    yt_title='라스베이거스 스트립은 왜 라스베이거스에 없을까 | 라스베이거스(미국) · 세계 도시 이야기',
    title_options=['라스베이거스 스트립은 왜 라스베이거스에 없을까 (추천)', '물도 부족한 사막에 거대 도시를 만든 이유', '강물의 1.8%로 235만 명이 사는 도시',
                   '사막 위 황금 도시는 누가 설계했을까?', '잔디가 불법이 되는 도시'],
    shorts={'S1': ('라스베이거스 스트립은 왜', '라스베이거스에 없을까'), 'S2': ('라스베이거스는 강물', '1.8%로 어떻게 살까'),
            'S3': ('라스베이거스 땅의 85%가', '정부 땅이라면?')},
    shorts_title={'S1': '라스베이거스 스트립은 왜 라스베이거스에 없을까 | 라스베이거스(미국) · 세계 도시 이야기',
                  'S2': '강물의 1.8%로 235만 명이 사는 법 | 라스베이거스(미국) · 세계 도시 이야기',
                  'S3': '땅의 85%가 정부 땅인 도시, 집은 어디에 짓나 | 라스베이거스(미국) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_lv/', geo='/home/claude/brond/scripts/dosi/ep7-las-vegas/geo.json',
    work='/home/claude/work/ep7/', center=(-115.15, 36.17),
    stops=STOPS, minimap_bounds=MM, minimap_far={1: MMFAR, 3: MMFAR}, minimap_outline=['valley', 'mead', 'lvwash'], minimap_layers=['lv'], minimap_rivers=['lvwash'],
    names={'LONG': 'las-vegas-dosi-7-youtube', 'S1': 'las-vegas-dosi-7-shorts-strip', 'S2': 'las-vegas-dosi-7-shorts-water', 'S3': 'las-vegas-dosi-7-shorts-land'},
    credits_map='지도  © OpenStreetMap contributors · Natural Earth · Copernicus DEM',
    credits_ge='위성·3D 화면  Google Earth · 영상  Pexels · NASA SVS · 사진  Pexels · Wikimedia Commons · NARA', ge_attrib='Google Earth',
    site_url='https://www.brandongsan.com/posts/las-vegas-city-structure.html',
    photo_credits=['Pexels 영상·사진(Pexels License)',
                   'NASA Scientific Visualization Studio, 「Urban Growth in Las Vegas」(SVS15017)·「Lake Mead Recedes」(SVS15010), Landsat · Public domain',
                   '「Photograph of people outside of the First State Bank of Las Vegas (Nev.), 1905」 · Public domain · https://commons.wikimedia.org/wiki/File:Photograph_of_people_outside_of_the_First_State_Bank_of_Las_Vegas_(Nev.),_1905.tif',
                   'NARA, 「Blasting in Black Canyon」(1932) · Public domain · https://commons.wikimedia.org/wiki/File:Blasting_in_Black_Canyon_-_NARA_-_293773.tif',
                   'NARA, 「Group of visitors viewing Boulder Dam construction operations」(1933) · Public domain · https://commons.wikimedia.org/wiki/File:Group_of_visitors_viewing_Boulder_Dam_construction_operations_from_Lookout_Point_on_Nevada_rim_of_Black_Canyon_-_NARA_-_293881.jpg',
                   'NARA, 「View of a portion of Boulder City from Upper Tank Hill」(1933) · Public domain · https://commons.wikimedia.org/wiki/File:%22View_of_a_portion_of_Boulder_City_from_Upper_Tank_Hill_showing_residences_under_construction_by_Babcock_%26_Wilcox..._-_NARA_-_293814.jpg',
                   'Frasher Foto, 「El Rancho Las Vegas」(1940년대 엽서) · Public domain · https://commons.wikimedia.org/wiki/File:El_Rancho_Las_Vegas_-_Frasher_Foto_postcard_1940s.jpg',
                   'Stan Shebs, 「Las Vegas Wash 7」 · CC BY-SA 3.0 · https://commons.wikimedia.org/wiki/File:Las_Vegas_Wash_7.jpg',
                   'Ken Lund, 「The Las Vegas Wash and the Clark County Wetlands at Sunrise」 · CC BY-SA 2.0 · https://commons.wikimedia.org/wiki/File:The_Las_Vegas_Wash_and_the_Clark_County_Wetlands_at_Sunrise.jpg'],
    yt_intro='해마다 수천만 명이 찾는 라스베이거스 스트립은 사실 라스베이거스시 밖에 있어요. 1905년 철도가 고른 샘, 1931년 댐 공사와 도박 합법화, 1950년 시 경계 밖에 따로 만든 타운 파라다이스, 콜로라도강 물의 1.8%뿐인 네바다의 몫, 쓴 물을 호수로 돌려보내는 물길, 그리고 골짜기 땅의 85%를 가진 연방 정부까지 — 구글 어스와 드론 실사, 기록사진으로 사막 위 도시를 만든 규칙 여섯 가지를 따라가 봤어요.',
    shorts_desc={'S1': '1941년 첫 리조트 카지노 엘 란초 베이거스는 시 세금과 규제를 피해 시 경계 바로 밖 91번 국도에 섰어요. 1950년 시가 이 땅을 합치려 하자 카지노들은 비법인 타운 파라다이스를 만들어 막았고, 스트립은 지금도 라스베이거스시 밖(클라크 카운티)에 있어요.\n출처: Las Vegas Review-Journal, Wikipedia(El Rancho Vegas·Paradise, Nevada), The Nevada Independent',
                 'S2': '라스베이거스 물의 약 90%는 미드호(콜로라도강)에서 와요. 1928년 정한 몫으로 네바다는 강물의 1.8%(연 30만 에이커피트)만 받아요. 집 안에서 쓴 물은 정화해 라스베이거스 워시로 호수에 돌려보내고, 그만큼 다시 퍼 올려 공급을 70% 가까이 늘려요. 2027년 1월 1일부터는 보기만 하는 잔디에 콜로라도강 물을 쓸 수 없어요(AB356).\n출처: 미국 국립공원관리청(NPS), 남부네바다수자원청(SNWA), 미국 개척국(USBR), 애리조나대 WRRC, 헨더슨시',
                 'S3': '라스베이거스 골짜기 땅의 약 85%는 연방 정부(BLM) 땅이에요. 1998년 남부네바다공유지관리법(SNPLMA)이 판매할 수 있는 땅의 경계를 그었고, 2025회계연도 초 그 안에 팔 수 있게 남은 땅은 2만 7천 에이커(약 110㎢)를 조금 넘어요.\n출처: Las Vegas Review-Journal, 미국 토지관리국(BLM) SNPLMA FAQ(2025.12), NASA SVS'},
    thumbs=dict(LONG=dict(clip='18065154', t=4, cx=0.55, lines=['스트립은', '라스베이거스에', '없다'], sub='시 경계 밖 · ', accent='1950'),
                LONG_B=dict(img=PX + 'p_28034910.jpg', cx=0.5, lines=['강물', '1.8%로 선', '사막 도시'], sub='골짜기 인구 ', accent='235만', credit='사진 Pexels'),
                LONG_C=dict(clip='9814054', t=6, cx=0.5, lines=['사막에', '선을 그은', '도시'], sub='정부 땅 ', accent='85%'),
                S1=dict(kind='photo', img=PX + 'p_18041018.jpg', credit='사진 Pexels', cx=0.5, cy=0.5, big='1950', small='스트립이 시 밖에 남은 해'),
                S2=dict(kind='photo', img=PX + 'p_28034910.jpg', credit='사진 Pexels', cx=0.45, cy=0.5, big='1.8%', small='네바다의 콜로라도강 몫'),
                S3=dict(kind='photo', img=PX + 'p_23961607.jpg', credit='사진 Pexels', cx=0.5, cy=0.5, big='85%', small='골짜기 땅 중 연방 정부 땅')),
)
OSM = '© OpenStreetMap contributors · Natural Earth'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '사진 Pexels'
NASA = 'NASA SVS · Landsat · Public domain'
NARA = '미국 국립기록관리청(NARA) · Public domain'

TERRAIN = ('anim', 'map', dict(bounds=(-115.95, 35.80, -114.40, 36.50), raster=('/home/claude/work/ep7/hillshade.png', (-116.0, 35.0, -114.0, 37.0), 1.0),
    layers=[dict(g='valley', color='brass', width=1.6, alpha=0.85, fill=0.14, at=0, d=0.2, label=('라스베이거스 골짜기', -115.16, 36.37), lcolor='brass'),
            dict(g='mead', color=(0x6E, 0x8F, 0xB0), width=1.4, alpha=1.0, fill=0.75, at=1, label=('미드호', -114.55, 36.25), lcolor='ink'),
            dict(g='colorado', color=(0x6E, 0x8F, 0xB0), width=3.0, alpha=1.0, at=1)],
    markers=[dict(p='lasvegas', label='라스베이거스', at=0, d=0.2, off=(1, -0.9), size=30, lcolor='brass', color='brass'),
             dict(p='p_charleston', label='찰스턴산 3,632m', at=1, d=0.0, color='soft', r=5, off=(0, -1.2), anchor='mm', lcolor='soft'),
             dict(p='hoover', label='후버 댐', at=1, d=0.5, color='river', off=(1, 0.8), lcolor='ink')],
    texts=[dict(s='모하비 사막', p=(-115.55, 35.88), at=0, size=26, color='soft', alpha=0.9)],
    side=dict(title=('모하비 사막의 골짜기', 0), big=('106mm', 0), sub=('1년 강수량(1991~2020 평년)', 0), sub2=('서울 1,418mm의 13분의 1', 0)),
    shrink=dict(bounds=MM, rect=(1480, 22, 400, 262))))

STRIPMAP = ('anim', 'map', dict(bounds=(-115.33, 36.02, -115.02, 36.24),
    layers=[dict(g='lv', color='ink', width=1.8, alpha=0.8, fill=0.06, at=0, label=('라스베이거스시', -115.24, 36.215), lcolor='ink'),
            dict(g='paradise', color='brass', width=2.2, alpha=0.95, fill=0.18, at=1, label=('파라다이스(1950)', -115.07, 36.085), lcolor='brass'),
            dict(g='strip', color='brass', width=3.0, alpha=1.0, fill=0.55, at=1, d=0.6)],
    markers=[dict(p='sahara', label='사하라 애비뉴', at=0, d=0.5, color='ink', r=6, off=(1, -0.6), lcolor='ink'),
             dict(p='strip', label='스트립', at=1, d=0.8, color='brass', r=7, off=(-1, 0), anchor='rm', lcolor='brass', size=30)],
    side=dict(title=('시 경계 밖의 스트립', 0), big=('1950', 1), sub=('카지노들이 따로 만든 타운 파라다이스', 1), sub2=('스트립은 클라크 카운티가 다스려요', 1))))

WATERMAP = ('anim', 'map', dict(bounds=(-115.30, 35.96, -114.72, 36.26),
    layers=[dict(g='valley', color='ink', width=1.4, alpha=0.6, fill=0.06, at=0, label=('라스베이거스 골짜기', -115.18, 36.235), lcolor='soft'),
            dict(g='mead', color=(0x6E, 0x8F, 0xB0), width=1.4, alpha=1.0, fill=0.75, at=0, label=('미드호', -114.78, 36.14), lcolor='ink'),
            dict(g='pipe', color='brass', width=3.4, alpha=1.0, at=0, d=0.6, dash=(10, 7)),
            dict(g='lvwash', color=(0x8F, 0xB4, 0xD6), width=3.6, alpha=1.0, at=1, label=('라스베이거스 워시', -114.98, 36.155), lcolor='ink')],
    markers=[dict(p='intake', label='취수구', at=0, d=0.3, color='brass', r=7, off=(0.2, 1.1), anchor='mm', lcolor='brass'),
             dict(p='lasvegas', label='라스베이거스', at=0, d=0.1, color='ink', r=6, off=(-1, -0.7), anchor='rm', lcolor='ink')],
    side=dict(title=('물이 돌아오는 길', 0), big=('+70%', 1), sub=('돌려보낸 만큼 다시 퍼 올려요', 1), sub2=('리턴 플로 크레딧', 1))))

# 시리즈 여정(마무리 장면): 지금까지 나온 편과 다음 편
_SER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series', '')   # 편마다 썸네일 ep<N>.jpg(가로 640px)
SERIES = dict(bounds=(-180, -45, 182, 66), title='브동산 세계 도시 이야기', sub='지금까지 일곱 도시 · 다음은 No.008', tw=190,
    eps=[dict(no=1, name='호치민', lon=106.70, lat=10.78, thumb=_SER + 'ep1.jpg', off=(0.6, 1)),
         dict(no=2, name='충칭', lon=106.55, lat=29.56, thumb=_SER + 'ep2.jpg', off=(-0.75, -1)),
         dict(no=3, name='멕시코시티', lon=-99.13, lat=19.43, wrap=True, thumb=_SER + 'ep3.jpg', off=(0.6, 1)),
         dict(no=4, name='브라질리아', lon=-47.88, lat=-15.79, thumb=_SER + 'ep4.jpg', off=(1, 0.3)),
         dict(no=5, name='바쿠', lon=49.87, lat=40.38, thumb=_SER + 'ep5.jpg', off=(-0.6, -1)),
         dict(no=6, name='카트만두', lon=85.32, lat=27.71, thumb=_SER + 'ep6.jpg', off=(-0.8, 1)),
         dict(no=7, name='라스베이거스', lon=-115.14, lat=36.17, wrap=True, thumb=_SER + 'ep7.jpg', off=(1, -0.2))],
    next=dict(no=8, name='구룡성채', country='홍콩', lon=114.19, lat=22.33, wrap=True, off=(1, 0.15)))

LONG = [
  # 2026.12.1 Paul: 이야기가 이어지게 다시 짬(질문 사슬). 제목 질문 → 답이 다음 질문을 낳게, 장면 첫 줄은 앞 장면과 잇는 말로.
  # ── HOOK: 밤의 스트립 → 사막 → 제목 질문(1회째)
  dict(chap='오프닝', loc='strip', title=True, shots=[('clip', '39734198', 0), ('clip', '18065154', 0)], lines=[
    ('지난해 3,855만 명이 찾은 라스베이거스 스트립.', '지난해 삼천팔백오십오만 명이 찾은 라스베이거스 스트립.'),
    ('그런데 이 스트립, 사실 라스베이거스시가 아니에요.', None)]),
  dict(chap='오프닝', loc='lasvegas', attrib=GEV, shots=[('ge', GE + 'g1_southwest.jpg', 1.0, 1.3, 0.0, 0.0), ('ge', GE + 'g2_valley.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
    ('도시 이름을 단 거리가, 왜 그 도시 밖에 있을까요?', None),
    ('답을 따라가면, 사막에 이 도시를 세운 규칙들이 하나씩 나와요.', None)]),
  # ── CONTEXT: 질문을 키우는 정보만(시 경계 → 사막 한가운데 → 물과 땅 복선)
  dict(chap='오프닝', chapter='01  시는 어디까지일까', attrib=OSM, note=SELF, shots=[('anim', 'overlay', dict(
      city='valley', compare='lv', compare_at=(-115.27, 36.22), compare_label='라스베이거스시 367㎢', compare_label_at=(-115.27, 36.355),
      city_label='골짜기 시가지', city_label_at=(-114.93, 35.93), seoul_at=(-115.10, 36.03),
      side=dict(title=('라스베이거스시', 0), big=('367㎢', 0), sub=('서울의 약 0.6배 · 인구 64만(2020)', 0), sub2=('골짜기 전체 235만 명(2024)', 1))))], lines=[
    ('먼저 시의 크기부터 볼게요. 라스베이거스시는 367㎢, 서울의 0.6배쯤이에요.', '먼저 시의 크기부터 볼게요. 라스베이거스시는 삼백육십칠 제곱킬로미터, 서울의 영 점 육 배쯤이에요.'),
    ('그런데 골짜기 235만 명 가운데 시 안에 사는 사람은 64만뿐이에요.', '그런데 골짜기 이백삼십오만 명 가운데 시 안에 사는 사람은 육십사만뿐이에요.')]),
  dict(chap='오프닝', chapter='02  얼마나 외딴 곳일까', attrib=OSM, shots=[('anim', 'flight', dict(
      bounds=(118.0, 8.0, 252.0, 58.0), via=[], dest='las360', dest_label='라스베이거스',
      side=dict(title=('인천 → 라스베이거스', 0), big=('약 12시간', 0), sub=('대한항공 직항 · 매일(2026년 12월)', 0), sub2=('시차 17시간(겨울)', 0))))], lines=[
    ('이 도시는 인천에서 직항으로 12시간 안팎.', '이 도시는 인천에서 직항으로 열두 시간 안팎.'),
    ('태평양을 건너 내려앉는 곳은, 사막 한가운데예요.', None)]),
  dict(chap='오프닝', chapter='03  왜 하필 사막일까', attrib='Copernicus DEM · ' + OSM, note=SELF, shots=[TERRAIN], lines=[
    ('그곳은 모하비 사막의 골짜기, 비는 서울의 13분의 1쯤 와요.', '그곳은 모하비 사막의 골짜기, 비는 서울의 십삼분의 일쯤 와요.'),
    ('물은 거의 다 동쪽 미드호에서 오고, 골짜기 땅은 대부분 연방 정부 땅이에요.', None)]),
  dict(chap='오프닝', loc=(-115.30, 36.05), shots=[('clip', '30116751', 4), ('clip', '30116749', 2)], lines=[
    ('물도 땅도 넉넉하지 않은 이 골짜기에, 스트립은 어떻게 생겨났을까요?', None),
    ('처음부터 따라가 볼게요. 시작은 사막의 샘 하나예요.', None)]),
  # ── ORIGIN: 샘 → 철도 → (그런데 철도 마을이 어떻게?) → 댐과 도박 → (그런데 카지노는 왜 시 밖에?) → 시 경계 밖
  dict(chap='1  사막에 왜 마을이 생겼을까', chapter='1 / 6  사막에 왜 마을이 생겼을까', here=0, attrib=GEA, loc='fremont', shots=[('ge', GE + 'g5_fremont3d.jpg', 1.0, 1.22, 0.0, 0.0)], lines=[
    ("이 샘 덕분에 붙은 이름이 라스베이거스, 스페인어로 '초원'이에요.", None),
    ('골짜기 한가운데 샘이 솟아, 사막에 풀밭이 있었거든요.', None)]),
  dict(chap='1  사막에 왜 마을이 생겼을까', here=0, loc=(-115.40, 35.90), shots=[('clip', '30116754', 3), ('clip', '30116748', 0)], lines=[
    ('그래서 1902년, 캘리포니아와 유타를 잇던 철도가 이 샘을 중간 거점으로 골랐어요.', '그래서 천구백이년, 캘리포니아와 유타를 잇던 철도가 이 샘을 중간 거점으로 골랐어요.')]),
  dict(chap='1  사막에 왜 마을이 생겼을까', here=0, loc='fremont', attrib='사진 1905년 · Public domain (Wikimedia Commons)', shots=[('ge', CM + 'c01_bank1905.jpg', 1.0, 1.12, 0.0, 0.0)],
       caption=dict(line=0, t1='1905.5.15', t2='철도 회사의 땅 경매'), lines=[
    ('1905년 5월 15일, 철도 회사가 샘 옆 땅을 경매로 팔았어요.', '천구백오년 오월 십오일, 철도 회사가 샘 옆 땅을 경매로 팔았어요.'),
    ('그날이 라스베이거스의 생일이에요.', None)]),
  dict(chap='1  사막에 왜 마을이 생겼을까', here=0, loc='fremont', shots=[('clip', '27469154', 6), ('clip', '27467088', 2)], lines=[
    ('그때 생긴 중심 거리가 지금의 프리몬트 스트리트예요.', None),
    ('그런데 이 작은 철도 마을이, 어떻게 도박의 도시가 됐을까요?', None)]),
  dict(chap='2  어떻게 도박의 도시가 됐을까', chapter='2 / 6  어떻게 도박의 도시가 됐을까', here=1, attrib=GEA, loc='hoover', shots=[('ge', GE + 'g6_hoover3d.jpg', 1.0, 1.22, 0.0, 0.0)], lines=[
    ('답은 동쪽 협곡, 후버 댐에 있어요.', None),
    ('1931년 3월, 정부가 콜로라도강을 막는 댐 공사 계약을 맺었거든요.', '천구백삼십일년 삼월, 정부가 콜로라도강을 막는 댐 공사 계약을 맺었거든요.')]),
  dict(chap='2  어떻게 도박의 도시가 됐을까', here=1, loc='hoover', attrib='사진 1932·1933년 · ' + NARA, shots=[('ge', CM + 'c10_blasting1932.jpg', 1.0, 1.12, 0.0, 0.0), ('ge', CM + 'c07_visitors1933.jpg', 1.0, 1.1, 0.0, 0.0)],
       caption=dict(line=0, t1='8일', t2='댐 계약 → 도박 합법화'), lines=[
    ('그리고 딱 8일 뒤, 네바다는 도박을 합법으로 만들었어요.', '그리고 딱 여드레 뒤, 네바다는 도박을 합법으로 만들었어요.'),
    ('일자리를 찾아 수천 명이 이 사막으로 몰려오던 때였죠.', None)]),
  dict(chap='2  어떻게 도박의 도시가 됐을까', here=1, loc='boulder', attrib=GEA, shots=[('ge', GE + 'g11_boulder3d.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
    ('그런데 정부는 노동자들이 살 마을, 볼더시티를 따로 지었어요.', None),
    ('술과 도박을 멀리하려던 이 마을은, 지금도 도박이 금지예요.', None)]),
  dict(chap='2  어떻게 도박의 도시가 됐을까', here=1, loc='boulder', attrib='사진 1933년 · ' + NARA, shots=[('ge', CM + 'c08_bouldercity1933.jpg', 1.0, 1.1, 0.0, 0.0)], lines=[
    ('그래서 도박은 가장 가까운 도시, 라스베이거스의 몫이 됐어요.', None),
    ('그런데 카지노들은 왜 시 안이 아니라, 시 밖에 줄지어 섰을까요?', None)]),
  dict(chap='3  카지노는 왜 시 밖에 섰을까', chapter='3 / 6  카지노는 왜 시 밖에 섰을까', here=2, loc='sahara', attrib='사진 Frasher Foto(1940년대 엽서) · Public domain (Wikimedia Commons)',
       shots=[('ge', CM + 'c03_elrancho.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=1, t1='1941', t2='엘 란초 베이거스'), lines=[
    ('1941년, 첫 리조트 카지노가 남쪽 91번 국도에 섰어요. 일부러 시 경계 바로 밖에요.', '천구백사십일년, 첫 리조트 카지노가 남쪽 구십일번 국도에 섰어요. 일부러 시 경계 바로 밖에요.'),
    ('시 세금과 규제를 피하려고요.', None)]),
  dict(chap='3  카지노는 왜 시 밖에 섰을까', attrib=OSM, note=SELF, shots=[STRIPMAP], lines=[
    ('카지노가 늘자 1950년, 시가 이 땅을 합치려 했어요.', '카지노가 늘자 천구백오십년, 시가 이 땅을 합치려 했어요.'),
    ("그러자 카지노들은 '파라다이스'라는 타운을 따로 만들어 막았죠.", None)]),
  dict(chap='3  카지노는 왜 시 밖에 섰을까', here=2, loc='sahara', attrib=GEA, shots=[('ge', GE + 'g10_sahara3d.jpg', 1.0, 1.2, 0.0, 0.0)], caption=dict(line=0, t1='6.8km', t2='스트립 · 시 경계 밖'), lines=[
    ('그래서 스트립 6.8km는 지금도 시가 아니라, 클라크 카운티가 다스려요.', '그래서 스트립 육 점 팔 킬로미터는 지금도 시가 아니라, 클라크 카운티가 다스려요.'),
    ('스트립은 시의 규칙을 피해, 시 밖으로 나간 거예요.', None)]),
  dict(chap='3  카지노는 왜 시 밖에 섰을까', here=2, loc='strip', shots=[('clip', '40137230', 3), ('clip', '16004056', 2)], lines=[
    ('하지만 시의 규칙은 피해도, 사막의 규칙은 피할 수 없었어요.', None),
    ('이 불빛과 사람들에게 필요한 물이죠.', None)]),
  # ── DISCOVERY: 물은 어디서? → 1.8%뿐 → 줄어드는 호수 → 그래서 한 번 더 쓴다 → 돌아오지 않는 물
  dict(chap='4  물은 어디서 올까', chapter='4 / 6  물은 어디서 올까', here=3, attrib=GEA, loc=(-114.74, 36.03), shots=[('ge', GE + 'g7_mead3d.jpg', 1.0, 1.2, 0.0, 0.0)], caption=dict(line=1, t1='90%', t2='라스베이거스 물 · 미드호'), lines=[
    ('그 물은 후버 댐이 만든 호수, 미드호에서 와요.', None),
    ('라스베이거스 물의 90%가 여기서 오죠.', '라스베이거스 물의 구십 퍼센트가 여기서 오죠.')]),
  dict(chap='4  물은 어디서 올까', here=3, loc=(-114.60, 36.10), attrib=PEX, shots=[('ge', PX + 'p_28034910.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=0, t1='1.8%', t2='네바다의 콜로라도강 몫'), lines=[
    ('그런데 1920년대에 정한 몫으로, 네바다는 강물의 1.8%만 받아요.', '그런데 천구백이십년대에 정한 몫으로, 네바다는 강물의 일 점 팔 퍼센트만 받아요.'),
    ('그때 이 사막엔 사람이 거의 살지 않았거든요.', None)]),
  dict(chap='4  물은 어디서 올까', here=3, loc=(-114.60, 36.10), attrib=NASA, shots=[('clip', 'nasamead', 0)], lines=[
    ('사람은 235만 명으로 늘었는데, 가뭄에 호수는 줄고 또 줄었어요.', '사람은 이백삼십오만 명으로 늘었는데, 가뭄에 호수는 줄고 또 줄었어요.')]),
  dict(chap='4  물은 어디서 올까', here=3, attrib=PEX, loc=(-114.74, 36.02), shots=[('ge', PX + 'p_15295836.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=1, t1='2015 · 2020', t2='세 번째 취수구 · 펌프장'), lines=[
    ('호숫가의 하얀 띠는 예전에 물이 차 있던 자리예요.', None),
    ('그래서 2015년엔 더 깊은 곳에 세 번째 취수구를, 2020년엔 바닥 물까지 퍼 올리는 펌프장을 지었어요.', '그래서 이천십오년엔 더 깊은 곳에 세 번째 취수구를, 이천이십년엔 바닥 물까지 퍼 올리는 펌프장을 지었어요.')]),
  dict(chap='5  모자란 물은 어떻게 할까', chapter='5 / 6  모자란 물은 어떻게 할까', here=4, attrib=GEA, loc='wash', shots=[('ge', GE + 'g8_wash3d.jpg', 1.0, 1.22, 0.0, 0.0)], lines=[
    ('그래도 모자란 물을, 이 도시는 한 번 더 써요.', None),
    ('집 안에서 쓴 물을 정화해, 이 물길 라스베이거스 워시로 호수에 돌려보내거든요.', None)]),
  dict(chap='5  모자란 물은 어떻게 할까', attrib=OSM, note=SELF, shots=[WATERMAP], lines=[
    ('돌려보낸 만큼은 다시 퍼 올릴 수 있어요.', None),
    ('그래서 같은 몫으로 70% 가까이 더 쓰는 셈이죠.', '그래서 같은 몫으로 칠십 퍼센트 가까이 더 쓰는 셈이죠.')]),
  dict(chap='5  모자란 물은 어떻게 할까', here=4, loc='wetlands', attrib='사진 Stan Shebs · CC BY-SA 3.0 (Wikimedia Commons)', shots=[('ge', CM + 'c11_wash.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('그런데 돌아오지 않는 물이 있어요. 집 밖에 뿌린 물이죠.', None),
    ('잔디와 정원에 준 물은 땅과 하늘로 날아가 버리거든요.', None)]),
  # ── TWIST: 카지노·분수의 도시가 잔디를 법으로 막는다 → 소송
  dict(chap='반전  잔디는 왜 불법이 될까', chapter='반전  잔디는 왜 불법이 될까', loc=(-115.25, 36.12), shots=[('clip', '13038239', 5)], caption=dict(line=1, t1='2027.1.1', t2='보기만 하는 잔디에 강물 금지'), lines=[
    ('그래서 네바다는 2021년 법을 만들었어요.', '그래서 네바다는 이천이십일년 법을 만들었어요.'),
    ('내년 1월 1일부터, 보기만 하는 잔디엔 콜로라도강 물을 쓸 수 없어요.', '내년 일월 일일부터, 보기만 하는 잔디엔 콜로라도강 물을 쓸 수 없어요.')]),
  dict(chap='반전  잔디는 왜 불법이 될까', loc=(-115.06, 36.03), shots=[('clip', '9813838', 2), ('clip', '36882816', 4)], lines=[
    ('공원 잔디는 괜찮지만, 길 가운데 화단이나 사무실 앞 잔디는 안 돼요.', None),
    ('분수와 카지노의 도시가, 잔디를 법으로 막는 거예요.', None)]),
  dict(chap='반전  잔디는 왜 불법이 될까', loc=(-114.80, 36.08), attrib=PEX, shots=[('ge', PX + 'p_8527365.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=1, t1='71%', t2='최악의 경우 깎일 몫'), lines=[
    ('그리고 올해 8월, 네바다는 연방 정부의 새 강물 계획에 소송을 냈어요.', '그리고 올해 팔월, 네바다는 연방 정부의 새 강물 계획에 소송을 냈어요.'),
    ('물이 가장 부족한 해엔 몫의 71%가 깎일 수 있어서예요.', '물이 가장 부족한 해엔 몫의 칠십일 퍼센트가 깎일 수 있어서예요.')]),
  # ── 물만이 아니다: 처음에 깔아 둔 '정부 땅'을 회수
  dict(chap='6  도시는 어디까지 커질까', chapter='6 / 6  도시는 어디까지 커질까', here=5, attrib=GEA, loc='edge', shots=[('ge', GE + 'g9_edge3d.jpg', 1.0, 1.22, 0.0, 0.0)], caption=dict(line=2, t1='약 85%', t2='골짜기 땅 중 연방 정부 땅'), lines=[
    ('물만이 아니에요. 처음에 본 정부 땅도, 이 도시의 끝을 정해요.', None),
    ('시가지 남서쪽 끝, 집이 칼로 자른 듯 끝나죠.', None),
    ('골짜기 땅의 약 85%를 연방 정부가 갖고 있거든요.', '골짜기 땅의 약 팔십오 퍼센트를 연방 정부가 갖고 있거든요.')]),
  dict(chap='6  도시는 어디까지 커질까', here=5, loc=(-115.06, 36.02), shots=[('clip', '9814054', 2), ('clip', '9650153', 3)], caption=dict(line=1, t1='약 110㎢', t2='팔 수 있게 남은 땅'), lines=[
    ('그래서 도시는 정부가 경매로 내놓는 땅만큼만 커질 수 있어요.', None),
    ('1998년 법이 그은 선 안에 남은 땅은 약 110㎢, 서울의 5분의 1이 안 돼요.', '천구백구십팔년 법이 그은 선 안에 남은 땅은 약 백십 제곱킬로미터, 서울의 오분의 일이 안 돼요.')]),
  dict(chap='6  도시는 어디까지 커질까', here=5, loc='lasvegas', attrib=NASA, shots=[('clip', 'nasaurban', 0)], lines=[
    ('그 선 안에서, 도시는 40년 동안 이렇게 사막을 채워 왔어요.', '그 선 안에서, 도시는 사십 년 동안 이렇게 사막을 채워 왔어요.')]),
  # ── INSIGHT: 다녀온 곳 다시 보기 → 제목 질문의 완전한 답 → 한국과 연결 → 질문 → 다음 편(규칙이 없던 동네)
  dict(chap='마무리', chapter='마무리  라스베이거스를 만든 규칙', attrib=OSM, note=SELF, shots=[('anim', 'recap', dict(bounds=(-115.36, 35.94, -114.68, 36.25), stops=STOPS, far=[],
      layers=[dict(g='valley', color='soft', width=1.2, alpha=0.5), dict(g='mead', color=(0x6E, 0x8F, 0xB0), width=1.0, alpha=0.9, fill=0.6)],
      offsets={1: (-1, -0.8), 2: (1, 0.9), 3: (-1, 0.9), 4: (1, -0.9), 5: (-1, -0.9), 6: (-1, 0.9)},
      side=dict(title=('라스베이거스를 만든 규칙', 0), big=('여섯 곳', 0), sub=('샘과 철도 → 정부 땅의 끝', 0))))], lines=[
    ('이제 처음 질문으로 돌아가 볼게요.', None),
    ('샘을 고른 철도, 댐 옆에서 연 도박, 시의 규칙을 피한 스트립.', None),
    ('강물 1.8%의 몫, 돌아오는 물, 그리고 정부 땅의 선.', '강물 일 점 팔 퍼센트의 몫, 돌아오는 물, 그리고 정부 땅의 선.')]),
  dict(chap='마무리', loc='strip', shots=[('clip', '7751313', 2), ('clip', '40964720', 3)], lines=[
    ('스트립이 시 밖에 있는 것도, 집이 사막에서 뚝 끊기는 것도, 모두 규칙이 정했어요.', None),
    ('라스베이거스는 사막이 아니라, 규칙이 만든 도시예요.', None)]),
  dict(chap='마무리', loc='lasvegas', attrib=PEX, shots=[('ge', PX + 'p_23961607.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('한국의 신도시도 마찬가지예요. 땅을 언제, 얼마나 푸느냐가 도시의 모양을 정하죠.', None),
    ('우리 동네의 모양을 정한 규칙은 무엇이었을까요?', None)]),
  dict(chap='마무리', end=True, attrib='Natural Earth', note=SELF, shots=[('anim', 'series', SERIES)], lines=[
    ('브동산 세계 도시 이야기는 호치민에서 시작해 카트만두를 지나, 일곱 번째 도시 라스베이거스까지 왔어요.', None),
    ('다음은 그 반대, 규칙이 하나도 없던 동네. 홍콩 구룡성채예요.', None)]),
]

# ───────── 쇼츠 3편 (1080×1920, 30~60초, 각각 혼자 봐도 이해되게). hl = 자막에서 황동색으로 칠할 말
S1 = [   # A: 스트립은 라스베이거스에 없다
  dict(tag='라스베이거스 스트립', loc='strip', shots=[('clip', '18065154', 1)], lines=[('라스베이거스 하면 떠오르는 이 거리, 스트립.', None, '스트립'), ('해마다 수천만 명이 걷는 이 길엔 숨은 비밀이 있어요.', None, '비밀')]),
  dict(tag='사하라 애비뉴', attrib='Google Earth', loc='sahara', shots=[('ge', GE + 'g10_sahara3d.jpg', 1.0, 1.35, 0.0, 0.0)], lines=[('그런데 스트립은 라스베이거스시 밖에 있어요.', None, '시 밖')]),
  dict(tag='1941년 · 91번 국도', attrib='엽서 Frasher Foto · Public domain', loc='sahara', shots=[('ge', CM + 'c03_elrancho.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('1941년, 첫 리조트 카지노가 일부러 시 경계 바로 밖에 섰거든요.', '천구백사십일년, 첫 리조트 카지노가 일부러 시 경계 바로 밖에 섰거든요.', '경계 바로 밖')]),
  dict(tag='시 세금과 규제', loc='strip', shots=[('clip', '32089177', 3)], lines=[('시 세금과 규제를 피하려고요.', None, '세금')]),
  dict(tag='1950년', loc='strip', shots=[('clip', '40137230', 4)], bubble=dict(line=0, t1='1950', t2='파라다이스 타운'), lines=[
      ('1950년 시가 이 땅을 합치려 하자,', '천구백오십년 시가 이 땅을 합치려 하자,', '1950년'),
      ('카지노들은 파라다이스라는 타운을 따로 만들어 막았어요.', None, '파라다이스')]),
  dict(tag='라스베이거스 스트립', loc='strip', shots=[('clip', '39734198', 2)], lines=[('그래서 스트립은 지금도 시가 아니라 카운티가 다스려요.', None, '카운티')]),
  dict(tag='라스베이거스', loc='lasvegas', end=True, shots=[('clip', '40964720', 2)], lines=[('사막 위 도시를 만든 규칙들, 본편에서 이어져요.', None, '본편')]),
]
S2 = [   # B: 강물 1.8%로 235만 명이 사는 법
  dict(tag='미드호', attrib='Google Earth', loc=(-114.74, 36.03), shots=[('ge', GE + 'g7_mead3d.jpg', 1.0, 1.35, 0.0, 0.0)], lines=[('사막 한가운데 235만 명이 사는 라스베이거스.', '사막 한가운데 이백삼십오만 명이 사는 라스베이거스.', '235만 명'), ('그 물의 90%는 이 호수에서 와요.', '그 물의 구십 퍼센트는 이 호수에서 와요.', '90%')]),
  dict(tag='콜로라도강', attrib=PEX, loc=(-114.60, 36.10), shots=[('ge', PX + 'p_28034910.jpg', 1.0, 1.3, 0.0, 0.0)], bubble=dict(line=0, t1='1.8%', t2='네바다의 강물 몫'), lines=[
      ('그런데 네바다 몫은 콜로라도강 물의 1.8%뿐이에요.', '그런데 네바다 몫은 콜로라도강 물의 일 점 팔 퍼센트뿐이에요.', '1.8%')]),
  dict(tag='1985 → 2025', attrib='NASA SVS · Landsat', loc=(-114.60, 36.10), shots=[('clip', 'nasamead', 0)], lines=[('가뭄에 호수는 계속 줄고 있죠.', None, '줄고')]),
  dict(tag='라스베이거스 워시', attrib='Google Earth', loc='wash', shots=[('ge', GE + 'g8_wash3d.jpg', 1.0, 1.35, 0.0, 0.0)], lines=[
      ('비밀은 이 물길. 집에서 쓴 물을 정화해 호수로 돌려보내요.', None, '돌려보내요')]),
  dict(tag='돌아오는 물', attrib='사진 Ken Lund · CC BY-SA 2.0', loc='wetlands', shots=[('ge', CM + 'c12_wetlands.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('돌려보낸 만큼 다시 퍼 올려서, 70% 가까이 더 쓰는 셈이죠.', '돌려보낸 만큼 다시 퍼 올려서, 칠십 퍼센트 가까이 더 쓰는 셈이죠.', '70%')]),
  dict(tag='2027년 1월 1일', loc=(-115.25, 36.12), shots=[('clip', '13038239', 6)], sticker=dict(line=0, delay=0.8, t1='잔디 금지', t2='보기만 하는 잔디'), lines=[
      ('그래도 모자라, 내년부터 보기만 하는 잔디엔 강물을 못 써요.', None, '잔디')]),
  dict(tag='라스베이거스', loc='strip', end=True, shots=[('clip', '25913826', 3)], lines=[('사막 도시가 물을 쓰는 법, 본편에서 이어져요.', None, '본편')]),
]
S3 = [   # C: 땅의 85%가 정부 땅이라면
  dict(tag='라스베이거스 골짜기', attrib='Google Earth', loc='lasvegas', shots=[('ge', GE + 'g2_valley.jpg', 1.0, 1.4, 0.0, 0.0)], lines=[
      ('라스베이거스 골짜기 땅의 85%는 연방 정부 땅이에요.', '라스베이거스 골짜기 땅의 팔십오 퍼센트는 연방 정부 땅이에요.', '정부 땅'), ('그럼 새 집은 어디에 지을까요?', None, '집')]),
  dict(tag='시가지 끝', attrib='Google Earth', loc='edge', shots=[('ge', GE + 'g9_edge3d.jpg', 1.0, 1.35, 0.0, 0.0)], lines=[('그래서 시가지는 이렇게 칼로 자른 듯 끝나요.', None, '칼로 자른 듯')]),
  dict(tag='1998년 법', loc=(-115.06, 36.02), shots=[('clip', '9650153', 3)], lines=[('도시는 정부가 경매로 내놓는 땅만큼만 커질 수 있죠.', None, '경매')]),
  dict(tag='남은 땅', loc=(-115.06, 36.02), shots=[('clip', '9814054', 3)], bubble=dict(line=0, t1='약 110㎢', t2='팔 수 있게 남은 땅'), lines=[
      ('팔 수 있게 남은 땅은 약 110㎢, 서울의 5분의 1도 안 돼요.', '팔 수 있게 남은 땅은 약 백십 제곱킬로미터, 서울의 오분의 일도 안 돼요.', '110㎢')]),
  dict(tag='1985 → 2025', attrib='NASA SVS · Landsat', loc='lasvegas', shots=[('clip', 'nasaurban', 0)], lines=[('그 선 안에서 도시는 40년 동안 이렇게 번졌어요.', '그 선 안에서 도시는 사십 년 동안 이렇게 번졌어요.', '40년')]),
  dict(tag='헨더슨', loc=(-115.06, 36.02), shots=[('clip', '10616126', 2)], lines=[('땅을 언제, 얼마나 푸느냐가 도시의 모양을 정하는 거죠.', None, '모양')]),
  dict(tag='라스베이거스', loc='strip', end=True, shots=[('clip', '7751313', 2)], lines=[('우리 동네 모양을 정한 규칙은? 본편에서 이어져요.', None, '규칙')]),
]

TAGS = ['라스베이거스', '미국', '세계 도시 이야기', '도시의 비밀', '라스베이거스 스트립', '파라다이스', '후버 댐', '미드호', '볼더시티', '콜로라도강',
        '라스베이거스 워시', '네바다', '연방 정부 땅', '도시 구조', '구글 어스', '도시이야기', '브동산']

# 설명란·글에 쓰는 숫자 출처
SOURCES = [
    ('LVCVA(라스베이거스 컨벤션·관광청, 2026.1.29) — 2025년 방문객 3,850만 명(전년 대비 −7.5%), 컨벤션 참가자 600만 명 / Fox News — 38,545,700명', 'https://press.lvcva.com/news-releases/las-vegas-welcomes-38-5-million-visitors-in-a-complex-year-marked-by-shifting-travel-dynamics/s/eb1a5d19-71e6-4df5-b0da-c20fc38fa2ac'),
    ('U.S. Census Bureau, 2020 인구조사 — 라스베이거스시 인구 641,903명, 육지 면적 141.83제곱마일(약 367㎢)', 'https://www.census.gov/quickfacts/lasvegascitynevada'),
    ('City of Las Vegas, Facts — 라스베이거스 골짜기 인구 2,352,230명(2024)', 'https://www.lasvegasnevada.gov/Business/Economic-Development/Demographics'),
    ('National Weather Service Las Vegas — 1991~2020 평년 연 강수량 4.18인치(약 106mm)', 'https://www.weather.gov/media/vef/Climate/Las%20Vegas%20Climate%20Book%20Temp/Precipitation%20Overview.pdf'),
    ('기상청 — 서울 연평균강수량 1,417.9mm(1991~2020 평년)', 'https://www.weather.go.kr/w/climate/statistics/regional-char.do?area=1'),
    ('Wikipedia, Mount Charleston — 찰스턴산 3,632m, 스프링산맥·클라크 카운티 최고봉', 'https://en.wikipedia.org/wiki/Mount_Charleston'),
    ('대한항공, 라스베이거스 프로모션(2026) — 인천→라스베이거스 KE005 매일 21:00 출발', 'https://www.koreanair.com/contents/promotion/list/2026/las2026'),
    ('FlightConnections — 인천→라스베이거스 직항 약 11시간 45분, 주 7회', 'https://www.flightconnections.com/flights-from-icn-to-las'),
    ('City of Las Vegas 연표 — 1902년 클라크 상원의원의 철도가 샘 때문에 라스베이거스를 중간 거점으로 선택, 1905년 5월 15일 철도 회사의 110에이커 땅 경매가 도시의 생일, 프리몬트·메인 거리 교차점 중심 40블록', 'https://files.lasvegasnevada.gov/other/CO-14073-LV-History.pdf'),
    ('Las Vegas Review-Journal — 1931년 3월 19일 도박 합법화, 연방 정부의 볼더(후버) 댐 공사 계약 8일 뒤', 'https://www.reviewjournal.com/?p=674985'),
    ('Wikipedia, Boulder City, Nevada — 1931년 개척국과 식스 컴퍼니가 댐 노동자 주택으로 건설, 시 헌장으로 지금도 도박 금지', 'https://en.wikipedia.org/wiki/Boulder_City,_Nevada'),
    ('Las Vegas Sun(2008) — 개척국은 노동자를 연방 통제 아래 두고 라스베이거스의 악덕을 피하려 함, 지금도 도박 금지', 'https://lasvegassun.com/news/2008/may/15/boulder-city-gateway-past/'),
    ('Las Vegas Review-Journal(2024) — 1941년 4월 3일 엘 란초 베이거스 개장, 시 세금과 규제를 피해 시 경계 밖에 지음', 'https://www.reviewjournal.com/business/casinos-gaming/the-strips-story-began-with-this-western-themed-casino-opening-2840274/'),
    ('Wikipedia, El Rancho Vegas — 스트립 첫 리조트, 91번 국도, 시 경계 바로 밖', 'https://en.wikipedia.org/wiki/El_Rancho_Vegas'),
    ('The Nevada Independent(팩트 체크) — 4.2마일(약 6.8km) 스트립은 시가 아닌 클라크 카운티, 1950년 12월 8일 카지노들이 시의 편입을 막으려 타운 파라다이스를 만들게 함', 'https://thenevadaindependent.com/article/fact-brief-is-the-las-vegas-strip-located-in-las-vegas'),
    ('미국 국립공원관리청(NPS), The Third Straw — 라스베이거스 물의 90%를 미드호에 의존, 세 번째 취수구 2015년 완공', 'https://www.nps.gov/lake/learn/the-third-straw.htm'),
    ('남부네바다수자원청(SNWA) — 3번 취수구 2015년 9월 송수 시작, 저수위 펌프장 2020년 완공(2022년 4월 가동)', 'https://snwa.com/infrastructure-improvements/intake3-pumping-station/index.html'),
    ('애리조나대 WRRC(2026.8.28) — 네바다 몫은 콜로라도강 배분의 1.8%, 최악의 경우 213,556에이커피트(71%) 감축 가능, 2026년 8월 24일 소송', 'https://wrrc.arizona.edu/news/nevada-sues-over-new-colorado-river-plans-devasting-cuts'),
    ('WorldAtlas — 네바다의 연 30만 에이커피트 몫은 1920년대, 거의 아무도 살지 않던 때 정해짐', 'https://www.worldatlas.com/rivers/why-nevada-is-suing-the-federal-government-over-the-colorado-river.html'),
    ('네바다 주지사실(2026.8.24) — 네바다·콜로라도강위원회·SNWA, 내무부 콜로라도강 운영 결정(ROD)에 소송', 'https://gov.nv.gov/press-releases/nevada-files-lawsuit-against-department-of-the-interior-over-colorado-river-operations-record-of-decision'),
    ('미국 개척국(USBR) WaterSMART 신청서(SNWA, FY22) — 라스베이거스 워시로 돌려보낸 물의 리턴 플로 크레딧이 네바다의 콜로라도강 공급을 70% 가까이 늘림, 집 밖에서 쓴 물은 되찾을 수 없음', 'https://usbr.gov/watersmart/weeg/docs/2022/Southern_Nevada_Water_Authority_FGII_FY22WEEG_508.pdf'),
    ('네바다 주의회 AB356(2021) — 2027년 1월 1일부터 단독주택이 아닌 땅의 기능 없는 잔디에 SNWA가 공급하는 콜로라도강 물 사용 금지', 'https://leg.state.nv.us/Session/81st2021/Bills/AB/AB356_EN.pdf'),
    ('Las Vegas Review-Journal — 연방 토지관리국(BLM)이 골짜기 땅의 약 85%를 관리, 1998년 남부네바다공유지관리법(SNPLMA)', 'https://www.reviewjournal.com/?p=3371151'),
    ('미국 토지관리국(BLM) SNPLMA FAQ(2025.12.16) — 2025회계연도 초 처분 경계 안에 2만 7천 에이커 넘게 남음', 'https://www.blm.gov/sites/default/files/docs/2025-12/SNPLMA%20-%20Land%20Sales%20Auction%20FAQ%2012.16.2025_508.pdf'),
    ('NASA Scientific Visualization Studio — Urban Growth in Las Vegas(1985~2025), Lake Mead Recedes(1985~2025), Landsat', 'https://svs.gsfc.nasa.gov/15017'),
    ('세계일보(한국정보통신기술산업협회 집계) — CES 2026 한국 기업 853곳 참가, 미국·중국에 이어 3위', 'https://www.segye.com/newsView/20260102508837'),
]
