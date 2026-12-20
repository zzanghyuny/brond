import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.012 바르셀로나 — 새 형식(2026.12.18 Paul): 질문 하나를 들고 한 동네를 걷는다.
질문: 바르셀로나 블록은 왜 모서리가 잘려 있을까?
  답 1(에이샴플라): 1859년 세르다 계획 — 모든 블록 모서리를 45도로 잘라 마차·증기 탈것이 돌고 멀리 보이게
  답 2(옛 성벽 안): 2㎢ 남짓 성벽 안 도시, 1854년 콜레라 6,419명 — 모든 집에 햇빛과 바람(두 면만 짓고 가운데 정원)
  답 3(산안토니): 계획은 깨지고 모서리는 차가 차지 → 슈퍼블록, 차를 빼자 모서리가 광장으로
  반전: 살기 좋아지자 월세 10년 새 68% — 관광 아파트 10,101곳 면허 2028년 11월 종료
  처음 자리로: 팔각형 블록 → 한국 건축법 '가각정리'(건축법 시행령 31조)
"""
PH = '/home/claude/media/photos_bc/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_bc/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
AF = ' · Public domain(AFCEC)' + WC
MM = (2.08, 41.34, 2.23, 41.44)
STOPS = [('pgracia', '에이샴플라'), ('oldcity', '옛 성벽 안'), ('santantoni', '산안토니')]
Q0 = '질문  바르셀로나 블록은 왜 모서리가 잘려 있을까'
Q1 = '답 1  마차와 기차가 도는 길'
Q2 = '질문 2  왜 도시를 이렇게까지 열었을까'
Q3 = '질문 3  그 계획은 지켜졌을까'
Q4 = '반전  살기 좋아지자 생긴 일'
Q5 = '다시 처음 자리'

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='모서리',
    story=['바르셀로나 블록은 왜 모서리가 잘려 있을까?',
           '→ 답 1: 1859년 세르다 계획 — 모든 블록 모서리를 45도로 잘라, 마차와 증기 탈것이 크게 돌고 멀리 내다보게 → 그런데 길은 왜 이렇게 넓고 블록은 클까?',
           '→ 답 2: 2㎢ 남짓 성벽 안에 갇힌 도시, 1854년 콜레라로 6,419명 숨짐 — 세르다는 모든 집에 햇빛과 바람이 들게(두 면만 짓고 가운데는 정원) → 그 계획은 지켜졌을까?',
           '→ 답 3: 땅 주인들이 네 면을 다 짓고, 잘린 모서리는 자동차가 차지 — 2016년부터 슈퍼블록, 차를 빼자 모서리가 광장이 된다',
           '→ 반전: 살기 좋아지자 월세가 10년 새 68% — 관광 아파트 10,101곳 면허를 2028년 11월에 끝낸다',
           '답: 모서리는 150년 전 마차와 햇빛을 위해 자른 것, 바르셀로나는 그 선을 지우지 않고 쓰임새를 바꿔 고쳐 쓴다 — 한국 건축법에도 모퉁이를 잘라 짓는 가각정리가 있다'],
    no=12, city='바르셀로나', country='스페인', slug='barcelona', key='bc', series_id='CITY-012-BARCELONA',
    title='바르셀로나 블록은 왜 모서리가 잘려 있을까', subtitle='바르셀로나 블록을 걸으며 찾은 세 겹의 답',
    yt_title='바르셀로나 블록은 왜 모서리가 잘려 있을까 | 바르셀로나(스페인) · 세계 도시 이야기',
    title_options=['바르셀로나 블록은 왜 모서리가 잘려 있을까 (추천)', '하늘에서 본 팔각형 도시의 비밀', '콜레라가 만든 바르셀로나 바둑판',
                   '차를 위해 자른 모서리가 광장이 되기까지', '우리 동네 모퉁이 건물도 비스듬한 이유'],
    shorts={'S1': ('바르셀로나 블록', '모서리를 자른 이유'), 'S2': ('콜레라가 만든', '바둑판 도시'), 'S3': ('차를 뺐더니', '모서리가 광장으로')},
    shorts_title={'S1': '바르셀로나 블록은 왜 모서리가 잘려 있을까 | 바르셀로나(스페인) · 세계 도시 이야기',
                  'S2': '콜레라가 만든 바르셀로나 바둑판 | 바르셀로나(스페인) · 세계 도시 이야기',
                  'S3': '차를 뺐더니 모서리가 광장이 됐다 | 바르셀로나(스페인) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_bc/', geo='/home/claude/brond/scripts/dosi/ep12b-barcelona/geo.json',
    work='/home/claude/work/ep12n/', center=(2.165, 41.39),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'barcelona-corner-youtube', 'S1': 'barcelona-corner-shorts-1', 'S2': 'barcelona-corner-shorts-2', 'S3': 'barcelona-corner-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(AFCEC 기록사진 · Cataleirxs CC BY-SA 4.0)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/barcelona-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'Juli Vintró i Casallachs(1909년쯤), 「Muralla de les Drassanes」 · Public domain(AFCEC) · Wikimedia Commons',
                   'Màrius Aguirre i Serrat-Calvó, 발메스 거리 증기기차(1888~1910) · Public domain(AFCEC) · Wikimedia Commons',
                   'Ildefons Cerdà(1859), 바르셀로나 확장 계획 지도 · Public domain(BnF) · Wikimedia Commons',
                   'Cataleirxs(2023), 산안토니 슈퍼블록 · 콘셀 데 센트 녹색 거리 · CC BY-SA 4.0 · Wikimedia Commons'],
    yt_intro='하늘에서 바르셀로나를 보면 블록마다 네 모서리가 잘려 있어요. 땅이 귀한 도시에서 왜 모서리를 잘라 냈을까요? 바둑판 한가운데 에이샴플라에서 옛 성벽 안 골목, 슈퍼블록이 생긴 산안토니까지 걸으며 답을 세 겹으로 찾아봤어요 — 마차와 기차가 도는 길, 콜레라를 이기려던 햇빛과 바람, 그리고 차를 빼고 광장이 된 모서리.',
    shorts_desc={'S1': '바르셀로나 에이샴플라의 블록은 모든 모서리가 45도로 잘려 있어요. 1859년 일데폰스 세르다의 계획이에요. 모퉁이에서 마차와 증기 탈것이 크게 돌고 멀리 내다볼 수 있게요.\n출처: Wikipedia 「Cerdà Plan」, Geography Fieldwork 「The Eixample」',
                 'S2': '1850년대 바르셀로나는 2㎢ 남짓한 성벽 안에 갇혀 있었고, 1854년 콜레라로 6,419명이 숨졌어요. 세르다는 모든 집에 햇빛과 바람이 들도록 길을 넓히고, 블록은 두 면만 지어 가운데를 정원으로 비우려 했어요.\n출처: Wikipedia 「Cerdà Plan」, 바르셀로나대학교',
                 'S3': '세르다의 계획과 달리 블록은 네 면이 다 채워졌고, 잘린 모서리는 자동차 차지가 됐어요. 바르셀로나는 2016년부터 블록 아홉 개를 묶어 안쪽 길에서 차를 빼는 슈퍼블록을 만들고 있어요. 모서리가 광장이 돼요.\n출처: WHO, 바르셀로나시 Superilles'},
    thumbs=dict(LONG=dict(img=CM + 'pxf_3143890.jpg', cx=0.5, lines=['바르셀로나 블록은', '왜 모서리가', '잘려 있을까'], sub='모든 모서리를 ', accent='45° 컷', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'c06_balmes_train.jpg', cx=0.5, lines=['마차와 기차를 위해', '자른', '모서리'], sub='1859년 ', accent='세르다 계획', credit='사진 1888~1910 · Public domain(AFCEC)'),
                LONG_C=dict(img=CM + 'c10_santantoni.jpg', cx=0.5, lines=['차를 뺐더니', '모서리가', '광장이 됐다'], sub='2016년부터 ', accent='슈퍼블록', credit='사진 Cataleirxs · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=CM + 'pxf_3143890.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='45°', small='모든 블록 모서리를 자른 각도'),
                S2=dict(kind='photo', img=FITS + 'c01_wall1909.jpg', credit='사진 1909년쯤 · Public domain(AFCEC)', cx=0.5, cy=0.5, big='6,419명', small='1854년 콜레라 사망자'),
                S3=dict(kind='photo', img=FITS + 'c10_santantoni.jpg', credit='사진 Cataleirxs · CC BY-SA 4.0', cx=0.5, cy=0.5, big='광장', small='차를 뺀 모서리')),
)

ARRIVE = ('anim', 'map', dict(bounds=(2.13, 41.37, 2.20, 41.405), city_land=True,
    markers=[dict(p='pgracia', label='에이샴플라', at=0, d=0.2, color='brass', r=8, off=(1, -0.9), lcolor='brass', size=28),
             dict(p='oldcity', label='옛 성벽 안', at=1, d=0.2, color='ink', r=7, off=(1, 0.9), lcolor='ink', size=26),
             dict(p='santantoni', label='산안토니', at=1, d=0.6, color='ink', r=7, off=(-1, 0.9), anchor='rm', lcolor='ink', size=26)],
    texts=[dict(s='지중해', p=(2.195, 41.374), at=0, size=26, color='soft', alpha=0.8)],
    side=dict(title=('바르셀로나', 0), big=('세 동네', 0), sub=('에이샴플라 → 옛 성벽 안 → 산안토니', 1))))

LONG = [
  dict(chap=Q0, loc='pgracia', title=True, attrib=PEX, shots=[('clip', '3143890', 3), ('clip', '3143827', 8)], lines=[
    ('하늘에서 바르셀로나를 보면, 블록마다 네 모서리가 잘려 있어요.', None),
    ('네모가 아니라, 팔각형이 끝없이 이어지죠.', None)]),
  dict(chap=Q0, loc='pgracia', attrib=PEX, shots=[('clip', '3143824', 1)], lines=[
    ('땅 한 뼘이 귀한 도시에서, 왜 블록마다 모서리를 잘라 냈을까요?', None)]),
  dict(chap=Q0, loc='barcelona', attrib=OSM, note=SELF, shots=[ARRIVE], lines=[
    ('답을 찾아 바둑판 한가운데에서 시작해, 바닷가 옛 성벽 안을 지나, 산안토니까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='pgracia', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm2_eixample.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 에이샴플라, 확장 지구라는 뜻의 동네예요.', None),
    ('길은 모두 자로 그은 듯 곧게 뻗어 있어요.', None)]),
  dict(chap=Q1, loc='pgracia', attrib=PEX, shots=[('clip', '37277254', 2)], lines=[
    ('모퉁이에 서 보면, 건물 벽이 비스듬히 잘려 있어요.', None),
    ('가우디의 카사 밀라도 이 잘린 모서리 위에 서 있죠.', None)]),
  dict(chap=Q1, loc='pgracia', attrib='브동산 자체 제작 도식', note='Wikipedia 「Cerdà Plan」 · Geography Fieldwork 「The Eixample」', shots=[('anim', 'block', dict(mode='cut', at=[0, 0, 1],
        side=dict(title=('1859년 세르다 계획', 0), big=('45°', 0), sub=('모든 블록의 네 모서리', 0), sub2=('마차와 증기 탈것이 크게 돌도록', 1))))], lines=[
    ('1859년 일데폰스 세르다가 그린 계획은, 모든 블록의 네 모서리를 45도로 잘랐어요.', '천팔백오십구년 일데폰스 세르다가 그린 계획은, 모든 블록의 네 모서리를 사십오도로 잘랐어요.'),
    ('모퉁이에서 마차와 증기 탈것이 크게 돌고, 멀리 내다볼 수 있게요. 이게 첫 번째 답이에요.', None)]),
  dict(chap=Q1, loc='pgracia', attrib='발메스 거리를 지나는 증기기차(1888~1910) · 사진 Màrius Aguirre' + AF, shots=[('ge', FIT + 'c06_balmes_train.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='1900년 무렵', t2='길 위를 달린 증기기차'), lines=[
    ('실제로 1900년 무렵엔 증기기차가 이 길 한가운데를 달렸어요.', '실제로 천구백년 무렵엔 증기기차가 이 길 한가운데를 달렸어요.')]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='pgracia', attrib=PEX, shots=[('clip', '20073241', 6)], caption=dict(line=0, t1='20m', t2='에이샴플라의 길 폭'), lines=[
    ('그런데 모서리만이 아니에요. 길은 20m로 넓고, 블록은 한 변이 113m로 큼직해요.', '그런데 모서리만이 아니에요. 길은 이십 미터로 넓고, 블록은 한 변이 백십삼 미터로 큼직해요.'),
    ('왜 도시를 이렇게까지 넓게 열어 놓았을까요?', None)]),
  dict(chap=Q2, loc='oldcity', here=1, mm=True, attrib=MBA, shots=[('ge', MB + 'm4_oldcity.jpg', 1.3, 1.0, 0.1, 0.0)], lines=[
    ('답은 바닷가 쪽, 옛 성벽 안 도시에 있어요.', None)]),
  dict(chap=Q2, loc='oldcity', attrib=PEX, shots=[('clip', '28115463', 1), ('clip', '28115460', 0)], caption=dict(line=0, t1='약 2㎢', t2='성벽 안 도시'), lines=[
    ('1850년대까지 바르셀로나 사람들은, 2㎢ 남짓한 성벽 안에 빽빽이 살았어요.', '천팔백오십년대까지 바르셀로나 사람들은, 이 제곱킬로미터 남짓한 성벽 안에 빽빽이 살았어요.'),
    ('여의도보다도 작은 땅이에요.', None)]),
  dict(chap=Q2, loc='oldcity', attrib='1909년쯤 남은 성벽 · 사진 Juli Vintró' + AF, shots=[('ge', FIT + 'c01_wall1909.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=1, t1='6,419명', t2='1854년 콜레라 사망'), lines=[
    ('햇빛도 바람도 들지 않는 골목에서, 병이 돌았어요.', None),
    ('1854년 콜레라로만 6,419명이 숨졌죠.', '천팔백오십사년 콜레라로만 육천사백십구 명이 숨졌죠.')]),
  dict(chap=Q2, loc='oldcity', attrib=PEX, shots=[('clip', '19699325', 0)], caption=dict(line=0, t1='23년', t2='가난한 노동자의 기대 수명'), lines=[
    ('그때 가난한 노동자의 기대 수명은 23년이었다고 해요.', '그때 가난한 노동자의 기대 수명은 이십삼 년이었다고 해요.')]),
  dict(chap=Q2, loc='pgracia', attrib='브동산 자체 제작 도식', note='바르셀로나대학교 「The Cerdà Plan」 · Wikipedia 「Cerdà Plan」', shots=[('anim', 'block', dict(mode='garden', sun=True, at=[0, 9, 1],
        side=dict(title=('세르다의 처방', 0), big=('햇빛과 바람', 0), sub=('블록은 두 면만 짓고', 1), sub2=('가운데는 정원으로', 1))))], lines=[
    ('그래서 세르다는 성벽을 허문 들판에, 모든 집에 햇빛과 바람이 드는 도시를 그렸어요.', None),
    ('블록은 두 면만 짓고 가운데는 정원으로 비우고, 길은 하루 내내 햇빛이 들게 놓았죠. 이게 두 번째 답이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='pgracia', attrib=PEX, shots=[('clip', '3143825', 2)], lines=[
    ('그런데 이 계획은 지켜졌을까요?', None)]),
  dict(chap=Q3, loc='pgracia', attrib='브동산 자체 제작 도식', shots=[('anim', 'block', dict(mode='garden', at=[0, 0],
        side=dict(title=('실제로는', 0), big=('네 면', 0), sub=('안뜰까지 건물로', 1))))], lines=[
    ('땅 주인들은 네 면을 모두 짓고, 안뜰까지 채워 버렸어요.', None),
    ('그리고 잘라 낸 모서리는, 늘어난 자동차가 차지했죠.', None)]),
  dict(chap=Q3, loc='pgracia', attrib=PEX, shots=[('clip', '29219077', 2)], lines=[
    ('마차를 위해 연 모퉁이가, 이번엔 차들의 교차로가 된 거예요.', None)]),
  dict(chap=Q3, loc='santantoni', here=2, mm=True, attrib=MBA, shots=[('ge', MB + 'm5_santantoni.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('그래서 마지막으로, 산안토니로 가 봤어요.', None)]),
  dict(chap=Q3, loc='santantoni', attrib='산안토니 슈퍼블록(2023) · 사진 Cataleirxs · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c10_santantoni.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='2016년부터', t2='슈퍼블록'), lines=[
    ('바르셀로나는 2016년부터, 블록 아홉 개를 하나로 묶는 슈퍼블록을 만들고 있어요.', '바르셀로나는 이천십육년부터, 블록 아홉 개를 하나로 묶는 슈퍼블록을 만들고 있어요.')]),
  dict(chap=Q3, loc='santantoni', attrib='브동산 자체 제작 도식', note='WHO · 바르셀로나시 「Superilla Barcelona」', shots=[('anim', 'block', dict(mode='super', at=[0, 1],
        side=dict(title=('슈퍼블록', 0), big=('3×3', 0), sub=('차는 바깥 길로만', 0), sub2=('안쪽 교차로는 광장으로', 1))))], lines=[
    ('차는 바깥 길로만 다니고, 안쪽 길은 나무와 벤치가 놓인 거리가 돼요.', None),
    ('차를 위해 잘랐던 모서리가, 이제 사람이 머무는 광장이 되는 거죠. 이게 세 번째 답이에요.', None)]),
  dict(chap=Q3, loc='consell', attrib='콘셀 데 센트 녹색 거리(2023) · 사진 Cataleirxs · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c08_consell_cent.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='21곳', t2='교차로 광장(2030년까지)'), lines=[
    ('에이샴플라엔 2030년까지, 이런 녹색 거리 21개와 교차로 광장 21곳을 만들 계획이에요.', '에이샴플라엔 이천삼십년까지, 이런 녹색 거리 스물한 개와 교차로 광장 스물한 곳을 만들 계획이에요.')]),
  # 반전
  dict(chap=Q4, loc='barcelona', attrib=PEX, shots=[('clip', '1088376', 3)], caption=dict(line=1, t1='68%', t2='10년 새 오른 월세'), lines=[
    ('그런데 반전이 있어요. 거리가 살기 좋아질수록, 사람들이 몰려들었어요.', None),
    ('10년 새 월세가 68%나 올랐죠.', '십 년 새 월세가 육십팔 퍼센트나 올랐죠.')]),
  dict(chap=Q4, loc='barcelona', attrib=PEX, shots=[('clip', '30131915', 3)], caption=dict(line=0, t1='10,101곳', t2='2028년 11월 면허 종료'), lines=[
    ('시는 결국 관광객용 아파트 1만 101곳의 면허를, 2028년 11월에 끝내기로 했어요.', '시는 결국 관광객용 아파트 만 백 곳의 면허를, 이천이십팔년 십일월에 끝내기로 했어요.'),
    ('사람을 위해 고친 거리에, 정작 사람이 살 수 있어야 하니까요.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='pgracia', attrib=PEX, shots=[('clip', '3143901', 3)], lines=[
    ('다시 하늘에서 본 그 팔각형이에요.', None),
    ('모서리는 150년 전, 마차가 돌고 햇빛과 바람이 들게 하려고 자른 거였어요.', '모서리는 백오십 년 전, 마차가 돌고 햇빛과 바람이 들게 하려고 자른 거였어요.'),
    ('바르셀로나는 그 선을 지우지 않고, 쓰임새를 바꿔 가며 고쳐 쓰고 있어요.', None)]),
  dict(chap=Q5, loc='barcelona', attrib=PEX, note='건축법 시행령 제31조(건축선)', shots=[('clip', '28663640', 2)], lines=[
    ('우리 건축법에도 비슷한 규칙이 있어요. 폭 8m가 안 되는 길 모퉁이에선, 건물을 모서리에서 2~4m 물러나 짓게 하죠.', '우리 건축법에도 비슷한 규칙이 있어요. 폭 팔 미터가 안 되는 길 모퉁이에선, 건물을 모서리에서 이에서 사 미터 물러나 짓게 하죠.'),
    ('가각정리라고 불러요. 우리 동네 모퉁이 건물이 비스듬한 이유예요.', None)]),
  dict(chap=Q5, loc='barcelona', end=True, attrib=PEX, shots=[('clip', '40445601', 10)], lines=[
    ('다음 편은 뉴욕. 맨해튼 빌딩은 왜 웨딩케이크처럼 계단 모양일까요?', None)]),
]

S1 = [
  dict(tag='하늘에서 본 바르셀로나', loc='pgracia', shots=[('clip', '3143890', 3)], lines=[
      ('바르셀로나 블록은 모서리가 모두 잘려 있어요.', None, '잘려')]),
  dict(tag='에이샴플라', loc='pgracia', shots=[('clip', '37277254', 2)], lines=[
      ('땅이 귀한 도시에서, 왜 모서리를 잘랐을까요?', None, '모서리')]),
  dict(tag='1859년 세르다 계획', loc='pgracia', shots=[('anim', 'block', dict(mode='cut', at=[0, 0, 0], side=dict(title=('세르다 계획', 0), big=('45°', 0))))], lines=[
      ('1859년 세르다가 모든 블록 모서리를 45도로 잘랐어요.', '천팔백오십구년 세르다가 모든 블록 모서리를 사십오도로 잘랐어요.', '45도')]),
  dict(tag='1888~1910', attrib='Public domain(AFCEC)', loc='balmes', shots=[('ge', FITS + 'c06_balmes_train.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='마차·기차가', t2='크게 돌도록'), lines=[
      ('마차와 증기기차가 모퉁이를 크게 돌고, 멀리 보이게요.', None, '마차')]),
  dict(tag='바르셀로나', loc='pgracia', end=True, shots=[('clip', '20073241', 6)], lines=[('그런데 길은 왜 이렇게 넓을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='옛 성벽 안', loc='oldcity', shots=[('clip', '28115463', 1)], lines=[
      ('1850년대 바르셀로나는 2㎢ 남짓한 성벽 안에 갇혀 있었어요.', '천팔백오십년대 바르셀로나는 이 제곱킬로미터 남짓한 성벽 안에 갇혀 있었어요.', '2㎢')]),
  dict(tag='1854년 콜레라', attrib='Public domain(AFCEC)', loc='oldcity', shots=[('ge', FITS + 'c01_wall1909.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1854년 콜레라로만 6,419명이 숨졌죠.', '천팔백오십사년 콜레라로만 육천사백십구 명이 숨졌죠.', '6,419명')]),
  dict(tag='햇빛과 바람', loc='pgracia', shots=[('anim', 'block', dict(mode='garden', sun=True, at=[0, 9, 0], side=dict(title=('세르다의 처방', 0), big=('두 면만', 0))))], lines=[
      ('그래서 세르다는 블록 두 면만 짓고, 가운데는 정원으로 비웠어요.', None, '정원')]),
  dict(tag='넓은 길', loc='pgracia', shots=[('clip', '20073241', 4)], sticker=dict(line=0, delay=0.8, t1='모든 집에', t2='햇빛과 바람'), lines=[
      ('모든 집에 햇빛과 바람이 들게 하려고요.', None, '햇빛')]),
  dict(tag='바르셀로나', loc='pgracia', end=True, shots=[('clip', '3143825', 2)], lines=[('그 계획은 지켜졌을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='에이샴플라 교차로', loc='pgracia', shots=[('clip', '29219077', 2)], lines=[
      ('바르셀로나의 잘린 모서리는, 결국 자동차 차지가 됐어요.', None, '자동차')]),
  dict(tag='2016년부터', attrib='CC BY-SA 4.0 · Cataleirxs', loc='santantoni', shots=[('ge', FITS + 'c10_santantoni.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('그래서 블록 아홉 개를 묶는 슈퍼블록을 만들었어요.', None, '슈퍼블록')]),
  dict(tag='슈퍼블록', loc='santantoni', shots=[('anim', 'block', dict(mode='super', at=[0, 0], side=dict(title=('슈퍼블록', 0), big=('3×3', 0))))], lines=[
      ('차는 바깥 길로만, 안쪽 길은 사람에게요.', None, '사람')]),
  dict(tag='모서리가 광장으로', attrib='CC BY-SA 4.0 · Cataleirxs', loc='consell', shots=[('ge', FITS + 'c08_consell_cent.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='차를 위한 모서리가', t2='사람의 광장으로'), lines=[
      ('차를 위해 자른 모서리가, 광장이 됐어요.', None, '광장')]),
  dict(tag='바르셀로나', loc='pgracia', end=True, shots=[('clip', '3143901', 3)], lines=[('그런데 반전이 있어요. 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['바르셀로나', '에이샴플라', '세르다', '바르셀로나 블록', '슈퍼블록', '세계 도시 이야기', '도시의 비밀', '도시계획', '가각정리',
        '스페인 여행', '도시이야기', '브동산']

SOURCES = [
    ('Wikipedia 「Cerdà Plan」 — 블록 113.3m·길 20m, 45도 모서리(시야·탈것이 돌기 쉽게), 두 면만 건축, 1854년 콜레라 6,419명, 성벽 안 약 2㎢, 기대 수명(부자 36년·노동자 23년), 모든 면에 햇빛이 들게', 'https://en.wikipedia.org/wiki/Cerd%C3%A0_Plan'),
    ('바르셀로나대학교 「The Cerdà Plan」 — 1859년 승인, 두 면 건물과 가운데 정원', 'https://www.ub.edu/visitavirtual/visitavirtualEH/index.php/en/get-to-know-the-university-of-barcelona/the-city-in-the-nineteenth-century/the-eixample-and-the-historic-building/399-the-cerda-plan'),
    ('바르셀로나대학교 「The old city and the walls」 — 성벽 철거 1854~1856', 'https://www.ub.edu/visitavirtual/visitavirtualEH/index.php/en/get-to-know-the-university-of-barcelona/the-city-in-the-nineteenth-century/the-old-city-and-the-walls'),
    ('Geography Fieldwork 「The Eixample」 — 45도 모서리(차플란)는 탈것이 쉽게 돌도록', 'https://geographyfieldwork.com/Eixample.htm'),
    ('바르셀로나시 BCN Metròpolis 「Petits paradisos」 — 네 면 건축 허용, 안뜰이 채워짐', 'https://www.barcelona.cat/bcnmetropolis/2007-2017/en/calaixera/reports/petits-paradisos-jardins-ocults-als-interiors-dilla-de-leixample/'),
    ('WHO — 2016년 첫 슈퍼블록, 산안토니 슈퍼블록', 'https://www.who.int/news-room/feature-stories/detail/barcelona-using-urban-design-to-improve-urban-health'),
    ('바르셀로나시 「Turning Barcelona into a big superblock」 — 녹색 거리 21개·교차로 광장 21곳', 'https://ajuntament.barcelona.cat/dretssocials/en/noticia/1005852'),
    ('바르셀로나시 Superilles — 2030년까지 녹색 거리 21개·광장 21곳', 'https://ajuntament.barcelona.cat/superilles/en/noticia/1144357'),
    ('Irish Times·Reuters(2024.6.22) — 관광 아파트 10,101곳 면허 2028년 11월 종료, 10년 새 월세 68% 상승', 'https://www.irishtimes.com/world/europe/2024/06/22/barcelona-to-ban-apartment-rentals-to-tourists-by-2028-in-bid-to-tackle-soaring-housing-costs'),
    ('건축법 시행령 제31조(건축선) — 너비 8m 미만 도로 모퉁이 대지의 건축선 가각 후퇴(2~4m)', 'https://www.law.go.kr/법령/건축법시행령'),
    ('마이다스캐드 건축법 해설 — 가각정리는 교통 흐름을 원활하게 하려 교차하는 도로 모퉁이를 잘라내는 것', 'https://www.midascad.com/cad_archive/buildinglaws-1'),
    ('여의도 면적 약 2.9㎢ 비교는 브동산 계산', 'https://www.ydp.go.kr'),
]
