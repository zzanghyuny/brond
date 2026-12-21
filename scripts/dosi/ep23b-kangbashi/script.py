# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.023 캉바시(중국 네이멍구 오르도스) — 새 형식(2026.12.18 Paul).
질문: 100만 명을 위해 지은 신도시는 왜 비었을까?
  답 1(칭기즈칸 광장): 석탄 호황 — 오르도스 땅 밑에 중국 석탄 매장량의 6분의 1, 2004년 돈이 넘치자 옛 도심에서 25~30km 떨어진 빈 땅에 100만 명 도시를 그림
  답 2(박물관·관공서): 먼저 지은 도시 — 광장·박물관·관공서부터, 2006년 시청 이사. 2010년 무렵 2만~3만 명, 2011년 사채·집값 거품 붕괴
  답 3(아파트 단지): 사람은 늦게 온다 — 명문 고등학교가 옮겨 오자 사람이 따라옴, 2020년 인구조사 11만 8,796명
  반전: 유령도시가 아니라 늦게 자라는 도시 — 그래도 계획의 8분의 1
  처음 자리로: 광장 → 세종시 80만 목표, 2025년 말 39만 8천 명
"""
PH = '/home/claude/media/photos_kb6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_kb6/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 도식 · 한 칸 = 1만 명'
PEX = '영상 Pexels'
PEXS = '영상 Pexels(다른 중국 도시, 비슷한 장면)'
WC = ' (Wikimedia Commons)'
MM = (109.70, 39.56, 110.06, 39.86)
STOPS = [('square', '칭기즈칸 광장'), ('museum', '오르도스 박물관'), ('resid', '아파트 단지')]
Q0 = '질문  100만 명 신도시는 왜 비었을까'
Q1 = '답 1  석탄이 만든 돈'
Q2 = '질문 2  그 돈으로 무엇부터'
Q3 = '질문 3  사람은 언제 오나'
Q4 = '반전  유령도시가 아니었다'
Q5 = '다시 처음 자리'
POP = lambda stages, **kw: ('anim', 'grid', dict(dict(title='계획 100만 명, 한 칸 = 1만 명', n=100, stages=stages, unit_label='한 칸 = 1만 명', src='출처  Washington and Lee 대학 정리(2010) · 중국 인구조사(2020)'), **kw))

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='100만 명',
    story=['100만 명을 위해 지은 신도시는 왜 비었을까?',
           '→ 답 1: 석탄이 만든 돈 — 오르도스 땅 밑에 중국 석탄 매장량의 6분의 1, 2004년 돈이 넘치자 옛 도심에서 떨어진 빈 땅에 100만 명 도시를 그렸다 → 그 돈으로 무엇부터 지었지?',
           '→ 답 2: 사람보다 도시를 먼저 — 광장·박물관·관공서부터, 2006년 시청 이사, 그래도 2010년 무렵 2만~3만 명, 2011년 거품 붕괴 → 사람은 언제 오나?',
           '→ 답 3: 사람은 늦게 온다 — 명문 고등학교가 옮겨 오자 가족이 따라왔고, 2020년 11만 8,796명',
           '→ 반전: 유령도시가 아니라 늦게 자라는 도시 — 그래도 계획의 8분의 1',
           '답: 돈은 빨리, 사람은 늦게 온다 — 세종시는 80만을 내걸고 2025년 말 39만 8천 명'],
    no=23, city='캉바시', country='중국', slug='kangbashi', key='kb', series_id='CITY-023-KANGBASHI',
    title='100만 명을 위해 지은 신도시는 왜 비었을까', subtitle='캉바시를 걸으며 찾은 세 겹의 답',
    yt_title='100만 명을 위해 지은 신도시는 왜 비었을까 | 캉바시(중국) · 세계 도시 이야기',
    title_options=['100만 명을 위해 지은 신도시는 왜 비었을까 (추천)', '석탄이 지은 유령도시', '사람보다 먼저 온 박물관', '학교를 옮기자 사람이 왔다', '유령도시의 반전'],
    shorts={'S1': ('석탄이 지은', '100만 명 도시'), 'S2': ('사람보다 먼저', '온 박물관'), 'S3': ('학교를 옮기자', '사람이 왔다')},
    shorts_title={'S1': '석탄이 지은 100만 명 도시 | 캉바시(중국) · 세계 도시 이야기',
                  'S2': '사람보다 먼저 온 박물관 | 캉바시(중국) · 세계 도시 이야기',
                  'S3': '학교를 옮기자 사람이 왔다 | 캉바시(중국) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_kb6/', geo='/home/claude/brond/scripts/dosi/ep23b-kangbashi/geo.json',
    work='/home/claude/work/ep23n/', center=(109.785, 39.606),
    stops=STOPS, minimap_bounds=(109.74, 39.58, 109.83, 39.63), minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'kangbashi-empty-youtube', 'S1': 'kangbashi-empty-shorts-1', 'S2': 'kangbashi-empty-shorts-2', 'S3': 'kangbashi-empty-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels(비슷한 장면) · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/kangbashi-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License) — 캉바시가 아닌 중국 다른 도시·광산의 비슷한 장면', '위성 사진 © Mapbox © Maxar',
                   'Popolon, 「Ordos.Kang Bashi Daqiao」「Ordos Museum」「Ordos.Kang Bashi.Ordos opera」「Ordos.2 tours et jardin」「Ordos-Kang Bashi」「Ordos.Kang Bashi.Caleche」「Ordos library」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Uday Phalgun, 「Ordos city」 · CC BY 2.0 · Wikimedia Commons',
                   'Fanghong, 「StatueInOrdos」 · CC BY-SA 3.0 · Wikimedia Commons'],
    yt_intro='중국 네이멍구 오르도스의 신도시 캉바시는 100만 명이 살 도시로 계획됐지만, 한때 사람이 거의 없어 유령도시라 불렸어요. 100만 명을 위해 지은 신도시는 왜 비었을까요? 칭기즈칸 광장에서 박물관, 아파트 단지까지 걸으며 답을 세 겹으로 찾아봤어요 — 석탄이 만든 돈, 사람보다 먼저 지은 도시, 그리고 늦게 오는 사람.',
    shorts_desc={'S1': '오르도스 땅 밑엔 중국 석탄 매장량의 6분의 1이 있어요. 석탄값이 오르며 돈이 넘치자, 2004년 옛 도심에서 떨어진 빈 땅에 100만 명이 살 신도시 캉바시를 그렸죠.\n출처: China Story(ANU), Caixin',
                 'S2': '캉바시는 광장·박물관·관공서부터 지었어요. 2006년엔 시청이 통째로 옮겨 왔지만, 2010년 무렵 주민은 2만~3만 명 남짓이었어요.\n출처: Wikipedia(Kangbashi District), Washington and Lee 대학 정리',
                 'S3': '사람을 부른 건 학교였어요. 명문 고등학교가 옮겨 오자 가족들이 따라왔고, 2020년 인구조사에서 캉바시는 11만 8,796명이 됐어요.\n출처: Wikipedia(Kangbashi District, Nikkei Asia 인용), 중국 인구조사'},
    thumbs=dict(LONG=dict(img=CM + 'kb8.jpg', cx=0.5, lines=['100만 명', '신도시는', '왜 비었을까'], sub='계획 ', accent='100만 명', credit='사진 Uday Phalgun · CC BY 2.0'),
                LONG_B=dict(img=CM + 'kb6.jpg', cx=0.5, lines=['사람보다', '먼저 온', '박물관'], sub='2006년 ', accent='시청 이사', credit='사진 Popolon · CC BY-SA 4.0'),
                LONG_C=dict(img=CM + 'kb4.jpg', cx=0.5, lines=['유령도시의', '반전'], sub='2020년 ', accent='11.9만 명', credit='사진 Popolon · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=FITS + 'kb8.jpg', credit='사진 Uday Phalgun · CC BY 2.0', cx=0.5, cy=0.5, big='100만', small='계획 인구'),
                S2=dict(kind='photo', img=FITS + 'kb6.jpg', credit='사진 Popolon · CC BY-SA 4.0', cx=0.5, cy=0.5, big='2006년', small='시청이 먼저 왔다'),
                S3=dict(kind='photo', img=FITS + 'kb4.jpg', credit='사진 Popolon · CC BY-SA 4.0', cx=0.5, cy=0.5, big='11.9만', small='2020년 인구')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=False,
    layers=[dict(g='db', color='brass', alpha=0.9, width=2.2, fill=0.10, at=0, d=0.1)],
    markers=[dict(p='center', label='캉바시(새 도시)', at=0, d=0.2, color='brass', r=9, off=(1, 0.3), lcolor='brass', size=26),
             dict(p='dongsheng', label='둥성(옛 도심)', at=0, d=0.8, color='ink', r=8, off=(-1, -0.4), anchor='rm', lcolor='ink', size=24)],
    side=dict(title=('옛 도심에서', 0), big=('약 25km', 0), sub=('빈 땅에 새 도시', 0))))

LONG = [
  dict(chap=Q0, loc='square', title=True, attrib='사진 Uday Phalgun · CC BY 2.0' + WC, shots=[('ge', FIT + 'kb8.jpg', 1.0, 1.2, 0.0, 0.0), ('ge', FIT + 'kb2.jpg', 1.05, 1.2, 0.2, 0.0)], lines=[
    ('중국 네이멍구의 신도시, 캉바시. 넓은 광장과 다리, 커다란 건물이 늘어서 있어요.', None),
    ('그런데 한때, 이 도시엔 사람이 거의 없었어요. 사람들은 유령도시라고 불렀죠.', None)]),
  dict(chap=Q0, loc='square', attrib=MBA, shots=[('ge', MB + 'm1_center.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('계획은 100만 명이 사는 도시였거든요. 100만 명을 위해 지은 신도시는 왜 비었을까요?', '계획은 백만 명이 사는 도시였거든요. 백만 명을 위해 지은 신도시는 왜 비었을까요?')]),
  dict(chap=Q0, loc='kangbashi', attrib=OSM, note='브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음', shots=[ARRIVE], lines=[
    ('칭기즈칸 광장에서 시작해, 박물관을 지나 아파트 단지까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='square', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm2_square.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('먼저 도착한 곳은 칭기즈칸 광장이에요. 이 도시를 지은 돈은, 땅 밑에서 나왔어요.', None)]),
  dict(chap=Q1, loc='square', attrib=PEX + '(석탄 광산 자료 화면)', note='China Story(ANU) · Caixin', shots=[('clip', '31046310', 2), ('clip', '40008482', 2)], caption=dict(line=0, t1='6분의 1', t2='중국 석탄 매장량 중 오르도스'), lines=[
    ('오르도스 땅 밑엔, 중국 석탄 매장량의 6분의 1이 묻혀 있어요.', '오르도스 땅 밑엔, 중국 석탄 매장량의 육분의 일이 묻혀 있어요.'),
    ('2000년대 석탄값이 오르자, 이 도시는 중국에서 손꼽히는 부자 도시가 됐죠.', '이천년대 석탄값이 오르자, 이 도시는 중국에서 손꼽히는 부자 도시가 됐죠.')]),
  dict(chap=Q1, loc='square', attrib=MBA, shots=[('ge', MB + 'm4_wide.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
    ('돈이 넘치자, 2004년 시는 옛 도심에서 약 25km 떨어진 빈 땅에 새 도시를 그렸어요. 100만 명이 살 도시였죠. 이게 첫 번째 답이에요.', '돈이 넘치자, 이천사년 시는 옛 도심에서 약 이십오 킬로미터 떨어진 빈 땅에 새 도시를 그렸어요. 백만 명이 살 도시였죠. 이게 첫 번째 답이에요.')]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='museum', here=1, mm=True, attrib='오르도스 박물관 · 사진 Popolon · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'kb6.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그럼 그 돈으로 무엇부터 지었을까요? 광장 옆으로 걸어가 보면, 이 박물관이 나와요.', None)]),
  dict(chap=Q2, loc='museum', attrib='오페라하우스 · 사진 Popolon · CC BY-SA 4.0' + WC, note='Wikipedia(Kangbashi District)', shots=[('ge', FIT + 'kb5.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=1, t1='2006년', t2='시청이 통째로 이사'), lines=[
    ('원래 작은 시골 마을이 있던 땅이에요. 캉바시는 그 위에 길과 광장, 박물관, 극장부터 지었어요.', None),
    ('2006년엔 시청이 통째로 옮겨 왔죠. 사람보다 도시가 먼저 온 거예요.', '이천육년엔 시청이 통째로 옮겨 왔죠. 사람보다 도시가 먼저 온 거예요.')]),
  dict(chap=Q2, loc='museum', note=SELF, shots=[POP([(0, 2.5, '2010년 무렵 약 2만~3만 명')], side=dict(title=('2010년 무렵', 0), big=('2만~3만', 0), sub=('계획 100만 명', 0)))], lines=[
    ('그런데 2010년 무렵, 주민은 2만~3만 명 남짓이었어요. 아파트는 팔렸지만, 산 사람이 다 살러 오진 않았거든요.', '그런데 이천십년 무렵, 주민은 이만에서 삼만 명 남짓이었어요. 아파트는 팔렸지만, 산 사람이 다 살러 오진 않았거든요.')]),
  dict(chap=Q2, loc='museum', attrib=PEXS, note='올보르 대학 논문(오르도스 사채 위기)', shots=[('clip', '39640428', 2)], lines=[
    ('2011년엔 사채와 집값 거품이 꺼졌어요. 사람보다 도시를 먼저 지은 것, 이게 두 번째 답이에요.', '이천십일년엔 사채와 집값 거품이 꺼졌어요. 사람보다 도시를 먼저 지은 것, 이게 두 번째 답이에요.')]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='resid', here=2, mm=True, attrib=MBA, shots=[('ge', MB + 'm3_resid.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
    ('그럼 사람은 언제 왔을까요? 아파트 단지 쪽으로 가 보면, 아직 빈 땅도 보여요.', None)]),
  dict(chap=Q3, loc='resid', attrib='사진 Popolon · CC BY-SA 4.0' + WC, note='Wikipedia(Nikkei Asia 2021 인용)', shots=[('ge', FIT + 'kb4.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('사람을 부른 건 학교였어요. 이 지역 명문 고등학교가 캉바시로 옮겨 오자, 아이를 둔 가족들이 따라왔죠.', None)]),
  dict(chap=Q3, loc='resid', attrib=PEXS, note='Wikipedia(Nikkei Asia 2021 인용)', shots=[('clip', '35662754', 2)], lines=[
    ('학교 근처 아파트값이 오르고, 비어 있던 단지에도 하나둘 불이 켜지기 시작했어요.', None)]),
  dict(chap=Q3, loc='resid', note=SELF, shots=[POP([(0, 2.5, '2010년 무렵 약 2만~3만 명'), (1, 11.88, '2020년 11만 8,796명')], side=dict(title=('2020년 인구조사', 1), big=('11.9만', 1), sub=('10년 새 약 4배', 1)))], lines=[
    ('2010년 무렵 2만~3만 명이던 인구는', '이천십년 무렵 이만에서 삼만 명이던 인구는'),
    ('2020년 인구조사에서 11만 8,796명이 됐어요. 사람은 늦게 온다, 이게 세 번째 답이에요.', '이천이십년 인구조사에서 십일만 팔천칠백구십육 명이 됐어요. 사람은 늦게 온다, 이게 세 번째 답이에요.')]),
  # 반전
  dict(chap=Q4, loc='square', attrib='사진 Popolon · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'kb10.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('그런데 반전이 있어요. 캉바시는 유령도시가 아니라, 늦게 자라는 도시였어요.', None)]),
  dict(chap=Q4, loc='square', attrib='사진 Popolon · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'kb1.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('다만 11만 8천 명은, 계획한 100만 명의 8분의 1이에요. 도시는 다 지었는데, 채우는 데는 아직 한참 남았죠.', '다만 십일만 팔천 명은, 계획한 백만 명의 팔분의 일이에요. 도시는 다 지었는데, 채우는 데는 아직 한참 남았죠.')]),
  # 처음 자리로
  dict(chap=Q5, loc='square', attrib='사진 Fanghong · CC BY-SA 3.0' + WC, shots=[('ge', FIT + 'kb9.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('다시 칭기즈칸 광장이에요.', None),
    ('100만 명을 위해 지은 신도시가 빈 건, 돈은 빨리 오고 사람은 늦게 오기 때문이었어요.', '백만 명을 위해 지은 신도시가 빈 건, 돈은 빨리 오고 사람은 늦게 오기 때문이었어요.'),
    ('사람을 부르는 건 건물보다, 일자리와 학교였죠.', None)]),
  dict(chap=Q5, loc='square', attrib='위성 © Mapbox © Maxar · 국가데이터처 · 세종시의회', shots=[('ge', MB + 'm9_sejong.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
    ('우리 세종시는 처음 80만 명을 내걸었어요. 2025년 말 인구는 39만 8천 명이에요.', '우리 세종시는 처음 팔십만 명을 내걸었어요. 이천이십오년 말 인구는 삼십구만 팔천 명이에요.'),
    ('새 도시에 사람을 부르는 건 무엇일까요?', None)]),
  dict(chap=Q5, loc='square', end=True, attrib='사진 Popolon · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'kb2.jpg', 1.0, 1.15, 0.0, 0.0)], lines=[
    ('다음 편은 헬싱키. 헬싱키엔 왜 노숙인이 거의 없을까요?', None)]),
]

S1 = [
  dict(tag='캉바시', attrib='CC BY 2.0 · Uday Phalgun', loc='square', shots=[('ge', FITS + 'kb8.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('이 도시는 100만 명을 위해 지었어요.', '이 도시는 백만 명을 위해 지었어요.', '100만')]),
  dict(tag='석탄', loc='square', shots=[('clip', '31046309', 2)], lines=[
      ('땅 밑엔 중국 석탄의 6분의 1이 있죠.', '땅 밑엔 중국 석탄의 육분의 일이 있죠.', '6분의 1')]),
  dict(tag='오르도스', loc='square', shots=[('ge', MB + 'm4_wide.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('2004년, 빈 땅에 새 도시를 그렸어요.', '이천사년, 빈 땅에 새 도시를 그렸어요.', '2004년')]),
  dict(tag='캉바시', attrib='CC BY-SA 4.0 · Popolon', loc='square', shots=[('ge', FITS + 'kb2.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='석탄이', t2='지은 도시'), lines=[
      ('석탄 돈이 지은 도시죠.', None, '석탄')]),
  dict(tag='캉바시', loc='square', end=True, shots=[('clip', '39640433', 2)], lines=[('그런데 왜 비었을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='박물관', attrib='CC BY-SA 4.0 · Popolon', loc='museum', shots=[('ge', FITS + 'kb6.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('캉바시는 박물관부터 지었어요.', None, '박물관')]),
  dict(tag='극장', attrib='CC BY-SA 4.0 · Popolon', loc='museum', shots=[('ge', FITS + 'kb5.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('2006년엔 시청이 먼저 옮겨 왔죠.', '이천육년엔 시청이 먼저 옮겨 왔죠.', '시청')]),
  dict(tag='인구', loc='museum', shots=[POP([(0, 2.5, '2010년 무렵 2만~3만 명')])], lines=[
      ('그런데 주민은 2만~3만 명이었어요.', '그런데 주민은 이만에서 삼만 명이었어요.', '2만')]),
  dict(tag='캉바시', loc='museum', shots=[('clip', '39640431', 2)], sticker=dict(line=0, delay=0.8, t1='사람보다', t2='도시가 먼저'), lines=[
      ('사람보다 도시가 먼저 온 거죠.', None, '먼저')]),
  dict(tag='캉바시', loc='museum', end=True, shots=[('clip', '35662760', 2)], lines=[('사람은 언제 왔을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='캉바시', attrib='CC BY-SA 4.0 · Popolon', loc='resid', shots=[('ge', FITS + 'kb4.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('텅 빈 도시에 사람을 부른 건', None, '사람')]),
  dict(tag='학교', loc='resid', shots=[('clip', '35662754', 2)], lines=[
      ('명문 고등학교였어요.', None, '고등학교')]),
  dict(tag='인구', loc='resid', shots=[POP([(0, 2.5, '2010년 무렵'), (0, 11.88, '2020년 11만 8,796명')])], lines=[
      ('2020년엔 11만 8,796명이 됐죠.', '이천이십년엔 십일만 팔천칠백구십육 명이 됐죠.', '11만')]),
  dict(tag='캉바시', attrib='CC BY-SA 4.0 · Popolon', loc='resid', shots=[('ge', FITS + 'kb10.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='그래도', t2='계획의 8분의 1'), lines=[
      ('그래도 계획의 8분의 1이에요.', '그래도 계획의 팔분의 일이에요.', '8분의 1')]),
  dict(tag='캉바시', loc='resid', end=True, shots=[('clip', '39640428', 2)], lines=[('우리 신도시는 어떨까요? 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['캉바시', '오르도스', '중국 유령도시', '신도시', '네이멍구', '세계 도시 이야기', '도시의 비밀', '세종시', '도시이야기', '브동산']

SOURCES = [
    ('TIME·Atlas Obscura — 캉바시, 100만 명 규모 신도시로 계획, 한때 거의 비어 유령도시로 불림', 'https://www.atlasobscura.com/places/kangbashi'),
    ('China Story(ANU) — 오르도스, 중국 석탄 매장량의 6분의 1 / Caixin(ChinaFile) — 같은 내용', 'https://www.thechinastory.org/kangbashi-the-richest-ghost-town-in-china/'),
    ('Politis·Deccan Herald(NYT 전재) — 2004년 옛 도심에서 25~30km 떨어진 곳에 신도시 계획', 'https://en.politis.com.cy/news/world/1013037/kangbashi-the-city-that-waited-for-its-people'),
    ('Wikipedia「Kangbashi District」 — 2006년 시청 이전, 명문 고등학교 이전 뒤 집값 상승(Nikkei Asia 2021), 2020년 인구 11만 8,796명', 'https://en.wikipedia.org/wiki/Kangbashi_District'),
    ('Washington and Lee 대학 강의 자료 — 2010년 캉바시 인구 약 2만 8천 명 / Grist — 약 2만 명', 'https://econ274.academic.wlu.edu/2015/11/ordos-city-%ef%bc%88%e9%84%82%e5%b0%94%e5%a4%9a%e6%96%af%e5%b8%82%ef%bc%89/'),
    ('올보르 대학 논문 — 오르도스 사채·부동산 거품 2011년 붕괴', 'https://vbn.aau.dk/ws/files/270170096/taking_part_the_social_experience_of_informal_finance_in_ordos_inner_mongolia.pdf'),
    ('비즈워치(2025.5) — 세종시 착공 당시 80만 목표 / 세종시의회(위키트리 2026) — 2025년 말 세종시 인구 39만 8,536명', 'https://news.bizwatch.co.kr/article/real_estate/2025/05/13/0031'),
]
