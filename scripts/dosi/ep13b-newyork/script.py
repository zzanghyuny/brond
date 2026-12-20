import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.013 뉴욕 — 새 형식(2026.12.18 Paul): 질문 하나를 들고 한 동네를 걷는다.
질문: 맨해튼 빌딩은 왜 웨딩케이크처럼 계단 모양일까?
  답 1(미드타운): 1916년 조닝 — 높아질수록 길에서 물러나고, 땅의 1/4 위로만 탑
  답 2(로어 맨해튼): 1915년 에퀴터블 빌딩(약 164m) 그림자가 약 2.8ha — 햇빛을 가린 빌딩 하나
  답 3(억만장자의 거리): 1961년 계단 대신 바닥 면적 제한 + 광장 보너스, 남은 하늘(공중권)을 사서 435m 연필 빌딩
  반전: 그림자가 돌아왔다 — 센트럴파크 안으로 약 1.2km
  처음 자리로: 엠파이어 스테이트 → 한국 건축법 시행령 86조 정북 일조 사선(10m까지 1.5m, 그 위 높이의 1/2)
"""
PH = '/home/claude/media/photos_ny/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_ny/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (-74.03, 40.70, -73.93, 40.80)
STOPS = [('esb', '미드타운'), ('equitable', '로어 맨해튼'), ('w57', '억만장자의 거리')]
Q0 = '질문  맨해튼 빌딩은 왜 웨딩케이크처럼 계단 모양일까'
Q1 = '답 1  1916년 높이 규칙'
Q2 = '질문 2  왜 이런 규칙을 만들었을까'
Q3 = '질문 3  요즘 빌딩은 왜 계단이 아닐까'
Q4 = '반전  그림자가 돌아왔다'
Q5 = '다시 처음 자리'

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='계단',
    story=['맨해튼 빌딩은 왜 웨딩케이크처럼 계단 모양일까?',
           '→ 답 1: 1916년 미국 첫 도시 전체 조닝 — 높아질수록 길에서 물러나고, 땅의 1/4 위로만 탑 → 왜 이런 규칙을 만들었을까?',
           '→ 답 2: 1915년 에퀴터블 빌딩(약 164m)의 그림자가 약 2.8ha — 햇빛을 가린 빌딩 하나가 규칙을 낳았다 → 그럼 요즘 빌딩은 왜 계단이 아닐까?',
           '→ 답 3: 1961년 계단 대신 바닥 면적을 제한, 광장을 내주면 더 높이 — 이웃의 남은 하늘(공중권)을 사서 435m 연필 빌딩',
           '→ 반전: 100년 전 몰아낸 그림자가 돌아왔다 — 센트럴파크 안으로 약 1.2km',
           '답: 계단은 거리에 햇빛을 남기려는 규칙이 깎아 낸 모양 — 한국에도 북쪽 이웃의 햇빛을 지키는 사선 규칙이 있어 빌라 윗층이 깎인다'],
    no=13, city='뉴욕', country='미국', slug='newyork', key='ny', series_id='CITY-013-NEWYORK',
    title='맨해튼 빌딩은 왜 웨딩케이크처럼 계단 모양일까', subtitle='맨해튼을 걸으며 찾은 세 겹의 답',
    yt_title='맨해튼 빌딩은 왜 웨딩케이크처럼 계단 모양일까 | 뉴욕(미국) · 세계 도시 이야기',
    title_options=['맨해튼 빌딩은 왜 웨딩케이크처럼 계단 모양일까 (추천)', '빌딩 하나의 그림자가 바꾼 뉴욕', '뉴욕은 하늘을 사고판다',
                   '엠파이어 스테이트 빌딩이 계단인 이유', '우리 동네 빌라 윗층이 깎인 이유, 뉴욕에서 왔다'],
    shorts={'S1': ('맨해튼 빌딩은 왜', '계단 모양일까'), 'S2': ('빌딩 하나의 그림자가', '바꾼 뉴욕'), 'S3': ('남은 하늘을 사서', '쌓은 연필 빌딩')},
    shorts_title={'S1': '맨해튼 빌딩은 왜 웨딩케이크처럼 계단 모양일까 | 뉴욕(미국) · 세계 도시 이야기',
                  'S2': '빌딩 하나의 그림자가 뉴욕을 바꿨다 | 뉴욕(미국) · 세계 도시 이야기',
                  'S3': '남은 하늘을 사서 쌓은 435m 연필 빌딩 | 뉴욕(미국) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_ny/', geo='/home/claude/brond/scripts/dosi/ep13b-newyork/geo.json',
    work='/home/claude/work/ep13n/', center=(-73.97, 40.76),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'newyork-setback-youtube', 'S1': 'newyork-setback-shorts-1', 'S2': 'newyork-setback-shorts-2', 'S3': 'newyork-setback-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(미국 의회도서관·NARA 기록사진 · Percival Kestreltail CC BY-SA 4.0)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/newyork-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   '에퀴터블 빌딩(1915) · Public domain(미국 의회도서관) · Wikimedia Commons',
                   'Commission on Building Districts(1916), 「Examples of set back zoning」 · Public domain · Wikimedia Commons',
                   'Lewis Hine(1930~1931), 엠파이어 스테이트 빌딩 공사 · Public domain(NARA) · Wikimedia Commons',
                   'Irving Underhill(1913), 울워스 빌딩에서 본 뉴욕 · Public domain · Wikimedia Commons',
                   'Percival Kestreltail(2023), 「111 West 57th Street from Top of the Rock」 · CC BY-SA 4.0 · Wikimedia Commons'],
    yt_intro='맨해튼의 오래된 빌딩들은 위로 갈수록 층층이 좁아져요. 땅값 비싼 섬에서 왜 아깝게 윗층을 깎아 냈을까요? 미드타운의 엠파이어 스테이트 빌딩에서 로어 맨해튼, 센트럴파크 남쪽 억만장자의 거리까지 걸으며 답을 세 겹으로 찾아봤어요 — 1916년 높이 규칙, 햇빛을 가린 빌딩 하나, 그리고 광장 보너스와 하늘을 사고파는 연필 빌딩.',
    shorts_desc={'S1': '엠파이어 스테이트 빌딩처럼 맨해튼의 옛 빌딩은 위로 갈수록 계단처럼 좁아져요. 1916년 뉴욕이 미국 처음으로 도시 전체에 만든 조닝이, 높아질수록 길에서 물러나고 땅의 4분의 1 위로만 탑을 올리게 했거든요.\n출처: Wikipedia 「1916 Zoning Resolution」, AIA New York',
                 'S2': '1915년 로어 맨해튼에 선 에퀴터블 빌딩(약 164m)은 약 7에이커(2.8ha)를 그늘로 덮었어요. 이 그림자가 이듬해 1916년 뉴욕의 첫 조닝을 끌어냈죠.\n출처: AIA New York 「100 Years of Zoning」, Structurae',
                 'S3': '1961년 뉴욕은 계단 규칙 대신 바닥 면적을 제한하고, 광장을 내주면 더 높이 짓게 했어요. 이웃 건물이 쓰지 않은 바닥 면적(공중권)을 사서 위로 쌓은 435m 연필 빌딩도 생겼죠. 그 그림자가 센트럴파크 안으로 약 1.2km까지 뻗어요.\n출처: NYC 도시계획국(POPS), CTBUH, Dezeen(2015)'},
    thumbs=dict(LONG=dict(img=CM + 'pxf_5828446.jpg', cx=0.5, lines=['맨해튼 빌딩은', '왜 계단', '모양일까'], sub='1916년 ', accent='높이 규칙', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'c02_equitable1915.jpg', cx=0.5, lines=['빌딩 하나의', '그림자가', '뉴욕을 바꿨다'], sub='그늘 ', accent='2.8ha', credit='사진 1915년 · Public domain(미국 의회도서관)'),
                LONG_C=dict(img=CM + 'pxf_5827628.jpg', cx=0.5, lines=['하늘을 사서', '쌓은', '연필 빌딩'], sub='높이 ', accent='435m', credit='영상 Pexels'),
                S1=dict(kind='photo', img=CM + 'pxf_5828446.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='1916', small='계단을 만든 해'),
                S2=dict(kind='photo', img=FITS + 'c02_equitable1915.jpg', credit='사진 1915년 · Public domain(미국 의회도서관)', cx=0.5, cy=0.5, big='2.8ha', small='빌딩 하나의 그늘'),
                S3=dict(kind='photo', img=CM + 'pxf_5827628.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='435m', small='하늘을 사서 쌓은 빌딩')),
)

ARRIVE = ('anim', 'map', dict(bounds=(-74.035, 40.695, -73.94, 40.79), city_land=True,
    markers=[dict(p='esb', label='미드타운', at=0, d=0.2, color='brass', r=8, off=(1, 0), lcolor='brass', size=28),
             dict(p='equitable', label='로어 맨해튼', at=0, d=0.8, color='ink', r=7, off=(1, 0), lcolor='ink', size=26),
             dict(p='w57', label='억만장자의 거리', at=0, d=1.4, color='ink', r=7, off=(1, 0), lcolor='ink', size=26)],
    texts=[dict(s='센트럴파크', p=(-73.962, 40.782), at=0, size=24, color='soft', alpha=0.85), dict(s='허드슨강', p=(-74.022, 40.745), at=0, size=24, color='soft', alpha=0.7)],
    side=dict(title=('맨해튼', 0), big=('세 곳', 0), sub=('미드타운 → 로어 맨해튼 → 57번가', 0))))

LONG = [
  dict(chap=Q0, loc='esb', title=True, attrib=PEX, shots=[('clip', '5825791', 2), ('clip', '39542621', 1)], lines=[
    ('맨해튼의 오래된 빌딩들은, 위로 갈수록 층층이 좁아져요.', None),
    ('엠파이어 스테이트 빌딩도 웨딩케이크처럼 계단 모양이죠.', None)]),
  dict(chap=Q0, loc='esb', attrib=PEX, shots=[('clip', '39575162', 1)], lines=[
    ('땅값 비싼 섬에서, 왜 아깝게 윗층을 깎아 냈을까요?', None)]),
  dict(chap=Q0, loc='newyork', attrib=OSM, note=SELF, shots=[ARRIVE], lines=[
    ('답을 찾아 미드타운에서 시작해, 섬 남쪽 끝 로어 맨해튼을 지나, 센트럴파크 남쪽까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='esb', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm3_midtown.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 미드타운, 엠파이어 스테이트 빌딩 앞이에요.', None),
    ('빌딩 허리를 올려다보면, 몇 층마다 한 번씩 안쪽으로 물러나 있어요.', None)]),
  dict(chap=Q1, loc='esb', attrib='엠파이어 스테이트 빌딩 공사(1930) · 사진 Lewis Hine · Public domain(NARA)' + WC, shots=[('ge', FIT + 'c05_hine_esb.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='1931년', t2='엠파이어 스테이트 완공'), lines=[
    ('1931년에 완공된 이 빌딩은, 처음부터 계단 모양으로 설계됐어요.', '천구백삼십일년에 완공된 이 빌딩은, 처음부터 계단 모양으로 설계됐어요.')]),
  dict(chap=Q1, loc='esb', attrib='브동산 자체 제작 도식', note='Wikipedia 「1916 Zoning Resolution」 · AIA New York', shots=[('anim', 'setback', dict(mode='wedding', at=[0, 1],
        side=dict(title=('1916년 조닝', 0), big=('계단', 0), sub=('높아질수록 길에서 물러나기', 0), sub2=('땅의 1/4 위로만 탑', 1))))], lines=[
    ('1916년 뉴욕은, 미국 처음으로 도시 전체에 건축 규칙을 만들었어요.', '천구백십육년 뉴욕은, 미국 처음으로 도시 전체에 건축 규칙을 만들었어요.'),
    ('빌딩이 높아질수록 길에서 물러나고, 땅의 4분의 1 위로만 탑을 올리게 했죠. 이게 첫 번째 답이에요.', None)]),
  dict(chap=Q1, loc='esb', attrib='「Examples of set back zoning」(1916) · Public domain' + WC, shots=[('ge', FIT + 'c03_zoning1916.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('당시 도면을 보면, 건물 모양이 이 규칙 그대로예요.', None),
    ('층마다 한 칸씩 물러난 모습이, 엠파이어 스테이트 빌딩과 꼭 닮았죠.', None)]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='esb', attrib=PEX, shots=[('clip', '39637115', 1)], lines=[
    ('그런데 왜 이런 규칙이 필요했을까요?', None)]),
  dict(chap=Q2, loc='equitable', here=1, mm=True, attrib=MBA, shots=[('ge', MB + 'm4_downtown.jpg', 1.3, 1.0, 0.0, 0.1)], lines=[
    ('답은 섬 남쪽 끝, 로어 맨해튼에 있어요.', None)]),
  dict(chap=Q2, loc='equitable', attrib='에퀴터블 빌딩(1915) · Public domain(미국 의회도서관)' + WC, shots=[('ge', FIT + 'c02_equitable1915.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='약 164m', t2='에퀴터블 빌딩(1915)'), lines=[
    ('1915년 여기 에퀴터블 빌딩이 섰어요. 높이 약 164m, 땅 위에 그대로 쌓은 거대한 상자였죠.', '천구백십오년 여기 에퀴터블 빌딩이 섰어요. 높이 약 백육십사 미터, 땅 위에 그대로 쌓은 거대한 상자였죠.')]),
  dict(chap=Q2, loc='equitable', attrib='브동산 자체 제작 도식', note='AIA New York 「100 Years of Zoning」 · Structurae', shots=[('anim', 'setback', dict(mode='box', at=[0, 0],
        side=dict(title=('에퀴터블 빌딩의 그늘', 0), big=('약 2.8ha', 0), sub=('약 7에이커', 0), sub2=('축구장 약 네 개 넓이', 1))))], lines=[
    ('이 빌딩 하나가 드리운 그림자가 약 2.8ha, 축구장 네 개 넓이였어요.', '이 빌딩 하나가 드리운 그림자가 약 이 점 팔 헥타르, 축구장 네 개 넓이였어요.'),
    ('옆 건물과 거리는 한낮에도 해를 잃었죠. 햇빛을 가린 빌딩 하나, 이게 두 번째 답이에요.', None)]),
  dict(chap=Q2, loc='equitable', attrib='울워스 빌딩에서 본 뉴욕(1913) · 사진 Irving Underhill · Public domain' + WC, shots=[('ge', FIT + 'c07_woolworth1913.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그래서 이듬해 뉴욕은, 거리에 햇빛과 바람이 들도록 계단 규칙을 만든 거예요.', None),
    ('빌딩 하나의 그림자가, 도시 전체의 모양을 바꾼 셈이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='esb', attrib=PEX, shots=[('clip', '13808767', 1)], lines=[
    ('그런데 요즘 맨해튼 빌딩은, 대부분 곧게 뻗은 상자예요. 왜일까요?', None)]),
  dict(chap=Q3, loc='esb', attrib=PEX, note='NYC 도시계획국 「Privately Owned Public Spaces」', shots=[('clip', '3029420', 3)], caption=dict(line=0, t1='1961년', t2='광장을 내주면 더 높이'), lines=[
    ('1961년 뉴욕은 규칙을 바꿨어요. 계단 대신 바닥 면적을 제한하고, 앞에 광장을 내주면 더 높이 짓게 했죠.', '천구백육십일년 뉴욕은 규칙을 바꿨어요. 계단 대신 바닥 면적을 제한하고, 앞에 광장을 내주면 더 높이 짓게 했죠.'),
    ('빌딩 앞마다 작은 광장이 생긴 이유예요.', None)]),
  dict(chap=Q3, loc='w57', here=2, mm=True, attrib=MBA, shots=[('ge', MB + 'm6_57th.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('마지막으로 센트럴파크 남쪽, 억만장자의 거리로 가 봤어요.', None)]),
  dict(chap=Q3, loc='w57', attrib='111 웨스트 57번가(2023) · 사진 Percival Kestreltail · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c08_111w57.jpg', 1.0, 1.15, 0.0, 0.0)],
       caption=dict(line=0, t1='435m', t2='111 웨스트 57번가'), lines=[
    ('여기 선 이 빌딩은 높이 435m, 폭과 높이 비율이 1대 24인 연필 빌딩이에요.', '여기 선 이 빌딩은 높이 사백삼십오 미터, 폭과 높이 비율이 일 대 이십사인 연필 빌딩이에요.')]),
  dict(chap=Q3, loc='w57', attrib='브동산 자체 제작 도식', note='CTBUH · Architizer', shots=[('anim', 'setback', dict(mode='pencil', at=[0, 0, 9],
        side=dict(title=('공중권', 0), big=('남은 하늘', 0), sub=('이웃이 안 쓴 바닥 면적을 사서', 0), sub2=('위로 더 높이', 1))))], lines=[
    ('옆 건물이 쓰지 않은 바닥 면적, 남은 하늘을 사들여 위로 쌓은 거죠.', None),
    ('광장을 내주고, 하늘을 사고팔아 높이 올린다. 이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='cpark', attrib='브동산 자체 제작 도식', note='Dezeen(2015) · 뉴욕 시립예술협회(MAS) 「The Accidental Skyline」', shots=[('anim', 'setback', dict(mode='pencil', at=[0, 0, 0],
        side=dict(title=('연필 빌딩의 그림자', 0), big=('약 1.2km', 1), sub=('센트럴파크 안으로', 1))))], lines=[
    ('그런데 반전이 있어요. 100년 전에 몰아냈던 그림자가, 돌아왔거든요.', '그런데 반전이 있어요. 백 년 전에 몰아냈던 그림자가, 돌아왔거든요.'),
    ('연필 빌딩들의 그림자가, 센트럴파크 안으로 약 1.2km까지 뻗어요.', '연필 빌딩들의 그림자가, 센트럴파크 안으로 약 일 점 이 킬로미터까지 뻗어요.')]),
  dict(chap=Q4, loc='cpark', attrib=PEX, shots=[('clip', '5827628', 2), ('clip', '4954316', 6)], lines=[
    ('그래서 뉴욕에선 지금도, 공원의 햇빛을 지킬 새 규칙을 두고 논쟁이 이어지고 있어요.', None),
    ('하늘은 사고팔 수 있어도, 공원의 햇빛은 누구도 살 수 없으니까요.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='esb', attrib=PEX, shots=[('clip', '5828446', 3)], lines=[
    ('다시 엠파이어 스테이트 빌딩이에요.', None),
    ('계단은 멋을 낸 게 아니라, 거리에 햇빛을 남기려는 규칙이 깎아 낸 모양이었어요.', None),
    ('그리고 그 규칙이 풀리자, 그림자도 다시 돌아왔죠.', None)]),
  dict(chap=Q5, loc='newyork', attrib='브동산 자체 제작 도식', note='건축법 시행령 제86조(2023.9.12 개정)', shots=[('anim', 'setback', dict(mode='korea', at=[0, 1],
        side=dict(title=('한국 건축법', 0), big=('높이의 1/2', 1), sub=('북쪽 이웃 땅에서 띄우기', 0), sub2=('10m까지는 1.5m', 0))))], lines=[
    ('우리에게도 같은 생각의 규칙이 있어요. 북쪽 이웃 땅에서 10m까지는 1.5m, 그 위로는 높이의 절반만큼 띄워야 하죠.', '우리에게도 같은 생각의 규칙이 있어요. 북쪽 이웃 땅에서 십 미터까지는 일 점 오 미터, 그 위로는 높이의 절반만큼 띄워야 하죠.'),
    ('동네 빌라 윗층이 비스듬히 깎인 이유예요.', None)]),
  dict(chap=Q5, loc='newyork', end=True, attrib=PEX, shots=[('clip', '5829169', 3)], lines=[
    ('다음 편은 모나코. 땅이 없는 나라는 집을 어디로 늘릴까요?', None)]),
]

S1 = [
  dict(tag='엠파이어 스테이트 빌딩', loc='esb', shots=[('clip', '5825791', 2)], lines=[
      ('맨해튼 옛 빌딩은 위로 갈수록 계단처럼 좁아져요.', None, '계단')]),
  dict(tag='미드타운', loc='esb', shots=[('clip', '39542621', 1)], lines=[
      ('땅값 비싼 섬에서, 왜 윗층을 깎았을까요?', None, '깎았을까요')]),
  dict(tag='1916년 조닝', loc='esb', shots=[('anim', 'setback', dict(mode='wedding', at=[0, 1], side=dict(title=('1916년 조닝', 0), big=('계단', 0))))], lines=[
      ('1916년 뉴욕이 높아질수록 길에서 물러나게 했거든요.', '천구백십육년 뉴욕이 높아질수록 길에서 물러나게 했거든요.', '물러나게'),
      ('땅의 4분의 1 위로만 탑을 올리게 했죠.', None, '4분의 1')]),
  dict(tag='바로 그 모양', attrib='Public domain', loc='esb', shots=[('ge', FITS + 'c03_zoning1916.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='높이 올라갈수록', t2='길에서 물러나기'), lines=[
      ('그래서 빌딩이 웨딩케이크가 됐어요.', None, '웨딩케이크')]),
  dict(tag='뉴욕', loc='esb', end=True, shots=[('clip', '39575162', 1)], lines=[('그런데 왜 이런 규칙을? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='1915년 에퀴터블 빌딩', attrib='Public domain(미국 의회도서관)', loc='equitable', shots=[('ge', FITS + 'c02_equitable1915.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1915년 로어 맨해튼에 약 164m 상자 빌딩이 섰어요.', '천구백십오년 로어 맨해튼에 약 백육십사 미터 상자 빌딩이 섰어요.', '164m')]),
  dict(tag='그늘 2.8ha', loc='equitable', shots=[('anim', 'setback', dict(mode='box', at=[0, 0], side=dict(title=('빌딩 하나의 그늘', 0), big=('2.8ha', 0))))], lines=[
      ('그림자가 약 2.8ha, 축구장 네 개를 덮었죠.', '그림자가 약 이 점 팔 헥타르, 축구장 네 개를 덮었죠.', '2.8ha')]),
  dict(tag='로어 맨해튼', loc='equitable', shots=[('clip', '37493550', 3)], lines=[
      ('거리와 옆 건물은 한낮에도 해를 잃었어요.', None, '해')]),
  dict(tag='1916년', attrib='Public domain', loc='equitable', shots=[('ge', FITS + 'c07_woolworth1913.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='그림자 하나가', t2='규칙을 낳았다'), lines=[
      ('이듬해 뉴욕은 햇빛을 지키는 규칙을 만들었어요.', None, '햇빛')]),
  dict(tag='뉴욕', loc='equitable', end=True, shots=[('clip', '13808767', 1)], lines=[('그럼 요즘 빌딩은 왜 상자일까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='111 웨스트 57번가', attrib='CC BY-SA 4.0 · Percival Kestreltail', loc='w57', shots=[('ge', FITS + 'c08_111w57.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
      ('높이 435m, 폭과 높이가 1대 24인 연필 빌딩이에요.', '높이 사백삼십오 미터, 폭과 높이가 일 대 이십사인 연필 빌딩이에요.', '435m')]),
  dict(tag='공중권', loc='w57', shots=[('anim', 'setback', dict(mode='pencil', at=[0, 0, 9], side=dict(title=('공중권', 0), big=('남은 하늘', 0))))], lines=[
      ('옆 건물이 안 쓴 바닥 면적, 남은 하늘을 사서 쌓았죠.', None, '남은 하늘')]),
  dict(tag='센트럴파크', loc='cpark', shots=[('clip', '5827628', 2)], lines=[
      ('그 그림자가 공원 안으로 약 1.2km까지 뻗어요.', '그 그림자가 공원 안으로 약 일 점 이 킬로미터까지 뻗어요.', '1.2km')]),
  dict(tag='억만장자의 거리', loc='w57', shots=[('clip', '4954316', 6)], sticker=dict(line=0, delay=0.8, t1='100년 만에', t2='그림자가 돌아왔다'), lines=[
      ('100년 전 몰아낸 그림자가 돌아온 거예요.', '백 년 전 몰아낸 그림자가 돌아온 거예요.', '그림자')]),
  dict(tag='뉴욕', loc='newyork', end=True, shots=[('clip', '5828446', 3)], lines=[('우리 동네 빌라 윗층이 깎인 이유도, 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['뉴욕', '맨해튼', '엠파이어 스테이트 빌딩', '조닝', '공중권', '연필 빌딩', '세계 도시 이야기', '도시의 비밀', '일조권', '미국 여행', '도시이야기', '브동산']

SOURCES = [
    ('Wikipedia 「1916 Zoning Resolution」 — 미국 첫 도시 전체 조닝, 탑은 땅의 25%까지, 1961년 새 조닝은 계단 대신 바닥 면적(FAR) 규제·공개 공지 보너스', 'https://en.wikipedia.org/wiki/1916_Zoning_Resolution'),
    ('AIA New York 「100 Years of Zoning」 — 에퀴터블 빌딩 538피트, 7에이커 그림자', 'https://www.aiany.org/membership/special-projects/article/zoning-100/100-years-of-zoning/'),
    ('Structurae — 에퀴터블 빌딩(1915) 그림자 약 7에이커(약 2.8ha)', 'https://structurae.net/en/structures/equitable-building-1915-new-york'),
    ('NYC 도시계획국 「POPS History」 — 1961년 조닝이 광장 보너스를 시작, 2000년 조사 320개 건물 503곳', 'https://www.nyc.gov/site/planning/plans/pops/pops-history.page'),
    ('NYC Zoning Resolution 33-13 — 광장 1제곱피트당 바닥 면적 최대 10제곱피트 보너스(지구별)', 'https://zr.planning.nyc.gov/article-iii/chapter-3#33-13'),
    ('CTBUH Skyscraper Center — 111 West 57th Street 높이 435.3m', 'https://www.skyscrapercenter.com/building/111-west-57th-street/14320'),
    ('Architizer — 폭 대 높이 약 1:24, 스타인웨이 홀 공중권 사용', 'https://architizer.com/blog/inspiration/industry/worlds-thinnest-skyscraper-facts/'),
    ('Dezeen(2015.11.11) — 초고층 그림자가 센트럴파크 안으로 약 4분의 3마일(약 1.2km)', 'https://www.dezeen.com/2015/11/11/supertall-skinny-skyscrapers-towers-manhattan-new-york-shop-architects-robert-stern-rafaely-vinoly-jean-nouvel-portzamparc-controversy-protest/'),
    ('뉴욕 시립예술협회(MAS) 「The Accidental Skyline」 — 초고층 그림자와 공원 햇빛 논쟁', 'https://www.mas.org/ourwork/accidental-skyline/'),
    ('건축법 시행령 제86조(2023.9.12 개정) — 정북 방향 인접 대지경계선에서 높이 10m 이하 1.5m 이상, 10m 초과 부분은 높이의 1/2 이상', 'https://www.easylaw.go.kr/CSA/template/hwp/csm/1409/1-2-2-6/parsed/content.view.html'),
    ('축구장 넓이(약 0.71ha) 비교는 브동산 계산', 'https://www.fifa.com'),
]
