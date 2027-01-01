# -*- coding: utf-8 -*-
"""브동산 우리 도시 이야기 4편 마린시티(부산) — 2026.12.31. 방식은 잠실 v2.
질문: 해운대 초고층은 왜 바다 바로 앞에 섰을까? → 바다를 메운 땅 → 호텔의 꿈이 무너진 빈터 → 전망이 세운 탑, 그래서 파도도 함께"""
import sys; sys.path.insert(0, '/home/claude/brond/scripts/dosi/lib')
from krx import *
k = K('mc6'); clip, ph, mb, fxp, fx = k.clip, k.ph, k.mb, k.fxp, k.fx; CM, MB = k.CM, k.MB; GEOP = '/home/claude/brond/scripts/dosi/ep37-marinecity/geo.json'
RC = [(1150, 872), (1240, 905), (1330, 930), (1385, 965), (1420, 1012), (1400, 1062), (1397, 1120), (1390, 1185), (1378, 1218), (1350, 1226), (1290, 1213), (1225, 1186), (1160, 1155), (1118, 1125), (1092, 1108), (1078, 1062), (1064, 1020), (1040, 985), (1100, 960), (1152, 938)]
QC = [(1165, 890), (1405, 1000), (1385, 1215), (1085, 1085)]
BW = [(1093, 1206), (1332, 1298)]
CO = (1235, 1060)
def pl(items, cam, **o): return A('plan', base=MB + 'wide.jpg', light=1.05, cam=cam, items=items, **o)
SEA = dict(k='poly', pts=RC, tex='sea', alpha=.985)
SW = dict(photo=CM + 'm2.jpg', cy=.35, t_bw='물 위로 3~4m만 나오는 방파제')
Q0 = '첫 질문'; Q1 = '1  이 땅은 원래 무엇이었을까'; Q2 = '2  누가 여기에 탑을 세웠을까'; Q3 = '3  바다는 가만히 있었을까'; Q4 = '반전  바다에 쌓는 벽'; Q5 = '다시 마린시티에서'
EP = dict(BASE, question_key='바다', ask='해운대 초고층은 왜 바다 바로 앞에 섰을까?', series_label='우리 도시 이야기 4편',
    story=['해운대 초고층은 왜 바다 바로 앞에 섰을까?', '→ 여긴 원래 바다였다. 1988년 올림픽 요트경기장을 만들며 메운 땅이다 → 그 빈 땅에 누가 탑을 세웠을까?',
           '→ 초고층 호텔을 꿈꾸던 회사가 외환위기로 무너지고 10년 가까이 빈터 → 바다가 보이는 집으로 생각을 바꿨다 → 바다는 가만히 있었을까?',
           '→ 태풍이 오면 파도가 벽을 넘었고, 벽을 높이자니 전망이 가렸다', '→ 반전: 그래서 바다 전망을 지키려고, 바다 안에 벽을 쌓는 중이다', '답: 바다를 메운 땅에, 바다를 보고 싶은 마음이 세운 탑이라서'],
    no=37, city='마린시티', country='부산', slug='marinecity', key='mc', series_id='KCITY-004-MARINECITY',
    title='해운대 초고층은 왜 바다 바로 앞에 섰을까', subtitle='바다를 메운 땅, 부산 마린시티', yt_title='해운대 초고층은 왜 바다 바로 앞에 섰을까 | 마린시티(부산) · 우리 도시 이야기',
    title_options=['해운대 초고층은 왜 바다 바로 앞에 섰을까 (추천)', '마린시티는 원래 바다였다', '호텔이 될 뻔한 80층의 땅', '파도가 벽을 넘는 동네', '전망을 지키려고 바다에 쌓는 벽'],
    shorts={'S1': ('마린시티는', '바다였다'), 'S2': ('호텔이', '될 뻔한 땅'), 'S3': ('벽을 못 높인', '이유')},
    shorts_title={'S1': '해운대 마린시티, 원래 바다였어요 | 마린시티(부산) · 우리 도시 이야기', 'S2': '해운대 80층 아파트 자리, 원래 호텔이 설 땅이었다 | 마린시티(부산) · 우리 도시 이야기', 'S3': '파도가 넘는데 벽을 못 높인 이유 | 마린시티(부산) · 우리 도시 이야기'},
    minimap_img=(MB + 'wide.jpg', (129.1450, 35.1580), 14.0, (2560, 1920)), px=k.PXD, geo=GEOP, work='/home/claude/work/ep37n/', center=(129.1440, 35.1560), stops=[('marine', '마린시티')], minimap_bounds=(129.0, 35.05, 129.3, 35.25),
    names={'LONG': 'marinecity-sea-youtube', 'S1': 'marinecity-sea-shorts-1', 'S2': 'marinecity-sea-shorts-2', 'S3': 'marinecity-sea-shorts-3'},
    credits_map='위성  © Mapbox © Maxar · 태풍 위성사진  NASA', credits_ge='사진  Wikimedia Commons(CC 사진) · 영상  Pexels', site_url='',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar', '한국정책방송원(KTV), 「Haeundae Beach in 1973」 · 공공누리 제1유형 · Wikimedia Commons',
        'Brit in Seoul, 「Marine City, Busan」 · CC BY-SA 4.0 · Wikimedia Commons', 'thomas park, 「Haeundae Skyline」 · CC BY 2.0 · Wikimedia Commons', 'Rowan Peter, 「Marine City and Gwangan Bridge at Early Morning」 · CC BY-SA 2.0 · Wikimedia Commons',
        'Jinho Jung, 「Haeundae and Marine City on a Cloudy Day」 · CC BY-SA 2.0 · Wikimedia Commons', 'Jeena Paradies, 「Marine City Night 2022 02」 · CC BY 2.0 · Wikimedia Commons', 'NASA, 「Chaba 2016-10-05 0255Z」 · 퍼블릭 도메인 · Wikimedia Commons'],
    yt_intro='부산 해운대 마린시티엔 최고 80층 건물이 바다 바로 앞에 서 있어요. 태풍이 오면 파도가 도로까지 넘어오는데, 왜 하필 여기였을까요? 바다를 메우던 1980년대로 되감아, 호텔이 될 뻔한 빈터와 1.2m 벽의 사연을 따라가 봤어요.',
    shorts_desc={'S1': '마린시티 땅은 원래 수영만 바다였어요. 1988년 서울올림픽 요트경기장을 만들며 메운 땅이에요.\n출처: 주간경향(2021.4.30)', 'S2': '초고층 호텔을 꿈꾸던 땅은 외환위기로 계획이 무너진 뒤 10년 가까이 빈터였어요.\n출처: 주간경향(2021.4.30)',
        'S3': '방수벽은 1.2m, 부산시가 본 적정 높이는 3.4m였어요. 전망을 가린다는 반대로 더 높이지 못했어요.\n출처: 아시아경제(2016.10.6), 국제신문(2024.7.11)'},
    thumbs=dict(LONG=dict(img=CM + 'm1.jpg', left=(.25, .3, 1.05), lines=['해운대 초고층은', '왜 바다 바로', '앞에 섰을까'], sub='바다를 메운 땅에 ', accent='80층', credit='사진 Brit in Seoul · CC BY-SA 4.0'),
        LONG_B=dict(img=MB + 'm3_sea.jpg', left=(.6, .3, 1.15), lines=['마린시티는', '원래', '바다였다'], sub='메운 때 ', accent='1980년대', credit='위성 Mapbox · Maxar'),
        LONG_C=dict(img=CM + 'n2.jpg', left=(.12, .3, 1.0), lines=['파도가 넘어도', '벽을 못 높인', '이유'], sub='지금 벽 높이 ', accent='1.2m', credit='사진 Rowan Peter · CC BY-SA 2.0'),
        S1=dict(kind='photo', img=CM + 'm1.jpg', credit='사진 Brit in Seoul · CC BY-SA 4.0', cx=.28, cy=.5, big='원래 바다', small='초고층이 선 자리'),
        S2=dict(kind='photo', img=CM + 'm4.jpg', credit='사진 Jeena Paradies · CC BY 2.0', cx=.62, cy=.5, big='10년 빈터', small='호텔이 될 뻔한 땅'),
        S3=dict(kind='photo', img=MB + 'm5_front.jpg', credit='위성 Mapbox · Maxar', cx=.55, cy=.6, big='1.2m', small='파도를 막는 벽 높이')))
LONG = [
  dict(chap=Q0, loc='marine', title=True, attrib='마린시티 · ' + PEX, shots=[clip('32416611', 1)], lines=[('부산 해운대, 마린시티예요. 바다 위에 유리 탑을 세운 것 같죠.', None)]),
  dict(chap=Q0, loc='marine', attrib='해운대에서 본 마린시티 · 사진 Jinho Jung · CC BY-SA 2.0' + WC, note='이투데이 · 두산위브더제니스 80층 301m', shots=fxp('n3', [dict(k='pin', xy=(.508, .155), t='80층 · 301m', at=(0, .5), len=-6, dx=190, color='brass', size=46)], zoom=(1.0, 1.12), cy=.12), lines=[
    ('가장 높은 건물은 80층, 높이가 301미터예요.', '가장 높은 건물은 팔십 층, 높이가 삼백일 미터예요.'), ('2011년 완공됐을 땐, 우리나라에서 가장 높은 건물이었죠.', '이천십일년 완공됐을 땐, 우리나라에서 가장 높은 건물이었죠.')]),
  dict(chap=Q0, loc='front', attrib='방파제 파도 자료 영상 · ' + PEX, shots=[clip('41596560', 6)], lines=[('그런데 태풍이 오면, 이 앞길까지 파도가 넘어와요.', None)]),
  dict(chap=Q0, loc='marine', attrib='마린시티와 광안대교 · 사진 Rowan Peter · CC BY-SA 2.0' + WC, shots=ph('n2', 1.16), lines=[('해운대 초고층은 왜, 하필 바다 바로 앞에 섰을까요?', None), ('여기서부터 시간을, 거꾸로 되감아 볼게요.', None)]),
  dict(chap=Q1, loc='haeundae', attrib='1973년 해운대 해수욕장 · 한국정책방송원(공공누리 1유형)' + WC, shots=ph('n1', 1.16), caption=dict(line=0, t1='1973년', t2='해운대 해수욕장'), lines=[('1973년의 해운대예요. 파라솔 뒤로, 높은 건물은 하나도 없죠.', '천구백칠십삼년의 해운대예요. 파라솔 뒤로, 높은 건물은 하나도 없죠.')]),
  dict(chap=Q1, loc='marine', attrib=MBA, note='주간경향(2021.4.30) · 메운 범위는 개략 표시', shots=pl([dict(SEA, at=(0, 1.2), dur=2.2, dir=(-.4, -1), until=(2, .2), udur=3.0), dict(k='poly', pts=RC, tex='sand', alpha=.0, at=(2, 0)), dict(k='label', t='수영만', xy=(1235, 1060), at=(1, .2), until=(2, .2), size=52), dict(k='poly', pts=RC, color=(0, 0, 0), alpha=0, line='brass', at=(2, 2.2))],
        [(0, 0, 1300, 1050, 900), ((0, .3), 2.6, 1300, 1060, 1150), ((2, .1), 2.4, 1260, 1060, 800)]), lines=[
    ('그때의 바다를, 지금 지도 위에 되돌려 볼게요.', None), ('마린시티가 사라지고, 물이 차올라요. 여긴 수영만 바다였거든요.', None), ('1980년대, 이 바다를 메워 땅을 만들어요.', '천구백팔십년대, 이 바다를 메워 땅을 만들어요.')]),
  dict(chap=Q1, loc='yacht', attrib=MBA, note='주간경향(2021.4.30)', shots=fx(('img', MB + 'm2_top16.jpg'), [dict(k='ring', xy=(.27, .08), r=(210, 170), at=(0, .4), spot=.5, t='요트경기장', off=(1.0, .9))], zoom=(1.0, 1.10), cx=.3, cy=0), lines=[
    ('1988년 서울올림픽 요트 경기를, 열기 위해서였죠.', '천구백팔십팔년 서울올림픽 요트 경기를, 열기 위해서였죠.')]),
  dict(chap=Q1, loc='yacht', attrib=MBA, note='경향신문(2025.11.24) · 2027년 준공 목표(계획)', shots=fx(('img', MB + 'm1_tilt.jpg'), [dict(k='pin', xy=(.375, .235), t='수영만 요트경기장', at=(0, .3), len=130, dx=-120, color='brass'), dict(k='pin', xy=(.56, .37), t='마린시티', at=(0, .8), len=-120, dx=60)], zoom=(1.0, 1.12), cy=.2), lines=[
    ('그 요트경기장은 지금도 옆에 있어요. 40년 만에, 새로 짓는 중이죠.', '그 요트경기장은 지금도 옆에 있어요. 사십 년 만에, 새로 짓는 중이죠.')]),
  dict(chap=Q1, loc='marine', attrib=MBA, note='빈터 모습은 개념 표시', shots=pl([dict(k='poly', pts=RC, tex='sand', alpha=.95, at=(0, .2), dur=1.8, dir=(0, 1), line='brass'), dict(k='label', t='바다를 메운 빈 땅', xy=CO, at=(0, 1.6), color='brass', size=44)], [(0, 0, 1260, 1060, 800), ((0, .2), 4, 1240, 1060, 680)]), lines=[
    ('그 옆으로 넓고 평평한, 빈 땅이 생겼어요.', None), ('그런데 여긴 원래, 아파트가 설 자리가 아니었어요.', None)]),
  dict(chap=Q2, loc='haeundae', attrib='해운대 · ' + MBA, note='주간경향(2021.4.30)', shots=fx(('img', MB + 'm4_haeundae.jpg'), [dict(k='pin', xy=(.355, .56), t='마린시티 자리', at=(0, .3), len=120, dx=-60, color='brass'), dict(k='pin', xy=(.58, .50), t='해운대 해수욕장', at=(0, .8), len=120, dx=70)], zoom=(1.0, 1.14), cy=.45), lines=[
    ('이 땅을 통째로 사들인 건, 대우그룹이었어요.', None), ('초고층 호텔이 선, 바닷가 관광단지를 꿈꿨거든요.', None)]),
  dict(chap=Q2, loc='marine', attrib=MBA, note='땅을 나눈 모양은 개념 표시', shots=pl([dict(k='poly', pts=RC, tex='sand', alpha=.95, at=PAST, line='brass'), dict(k='grid', q=QC, n=4, m=3, at=(1, .2), dur=1.6, fill=.10, gap=.04, lw=5, color=(0xE0, 0x6A, 0x50)), dict(k='label', t='1997년 외환위기', xy=CO, at=(0, .5), until=(1, .2), size=48)], [(0, 0, 1240, 1060, 680), ((0, 0), 6, 1240, 1060, 620)]), lines=[
    ('하지만 1997년 외환위기로, 대우의 꿈이 무너져요.', '하지만 천구백구십칠년 외환위기로, 대우의 꿈이 무너져요.'), ('땅은 조각조각, 나뉘어 팔렸죠.', None)]),
  dict(chap=Q2, loc='marine', attrib=MBA, note='빈터 모습은 개념 표시', shots=pl([dict(k='poly', pts=RC, tex='sand', alpha=.95, at=PAST, line='brass')], [(0, 0, 1240, 1060, 620), ((0, 0), 5, 1300, 1050, 1250)]), lines=[('산 사람들도 선뜻, 건물을 올리지 못했어요.', None)]),
  dict(chap=Q2, loc='haeundae', attrib='2011년 해운대 · 사진 thomas park · CC BY 2.0' + WC, note='주간경향(2021.4.30)', shots=ph('m2', 1.16), lines=[('그 뒤로 십 년 가까이, 여긴 그냥 빈터였어요.', None), ('그러다 2000년대 중반, 누군가 생각을 바꿔요.', '그러다 이천년대 중반, 누군가 생각을 바꿔요.')]),
  dict(chap=Q2, loc='marine', attrib='해운대 바닷가 · ' + PEX, shots=[clip('34267136', 4)], lines=[('바다가 보이는 땅이라면, 꼭 호텔이어야 할까?', None)]),
  dict(chap=Q2, loc='marine', attrib='마린시티 · ' + PEX, note='이투데이 · 아이파크 72층 292m', shots=[clip('34767644', 0)], lines=[('80층, 72층. 빈터가 유리 탑으로 채워지기 시작했어요.', '팔십 층, 칠십이 층. 빈터가 유리 탑으로 채워지기 시작했어요.')]),
  dict(chap=Q2, loc='marine', attrib='마린시티 · ' + PEX, shots=[clip('9016839', 2)], lines=[('호텔 손님 대신, 사는 사람이 바다를 보는 집이었죠.', None), ('높이 올릴수록, 더 많은 집에서 바다가 보였죠.', None), ('그런데 바다는, 가만히 보여 주기만 했을까요?', None)]),
  dict(chap=Q3, loc='front', attrib='2016년 10월 5일 태풍 차바 · NASA(퍼블릭 도메인)' + WC, shots=fxp('m7', [dict(k='ring', xy=(.30, .56), r=(150, 120), at=(0, .6), t='부산 부근', off=(-1.2, .9))], zoom=(1.0, 1.18), cy=.56), caption=dict(line=0, t1='2016년', t2='10월 5일, 태풍 차바'), lines=[('2016년 10월, 태풍 차바가 부산을 지나가요.', '이천십육년 시월, 태풍 차바가 부산을 지나가요.')]),
  dict(chap=Q3, loc='front', attrib='태풍 파도 자료 영상 · ' + PEX, note='아시아경제(2016.10.6)', shots=[clip('20221892', 2)], lines=[('처음도 아니었어요.', None), ('2003년 매미 때도, 2012년 볼라벤 때도 넘쳤거든요.', '이천삼년 매미 때도, 이천십이년 볼라벤 때도 넘쳤거든요.')]),
  dict(chap=Q3, loc='front', attrib=SELF, note='아시아경제(2016.10.6) · 실제 축척과 다름', shots=A('seawall', **SW, steps=dict(storm=(0, -.5), wall=(1, .1), need=(2, .1))), lines=[
    ('파도가 벽을 넘어, 도로와 상가까지 들이쳤어요.', None), ('벽이 없던 게 아니에요. 높이 1.2미터짜리 벽이 있었죠.', '벽이 없던 게 아니에요. 높이 일 점 이 미터짜리 벽이 있었죠.'), ('그런데 필요한 높이는, 3.4미터였어요.', '그런데 필요한 높이는, 삼 점 사 미터였어요.')]),
  dict(chap=Q3, loc='marine', attrib='마린시티 해 질 녘 · ' + PEX, note='아시아경제(2016.10.6)', shots=[clip('34767647', 0)], lines=[('더 높이지 못한 까닭은, 전망이었어요.', None), ('바다를 보러 온 동네에서, 벽이 바다를 가린다는 거였죠.', None)]),
  dict(chap=Q3, loc='haeundae', attrib='부산 앞바다와 광안대교 · ' + PEX, note='국제신문(2024.7.11)', shots=[clip('31289109', 28)], lines=[('부자 동네에 왜 세금을 쓰냐는, 논란도 이어졌고요.', None), ('벽을 높이면 전망이 가리고, 그대로 두면 파도가 넘어와요.', None), ('그럼, 어떻게 해야 할까요?', None)]),
  dict(chap=Q4, loc='front', attrib=MBA, note='부산시보 · 국제신문(2024.7.11) · 방파제 위치는 개략', shots=pl([dict(k='line', pts=BW, at=(0, .8), dur=1.6, w=16), dict(k='dim', a=(1240, 1180), b=(1212, 1252), t='150m', at=(1, .2), off=(86, 0), size=38), dict(k='label', t='길이 500m 방파제', xy=(1215, 1330), at=(1, .8), color='brass', size=40)], [(0, 0, 1260, 1130, 760), ((0, .2), 3, 1225, 1190, 560)]), lines=[
    ('그래서 찾은 답이, 바닷속에 쌓는 벽이에요.', None), ('앞바다 150미터에, 길이 500미터짜리 방파제를 놓는 거죠.', '앞바다 백오십 미터에, 길이 오백 미터짜리 방파제를 놓는 거죠.')]),
  dict(chap=Q4, loc='front', attrib=SELF, note='부산시보 · 국제신문 · 2027년 말 완공 목표(계획) · 실제 축척과 다름', shots=A('seawall', **SW, steps=dict(storm=PAST, wall=PAST, bw=(0, .1), calm=(1, .2))), lines=[
    ('물 위로는, 3~4미터만 나와요. 그래서 전망을 덜 가리죠.', '물 위로는, 삼사 미터만 나와요. 그래서 전망을 덜 가리죠.'), ('5미터 파도를, 3미터로 낮춘다는 계획이에요.', '오 미터 파도를, 삼 미터로 낮춘다는 계획이에요.')]),
  dict(chap=Q4, loc='front', attrib='부산 앞바다 방파제 · ' + PEX, shots=[clip('40440805', 3)], lines=[('바다를 보려고, 바다에 벽을 쌓는 셈이죠.', None)]),
  dict(chap=Q4, loc='haeundae', attrib='해운대 바닷가 · ' + PEX, shots=[clip('34267136', 16)], lines=[('바다를 메운 도시는 세계에도 많아요. 두바이도, 모나코도 그랬죠.', None), ('모두 이렇게, 바다와 흥정하며 살아가요.', None)]),
  dict(chap=Q5, loc='marine', attrib='마린시티 · 사진 Brit in Seoul · CC BY-SA 4.0' + WC, shots=ph('m1', 1.14), lines=[('다시, 마린시티예요. 해운대 초고층은 왜, 바다 바로 앞에 섰을까요?', None)]),
  dict(chap=Q5, loc='marine', hold=0, attrib=MBA, note='메운 범위는 개략 표시', shots=pl([dict(SEA, at=PAST, until=(0, .2), udur=1.8), dict(k='poly', pts=RC, color=(0, 0, 0), alpha=0, line='brass', at=(0, 1.2))], [(0, 0, 1260, 1060, 820)]), lines=[('애초에, 바다를 메워 만든 땅이었고,', None)]),
  dict(chap=Q5, loc='haeundae', attrib='2011년 해운대 · 사진 thomas park · CC BY 2.0' + WC, shots=ph('m2', 1.12), lines=[('호텔의 꿈이 무너진 뒤, 오래 비어 있던 그 자리를,', None)]),
  dict(chap=Q5, loc='marine', attrib='마린시티 밤 · 사진 Jeena Paradies · CC BY 2.0' + WC, shots=ph('m4', 1.14), lines=[('바다를 보고 싶은 마음이, 높이높이 채웠어요.', None)]),
  dict(chap=Q5, loc='front', hold=0, attrib=SELF, note='실제 축척과 다름', shots=A('seawall', **SW, steps=dict(storm=PAST, wall=PAST)), lines=[('그래서 파도까지, 함께 오게 된 거죠.', None)]),
  dict(chap=Q5, loc='marine', attrib='마린시티 해 질 녘 · ' + PEX, shots=[clip('34767656', 2)], lines=[('바다를 밀어낸 땅에서 바다를 바라보는 동네, 마린시티예요.', None)]),
  dict(chap=Q5, loc='marine', end=True, attrib='광안대교 · ' + PEX, shots=[clip('20566090', 5)], lines=[('여러분이라면 벽과 전망, 무엇을 고르시겠어요? 댓글로 알려 주세요.', None)]),
]
S1 = [
  dict(tag='부산 마린시티', attrib='Pexels', loc='marine', shots=[clip('33638590', 6)], lines=[('이 유리 탑들이 선 자리, 원래 바다였어요.', None, '바다')]),
  dict(tag='수영만', attrib='위성 Mapbox · Maxar · 개략 표시', shots=A('plan', base=MB + 'wide.jpg', light=1.05, cam=[(0, 0, 1260, 1060, 800)], cam_v=[(0, 0, 1250, 1060, 480)], items=[dict(SEA, at=(0, .5), dur=1.8, dir=(-.4, -1)), dict(k='label', t='수영만', xy=CO, at=(0, 1.8), size=60)]), lines=[('지도에서 마린시티를 지우면, 이렇게 물이에요.', None, '물')]),
  dict(tag='1980년대', attrib='위성 Mapbox · Maxar · 개략 표시', shots=A('plan', base=MB + 'wide.jpg', light=1.05, cam=[(0, 0, 1260, 1060, 800)], cam_v=[(0, 0, 1250, 1060, 480)], items=[dict(SEA, at=PAST), dict(k='poly', pts=RC, tex='sand', at=(0, .3), dur=2.0, dir=(0, 1), line='brass')]), lines=[('1988년 올림픽 요트 경기를 위해, 바다를 메웠거든요.', '천구백팔십팔년 올림픽 요트 경기를 위해, 바다를 메웠거든요.', '올림픽')]),
  dict(tag='해운대', attrib='Brit in Seoul · CC BY-SA 4.0', loc='marine', end=True, shots=[('ge', CM + 'm1.jpg', 1.0, 1.15, 0, 0)], lines=[('그 빈 땅에 왜 초고층이 섰는지는, 본편에서!', None, '초고층')]),
]
S2 = [
  dict(tag='부산 마린시티', attrib='Pexels', loc='marine', shots=[clip('9016839', 4)], lines=[('이 아파트 숲, 원래 호텔이 설 땅이었어요.', None, '호텔')]),
  dict(tag='바다를 메운 땅', attrib='위성 Mapbox · Maxar · 개념 표시', shots=A('plan', base=MB + 'wide.jpg', light=1.05, cam=[(0, 0, 1240, 1060, 700)], cam_v=[(0, 0, 1240, 1060, 470)], items=[dict(k='poly', pts=RC, tex='sand', at=PAST, line='brass'), dict(k='grid', q=QC, n=4, m=3, at=(0, 1.8), dur=1.4, fill=.10, gap=.04, lw=5, color=(0xE0, 0x6A, 0x50))]), lines=[('외환위기로 관광단지의 꿈이 무너지고, 땅은 쪼개져 팔렸죠.', None, '외환위기')]),
  dict(tag='해운대', attrib='thomas park · CC BY 2.0', loc='haeundae', shots=[('ge', CM + 'm2.jpg', 1.0, 1.18, 0, 0)], lines=[('십 년 가까이 빈터였다가, 누군가 생각을 바꿔요.', None, '빈터')]),
  dict(tag='마린시티', attrib='Pexels', loc='marine', end=True, shots=[clip('34767644', 5)], lines=[('바다를 거실에 들이자고요. 그다음 이야기는, 본편에서!', None, '거실')]),
]
S3 = [
  dict(tag='자료 영상', attrib='Pexels', loc='front', shots=[clip('20221892', 2)], lines=[('태풍이 오면, 파도가 벽을 넘는 동네가 있어요.', None, '파도')]),
  dict(tag='마린시티 방수벽', attrib='브동산 자체 제작 도식 · 실제 축척과 다름', shots=A('seawall', **SW, steps=dict(storm=PAST, wall=(0, .2), need=(0, 1.8))), lines=[('벽은 1.2미터. 필요한 높이는 3.4미터였죠.', '벽은 일 점 이 미터. 필요한 높이는 삼 점 사 미터였죠.', '1.2미터')]),
  dict(tag='부산 마린시티', attrib='Pexels', loc='marine', shots=[clip('34767656', 6)], lines=[('못 높인 까닭은 전망. 벽이 바다를 가린다는 거였어요.', None, '전망')]),
  dict(tag='바닷속 방파제', attrib='브동산 자체 제작 도식 · 계획', end=True, shots=A('seawall', **SW, steps=dict(storm=PAST, wall=PAST, bw=(0, -.4), calm=(0, 1.0))), lines=[('그래서 찾은 답은, 바닷속의 벽. 본편에서 이어져요.', None, '바닷속')]),
]
TAGS = ['마린시티', '해운대', '부산', '수영만', '두산위브더제니스', '초고층', '태풍 차바', '부산 역사', '우리 도시 이야기', '도시이야기', '브동산']
SOURCES = [
    ('주간경향(2021.4.30) — 본래 바다였던 땅, 1988년 서울올림픽 요트경기장을 만들며 매립, 대우그룹의 초고층 호텔·관광단지 계획, 외환위기로 무산, 땅은 쪼개져 팔리고 10년 가까이 공터, 2000년대 중반 주거지로 전환', 'https://weekly.khan.co.kr/article/202104301128051'),
    ('이투데이 — 두산위브더제니스 80층 301m, 2011년 12월 완공 당시 국내 최고 높이', 'https://www.etoday.co.kr/news/view/1553656'),
    ('아시아경제(2016.10.6) — 태풍 차바 때 월파, 방수벽 1.2m · 적정 높이 3.4m, 조망을 가린다는 반대', 'https://www.asiae.co.kr/article/2016100611245650373'),
    ('국제신문(2024.7.11) — 연안에서 150m, 길이 500m, 수면 위 4m, 5m 파도를 3m로, 696억 원, 2027년 하반기 완공 목표, 8년 논란', 'https://v.daum.net/v/20240711210458651'),
    ('경향신문(2025.11.24) — 수영만 요트경기장 40년 만에 재개발 착공, 2027년 준공 목표', 'https://www.khan.co.kr/article/202511241550011/'),
    ('부산시보 — 2025년 1월 15일 기공, 수면 위 3m, 2027년 말 완공 예정', 'https://www.busan.go.kr/'),
    ('※ 수면 위 높이는 자료에 따라 3m와 4m로 달라 "3~4m"로 표기. 집값·투자 이야기는 넣지 않음', ''),
]
