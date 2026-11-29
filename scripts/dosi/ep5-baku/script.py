import os
# -*- coding: utf-8 -*-
"""도시이야기 5편 — 바쿠는 왜 바다보다 낮은 곳에 세워졌을까. 가로 본편(LONG) + 쇼츠 2편.
2026.11.29 Paul 새 구성(바쿠부터): 나라 이름을 썸네일·첫 화면에 → 오프닝 훅 → 서울과 면적 비교(8초) → 서울→바쿠 항로(10초)
→ 지형(15초, 끝에 오른쪽 위 '지금 여기' 미니맵으로 줄어듦) → 주거축 변천 순서대로 일곱 곳 여행(장소마다 구글 어스·드론·사진)
→ '석유가 끝나면 바쿠는?' + 다음 도시 예고. 표·숫자 개요 장면은 넣지 않는다. 길이는 항상 5분 안팎.
shot: ('clip', pexels_id, start) | ('ge', 이미지, 시작배율, 끝배율, 가로이동, 세로이동) | ('anim', name, {opts})
line: (자막, 읽을 문장 또는 None) — 숫자는 읽을 문장에서 한글로 푼다.
"""
GE = '/home/claude/media/gearth_bk/'
PH = '/home/claude/media/photos_bk/'
PX = PH + 'px/'
GEA = 'Google Earth · 2025 이미지'
MM = (49.765, 40.305, 49.945, 40.432)            # '지금 여기' 미니맵 범위(바쿠 시내)
STOPS = [('icheri', '성벽 도시'), ('boomtown', '석유 붐 시가지'), ('blackcity', '블랙 시티'), ('mikro', '소련 아파트 단지'),
         ('blackcity', '화이트 시티'), ('flame', '플레임 타워'), ('oilrocks', '바다 위 마을')]
EP = dict(
    no=5, city='바쿠', country='아제르바이잔', slug='baku', key='bk',
    title='바쿠는 왜 바다보다 낮은 곳에 세워졌을까', subtitle='석유가 만든 도시 150년',
    yt_title='바쿠는 왜 바다보다 낮은 곳에 세워졌을까 — 석유가 만든 도시 150년 | 아제르바이잔 · 도시이야기 5',
    shorts={'S1': ('바쿠는 왜', '바다보다 28m 낮을까'), 'S2': ('바쿠 사람들은 왜', '바다 위에 마을을 지었을까')},
    shorts_title={'S1': '바쿠는 왜 바다보다 28m 낮을까 | 아제르바이잔 · 도시이야기', 'S2': '바쿠 사람들은 왜 바다 한가운데에 마을을 지었을까 | 아제르바이잔 · 도시이야기'},
    px='/home/claude/media/pexels_bk/', geo='/home/claude/brond/scripts/dosi/ep5-baku/geo.json',
    work='/home/claude/work/ep5/', center=(49.867, 40.377),
    stops=STOPS, minimap_bounds=MM, minimap_far={6: (49.70, 40.10, 51.05, 40.52)}, minimap_layers=[], minimap_rivers=[],
    names={'LONG': 'baku-dosi-5-youtube', 'S1': 'baku-dosi-5-shorts-below-sea', 'S2': 'baku-dosi-5-shorts-oil-rocks'},
    credits_map='지도  © OpenStreetMap contributors · Natural Earth', credits_ge='위성·3D 화면  Google Earth · 옛 사진  Wikimedia Commons', ge_attrib='Google Earth',
    site_url='https://www.brandongsan.com/posts/baku-city-structure.html',
    photo_credits=['Pexels 사진(Pexels License)',
                   'D. Ermakov, 「Erdölgewinnung in Baku am Kaspischen Meer」(1900년 무렵) · Public domain · https://commons.wikimedia.org/wiki/File:Ermakov,_Dimitrij_Ivanovi%C4%8D_-_Erd%C3%B6lgewinnung_in_Baku_am_Kaspischen_Meer_(Zeno_Fotografie).jpg',
                   'Tekniska museet, 「Naftaproduktionsbolaget Bröderna Nobel 2」 · CC0 · https://commons.wikimedia.org/wiki/File:Naftaproduktionsbolaget_Br%C3%B6derna_Nobel_2.jpg',
                   'Tekniska museet, 「Naftaproduktionsbolaget Bröderna Nobel, Baku (6311482277)」 · CC BY 2.0 · https://commons.wikimedia.org/wiki/File:Naftaproduktionsbolaget_Br%C3%B6derna_Nobel,_Baku_(6311482277).jpg',
                   'Gouvernement Azerbaïdjan, 「Neo-haussmannien-Bakou ville blanche」 · CC BY-SA 3.0 · https://commons.wikimedia.org/wiki/File:Neo-haussmannien-Bakou_ville_blanche.jpg',
                   'Press Service of the President of the Republic of Azerbaijan, 「Белый город (Баку) 22 января 2024」 · CC BY 4.0 · https://commons.wikimedia.org/wiki/File:%D0%91%D0%B5%D0%BB%D1%8B%D0%B9_%D0%B3%D0%BE%D1%80%D0%BE%D0%B4_(%D0%91%D0%B0%D0%BA%D1%83)_22_%D1%8F%D0%BD%D0%B2%D0%B0%D1%80%D1%8F_2024.jpg',
                   'Bruno Girin, 「Oil Rocks near Baku」 · CC BY-SA 2.0 · https://commons.wikimedia.org/wiki/File:Oil_Rocks_near_Baku.jpg',
                   'Interfase, 「Oil Rocks estacades / docks / panorama」 · Public domain · https://commons.wikimedia.org/wiki/File:Oil_Rocks_estacades.jpg'],
    yt_intro='아제르바이잔의 수도 바쿠는 바다보다 28m 낮은 땅에 있는, 세계에서 가장 낮은 수도예요. 1901년 세계 석유의 절반을 캐던 이 도시는 성벽 안 옛 도시에서 시작해 석유 붐 시가지, 연기에 그을린 블랙 시티, 소련의 아파트 단지(미크로라이온), 블랙 시티를 갈아엎은 화이트 시티, 불꽃 모양 탑까지 석유를 따라 커졌어요. 그리고 카스피해 한가운데엔 가라앉힌 배 위에 세운 석유 마을이 있어요. 구글 어스와 드론 실사로 바쿠가 커 온 순서대로 일곱 곳을 따라가 봤어요.',
    shorts_desc={'S1': '바쿠는 해발 −28m, 세계에서 가장 낮은 수도예요. 바쿠가 기대 선 카스피해는 바다와 이어지지 않은 거대한 호수라 수면부터 해수면보다 약 28m 낮아요. 그 호숫가 압셰론 반도 땅 밑에서 석유가 나왔고, 1901년엔 세계 석유의 절반이 바쿠에서 나왔어요.\n출처: 위키백과(Baku·Caspian Sea), CIA World Factbook, 아제르바이잔 에너지부',
                 'S2': '네프트 다슐라르(오일 록스)는 1949년 카스피해 바다 밑 유전을 찾은 뒤 배 일곱 척을 가라앉혀 기초로 삼고 세운 석유 마을이에요. 가라앉힌 배 가운데엔 세계 첫 유조선 조로아스터호도 있어요. 다리와 길이 300km까지 이어졌고 한때 5,000명이 일했어요.\n출처: CNN(2024.11), 위키백과(Neft Daşları), Gizmodo/Spiegel'},
    thumbs=dict(LONG=dict(clip='31446564', t=20, cx=0.55, lines=['바다보다', '낮은', '수도'], sub='해발 ', accent='−28m'),
                S1=dict(kind='photo', clip='33902494', t=4, cx=0.5, cy=0.5, big='−28m', small='세계에서 가장 낮은 수도'),
                S2=dict(kind='photo', img='/home/claude/media/photos_bk/c13.jpg', credit='사진 Bruno Girin · CC BY-SA 2.0 · Wikimedia Commons', cx=0.6, cy=0.5, big='배 7척', small='가라앉힌 배 위에 세운 마을')),
)
OSM = '© OpenStreetMap contributors · Natural Earth'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '사진 Pexels'
ERM = '사진 D. Ermakov(1900년 무렵) · Public domain (Wikimedia Commons)'
WCB = '사진 Wikimedia Commons'

TERRAIN = ('anim', 'map', dict(bounds=(49.15, 39.95, 51.05, 40.62),
    layers=[dict(g='baku', color='brass', width=1.6, alpha=0.75, fill=0.14, at=0)],
    markers=[dict(p='baku', label='바쿠', at=0, d=0.3, off=(-1, -0.9), anchor='rm', size=30, lcolor='brass'),
             dict(p='oilrocks', label='바다 위 석유 마을', at=2, d=0.2, color='soft', off=(-0.2, 1.3), anchor='mm', lcolor='soft')],
    texts=[dict(s='카 스 피 해', p=(50.55, 40.05), at=0, size=40, color='soft', alpha=0.85), dict(s='압셰론 반도', p=(49.98, 40.50), at=1, size=30, color='ink'),
           dict(s='바쿠 만', p=(49.86, 40.31), at=1, d=0.3, size=24, color='soft')],
    side=dict(title=('바다보다 낮은 땅', 0), big=('−28m', 0), sub=('바쿠의 해발 고도', 0), sub2=('카스피해 수면부터 해수면보다 낮다', 0)),
    shrink=dict(bounds=MM, rect=(1480, 22, 400, 262))))

# 시리즈 여정(마무리 장면): 지금까지 나온 편과 다음 편
_SER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series', '')   # 편마다 썸네일 ep<N>.jpg(가로 640px)
SERIES = dict(bounds=(-128, -40, 140, 58), title='브동산 도시이야기', sub='지금까지 다섯 도시 · 다음은 여섯 번째',
    eps=[dict(no=1, name='호치민', lon=106.70, lat=10.78, thumb=_SER + 'ep1.jpg', off=(0.4, 1)),
         dict(no=2, name='충칭', lon=106.55, lat=29.56, thumb=_SER + 'ep2.jpg', off=(0.4, -1)),
         dict(no=3, name='멕시코시티', lon=-99.13, lat=19.43, wrap=True, thumb=_SER + 'ep3.jpg', off=(0.3, -1)),
         dict(no=4, name='브라질리아', lon=-47.88, lat=-15.79, thumb=_SER + 'ep4.jpg', off=(1, 0.3)),
         dict(no=5, name='바쿠', lon=49.87, lat=40.38, thumb=_SER + 'ep5.jpg', off=(-0.6, -1))],
    next=dict(no=6, name='카트만두', country='네팔', lon=85.32, lat=27.71, off=(-0.6, 1)))

LONG = [
  # ── 오프닝 훅: 우주 → 카스피해 → 바쿠
  dict(chap='오프닝', loc='baku', title=True, attrib=GEA, shots=[('ge', GE + 'g1_caspian.jpg', 1.0, 1.35, 0.0, 0.0), ('ge', GE + 'g2_absheron.jpg', 1.0, 1.3, 0.0, 0.1), ('ge', GE + 'g3_bay3d.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('카스피해 서쪽 끝, 아제르바이잔의 수도 바쿠예요.', None),
    ('이 도시는 바다보다 28m 낮은 땅에 있어요.', '이 도시는 바다보다 이십팔 미터 낮은 땅에 있어요.'),
    ('그리고 바다 한가운데에도 마을을 지었죠. 왜일까요?', None)]),
  # ── 서울과 면적 비교(8초)
  dict(chap='오프닝', chapter='01  바쿠는 얼마나 클까', attrib=OSM, note=SELF, shots=[('anim', 'overlay', dict(
      city='baku', compare=None, city_label='바쿠시', city_label_at=(50.42, 40.22), seoul_at=(49.93, 40.44),
      side=dict(title=('바쿠시 면적', 0), big=('2,140㎢', 0), sub=('서울의 약 3.5배', 0), sub2=('인구 234만 명(2024)', 0))))], lines=[
    ('바쿠시는 2,140㎢, 서울의 3.5배쯤이에요.', '바쿠시는 이천백사십 제곱킬로미터, 서울의 세 배 반쯤이에요.'),
    ('234만 명이 살아요.', '이백삼십사만 명이 살아요.')]),
  # ── 서울에서 바쿠까지(10초)
  dict(chap='오프닝', chapter='02  서울에서 바쿠까지', attrib=OSM, shots=[('anim', 'flight', dict(
      bounds=(40.0, 18.0, 132.0, 47.0), via=['dxb'], via_label='두바이 등 1회 경유', dest='gyd', dest_label='바쿠',
      side=dict(title=('인천 → 바쿠', 0), big=('약 15시간', 0), sub=('직항 없음 · 최소 1회 경유', 0), sub2=('시차 5시간', 1))))], lines=[
    ('인천에서 바쿠로 가는 직항은 없어요. 한 번 갈아타면 15시간쯤 걸려요.', '인천에서 바쿠로 가는 직항은 없어요. 한 번 갈아타면 열다섯 시간쯤 걸려요.'),
    ('시차는 5시간이에요.', '시차는 다섯 시간이에요.')]),
  # ── 지형(15초) → 미니맵으로 줄어듦
  dict(chap='바다보다 낮은 도시', chapter='03  바다보다 낮은 도시', attrib=OSM, note=SELF, shots=[TERRAIN], lines=[
    ('카스피해는 바다와 이어지지 않은 세계에서 가장 큰 호수예요.', None),
    ('수면부터 바다보다 28m쯤 낮아서, 호숫가 바쿠도 낮은 땅이 됐어요.', '수면부터 바다보다 이십팔 미터쯤 낮아서, 호숫가 바쿠도 낮은 땅이 됐어요.'),
    ('그리고 이 땅 밑엔 석유가 있었어요.', None)]),
  dict(chap='바다보다 낮은 도시', attrib=GEA, loc=(49.845, 40.37), shots=[('ge', GE + 'g3_bay3d.jpg', 1.05, 1.25, -0.1, 0.0)], lines=[
    ('도시는 바쿠 만을 둘러싼 언덕 비탈을 따라 올라가요.', None),
    ('지금부터 바쿠가 커 온 순서대로 일곱 곳을 가 볼게요.', None)]),
  # ── 1 성벽 도시
  dict(chap='1  성벽 안 옛 도시', chapter='1 / 7  성벽 안 옛 도시', here=0, attrib=GEA, loc='icheri', shots=[('ge', GE + 'g4_icheri3d.jpg', 1.0, 1.22, 0.0, 0.05)], lines=[
    ('첫 번째는 이체리셰헤르, 성벽 안의 옛 도시예요.', None),
    ('12세기에 쌓은 성벽이 지금도 남아 있어요.', '십이세기에 쌓은 성벽이 지금도 남아 있어요.')]),
  dict(chap='1  성벽 안 옛 도시', here=0, loc='icheri', shots=[('clip', '19558263', 0), ('clip', '19558265', 0)], lines=[
    ('성벽 안은 21.5ha, 축구장 30개 남짓한 넓이예요.', '성벽 안은 이십일 점 오 헥타르, 축구장 서른 개 남짓한 넓이예요.'),
    ('가장 높은 곳엔 15세기 시르반샤 궁전이 있어요.', '가장 높은 곳엔 십오세기 시르반샤 궁전이 있어요.')]),
  dict(chap='1  성벽 안 옛 도시', here=0, loc='icheri', shots=[('clip', '33497150', 1), ('clip', '19558137', 0)], caption=dict(line=0, t1='29.5m', t2='처녀의 탑 · 12세기'), lines=[
    ('도시의 상징, 처녀의 탑은 높이 29.5m, 아래쪽 벽 두께가 5m예요.', '도시의 상징, 처녀의 탑은 높이 이십구 점 오 미터, 아래쪽 벽 두께가 오 미터예요.'),
    ('1191년 시르반샤 왕조가 궁정을 이곳으로 옮겼어요.', '천백구십일년 시르반샤 왕조가 궁정을 이곳으로 옮겼어요.')]),
  dict(chap='1  성벽 안 옛 도시', here=0, loc='icheri', attrib=PEX, shots=[('ge', PX + 'p_32929283.jpg', 1.0, 1.12, 0.0, 0.0), ('ge', PX + 'p_33656684.jpg', 1.05, 1.15, 0.1, 0.0), ('ge', PX + 'p_32905212.jpg', 1.0, 1.1, 0.0, 0.0)], lines=[
    ('좁은 돌길 골목엔 나무로 짠 돌출 발코니 집들이 붙어 있어요.', None),
    ('2000년 유네스코 세계유산이 된 이곳에 지금도 사람들이 살아요.', '이천년 유네스코 세계유산이 된 이곳에 지금도 사람들이 살아요.')]),
  dict(chap='1  성벽 안 옛 도시', here=0, loc='icheri', attrib=PEX, shots=[('ge', PX + 'p_32929156.jpg', 1.0, 1.12, 0.0, 0.0), ('ge', PX + 'p_18437117.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('골목 위로 카펫을 내건 가게가 이어지고,', None),
    ('둥근 지붕의 옛 목욕탕과 대상 숙소도 그대로 남아 있어요.', None)]),
  # ── 2 석유 붐 시가지
  dict(chap='2  석유가 만든 새 시가지', chapter='2 / 7  석유가 만든 새 시가지', here=1, loc=(49.85, 40.40), attrib=ERM, shots=[('ge', PH + 'c15.jpg', 1.0, 1.18, 0.0, 0.0)], caption=dict(line=1, t1='50%', t2='1901년 세계 석유 중 바쿠 몫'), lines=[
    ('19세기 말, 바쿠 땅에서 석유가 쏟아졌어요.', '십구세기 말, 바쿠 땅에서 석유가 쏟아졌어요.'),
    ('1901년엔 세계 석유의 절반이 바쿠에서 나왔죠.', '천구백일년엔 세계 석유의 절반이 바쿠에서 나왔죠.')]),
  dict(chap='2  석유가 만든 새 시가지', here=1, loc='boomtown', shots=[('clip', '32727185', 0), ('clip', '34041652', 3)], lines=[
    ('돈이 몰리자 성벽 밖으로 유럽풍 건물과 큰길이 생겼어요.', None),
    ('노벨상을 만든 알프레드 노벨의 형들도 여기서 석유 회사를 차렸어요.', None),
    ('석유를 나르려고 세계 첫 유조선 조로아스터호도 들여왔죠.', None)]),
  dict(chap='2  석유가 만든 새 시가지', here=1, loc='boomtown', attrib=PEX, shots=[('ge', PX + 'p_18313668.jpg', 1.0, 1.12, 0.0, 0.0), ('ge', PX + 'p_32929307.jpg', 1.0, 1.12, 0.0, 0.0)], caption=dict(line=0, t1='1.4만 → 21만 명', t2='바쿠 인구 · 1863 → 1913'), lines=[
    ('1863년 1만 4천 명이던 인구는 1913년 21만 명을 넘었어요.', '천팔백육십삼년 만 사천 명이던 인구는 천구백십삼년 이십일만 명을 넘었어요.')]),
  dict(chap='2  석유가 만든 새 시가지', here=1, loc=(49.845, 40.366), shots=[('clip', '32160535', 2), ('clip', '32449088', 4)], lines=[
    ('석유 부자들은 바닷가를 따라 저택을 지었고,', None),
    ('1909년엔 그 앞 바닷가에 공원 대로를 깔았어요. 지금의 바쿠 불바르예요.', '천구백구년엔 그 앞 바닷가에 공원 대로를 깔았어요. 지금의 바쿠 불바르예요.')]),
  dict(chap='2  석유가 만든 새 시가지', here=1, loc='boomtown', attrib=PEX, shots=[('ge', PX + 'p_19998460.jpg', 1.0, 1.12, 0.0, 0.0), ('ge', PX + 'p_33299433.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('성벽 안 옛 도시, 석유 붐 시가지, 그리고 소련이 지은 도시.', None),
    ('바쿠는 이렇게 세 겹으로 커졌어요.', None)]),
  # ── 3 블랙 시티
  dict(chap='3  검은 도시', chapter='3 / 7  검은 도시, 블랙 시티', here=2, loc='blackcity', attrib='사진 Tekniska museet(노벨 형제 회사 기록) · CC0 / CC BY 2.0 (Wikimedia Commons)', shots=[('ge', PH + 'c06.jpg', 1.0, 1.15, 0.0, 0.0), ('ge', PH + 'c03w.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('정유 공장은 시내 동쪽 바닷가에 모였어요.', None),
    ('연기에 그을린 이곳을 사람들은 블랙 시티, 검은 도시라고 불렀어요.', None)]),
  dict(chap='3  검은 도시', here=2, loc='blackcity', shots=[('clip', '19402356', 0)], lines=[
    ('1880년 블랙 시티엔 공장 118곳이 돌아갔어요.', '천팔백팔십년 블랙 시티엔 공장 백십팔 곳이 돌아갔어요.'),
    ('부자들은 석유 캐기와 정제가 금지된 시내 중심에 집을 지었고,', None),
    ('노벨 형제는 공장 옆에 직원 마을과 큰 공원을 만들었어요.', None)]),
  dict(chap='3  검은 도시', here=2, loc='blackcity', attrib=GEA, shots=[('ge', GE + 'g2_absheron.jpg', 1.3, 1.6, 0.0, 0.2)], caption=dict(line=0, t1='70~75%', t2='2차 대전 중 소련 석유 중 바쿠 몫'), lines=[
    ('2차 대전 땐 소련 석유의 70% 넘게를 바쿠가 댔어요.', '이차 대전 땐 소련 석유의 칠십 퍼센트 넘게를 바쿠가 댔어요.'),
    ('히틀러는 바쿠를 점령 목표로 삼았지만, 독일군은 끝내 닿지 못했어요.', None)]),
  # ── 4 소련 아파트 단지
  dict(chap='4  소련이 지은 아파트 단지', chapter='4 / 7  소련이 지은 아파트 단지', here=3, attrib=GEA, loc='mikro', shots=[('ge', GE + 'g6_mikro3d.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
    ('전쟁이 끝나고 사람이 몰리자, 소련은 시 북서쪽에 아파트 단지를 지었어요.', None),
    ('미크로라이온이라고 불러요. 첫 단지가 1957년에 시작해 아홉 개로 늘었어요.', '미크로라이온이라고 불러요. 첫 단지가 천구백오십칠년에 시작해 아홉 개로 늘었어요.')]),
  dict(chap='4  소련이 지은 아파트 단지', here=3, attrib=GEA, loc='mikro', shots=[('ge', GE + 'g6_mikro3d.jpg', 1.35, 1.6, 0.2, 0.3)], caption=dict(line=0, t1='5천~1.2만 명', t2='미크로라이온 한 곳의 인구'), lines=[
    ('한 단지에 5천~1만 2천 명, 학교와 병원, 가게까지 단지 안에 넣었어요.', '한 단지에 오천에서 만 이천 명, 학교와 병원, 가게까지 단지 안에 넣었어요.'),
    ('바로 옆엔 붉은 지붕의 낮은 집들이 빼곡해요.', None)]),
  dict(chap='4  소련이 지은 아파트 단지', here=3, loc=(49.83, 40.39), shots=[('clip', '34075856', 4)], caption=dict(line=0, t1='99만 → 155만', t2='바쿠 인구 · 1959 → 1979'), lines=[
    ('바쿠 인구는 1959년 99만 명에서 1979년 155만 명으로 늘었어요.', '바쿠 인구는 천구백오십구년 구십구만 명에서 천구백칠십구년 백오십오만 명으로 늘었어요.')]),
  # ── 5 화이트 시티
  dict(chap='5  검은 도시가 하얀 도시로', chapter='5 / 7  검은 도시가 하얀 도시로', here=4, attrib=GEA, loc='blackcity', shots=[('ge', GE + 'g5_whitecity3d.jpg', 1.0, 1.22, 0.0, 0.05)], caption=dict(line=1, t1='221ha', t2='화이트 시티 · 옛 블랙 시티 자리'), lines=[
    ('다시 블랙 시티 자리로 왔어요.', None),
    ('공장이 떠난 221ha 땅에 2011년부터 화이트 시티를 짓고 있어요.', '공장이 떠난 이백이십일 헥타르 땅에 이천십일년부터 화이트 시티를 짓고 있어요.')]),
  dict(chap='5  검은 도시가 하얀 도시로', here=4, loc='blackcity', attrib='사진 Gouvernement Azerbaïdjan · CC BY-SA 3.0 / 아제르바이잔 대통령실 · CC BY 4.0 (Wikimedia Commons)', shots=[('ge', PH + 'c18.jpg', 1.0, 1.15, 0.0, 0.0), ('ge', PH + 'c19.jpg', 1.0, 1.12, 0.0, 0.0)], lines=[
    ('파리 거리를 닮은 하얀 아파트가 줄지어 섰어요.', None),
    ('석유 때문에 버려졌던 땅이 다시 사는 동네가 된 거예요.', None)]),
  dict(chap='5  검은 도시가 하얀 도시로', here=4, attrib=GEA, loc='blackcity', shots=[('ge', GE + 'g5_whitecity3d.jpg', 1.3, 1.55, -0.3, 0.3)], lines=[
    ('주거와 상가, 공원이 섞인 열 개 구역으로 나눠 짓고,', None),
    ('2015년엔 바닷가 공원 대로도 이곳까지 이어졌어요.', '이천십오년엔 바닷가 공원 대로도 이곳까지 이어졌어요.')]),
  # ── 6 플레임 타워
  dict(chap='6  불꽃 모양 탑', chapter='6 / 7  불꽃 모양 탑', here=5, loc='flame', shots=[('clip', '32449358', 2), ('clip', '33581630', 4)], caption=dict(line=1, t1='182m', t2='플레임 타워 · 2012년'), lines=[
    ('언덕 위엔 2012년 불꽃 모양 탑 세 개가 섰어요.', '언덕 위엔 이천십이년 불꽃 모양 탑 세 개가 섰어요.'),
    ('가장 높은 탑은 182m, 안에 아파트와 호텔, 사무실이 있어요.', '가장 높은 탑은 백팔십이 미터, 안에 아파트와 호텔, 사무실이 있어요.')]),
  dict(chap='6  불꽃 모양 탑', here=5, loc='flame', shots=[('clip', '33902496', 2), ('clip', '32333199', 4)], lines=[
    ('밤이면 탑 전체가 불꽃처럼 일렁여요.', None),
    ('불의 나라라는 아제르바이잔의 별명을 건물로 세운 셈이죠.', None)]),
  dict(chap='6  불꽃 모양 탑', here=5, loc=(49.867, 40.396), shots=[('clip', '31695535', 2), ('clip', '32637172', 1)], caption=dict(line=1, t1='2012', t2='헤이다르 알리예프 센터 개관'), lines=[
    ('같은 해, 물결 같은 지붕의 헤이다르 알리예프 센터도 문을 열었어요.', None),
    ('서울 동대문디자인플라자를 설계한 자하 하디드의 작품이에요.', None)]),
  # ── 7 바다 위 마을
  dict(chap='7  바다 위의 마을', chapter='7 / 7  바다 위의 마을', here=6, loc='oilrocks', attrib='사진 Bruno Girin · CC BY-SA 2.0 (Wikimedia Commons)', shots=[('ge', PH + 'c13.jpg', 1.0, 1.2, 0.0, 0.0)], lines=[
    ('마지막은 바쿠 동쪽 카스피해 한가운데예요.', None),
    ('1949년 바다 밑에서 석유를 찾자, 배 일곱 척을 가라앉혀 기초로 삼았어요.', '천구백사십구년 바다 밑에서 석유를 찾자, 배 일곱 척을 가라앉혀 기초로 삼았어요.')]),
  dict(chap='7  바다 위의 마을', here=6, loc='oilrocks', attrib='사진 Interfase · Public domain (Wikimedia Commons)', shots=[('ge', PH + 'c11.jpg', 1.0, 1.15, 0.0, 0.0), ('ge', PH + 'c10.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='300km', t2='바다 위 다리·길 · 전성기'), lines=[
    ('다리와 길이 300km까지 이어졌고, 한때 5,000명이 여기서 일했어요.', '다리와 길이 삼백 킬로미터까지 이어졌고, 한때 오천 명이 여기서 일했어요.'),
    ('가라앉힌 배 가운데엔 노벨 형제의 유조선 조로아스터호도 있었어요.', None),
    ('네프트 다슐라르, 석유 바위라는 이름의 이 마을엔 지금도 2천 명쯤이 일해요.', '네프트 다슐라르, 석유 바위라는 이름의 이 마을엔 지금도 이천 명쯤이 일해요.')]),
  # ── 마무리
  # 마무리: 다녀온 일곱 곳을 지도에 한 번 더 이어 보여 준다(2026.11.29 Paul)
  dict(chap='마무리', attrib=OSM, note=SELF, shots=[('anim', 'recap', dict(bounds=(49.79, 40.335, 49.94, 40.43), stops=STOPS[:6] + [('oilrocks', '바다 위 마을(동쪽 카스피해)')], far=[7],
      offsets={1: (-1, 0.3), 2: (1, -0.4), 3: (1, -0.8), 5: (1, 0.8), 4: (1, -0.2), 6: (-1, 0.6), 7: (-1, -0.9)}, sea_label=('바쿠 만', 49.855, 40.343),
      side=dict(title=('바쿠가 커 온 길', 0), big=('일곱 곳', 0), sub=('성벽 도시 → 바다 위 마을', 0))))], lines=[
    ('호숫가 낮은 땅에서 시작해, 석유를 따라 바다 위까지 뻗은 도시.', None)]),
  dict(chap='마무리', loc='baku', shots=[('clip', '33899038', 6), ('clip', '19168222', 0)], lines=[
    ('그런데 석유가 끝나면, 바쿠는 어떻게 될까요?', None)]),
  dict(chap='마무리', end=True, attrib='Natural Earth', note=SELF, shots=[('anim', 'series', SERIES)], lines=[
    ('브동산 도시이야기는 호치민에서 시작해 충칭, 멕시코시티, 브라질리아를 지나 바쿠까지 왔어요.', None),
    ('다음 도시는 히말라야 아래 분지의 도시, 네팔 카트만두예요.', None)]),
]

# ───────── 쇼츠 (1080×1920). hl = 자막에서 황동색으로 칠할 말
S1 = [
  dict(tag='아제르바이잔 바쿠', attrib=GEA, loc='baku', shots=[('ge', GE + 'g1_caspian.jpg', 1.0, 1.4, 0.0, 0.0)], lines=[('아제르바이잔의 수도 바쿠는 바다보다 28m 낮아요.', '아제르바이잔의 수도 바쿠는 바다보다 이십팔 미터 낮아요.', '28m')]),
  dict(tag='카스피해', loc='baku', shots=[('clip', '33400551', 2)], lines=[('세계에서 가장 낮은 수도예요.', None, '가장 낮은 수도')]),
  dict(tag='카스피해 · 압셰론 반도', attrib=GEA, loc='baku', shots=[('ge', GE + 'g2_absheron.jpg', 1.0, 1.35, 0.0, 0.1)], lines=[
      ('비밀은 카스피해. 바다와 이어지지 않은 거대한 호수예요.', None, '호수'), ('수면부터 바다보다 28m쯤 낮죠.', '수면부터 바다보다 이십팔 미터쯤 낮죠.', '28m')]),
  dict(tag='바쿠 만', loc='baku', shots=[('clip', '31446564', 10)], lines=[('그 호숫가에 바쿠가 자리 잡았어요.', None, '호숫가')]),
  dict(tag='바쿠의 석유', attrib=ERM, loc=(49.85, 40.40), shots=[('ge', PH + 'c15.jpg', 1.0, 1.25, 0.0, 0.0)], bubble=dict(line=0, t1='50%', t2='1901년 세계 석유 중 바쿠 몫'), lines=[
      ('땅 밑엔 석유가 있었고, 1901년엔 세계 석유의 절반이 여기서 나왔어요.', '땅 밑엔 석유가 있었고, 천구백일년엔 세계 석유의 절반이 여기서 나왔어요.', '절반')]),
  dict(tag='플레임 타워', loc='flame', end=True, shots=[('clip', '33902494', 2)], lines=[('석유가 만든 도시 이야기, 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='카스피해 한가운데', attrib='사진 Bruno Girin · CC BY-SA 2.0 (Wikimedia Commons)', loc='oilrocks', shots=[('ge', PH + 'c13.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[('카스피해 한가운데에 마을이 있어요.', None, '마을')]),
  dict(tag='바쿠 앞바다의 석유', loc='baku', shots=[('clip', '19402356', 2)], lines=[('1949년, 바다 밑에서 석유를 찾았거든요.', '천구백사십구년, 바다 밑에서 석유를 찾았거든요.', '석유')]),
  dict(tag='네프트 다슐라르', attrib='사진 Interfase · Public domain (Wikimedia Commons)', loc='oilrocks', shots=[('ge', PH + 'c11.jpg', 1.0, 1.3, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='배 7척', t2='가라앉혀 만든 기초'), lines=[
      ('땅이 없으니 배 일곱 척을 가라앉혀 기초로 삼았어요.', None, '배 일곱 척')]),
  dict(tag='네프트 다슐라르', attrib='사진 Interfase · Public domain (Wikimedia Commons)', loc='oilrocks', shots=[('ge', PH + 'c10.jpg', 1.0, 1.3, 0.0, 0.0)], bubble=dict(line=0, t1='300km', t2='바다 위 다리·길'), lines=[
      ('그 위로 다리와 길이 300km까지 이어졌어요.', '그 위로 다리와 길이 삼백 킬로미터까지 이어졌어요.', '300km')]),
  dict(tag='네프트 다슐라르', attrib='사진 Interfase · Public domain (Wikimedia Commons)', loc='oilrocks', shots=[('ge', PH + 'c14.jpg', 1.0, 1.35, 0.0, 0.0)], lines=[('한때 5,000명이 이 바다 위에서 일했어요.', '한때 오천 명이 이 바다 위에서 일했어요.', '5,000명')]),
  dict(tag='바쿠', loc='baku', end=True, shots=[('clip', '33899038', 4)], lines=[('석유가 만든 도시 바쿠, 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['바쿠', '아제르바이잔', '도시이야기', '카스피해', '석유', '오일 록스', '네프트 다슐라르', '블랙 시티', '화이트 시티', '플레임 타워', '이체리셰헤르', '처녀의 탑',
        '미크로라이온', '세계에서 가장 낮은 수도', '구글 어스', '도시 구조', '브동산']

# 설명란·글에 쓰는 숫자 출처
SOURCES = [
    ('Wikipedia, Baku — 면적 2,140㎢, 해발 −28m(세계에서 가장 낮은 수도), 인구 2,344,900명(2024), 1191년 시르반샤 궁정 이전, 압셰론 반도 남쪽·바쿠 만', 'https://en.wikipedia.org/wiki/Baku'),
    ('CIA World Factbook, Azerbaijan — 바쿠 해발 −28m, 가장 낮은 수도', 'https://www.cia.gov/the-world-factbook/countries/azerbaijan/'),
    ('Wikipedia, Caspian Sea — 세계 최대 호수, 수면 해발 약 −28m', 'https://en.wikipedia.org/wiki/Caspian_Sea'),
    ('UNESCO, Walled City of Baku with the Shirvanshah\'s Palace and Maiden Tower(2000 등재) — 12세기 성벽, 처녀의 탑 높이 29.5m·벽 두께 5m', 'https://whc.unesco.org/en/list/958/'),
    ('아제르바이잔 에너지부, 석유 산업 발전사 — 1901년 1,100만 톤, 세계 생산의 50% 이상', 'https://minenergy.gov.az/en/neft/neft-senayesinin-inkisaf-tarixi'),
    ('Wikipedia, Black City (Baku) — 정유 공장 집중, 부자들은 채굴·정제가 금지된 시내 중심에 거주, 노벨 형제 1879년 회사 설립', 'https://en.wikipedia.org/wiki/Black_City_(Baku)'),
    ('Wikipedia, Branobel — 로베르트·루드비그 노벨이 바쿠에서 1876년 시작, 1879년 회사 설립', 'https://en.wikipedia.org/wiki/Branobel'),
    ('Azernews — 2차 대전 중 소련 석유의 70~75%를 바쿠가 공급, 에델바이스 작전 목표', 'https://www.azernews.az/nation/131659.html'),
    ('Wikipedia, Baku during World War II — 에델바이스 작전(1942) 목표 바쿠', 'https://en.wikipedia.org/wiki/Baku_during_World_War_II'),
    ('WUF13 Baku, Our Urban Trace — 첫 미크로라이온 1957~58년, 아홉 단지, 단지당 5,000~12,000명, 학교·병원·가게', 'https://wuf13.az/en/our-urban-trace/0250/Industrial-Urban-Expansion-Period-Housing-Transport-and-Infrastructure'),
    ('Presidential Library of Azerbaijan, Baku — 인구 1863년 14,500명, 1913년 214,672명, 1959년 987,200명, 1979년 1,549,800명', 'https://bakucity.preslib.az/en/page/qPf6G5CZ1H'),
    ('president.az — 화이트 시티 착공식, 221ha, 옛 블랙 시티 자리', 'https://president.az/en/articles/view/3937'),
    ('Wikipedia, Baku White City — 221ha, 블랙 시티 재개발', 'https://en.wikipedia.org/wiki/Baku_White_City'),
    ('Wikipedia, Flame Towers — 2012년 완공, 최고 182m, 주거·호텔·사무실', 'https://en.wikipedia.org/wiki/Flame_Towers'),
    ('CNN(2024.11.6) — 네프트 다슐라르, 배 일곱 척을 가라앉혀 기초', 'https://lite.cnn.com/2024/11/06/climate/oil-rocks-neft-daslari-caspian-sea-city/index.html'),
    ('Wikipedia, Neft Daşları — 1949년 석유 발견, 인구 약 2,000명', 'https://en.wikipedia.org/wiki/Neft_Da%C5%9Flar%C4%B1'),
    ('Gizmodo(Spiegel 인용) — 전성기 5,000명, 다리·길 300km', 'https://gizmodo.com/5960793/remembering-neft-dashlari-stalins-utopian-ocean-city-made-from-oil-and-steel'),
    ('Baku Seaside Boulevard Office(bulvar.gov.az) — 1909년 바닷가 공원 대로 조성, 2015년 화이트 시티 구간', 'https://bulvar.gov.az/en/about/history'),
    ('Wikipedia, Heydar Aliyev Center — 자하 하디드 설계, 2012년 개관', 'https://en.wikipedia.org/wiki/Heydar_Aliyev_Center'),
    ('아제르바이잔 외교부, Visa free countries — 한국 2026.7.1~2027.7.1 무비자(1년 3회, 회당 30일)', 'https://mfa.gov.az/en/category/visa/visa-free-countries'),
    ('Wikipedia, Old City (Baku) — 성 안 21.5ha', 'https://en.wikipedia.org/wiki/Old_City_(Baku)'),
    ('호텔스컴바인 항공권 조회(2026) — 인천→바쿠 직항 없음, 1회 경유 약 15~16시간', 'https://www.hotelscombined.co.kr/flight-routes/Incheon-Intl-ICN/Azerbaijan-AZ0.ksp'),
]
