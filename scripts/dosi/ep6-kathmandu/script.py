import os
# -*- coding: utf-8 -*-
"""도시이야기 6편 — 카트만두는 왜 호수 바닥에 세워졌을까. 가로 본편(LONG) + 쇼츠 2편.
2026.11.29 Paul 새 구성(바쿠부터): 나라 이름을 썸네일·첫 화면에 → 오프닝 훅 → 서울과 면적 비교(8초) → 인천→카트만두 항로(10초, 직항)
→ 지형(15초, 끝에 오른쪽 위 '지금 여기' 미니맵으로 줄어듦) → 주거축 변천 순서대로 일곱 곳 여행(장소마다 구글 어스·드론·사진)
→ 다녀온 곳 다시 보기 → '이 그릇이 가득 차면?' → 시리즈 여정(다음 편 라스베이거스). 표·숫자 개요 장면은 넣지 않는다. 길이는 항상 5분 안팎.
shot: ('clip', pexels_id, start) | ('ge', 이미지, 시작배율, 끝배율, 가로이동, 세로이동) | ('anim', name, {opts})
line: (자막, 읽을 문장 또는 None) — 숫자는 읽을 문장에서 한글로 푼다.
"""
GE = '/home/claude/media/gearth_ktm/'
PH = '/home/claude/media/photos_ktm/'
PX = PH + 'px/'
CM = PH + 'cm/'
FIT = PH + 'fit/'
GEA = 'Google Earth · 2026 이미지'
GEV = 'Google Earth · 2021·2024 이미지'
MM = (85.262, 27.652, 85.448, 27.738)            # '지금 여기' 미니맵 범위(카트만두 분지 시내)
STOPS = [('swayambhu', '연꽃 언덕'), ('durbar', '옛 왕궁 광장'), ('bhaktapur', '박타푸르'), ('singha', '라나 궁전'),
         ('thamel', '타멜'), ('boudha', '보우더나트'), ('dharahara', '다라하라')]
EP = dict(
    no=6, city='카트만두', country='네팔', slug='kathmandu', key='ktm',
    title='카트만두는 왜 호수 바닥에 세워졌을까', subtitle='산에 둘러싸인 분지 도시 이야기',
    yt_title='카트만두는 왜 호수 바닥에 세워졌을까 — 산에 둘러싸인 분지 도시 이야기 | 네팔 · 도시이야기 6',
    shorts={'S1': ('카트만두는 왜', '옛 호수 바닥 위에 있을까'), 'S2': ('카트만두의 탑은 왜', '두 번이나 무너졌을까')},
    shorts_title={'S1': '카트만두는 왜 옛 호수 바닥 위에 있을까 | 네팔 · 도시이야기', 'S2': '카트만두의 탑은 왜 두 번이나 무너졌을까 | 네팔 · 도시이야기'},
    px='/home/claude/media/pexels_ktm/', geo='/home/claude/brond/scripts/dosi/ep6-kathmandu/geo.json',
    work='/home/claude/work/ep6/', center=(85.324, 27.709),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_layers=['kmc'], minimap_rivers=['rivers'], minimap_outline=['kmc', 'rivers'],
    names={'LONG': 'kathmandu-dosi-6-youtube', 'S1': 'kathmandu-dosi-6-shorts-lake-bed', 'S2': 'kathmandu-dosi-6-shorts-dharahara'},
    credits_map='지도  © OpenStreetMap contributors · Natural Earth · Copernicus DEM', credits_ge='위성·3D 화면  Google Earth · 사진  Pexels · Wikimedia Commons', ge_attrib='Google Earth',
    site_url='https://www.brandongsan.com/posts/kathmandu-city-structure.html',
    photo_credits=['Pexels 사진(Pexels License) — 2015년 지진 뒤 박타푸르 흑백 사진: Sanej Prasad Suwal',
                   'Ameet Ranjit Photography, 「The historic Dharahara tower」(2015.4.25) · CC BY-SA 4.0 · https://commons.wikimedia.org/wiki/File:The_historic_Dharahara_tower.jpg',
                   'Swagat Raj Pyakurel, 「Dharahara 2011」 · CC BY-SA 3.0 · https://commons.wikimedia.org/wiki/File:Dharahara_2011.jpg',
                   'janak bhatta, 「Dharahara(Bhimsen Tower) and scene of Kathmandu」 · CC BY 3.0 · https://commons.wikimedia.org/wiki/File:Dharahara(Bhimsen_Tower)_and_scene_of_Kathmandu_-_panoramio.jpg',
                   'Ganesh Paudel, 「Dharahara new tower」(2025) · CC BY-SA 4.0 · https://commons.wikimedia.org/wiki/File:Dharahara_new_tower.jpg',
                   'Muhammad Saddam Hussain, 「Kathmandu City with Dharahara Tower」 · CC BY 4.0 · https://commons.wikimedia.org/wiki/File:Kathmandu_City_with_Dharahara_Tower.jpg',
                   'Dirgha Man Chitrakar, 「Singha Durbar in 1915」 · Public domain · https://commons.wikimedia.org/wiki/File:Singha_Durbar_in_1915.jpg',
                   '「Singha Durbar 1950s」 · Public domain · https://commons.wikimedia.org/wiki/File:Singha_Durbar_1950s.jpg',
                   'Gaurav Dhwaj Khadka, 「Singha Durbar」 · CC BY-SA 4.0 · https://commons.wikimedia.org/wiki/File:Singha_Durbar.jpg',
                   'Nirjal stha, 「Kathmandu durbar Square after Nepalquake 3」(2015.4.26) · CC BY-SA 4.0 · https://commons.wikimedia.org/wiki/File:Kathmandu_durbar_Square_after_Nepalquake_3.JPG',
                   '키란 만 치트라카르 수집, 「Kumari Chhen and Gaddhi Baithak after Nepal-Bihar earthquake」(1934) · Public domain · https://commons.wikimedia.org/wiki/File:Kumari_Chhen_(Kumari_Ghar)_and_Gaddhi_Baithak_after_Nepal-Bihar_earthquake_(वसन्तपुर_क्षेत्रमा_भूकम्पबाट_ढलेको_भग्नवाशेष_उठाउन).jpg',
                   '「Kathmandu and tundikhel ca 1920」 · Public domain · https://commons.wikimedia.org/wiki/File:Kathmandu_and_tundikhel_ca_1920.jpg',
                   'Holynow, 「Freak street」 · CC BY-SA 3.0 · https://commons.wikimedia.org/wiki/File:Freak_street.jpg',
                   'Gaurav Dhwaj Khadka, 「Ring Road of Kathmandu」 · CC BY-SA 4.0 · https://commons.wikimedia.org/wiki/File:Ring_Road_of_Kathmandu.jpg',
                   'Shrestha Aajib, 「In the memory of the beautiful creation Dharahara」 · CC BY-SA 4.0 · https://commons.wikimedia.org/wiki/File:It%27s_already_been_4_years_for_%27The_Black_Day%27_in_Nepal._In_the_memory_of_the_beautiful_creation_%27Dharahara%27._No_matter_what_We_will_rise_again.jpg'],
    yt_intro='네팔의 수도 카트만두는 해발 1,400m, 2,000m 넘는 산들이 빙 둘러싼 분지에 있어요. 이 분지는 수만 년 전 호수였고, 호수가 남긴 기름진 흙 위에 도시가 섰어요. 호수 위 연꽃 언덕이었다는 스와얌부나트에서 시작해 왕들의 광장, 벽돌의 도시 박타푸르, 라나 가문의 궁전, 여행자 거리 타멜, 링로드 밖으로 번진 새 동네, 그리고 두 번 무너지고 다시 선 다라하라 탑까지 — 구글 어스와 드론 실사로 카트만두가 커 온 순서대로 일곱 곳을 따라가 봤어요.',
    shorts_desc={'S1': '카트만두 분지는 수만 년 전 호수였어요. 전설에선 문수보살(만주슈리)이 칼로 남쪽 산을 갈라 물을 뺐다고 하고, 그 자리가 지금의 초바르 협곡이에요. 호수가 남긴 흙은 도시 아래 최대 500m 두께로 쌓여 있어요.\n출처: 위키백과(Kathmandu Valley·Paleo Kathmandu Lake·Chobhar), USGS(2016)',
                 'S2': '다라하라 탑은 1832년 처음 지었고, 1934년 규모 8.0 지진에 크게 부서졌다가 다시 섰어요. 2015년 4월 25일 규모 7.8 지진에 또 무너졌고(180명 사망), 2021년 4월 24일 다시 문을 열었어요.\n출처: 위키백과(Dharahara·1934 Nepal–India earthquake), USGS(2016)'},
    thumbs=dict(LONG=dict(clip='34099272', t=40, cx=0.5, lines=['옛 호수', '바닥에 선', '수도'], sub='해발 ', accent='1,400m'),
                S1=dict(kind='photo', clip='34509771', t=10, cx=0.5, cy=0.5, big='500m', small='도시 아래 쌓인 옛 호수 흙'),
                S2=dict(kind='photo', img=CM + 'c00.jpg', credit='사진 Ameet Ranjit Photography · CC BY-SA 4.0 · Wikimedia Commons', cx=0.45, cy=0.5, big='2번', small='무너지고 다시 선 탑')),
)
OSM = '© OpenStreetMap contributors · Natural Earth'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '사진 Pexels'
QUAKE = '사진 Sanej Prasad Suwal · Pexels (2015년 지진 뒤 박타푸르)'

TERRAIN = ('anim', 'map', dict(bounds=(85.14, 27.54, 85.57, 27.85), raster=('/home/claude/work/ep6/hillshade.png', (85.0, 27.40, 86.0, 28.0), 1.0),
    layers=[dict(g='floor', color='brass', width=1.6, alpha=0.85, fill=0.14, at=1, label=('옛 호수 바닥', 85.40, 27.645), lcolor='brass'),
            dict(g='rivers', color=(0x6E, 0x8F, 0xB0), width=3.0, alpha=1.0, at=2), dict(g='kmc', color='ink', width=1.4, alpha=0.7, at=0, d=0.4)],
    markers=[dict(p='kathmandu', label='카트만두', at=0, d=0.2, off=(1, -0.9), size=30, lcolor='brass', color='brass'),
             dict(p='p_shivapuri', label='시바푸리', at=0, d=0.6, color='soft', r=5, off=(1, 0), lcolor='soft'),
             dict(p='p_phulchoki', label='풀초키', at=0, d=0.8, color='soft', r=5, off=(1, 0), lcolor='soft'),
             dict(p='p_chandragiri', label='찬드라기리', at=0, d=0.7, color='soft', r=5, off=(-1, -1), anchor='mm', lcolor='soft'),
             dict(p='p_nagarkot', label='나가르코트', at=0, d=0.9, color='soft', r=5, off=(-0.4, -1.2), anchor='mm', lcolor='soft'),
             dict(p='chobhar', label='초바르 협곡', at=2, d=0.3, color='river', off=(-1, 0.6), anchor='rm', lcolor='ink')],
    texts=[dict(s='▲ 북쪽으로 히말라야', p=(85.30, 27.838), at=0, size=24, color='soft', alpha=0.9)],
    side=dict(title=('산에 둘러싸인 분지', 0), big=('1,400m', 0), sub=('카트만두의 평균 해발 고도', 0), sub2=('둘레엔 2,000m 넘는 산들', 0)),
    shrink=dict(bounds=MM, rect=(1480, 22, 400, 262))))

# 시리즈 여정(마무리 장면): 지금까지 나온 편과 다음 편
_SER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series', '')   # 편마다 썸네일 ep<N>.jpg(가로 640px)
SERIES = dict(bounds=(-128, -40, 140, 58), title='브동산 도시이야기', sub='지금까지 여섯 도시 · 다음은 일곱 번째',
    eps=[dict(no=1, name='호치민', lon=106.70, lat=10.78, thumb=_SER + 'ep1.jpg', off=(0.6, 1)),
         dict(no=2, name='충칭', lon=106.55, lat=29.56, thumb=_SER + 'ep2.jpg', off=(0.4, -1)),
         dict(no=3, name='멕시코시티', lon=-99.13, lat=19.43, wrap=True, thumb=_SER + 'ep3.jpg', off=(0.5, 1)),
         dict(no=4, name='브라질리아', lon=-47.88, lat=-15.79, thumb=_SER + 'ep4.jpg', off=(1, 0.3)),
         dict(no=5, name='바쿠', lon=49.87, lat=40.38, thumb=_SER + 'ep5.jpg', off=(-0.6, -1)),
         dict(no=6, name='카트만두', lon=85.32, lat=27.71, thumb=_SER + 'ep6.jpg', off=(-0.7, 1))],
    next=dict(no=7, name='라스베이거스', country='미국', lon=-115.14, lat=36.17, wrap=True, off=(1, -0.15)))

LONG = [
  # ── 오프닝 훅: 우주(히말라야) → 분지 3D → 카트만두
  dict(chap='오프닝', loc='kathmandu', title=True, attrib=GEV, shots=[('ge', GE + 'g1_himalaya.jpg', 1.0, 1.35, 0.0, 0.1), ('ge', GE + 'g3_valley3d.jpg', 1.0, 1.25, 0.0, 0.0), ('ge', GE + 'g2_valley.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('히말라야 산맥 남쪽, 네팔의 수도 카트만두예요.', None),
    ('산이 빙 둘러싼 그릇 같은 분지에 300만 명이 모여 살아요.', '산이 빙 둘러싼 그릇 같은 분지에 삼백만 명이 모여 살아요.'),
    ('이 분지는 아주 오래전 호수였어요. 사람들은 왜 하필 여기 모였을까요?', None)]),
  # ── 서울과 면적 비교(8초)
  dict(chap='오프닝', chapter='01  카트만두는 얼마나 클까', attrib=OSM, note=SELF, shots=[('anim', 'overlay', dict(
      city='valley3', compare='kmc', compare_at=(85.318, 27.708), compare_label='카트만두시', compare_label_at=(85.318, 27.755),
      city_label='분지의 세 군', city_label_at=(85.36, 27.44), seoul_at=(85.42, 27.56),
      side=dict(title=('카트만두 분지 3개 군', 0), big=('934㎢', 0), sub=('서울의 약 1.5배', 0), sub2=('그중 카트만두시는 49㎢', 1))))], lines=[
    ('분지의 세 군을 합치면 934㎢, 서울의 1.5배예요.', '분지의 세 군을 합치면 구백삼십사 제곱킬로미터, 서울의 한 배 반이에요.'),
    ('그중 카트만두시는 49㎢, 서울의 12분의 1이에요.', '그중 카트만두시는 마흔아홉 제곱킬로미터, 서울의 십이분의 일이에요.')]),
  # ── 인천에서 카트만두까지(10초)
  dict(chap='오프닝', chapter='02  인천에서 카트만두까지', attrib=OSM, shots=[('anim', 'flight', dict(
      bounds=(76.0, 16.0, 132.0, 44.0), via=[], dest='ktm', dest_label='카트만두',
      side=dict(title=('인천 → 카트만두', 0), big=('7시간 45분', 0), sub=('직항 · 주 2회(2026년 11월)', 0), sub2=('시차 3시간 15분', 0))))], lines=[
    ('인천에서 카트만두까지 직항으로 7시간 45분, 시차는 3시간 15분이에요.', '인천에서 카트만두까지 직항으로 일곱 시간 사십오 분, 시차는 세 시간 십오 분이에요.'),
    ('한국에 사는 네팔 사람은 8만 1천 명, 생각보다 가까운 나라죠.', '한국에 사는 네팔 사람은 팔만 천 명, 생각보다 가까운 나라죠.')]),
  # ── 지형(15초) → 미니맵으로 줄어듦
  dict(chap='산에 둘러싸인 분지', chapter='03  산에 둘러싸인 분지', attrib='Copernicus DEM · ' + OSM, note=SELF, shots=[TERRAIN], lines=[
    ('카트만두는 해발 1,400m, 2,000m 넘는 산들이 빙 둘러싼 분지예요.', '카트만두는 해발 천사백 미터, 이천 미터 넘는 산들이 빙 둘러싼 분지예요.'),
    ('수만 년 전 이 분지는 호수였어요. 그 호수 바닥이 지금의 도시예요.', None),
    ('전설에선 문수보살이 칼로 남쪽 산을 갈라 물을 뺐대요.', None)]),
  dict(chap='산에 둘러싸인 분지', attrib=GEA, loc='chobhar', shots=[('ge', GE + 'g12_chobhar3d.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
    ('그 자리가 초바르 협곡이에요. 분지의 강물이 이 좁은 틈으로 빠져나가요.', None),
    ('호수가 남긴 땅은 평평하고 흙은 기름졌죠.', None)]),
  dict(chap='산에 둘러싸인 분지', attrib=GEV, loc='kathmandu', shots=[('ge', GE + 'g2_valley.jpg', 1.15, 1.45, 0.0, 0.0)], lines=[
    ('사람이 모였고, 인도와 티베트를 잇는 교역로도 이 분지를 지났어요.', None),
    ('지금부터 카트만두가 커 온 순서대로 일곱 곳을 가 볼게요.', None)]),
  # ── 1 스와얌부나트
  dict(chap='1  호수 위 연꽃 언덕', chapter='1 / 7  호수 위 연꽃 언덕', here=0, attrib=GEA, loc='swayambhu', shots=[('ge', GE + 'g4_swayambhu3d.jpg', 1.0, 1.25, 0.0, -0.05)], lines=[
    ('첫 번째는 서쪽 언덕 위 스와얌부나트예요.', None),
    ('전설에선 호수에 핀 연꽃 자리가 바로 이 언덕이래요.', None)]),
  dict(chap='1  호수 위 연꽃 언덕', here=0, loc='swayambhu', shots=[('clip', '39199841', 0), ('clip', '37270664', 3)], lines=[
    ('아주 오래된 불교 성지로, 1979년 카트만두 분지 유산의 하나로 세계유산이 됐어요.', '아주 오래된 불교 성지로, 천구백칠십구년 카트만두 분지 유산의 하나로 세계유산이 됐어요.')]),
  dict(chap='1  호수 위 연꽃 언덕', here=0, loc='swayambhu', shots=[('clip', '38754555', 0)], lines=[
    ('원숭이가 많아서 몽키 템플이라고도 불러요.', None)]),
  dict(chap='1  호수 위 연꽃 언덕', here=0, loc=(85.30, 27.712), shots=[('clip', '39199911', 2)], lines=[
    ('언덕에 오르면 산에 둘러싸인 분지가 한눈에 들어와요.', None)]),
  # ── 2 옛 왕궁 광장
  dict(chap='2  왕들의 광장', chapter='2 / 7  왕들의 광장', here=1, attrib=GEA, loc='durbar', shots=[('ge', GE + 'g5_durbar3d.jpg', 1.0, 1.22, 0.0, 0.05)], lines=[
    ('두 번째는 옛 왕궁 앞 더르바르 광장이에요.', None),
    ('카트만두라는 이름도 여기 있던 나무 정자, 카스타만다프에서 왔어요.', None)]),
  dict(chap='2  왕들의 광장', here=1, loc='durbar', shots=[('clip', '39203965', 2), ('clip', '39203974', 2)], lines=[
    ('15세기 무렵 분지엔 박타푸르에 이어 카트만두와 파탄에도 왕도가 섰어요.', '십오세기 무렵 분지엔 박타푸르에 이어 카트만두와 파탄에도 왕도가 섰어요.'),
    ('1768년 고르카 왕국이 분지를 차지하면서 카트만두는 네팔의 수도가 됐죠.', '천칠백육십팔년 고르카 왕국이 분지를 차지하면서 카트만두는 네팔의 수도가 됐죠.')]),
  dict(chap='2  왕들의 광장', here=1, loc=(85.3105, 27.7068), shots=[('clip', '34093834', 4), ('clip', '40798599', 10)], lines=[
    ('광장 옆 아산 시장은 티베트로 가던 옛 교역로 위에 있어요.', None),
    ('지금도 하루 종일 사람으로 붐비죠.', None)]),
  dict(chap='2  왕들의 광장', here=1, loc='durbar', attrib=PEX, shots=[('ge', PX + 'p_11531694.jpg', 1.0, 1.12, 0.0, 0.0), ('ge', PX + 'p_5954902.jpg', 1.0, 1.1, 0.0, 0.0)], lines=[
    ('골목마다 벽돌집이 안마당을 둘러싸고 다닥다닥 붙어 있어요.', None),
    ('이 분지에 오래 살아온 네와르 사람들의 집이에요.', None)]),
  # ── 3 박타푸르
  dict(chap='3  벽돌의 도시 박타푸르', chapter='3 / 7  벽돌의 도시 박타푸르', here=2, attrib=GEA, loc='bhaktapur', shots=[('ge', GE + 'g6_bhaktapur3d.jpg', 1.0, 1.22, 0.0, 0.0)], lines=[
    ('세 번째는 동쪽의 박타푸르예요.', None),
    ('15세기까지 분지의 수도였던 곳이죠.', '십오세기까지 분지의 수도였던 곳이죠.')]),
  dict(chap='3  벽돌의 도시 박타푸르', here=2, loc='bhaktapur', shots=[('clip', '34077233', 2), ('clip', '38754642', 4)], lines=[
    ('네와르 사람들의 큰 마을로, 장인과 전통 음식, 축제로 이름났어요.', None)]),
  dict(chap='3  벽돌의 도시 박타푸르', here=2, loc=(85.4294, 27.6713), shots=[('clip', '36307419', 8)], caption=dict(line=0, t1='1702', t2='냐타폴라 사원 · 5층 지붕'), lines=[
    ('1702년 지은 5층 지붕 사원 냐타폴라는', '천칠백이년 지은 오층 지붕 사원 냐타폴라는'),
    ('1934년과 2015년 큰 지진을 모두 견뎠어요.', '천구백삼십사년과 이천십오년 큰 지진을 모두 견뎠어요.')]),
  dict(chap='3  벽돌의 도시 박타푸르', here=2, loc='bhaktapur', attrib=PEX, shots=[('ge', PX + 'p_11472687.jpg', 1.0, 1.12, 0.0, 0.0), ('clip', '33672778', 2)], lines=[
    ('광장에 곡식을 널어 말리고, 실을 잣는 풍경도 그대로예요.', None)]),
  # ── 4 라나 가문의 궁전
  dict(chap='4  라나 가문의 궁전', chapter='4 / 7  라나 가문의 궁전', here=3, loc='singha', attrib='사진 Dirgha Man Chitrakar(1915) · Public domain (Wikimedia Commons)', shots=[('ge', FIT + 'c07.jpg', 1.0, 1.1, 0.0, 0.0)],
       caption=dict(line=1, t1='1,700개', t2='싱하 더르바르의 방 · 1908년'), lines=[
    ('1846년부터 1951년까지 네팔은 총리 가문 라나가 다스렸어요.', '천팔백사십육년부터 천구백오십일년까지 네팔은 총리 가문 라나가 다스렸어요.'),
    ('그들은 옛 도시 밖에 유럽풍 궁전을 지었어요. 1908년의 싱하 더르바르엔 방이 1,700개였죠.', '그들은 옛 도시 밖에 유럽풍 궁전을 지었어요. 천구백팔년의 싱하 더르바르엔 방이 천칠백 개였죠.')]),
  dict(chap='4  라나 가문의 궁전', here=3, loc='singha', attrib=GEA, shots=[('ge', GE + 'g7_singha3d.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
    ('이 궁전은 뒤에 정부 청사가 됐어요.', None)]),
  dict(chap='4  라나 가문의 궁전', here=3, loc='durbar', attrib='사진 1920년 무렵 · 1934년(키란 만 치트라카르 수집) · Public domain (Wikimedia Commons)', shots=[('ge', FIT + 'c13.jpg', 1.0, 1.1, 0.0, 0.0), ('ge', FIT + 'c11.jpg', 1.0, 1.08, 0.0, 0.0)],
       caption=dict(line=0, t1='규모 8.0', t2='1934년 네팔·비하르 지진'), lines=[
    ('1934년엔 규모 8.0 지진이 분지를 덮쳤어요.', '천구백삼십사년엔 규모 팔 점 영 지진이 분지를 덮쳤어요.'),
    ('세 도시의 건물이 거의 다 무너졌고, 그 폐허 위로 넓은 새 길 뉴 로드가 났어요.', None)]),
  # ── 5 타멜
  dict(chap='5  문이 열린 도시', chapter='5 / 7  문이 열린 도시, 타멜', here=4, attrib=GEA, loc='thamel', shots=[('ge', GE + 'g8_thamel3d.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
    ('1951년 라나 시대가 끝나자 닫혀 있던 네팔의 문이 열렸어요.', '천구백오십일년 라나 시대가 끝나자 닫혀 있던 네팔의 문이 열렸어요.'),
    ('도시는 빠르게 커졌고, 여행자들이 몰려왔죠.', None)]),
  dict(chap='5  문이 열린 도시', here=4, loc=(85.3075, 27.7025), attrib='사진 Holynow · CC BY-SA 3.0 (Wikimedia Commons)', shots=[('ge', FIT + 'c14.jpg', 1.0, 1.1, 0.0, 0.0)], lines=[
    ('1960~70년대 히피들이 모인 골목은 지금도 프릭 스트리트로 불려요.', '천구백육십에서 칠십년대 히피들이 모인 골목은 지금도 프릭 스트리트로 불려요.')]),
  dict(chap='5  문이 열린 도시', here=4, loc='thamel', shots=[('clip', '39363937', 2), ('clip', '41051637', 1)], caption=dict(line=0, t1='40년+', t2='타멜 · 카트만두 관광의 중심'), lines=[
    ('지금 여행자들은 북쪽 타멜에 모여요. 40년 넘게 카트만두 관광의 중심이었죠.', '지금 여행자들은 북쪽 타멜에 모여요. 사십 년 넘게 카트만두 관광의 중심이었죠.')]),
  # ── 6 보우더나트·링로드 밖
  dict(chap='6  링로드 밖으로', chapter='6 / 7  링로드 밖으로 번진 도시', here=5, attrib=GEA, loc='boudha', shots=[('ge', GE + 'g9_boudha3d.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
    ('여섯 번째는 동쪽의 보우더나트예요.', None),
    ('1959년 티베트에서 넘어온 난민들이 이 큰 탑 둘레에 자리 잡았어요.', '천구백오십구년 티베트에서 넘어온 난민들이 이 큰 탑 둘레에 자리 잡았어요.')]),
  dict(chap='6  링로드 밖으로', here=5, loc='boudha', shots=[('clip', '36508931', 0), ('clip', '17485931', 30), ('clip', '31776194', 4)], lines=[
    ('지금 탑 주변엔 티베트 불교 사원이 50곳 넘게 모여 있어요.', '지금 탑 주변엔 티베트 불교 사원이 쉰 곳 넘게 모여 있어요.')]),
  dict(chap='6  링로드 밖으로', here=5, loc='kathmandu', attrib=GEA, shots=[('ge', GE + 'g10_city.jpg', 1.0, 1.25, 0.0, 0.0)], caption=dict(line=0, t1='27km', t2='링로드 · 1977년~'), lines=[
    ('1977년엔 도시를 한 바퀴 도는 27km 링로드가 생겼어요.', '천구백칠십칠년엔 도시를 한 바퀴 도는 이십칠 킬로미터 링로드가 생겼어요.'),
    ('그런데 도시는 이 길 밖으로 계속 번져 나갔죠.', None)]),
  dict(chap='6  링로드 밖으로', here=5, loc=(85.35, 27.66), shots=[('clip', '34099272', 20), ('clip', '34509771', 3)], caption=dict(line=0, t1='42만 → 204만', t2='카트만두군 인구 · 1981 → 2021'), lines=[
    ('카트만두군 인구는 1981년 42만 명에서 2021년 204만 명으로 다섯 배 가까이 늘었어요.', '카트만두군 인구는 천구백팔십일년 사십이만 명에서 이천이십일년 이백사만 명으로 다섯 배 가까이 늘었어요.')]),
  dict(chap='6  링로드 밖으로', here=5, loc=(85.34, 27.64), attrib=PEX, shots=[('ge', PX + 'p_11662801.jpg', 1.0, 1.12, 0.0, 0.0), ('ge', PX + 'p_33981155.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('논밭이던 자리에 콘크리트 집들이 빼곡히 들어섰어요.', None)]),
  dict(chap='6  링로드 밖으로', here=5, loc=(85.34, 27.62), attrib=GEA, shots=[('ge', GE + 'g11_edge3d.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
    ('분지 바닥이 차자, 집들은 이제 산자락을 타고 올라가요.', None)]),
  # ── 7 다라하라
  dict(chap='7  무너지고 다시 선 탑', chapter='7 / 7  무너지고 다시 선 탑', here=6, loc='dharahara', attrib='사진 janak bhatta · CC BY 3.0 (Wikimedia Commons)', shots=[('ge', CM + 'c03.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('마지막은 도심 한가운데 다라하라 탑이에요.', None),
    ('1832년 지은 이 탑은 1934년 지진에 크게 부서졌다가 다시 섰어요.', '천팔백삼십이년 지은 이 탑은 천구백삼십사년 지진에 크게 부서졌다가 다시 섰어요.')]),
  dict(chap='7  무너지고 다시 선 탑', here=6, loc='dharahara', attrib='사진 Ameet Ranjit Photography(2015.4.25) · CC BY-SA 4.0 (Wikimedia Commons)', shots=[('ge', CM + 'c00.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='7.8', t2='2015년 4월 25일 고르카 지진'), lines=[
    ('그리고 2015년 4월 25일, 규모 7.8 지진이 또 왔어요.', '그리고 이천십오년 사월 이십오일, 규모 칠 점 팔 지진이 또 왔어요.'),
    ('탑은 무너졌고, 그 안에서 180명이 숨졌어요.', '탑은 무너졌고, 그 안에서 백팔십 명이 숨졌어요.')]),
  dict(chap='7  무너지고 다시 선 탑', here=6, loc='bhaktapur', attrib=QUAKE, shots=[('ge', PX + 'p_7806165.jpg', 1.0, 1.1, 0.0, 0.0), ('ge', PX + 'p_7806159.jpg', 1.0, 1.1, 0.0, 0.0), ('ge', PX + 'p_7806189.jpg', 1.0, 1.1, 0.0, 0.0)],
       caption=dict(line=0, t1='약 9,000명', t2='2015년 지진 · 네팔 전체 사망자'), lines=[
    ('네팔 전체에서 9천 명 가까이 숨지고, 50만 채 넘는 집이 무너졌어요.', '네팔 전체에서 구천 명 가까이 숨지고, 오십만 채 넘는 집이 무너졌어요.'),
    ('도시 아래엔 옛 호수 흙이 500m 두께까지 쌓여 있어요.', '도시 아래엔 옛 호수 흙이 오백 미터 두께까지 쌓여 있어요.'),
    ('지진학자들은 이 흙이 흔들림을 어떻게 바꾸는지 지금도 지켜봐요.', None)]),
  dict(chap='7  무너지고 다시 선 탑', here=6, loc='dharahara', attrib='사진 Pexels · Ganesh Paudel · CC BY-SA 4.0 (Wikimedia Commons)', shots=[('clip', '36753546', 1), ('ge', FIT + 'c04.jpg', 1.0, 1.1, 0.0, 0.0)], caption=dict(line=0, t1='2021', t2='다시 문을 연 다라하라'), lines=[
    ('탑은 2021년 4월 24일, 지진 6년 만에 다시 문을 열었어요.', '탑은 이천이십일년 사월 이십사일, 지진 육 년 만에 다시 문을 열었어요.')]),
  dict(chap='7  무너지고 다시 선 탑', here=6, loc='dharahara', attrib=GEA, shots=[('ge', GE + 'g13_dharahara3d.jpg', 1.0, 1.22, 0.0, 0.0)], lines=[
    ('무너질 때마다, 이 도시는 같은 자리에 다시 탑을 세웠어요.', None)]),
  # ── 마무리: 다녀온 일곱 곳을 지도에 한 번 더 이어 보여 준다(2026.11.29 Paul)
  dict(chap='마무리', attrib=OSM, note=SELF, shots=[('anim', 'recap', dict(bounds=(85.262, 27.645, 85.448, 27.74), stops=STOPS, far=[],
      offsets={1: (-1, -0.6), 2: (-1, -0.2), 3: (-1, 0.6), 4: (1, 0.9), 5: (1, -0.8), 6: (-1, -0.9), 7: (-1, 0.9)},
      side=dict(title=('카트만두가 커 온 길', 0), big=('일곱 곳', 0), sub=('연꽃 언덕 → 다시 선 탑', 0))))], lines=[
    ('호수 바닥에서 시작해, 산자락까지 차오른 분지의 도시.', None)]),
  dict(chap='마무리', loc='kathmandu', shots=[('clip', '34479482', 4), ('clip', '38004811', 3)], lines=[
    ('산에 갇힌 이 그릇이 가득 차면, 카트만두는 어디로 커 갈까요?', None)]),
  dict(chap='마무리', end=True, attrib='Natural Earth', note=SELF, shots=[('anim', 'series', SERIES)], lines=[
    ('브동산 도시이야기는 호치민에서 시작해 충칭, 멕시코시티, 브라질리아, 바쿠를 지나 카트만두까지 왔어요.', None),
    ('다음 도시는 사막 한가운데 불빛의 도시, 미국 라스베이거스예요.', None)]),
]

# ───────── 쇼츠 (1080×1920). hl = 자막에서 황동색으로 칠할 말
S1 = [
  dict(tag='네팔 카트만두', attrib='Google Earth', loc='kathmandu', shots=[('ge', GE + 'g3_valley3d.jpg', 1.0, 1.35, 0.0, 0.0)], lines=[('네팔의 수도 카트만두는 산에 둘러싸인 분지예요.', None, '분지')]),
  dict(tag='카트만두 분지', attrib='Google Earth · 2024 이미지', loc='kathmandu', shots=[('ge', GE + 'g2_valley.jpg', 1.0, 1.4, 0.0, 0.0)], lines=[('그런데 이 분지, 수만 년 전엔 호수였어요.', None, '호수')]),
  dict(tag='스와얌부나트', loc='swayambhu', shots=[('clip', '29388188', 3)], lines=[('전설에선 호수에 핀 연꽃 자리가 이 언덕이래요.', None, '연꽃')]),
  dict(tag='초바르 협곡', attrib=GEA, loc='chobhar', shots=[('ge', GE + 'g12_chobhar3d.jpg', 1.0, 1.35, 0.0, 0.0)], lines=[('문수보살이 칼로 산을 갈라 물을 뺐다는 곳이 바로 여기예요.', None, '물을 뺐다')]),
  dict(tag='카트만두 시내', loc='kathmandu', shots=[('clip', '35836209', 4)], bubble=dict(line=0, t1='500m', t2='도시 아래 옛 호수 흙'), lines=[
      ('지금도 도시 아래엔 호수 흙이 500m까지 쌓여 있어요.', '지금도 도시 아래엔 호수 흙이 오백 미터까지 쌓여 있어요.', '500m')]),
  dict(tag='카트만두', loc='kathmandu', end=True, shots=[('clip', '34479482', 6)], lines=[('호수 바닥에 세운 도시 이야기, 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='다라하라 탑', loc='dharahara', shots=[('clip', '35748226', 2)], lines=[('카트만두 한가운데 선 이 탑, 두 번이나 무너졌어요.', None, '두 번')]),
  dict(tag='다라하라 · 1832년', attrib='사진 Swagat Raj Pyakurel · CC BY-SA 3.0 (Wikimedia Commons)', loc='dharahara', shots=[('ge', CM + 'c01.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
      ('1832년에 처음 지었는데,', '천팔백삼십이년에 처음 지었는데,', '1832년')]),
  dict(tag='1934년 지진', attrib='사진 1934년(키란 만 치트라카르 수집) · Public domain (Wikimedia Commons)', loc='durbar', shots=[('ge', CM + 'c11.jpg', 1.0, 1.15, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='규모 8.0', t2='1934년 지진'), lines=[
      ('1934년 규모 8.0 지진에 크게 부서졌어요.', '천구백삼십사년 규모 팔 점 영 지진에 크게 부서졌어요.', '8.0')]),
  dict(tag='2015년 4월 25일', attrib='사진 Ameet Ranjit Photography · CC BY-SA 4.0 (Wikimedia Commons)', loc='dharahara', shots=[('ge', CM + 'c00.jpg', 1.0, 1.3, 0.0, 0.0)], bubble=dict(line=0, t1='7.8', t2='2015년 고르카 지진'), lines=[
      ('다시 세웠지만 2015년 규모 7.8 지진에 또 무너졌죠.', '다시 세웠지만 이천십오년 규모 칠 점 팔 지진에 또 무너졌죠.', '또 무너졌죠')]),
  dict(tag='새 다라하라', loc='dharahara', shots=[('clip', '35748228', 3)], lines=[('그리고 2021년, 탑은 다시 섰어요.', '그리고 이천이십일년, 탑은 다시 섰어요.', '다시 섰어요')]),
  dict(tag='카트만두', loc='kathmandu', end=True, shots=[('clip', '36753546', 2)], lines=[('무너지고 다시 서는 도시 이야기, 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['카트만두', '네팔', '도시이야기', '카트만두 분지', '히말라야', '스와얌부나트', '더르바르 광장', '박타푸르', '싱하 더르바르', '타멜', '보우더나트',
        '다라하라', '네팔 지진', '고르카 지진', '구글 어스', '도시 구조', '브동산']

# 설명란·글에 쓰는 숫자 출처
SOURCES = [
    ('Wikipedia, Kathmandu — 카트만두 메트로폴리탄시 면적 49.45㎢, 평균 해발 1,400m, 옛 호수 분지의 기름진 흙과 평평한 땅, 인도–티베트 교역로, 아산 시장(티베트 가는 옛 교역로), 이름의 유래 카스타만다프, 1768년 고르카 왕국의 분지 점령 뒤 수도', 'https://en.wikipedia.org/wiki/Kathmandu'),
    ('Wikipedia, Kathmandu Valley — 3개 군 933.73㎢·인구 2,996,341명(2021), 1979년 유네스코 세계유산, 박타푸르가 15세기까지 수도였고 이후 카트만두·랄릿푸르에도 왕도', 'https://en.wikipedia.org/wiki/Kathmandu_Valley'),
    ('Wikipedia, Paleo Kathmandu Lake — 분지는 옛 호수, 수만 년 전(약 5만~3만 8천 년 전) 물이 빠짐, 문수보살 전설', 'https://en.wikipedia.org/wiki/Paleo_Kathmandu_Lake'),
    ('Wikipedia, Chobhar — 문수보살이 초바르 협곡을 갈라 호수 물을 뺐다는 전설', 'https://en.wikipedia.org/wiki/Chobhar'),
    ('Copernicus DEM 30m(N27E085) — 둘레 산 최고점: 시바푸리 약 2,730m, 풀초키 약 2,760m, 찬드라기리 약 2,550m, 나가르코트 약 2,160m(모두 2,000m 넘음), 분지 바닥 윤곽', 'https://copernicus-dem-30m.s3.amazonaws.com/readme.html'),
    ('citypopulation.de, Kathmandu District — 인구 1981년 422,237명, 2021년 2,041,587명', 'https://www.citypopulation.de/en/nepal/mun/admin/27__kathmandu'),
    ('Wikipedia, Swayambhunath — 호수 위 연꽃 전설, 몽키 템플, 1979년 세계유산(카트만두 분지)', 'https://en.wikipedia.org/wiki/Swayambhunath'),
    ('Wikipedia, Nyatapola Temple — 1702년 건립, 5층 지붕, 1934년·2015년 지진을 견딤', 'https://en.wikipedia.org/wiki/Nyatapola_Temple'),
    ('Wikipedia, Bhaktapur — 네와르 전통·음식·장인, 1950년대 라나 시대가 끝나고 문이 열리며 도시화', 'https://en.wikipedia.org/wiki/Bhaktapur'),
    ('Wikipedia, Rana dynasty — 1846년 9월 15일~1951년 2월 18일', 'https://en.wikipedia.org/wiki/Rana_dynasty'),
    ('Wikipedia, Singha Durbar — 1908년 찬드라 숨셰르 라나 건립, 1973년 화재 전 안마당 8개·방 1,700개, 정부 청사', 'https://en.wikipedia.org/wiki/Singha_Durbar'),
    ('Wikipedia, 1934 Nepal–India earthquake — 규모 8.0, 카트만두·박타푸르·파탄 거의 모든 건물 붕괴', 'https://en.wikipedia.org/wiki/1934_Nepal%E2%80%93India_earthquake'),
    ('Wikipedia, New Road of Kathmandu — 1934년 지진 뒤 주다 숨셰르 총리 때 건설(주다 사닥)', 'https://en.wikipedia.org/wiki/New_Road_of_Kathmandu'),
    ('Wikipedia, Freak Street — 1960년대 초~1970년대 말 히피 트레일의 중심, 네팔 이름 조첸', 'https://en.wikipedia.org/wiki/Freak_Street'),
    ('Wikipedia, Thamel — 40년 넘게 카트만두 관광 산업의 중심', 'https://en.wikipedia.org/wiki/Thamel'),
    ('Wikipedia, Boudhanath — 1959년 티베트 난민 정착, 사원(곰파) 50곳 넘음', 'https://en.wikipedia.org/wiki/Boudhanath'),
    ('Wikipedia, Ring Road (Kathmandu) — 길이 27km, 1977년~', 'https://en.wikipedia.org/wiki/Ring_Road_(Kathmandu)'),
    ('Wikipedia, Dharahara — 1832년 빔센 타파가 건립, 1934년 지진 피해 뒤 복구, 2015년 4월 25일 붕괴·180명 사망, 2021년 4월 24일 재개관', 'https://en.wikipedia.org/wiki/Dharahara'),
    ('Wikipedia, April 2015 Nepal earthquake — 2015년 4월 25일 11:56(네팔 시각), 규모 7.8, 네팔 사망 8,962명', 'https://en.wikipedia.org/wiki/April_2015_Nepal_earthquake'),
    ('USGS, M7.8 Nepal Earthquake 2015 — 사망 약 9,000명, 무너진 집 50만 채 넘음, 카트만두 분지 옛 호수 퇴적층 최대 500m', 'https://www.usgs.gov/programs/earthquake-hazards/science/m78-nepal-earthquake-2015-small-push-mt-everest'),
    ('Wikipedia, Time in Nepal — UTC+5:45(한국과 3시간 15분 차이)', 'https://en.wikipedia.org/wiki/Time_in_Nepal'),
    ('FlightConnections(2026.11) — 인천→카트만두 직항은 대한항공 단독, 주 2회, 약 7시간 45분', 'https://www.flightconnections.com/flights-from-icn-to-ktm'),
    ('위키백과(법무부 출입국·외국인정책본부 체류외국인 통계 인용) — 국내 체류 네팔인 81,347명(2025년 3월)', 'https://ko.wikipedia.org/wiki/%EB%8C%80%ED%95%9C%EB%AF%BC%EA%B5%AD_%EB%82%B4_%EC%99%B8%EA%B5%AD%EC%9D%B8_%ED%98%84%ED%99%A9'),
    ('네팔 관광청 — 도착 비자(15일 US$30·30일 US$50·90일 US$125)', 'https://ntb.gov.np/plan-your-trip/before-you-come/tourist-visa'),
]
