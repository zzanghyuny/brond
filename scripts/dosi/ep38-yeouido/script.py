# -*- coding: utf-8 -*-
"""브동산 우리 도시 이야기 5편 여의도(서울) — 2026.12.31. 방식은 잠실 v2.
질문: 여의도 한복판은 왜 활주로처럼 넓을까? → 진짜 비행장이던 모래섬 → 비상 활주로로 남겨 둔 광장 → 사람과 나무가 채운 빈칸"""
import sys; sys.path.insert(0, '/home/claude/brond/scripts/dosi/lib')
from krx import *
k = K('yd6'); clip, ph, mb, fxp, fx = k.clip, k.ph, k.mb, k.fxp, k.fx; CM, MB = k.CM, k.MB; GEOP = '/home/claude/brond/scripts/dosi/ep38-yeouido/geo.json'
PK = [(800, 1108), (1250, 745), (1392, 783), (867, 1187)]
ISL = [(540, 500), (700, 495), (1000, 560), (1250, 690), (1430, 765), (1700, 1010), (1870, 1180), (1965, 1330), (1890, 1450), (1650, 1482), (1400, 1470), (1100, 1430), (880, 1290), (780, 1200), (650, 920), (565, 690), (525, 560), (540, 500)]
def pl(items, cam, **o): return A('plan', base=MB + 'wide.jpg', cam=cam, items=items, **o)
ASP = dict(k='poly', pts=PK, tex='asphalt', alpha=.96); DSH = [dict(k='dash', pts=[(870 + o * .5, 1118 + o * .62), (1300 + o * .5, 772 + o * .62)], w=6, step=52) for o in (-26, 26)]
CAMP = [(0, 0, 1096, 960, 1500), ((0, .2), 3, 1096, 965, 1000)]
RUN = [dict(k='trace', pts=[(.638, .530), (.70, .615), (.825, .800)], at=(1, .2), dur=1.6, t='활주로', tp=(.78, .56))]
Q0 = '첫 질문'; Q1 = '1  정말 활주로가 있었을까'; Q2 = '2  활주로는 어디로 갔을까'; Q3 = '3  비행기 대신 무엇이 왔을까'; Q4 = '반전  땅 밑에 숨은 방'; Q5 = '다시 여의도 한복판에서'
EP = dict(BASE, question_key='활주로', ask='여의도 한복판은 왜 활주로처럼 넓을까?', series_label='우리 도시 이야기 5편',
    story=['여의도 한복판은 왜 활주로처럼 넓을까?', '→ 여의도는 1916년부터 비행장이던 모래섬이었다 → 그럼 그 활주로가 그대로 남은 걸까?',
           '→ 둑을 쌓아 새 도시를 만들면서도, 비상시 활주로로 쓰려고 나무 없는 광장을 비워 두었다 → 비행기 대신 무엇이 왔을까?',
           '→ 행진과 군중, 자전거가 채우다가 1997년부터 아스팔트를 걷고 공원이 됐다', '→ 반전: 2005년, 그 옆 땅속에서 기록에 없는 지하 벙커가 나왔다', '답: 언젠가 비행기가 내릴 자리로 비워 둔 땅이라서'],
    no=38, city='여의도', country='서울', slug='yeouido', key='yd', series_id='CITY-038-YEOUIDO',
    title='여의도 한복판은 왜 활주로처럼 넓을까', subtitle='비행장, 광장, 공원이 된 빈칸', yt_title='여의도 한복판은 왜 활주로처럼 넓을까 | 여의도(서울) · 우리 도시 이야기',
    title_options=['여의도 한복판은 왜 활주로처럼 넓을까 (추천)', '여의도는 비행장이었다', '비상 활주로로 비워 둔 광장', '여의도 땅속에서 나온 비밀 벙커', '아스팔트 5만 톤을 걷어 낸 자리'],
    shorts={'S1': ('여의도는', '비행장이었다'), 'S2': ('비상 활주로로', '비워 둔 광장'), 'S3': ('여의도 땅속', '비밀 벙커')},
    shorts_title={'S1': '여의도는 원래 비행장이었어요 | 여의도(서울) · 우리 도시 이야기', 'S2': '여의도 광장이 활주로처럼 생긴 진짜 이유 | 여의도(서울) · 우리 도시 이야기', 'S3': '여의도 땅속에서 나온, 기록에 없는 벙커 | 여의도(서울) · 우리 도시 이야기'},
    minimap_img=(MB + 'wide.jpg', (126.9270, 37.5260), 14.0, (2560, 1920)), px=k.PXD, geo=GEOP, work='/home/claude/work/ep38n/', center=(126.9225, 37.5255), stops=[('park', '여의도공원')], minimap_bounds=(126.87, 37.49, 126.98, 37.56),
    names={'LONG': 'yeouido-runway-youtube', 'S1': 'yeouido-runway-shorts-1', 'S2': 'yeouido-runway-shorts-2', 'S3': 'yeouido-runway-shorts-3'},
    credits_map='위성  © Mapbox © Maxar · 기록사진  서울역사박물관(공공누리 1유형)', credits_ge='사진  Wikimedia Commons(CC·공공누리 사진) · 영상  Pexels', site_url='',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
        '서울역사박물관 서울역사아카이브(공공누리 제1유형) — 「맹호부대 환송식」(1965.10.12, H-TRNS-4929-729), 「여의도 윤중제 건설 공사장」(1968.4.11, H-TRNS-71966-736), 「여의도 신시가지 건설예정지」(1970.11.15, H-TRNS-54385-741), 「국군의 날 행사 - 여의도광장」(1971.10.1, H-TRNS-54620-745), 「여의도 광장에서 거행된 국군의날 행사」(1973.10.1, H-TRNS-81092-748), 「5·16광장에 모인 군중」(1978.10.31, H-TRNS-77784-756), 「여의도 시범아파트 전경」(1971.10.19, H-TRNS-54394-741)',
        '경기도청, 「서울, 한강, 여의도-1969년」 · 퍼블릭 도메인 · Wikimedia Commons', '대한민국 국군, 「여의도 기지」 · CC BY-SA 2.0 · Wikimedia Commons', '한국정책방송원(KTV), 「여의도 아파트 단지 전경」(1975) · 공공누리 제1유형 · Wikimedia Commons',
        'kallerna, 「Yeouido 14」 · CC BY-SA 4.0 · Wikimedia Commons', 'Wikiwater2020, 「Yeouido SeMA Bunker」 · CC BY-SA 3.0 · Wikimedia Commons', '서울특별시, 「Yeouido Park (여의도공원) 2013」 · CC BY 4.0 · Wikimedia Commons'],
    yt_intro='서울 여의도 한복판엔 건물 하나 없는 1km짜리 긴 띠가 있어요. 지금은 여의도공원이죠. 왜 이 비싼 섬 한가운데를 활주로처럼 비워 뒀을까요? 1969년 항공사진 속 진짜 활주로부터, 광장과 땅속 벙커까지 따라가 봤어요.',
    shorts_desc={'S1': '여의도엔 1916년부터 비행장이 있었어요. 1958년 민간 공항은 김포로, 1971년 공군기지는 성남으로 옮겨 갔어요.\n출처: 서울역사아카이브, 위키백과(여의도공항)', 'S2': '비상시 활주로로 쓸 자리를 남겨 두라는 지시에 따라 1971년 5·16광장이 만들어졌어요.\n출처: 서울역사아카이브(5·16광장에 모인 군중)',
        'S3': '2005년 버스환승센터 공사 중 발견된 지하 벙커예요. 누가 언제 만들었는지 기록이 남아 있지 않아요.\n출처: 서울시, 서울신문(2018.7.5)'},
    thumbs=dict(LONG=dict(img=CM + 'z_516.jpg', left=(.62, .62, 1.0), lines=['여의도', '한복판은 왜', '활주로 같을까'], sub='광장이 처음 열린 해 ', accent='1971년', credit='사진 서울역사박물관(공공누리 1유형)'),
        LONG_B=dict(img=CM + 'y3.jpg', left=(.72, .75, 1.2), lines=['여의도는', '비행장이었다'], sub='하늘에서 찍은 ', accent='1969년', credit='사진 경기도청 · 퍼블릭 도메인'),
        LONG_C=dict(img=CM + 'y6.jpg', left=(.6, .6, 1.0), lines=['여의도 땅속', '기록에 없는', '비밀 벙커'], sub='발견된 해 ', accent='2005년', credit='사진 Wikiwater2020 · CC BY-SA 3.0'),
        S1=dict(kind='photo', img=CM + 'y3.jpg', credit='사진 경기도청 · 퍼블릭 도메인', cx=.85, cy=.8, big='1969년', small='여의도에 남은 활주로'),
        S2=dict(kind='photo', img=CM + 'z_516.jpg', credit='사진 서울역사박물관(공공누리 1유형)', cx=.62, cy=.6, big='1971년', small='활주로를 닮은 광장'),
        S3=dict(kind='photo', img=CM + 'y6.jpg', credit='사진 Wikiwater2020 · CC BY-SA 3.0', cx=.5, cy=.6, big='2005년', small='기록에 없는 방이 나왔다')))
LONG = [
  dict(chap=Q0, loc='yeouido', title=True, attrib='한강에서 본 여의도 · ' + PEX, shots=[clip('12079562', 4)], lines=[('서울 여의도예요. 높은 빌딩이 빼곡한 섬이죠.', None)]),
  dict(chap=Q0, loc='park', attrib=MBA, note='길이는 위성지도로 잰 대략의 값', shots=pl([dict(k='poly', pts=PK, color='brass', alpha=.42, at=(0, .8), dur=1.2, line='brass', dir=(1, -.8)), dict(k='dim', a=(775, 1078), b=(1225, 715), t='약 1.1km', at=(1, .2), off=(-70, -36))], [(0, 0, 1200, 980, 2300), ((0, .4), 2.8, 1100, 960, 1200)]), lines=[
    ('그런데 한복판에, 빌딩이 하나도 없는 긴 띠가 있어요.', None), ('끝에서 끝까지, 1킬로미터가 넘죠.', '끝에서 끝까지, 일 킬로미터가 넘죠.')]),
  dict(chap=Q0, loc='park', attrib='여의도공원 · 사진 kallerna · CC BY-SA 4.0' + WC, shots=fxp('y7', [dict(k='ring', xy=(.30, .75), r=(300, 105), at=(1, .1), spot=.45)], zoom=(1.0, 1.14), cy=.7, cx=.2), lines=[
    ('여의도 한복판은 왜, 활주로처럼 넓을까요?', None), ('공원에 서 있는 이 비행기가, 힌트예요.', None)]),
  dict(chap=Q1, loc='yeouido', attrib='1969년 여의도 · 사진 경기도청(퍼블릭 도메인)' + WC, shots=fxp('y3', RUN, zoom=(1.0, 1.22), cx=.75, cy=.85), caption=dict(line=0, t1='1969년', t2='하늘에서 본 여의도'), lines=[
    ('먼저, 1969년 하늘에서 찍은 여의도예요. 빌딩은커녕, 모래밭이죠.', '먼저, 천구백육십구년 하늘에서 찍은 여의도예요. 빌딩은커녕, 모래밭이죠.'), ('그 옆으로 곧게 뻗은 선이 보이시죠? 진짜 활주로예요.', None)]),
  dict(chap=Q1, loc='yeouido', attrib='옛 여의도 기지의 전투기 · 대한민국 국군 · CC BY-SA 2.0' + WC, note='위키백과 여의도공항', shots=ph('y1', 1.15), lines=[('여의도엔 1916년부터 비행장이 있었어요.', '여의도엔 천구백십육년부터 비행장이 있었어요.'), ('한때는 외국 비행기가 내리는, 국제공항이었고요.', None)]),
  dict(chap=Q1, loc='yeouido', attrib='1965년 여의도 비행장' + SA, shots=fxp('z_tower', [dict(k='pin', xy=(.81, .22), t='관제탑', at=(0, .6), len=60, dx=-150)], zoom=(1.0, 1.10), cy=.4), caption=dict(line=0, t1='1965년', t2='여의도 비행장'), lines=[
    ('사진 속 저 탑이, 비행기를 안내하던 관제탑이에요.', None), ('민간 공항은 1958년에 김포로, 먼저 옮겨 갔죠.', '민간 공항은 천구백오십팔년에 김포로, 먼저 옮겨 갔죠.')]),
  dict(chap=Q1, loc='yeouido', attrib='1970년 11월 여의도 비행장' + SA, note='서울시 내 손안에 서울', shots=ph('z_field', 1.15), lines=[
    ('강 한가운데 모래섬이라, 큰물이 지면 섬이 잠기곤 했거든요.', None)]),
  dict(chap=Q1, loc='yeouido', attrib='한강에서 본 여의도 · ' + PEX, note='서울시 내 손안에 서울', shots=[clip('12079562', 18)], lines=[
    ('나의 섬, 너의 섬 하던 말이 여의도가 됐다는, 이야기도 있어요.', None), ('그럼 이 활주로가, 그대로 공원이 된 걸까요?', None)]),
  dict(chap=Q2, loc='dike', attrib='1968년 4월 여의도 윤중제 공사장' + SA, note='서울역사아카이브', shots=fxp('z_dike', [dict(k='count', pos=(.06, .30), a=0, b=40.3, f='{:.1f}만 장', t='75kg짜리 블록', at=(1, .3))], zoom=(1.0, 1.10), cy=.6), caption=dict(line=0, t1='1968년', t2='둑을 쌓는 여의도'), lines=[
    ('아니에요. 1968년, 서울시는 먼저 섬을 빙 둘러 둑을 쌓아요.', '아니에요. 천구백육십팔년, 서울시는 먼저 섬을 빙 둘러 둑을 쌓아요.'), ('75킬로그램짜리 블록이, 40만 장 넘게 들어갔죠.', '칠십오 킬로그램짜리 블록이, 사십만 장 넘게 들어갔죠.')]),
  dict(chap=Q2, loc='yeouido', attrib='밤섬 · ' + MBA, note='서울시 · 1968년 2월 밤섬 폭파', shots=fx(('img', MB + 'y6_bam.jpg'), [dict(k='ring', xy=(.50, .375), r=(400, 120), ang=18, at=(0, .8), spot=.45, t='밤섬', off=(.2, -1.1))], zoom=(1.0, 1.12), cy=.3), lines=[
    ('돌이 모자라자 바로 옆 밤섬을 폭파해, 그 돌로 둑을 쌓았어요.', None), ('사라졌던 밤섬은 다시 모래가 쌓여, 지금은 새들의 섬이 됐고요.', None)]),
  dict(chap=Q2, loc='yeouido', attrib=MBA, note='둑 위치는 개략 표시', shots=pl([dict(k='line', pts=ISL, at=(0, .2), dur=2.8, w=7), dict(k='label', t='윤중제', xy=(1500, 1545), at=(0, 2.4), color='brass', size=38)], [(0, 0, 1240, 980, 2200), ((0, .2), 4, 1230, 985, 1900)]), lines=[
    ('모래섬이 이제, 물에 잠기지 않는 새 도시 땅이 됐어요.', None), ('비행장 자리엔 상가와 사무실을, 넣을 계획이었고요.', None)]),
  dict(chap=Q2, loc='park', attrib='1971년 10월 1일 5·16광장' + SA, note='서울역사아카이브 「5·16광장에 모인 군중」 해설', shots=fxp('z_516', [dict(k='trace', pts=[(.17, .985), (.40, .70), (.565, .50)], at=(1, .2), dur=1.4), dict(k='trace', pts=[(.995, .84), (.80, .665), (.62, .50)], at=(1, .5), dur=1.4)], zoom=(1.0, 1.12), cy=.80), caption=dict(line=0, t1='1971년', t2='처음 열린 5·16광장'), lines=[
    ('그런데 대통령이 지시해요. 비상시에 쓸 활주로를 남겨 두라고.', None), ('그렇게 생긴 게, 나무 한 그루 없는 아스팔트 광장이에요.', None)]),
  dict(chap=Q2, loc='park', attrib=MBA, note='광장 범위는 지금 공원 자리에 맞춘 개략 표시', shots=pl([dict(ASP, at=(0, .2), dur=2.0, dir=(1, -.8), line='brass')] + [dict(d, at=(0, 1.4 + .3 * j)) for j, d in enumerate(DSH)] + [dict(k='count', pos=(.06, .28), a=0, b=39.6, f='{:.1f}만㎡', t='1971년 광장 넓이', at=(0, 1.0))], CAMP), lines=[
    ('여의도 한복판에, 활주로를 닮은 광장이 깔린 거죠.', None), ('같은 해 공군기지는, 성남으로 떠났어요.', None), ('그럼 비행기 대신, 이 넓은 땅에 무엇이 내려앉았을까요?', None)]),
  dict(chap=Q3, loc='park', attrib='1973년 국군의 날 여의도광장' + SA, shots=fxp('z_fly', [], zoom=(1.0, 1.14), cy=.36), caption=dict(line=0, t1='1973년', t2='국군의 날'), lines=[('국군의 날이면 하늘엔 비행기가, 땅엔 긴 행진이 지나갔어요.', None)]),
  dict(chap=Q3, loc='park', attrib='1978년 5·16광장에 모인 사람들' + SA, note='서울역사아카이브', shots=fxp('z_crowd', [dict(k='count', pos=(.06, .24), a=0, b=55, f='{:.0f}만 명', t='광장에 들어갈 수 있는 사람', at=(0, .8))], zoom=(1.0, 1.12), cy=.7), lines=[
    ('큰 행사 날엔, 사람이 구름처럼 모였죠.', None), ('55만 명이 들어갈 수 있었대요.', '오십오만 명이 들어갈 수 있었대요.')]),
  dict(chap=Q3, loc='apt', attrib='1971년 여의도 시범아파트' + SA, shots=ph('z_apt', 1.16), caption=dict(line=0, t1='1971년', t2='12층 시범아파트'), lines=[('광장 옆 모래밭엔, 12층 아파트가 줄지어 올라갔어요.', '광장 옆 모래밭엔, 십이 층 아파트가 줄지어 올라갔어요.')]),
  dict(chap=Q3, loc='apt', attrib='1975년 여의도 아파트 단지 · 한국정책방송원(공공누리 1유형)' + WC, shots=ph('y4', 1.16), lines=[('행사가 없는 날이면, 자전거와 롤러스케이트가 광장을 달렸죠.', None), ('비상 활주로가, 서울에서 가장 넓은 놀이터가 된 셈이에요.', None)]),
  dict(chap=Q3, loc='park', attrib=MBA, note='SBS(1997.9.1) · 서울의 공원', shots=pl([dict(ASP, at=PAST, until=(1, .1), udur=3.4, dir=(1, -.8), line=None)] + [dict(d, at=PAST, until=(1, .1)) for d in DSH] + [dict(k='poly', pts=PK, color=(0, 0, 0), alpha=0, line='brass', at=PAST), dict(k='count', pos=(.06, .28), a=0, b=5, f='{:.0f}만 톤', t='걷어 낸 아스팔트', at=(0, 1.0))], [(0, 0, 1096, 965, 1150), ((0, 0), 7, 1096, 965, 900)]), lines=[
    ('그리고 1997년, 아스팔트 5만 톤을 걷어 내기 시작해요.', '그리고 천구백구십칠년, 아스팔트 오만 톤을 걷어 내기 시작해요.'), ('그 자리에 나무를 심어, 1999년 여의도공원이 문을 열었죠.', '그 자리에 나무를 심어, 천구백구십구년 여의도공원이 문을 열었죠.')]),
  dict(chap=Q3, loc='park', attrib='여의도공원 · 서울특별시 · CC BY 4.0' + WC, shots=ph('y8', 1.14), lines=[('그렇게 이야기가, 끝나는 줄 알았어요.', None)]),
  dict(chap=Q4, loc='bunker', attrib='사진' + SA + ' · 땅속은 ' + SELF, note='서울시 · 실제 축척·구조와 다름', shots=A('under', photo=CM + 'z_516.jpg', open=(0, 1.0), room=(1, .2), cy2=.42), lines=[
    ('그런데 2005년, 공원 옆에 버스환승센터를 짓다가,', '그런데 이천오년, 공원 옆에 버스환승센터를 짓다가,'), ('땅속 7~8미터에서, 지하 벙커가 나와요.', '땅속 칠팔 미터에서, 지하 벙커가 나와요.'), ('누가 언제 만들었는지, 기록이 하나도 없었어요.', None)]),
  dict(chap=Q4, loc='bunker', attrib='1971년 국군의 날 5·16광장' + SA, note='서울신문(2018.7.5) · 서울시', shots=fxp('z_516', [dict(k='ring', xy=(.865, .480), r=(215, 78), at=(0, .3), spot=.55, t='국군의 날 단상', off=(-.75, -2.4))], zoom=(1.15, 1.5), ease=True, cx=1.0, cy=.42), lines=[
    ('자리를 맞춰 보니, 국군의 날 대통령이 서던 단상 자리였죠.', None), ('비상시에 몸을 피할, 경호 시설이었을 거라고 짐작할 뿐이에요.', None)]),
  dict(chap=Q4, loc='bunker', attrib='여의도 지하벙커 · 사진 Wikiwater2020 · CC BY-SA 3.0' + WC, note='서울시 · 소파는 발견 당시와 비슷하게 복원', shots=ph('y6', 1.14), lines=[('소파와 화장실까지 있던 그 방은, 전시 공간으로 다시 열렸어요.', None), ('광장은 위도 아래도, 비상시를 준비하고 있었던 거예요.', None)]),
  dict(chap=Q5, loc='park', attrib='여의도공원 · ' + MBA, shots=mb('y3_parktilt', 1.16), lines=[('다시, 여의도 한복판이에요. 여긴 왜, 활주로처럼 넓을까요?', None)]),
  dict(chap=Q5, loc='yeouido', attrib='1969년 여의도 · 사진 경기도청(퍼블릭 도메인)' + WC, shots=[('ge', CM + 'y3_r.jpg', 1.0, 1.12, 0, 0)], lines=[('비행장이던 섬에, 새 도시를 그리면서도,', None)]),
  dict(chap=Q5, loc='park', attrib='1971년 5·16광장' + SA, shots=[('ge', CM + 'z_516_b.jpg', 1.0, 1.14, 0, 0)], lines=[('비행기가 내릴 자리만은, 비워 뒀기 때문이에요.', None)]),
  dict(chap=Q5, loc='park', attrib='1978년 5·16광장' + SA, shots=ph('z_crowd', 1.1), lines=[('그 빈자리를 처음엔, 사람들이 채웠고,', None)]),
  dict(chap=Q5, loc='park', hold=0, attrib=MBA, shots=pl([dict(ASP, at=PAST, until=(0, .1), udur=2.0, dir=(1, -.8), line=None)] + [dict(d, at=PAST, until=(0, .1)) for d in DSH], [(0, 0, 1096, 965, 1000)]), lines=[('지금은, 나무가 채우고 있죠.', None)]),
  dict(chap=Q5, loc='park', attrib='여의도공원 · ' + PEX, shots=[clip('13193366', 0)], lines=[('여의도공원은, 활주로로 비워 둔 덕에 남은 빈칸이에요.', None)]),
  dict(chap=Q5, loc='yeouido', end=True, attrib='한강 다리 저녁 · ' + PEX, shots=[clip('37522118', 0)], lines=[('여러분 기억 속 여의도는, 광장인가요 공원인가요? 댓글로 알려 주세요.', None)]),
]
S1 = [
  dict(tag='1969년 여의도', attrib='경기도청 · 퍼블릭 도메인', loc='yeouido', shots=fxp('y3', [dict(k='trace', pts=[(.638, .530), (.70, .615), (.825, .800)], at=(0, 1.0), dur=1.2)], cx_v=.88, zoom=(1.0, 1.12)), lines=[('이 활주로가 있는 섬, 지금의 여의도예요.', None, '활주로')]),
  dict(tag='여의도 기지', attrib='대한민국 국군 · CC BY-SA 2.0', loc='yeouido', shots=[('ge', CM + 'y1.jpg', 1.0, 1.15, 0, 0)], lines=[('1916년부터 비행장, 한때는 국제공항이었죠.', '천구백십육년부터 비행장, 한때는 국제공항이었죠.', '1916년')]),
  dict(tag='1968년 윤중제', attrib='서울역사박물관 · 공공누리 1유형', loc='dike', shots=[('ge', CM + 'z_dike.jpg', 1.0, 1.15, 0, 0)], lines=[('공항이 떠난 뒤, 둑을 쌓아 새 도시를 만들었어요.', None, '둑')]),
  dict(tag='지금 여의도공원', attrib='kallerna · CC BY-SA 4.0', loc='park', end=True, shots=[('ge', CM + 'y7_l.jpg', 1.0, 1.15, 0, 0)], lines=[('그런데 활주로 같은 자리는 왜 남았을까요? 본편에서!', None, '왜')]),
]
S2 = [
  dict(tag='1971년 5·16광장', attrib='서울역사박물관 · 공공누리 1유형', loc='park', shots=[('ge', CM + 'z_516_b.jpg', 1.0, 1.15, 0, 0)], lines=[('이거 활주로가 아니에요. 여의도 한복판 광장이에요.', None, '광장')]),
  dict(tag='지금의 여의도공원', attrib='위성 Mapbox · Maxar · 개략 표시', shots=A('plan', base=MB + 'wide.jpg', cam=[(0, 0, 1096, 965, 1000)], cam_v=[(0, 0, 1096, 965, 700)], items=[dict(ASP, at=(0, .1), dur=1.6, dir=(1, -.8), line='brass')] + [dict(d, at=(0, 1.0)) for d in DSH]), lines=[('비상시 비행기가 내리게, 비워 두라는 지시가 있었거든요.', None, '비상시')]),
  dict(tag='1978년', attrib='서울역사박물관 · 공공누리 1유형', loc='park', shots=[('ge', CM + 'z_crowd.jpg', 1.0, 1.15, 0, 0)], lines=[('그 자리에 55만 명이 들어갈 수 있었대요.', '그 자리에 오십오만 명이 들어갈 수 있었대요.', '55만 명')]),
  dict(tag='아스팔트를 걷어 내다', attrib='위성 Mapbox · Maxar · 개략 표시', end=True, shots=A('plan', base=MB + 'wide.jpg', cam=[(0, 0, 1096, 965, 1000)], cam_v=[(0, 0, 1096, 965, 700)], items=[dict(ASP, at=PAST, until=(0, .2), udur=2.0, dir=(1, -.8), line=None)]), lines=[('지금은 공원이에요. 땅속의 비밀은, 본편에서 이어져요.', None, '땅속')]),
]
S3 = [
  dict(tag='여의도 지하벙커', attrib='Wikiwater2020 · CC BY-SA 3.0', loc='bunker', shots=[('ge', CM + 'y6.jpg', 1.0, 1.18, 0, 0)], lines=[('여의도 땅속에서, 이런 방이 나왔어요.', None, '땅속')]),
  dict(tag='2005년', attrib='사진 서울역사박물관 · 땅속은 자체 제작 도식', shots=A('under', photo=CM + 'z_516.jpg', open=(0, 0), room=(0, 1.2), cx=.75, cy2=.42), lines=[('버스환승센터를 짓다 발견했는데, 기록이 하나도 없었죠.', None, '기록이 하나도')]),
  dict(tag='1971년 국군의 날', attrib='서울역사박물관 · 공공누리 1유형', loc='bunker', shots=fxp('z_516', [dict(k='ring', xy=(.90, .45), r=(210, 170), at=(0, .3), spot=.5)], cx_v=1.0, zoom=(1.2, 1.45), cy_v=.42), lines=[('위치는, 국군의 날 대통령이 서던 단상 자리였어요.', None, '단상')]),
  dict(tag='여의도광장', attrib='서울역사박물관 · 공공누리 1유형', loc='park', end=True, shots=[('ge', CM + 'z_fly.jpg', 1.0, 1.15, 0, 0)], lines=[('이 광장이 활주로를 닮은 이유는, 본편에서 이어져요.', None, '활주로')]),
]
TAGS = ['여의도', '여의도공원', '여의도광장', '5·16광장', '여의도 비행장', '윤중제', '여의도 벙커', '서울 역사', '우리 도시 이야기', '도시이야기', '브동산']
SOURCES = [
    ('서울역사아카이브 H-TRNS-77784-756 「5·16광장에 모인 군중」 — 활주로 공간은 상업지구 계획이었으나 유사시 활용할 활주로로 남겨 두자는 대통령 지시로 광장화, 1971년 396,000㎡·55만 명 수용, 1999년 여의도공원 개장', 'https://museum.seoul.go.kr/archive/NR_index.do'),
    ('서울역사아카이브 H-TRNS-71966-736 — 윤중제에 75kg 블록 40만 3천 1장, 모래 200만㎥', 'https://museum.seoul.go.kr/archive/NR_index.do'),
    ('서울역사아카이브 H-TRNS-54620-745 — 1971년 10월 1일 국군의 날, 5·16광장이 처음 공개된 날', 'https://museum.seoul.go.kr/archive/NR_index.do'),
    ('위키백과 여의도공항 — 1916년 간이비행장, 1953년 국제공항, 1958년 민간 공항 김포 이전, 1971년 2월 공군기지 성남 이전', 'https://ko.wikipedia.org/wiki/여의도공항'),
    ('서울시 내 손안에 서울 — 홍수에 잠길 때도 양말산만 머리를 내밀던 섬', 'https://mediahub.seoul.go.kr/archives/1270667'),
    ('서울시 — 1968년 2월 밤섬 폭파, 캐낸 돌을 윤중제 공사에 사용, 이후 퇴적으로 되살아난 철새 도래지', 'https://ko.wikipedia.org/wiki/밤섬'),
    ('SBS(1997.9.1) — 여의도광장 아스팔트 5만 톤을 걷어 내는 공원화 공사', 'https://news.sbs.co.kr/'),
    ('서울시 — 2005년 버스환승센터 공사 중 지하 7~8m에서 벙커 발견, 만든 사람·때·까닭의 기록 없음', 'https://news.seoul.go.kr/safe/archives/43025'),
    ('서울신문(2018.7.5) — 벙커 위치가 국군의 날 단상 자리와 일치, 2017년 10월 SeMA 벙커 개관', 'https://m.seoul.co.kr/news/2018/07/05/20180705016002'),
    ('※ 비상 활주로로 실제로 쓴 적이 있는지는 확실한 자료를 찾지 못해 영상에서 말하지 않음', ''),
]
