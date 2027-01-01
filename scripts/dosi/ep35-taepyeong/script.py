# -*- coding: utf-8 -*-
"""브동산 우리 도시 이야기 2편 태평동(성남) — 2026.12.31. 방식은 잠실 v2(질문 띠 고정, 답 번호 없음, 마지막 장면 회상).
질문: 이 동네 집터는 왜 다 스무 평일까? → 서울에서 밀려난 사람들에게 땅만 20평씩 → 지켜 낸 땅 → 옆으로 못 늘어 위아래로 자란 집"""
import sys; sys.path.insert(0, '/home/claude/brond/scripts/dosi/lib')
from krx import *
k = K('tp6'); clip, ph, mb, fxp = k.clip, k.ph, k.mb, k.fxp; CM, MB = k.CM, k.MB; GEOP = '/home/claude/brond/scripts/dosi/ep35-taepyeong/geo.json'
KDJ = ' · 사진 전민조(퍼블릭 도메인)' + WC
Q17 = [(840, 520), (1694, 178), (1926, 779), (1072, 1121)]; N17, M17 = 20, 14
def g17(**o): return dict(k='grid', q=Q17, n=N17, m=M17, **o)
_f = lambda v: 1280 + (v[0] - 1280) / 2.297, lambda v: 720 + (v[1] - 720) / 2.297
_e1, _e2 = (.928, -.372), (.36, .933); _o = (780, 660); L16 = 19.6
Q16 = [_o, (_o[0] + _e1[0] * L16 * 44, _o[1] + _e1[1] * L16 * 44), (_o[0] + _e1[0] * L16 * 44 + _e2[0] * L16 * 30, _o[1] + _e1[1] * L16 * 44 + _e2[1] * L16 * 30), (_o[0] + _e2[0] * L16 * 30, _o[1] + _e2[1] * L16 * 30)]
FAR = lambda lo, la: px(lo, la, (127.0700, 37.5050), 10.9, (2560, 1440))
SLOPE = dict(photo=CM + 'z_tents.jpg')
Q0 = '첫 질문'; Q1 = '1  누가 이 언덕에 왔을까'; Q2 = '2  땅만 있으면 살 수 있을까'; Q3 = '3  왜 지금도 스무 평일까'; Q4 = '반전  지켜 낸 땅'; Q5 = '다시 태평동에서'
EP = dict(BASE, question_key='스무 평', ask='이 동네 집터는 왜 다 스무 평일까?', series_label='우리 도시 이야기 2편',
    story=['이 동네 집터는 왜 다 스무 평일까?', '→ 서울에서 밀려난 사람들에게 집이 아니라 땅만, 한 집에 20평씩 나눠 줬다 → 그런데 땅만 있으면 살 수 있었을까?',
           '→ 물도 일자리도 없는 천막 언덕에서 땅값까지 오르자 1971년 8월 10일 사람들이 일어섰고, 그 땅을 지켜 냈다 → 그럼 왜 지금도 스무 평일까?',
           '→ 옆이 남의 집이라 땅은 못 늘리고, 집만 반지하와 2·3층으로 자랐다. 너무 작은 땅이라 새로 짓기도 어려웠다', '→ 반전: 그날의 이름은 이제 민권운동 — 스무 평은 사람들이 지켜 낸 크기였다', '답: 도시가 그은 선이자, 사람들이 버틴 자리라서'],
    no=35, city='태평동', country='성남', slug='taepyeong', key='tp', series_id='KCITY-002-TAEPYEONG',
    title='이 동네 집터는 왜 다 스무 평일까', subtitle='성남 태평동, 지붕 모자이크의 비밀', yt_title='이 동네 집터는 왜 다 스무 평일까 | 태평동(성남) · 우리 도시 이야기',
    title_options=['이 동네 집터는 왜 다 스무 평일까 (추천)', '서울에서 밀려난 사람들의 스무 평', '1971년 8월, 성남이 태어난 날', '위에서 보면 모자이크인 동네', '땅은 그대로, 집만 자란 언덕'],
    shorts={'S1': ('다 똑같은', '스무 평'), 'S2': ('천막에서', '시작한 도시'), 'S3': ('땅은 그대로', '집만 자랐다')},
    shorts_title={'S1': '이 동네 집터는 전부 스무 평이에요 | 태평동(성남) · 우리 도시 이야기', 'S2': '성남은 천막에서 시작한 도시예요 | 태평동(성남) · 우리 도시 이야기', 'S3': '땅은 그대로인데 집만 자란 동네 | 태평동(성남) · 우리 도시 이야기'},
    minimap_img=(MB + 'far.jpg', (127.0700, 37.5050), 10.9, (2560, 1440)), px=k.PXD, geo=GEOP, work='/home/claude/work/ep35n/', center=(127.1290, 37.4430), stops=[('taepyeong', '태평동')], minimap_bounds=(127.0, 37.3, 127.25, 37.6),
    names={'LONG': 'taepyeong-lots-youtube', 'S1': 'taepyeong-lots-shorts-1', 'S2': 'taepyeong-lots-shorts-2', 'S3': 'taepyeong-lots-shorts-3'},
    credits_map='위성  © Mapbox © Maxar · 기록사진  서울역사박물관(공공누리 1유형)', credits_ge='사진  전민조(퍼블릭 도메인, Wikimedia Commons) · 영상  Pexels', site_url='',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
        '서울역사박물관 서울역사아카이브(공공누리 제1유형) — 「청계천변 판자촌」(1969.3.29, H-TRNS-72072-737), 「광주대단지」(1969.12.20, H-TRNS-72079-737), 「광주대단지 모형(축척 1:5000)」(1970.5.8, H-TRNS-54403-741), 「광주대단지 전경」(1970.12.20, H-TRNS-54407-741), 「광주대단지 제1공업단지 기공식」(1971.3.20, H-TRNS-54411-741), 「광주대단지 전경」(1970.12.21, H-TRNS-54409-741), 「광주대단지 제일시장 전경」(1971.3.20, H-TRNS-54410-741), 「8.10 광주대단지 사건」(1971.8.10, H-TRNS-54412~54414-741), 「성남정착단지 모습」(1973.9.26, H-TRNS-81104-748)',
        '전민조, 「Gwangju housing complex 1971-07-05」 · 퍼블릭 도메인 · Wikimedia Commons'],
    yt_intro='경기도 성남 태평동을 하늘에서 보면, 초록·파랑·하얀 지붕이 모자이크처럼 이어져요. 그런데 조각 크기가 거의 다 똑같아요. 한 칸이 스무 평이거든요. 왜 그럴까요? 1969년 서울 청계천에서 밀려난 사람들을 따라 이 언덕을 걸어 봤어요.',
    shorts_desc={'S1': '1969년부터 서울의 판잣집에 살던 사람들을 이 언덕으로 옮기며, 집 대신 땅을 한 집에 20평씩 나눠 줬어요.\n출처: 한국민족문화대백과사전, 민주화운동사전, 주거환경신문',
        'S2': '1970년 12월 광주대단지(지금의 성남)의 모습이에요. 상하수도 시설이 없었고 많은 사람이 천막에서 지냈어요.\n출처: 서울역사아카이브, 한국민족문화대백과사전', 'S3': '옆집과 붙은 20평 땅은 넓힐 수 없어서, 집이 반지하와 2·3층으로 자랐어요.\n출처: 주거환경신문, 경인일보'},
    thumbs=dict(LONG=dict(img=MB + 't5_tilt17.jpg', left=(.62, .5, 1.05), lines=['이 동네', '집터는 왜', '다 스무 평?'], sub='언덕 가득 똑같은 칸 ', accent='20평', credit='위성 Mapbox · Maxar'),
        LONG_B=dict(img=CM + 'z_tents.jpg', left=(.7, .55, 1.0), lines=['성남은', '천막에서', '시작했다'], sub='서울이 옮긴 사람들 ', accent='1970년', credit='사진 서울역사박물관(공공누리 1유형)'),
        LONG_C=dict(img=CM + 't4c.jpg', left=(.6, .5, 1.05), lines=['성남이', '태어난 날'], sub='비 내리던 ', accent='1971.8.10', credit='사진 서울역사박물관(공공누리 1유형)'),
        S1=dict(kind='photo', img=MB + 't3_top17.jpg', credit='위성 Mapbox · Maxar', cx=.55, cy=.5, big='20평', small='언덕 가득 똑같은 집터'),
        S2=dict(kind='photo', img=CM + 'z_tents.jpg', credit='사진 서울역사박물관(공공누리 1유형)', cx=.45, cy=.5, big='1970년', small='천막에서 시작한 도시'),
        S3=dict(kind='photo', img=MB + 't8_tilt2.jpg', credit='위성 Mapbox · Maxar', cx=.5, cy=.5, big='위아래로', small='땅은 그대로, 집만 자랐다')))
def grid_all(at=(0, .1), dur=2.4, cam=None, **o): return A('plan', base=MB + 't3_top17.jpg', cam=cam or [(0, 0, 1383, 650, 1250), ((0, .3), 2.6, 1383, 650, 1750)], items=[g17(at=at, dur=dur, **o)])
LONG = [
  dict(chap=Q0, loc='taepyeong', title=True, attrib=MBA, shots=mb('t3_top17', 1.25), lines=[('초록, 파랑, 하얀 조각을 촘촘히 붙여 놓은 것 같죠.', None), ('경기도 성남, 태평동의 지붕이에요.', None)]),
  dict(chap=Q0, loc='taepyeong', attrib=MBA, note='칸 표시는 이해를 돕는 개략 표시 · 20평 = 약 66㎡', shots=A('plan', base=MB + 't3_top17.jpg', cam=[(0, 0, 1383, 650, 700), ((1, .8), 2.4, 1383, 650, 1750)], items=[
        dict(g17(at=(0, .3), dur=.3, until=(1, .9)), n=N17, m=M17, skip=set((a, b) for a in range(N17) for b in range(M17) if (a, b) != (10, 7)), lw=6, fill=.2), g17(at=(1, .8), dur=2.6, focus=(10, 7), fill=.22), dict(k='label', t='한 칸 20평', xy=(1383, 560), at=(1, .1), until=(1, 1.4), color='brass', size=44)]), lines=[
    ('그런데 조각 크기가, 거의 다 비슷해요.', None), ('한 칸이 스무 평. 이런 집터가 언덕 끝까지 이어져요.', None)]),
  dict(chap=Q0, loc='taepyeong', attrib=MBA, shots=mb('t5_tilt17', 1.18), lines=[('이 동네 집터는 왜, 다 스무 평일까요?', None), ('1969년, 이 언덕에 처음 온 사람들부터 따라가 볼게요.', '천구백육십구년, 이 언덕에 처음 온 사람들부터 따라가 볼게요.')]),
  dict(chap=Q1, loc='cheong', attrib='1969년 청계천변 판자촌' + SA, shots=ph('z_cheong', 1.16), caption=dict(line=0, t1='1969년', t2='서울 청계천변'), lines=[
    ('이야기는 여기가 아니라, 서울 청계천에서 시작돼요.', None), ('개천을 따라, 허가 없이 지은 판잣집이 빼곡했죠.', None)]),
  dict(chap=Q1, loc='cheong', attrib=MBA, note='이동 경로는 개념 표시', shots=A('plan', base=MB + 'far.jpg', light=.8, cam=[(0, 0, FAR(127.05, 37.54)[0], FAR(127.05, 37.54)[1], 2000), ((0, .5), 1.6, FAR(127.075, 37.506)[0], FAR(127.075, 37.506)[1], 2540)], items=[
        dict(k='dot', xy=FAR(127.015, 37.570), at=(0, .2)), dict(k='label', t='서울 청계천', xy=(FAR(127.015, 37.570)[0], FAR(127.015, 37.570)[1] - 60), at=(0, .2)),
        dict(k='line', pts=[FAR(127.015, 37.570), FAR(127.06, 37.525), FAR(127.10, 37.49), FAR(127.137, 37.443)], at=(0, 1.0), dur=2.0), dict(k='label', t='광주대단지(지금의 성남)', xy=(FAR(127.137, 37.443)[0], FAR(127.137, 37.443)[1] + 64), at=(0, 2.6), color='brass')]), lines=[
    ('서울시는 이 집들을 헐고, 사람들을 서울 밖으로 옮기기로 했어요.', None)]),
  dict(chap=Q1, loc='tent', attrib='1970년 광주대단지 모형' + SA, shots=fxp('z_model', [dict(k='ring', xy=(.50, .44), r=(430, 175), ang=-6, at=(1, .1), spot=.5)], zoom=(1.12, 1.30), cy=.35), lines=[
    ('도착한 곳은, 경기도 광주의 산자락. 서울시가 만든 모형이에요.', None), ('이름은 광주대단지. 지금의 성남이죠.', None)]),
  dict(chap=Q1, loc='tent', attrib='1970년 광주대단지 모형' + SA, note='한국민족문화대백과사전 · 민주화운동사전', shots=[('ge', CM + 'z_model_c.jpg', 1.0, 1.22, 0, 0)], lines=[
    ('그런데 집을 지어 준 게 아니었어요. 땅만 나눠 줬죠.', None)]),
  dict(chap=Q1, loc='tent', attrib='1970년 12월 20일 광주대단지' + SA, shots=ph('z_slope', 1.16), caption=dict(line=0, t1='1970년', t2='언덕을 넘는 길'), lines=[
    ('게다가 모형은 반듯해도, 진짜 땅은 가파른 언덕이었어요.', None), ('그 언덕에 자를 대고 그은 것처럼, 길과 집터를 나눴죠.', None)]),
  dict(chap=Q1, loc='taepyeong', attrib=MBA, note='주거환경신문 · 칸 표시는 개략', shots=grid_all(at=(0, .1), dur=2.6, order='rnd', fill=.3), lines=[
    ('한 집에 스무 평씩. 그래서 언덕이, 똑같은 칸으로 쪼개진 거예요.', None), ('그런데 땅만 있으면, 살 수 있었을까요?', None)]),
  dict(chap=Q2, loc='tent', attrib='1970년 12월 21일 광주대단지' + SA, shots=fxp('z_tents', [dict(k='pin', xy=(.38, .73), t='서울시가 준 천막', at=(1, .2), len=110, dx=60)], zoom=(1.0, 1.14), cy=.62), caption=dict(line=0, t1='1970년', t2='12월의 광주대단지'), lines=[
    ('1970년 12월, 그 언덕의 모습이에요.', '천구백칠십년 십이월, 그 언덕의 모습이에요.'), ('검은 지붕은, 서울시가 준 천막이에요.', None)]),
  dict(chap=Q2, loc='tent', attrib='1969년 12월 광주대단지' + SA, note='한국민족문화대백과사전(1971년 6월 조사)', shots=fxp('t1', [dict(k='count', pos=(.06, .30), a=0, b=5, f='{:.0f}%', t='단지 안에서 일자리를 얻은 사람', at=(1, .8))], zoom=(1.0, 1.10), cy=.5), lines=[
    ('처음엔 수도도, 하수도도 없었어요.', None), ('일하려는 사람 가운데, 동네 안에서 일자리를 얻은 건 5퍼센트뿐이었죠.', '일하려는 사람 가운데, 동네 안에서 일자리를 얻은 건 오 퍼센트뿐이었죠.')]),
  dict(chap=Q2, loc='tent', attrib='1971년 3월 20일 제1공업단지 준공식' + SA, note='서울역사아카이브', shots=ph('z_fac', 1.14), caption=dict(line=0, t1='1971년', t2='공업단지 준공식'), lines=[
    ('이듬해 봄 공업단지가 문을 열던 날엔, 3만 명이 모였다고 해요.', '이듬해 봄 공업단지가 문을 열던 날엔, 삼만 명이 모였다고 해요.'), ('일자리가, 그만큼 간절했던 거죠.', None)]),
  dict(chap=Q2, loc='tent', attrib='1971년 7월 5일 광주대단지' + KDJ, note='한국민족문화대백과사전(1971년 8월경 15~17만 명)', shots=fxp('u1', [dict(k='count', pos=(.06, .30), a=0, b=15, f='{:.0f}만 명+', t='1971년 여름 인구', at=(0, 1.2))], zoom=(1.0, 1.12), cy=.75), lines=[
    ('그래도 사람은 계속 왔어요. 1971년 여름엔, 15만 명이 넘었죠.', '그래도 사람은 계속 왔어요. 천구백칠십일년 여름엔, 십오만 명이 넘었죠.')]),
  dict(chap=Q2, loc='tent', attrib='1971년 8월 10일' + SA, shots=ph('t2c', 1.15), caption=dict(line=1, t1='1971년', t2='8월 10일'), lines=[
    ('그런데 서울시가 땅값을 올리고, 한꺼번에 내라고 해요.', None), ('그리고 8월 10일. 비 내리는 언덕에, 사람들이 모였어요.', '그리고 팔월 십일. 비 내리는 언덕에, 사람들이 모였어요.')]),
  dict(chap=Q2, loc='tent', attrib='1971년 8월 10일' + SA, note='한국민족문화대백과사전 · 참가 인원은 추정', shots=fxp('t4c', [dict(k='count', pos=(.06, .30), a=0, b=6, f='3만~{:.0f}만 명', t='이날 모인 사람(추정)', at=(0, .3), size=100)], zoom=(1.0, 1.12), cy=.6), lines=[
    ('3만에서 6만 명. 언덕길이 사람으로 가득 찼죠.', '삼만에서 육만 명. 언덕길이 사람으로 가득 찼죠.'), ('그날 서울시장이 협상에 나섰고, 요구를 받아들였어요.', None)]),
  dict(chap=Q2, loc='taepyeong', attrib='1973년 9월 성남정착단지' + SA, shots=ph('z_houses', 1.15), caption=dict(line=0, t1='1973년', t2='성남시가 된 해'), lines=[
    ('사람을 옮기는 일은 멈췄고, 2년 뒤 이곳은 성남시가 돼요.', '사람을 옮기는 일은 멈췄고, 이 년 뒤 이곳은 성남시가 돼요.'), ('스무 평 땅은, 버텨 낸 사람들의 집터가 됐죠.', None), ('그럼 오십 년이 지난 지금도, 왜 스무 평일까요?', None)]),
  dict(chap=Q3, loc='alley', attrib=SELF, note='실제 축척과 다름', shots=A('slope', **SLOPE, steps=dict(house=(0, 0), limit=(0, 1.6), base=1, up=2), width=(0, .4), labels=[dict(t='반지하', at=(1, .8), until=(2, .4), j=3, dy=.42), dict(t='2층 · 3층', at=(2, 1.4), j=3, dy=-3.45, color='brass')]), lines=[
    ('땅은 옆으로 늘어날 수 없어요. 바로 옆이, 남의 집이니까요.', None), ('그래서 집은 아래로, 반지하를 파고,', None), ('위로, 2층 3층을 올렸어요.', '위로, 이 층 삼 층을 올렸어요.'), ('칸은 그대로 두고, 집만 자란 거예요.', None)]),
  dict(chap=Q3, loc='alley', attrib=MBA, note='주거환경신문 · 태평3 구역 등 1,497필지 가운데 1,158필지 · 빨간 칸은 비율 표시', shots=A('plan', base=MB + 't2_top16.jpg', dim=.25, cam=[(0, 0, 1270, 640, 1500), ((0, .3), 3, 1270, 640, 1250)], items=[
        dict(k='grid', q=Q16, n=44, m=30, at=(0, .1), dur=1.6, fill=.12, share=.774, share_at=(1, .1), lw=1.4), dict(k='count', pos=(.06, .28), a=0, b=77.4, f='{:.1f}%', t='새로 짓기 어려운 집터', at=(1, .3))]), lines=[
    ('새로 짓기도 쉽지 않아요. 태평3 구역 등을 조사해 보니,', '새로 짓기도 쉽지 않아요. 태평 삼 구역 등을 조사해 보니,'), ('열에 여덟 가까이가, 너무 작거나 모양이 나쁜 땅이었거든요.', None)]),
  dict(chap=Q3, loc='taepyeong', attrib='성남 분당 · ' + MBA, shots=mb('t6_bundang', 1.16), lines=[
    ('같은 성남이라도, 남쪽 분당은 전혀 달라요.', None), ('분당은 아파트 단지째로, 크게 나눈 땅이고,', None), ('여긴 사람 수대로, 잘게 나눈 땅이거든요.', None)]),
  dict(chap=Q3, loc='alley', attrib=MBA, shots=mb('t8_tilt2', 1.16), lines=[('크게 지으려면, 옆집 그 옆집까지 한마음이어야 해요.', None), ('그래서 스무 평짜리 칸이, 오십 년을 살아남았죠.', None)]),
  dict(chap=Q4, loc='tent', attrib='1971년 8월 10일' + SA, note='한국민족문화대백과사전 · 2021년 3월 성남시', shots=ph('t3c', 1.14), lines=[
    ('그런데 광주대단지 사건이라 부르던 그날의 이름이, 이제 달라졌어요.', None), ('2021년 성남시는, 민권운동이라 부르기로 했죠.', '이천이십일년 성남시는, 민권운동이라 부르기로 했죠.')]),
  dict(chap=Q4, loc='tent', attrib='1971년 3월 광주대단지 제일시장' + SA, shots=ph('z_market', 1.16), lines=[
    ('그날 사람들이 지킨 건, 벽돌을 쌓아 올리던 이 스무 평이었어요.', None)]),
  dict(chap=Q4, loc='alley', attrib='영상 Pexels · 서울 주택가 참고 영상', note='LH 보도자료(2023.12) · 계획은 바뀔 수 있음', shots=[clip('30975010', 12)], lines=[
    ('이 언덕도 곧 달라져요.', None), ('2031년을 목표로, 재개발이 준비되고 있거든요.', '이천삼십일년을 목표로, 재개발이 준비되고 있거든요.')]),
  dict(chap=Q5, loc='taepyeong', attrib=MBA, shots=mb('t2_top16', 1.2), lines=[('다시, 태평동이에요. 이 동네 집터는 왜, 다 스무 평일까요?', None)]),
  dict(chap=Q5, loc='cheong', attrib='1969년 청계천변 판자촌' + SA, shots=ph('z_cheong', 1.1), lines=[('서울에서 밀려난 사람들에게,', None)]),
  dict(chap=Q5, loc='taepyeong', hold=0, attrib=MBA, note='칸 표시는 개략', shots=grid_all(at=(0, 0), dur=1.4, cam=[(0, 0, 1383, 650, 1300)], fill=.3), lines=[('집 대신 땅을, 스무 평씩 나눠 줬고,', None)]),
  dict(chap=Q5, loc='tent', attrib='1971년 8월 10일' + SA, shots=ph('t4c', 1.1), lines=[('사람들은 그 땅을, 비를 맞으며 지켜 냈고,', None)]),
  dict(chap=Q5, loc='alley', hold=0, attrib=SELF, note='실제 축척과 다름', shots=A('slope', **SLOPE, steps=dict(house=PAST, limit=PAST, base=(0, .3), up=(0, .7))), lines=[('칸은 그대로 둔 채, 집을 위아래로 키웠어요.', None)]),
  dict(chap=Q5, loc='taepyeong', attrib=MBA, shots=mb('t5_tilt17', 1.15), lines=[('스무 평은, 도시가 그은 선이자 사람들이 버틴 자리예요.', None)]),
  dict(chap=Q5, loc='taepyeong', end=True, attrib='영상 Pexels · 서울 주택가 참고 영상', shots=[clip('30975010', 20)], lines=[('여러분 동네의 집터는, 어떤 모양인가요? 댓글로 알려 주세요.', None)]),
]
S1 = [
  dict(tag='성남 태평동', attrib='위성 Mapbox · Maxar', loc='taepyeong', shots=[('ge', MB + 't3_top17.jpg', 1.0, 1.25, 0, 0)], lines=[('이 동네 집터는, 거의 다 크기가 같아요.', None, '크기가 같아요')]),
  dict(tag='한 칸 20평', attrib='위성 Mapbox · Maxar · 칸은 개략', shots=A('plan', base=MB + 't3_top17.jpg', cam=[(0, 0, 1383, 650, 500)], cam_v=[(0, 0, 1383, 650, 400), ((0, .5), 1.8, 1383, 650, 640)], items=[g17(at=(0, .1), dur=1.8, focus=(10, 7), fill=.28)]), lines=[('한 칸이 스무 평, 언덕 끝까지 이어지죠.', None, '스무 평')]),
  dict(tag='1969년 청계천', attrib='서울역사박물관 · 공공누리 1유형', loc='cheong', shots=[('ge', CM + 'z_cheong.jpg', 1.0, 1.15, 0, 0)], lines=[('서울 판잣집에서 밀려난 사람들을, 이 언덕으로 옮기면서', None, '밀려난')]),
  dict(tag='광주대단지 모형', attrib='서울역사박물관 · 공공누리 1유형', loc='tent', shots=[('ge', CM + 'z_model_c.jpg', 1.0, 1.2, 0, 0)], lines=[('집 대신, 땅만 스무 평씩 나눠 줬거든요.', None, '땅만')]),
  dict(tag='1970년 12월', attrib='서울역사박물관 · 공공누리 1유형', loc='tent', end=True, shots=[('ge', CM + 'z_tents.jpg', 1.0, 1.15, 0, 0)], lines=[('땅만 받고 어떻게 살았을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='1970년 12월', attrib='서울역사박물관 · 공공누리 1유형', loc='tent', shots=[('ge', CM + 'z_tents.jpg', 1.0, 1.18, 0, 0)], lines=[('여기가 지금의, 경기도 성남이에요.', None, '성남')]),
  dict(tag='광주대단지', attrib='전민조 · 퍼블릭 도메인', loc='tent', shots=[('ge', CM + 'u1.jpg', 1.0, 1.15, 0, 0)], lines=[('물도 일자리도 없는 천막 언덕에, 15만 명이 살았죠.', '물도 일자리도 없는 천막 언덕에, 십오만 명이 살았죠.', '15만 명')]),
  dict(tag='1971년 8월 10일', attrib='서울역사박물관 · 공공누리 1유형', loc='tent', shots=[('ge', CM + 't2c.jpg', 1.0, 1.15, 0, 0)], lines=[('그런데 땅값을 올려, 한꺼번에 내라고 했어요.', None, '땅값')]),
  dict(tag='1971년 8월 10일', attrib='서울역사박물관 · 공공누리 1유형', loc='tent', shots=[('ge', CM + 't4c.jpg', 1.0, 1.15, 0, 0)], lines=[('비 내리던 8월 10일, 수만 명이 언덕을 메웠고,', '비 내리던 팔월 십일, 수만 명이 언덕을 메웠고,', '수만 명')]),
  dict(tag='1973년 성남', attrib='서울역사박물관 · 공공누리 1유형', loc='taepyeong', end=True, shots=[('ge', CM + 'z_houses.jpg', 1.0, 1.15, 0, 0)], lines=[('2년 뒤 성남시가 됐어요. 그 땅의 지금은, 본편에서!', '이 년 뒤 성남시가 됐어요. 그 땅의 지금은, 본편에서!', '성남시')]),
]
S3 = [
  dict(tag='성남 태평동', attrib='위성 Mapbox · Maxar', loc='alley', shots=[('ge', MB + 't8_tilt2.jpg', 1.0, 1.2, 0, 0)], lines=[('오십 년 동안, 땅은 그대로인데 집만 자란 동네예요.', None, '집만')]),
  dict(tag='비탈 골목', attrib='브동산 자체 제작 도식 · 실제 축척과 다름', shots=A('slope', **SLOPE, steps=dict(house=PAST, limit=(0, .3)), width=PAST), lines=[('스무 평 땅 옆은, 바로 남의 집이거든요.', None, '스무 평')]),
  dict(tag='비탈 골목', attrib='브동산 자체 제작 도식 · 실제 축척과 다름', shots=A('slope', **SLOPE, steps=dict(house=PAST, limit=PAST, base=(0, .2), up=(0, 1.5)), width=PAST), lines=[('그래서 아래로 반지하, 위로 2층 3층을 올렸죠.', '그래서 아래로 반지하, 위로 이 층 삼 층을 올렸죠.', '위로')]),
  dict(tag='성남 태평동', attrib='위성 Mapbox · Maxar', loc='alley', end=True, shots=[('ge', MB + 't5_tilt17.jpg', 1.0, 1.2, 0, 0)], lines=[('왜 하필 스무 평이었는지는, 본편에서 이어져요.', None, '왜 하필')]),
]
TAGS = ['성남', '태평동', '광주대단지', '성남 원도심', '청계천 판자촌', '20평', '성남 역사', '재개발', '우리 도시 이야기', '도시이야기', '브동산']
SOURCES = [
    ('한국민족문화대백과사전 「광주대단지사건」 — 1969년 9월 1일 이주 시작, 1971년 8월경 15~17만 명, 상하수도 시설 없음, 취업대상자의 5%만 단지 안에서 직업(1971년 6월 조사), 토지대금 인상·일시상환, 8월 10일 3만~6만 명(추정), 당일 협상, 이주 중지, 2021년 성남시 명칭 변경', 'https://encykorea.aks.ac.kr/Article/E0067775'),
    ('민주화운동사전 「광주대단지」 — 가구당 대지 20평 불하 약속', 'https://dict.kdemo.or.kr/entry/150'),
    ('주거환경신문 — 태평3 구역 등 1,497필지 중 1,158필지(77.4%)가 과소·부정형·세장형, 20평형 분양지로 계획', 'http://www.rcnews.co.kr/news/articleView.html?idxno=31239'),
    ('서울역사아카이브 H-TRNS-54415-741 — 1971년 8월 12일 서울시장이 주민대표를 만나 요구를 받아들이겠다고 함', 'https://museum.seoul.go.kr/archive/NR_index.do'),
    ('서울역사아카이브 H-TRNS-81104-748 — 1973년 9월 성남정착단지, 천막과 새 주택이 섞인 모습', 'https://museum.seoul.go.kr/archive/NR_index.do'),
    ('서울역사아카이브 H-TRNS-54411-741 — 1971년 3월 20일 제1공업단지 준공식, 3만여 명 참석', 'https://museum.seoul.go.kr/archive/NR_index.do'),
    ('경인일보 — 산비탈에 빼곡한 붉은 벽돌 다세대주택과 반지하(태평동 골목)', 'https://www.kyeongin.com/article/1566548'),
    ('LH 보도자료(2023.12) — 태평3·신흥3 구역 순환정비 재개발, 2031년 준공 목표(계획은 바뀔 수 있음)', 'https://www.lh.or.kr/'),
    ('※ 상환 조건의 정확한 평당 가격은 출처마다 달라 영상에 쓰지 않음', ''),
]
