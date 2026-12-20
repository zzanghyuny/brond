import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.009 싱가포르 — 새 형식(2026.12.18 Paul): 질문 하나를 들고 한 동네를 걷는다.
질문: 국민 대부분이 나라가 지은 집에 사는데, 왜 집값은 비쌀까?
  답 1(토아파요): 나라는 집을 빌려주지 않고 '팔았다'(1964 주택 소유 제도) — 열 중 아홉이 자기 집, 사고팔 수 있으니 값이 매겨진다
  답 2(피나클@덕스턴): 월급에서 떼는 연금(CPF)으로 집을 산다 — 집이 곧 노후 재산이라 모두가 값이 오르길 바란다
  답 3(스털링 로드, 첫 공공아파트): 땅의 약 90%는 나라 것 — 산 건 땅이 아니라 99년 동안 살 권리, 값은 '남은 시간'에 매겨진다
  반전: 99년이 끝나면 대부분 보상 없이 나라로(2017 장관) — 재건축으로 새 집을 받는 건 약 4%
  처음 자리로: 토아파요 → 서울 고덕강일 토지임대부(2026 본청약, 59㎡ 3억 4천만~3억 9천만 원 + 월 토지임대료)
"""
PH = '/home/claude/media/photos_sg/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_sg/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (103.60, 1.20, 104.05, 1.48)
STOPS = [('toapayoh', '토아파요'), ('pinnacle', '피나클@덕스턴'), ('stirling', '스털링 로드')]
Q0 = '질문  나라가 지은 집, 왜 이렇게 비쌀까'
Q1 = '답 1  나라가 집을 팔았다'
Q2 = '질문 2  그래도 왜 계속 올랐을까'
Q3 = '질문 3  이 집은 정말 영원히 내 것일까'
Q4 = '반전  99년이 끝나면'
Q5 = '다시 처음 자리'

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='나라가 지은',
    story=['국민 대부분이 나라가 지은 집에 사는데, 왜 집값은 비쌀까?',
           '→ 답 1: 나라는 집을 빌려주지 않고 팔았다(1964 주택 소유 제도) — 사고팔 수 있으니 값이 매겨진다 → 그래도 왜 계속 올랐을까?',
           '→ 답 2: 월급에서 떼는 연금(CPF)으로 집을 산다 — 집이 노후 재산이라 모두가 값이 오르길 바란다 → 그럼 이 집은 영원히 내 것일까?',
           '→ 답 3: 땅의 약 90%는 나라 것, 산 건 99년 동안 살 권리 — 값은 남은 시간에 매겨진다',
           '→ 반전: 99년이 끝나면 대부분 보상 없이 나라로(2017 장관), 재건축으로 새 집을 받는 건 약 4%',
           '답: 나라가 지은 집이 비싼 건 팔 수 있는 노후 재산이라서, 그 값은 99년이라는 시간에 매겨져 있다 — 서울 고덕강일 토지임대부와 비교'],
    no=9, city='싱가포르', country='싱가포르', slug='singapore', key='sg', series_id='CITY-009-SINGAPORE',
    title='나라가 지은 집인데, 왜 이렇게 비쌀까', subtitle='싱가포르 공공아파트를 걸으며 찾은 세 겹의 답',
    yt_title='나라가 지은 집인데, 왜 이렇게 비쌀까 | 싱가포르 · 세계 도시 이야기',
    title_options=['나라가 지은 집인데, 왜 이렇게 비쌀까 (추천)', '공공아파트가 100만 달러에 팔리는 나라', '집값이 99년짜리 시간에 매겨지는 나라',
                   '연금으로 집을 사는 나라의 비밀', '99년 뒤 나라로 돌아가는 내 집'],
    shorts={'S1': ('공공아파트가', '100만 달러?'), 'S2': ('연금으로', '집을 사는 나라'), 'S3': ('99년 뒤', '사라지는 내 집')},
    shorts_title={'S1': '나라가 지은 아파트가 100만 달러에 팔리는 이유 | 싱가포르 · 세계 도시 이야기',
                  'S2': '연금으로 집을 사는 나라, 집값은 어떻게 될까 | 싱가포르 · 세계 도시 이야기',
                  'S3': '99년 뒤 나라로 돌아가는 내 집, 사시겠어요? | 싱가포르 · 세계 도시 이야기'},
    px='/home/claude/media/pexels_sg/', geo='/home/claude/brond/scripts/dosi/ep9-singapore/geo.json',
    work='/home/claude/work/ep9n/', center=(103.82, 1.35),
    stops=STOPS, minimap_bounds=MM, minimap_outline=['toapayoh', 'queenstown'], minimap_layers=['toapayoh'], minimap_rivers=[],
    names={'LONG': 'singapore-hdb-price-youtube', 'S1': 'singapore-hdb-price-shorts-1', 'S2': 'singapore-hdb-price-shorts-2', 'S3': 'singapore-hdb-price-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(Don Christie · Seloloving · Littlemisshy · Someformofhuman · Zairon)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/singapore-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'Don Christie(1963), 「Braddell Road, Singapore」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Don Christie(1964), 「Kampong in Singapore」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Seloloving(2021), 「Block 45 Stirling Road」·「Blocks 48 and 49 Stirling Road」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Littlemisshy, 「7-storey slab blocks」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'ProjectManhattan, 「Void deck」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Someformofhuman(2010), 「Pinnacle@Duxton」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Zairon, 「Pinnacle@Duxton」 · CC BY-SA 4.0 · Wikimedia Commons'],
    yt_intro='싱가포르 사람 10명 중 8명은 나라(HDB)가 지은 아파트에 살아요. 그런데 2025년 이 공공아파트가 100만 싱가포르달러 넘게 팔린 게 1,594채예요. 토아파요에서 도심 피나클@덕스턴, 첫 공공아파트가 선 스털링 로드까지 걸으며 \'나라가 지은 집이 왜 비쌀까\'의 답을 세 겹으로 따라가 봤어요 — 사고팔 수 있는 집, 연금으로 사는 노후 재산, 그리고 99년이라는 시간.',
    shorts_desc={'S1': '싱가포르는 국민 약 80%가 나라(HDB)가 지은 아파트에 살고, 그중 90%가 자기 집이에요. 나라가 1964년부터 집을 빌려주지 않고 팔았기 때문이죠. 2025년엔 이 공공아파트가 100만 싱가포르달러 넘게 팔린 게 1,594채였어요.\n출처: HDB 지속가능성 보고서, EdgeProp Singapore(2026.1)',
                 'S2': '싱가포르 사람은 월급 일부를 연금(CPF)으로 떼어 두고, 이 돈으로 공공아파트 값을 내요. 그래서 집이 곧 노후 재산이고, 모두가 값이 오르길 바라게 되죠. 도심 공공아파트 피나클@덕스턴 5룸은 2026년 9월 172만 싱가포르달러에 팔렸어요.\n출처: Malay Mail(2026.10), HDB',
                 'S3': '싱가포르 땅의 약 90%는 나라 땅이고, 공공아파트는 99년짜리예요. 2017년 국가개발부 장관은 기간이 끝나면 대부분의 집이 보상 없이 나라로 돌아간다고 밝혔어요. 재건축으로 새 집을 받은 건 약 4%뿐이에요.\n출처: Land Portal(NUS), 싱가포르 국가개발부 장관 발언 보도'},
    thumbs=dict(LONG=dict(img=CM + 'c11_pinnacle.jpg', cx=0.5, lines=['나라가 지은 집', '왜 이렇게', '비쌀까'], sub='2025년 100만 달러 넘게 ', accent='1,594채', credit='사진 Someformofhuman · CC BY-SA 3.0'),
                LONG_B=dict(img=CM + 'c06_stirling45.jpg', cx=0.5, lines=['99년이 지나면', '사라지는', '내 집'], sub='싱가포르 공공아파트 ', accent='99년', credit='사진 Seloloving · CC BY-SA 4.0'),
                LONG_C=dict(img=CM + 'c12_pinnacle04.jpg', cx=0.5, lines=['연금으로', '집을 사는', '나라'], sub='도심 공공아파트 ', accent='172만 달러', credit='사진 Zairon · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=FITS + 'c11_pinnacle.jpg', credit='사진 Someformofhuman · CC BY-SA 3.0', cx=0.5, cy=0.5, big='100만 달러', small='나라가 지은 아파트 값'),
                S2=dict(kind='photo', img=FITS + 'c12_pinnacle04.jpg', credit='사진 Zairon · CC BY-SA 4.0', cx=0.5, cy=0.5, big='연금', small='으로 집을 사는 나라'),
                S3=dict(kind='photo', img=FITS + 'c06_stirling45.jpg', credit='사진 Seloloving · CC BY-SA 4.0', cx=0.5, cy=0.5, big='99년', small='그 뒤엔 나라로 돌아가는 집')),
)

# 도착: 섬 한가운데 토아파요, 남쪽 도심 피나클, 첫 공공아파트 스털링 로드
ARRIVE = ('anim', 'map', dict(bounds=(103.64, 1.22, 104.02, 1.46), city_land=True,
    layers=[dict(g='toapayoh', color='brass', width=2.2, alpha=1.0, fill=0.5, at=0, d=0.3, label=('토아파요', 103.861, 1.352), lcolor='brass')],
    markers=[dict(p='pinnacle', label='피나클@덕스턴', at=1, color='ink', r=6, off=(1, 0.9), lcolor='ink', size=24),
             dict(p='stirling', label='스털링 로드(첫 공공아파트)', at=1, d=0.4, color='ink', r=6, off=(-1, 0.9), anchor='rm', lcolor='ink', size=24)],
    side=dict(title=('싱가포르 섬 한가운데', 0), big=('10명 중 8명', 0), sub=('나라가 지은 아파트에 살아요', 0), sub2=('오늘 걸을 세 곳', 1))))

LONG = [
  # ── 질문
  dict(chap=Q0, loc='toapayoh', title=True, attrib=PEX, shots=[('clip', '14372130', 1), ('clip', '14372134', 2)], lines=[
    ('싱가포르 사람 10명 중 8명은, 나라가 지은 아파트에 살아요.', '싱가포르 사람 열 명 중 여덟 명은, 나라가 지은 아파트에 살아요.'),
    ('우리로 치면 모두가 LH 아파트에 사는 셈이죠.', None)]),
  dict(chap=Q0, loc='toapayoh', attrib=PEX, shots=[('clip', '32650605', 2), ('clip', '14371866', 2)], caption=dict(line=0, t1='1,594채', t2='2025년 100만 달러 이상 거래'), lines=[
    ('그런데 작년 이 공공아파트가 100만 싱가포르달러 넘게 팔린 게, 1,594채예요.', '그런데 작년 이 공공아파트가 백만 싱가포르달러 넘게 팔린 게, 천오백구십사 채예요.'),
    ('나라가 지은 집인데, 왜 이렇게 비쌀까요?', None)]),
  # ── 도착
  dict(chap=Q0, attrib=OSM, note=SELF, shots=[ARRIVE], lines=[
    ('답을 찾아 먼저 섬 한가운데, 토아파요로 가 볼게요.', None),
    ('그리고 도심을 지나, 이 나라 첫 공공아파트까지 걸어 볼 거예요.', None)]),
  dict(chap=Q0, loc='toapayoh', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm2_toapayoh.jpg', 1.3, 1.0, 0.2, -0.2)], lines=[
    ('토아파요는 1960년대 나라가 통째로 지은 신도시예요.', '토아파요는 천구백육십 년대 나라가 통째로 지은 신도시예요.'),
    ('그리고 작년, 100만 달러 넘는 공공아파트가 가장 많이 팔린 동네이기도 해요.', '그리고 작년, 백만 달러 넘는 공공아파트가 가장 많이 팔린 동네이기도 해요.')]),
  # ── 답 1
  dict(chap=Q1, loc='singapore', attrib='사진 Don Christie(1963) · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c13_braddell.jpg', 1.0, 1.15, 0.2, 0.0)], lines=[
    ('이 동네가 생기기 전, 싱가포르 사람 대부분은 이런 판잣집에 살았어요.', None),
    ('그래서 나라가 직접 아파트를 짓기 시작했죠.', None)]),
  dict(chap=Q1, loc='stirling', attrib='사진 Littlemisshy · CC BY-SA 4.0' + WC, shots=[('ge', CM + 'c08_slab.jpg', 1.15, 1.0, 0.0, 0.2)], caption=dict(line=0, t1='1964', t2='주택 소유 제도'), lines=[
    ('그런데 1964년, 나라는 이 집을 빌려주지 않고 팔기로 했어요.', '그런데 천구백육십사년, 나라는 이 집을 빌려주지 않고 팔기로 했어요.'),
    ('국민 모두를 집주인으로 만들겠다는 거였죠.', None)]),
  dict(chap=Q1, loc='toapayoh', attrib=PEX, shots=[('clip', '32118512', 1), ('clip', '34426534', 2)], caption=dict(line=0, t1='90%', t2='공공아파트에 사는 사람 중 자기 집'), lines=[
    ('그래서 지금 공공아파트에 사는 사람의 90%가, 자기 집이에요.', '그래서 지금 공공아파트에 사는 사람의 구십 퍼센트가, 자기 집이에요.'),
    ('사고팔 수 있는 집이니, 값이 매겨지는 거죠. 이게 첫 번째 답이에요.', None)]),
  # ── 질문 2 → 답 2
  dict(chap=Q2, loc='pinnacle', attrib=PEX, shots=[('clip', '14372138', 2), ('clip', '14371849', 3)], lines=[
    ('그런데 값이 매겨진다고, 이렇게까지 오를까요?', None),
    ('이번엔 남쪽 도심으로 내려가 볼게요.', None)]),
  dict(chap=Q2, loc='pinnacle', here=1, mm=True, attrib='사진 Someformofhuman(2010) · CC BY-SA 3.0' + WC, shots=[('ge', FIT + 'c11_pinnacle.jpg', 1.0, 1.2, 0.0, -0.5)], lines=[
    ('도심 한가운데 선 50층짜리 공공아파트, 피나클@덕스턴이에요.', '도심 한가운데 선 오십 층짜리 공공아파트, 피나클 앳 덕스턴이에요.')]),
  dict(chap=Q2, loc='pinnacle', attrib=PEX, shots=[('clip', '32702143', 2)], caption=dict(line=0, t1='172만', t2='2026년 9월 · 싱가포르달러'), lines=[
    ('올해 9월, 이 아파트 한 채는 172만 싱가포르달러에 팔렸어요.', '올해 구월, 이 아파트 한 채는 백칠십이만 싱가포르달러에 팔렸어요.')]),
  dict(chap=Q2, loc='pinnacle', attrib=PEX, shots=[('clip', '14371851', 2), ('clip', '33667562', 1)], lines=[
    ('비밀은 월급에 있어요. 이 나라 사람들은 월급 일부를 연금으로 떼어 두는데,', None),
    ('이 연금으로 집값을 낼 수 있거든요.', None)]),
  dict(chap=Q2, loc='pinnacle', attrib='사진 Zairon · CC BY-SA 4.0' + WC, shots=[('ge', FIT + 'c12_pinnacle04.jpg', 1.0, 1.18, 0.0, 0.3)], lines=[
    ('그러니 집이 곧 노후 재산이에요. 값이 오르길, 모두가 바라게 되죠.', None),
    ('정부도 공공아파트를 \'좋은 노후 자산\'이라고 말해 왔어요. 이게 두 번째 답이에요.', None)]),
  # ── 질문 3 → 답 3
  dict(chap=Q3, loc='stirling', attrib=PEX, shots=[('clip', '14372134', 7)], lines=[
    ('그렇다면 이 집값은, 끝없이 오를까요?', None),
    ('답을 찾으러, 이 나라에서 가장 오래된 공공아파트로 가 볼게요.', None)]),
  dict(chap=Q3, loc='stirling', here=2, mm=True, attrib='사진 Seloloving(2021) · CC BY-SA 4.0' + WC, shots=[('ge', CM + 'c06_stirling45.jpg', 1.15, 1.0, -0.2, 0.0)], caption=dict(line=0, t1='1960', t2='첫 공공아파트 · 스털링 로드'), lines=[
    ('1960년에 지은 스털링 로드 아파트예요.', '천구백육십년에 지은 스털링 로드 아파트예요.'),
    ('여기서 세 번째 답이 보여요.', None)]),
  dict(chap=Q3, loc='singapore', attrib=MBA, shots=[('ge', MB + 'm5_island.jpg', 1.0, 1.25, 0.0, 0.0)], caption=dict(line=0, t1='약 90%', t2='나라가 가진 땅'), lines=[
    ('1960년엔 44%였던 나라 땅이, 사들이고 바다를 메워 지금은 약 90%가 됐어요.', '천구백육십년엔 사십사 퍼센트였던 나라 땅이, 사들이고 바다를 메워 지금은 약 구십 퍼센트가 됐어요.'),
    ('그래서 사람들이 산 건 땅이 아니라, 99년 동안 살 권리였어요.', '그래서 사람들이 산 건 땅이 아니라, 구십구 년 동안 살 권리였어요.')]),
  dict(chap=Q3, loc='stirling', attrib='사진 Seloloving(2021) · CC BY-SA 4.0' + WC, shots=[('ge', CM + 'c07_stirling48.jpg', 1.0, 1.15, 0.3, 0.0)], lines=[
    ('결국 이 집값은, 남은 시간에 매겨져 있는 거예요. 이게 세 번째 답이에요.', None)]),
  # ── 반전
  dict(chap=Q4, loc='singapore', attrib=PEX, shots=[('clip', '8598739', 2)], lines=[
    ('그런데 99년이 끝나면 어떻게 될까요?', '그런데 구십구 년이 끝나면 어떻게 될까요?'),
    ('2017년, 이 나라 국가개발부 장관이 분명히 말했어요. 대부분의 집은 보상 없이 나라로 돌아간다고요.', '이천십칠년, 이 나라 국가개발부 장관이 분명히 말했어요. 대부분의 집은 보상 없이 나라로 돌아간다고요.')]),
  dict(chap=Q4, loc='singapore', attrib=PEX, shots=[('clip', '37495816', 2)], caption=dict(line=0, t1='약 4%', t2='재건축으로 새 집을 받은 비율'), lines=[
    ('재건축으로 새 집을 받은 아파트는 약 4%뿐이었죠.', '재건축으로 새 집을 받은 아파트는 약 사 퍼센트뿐이었죠.'),
    ('2018년엔 총리도, 기간이 끝나면 집값이 0이 되는 게 공정하다고 했죠.', '이천십팔년엔 총리도, 기간이 끝나면 집값이 영이 되는 게 공정하다고 했죠.'),
    ('그래서 지금 이 나라에선, 새 집일수록 비싸고 오래된 집은 값이 떨어져요.', None)]),
  # ── 처음 자리로
  dict(chap=Q5, loc='toapayoh', attrib=PEX, shots=[('clip', '32358051', 2)], lines=[
    ('다시 토아파요예요.', None),
    ('나라가 지은 집이 비싼 건, 사고팔 수 있는 노후 재산이기 때문이에요. 그 값은 99년이라는 시간에 매겨져 있고요.', '나라가 지은 집이 비싼 건, 사고팔 수 있는 노후 재산이기 때문이에요. 그 값은 구십구 년이라는 시간에 매겨져 있고요.')]),
  dict(chap=Q5, loc='singapore', attrib=PEX, note='서울주택도시공사(SH) 2026년 본청약 공고', shots=[('clip', '14372135', 2)], lines=[
    ('서울에도 비슷한 집이 있어요. 땅은 공공이 갖고 건물만 파는 토지임대부 주택이에요.', None),
    ('올해 고덕강일 59㎡가 3억 원대에 나왔죠. 대신 매달 땅값을 따로 내요.', '올해 고덕강일 오십구 제곱미터가 삼억 원대에 나왔죠. 대신 매달 땅값을 따로 내요.')]),
  dict(chap=Q5, loc='singapore', end=True, attrib=PEX, shots=[('clip', '12959593', 3)], lines=[
    ('다음 편은 두바이. 사막 나라는 왜 바다에 섬을 만들었을까요?', None)]),
]

S1 = [   # 답 1: 나라가 팔았다
  dict(tag='싱가포르 공공아파트', loc='toapayoh', shots=[('clip', '14372130', 1)], lines=[
      ('싱가포르 사람 10명 중 8명은 나라가 지은 아파트에 살아요.', '싱가포르 사람 열 명 중 여덟 명은 나라가 지은 아파트에 살아요.', '10명 중 8명')]),
  dict(tag='2025년', loc='toapayoh', shots=[('clip', '32650605', 2)], lines=[
      ('그런데 작년 이 아파트가 100만 달러 넘게 팔린 게 1,594채예요.', '그런데 작년 이 아파트가 백만 달러 넘게 팔린 게 천오백구십사 채예요.', '1,594채')]),
  dict(tag='1964년', attrib='사진 Littlemisshy · CC BY-SA 4.0', loc='stirling', shots=[('ge', FITS + 'c08_slab.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1964년부터 나라는 이 집을 빌려주지 않고 팔았거든요.', '천구백육십사년부터 나라는 이 집을 빌려주지 않고 팔았거든요.', '팔았거든요')]),
  dict(tag='자기 집 90%', loc='toapayoh', shots=[('clip', '32118512', 1)], lines=[
      ('그래서 사는 사람의 90%가 자기 집, 사고팔 수 있으니 값이 붙죠.', '그래서 사는 사람의 구십 퍼센트가 자기 집, 사고팔 수 있으니 값이 붙죠.', '90%')]),
  dict(tag='싱가포르', loc='singapore', end=True, shots=[('clip', '34862466', 3)], lines=[('그런데 이게 답의 전부가 아니에요. 본편에서 이어져요.', None, '본편')]),
]
S2 = [   # 답 2: 연금으로 산다
  dict(tag='피나클@덕스턴', attrib='사진 Someformofhuman · CC BY-SA 3.0', loc='pinnacle', shots=[('ge', FITS + 'c11_pinnacle.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('도심의 50층 공공아파트, 피나클@덕스턴.', '도심의 오십 층 공공아파트, 피나클 앳 덕스턴.', '50층')]),
  dict(tag='2026년 9월', loc='pinnacle', shots=[('clip', '32702143', 2)], lines=[
      ('올해 9월 한 채가 172만 싱가포르달러에 팔렸어요.', '올해 구월 한 채가 백칠십이만 싱가포르달러에 팔렸어요.', '172만')]),
  dict(tag='연금(CPF)', loc='pinnacle', shots=[('clip', '14371851', 2)], lines=[
      ('이 나라 사람들은 월급에서 떼어 둔 연금으로 집값을 내요.', None, '연금')]),
  dict(tag='노후 재산', attrib='사진 Zairon · CC BY-SA 4.0', loc='pinnacle', shots=[('ge', FITS + 'c12_pinnacle04.jpg', 1.0, 1.25, 0.0, 0.0)],
       sticker=dict(line=0, delay=0.8, t1='집 = 노후 재산', t2='모두가 오르길 바란다'), lines=[
      ('집이 곧 노후 재산이니, 모두가 값이 오르길 바라게 되죠.', None, '노후 재산')]),
  dict(tag='싱가포르', loc='singapore', end=True, shots=[('clip', '36713082', 3)], lines=[('그럼 이 집은 영원히 내 것일까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [   # 답 3 + 반전: 99년
  dict(tag='첫 공공아파트 · 1960', attrib='사진 Seloloving · CC BY-SA 4.0', loc='stirling', shots=[('ge', FITS + 'c06_stirling45.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('싱가포르 공공아파트를 사면, 사실 땅은 내 것이 아니에요.', None, '땅')]),
  dict(tag='나라 땅 약 90%', loc='singapore', shots=[('clip', '14372134', 3)], lines=[
      ('땅의 약 90%가 나라 것이라, 99년 동안 살 권리를 사는 거죠.', '땅의 약 구십 퍼센트가 나라 것이라, 구십구 년 동안 살 권리를 사는 거죠.', '99년')]),
  dict(tag='2017년', loc='singapore', shots=[('clip', '8598739', 2)], lines=[
      ('기간이 끝나면 대부분 보상 없이 나라로 돌아가요.', None, '보상 없이')]),
  dict(tag='재건축 약 4%', attrib='사진 Seloloving · CC BY-SA 4.0', loc='stirling', shots=[('ge', FITS + 'c07_stirling48.jpg', 1.0, 1.25, 0.0, 0.0)],
       sticker=dict(line=0, delay=0.8, t1='집값 =', t2='남은 시간'), lines=[
      ('그래서 이 나라 집값은, 남은 시간에 매겨져 있어요.', None, '남은 시간')]),
  dict(tag='싱가포르', loc='singapore', end=True, shots=[('clip', '12959593', 3)], lines=[('서울에도 비슷한 집이 있어요. 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['싱가포르', 'HDB', '공공아파트', '세계 도시 이야기', '도시의 비밀', '토지임대부', '99년 임차', 'CPF', '싱가포르 집값', '피나클앳덕스턴',
        '토아파요', '고덕강일', '도시이야기', '브동산']

SOURCES = [
    ('HDB 지속가능성 보고서 FY23 — 공공아파트에 싱가포르 거주자 약 80%, 그중 90%가 자기 집, 2024년 주택 소유 제도 60주년(1964년 시작)', 'https://www.hdb.gov.sg/-/media/doc/BRI/HDB-SR-FY23.pdf'),
    ('EdgeProp Singapore(2026.1.23) — 2025년 100만 싱가포르달러 이상 공공아파트 재판매 1,594채(사상 최다)', 'https://edgeprop.sg/property-news/hdb-resale-price-growth-slows-million-dollar-flats-prices-gain-23-4q2025'),
    ('Stacked Homes — 2025년 100만 달러 이상 거래가 가장 많은 동네 토아파요(12월 4일 기준 283채)', 'https://stackedhomes.com/hdb-resale-market-review-outlook-2026/'),
    ('Malay Mail(2026.10.7) — 피나클@덕스턴 5룸 172만 싱가포르달러, 2026년 9월 최고가', 'https://www.malaymail.com/news/singapore/2026/10/07/singapores-hdb-market-splits-record-s1m-deals-slower-overall-sales/238098'),
    ('Land Portal(NUS, 2021) — 국민 90%가 집주인, 나라가 땅의 90%를 가짐(1960년 44%)', 'https://landportal.org/node/217945'),
    ('The Independent SG(2019) — 2018년 10월 리셴룽 총리: 99년이 끝나면 공공아파트 값이 0이 되는 것은 공정하다 / 2019년 로런스 웡 장관: 공공아파트는 좋은 노후 자산', 'https://theindependent.sg/?p=105935'),
    ('The Independent SG 외 — 2017년 로런스 웡 국가개발부 장관: 대부분의 공공아파트는 99년이 끝나면 보상 없이 HDB로 돌아감, 재건축(SERS) 약 4%', 'https://theindependent.sg/pm-lee-housing-prices-will-continue-to-reflect-that-you-have-a-good-place-to-live/'),
    ('CPF Board(싱가포르 중앙적립기금) — 연금 계좌(CPF 일반 계좌)로 공공아파트 값·대출을 낼 수 있음', 'https://www.cpf.gov.sg/member/home-ownership'),
    ('SBS Biz(2026.10.16) — 고덕강일3단지 토지임대부 본청약, 59㎡ 건물 분양가 3억 4천만~3억 9천만 원, 월 토지임대료 51만 1,500원', 'https://biz.sbs.co.kr/amp/article/20000340525'),
]
