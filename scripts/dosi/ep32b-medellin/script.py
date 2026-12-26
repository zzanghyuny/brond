# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.032 메데인(콜롬비아) — 새 형식(2026.12.18 Paul).
질문: 위험한 산동네는 어떻게 에스컬레이터 마을이 됐을까?
  답 1(산하비에르역): 산이 동네를 도시에서 떼어 놓았다 — 계단 약 350개, 28층 높이, 1991년 살인율 381
  답 2(산토도밍고): 하늘길을 이었다 — 2004년 케이블카, 2시간 → 30분, 도서관
  답 3(코무나 13): 계단 자리에 에스컬레이터 — 2011년 6구간 384m, 벽화
  반전: 2025년 방문객 약 198만 명, 일상을 잃은 주민
  처음 자리로: 서울 이화동 벽화마을, 2016년 주민이 지운 계단 그림
"""
PH = '/home/claude/media/photos_me6/'
MB = '/home/claude/media/mapbox_me6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 도식'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
def ph(n, z=1.15): return [('ge', FIT + n + '.jpg', 1.0, z, 0.0, 0.0)]
def phs(n, z=1.25): return [('ge', FITS + n + '.jpg', 1.0, z, 0.0, 0.0)]
def mb(n, z=1.3): return [('ge', MB + n + '.jpg', 1.0, z, 0.0, 0.0)]
MM = (-75.650, 6.205, -75.525, 6.315)
STOPS = [('sanjavier', '산하비에르역'), ('santodomingo', '산토도밍고'), ('comuna', '코무나 13')]
BG = '사진 Bernard Gagnon · CC BY-SA 4.0' + WC
Q0 = '질문  산동네에 웬 에스컬레이터'
Q1 = '질문 1  왜 위험한 동네였나'
Q2 = '질문 2  어떻게 도시와 이었나'
Q3 = '질문 3  왜 에스컬레이터였나'
Q4 = '반전  사람이 너무 많이 온다'
Q5 = '다시 처음 자리'
WALK = ('anim', 'climb', dict(steps=dict(slope=0, walk=0), labels=dict(walk='계단 약 350개', top='윗동네', base='아랫길'), side=dict(title=('코무나 13 비탈', 0), big=('28층 높이', 0), sub=('걸어서 30분 넘게', 0))))
ESC = ('anim', 'climb', dict(steps=dict(esc=0), labels=dict(esc='에스컬레이터 6구간', top='윗동네', base='아랫길'), side=dict(title=('2011년 12월', 0), big=('384m', 0), sub=('30분 넘던 길이 약 6분', 0))))
MUR = ('anim', 'bars', dict(title='케이블카가 지나는 동네의 살인율 (10만 명당)', items=[('2003년', 188, '188건', 'ink', 0), ('2008년', 30, '30건', 'brass', 0)]))
MURS = ('anim', 'bars', dict(title='10만 명당 살인율', items=[('2003년', 188, '188건', 'ink', 0), ('2008년', 30, '30건', 'brass', 0)]))
VIS = ('anim', 'bars', dict(title='2025년 에스컬레이터 방문객 약 198만 명', items=[('외국인', 103, '약 103만 명', 'brass', 0), ('콜롬비아인', 95, '약 95만 명', 'ink', 0)]))

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True, question_key='산동네',
    story=['위험한 산동네는 어떻게 에스컬레이터 마을이 됐을까?',
           '→ 답 1: 산이 동네를 도시에서 떼어 놓았다 — 계단 약 350개, 28층 높이. 1991년 살인율은 10만 명당 381건 → 그럼 떨어진 동네를 어떻게 이었나?',
           '→ 답 2: 하늘길 — 2004년 케이블카, 두 시간 길이 30분으로, 정류장 옆엔 도서관 → 그런데 코무나 13은 왜 에스컬레이터였나?',
           '→ 답 3: 계단 자리를 그대로 바꿨다 — 2011년 6구간 384m, 벽엔 청년들의 벽화',
           '→ 반전: 2025년 방문객 약 198만 명 — 조용한 일상을 잃은 주민',
           '답: 산에 갈라진 동네를 하늘길과 계단으로 도시에 다시 이었기 때문 — 서울 이화동은 주민이 계단 그림을 지웠다'],
    no=32, city='메데인', country='콜롬비아', slug='medellin', key='me', series_id='CITY-032-MEDELLIN',
    title='위험한 산동네는 어떻게 에스컬레이터 마을이 됐을까', subtitle='메데인을 걸으며 찾은 세 겹의 답',
    yt_title='위험한 산동네는 어떻게 에스컬레이터 마을이 됐을까 | 메데인(콜롬비아) · 세계 도시 이야기',
    title_options=['위험한 산동네는 어떻게 에스컬레이터 마을이 됐을까 (추천)', '산동네 골목에 에스컬레이터가 있다', '계단 350개를 에스컬레이터로 바꾼 마을', '케이블카로 출근하는 도시', '세계에서 가장 위험했던 도시의 변신'],
    shorts={'S1': ('28층 높이를', '걸어 오른 동네'), 'S2': ('케이블카로', '출근하는 도시'), 'S3': ('골목 안의', '에스컬레이터')},
    shorts_title={'S1': '28층 높이를 매일 걸어 오른 동네 | 메데인(콜롬비아) · 세계 도시 이야기',
                  'S2': '케이블카로 출근하는 도시 | 메데인(콜롬비아) · 세계 도시 이야기',
                  'S3': '산동네 골목에 에스컬레이터가 있다 | 메데인(콜롬비아) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_me6/', geo='/home/claude/brond/scripts/dosi/ep32b-medellin/geo.json',
    work='/home/claude/work/ep32n/', center=(-75.5700, 6.2470),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'medellin-escalator-youtube', 'S1': 'medellin-escalator-shorts-1', 'S2': 'medellin-escalator-shorts-2', 'S3': 'medellin-escalator-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/medellin-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'Juan Gómez, 「Escaleras eléctricas de la comuna 13, Medellín」 01·02·03 · CC BY 2.0 · Wikimedia Commons',
                   'Bernard Gagnon, 「Comuna 13, Medellín」 04·05·06, 「Graffiti in Comuna 13, Medellín」 01·05 · CC BY-SA 4.0 · Wikimedia Commons',
                   'JoranL, 「Metrocable and Comuna 1 in Medellín」 01·02, 「Metrocable cabin high over Medellín」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Albeiror24, 「Barrio Santo Domingo Savio」 · 퍼블릭 도메인 · Wikimedia Commons',
                   'Steffen Schmitz, 「Medellín, San Javier, 2023-07 CN-09」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'José Luiz, 「Views - Comuna 13 - Medellín - Colombia 2024」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'travel oriented, 「Ihwa Mural Village october 7」 · CC BY-SA 2.0 · Wikimedia Commons'],
    yt_intro='콜롬비아 메데인의 산비탈 동네엔 골목을 오르내리는 지붕 있는 에스컬레이터가 있어요. 한때 세계에서 가장 위험하다던 도시의 산동네가 어떻게 이렇게 바뀌었을까요? 산하비에르역에서 산토도밍고, 코무나 13까지 걸으며 답을 세 겹으로 찾아봤어요 — 산이 갈라놓은 동네, 하늘로 이은 길, 그리고 계단 자리에 놓인 에스컬레이터.',
    shorts_desc={'S1': '메데인 코무나 13의 한 동네는 계단 약 350개, 28층 높이를 걸어 올라야 했어요. 1991년 메데인의 살인율은 10만 명당 381건이었어요.\n출처: Taipei Times(AFP), 메데인시',
                 'S2': '2004년 메데인은 지하철역에 케이블카를 붙였어요. 두 시간 걸리던 시내 길이 30분이 됐어요.\n출처: WRI, Axios',
                 'S3': '2011년 12월 코무나 13의 계단 자리에 6구간 384m 에스컬레이터가 놓였어요. 30분 넘던 길이 약 6분이 됐어요.\n출처: 메데인시, Atlas Obscura'},
    thumbs=dict(LONG=dict(img=CM + 'me5.jpg', cx=0.5, lines=['산동네에 왜', '에스컬레이터가', '있을까'], sub='코무나 13 · ', accent='384m', credit='사진 Juan Gómez · CC BY 2.0'),
                LONG_B=dict(img=CM + 'me3.jpg', cx=0.35, lines=['28층 높이를', '걸어 오른 동네'], sub='계단 약 ', accent='350개', credit='사진 Bernard Gagnon · CC BY-SA 4.0'),
                LONG_C=dict(img=CM + 'me11.jpg', cx=0.5, lines=['케이블카로', '출근하는 도시'], sub='두 시간이 ', accent='30분으로', credit='사진 JoranL · CC BY-SA 4.0'),
                S1=dict(kind='photo', img=FITS + 'me2.jpg', credit='사진 Bernard Gagnon · CC BY-SA 4.0', cx=0.5, cy=0.5, big='350계단', small='코무나 13 비탈'),
                S2=dict(kind='photo', img=FITS + 'me9.jpg', credit='사진 JoranL · CC BY-SA 4.0', cx=0.5, cy=0.5, big='30분', small='두 시간 걸리던 시내 길'),
                S3=dict(kind='photo', img=CM + 'me6.jpg', credit='사진 Juan Gómez · CC BY 2.0', cx=0.5, cy=0.5, big='384m', small='골목 안 에스컬레이터')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='sanjavier', label='산하비에르역', at=0, d=0.2, color='ink', r=7, off=(1, -0.5), lcolor='ink', size=24),
             dict(p='santodomingo', label='산토도밍고', at=0, d=0.7, color='ink', r=7, off=(-1, -0.3), anchor='rm', lcolor='ink', size=24),
             dict(p='comuna', label='코무나 13', at=0, d=1.1, color='brass', r=9, off=(1, 0.7), lcolor='brass', size=26)],
    side=dict(title=('메데인 1991년', 0), big=('381건', 0), sub=('인구 10만 명당 살인', 0))))

LONG = [
  dict(chap=Q0, loc='medellin', title=True, attrib=PEX, shots=[('clip', '31563421', 4), ('clip', '12409200', 3)], lines=[
    ('콜롬비아 메데인. 산으로 둘러싸인 골짜기에 들어앉은 도시예요.', None),
    ('그런데 이 도시 서쪽 산비탈엔, 골목을 오르내리는 에스컬레이터가 있어요.', None)]),
  dict(chap=Q0, loc='comuna', attrib='코무나 13 에스컬레이터 · 사진 Juan Gómez · CC BY 2.0' + WC, shots=ph('me5'), lines=[
    ('쇼핑몰이 아니라, 사람들이 사는 산동네 한가운데예요.', None)]),
  dict(chap=Q0, loc='medellin', attrib=OSM, note='메데인시(1991년 살인율) · 브동산 자체 제작 개략도', shots=[ARRIVE], lines=[
    ('한때 세계에서 가장 위험하다던 도시의 산동네는, 어떻게 에스컬레이터 마을이 됐을까요?', None),
    ('산하비에르역에서 시작해, 케이블카를 타고 산토도밍고에 갔다가, 코무나 13까지 올라가 볼게요.', '산하비에르역에서 시작해, 케이블카를 타고 산토도밍고에 갔다가, 코무나 십삼까지 올라가 볼게요.')]),
  # 답 1
  dict(chap=Q1, loc='sanjavier', here=0, mm=True, attrib='산하비에르 · 사진 Steffen Schmitz · CC BY-SA 4.0' + WC, shots=ph('me21'), lines=[
    ('먼저 도착한 곳은 산하비에르역이에요. 지하철은 여기까지, 이제부턴 비탈이 시작돼요.', None)]),
  dict(chap=Q1, loc='comuna', attrib=PEX, shots=[('clip', '35691582', 0)], lines=[
    ('도시로 몰려온 사람들이 산비탈에 벽돌집을 손수 지어 올렸어요. 길보다 집이 먼저 생겼죠.', None)]),
  dict(chap=Q1, loc='comuna', attrib=SELF, note='Taipei Times(AFP, 2011) · Exoticca', shots=[WALK], lines=[
    ('코무나 13의 한 동네는, 집에 가려면 계단 약 350개를 올라야 했어요. 28층 높이예요.', '코무나 십삼의 한 동네는, 집에 가려면 계단 약 삼백오십 개를 올라야 했어요. 이십팔 층 높이예요.')]),
  dict(chap=Q1, loc='comuna', attrib=PEX, note='메데인시', shots=[('clip', '18446842', 1)], caption=dict(line=0, t1='1991년', t2='10만 명당 381건'), lines=[
    ('마약 조직의 싸움까지 겹쳐, 1991년 메데인에선 인구 10만 명당 381건의 살인이 일어났어요.', '마약 조직의 싸움까지 겹쳐, 천구백구십일년 메데인에선 인구 십만 명당 삼백팔십일 건의 살인이 일어났어요.')]),
  dict(chap=Q1, loc='comuna', attrib='코무나 13 · ' + BG, shots=ph('me4'), lines=[
    ('길이 닿지 않는 산동네는 버스도, 일자리도, 경찰도 멀었어요. 산이 동네를 도시에서 떼어 놓은 거예요. 이게 첫 번째 답이에요.', None)]),
  # 답 2
  dict(chap=Q2, loc='santodomingo', here=1, mm=True, attrib='코무나 1 · 사진 JoranL · CC BY-SA 4.0' + WC, shots=ph('me9'), lines=[
    ('그럼 떨어진 동네를 어떻게 이었을까요? 산토도밍고로 올라가 보면, 답이 머리 위로 지나가요.', None)]),
  dict(chap=Q2, loc='santodomingo', attrib='메트로케이블 · 사진 JoranL · CC BY-SA 4.0' + WC, note='WRI · UITP', shots=ph('me11'), caption=dict(line=0, t1='2004년', t2='지하철에 붙인 케이블카'), lines=[
    ('2004년, 지하철역에 케이블카를 붙였어요. 관광용이 아니라 매일 타고 출퇴근하는 대중교통이에요.', '이천사년, 지하철역에 케이블카를 붙였어요. 관광용이 아니라 매일 타고 출퇴근하는 대중교통이에요.')]),
  dict(chap=Q2, loc='santodomingo', attrib='메트로케이블 · 사진 JoranL · CC BY-SA 4.0' + WC, note='Axios(2023)', shots=ph('me10'), lines=[
    ('시내까지 두 시간 걸리던 길이 30분으로 줄었어요.', '시내까지 두 시간 걸리던 길이 삼십 분으로 줄었어요.')]),
  dict(chap=Q2, loc='santodomingo', attrib='산토도밍고 사비오 · 사진 Albeiror24 · 퍼블릭 도메인' + WC, note='Next City', shots=ph('me12'), lines=[
    ('정류장 옆 언덕엔 도서관과 공원도 지었어요. 저 검은 바위 같은 건물이 도서관이에요.', None)]),
  dict(chap=Q2, loc='santodomingo', attrib=SELF, note='Q Costa Rica(역학 연구 인용)', shots=[MUR], lines=[
    ('도시 전체가 나아지던 때이긴 했지만, 케이블카가 지나는 동네의 살인율은 2003년 10만 명당 188건에서 2008년 30건으로 내려갔어요.', '도시 전체가 나아지던 때이긴 했지만, 케이블카가 지나는 동네의 살인율은 이천삼년 십만 명당 백팔십팔 건에서 이천팔년 삼십 건으로 내려갔어요.'),
    ('하늘길이 산동네와 도시를 이은 거예요. 이게 두 번째 답이에요.', None)]),
  # 답 3
  dict(chap=Q3, loc='comuna', here=2, mm=True, attrib=PEX, shots=[('clip', '12409201', 5)], lines=[
    ('그런데 코무나 13은 왜 케이블카가 아니라 에스컬레이터였을까요?', '그런데 코무나 십삼은 왜 케이블카가 아니라 에스컬레이터였을까요?')]),
  dict(chap=Q3, loc='comuna', attrib='코무나 13 · ' + BG, note='Telemedellín', shots=ph('me3'), lines=[
    ('가파른 비탈에 집이 빈틈없이 붙어 있어요. 그래서 새 길을 내는 대신, 있던 콘크리트 계단을 걷어 내고 그 자리를 썼죠.', None)]),
  dict(chap=Q3, loc='comuna', attrib=SELF, note='메데인시 · Atlas Obscura · Exoticca', shots=[ESC], lines=[
    ('2011년 12월, 여섯 구간 384m의 에스컬레이터가 놓였어요. 30분 넘게 오르던 길이 6분이 됐죠.', '이천십일년 십이월, 여섯 구간 삼백팔십사 미터의 에스컬레이터가 놓였어요. 삼십 분 넘게 오르던 길이 육 분이 됐죠.')]),
  dict(chap=Q3, loc='comuna', attrib='코무나 13의 벽화 · ' + BG, shots=ph('me20'), lines=[
    ('올라가는 길 벽엔 청년들이 벽화를 그렸어요. 떠나고 싶던 산동네가, 보러 오는 동네가 됐죠. 이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='comuna', attrib='코무나 13 전경 · 사진 Juan Gómez · CC BY 2.0' + WC, shots=ph('me8'), lines=[
    ('그런데 반전이 있어요. 이번엔 사람이 너무 많이 와요.', None)]),
  dict(chap=Q4, loc='comuna', attrib=SELF, note='메데인시 · El Colombiano(2026.8)', shots=[VIS], lines=[
    ('2025년 이 에스컬레이터를 찾은 사람은 약 198만 명. 절반이 넘게 외국인이었어요.', '이천이십오년 이 에스컬레이터를 찾은 사람은 약 백구십팔만 명. 절반이 넘게 외국인이었어요.')]),
  dict(chap=Q4, loc='comuna', attrib='코무나 13의 벽화 · ' + BG, note='메데인시 · El Colombiano', shots=ph('me15'), lines=[
    ('골목이 관광지가 되자 조용한 일상을 잃었다는 주민이 생겼어요. 관광 장사에서 돈을 뜯는 조직도 아직 남아 있고요.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='comuna', attrib=PEX, note='메데인시 · Medellín Cómo Vamos(2025)', shots=[('clip', '15099202', 6)], lines=[
    ('다시 산비탈이에요. 2025년 메데인의 살인율은 10만 명당 12에서 14건까지 내려왔어요.', '다시 산비탈이에요. 이천이십오년 메데인의 살인율은 십만 명당 열두 건에서 열네 건까지 내려왔어요.'),
    ('위험하던 산동네가 에스컬레이터 마을이 된 건, 산이 갈라놓은 동네를 하늘길과 계단으로 도시에 다시 이었기 때문이에요.', None)]),
  dict(chap=Q5, loc='ihwa', attrib='서울 이화동 · 사진 travel oriented · CC BY-SA 2.0' + WC, shots=ph('me18'), lines=[
    ('서울 이화동도 계단 그림으로 유명해진 산동네예요.', None)]),
  dict(chap=Q5, loc='ihwa', attrib='서울 이화동 · ' + MBA, note='내 손안에 서울(2016.5.3)', shots=mb('m6_ihwa'), lines=[
    ('그런데 2016년, 소음에 지친 주민 몇 명이 그 꽃계단을 회색 페인트로 지웠죠. 보러 오는 동네와 살기 좋은 동네, 둘 다 될 수 있을까요?', '그런데 이천십육년, 소음에 지친 주민 몇 명이 그 꽃계단을 회색 페인트로 지웠죠. 보러 오는 동네와 살기 좋은 동네, 둘 다 될 수 있을까요?')]),
  dict(chap=Q5, loc='medellin', end=True, attrib=PEX, shots=[('clip', '31646890', 5)], lines=[
    ('다음 편은 인천 송도. 갯벌 위 신도시엔 왜 쓰레기차가 안 보일까요?', None)]),
]

S1 = [
  dict(tag='메데인', loc='comuna', shots=[('clip', '12409200', 12)], lines=[('이 동네는 매일 28층 높이를 걸어 올랐어요.', '이 동네는 매일 이십팔 층 높이를 걸어 올랐어요.', '28층')]),
  dict(tag='코무나 13', loc='comuna', shots=[WALK], lines=[('집에 가려면 계단이 약 350개였거든요.', '집에 가려면 계단이 약 삼백오십 개였거든요.', '350개')]),
  dict(tag='1991년', loc='comuna', shots=[('clip', '18446842', 1)], lines=[('1991년엔 10만 명당 381건의 살인이 일어난 도시였죠.', '천구백구십일년엔 십만 명당 삼백팔십일 건의 살인이 일어난 도시였죠.', '381건')]),
  dict(tag='코무나 13', attrib='CC BY-SA 4.0 · Bernard Gagnon', loc='comuna', shots=phs('me4'), sticker=dict(line=0, delay=0.8, t1='산이 갈라놓은', t2='동네'), lines=[('길이 닿지 않으니 일자리도 경찰도 멀었어요.', None, '길')]),
  dict(tag='메데인', loc='comuna', end=True, shots=[('clip', '18449086', 2)], lines=[('이 동네를 어떻게 이었을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='메데인', attrib='CC BY-SA 4.0 · JoranL', loc='santodomingo', shots=phs('me9'), lines=[('이 도시 사람들은 케이블카로 출근해요.', None, '케이블카')]),
  dict(tag='메트로케이블', attrib='CC BY-SA 4.0 · JoranL', loc='santodomingo', shots=phs('me11'), lines=[('2004년 지하철역에 케이블카를 붙였거든요.', '이천사년 지하철역에 케이블카를 붙였거든요.', '2004년')]),
  dict(tag='산토도밍고', attrib='CC BY-SA 4.0 · JoranL', loc='santodomingo', shots=phs('me10'), sticker=dict(line=0, delay=0.8, t1='두 시간이', t2='30분으로'), lines=[('두 시간 걸리던 시내 길이 30분이 됐죠.', '두 시간 걸리던 시내 길이 삼십 분이 됐죠.', '30분')]),
  dict(tag='산토도밍고', attrib='퍼블릭 도메인 · Albeiror24', loc='santodomingo', shots=phs('me12'), lines=[('정류장 옆 언덕엔 도서관도 지었어요.', None, '도서관')]),
  dict(tag='산토도밍고', loc='santodomingo', shots=[MURS], lines=[('그 동네 살인율은 188건에서 30건으로 내려갔어요.', '그 동네 살인율은 백팔십팔 건에서 삼십 건으로 내려갔어요.', '30건')]),
  dict(tag='메데인', loc='comuna', end=True, shots=[('clip', '12409201', 12)], lines=[('그런데 옆 동네는 에스컬레이터예요. 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='코무나 13', attrib='CC BY 2.0 · Juan Gómez', loc='comuna', shots=[('ge', CM + 'me6.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[('쇼핑몰이 아니라 산동네 골목이에요.', None, '골목')]),
  dict(tag='코무나 13', attrib='CC BY-SA 4.0 · Bernard Gagnon', loc='comuna', shots=phs('me2'), lines=[('집이 빈틈없이 붙은 가파른 비탈이죠.', None, '비탈')]),
  dict(tag='2011년', loc='comuna', shots=[ESC], lines=[('계단을 걷어 낸 자리에 384m 에스컬레이터를 놓았어요.', '계단을 걷어 낸 자리에 삼백팔십사 미터 에스컬레이터를 놓았어요.', '384m')]),
  dict(tag='코무나 13', attrib='CC BY 2.0 · Juan Gómez', loc='comuna', shots=[('ge', CM + 'me5.jpg', 1.0, 1.25, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='30분 넘던 길', t2='약 6분'), lines=[('30분 넘게 오르던 길이 6분이 됐죠.', '삼십 분 넘게 오르던 길이 육 분이 됐죠.', '6분')]),
  dict(tag='코무나 13', attrib='CC BY-SA 4.0 · Bernard Gagnon', loc='comuna', shots=phs('me20'), lines=[('벽엔 청년들이 벽화를 그렸고요.', None, '벽화')]),
  dict(tag='메데인', loc='comuna', end=True, shots=[('clip', '12409200', 20)], lines=[('그런데 주민들은 힘들대요. 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['메데인', '콜롬비아', '코무나13', '산동네', '에스컬레이터', '케이블카', '세계 도시 이야기', '도시의 비밀', '도시이야기', '브동산']

SOURCES = [
    ('메데인시 — 1990년대 초 살인율 10만 명당 381건 / Next City — 1991년 381건', 'https://nextcity.org/features/view/medellins-eternal-spring-social-urbanism-transforms-latin-america'),
    ('Taipei Times(AFP, 2011.12.28) — 코무나 13 주민 약 1만 2천 명, 28층 높이 계단 / Telemedellín — 콘크리트 계단 350개를 대체', 'https://www.taipeitimes.com/News/world/archives/2011/12/28/2003521842'),
    ('WRI·UITP — 2004년 메트로케이블 K선, 지하철과 이은 대중교통 케이블카', 'https://www.wri.org/insights/urban-transformations-medellin-metrocable-connects-people-more-ways-one'),
    ('Axios(2023) — 산동네에서 도심까지 2시간 → 30분', 'https://www.axios.com/2023/02/07/medellin-mass-transit'),
    ('Q Costa Rica(역학 연구 인용) — K선 영향권 살인율 2003년 188 → 2008년 30(10만 명당). Taipei Times — 케이블카 동네 66% 감소(같은 기간 전국도 감소)', 'https://qcostarica.com/medellin-from-cradle-of-crime-to-cultural-icon'),
    ('메데인시·Atlas Obscura — 2011년 12월 운행 시작, 6구간 384m / Exoticca — 30~35분 → 6분', 'https://assets.atlasobscura.com/places/comuna-13'),
    ('El Colombiano(2026.8.3)·메데인시 — 2025년 방문객 1,981,579명(외국인 1,029,732·내국인 951,847)', 'https://www.elcolombiano.com/medellin/renuevan-escaleras-electricas-comuna-13-por-primera-vez-desde-2011-ON39529766'),
    ('메데인시 — 사생활과 조용함을 잃었다는 주민 이야기 / El Colombiano — 코무나 13 관광 장사에 조직이 돈을 걷음', 'https://www.elcolombiano.com/medellin/bandas-cobran-vacunas-por-el-turismo-en-la-comuna-13-de-medellin-GE21250053'),
    ('메데인시(2025년 약 12건)·Medellín Cómo Vamos(2025년 13.9건) — 10만 명당 살인율, 기관마다 다름', 'https://telemedellin.tv/segun-encuesta-medellin-como-vamos-hubo-una-notable-reduccion-de-homicidios-en-la-ciudad/'),
    ('내 손안에 서울(2016.5.3) — 이화마을 꽃계단을 주민 몇 명이 회색 페인트로 지움', 'https://mediahub.seoul.go.kr/archives/978770'),
]
