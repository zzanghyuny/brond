# -*- coding: utf-8 -*-
"""브동산 우리 도시 이야기 3편 북촌(서울) — 2026.12.31. 방식은 잠실 v2.
질문: 북촌 한옥은 왜 다 비슷하게 생겼을까? → 조선이 아니라 1930년대 새집 → 큰 집터를 대여섯으로 나눠 한꺼번에 → 자리를 지키려고"""
import sys; sys.path.insert(0, '/home/claude/brond/scripts/dosi/lib')
from krx import *
k = K('bc6'); clip, ph, mb, fxp, fx = k.clip, k.ph, k.mb, k.fxp, k.fx; CM, MB = k.CM, k.MB; GEOP = '/home/claude/brond/scripts/dosi/ep36-bukchon/geo.json'
BAS = '사진 Basile Morin · CC BY-SA 4.0' + WC; BG_ = '사진 Bgag · CC0' + WC
YARD = [(92, 350), (87, 505), (83, 647), (303, 327), (380, 348), (700, 497), (825, 488), (953, 447), (683, 753), (583, 775), (933, 713), (747, 708), (533, 642), (642, 633), (1083, 808), (1075, 942), (883, 1067), (1092, 1042), (333, 942), (297, 833), (90, 420), (88, 570), (220, 302), (285, 425), (375, 475), (215, 540), (235, 645), (350, 610), (520, 550), (635, 385), (795, 375), (715, 605), (865, 590), (240, 720), (320, 715), (455, 775), (800, 825), (345, 1040), (225, 1065), (965, 975), (985, 1060), (1040, 590)]
JN = lambda lo, la: px(lo, la, (126.9870, 37.5700), 13.5, (2560, 1440))
CHG = [JN(126.9780, 37.5692), JN(126.9900, 37.5687), JN(127.0050, 37.5692), JN(127.0200, 37.5712)]
def yards(at0, step=.05, **o): return [dict(k='sq', xy=p, at=(at0[0], at0[1] + j * step), **o) for j, p in enumerate(YARD)]
def jong(steps, cam): return A('plan', base=MB + 'jn.jpg', light=.78, cam=cam, items=steps)
C_N = dict(k='label', t='북쪽 · 조선인이 많던 동네', xy=JN(126.9870, 37.5773), at=(1, 1.4), size=38); C_S = dict(k='label', t='남쪽 · 일본인이 많던 동네', xy=JN(126.9870, 37.5630), at=(1, .1), size=38)
ARW = [dict(k='line', pts=[JN(a, 37.5640), JN(b, 37.5755)], at=(2, .3 + .2 * j), dur=1.6, color=(0xE0, 0x6A, 0x50), w=9, arrow=True) for j, (a, b) in enumerate(((126.980, 126.9805), (126.987, 126.9865), (126.994, 126.9925)))]
CH = dict(k='line', pts=CHG, at=(0, .8), dur=1.8, color=(0x5C, 0xA9, 0xD6), w=7); CHL = dict(k='label', t='청계천', xy=JN(127.0085, 37.5712), at=(0, 1.8), size=34)
Q0 = '첫 질문'; Q1 = '1  정말 조선 시대 집일까'; Q2 = '2  큰 집은 어디로 갔을까'; Q3 = '3  왜 서둘러 지었을까'; Q4 = '반전  가장 새로운 집'; Q5 = '다시 북촌로 11길에서'
EP = dict(BASE, question_key='비슷', ask='북촌 한옥은 왜 다 비슷하게 생겼을까?', series_label='우리 도시 이야기 3편',
    story=['북촌 한옥은 왜 다 비슷하게 생겼을까?', '→ 골목을 채운 작은 한옥은 조선 시대가 아니라 1930년대에 지은 새집이었다 → 그럼 원래 있던 큰 집은 어디로 갔을까?',
           '→ 매물로 나온 큰 집터를 정세권이 사들여 대여섯 개로 나누고, 같은 모양의 작은 한옥을 한꺼번에 지었다 → 왜 그렇게 서둘렀을까?',
           '→ 일본인 동네가 청계천 북쪽으로 넓어지자, 조선 사람이 살 자리를 지키려 했다', '→ 반전: 전통처럼 보이는 이 집들은 유리문과 함석을 쓴 그 시절 최신식 집이었다', '답: 큰 집터를 똑같이 나눠, 자리를 지키려고 한꺼번에 지은 집이라서'],
    no=36, city='북촌', country='서울', slug='bukchon', key='bc', series_id='KCITY-003-BUKCHON',
    title='북촌 한옥은 왜 다 비슷하게 생겼을까', subtitle='백 년 전 새 동네, 북촌 이야기', yt_title='북촌 한옥은 왜 다 비슷하게 생겼을까 | 북촌(서울) · 우리 도시 이야기',
    title_options=['북촌 한옥은 왜 다 비슷하게 생겼을까 (추천)', '북촌 한옥마을은 조선 시대 마을이 아니다', '큰 집 한 채를 여섯으로 나눈 사람', '백 년 전 서울의 최신식 집', '한옥으로 자리를 지킨 건축왕'],
    shorts={'S1': ('북촌은', '새 동네였다'), 'S2': ('큰 집 하나를', '여섯으로'), 'S3': ('한옥으로', '막아선 사람')},
    shorts_title={'S1': '북촌 한옥, 조선 시대 집이 아니에요 | 북촌(서울) · 우리 도시 이야기', 'S2': '큰 집 한 채가 작은 한옥 여섯 채가 됐다 | 북촌(서울) · 우리 도시 이야기', 'S3': '한옥을 지어 동네를 지킨 건축왕 | 북촌(서울) · 우리 도시 이야기'},
    minimap_img=(MB + 'wide.jpg', (126.9850, 37.5790), 14.4, (2560, 1920)), px=k.PXD, geo=GEOP, work='/home/claude/work/ep36n/', center=(126.9842, 37.5826), stops=[('bukchon', '북촌로 11길')], minimap_bounds=(126.93, 37.54, 127.04, 37.60),
    names={'LONG': 'bukchon-hanok-youtube', 'S1': 'bukchon-hanok-shorts-1', 'S2': 'bukchon-hanok-shorts-2', 'S3': 'bukchon-hanok-shorts-3'},
    credits_map='위성  © Mapbox © Maxar · 도식  브동산 자체 제작', credits_ge='사진  Wikimedia Commons(CC 사진) · 영상  Pexels', site_url='',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
        'Basile Morin, 「Traditional hanok houses at golden hour in Bukchon Hanok Village in Seoul」「Bukchon-ro 11-gil street with hanok houses at sunrise」「Bukchon-ro 11-gil street with hanok houses and blue sky」「Gyedong-gil street with climbing plants at golden hour」 · CC BY-SA 4.0 · Wikimedia Commons',
        'Bgag, 「Bukchon Hanok Village 01·03·05·06」 · CC0 · Wikimedia Commons', 'Stevenliuyi, 「Bukchon Hanok Village in Seoul」 · CC BY-SA 4.0 · Wikimedia Commons', 'Gaël Chardon, 「Korea-Seoul-Bukchon-13」 · CC BY-SA 2.0 · Wikimedia Commons',
        'Jjw, 「백인제 가옥의 솟을대문」 · CC BY-SA 4.0 · Wikimedia Commons', '서울역사박물관, 「계동 한옥」(1976년) · 공공누리 제1유형 · Wikimedia Commons'],
    yt_intro='서울 북촌 한옥마을은 조선 시대 마을처럼 보여요. 그런데 하늘에서 보면 집 크기도, 마당 자리도 도장을 찍은 것처럼 비슷해요. 왜 그럴까요? 북촌로 11길에서 백 년 전으로 올라가, 큰 집터를 여섯으로 나눈 사람의 이야기를 따라가 봤어요.',
    shorts_desc={'S1': '북촌 골목을 채운 작은 한옥은 대부분 1930년대에 지은 집이에요.\n출처: 서울시 내 손안에 서울, 서울한옥포털', 'S2': '건양사를 세운 정세권이 큰 집터를 사들여 대여섯 개로 나누고 작은 한옥을 지었어요.\n출처: 서울시 내 손안에 서울(북촌 한옥역사관)',
        'S3': '일본인 동네가 청계천 북쪽으로 넓어지던 때, 정세권은 한옥을 대량으로 지어 조선 사람이 살 자리를 만들었어요.\n출처: 서울시 보도자료(2019.4), 내 손안에 서울'},
    thumbs=dict(LONG=dict(img=CM + 'c3.jpg', left=(.62, .45, 1.0), lines=['북촌 한옥은', '왜 다 비슷하게', '생겼을까'], sub='조선이 아니라 ', accent='1930년대', credit='사진 Basile Morin · CC BY-SA 4.0'),
        LONG_B=dict(img=MB + 'b3_top18_l.jpg', left=(.5, .4, 1.15), lines=['도장 찍은', '것처럼', '닮은 집'], sub='큰 집 하나를 ', accent='여섯 채로', credit='위성 Mapbox · Maxar'),
        LONG_C=dict(img=CM + 'c6.jpg', left=(.6, .5, 1.0), lines=['백 년 전', '서울의', '새 동네'], sub='한 해에 지은 한옥 ', accent='300채', credit='사진 Stevenliuyi · CC BY-SA 4.0'),
        S1=dict(kind='photo', img=CM + 'c2.jpg', credit='사진 Basile Morin · CC BY-SA 4.0', cx=.2, cy=.5, big='1930년대', small='북촌 한옥이 지어진 때'),
        S2=dict(kind='photo', img=MB + 'b3_top18_l.jpg', credit='위성 Mapbox · Maxar', cx=.5, cy=.4, big='여섯 채', small='큰 집 한 채를 나눠서'),
        S3=dict(kind='photo', img=CM + 'b5.jpg', credit='사진 Bgag · CC0', cx=.7, cy=.5, big='300채', small='한 해에 지은 한옥')))
LONG = [
  dict(chap=Q0, loc='bukchon', title=True, attrib='북촌로 11길 · ' + BAS, shots=ph('c2', 1.18), lines=[('서울 북촌 한옥마을이에요. 조선 시대로 걸어 들어온 것 같죠.', None)]),
  dict(chap=Q0, loc='bukchon', attrib='가회동 · ' + MBA, note='네모는 한옥 마당의 대략 위치', shots=A('plan', base=MB + 'b3_top18.jpg', cam=[(0, 0, 600, 640, 1000), ((0, .4), 3, 620, 660, 1400)], items=yards((1, .1)) + [dict(k='label', t='집마다 가운데 네모난 마당', xy=(620, 440), at=(1, 1.6), color='brass', size=36)]), lines=[
    ('그런데 하늘에서 보면, 조금 이상해요.', None), ('집 크기도, 마당 자리도, 도장을 찍은 것처럼 비슷하거든요.', None)]),
  dict(chap=Q0, loc='bukchon', attrib='북촌로 11길 · ' + BAS, shots=ph('c3', 1.16), lines=[('북촌 한옥은 왜, 다 비슷하게 생겼을까요?', None), ('이 언덕길에서, 백 년 전으로 올라가 볼게요.', None)]),
  dict(chap=Q1, loc='baek', attrib='백인제 가옥 · 사진 Jjw · CC BY-SA 4.0' + WC, shots=ph('c9', 1.14), lines=[('먼저, 근처의 큰 집부터 볼게요. 1913년에 지은 백인제 가옥이에요.', '먼저, 근처의 큰 집부터 볼게요. 천구백십삼년에 지은 백인제 가옥이에요.')]),
  dict(chap=Q1, loc='jongno', attrib=MBA, shots=fx(('img', MB + 'b1_tilt.jpg'), [dict(k='pin', xy=(.09, .50), t='경복궁', at=(0, .2), len=110, dx=60), dict(k='pin', xy=(.93, .52), t='창덕궁', at=(0, .5), len=110, dx=-60), dict(k='pin', xy=(.47, .33), t='북촌', at=(0, 1.0), len=110, color='brass', size=42)], zoom=(1.0, 1.10)), lines=[
    ('북촌은 두 궁궐 사이, 종로와 청계천의 북쪽 마을이라는 뜻이에요.', None)]),
  dict(chap=Q1, loc='gahoe', attrib=SELF, note='위에서 본 개념도 · 실제 집 배치와 다름', shots=A('hanok', steps=dict(big=(0, 0)), labels=[dict(t='큰 집 한 채', at=(0, .8), uv=(.5, .085))]), lines=[('원래 북촌엔 이렇게, 넓은 마당을 거느린 큰 집이 많았어요.', None)]),
  dict(chap=Q1, loc='jongno', attrib='창덕궁 · ' + PEX, shots=[clip('40156295', 0)], lines=[('궁궐이 바로 옆이라, 벼슬 높은 집안이 모여 살았거든요.', None)]),
  dict(chap=Q1, loc='gahoe', attrib='1976년 계동 한옥 · 서울역사박물관(공공누리 1유형)' + WC, note='서울시 · 한국관광공사', shots=ph('bk', 1.16), caption=dict(line=0, t1='1976년', t2='계동 골목'), lines=[
    ('그런데 골목을 채운 작은 한옥은 달라요.', None), ('거의 다, 1930년대에 지은 집이에요.', '거의 다, 천구백삼십년대에 지은 집이에요.'), ('조선 시대 집이 아니라, 일제강점기의 새집이었던 거죠.', None), ('그럼 큰 집들은, 다 어디로 갔을까요?', None)]),
  dict(chap=Q2, loc='gahoe', attrib='북촌 전경 · 사진 Gaël Chardon · CC BY-SA 2.0' + WC, note='서울한옥포털 「정세권, 북촌을 짓다」', shots=ph('c5', 1.12), lines=[
    ('나라를 잃고 혼란이 이어지자, 큰 집들이 하나둘 매물로 나왔어요.', None), ('그 땅을 사들인 사람이 있었어요. 건축왕이라 불린, 정세권이에요.', None)]),
  dict(chap=Q2, loc='gahoe', attrib='북촌 골목 · ' + BG_, note='문화일보 · 서울시 내 손안에 서울', shots=ph('b6', 1.14), lines=[
    ('경남 고성에서 올라온 그는, 1920년 건양사라는 회사를 세웠어요.', '경남 고성에서 올라온 그는, 천구백이십년 건양사라는 회사를 세웠어요.'), ('땅을 사서, 나누고, 지어서 파는. 지금의 부동산 개발 회사였죠.', None)]),
  dict(chap=Q2, loc='gahoe', attrib=SELF, note='위에서 본 개념도 · 나눈 수와 배치는 집터마다 다름', shots=A('hanok', steps=dict(big=PAST, cut=(0, .5), small=(1, .1), street=(2, .1)), labels=[dict(t='큰 집터 하나', at=PAST, until=(1, 0), uv=(.5, .085)), dict(t='작은 한옥 여섯 채', at=(1, .8), until=(2, .1), uv=(.5, .085), color='brass')]), lines=[
    ('그는 큰 집터 하나를, 대여섯 개로 나눴어요.', None), ('그 자리에 작은 한옥을, 나란히 지었죠.', None), ('한 채씩이 아니라, 한꺼번에요. 그러니 닮을 수밖에요.', None)]),
  dict(chap=Q2, loc='bukchon', attrib='가회동 골목 · ' + BAS, note='서울시 내 손안에 서울', shots=fxp('c1', [dict(k='pin', xy=(.58, .39), t='짧아진 처마', at=(0, 1.2), len=150, dx=80), dict(k='pin', xy=(.62, .57), t='벽돌로 두른 담', at=(1, .4), len=120, dx=150), dict(k='pin', xy=(.40, .52), t='길에 바짝 붙은 대문', at=(1, 1.6), len=-150, dx=-170)], zoom=(1.0, 1.08), cy=.55), lines=[
    ('나무는 미리 규격에 맞춰 자르고, 처마는 짧게 줄였어요.', None), ('좁은 땅에 맞춰, 담과 대문은 길가에 바짝 붙였고요.', None)]),
  dict(chap=Q2, loc='bukchon', attrib='북촌 한옥 대문 · ' + BG_, note='문화일보 · 서울경제', shots=fxp('b3', [dict(k='count', pos=(.06, .30), a=0, b=300, f='{:.0f}채', t='한 해에 지은 한옥', at=(0, .4))], zoom=(1.0, 1.10)), lines=[
    ('한창때는 한 해에, 300채를 지었다고 해요.', '한창때는 한 해에, 삼백 채를 지었다고 해요.'), ('그런데 왜 그렇게, 서둘러 지었을까요?', None)]),
  dict(chap=Q3, loc='jongno', attrib=MBA, note='청계천과 동네 구분은 개략 표시', shots=jong([CH, CHL, C_S, C_N] + ARW, [(0, 0, 1280, 720, 1500), ((0, .5), 2.4, 1280, 720, 1900)]), lines=[
    ('그때 서울은, 청계천을 사이에 두고 나뉘어 있었어요.', None), ('남쪽엔 일본인이, 북쪽엔 조선인이 많이 살았죠.', None), ('그런데 일본인 동네가, 점점 북쪽으로 넓어지기 시작해요.', None)]),
  dict(chap=Q3, loc='bukchon', attrib='북촌로 11길 · ' + BG_, note='서울시 보도자료(2019.4)', shots=ph('b5', 1.14), lines=[
    ('종로에 발붙이지 못하게 해야 한다. 정세권의 생각이었어요.', None), ('그래서 총칼 대신, 한옥을 지은 거예요.', None)]),
  dict(chap=Q3, loc='bukchon', attrib='북촌로 11길 · ' + BG_, note='서울한옥포털 · 일제강점기 경성의 주거 부족률', shots=fxp('b1', [dict(k='count', pos=(.06, .30), a=0, b=15.15, f='{:.2f}%', t='집이 모자란 한국인', at=(0, .5)), dict(k='count', pos=(.60, .30), a=0, b=2.74, f='{:.2f}%', t='집이 모자란 일본인', at=(0, 1.6))], zoom=(1.0, 1.08)), lines=[
    ('집이 없는 사람도 많았어요. 일본인보다 다섯 배 넘게 모자랐죠.', None), ('큰 집 한 채를 여섯으로 나누면, 여섯 집이 살 수 있었어요.', None)]),
  dict(chap=Q3, loc='bukchon', attrib='북촌로 11길 · ' + BG_, note='프레시안 · 서민 분양에 월부를 받은 기록', shots=ph('b5_g', 1.12), lines=[('집값도 한꺼번에 받지 않고, 다달이 나눠 내게 했고요.', None)]),
  dict(chap=Q3, loc='jongno', attrib=MBA, note='문화일보 · 서울시 · 위치는 동네 대략 표시', shots=jong([x for j, (n, lo, la) in enumerate((('북촌', 126.9842, 37.5826), ('익선동', 126.9895, 37.5744), ('창신동', 127.0125, 37.5745), ('서대문', 126.9660, 37.5675))) for x in (dict(k='dot', xy=JN(lo, la), at=(0, .3 + .45 * j)), dict(k='label', t=n, xy=(JN(lo, la)[0], JN(lo, la)[1] - 58), at=(0, .3 + .45 * j), color='brass' if j == 0 else 'ink', size=38))], [(0, 0, 1330, 500, 1700), ((0, .2), 3, 1300, 520, 2150)]), lines=[
    ('북촌에서 익선동, 창신동, 서대문까지.', None), ('이런 한옥 동네가, 도성 안팎으로 번졌어요.', None), ('지금 서울에 남은 한옥 골목 상당수가, 이때 생긴 거예요.', None)]),
  dict(chap=Q4, loc='gahoe', attrib='계동길 · ' + BAS, note='서울시 내 손안에 서울', shots=ph('d1', 1.16), lines=[
    ('그런데 이 집들은, 옛집을 흉내 낸 게 아니었어요.', None), ('대청엔 유리문을 달고, 처마 끝엔 함석을 댔죠.', None), ('그 시절엔, 최신식 집이었어요.', None)]),
  dict(chap=Q4, loc='gahoe', attrib='북촌 지붕 · 사진 Stevenliuyi · CC BY-SA 4.0' + WC, shots=ph('c6', 1.14), lines=[('우리가 전통이라 부르는 풍경이, 백 년 전엔 새 동네였던 거예요.', None)]),
  dict(chap=Q4, loc='bukchon', attrib='북촌로 11길 문패 · ' + BG_, note='서울시 내 손안에 서울 · 문화일보', shots=ph('b8', 1.12), lines=[
    ('정세권은 번 돈으로, 조선어학회에 회관을 지어 줬어요.', None), ('그리고 1942년, 끌려가 고문을 당하고 재산도 빼앗겼죠.', '그리고 천구백사십이년, 끌려가 고문을 당하고 재산도 빼앗겼죠.'), ('하지만 그가 지은 집들은, 남았어요.', None)]),
  dict(chap=Q4, loc='bukchon', attrib='북촌로 11길 · ' + BAS, note='종로구 · 관광객 방문 시간 제한(2025.3.1부터 과태료)', shots=fxp('c3', [dict(k='count', pos=(.06, .30), a=10, b=17, f='10시~{:.0f}시', t='관광객이 다닐 수 있는 시간', at=(0, .5), size=96)], zoom=(1.12, 1.22), cy=.6), lines=[
    ('지금 이 골목은, 관광객이 다닐 수 있는 시간을 정해 뒀어요.', None), ('여전히, 사람이 사는 동네니까요.', None)]),
  dict(chap=Q5, loc='bukchon', attrib='북촌로 11길 · ' + BAS, shots=ph('c2', 1.12), lines=[('다시, 북촌로 11길이에요. 북촌 한옥은 왜, 다 비슷하게 생겼을까요?', '다시, 북촌로 십일길이에요. 북촌 한옥은 왜, 다 비슷하게 생겼을까요?')]),
  dict(chap=Q5, loc='gahoe', hold=0, attrib=SELF, note='위에서 본 개념도', shots=A('hanok', steps=dict(big=PAST, cut=(0, -.6), small=(0, .5), street=(0, 2.0))), lines=[('큰 집터를 똑같이 나눠, 한꺼번에 지었기 때문이에요.', None)]),
  dict(chap=Q5, loc='jongno', hold=0, attrib=MBA, note='동네 구분은 개략 표시', shots=jong([dict(CH, at=PAST), dict(CHL, at=PAST)] + [dict(a, at=(0, .1 + .15 * j), dur=1.2) for j, a in enumerate(ARW)], [(0, 0, 1280, 720, 1700)]), lines=[('밀려오는 힘 앞에서, 살던 자리를 지키려고요.', None)]),
  dict(chap=Q5, loc='gahoe', attrib='가회동 골목 · ' + BAS, shots=ph('c1', 1.12), lines=[('그때 가장 새로웠던 집이, 지금은 지키고 싶은 옛 풍경이 됐죠.', None)]),
  dict(chap=Q5, loc='bukchon', attrib='북촌 지붕 · 사진 Stevenliuyi · CC BY-SA 4.0' + WC, shots=[('ge', CM + 'c6_r.jpg', 1.0, 1.14, 0, 0)], lines=[('저 닮은 지붕들은, 함께 버틴 흔적이에요.', None)]),
  dict(chap=Q5, loc='bukchon', end=True, attrib='다른 한옥마을 참고 영상 · ' + PEX, shots=[clip('34267134', 6)], lines=[('여러분 동네에도, 꼭 닮은 집들이 있나요? 댓글로 알려 주세요.', None)]),
]
S1 = [
  dict(tag='서울 북촌', attrib='Basile Morin · CC BY-SA 4.0', loc='bukchon', shots=[('ge', CM + 'c2.jpg', 1.0, 1.2, 0, 0)], lines=[('이 한옥들, 조선 시대 집이 아니에요.', None, '아니에요')]),
  dict(tag='하늘에서 본 가회동', attrib='위성 Mapbox · Maxar', shots=A('plan', base=MB + 'b3_top18.jpg', cam=[(0, 0, 560, 640, 900)], cam_v=[(0, 0, 560, 640, 640)], items=yards((0, .1), .03)), lines=[('하늘에서 보면, 집마다 마당 자리까지 똑같거든요.', None, '똑같거든요')]),
  dict(tag='1976년 계동', attrib='서울역사박물관 · 공공누리 1유형', loc='gahoe', shots=[('ge', CM + 'bk.jpg', 1.0, 1.15, 0, 0)], lines=[('거의 1930년대에, 한꺼번에 지은 새집이에요.', '거의 천구백삼십년대에, 한꺼번에 지은 새집이에요.', '1930년대')]),
  dict(tag='계동길', attrib='Basile Morin · CC BY-SA 4.0', loc='gahoe', shots=[('ge', CM + 'd1.jpg', 1.0, 1.15, 0, 0)], lines=[('유리문에 함석 처마, 그 시절엔 최신식이었죠.', None, '최신식')]),
  dict(tag='북촌로 11길', attrib='Basile Morin · CC BY-SA 4.0', loc='bukchon', end=True, shots=[('ge', CM + 'c3.jpg', 1.0, 1.15, 0, 0)], lines=[('누가 왜 지었을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='위에서 본 개념도', attrib='브동산 자체 제작 도식', shots=A('hanok', steps=dict(big=PAST), labels=[dict(t='큰 집 한 채', at=PAST, uv=(.5, .13))]), lines=[('원래 북촌엔, 이런 큰 집이 많았어요.', None, '큰 집')]),
  dict(tag='위에서 본 개념도', attrib='브동산 자체 제작 도식', shots=A('hanok', steps=dict(big=PAST, cut=(0, .8), small=(0, 2.2)), labels=[dict(t='여섯 채', at=(0, 2.8), uv=(.5, .13), color='brass')]), lines=[('정세권이 그 땅을 사서, 대여섯 개로 나눴죠.', None, '대여섯 개')]),
  dict(tag='북촌로 11길', attrib='Bgag · CC0', loc='bukchon', shots=[('ge', CM + 'b3.jpg', 1.0, 1.15, 0, 0)], lines=[('한창때는 한 해에, 300채를 지었대요.', '한창때는 한 해에, 삼백 채를 지었대요.', '300채')]),
  dict(tag='하늘에서 본 가회동', attrib='위성 Mapbox · Maxar', loc='bukchon', end=True, shots=[('ge', MB + 'b3_top18_l.jpg', 1.0, 1.2, 0, 0)], lines=[('왜 그렇게 서둘렀는지는, 본편에서 이어져요.', None, '서둘렀는지')]),
]
S3 = [
  dict(tag='북촌로 11길', attrib='Bgag · CC0', loc='bukchon', shots=[('ge', CM + 'b5.jpg', 1.0, 1.18, 0, 0)], lines=[('한옥을 지어서, 동네를 지킨 사람이 있어요.', None, '지킨 사람')]),
  dict(tag='백 년 전 서울', attrib='위성 Mapbox · Maxar · 개략 표시', shots=A('plan', base=MB + 'jn.jpg', light=.78, cam=[(0, 0, 1280, 720, 1500)], cam_v=[(0, 0, 1280, 720, 760)], items=[dict(CH, at=(0, 0)), dict(CHL, at=(0, .3), xy=JN(126.9870, 37.5703))] + [dict(a, at=(0, 1.0 + .15 * j)) for j, a in enumerate(ARW)]), lines=[('일본인 동네가, 청계천 북쪽으로 넓어지던 때였죠.', None, '북쪽으로')]),
  dict(tag='북촌 한옥', attrib='Bgag · CC0', loc='bukchon', shots=[('ge', CM + 'b1.jpg', 1.0, 1.15, 0, 0)], lines=[('건축왕 정세권은, 조선 사람이 살 한옥을 쏟아 냈어요.', None, '정세권')]),
  dict(tag='북촌로 11길', attrib='Bgag · CC0', loc='bukchon', end=True, shots=[('ge', CM + 'b8.jpg', 1.0, 1.12, 0, 0)], lines=[('그 뒤 그에게 생긴 일은, 본편에서 이어져요.', None, '그에게 생긴 일')]),
]
TAGS = ['북촌', '북촌 한옥마을', '정세권', '건양사', '가회동', '한옥', '도시형 한옥', '서울 역사', '우리 도시 이야기', '도시이야기', '브동산']
SOURCES = [
    ('서울시 내 손안에 서울(2021.3.8) — 북촌 한옥역사관: 기존 양반집을 5~6개로 쪼개 도시형 조선집을 지음, 1942년 조선어학회 사건으로 고문과 재산 몰수', 'https://mediahub.seoul.go.kr/archives/2000746'),
    ('서울시 내 손안에 서울 — 규격 목재, 짧은 처마와 함석 차양, 대청 유리문', 'https://mediahub.seoul.go.kr/archives/2016230'),
    ('서울한옥포털 「정세권, 북촌을 짓다」 — 큰 저택이 매물로 나옴, 큰 부지를 작은 단위로 나눔, 주거 부족률 한국인 15.15% · 일본인 2.74%', 'https://hanok.seoul.go.kr/home/data/scw/bbs/BBS_202604291012019200.pdf'),
    ('서울시 보도자료(2019.4) — "일본인들이 종로에 발붙이지 못하게" 하겠다는 신념으로 건양사 운영', 'https://news.seoul.go.kr/citybuild/archives/503425'),
    ('문화일보 — 한 해에 지은 한옥이 300채에 이름, 조선어학회 전용 회관을 지어 기증', 'https://www.munhwa.com/article/11057817'),
    ('프레시안 — 분양 대금을 입주 후 월 단위로 받음, 익선동·북촌 한옥 집단지구', 'https://www.pressian.com/pages/articles/6790'),
    ('경향신문(2025.3.2) — 북촌로 11길 일대 관광객 방문 시간 오전 10시~오후 5시, 위반 과태료', 'https://www.khan.co.kr/article/202503021749001'),
    ('※ 주거 부족률의 조사 연도는 자료에서 확인하지 못해 화면에 "일제강점기"로만 표기', ''),
]
