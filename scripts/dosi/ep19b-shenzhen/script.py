# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.019 선전(중국) — 새 형식(2026.12.18 Paul).
질문: 이웃집과 악수할 수 있는 건물은 왜 생겼을까?
  답 1(바이스저우): 마을 땅은 마을 몫 — 도시가 농지를 가져가도 집터는 남았고, 1984년부터 집을 지을 수 있었다
  답 2(상사 마을): 층을 올려 세를 놓았다 — 1990년 이후 마을 집 80%가 6~9층, 틈은 손 닿을 만큼
  답 3: 도시의 첫 집 — 1979년 31만 → 2024년 1,799만 명, 선전 사람 절반 가까이가 마을에
  반전: 2019년 바이스저우 철거로 15만 명이 떠났지만, 같은 해 99㎢를 헐지 않고 고쳐 쓰기로, 2024년 철거엔 3분의 2 동의
  처음 자리로: 빌딩 숲 → 서울 다가구주택 안 세 든 집 90만 5천 곳(2025)
"""
PH = '/home/claude/media/photos_sz6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_sz6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (113.93, 22.49, 114.14, 22.58)
STOPS = [('baishizhou', '바이스저우'), ('shangsha', '상사 마을'), ('futian', '푸톈 새 도심')]
Q0 = '질문  이웃과 악수하는 건물은 왜 생겼을까'
Q1 = '답 1  마을 땅은 마을 몫'
Q2 = '질문 2  몰려온 사람은 어디서 살까'
Q3 = '질문 3  그 마을은 도시에 무엇이었나'
Q4 = '반전  헐리던 마을이 남다'
Q5 = '다시 처음 자리'
HS = dict(plot_label='마을 몫 집터', gap_label='손 닿는 틈')

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='마을',
    story=['이웃집과 악수할 수 있는 건물은 왜 생겼을까?',
           '→ 답 1: 마을 땅은 마을 몫 — 도시가 되며 농지는 나라가 가져갔지만 집터는 마을에 남았고, 1984년부터 그 땅에 집을 지을 수 있었다 → 몰려온 사람은 어디서 살까?',
           '→ 답 2: 층을 올려 세를 놓았다 — 1990년 이후 마을 집 80%가 6~9층, 틈은 손이 닿을 만큼 좁아졌다 → 그 마을은 도시에 무엇이었나?',
           '→ 답 3: 도시의 첫 집 — 1979년 31만 명이 2024년 1,799만 명이 되는 동안, 선전 사람 절반 가까이가 마을에 살았다',
           '→ 반전: 2019년 바이스저우가 헐리며 15만 명이 떠났지만, 같은 해 마을 99㎢를 헐지 않고 고쳐 쓰기로 했고, 2024년부터 철거엔 집주인 3분의 2 동의',
           '답: 마을 땅이 마을 몫으로 남아 층을 올렸고 그 방이 도시의 첫 집이 됐다 — 서울 다가구주택 안 세 든 집 90만 5천 곳'],
    no=19, city='선전', country='중국', slug='shenzhen', key='sz', series_id='CITY-019-SHENZHEN',
    title='이웃집과 악수할 수 있는 건물은 왜 생겼을까', subtitle='선전을 걸으며 찾은 세 겹의 답',
    yt_title='이웃집과 악수하는 건물은 왜 생겼을까 | 선전(중국) · 세계 도시 이야기',
    title_options=['이웃집과 악수하는 건물은 왜 생겼을까 (추천)', '창문 너머 이웃과 악수하는 도시', '31만 명이 1,799만 명이 된 도시의 첫 집', '빌딩 숲 속 마을', '15만 명이 떠난 마을'],
    shorts={'S1': ('창문 너머', '이웃과 악수'), 'S2': ('층을 올려', '방을 세놓다'), 'S3': ('15만 명이', '떠난 마을')},
    shorts_title={'S1': '창문 너머 이웃과 악수하는 건물 | 선전(중국) · 세계 도시 이야기',
                  'S2': '층을 올려 방을 세놓은 마을 | 선전(중국) · 세계 도시 이야기',
                  'S3': '15만 명이 떠난 마을 | 선전(중국) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_sz6/', geo='/home/claude/brond/scripts/dosi/ep19b-shenzhen/geo.json',
    work='/home/claude/work/ep19n/', center=(114.055, 22.541),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'shenzhen-village-youtube', 'S1': 'shenzhen-village-shorts-1', 'S2': 'shenzhen-village-shorts-2', 'S3': 'shenzhen-village-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/shenzhen-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'wanghongliu, 「深圳城中村-岗厦村 Gang Xia Cun」「深圳城中村-上沙村 shang sha cun」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Yaui Jimdmei 2826(2024), 「Futian ShiXiaCun village shops」 · CC0 · Wikimedia Commons', 'EYAMXAOLP(2024), 「Futian ShaWeiCun village office」 · CC0 · Wikimedia Commons'],
    yt_intro='중국 선전의 빌딩 숲 사이엔, 창문 너머 이웃과 악수할 수 있을 만큼 붙은 건물들이 있어요. 이런 건물은 왜 생겼을까요? 가장 큰 마을 바이스저우에서 상사 마을, 그리고 푸톈 새 도심까지 걸으며 답을 세 겹으로 찾아봤어요 — 마을 몫으로 남은 땅, 층을 올려 세놓은 방, 그리고 도시의 첫 집.',
    shorts_desc={'S1': '선전의 성중촌(도시 속 마을)엔 창문 너머 이웃과 악수할 수 있을 만큼 붙은 건물이 있어요. 그래서 악수 건물이라고 부르죠.\n출처: Springer(2021), The Reporter',
                 'S2': '선전 마을 사람들은 마을 몫으로 남은 집터에 층을 올려 방을 세놓았어요. 1990년 이후 마을에 지은 집 80%가 6~9층이었죠.\n출처: Springer(2021, 선전시 2004 보고서)',
                 'S3': '2019년 선전에서 가장 큰 마을 바이스저우가 헐리며 15만 명이 떠났어요. 하지만 같은 해 선전은 마을 99㎢를 헐지 않고 고쳐 쓰는 구역으로 정했죠.\n출처: That\'s(2019.7), 펜실베이니아대 도시연구소'},
    thumbs=dict(LONG=dict(img=CM + 'sz2_0.jpg', cx=0.5, lines=['이웃집과', '악수하는 건물은', '왜 생겼을까'], sub='선전 인구 ', accent='1,799만', credit='사진 wanghongliu · CC BY-SA 3.0'),
                LONG_B=dict(img=CM + 'pxf_16868563.jpg', cx=0.5, lines=['31만 명이', '1,799만 명이', '된 도시'], sub='마을에 산 사람 ', accent='절반 가까이', credit='영상 Pexels'),
                LONG_C=dict(img=CM + 'sz2_1.jpg', cx=0.5, lines=['빌딩 숲 속', '마을의', '골목'], sub='떠난 사람 ', accent='15만 명', credit='사진 wanghongliu · CC BY-SA 3.0'),
                S1=dict(kind='photo', img=FITS + 'sz2_0.jpg', credit='사진 wanghongliu · CC BY-SA 3.0', cx=0.5, cy=0.5, big='악수 건물', small='창문 너머 이웃'),
                S2=dict(kind='photo', img=FITS + 'sz2_1.jpg', credit='사진 wanghongliu · CC BY-SA 3.0', cx=0.5, cy=0.5, big='6~9층', small='층을 올려 세놓은 방'),
                S3=dict(kind='photo', img=CM + 'pxf_16868563.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='15만 명', small='헐린 마을에서 떠난 사람')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='baishizhou', label='바이스저우', at=0, d=0.2, color='brass', r=8, off=(0, -1.1), anchor='mm', lcolor='brass', size=26),
             dict(p='shangsha', label='상사 마을', at=0, d=0.7, color='ink', r=7, off=(0, 1.1), anchor='mm', lcolor='ink', size=24),
             dict(p='futian', label='푸톈 새 도심', at=0, d=1.2, color='ink', r=7, off=(0, -1.1), anchor='mm', lcolor='ink', size=24)],
    texts=[dict(s='홍콩', p=(114.10, 22.505), at=0, size=24, color='soft', alpha=0.7), dict(s='선전만', p=(113.97, 22.505), at=0, size=22, color='soft', alpha=0.6)],
    side=dict(title=('선전', 0), big=('1,799만', 0), sub=('사는 사람(2024)', 0))))

LONG = [
  dict(chap=Q0, loc='futian', title=True, attrib=PEX, shots=[('clip', '16868563', 2), ('clip', '3121138', 4)], lines=[
    ('중국 선전. 1979년 31만 명이던 도시에, 지금은 1,799만 명이 살아요.', '중국 선전. 천구백칠십구년 삼십일만 명이던 도시에, 지금은 천칠백구십구만 명이 살아요.')]),
  dict(chap=Q0, loc='gangxia', attrib='강샤 마을 · 사진 wanghongliu · CC BY-SA 3.0' + WC, shots=[('ge', FIT + 'sz2_0.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그런데 빌딩 숲 사이엔, 창문 너머 이웃과 악수할 수 있을 만큼 붙은 건물들이 있어요.', None),
    ('사람들은 이걸 악수 건물이라고 불러요.', None)]),
  dict(chap=Q0, loc='shenzhen', attrib=OSM, note=SELF, shots=[ARRIVE], lines=[
    ('이웃집과 악수하는 건물은 왜 생겼을까요?', None),
    ('답을 찾아 바이스저우에서 시작해, 상사 마을을 지나 푸톈 새 도심까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='baishizhou', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm1_baishizhou.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 바이스저우예요.', None),
    ('높은 빌딩에 둘러싸인, 좁고 빽빽한 동네죠.', None),
    ('0.6㎢ 땅에 15만 명이 살아, 선전에서 가장 빽빽한 마을이었어요.', '영 점 육 제곱킬로미터 땅에 십오만 명이 살아, 선전에서 가장 빽빽한 마을이었어요.')]),
  dict(chap=Q1, loc='baishizhou', attrib='브동산 자체 제작 도식', note='e-flux(2018) · Springer(2021)', shots=[('anim', 'handshake', dict(steps=dict(plots=0), **HS,
        side=dict(title=('도시가 돼도', 0), big=('마을 몫', 0), sub=('마을 사람의 집터', 0), sub2=('1984년부터 집 짓기 허용', 1))))], lines=[
    ('선전이 도시가 될 때, 나라가 농지는 가져갔지만 마을 사람들의 집터는 마을 몫으로 남았어요.', None),
    ('1984년부터는 그 땅에 집을 지을 수 있었죠. 이게 첫 번째 답이에요.', '천구백팔십사년부터는 그 땅에 집을 지을 수 있었죠. 이게 첫 번째 답이에요.')]),
  dict(chap=Q1, loc='baishizhou', attrib=PEX, shots=[('clip', '32578522', 1)], lines=[
    ('도시 한가운데에, 마을 땅이 섬처럼 남은 거예요.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='shangsha', attrib=PEX, shots=[('clip', '35715735', 1)], lines=[
    ('그런데 공장과 회사가 생기며, 일자리를 찾아 사람들이 몰려왔어요.', None),
    ('그 많은 사람은 어디서 살았을까요?', None)]),
  dict(chap=Q2, loc='shangsha', attrib='브동산 자체 제작 도식', note='Springer(2021, 선전시 2004 보고서)', shots=[('anim', 'handshake', dict(steps=dict(plots=0, rise=0), **HS,
        side=dict(title=('1990년 이후 마을 집', 0), big=('80%', 0), sub=('6층에서 9층', 0))))], lines=[
    ('답은 마을이에요. 마을 사람들은 집터에 층을 올려, 방을 세놓았어요.', None),
    ('1990년 이후 마을에 지은 집 80%가 6층에서 9층이었죠.', '천구백구십년 이후 마을에 지은 집 팔십 퍼센트가 육 층에서 구 층이었죠.')]),
  dict(chap=Q2, loc='shangsha', attrib='브동산 자체 제작 도식', note='Springer(2021) · The Reporter', shots=[('anim', 'handshake', dict(steps=dict(plots=0, rise=0, gap=0), **HS,
        side=dict(title=('건물 사이', 0), big=('손 닿는 틈', 0), sub=('그래서 악수 건물', 0))))], lines=[
    ('땅은 그대로인데 층만 높이니, 건물 사이 틈은 손이 닿을 만큼 좁아졌어요.', None),
    ('그래서 악수 건물이에요. 이게 두 번째 답이에요.', None)]),
  dict(chap=Q2, loc='shangsha', attrib='사웨이 마을 사무소(2024) · 사진 EYAMXAOLP · CC0' + WC, note='Wang, 말라야대 연구', shots=[('ge', FIT + 'sz2_4.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('마을 사람들은 집주인이 됐고, 1990년대부터는 마을 회사를 세워 땅과 건물을 함께 꾸렸어요.', '마을 사람들은 집주인이 됐고, 천구백구십년대부터는 마을 회사를 세워 땅과 건물을 함께 꾸렸어요.'),
    ('세를 받는 마을이, 하나의 회사처럼 움직인 거죠.', None)]),
  dict(chap=Q2, loc='shangsha', here=1, mm=True, attrib='상사 마을 · 사진 wanghongliu · CC BY-SA 3.0' + WC, shots=[('ge', FIT + 'sz2_1.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('상사 마을 골목이에요.', None),
    ('1층엔 가게, 위층엔 세 든 사람들이 살죠.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='shangsha', attrib='스샤 마을 가게(2024) · 사진 Yaui Jimdmei 2826 · CC0' + WC, shots=[('ge', FIT + 'sz2_7.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그럼 이 마을은, 도시에 어떤 곳이었을까요?', None)]),
  dict(chap=Q3, loc='futian', attrib='선전시 · Wikipedia(선전 인구 통계)', shots=[('anim', 'card', dict(title='선전 인구', items=[('31만', '1979년', 0), ('1,799만', '2024년', 0)]))], lines=[
    ('31만 명이던 도시가 1,799만 명이 될 때까지,', '삼십일만 명이던 도시가 천칠백구십구만 명이 될 때까지,'),
    ('새로 온 사람들의 첫 방은, 대부분 이런 마을에 있었어요.', None)]),
  dict(chap=Q3, loc='baishizhou', attrib=PEX, note='Hao 외(2011) · Zacharias·Tang(2010)', shots=[('clip', '34058569', 3)], caption=dict(line=0, t1='절반 가까이', t2='마을에 사는 선전 사람'), lines=[
    ('선전 사람 절반 가까이가 이런 마을에 산다는 연구도 있어요.', None),
    ('도시의 첫 집, 그게 마을이었죠. 이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='futian', here=2, mm=True, attrib=MBA, shots=[('ge', MB + 'm2_futian.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('이제 푸톈 새 도심이에요.', None)]),
  dict(chap=Q4, loc='futian', attrib=PEX, note="That's(2019.7.11)", shots=[('clip', '5127938', 30)], caption=dict(line=1, t1='15만 명', t2='바이스저우에서 떠난 사람'), lines=[
    ('그런데 반전이 있어요. 도시가 커질수록, 마을 땅은 탐나는 땅이 됐어요.', None),
    ('2019년 가장 큰 마을 바이스저우가 헐리기 시작해, 15만 명이 짐을 쌌죠.', '이천십구년 가장 큰 마을 바이스저우가 헐리기 시작해, 십오만 명이 짐을 쌌죠.')]),
  dict(chap=Q4, loc='futian', attrib='브동산 자체 제작 도식', note='펜실베이니아대 도시연구소 · 선전시(2024.5)', shots=[('anim', 'handshake', dict(steps=dict(towers=0, plots=0, rise=0), **HS,
        side=dict(title=('헐지 않고 고쳐 쓰는 마을', 0), big=('99㎢', 0), sub=('2019년 계획', 0), sub2=('철거엔 집주인 3분의 2 동의', 1))))], lines=[
    ('그런데 같은 해, 선전은 마을 99㎢를 헐지 않고 고쳐 쓰는 구역으로 정했어요.', '그런데 같은 해, 선전은 마을 구십구 제곱킬로미터를 헐지 않고 고쳐 쓰는 구역으로 정했어요.'),
    ('2024년부턴 마을을 헐려면, 집주인 3분의 2가 찬성해야 하죠.', '이천이십사년부턴 마을을 헐려면, 집주인 삼분의 이가 찬성해야 하죠.')]),
  # 처음 자리로
  dict(chap=Q5, loc='futian', attrib=PEX, shots=[('clip', '37957748', 2)], lines=[
    ('다시 빌딩 숲이에요.', None),
    ('마을 땅이 마을 몫으로 남았기에 층을 올렸고, 그 방이 도시의 첫 집이 됐어요.', None),
    ('악수 건물은, 이 도시가 사람을 받아 준 방식이었죠.', None)]),
  dict(chap=Q5, loc='futian', attrib='국가데이터처 2025 인구주택총조사(뉴시스)', shots=[('anim', 'card', dict(title='서울 다가구주택(2025)', items=[('90만 5천', '집 안의 세 든 집', 0)]))], lines=[
    ('우리 도시에도 비슷한 집이 있어요. 집 한 채를 여러 방으로 나눠 세를 주는 다가구주택이죠.', None),
    ('2025년 서울 다가구주택 안의 세 든 집은 90만 5천 곳이에요.', '이천이십오년 서울 다가구주택 안의 세 든 집은 구십만 오천 곳이에요.')]),
  dict(chap=Q5, loc='futian', end=True, attrib=PEX, shots=[('clip', '19223814', 3)], lines=[
    ('다음 편은 오스트리아 빈. 살기 좋은 도시 1위, 빈은 왜 월세가 쌀까요?', '다음 편은 오스트리아 빈. 살기 좋은 도시 일 위, 빈은 왜 월세가 쌀까요?')]),
]

S1 = [
  dict(tag='강샤 마을', attrib='CC BY-SA 3.0 · wanghongliu', loc='gangxia', shots=[('ge', FITS + 'sz2_0.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('중국 선전엔 이웃과 악수할 수 있는 건물이 있어요.', None, '악수')]),
  dict(tag='악수 건물', loc='shangsha', shots=[('anim', 'handshake', dict(steps=dict(plots=0, rise=0, gap=0), **HS))], lines=[
      ('건물 사이 틈이 손 닿을 만큼 좁거든요.', None, '틈')]),
  dict(tag='상사 마을', attrib='CC BY-SA 3.0 · wanghongliu', loc='shangsha', shots=[('ge', FITS + 'sz2_1.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('빌딩 숲 속 마을, 성중촌이에요.', None, '마을')]),
  dict(tag='선전', loc='futian', shots=[('clip', '16868563', 2)], sticker=dict(line=0, delay=0.8, t1='마을 땅은', t2='마을 몫'), lines=[
      ('마을 땅이 마을 몫으로 남아 생긴 모습이죠.', None, '몫')]),
  dict(tag='선전', loc='futian', end=True, shots=[('clip', '32578522', 1)], lines=[('왜 층을 올렸을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='선전', loc='futian', shots=[('anim', 'card', dict(title='선전 인구', items=[('31만', '1979년', 0), ('1,799만', '2024년', 0)]))], lines=[
      ('31만 명이던 선전에 사람들이 몰려왔어요.', '삼십일만 명이던 선전에 사람들이 몰려왔어요.', '31만')]),
  dict(tag='층 올리기', loc='shangsha', shots=[('anim', 'handshake', dict(steps=dict(plots=0, rise=0), **HS))], lines=[
      ('마을 사람들은 집터에 층을 올려 방을 세놓았죠.', None, '층')]),
  dict(tag='1990년 이후', loc='shangsha', shots=[('clip', '35715735', 1)], lines=[
      ('1990년 이후 마을 집 80%가 6~9층이었어요.', '천구백구십년 이후 마을 집 팔십 퍼센트가 육에서 구 층이었어요.', '80%')]),
  dict(tag='선전', loc='baishizhou', shots=[('clip', '34058569', 3)], sticker=dict(line=0, delay=0.8, t1='도시의', t2='첫 집'), lines=[
      ('새로 온 사람의 첫 집이 된 거죠.', None, '첫 집')]),
  dict(tag='선전', loc='futian', end=True, shots=[('clip', '37957748', 2)], lines=[('그 마을은 지금 어떨까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='바이스저우', loc='baishizhou', shots=[('ge', MB + 'm1_baishizhou.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('선전에서 가장 큰 마을, 바이스저우예요.', None, '바이스저우')]),
  dict(tag='2019년', loc='futian', shots=[('clip', '5127938', 30)], lines=[
      ('2019년 철거가 시작돼 15만 명이 떠났어요.', '이천십구년 철거가 시작돼 십오만 명이 떠났어요.', '15만')]),
  dict(tag='99㎢', loc='futian', shots=[('anim', 'handshake', dict(steps=dict(towers=0, plots=0, rise=0), **HS))], lines=[
      ('그런데 같은 해, 마을 99㎢는 헐지 않기로 했죠.', '그런데 같은 해, 마을 구십구 제곱킬로미터는 헐지 않기로 했죠.', '99㎢')]),
  dict(tag='스샤 마을', attrib='CC0 · Yaui Jimdmei 2826', loc='shangsha', shots=[('ge', FITS + 'sz2_7.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='헐지 않고', t2='고쳐 쓴다'), lines=[
      ('고쳐 쓰는 마을로 남긴 거예요.', None, '고쳐')]),
  dict(tag='선전', loc='futian', end=True, shots=[('clip', '19223814', 3)], lines=[('서울에도 비슷한 집이 있어요. 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['선전', '심천', '중국', '성중촌', '악수 건물', '세계 도시 이야기', '도시의 비밀', '다가구주택', '도시 마을', '도시이야기', '브동산']

SOURCES = [
    ('Wikipedia「Demographics of Shenzhen」 — 1979년 31만 4,100명', 'https://en.wikipedia.org/wiki/Demographics_of_Shenzhen'),
    ('선전시 정부 — 2024년 말 상주인구 1,798만 9,500명', 'https://www.sz.gov.cn/en_szgov/news/latest/content/post_12014710.html'),
    ('e-flux(2018) — 1984년 마을 사람의 집 짓기 허용, 집체 토지', 'https://www.e-flux.com/architecture//169801/palimpsest-urbanism/'),
    ('Wikipedia「Baishizhou」 — 0.6㎢에 약 15만 명, 선전 성중촌 중 가장 빽빽', 'https://en.wikipedia.org/wiki/Baishizhou'),
    ('Wang(말라야대) — 마을 사람이 집주인이 되고 1990년대 초부터 마을 회사', 'https://ics.um.edu.my/img/files/Wang.pdf'),
    ('Springer(2021) — 1990년 이후 마을 집 80%가 6~9층, 아주 좁은 틈(키스 빌딩)', 'https://link.springer.com/chapter/10.1007/978-3-030-74544-8_7'),
    ('The Reporter — 악수 건물(握手楼) 이름의 뜻', 'https://twreporter.org/a/opinion-china-shenzhen-urban-village-english'),
    ('Hao 외(2011, Zacharias·Tang 2010 인용) — 선전 인구 절반가량이 성중촌에', 'https://dspace.library.uu.nl/bitstream/handle/1874/308925/hao_spa_CUPUM_2011.pdf?sequence=1'),
    ("That's(2019.7.11) — 바이스저우 재개발로 15만 명 이주", 'https://www.thatsmags.com/china/post/28659/redevelopment-forces-150-000-tenants-out-of-baishizhou'),
    ('펜실베이니아대 도시연구소 — 2019.3 선전 성중촌 계획, 99㎢ 종합정비구역(철거 금지)', 'https://penniur.upenn.edu/uploads/media/13_Wang.pdf'),
    ('선전시(2024.5.8) — 성중촌 철거·재건축엔 소유주 3분의 2 이상 동의', 'https://www.sz.gov.cn/en_szgov/news/latest/content/post_11275915.html'),
    ('뉴시스(2026.7.28) — 2025 인구주택총조사, 서울 다가구 구분거처 반영 90만 5천 호', 'https://www.newsis.com/view/NISX20260728_0003726109?pc_view=1'),
]
