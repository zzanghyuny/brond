# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.033 송도(대한민국 인천) — 새 형식(2026.12.18 Paul).
질문: 갯벌 위 신도시, 송도엔 왜 쓰레기차가 안 보일까?
  답 1(센트럴파크): 빈 땅 — 1994년 갯벌을 메워, 건물보다 땅속을 먼저 그렸다
  답 2(먼저 지은 아파트): 땅속 관 — 투입구 → 관 53.6km(2020년) → 집하장
  답 3: 미래 도시의 얼굴 — 2003년 첫 경제자유구역, '쓰레기차 없는 도시'
  반전: 2026년 11월, 먼저 지은 2·4공구 시설을 닫을지 따져 보는 용역 재공고 / 영종은 70km를 깔고 못 씀 / 재활용품은 지금도 차로
  처음 자리로: 뉴욕 루스벨트섬은 1975년 관을 지금도 사용
"""
PH = '/home/claude/media/photos_sd6/'
MB = '/home/claude/media/mapbox_sd6/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 도식'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
def ph(n, z=1.15): return [('ge', FIT + n + '.jpg', 1.0, z, 0.0, 0.0)]
def phs(n, z=1.25): return [('ge', FITS + n + '.jpg', 1.0, z, 0.0, 0.0)]
def mb(n, z=1.3): return [('ge', MB + n + '.jpg', 1.0, z, 0.0, 0.0)]
MM = (126.54, 37.335, 126.73, 37.445)
STOPS = [('park', '센트럴파크'), ('apts', '먼저 지은 아파트'), ('eleven', '바다 쪽 마지막 매립지')]
Q0 = '질문  왜 쓰레기차가 안 보일까'
Q1 = '질문 1  여긴 어떤 땅인가'
Q2 = '질문 2  쓰레기는 어디로 가나'
Q3 = '질문 3  왜 굳이 땅속까지'
Q4 = '반전  쓰레기차가 돌아올까'
Q5 = '다시 처음 자리'
FILL = ('anim', 'reclaim', dict(steps=dict(fill=0, pipe=1, city=1), side=dict(title=('1994년 9월 10일', 0), big=('53㎢', 0), sub=('송도국제도시 계획 면적', 0))))
SUCK = ('anim', 'vacuum', dict(steps=dict(drop=0, suck=0), side=dict(title=('송도 땅속 관', 2), big=('53.6km', 2), sub=('2020년 기준 · 집하장 7곳', 2))))
RUST = ('anim', 'vacuum', dict(steps=dict(drop=0, rust=0), labels=dict(rust='부식 · 고장'), side=dict(title=('2005년부터 쓴 시설', 0), big=('20년째', 0), sub=('고장 · 악취 · 운영비', 0))))

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True, question_key='쓰레기차',
    story=['갯벌 위 신도시, 송도엔 왜 쓰레기차가 안 보일까?',
           '→ 답 1: 빈 땅이었다 — 1994년 갯벌을 메워, 건물보다 땅속을 먼저 그릴 수 있었다 → 그럼 쓰레기는 어디로 가나?',
           '→ 답 2: 땅속 관 — 투입구에 넣으면 공기로 빨아들여 집하장으로, 2020년 기준 53.6km → 그런데 왜 굳이 비싼 관을 깔았나?',
           "→ 답 3: 미래 도시의 얼굴 — 2003년 첫 경제자유구역, '쓰레기차 없는 도시'라는 약속",
           '→ 반전: 관이 녹슬고 막혀, 2026년 11월 먼저 지은 시설을 닫을지 따지는 용역을 다시 공고 — 재활용품은 지금도 차가 걷는다',
           '답: 빈 땅에 관을 먼저 묻고 그걸 미래 도시의 얼굴로 삼았기 때문 — 뉴욕 루스벨트섬은 1975년 관을 지금도 쓴다'],
    no=33, city='송도', country='대한민국 인천', slug='songdo', key='sd', series_id='CITY-033-SONGDO',
    title='갯벌 위 신도시, 송도엔 왜 쓰레기차가 안 보일까', subtitle='송도를 걸으며 찾은 세 겹의 답',
    yt_title='갯벌 위 신도시, 송도엔 왜 쓰레기차가 안 보일까 | 송도(인천) · 세계 도시 이야기',
    title_options=['갯벌 위 신도시, 송도엔 왜 쓰레기차가 안 보일까 (추천)', '송도 땅속 53km 관의 정체', '쓰레기가 땅속으로 날아가는 도시', "'쓰레기차 없는 도시'의 20년 뒤", '바다를 메운 도시의 땅속'],
    shorts={'S1': ('갯벌 위에', '세운 도시'), 'S2': ('쓰레기가', '땅속을 난다'), 'S3': ('쓰레기차', '없는 도시')},
    shorts_title={'S1': '30년 전엔 바다였던 도시 | 송도(인천) · 세계 도시 이야기',
                  'S2': '쓰레기가 땅속을 날아가는 도시 | 송도(인천) · 세계 도시 이야기',
                  'S3': "'쓰레기차 없는 도시'의 20년 뒤 | 송도(인천) · 세계 도시 이야기"},
    px='/home/claude/media/pexels_sd6/', geo='/home/claude/brond/scripts/dosi/ep33b-songdo/geo.json',
    work='/home/claude/work/ep33n/', center=(126.6400, 37.3920),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'songdo-pipe-youtube', 'S1': 'songdo-pipe-shorts-1', 'S2': 'songdo-pipe-shorts-2', 'S3': 'songdo-pipe-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/songdo-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   '밍시기, 「송도갯벌」·「송도갯벌2」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'G43, 「Songdo Central Park 20080927」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Jaehyuk Lee, 「Songdo Central Park and Posco Tower Songdo」 · CC BY-SA 2.0 · Wikimedia Commons',
                   'José Carioca, 「Songdo Central Park in 2021」 · CC BY-SA 4.0 · Wikimedia Commons',
                   "Vincent van Zeijst, 「Songdo (05), the 'Sharp Central City' apartment blocks」 · CC BY-SA 4.0 · Wikimedia Commons",
                   'Ken Eckert, 「Central Park Lake, Songdo IBD」「View of Buildings from Central Park Bridge」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'socialwalker, 「Songdo2」 · CC BY 2.0 · Wikimedia Commons', 'JNicol, 「Songdo Central」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Basotxerri, 「Recogida basura neumatica Zabalgana」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Piotrus, 「Soju bottles in a glass recycling bin, near apartment complex, in Korea」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Phillip Capper, 「Roosevelt Island aerial view」 · CC BY 2.0 · Wikimedia Commons'],
    yt_intro='인천 송도, 바다를 메운 땅 위의 신도시를 걷다 보면 쓰레기차가 잘 안 보여요. 왜 그럴까요? 센트럴파크에서 먼저 지은 아파트 단지, 바다 쪽 마지막 매립지까지 걸으며 답을 세 겹으로 찾아봤어요 — 빈 땅이라 먼저 그린 땅속, 쓰레기를 빨아들이는 관, 그리고 미래 도시의 얼굴. 그런데 그 쓰레기차가 돌아올지도 몰라요.',
    shorts_desc={'S1': '송도는 1994년 9월 갯벌을 메우기 시작해 만든 도시예요. 빈 땅이라 건물보다 땅속을 먼저 그릴 수 있었어요.\n출처: 인천시 「굿모닝인천」, 인천경제자유구역청',
                 'S2': '봉투를 투입구에 넣으면 공기로 빨아들여 땅속 관을 타고 집하장으로 가요. 2020년 기준 송도의 관은 53.6km예요.\n출처: 아시아경제(2020.5), 인천경제자유구역청',
                 'S3': "송도는 '쓰레기차 없는 도시'를 내걸었지만, 관이 녹슬고 막혀 2026년 11월 일부 시설을 닫을지 따지는 용역이 다시 공고됐어요. 결정은 아직이에요.\n출처: 인천시 공고 2026-3416, 인천투데이"},
    thumbs=dict(LONG=dict(img=CM + 'sd3.jpg', cx=0.5, lines=['송도엔 왜', '쓰레기차가', '안 보일까'], sub='땅속 관 ', accent='53.6km', credit='사진 Jaehyuk Lee · CC BY-SA 2.0'),
                LONG_B=dict(img=CM + 'sd2.jpg', cx=0.5, lines=['쓰레기가', '땅속을 난다'], sub='공기로 빨아들이는 ', accent='관 53.6km', credit='사진 José Carioca · CC BY-SA 4.0'),
                LONG_C=dict(img=CM + 'sd17.jpg', cx=0.5, lines=['30년 전엔', '바다였다'], sub='1994년 ', accent='갯벌 매립', credit='사진 socialwalker · CC BY 2.0'),
                S1=dict(kind='photo', img=FITS + 'sd3.jpg', credit='사진 Jaehyuk Lee · CC BY-SA 2.0', cx=0.5, cy=0.5, big='1994년', small='갯벌을 메우기 시작'),
                S2=dict(kind='photo', img=FITS + 'sd2.jpg', credit='사진 José Carioca · CC BY-SA 4.0', cx=0.5, cy=0.5, big='53.6km', small='송도 땅속 쓰레기 관'),
                S3=dict(kind='photo', img=FITS + 'sd6.jpg', credit='사진 Vincent van Zeijst · CC BY-SA 4.0', cx=0.5, cy=0.5, big='20년 뒤', small='닫을지 따지는 중')),
)

ARRIVE = ('anim', 'map', dict(bounds=MM, city_land=True,
    markers=[dict(p='park', label='센트럴파크', at=0, d=0.2, color='brass', r=9, off=(-1, 0.2), anchor='rm', lcolor='brass', size=26),
             dict(p='apts', label='먼저 지은 아파트', at=0, d=0.7, color='ink', r=7, off=(1, -0.4), lcolor='ink', size=24),
             dict(p='eleven', label='마지막 매립지', at=0, d=1.1, color='ink', r=7, off=(1, 0.5), lcolor='ink', size=24)],
    side=dict(title=('송도국제도시', 0), big=('갯벌 위', 0), sub=('1994년부터 메운 땅', 0))))

LONG = [
  dict(chap=Q0, loc='songdo', title=True, attrib=PEX, shots=[('clip', '6966982', 2), ('clip', '6966980', 1)], lines=[
    ('인천 송도. 바다를 메운 땅 위에 세운 신도시예요.', None),
    ('그런데 이 도시를 걷다 보면, 다른 동네에서 흔히 보던 게 잘 안 보여요.', None)]),
  dict(chap=Q0, loc='songdo', attrib='자료 화면(해외) · ' + PEX, shots=[('clip', '38805964', 1)], lines=[
    ('바로 쓰레기봉투를 싣고 다니는, 쓰레기차예요.', None)]),
  dict(chap=Q0, loc='songdo', attrib=OSM, note='브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음', shots=[ARRIVE], lines=[
    ('갯벌 위 신도시, 송도엔 왜 쓰레기차가 안 보일까요?', None),
    ('센트럴파크에서 시작해, 먼저 지은 아파트 단지를 지나, 바다 쪽 마지막 매립지까지 가 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='park', here=0, mm=True, attrib='센트럴파크 · 사진 Ken Eckert · CC BY-SA 4.0' + WC, shots=ph('sd21'), lines=[
    ('먼저 도착한 곳은 센트럴파크예요. 배가 다니는 이 물길도, 저 빌딩도, 30여 년 전엔 전부 바다와 갯벌이었어요.', '먼저 도착한 곳은 센트럴파크예요. 배가 다니는 이 물길도, 저 빌딩도, 삼십여 년 전엔 전부 바다와 갯벌이었어요.')]),
  dict(chap=Q1, loc='eleven', attrib='송도 갯벌 · 사진 밍시기 · CC BY-SA 3.0' + WC, shots=ph('sd7'), lines=[
    ('밀물과 썰물이 드나들고, 철새가 내려앉던 자리죠.', None)]),
  dict(chap=Q1, loc='park', attrib='2008년 센트럴파크 · 사진 G43 · CC BY-SA 3.0' + WC, shots=ph('sd1'), caption=dict(line=0, t1='2008년', t2='같은 자리'), lines=[
    ('이건 2008년의 같은 자리예요. 공원은 아직 어리고, 둘레는 빈 땅이 더 많았죠.', '이건 이천팔년의 같은 자리예요. 공원은 아직 어리고, 둘레는 빈 땅이 더 많았죠.')]),
  dict(chap=Q1, loc='songdo', attrib=SELF, note='인천시 「굿모닝인천」(2024.9) · 인천경제자유구역청', shots=[FILL], lines=[
    ('1994년 9월, 그 갯벌에 둑을 쌓고 흙을 채우기 시작했어요.', '천구백구십사년 구월, 그 갯벌에 둑을 쌓고 흙을 채우기 시작했어요.'),
    ('아무것도 없는 빈 땅이니, 건물보다 땅속을 먼저 그릴 수 있었어요. 오래된 도시엔 없는 기회죠. 이게 첫 번째 답이에요.', None)]),
  # 답 2
  dict(chap=Q2, loc='apts', here=1, mm=True, attrib='송도의 아파트 · 사진 Vincent van Zeijst · CC BY-SA 4.0' + WC, shots=ph('sd6'), lines=[
    ('그럼 이 많은 아파트에서 나온 쓰레기는 어디로 갈까요? 단지 안에 서 있는 투입구가 답이에요.', None)]),
  dict(chap=Q2, loc='apts', attrib='같은 방식의 투입구, 스페인 비토리아 · 사진 Basotxerri · CC BY-SA 4.0' + WC, shots=ph('sd10'), lines=[
    ('이건 같은 방식을 쓰는 스페인 도시의 투입구예요. 봉투를 넣고 문을 닫으면 끝이죠.', None)]),
  dict(chap=Q2, loc='apts', attrib=SELF, note='아시아경제(2020.5.22)', shots=[SUCK], lines=[
    ('투입구 아래엔 땅속 관이 있어요. 집하장에서 공기를 빨아들이면, 봉투가 관을 타고 날아가요.', None),
    ('하루 평균 35톤쯤이 이렇게 땅속으로 움직였어요.', '하루 평균 삼십오 톤쯤이 이렇게 땅속으로 움직였어요.'),
    ('송도 땅속에 깔린 관은 2020년 기준 53.6km. 쓰레기차가 다닐 길을 땅속에 만든 거예요. 이게 두 번째 답이에요.', '송도 땅속에 깔린 관은 이천이십년 기준 오십삼 점 육 킬로미터. 쓰레기차가 다닐 길을 땅속에 만든 거예요. 이게 두 번째 답이에요.')]),
  # 답 3
  dict(chap=Q3, loc='songdo', attrib='송도 · 사진 Ken Eckert · CC BY-SA 4.0' + WC, shots=ph('sd22'), lines=[
    ('그런데 왜 굳이, 비싼 관을 땅속에 깔았을까요?', None)]),
  dict(chap=Q3, loc='songdo', attrib='바다에서 본 송도 · 사진 socialwalker · CC BY 2.0' + WC, note='경인일보', shots=ph('sd17'), caption=dict(line=0, t1='2003년', t2='첫 경제자유구역'), lines=[
    ('2003년 송도는 우리나라 첫 경제자유구역이 됐어요. 세계의 기업과 사람을 불러오려면, 미래 도시를 보여 줘야 했죠.', '이천삼년 송도는 우리나라 첫 경제자유구역이 됐어요. 세계의 기업과 사람을 불러오려면, 미래 도시를 보여 줘야 했죠.')]),
  dict(chap=Q3, loc='songdo', attrib=PEX, note='데일리안(2025.11.27)', shots=[('clip', '12965441', 1)], lines=[
    ("그래서 내건 말이 '쓰레기차 없는 도시'예요. 매연도, 길가에 쌓인 봉투도 없는 도시요.", '그래서 내건 말이, 쓰레기차 없는 도시예요. 매연도, 길가에 쌓인 봉투도 없는 도시요.')]),
  dict(chap=Q3, loc='park', attrib='센트럴파크 · 사진 José Carioca · CC BY-SA 4.0' + WC, shots=ph('sd2'), lines=[
    ('안 보이는 쓰레기차는, 송도가 보여 주고 싶던 미래의 얼굴이기도 했어요. 이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='apts', attrib='먼저 지은 2·4공구 일대 · ' + MBA, shots=mb('m5_24'), lines=[
    ('그런데 반전이 있어요. 그 쓰레기차가 돌아올지도 몰라요.', None)]),
  dict(chap=Q4, loc='apts', attrib=SELF, note='SBS · 데일리안(2025.11.27)', shots=[RUST], lines=[
    ('2005년부터 쓴 관이 녹슬기 시작했어요. 잦은 고장과 냄새, 많은 운영비가 문제가 됐죠.', '이천오년부터 쓴 관이 녹슬기 시작했어요. 잦은 고장과 냄새, 많은 운영비가 문제가 됐죠.')]),
  dict(chap=Q4, loc='songdo', attrib='송도 거리 · 사진 JNicol · CC BY-SA 3.0' + WC, note='인천시 공고 2026-3416(2026.11.23) · 인천투데이', shots=ph('sd19'), lines=[
    ('2026년 11월 인천경제청은, 먼저 지은 두 구역의 시설을 계속 쓸지 단계적으로 닫을지 따져 보는 용역을 다시 공고했어요. 결정은 아직이에요.', '이천이십육년 십일월 인천경제청은, 먼저 지은 두 구역의 시설을 계속 쓸지 단계적으로 닫을지 따져 보는 용역을 다시 공고했어요. 결정은 아직이에요.')]),
  dict(chap=Q4, loc='yeongjong', attrib='영종하늘도시 · ' + MBA, note='헤럴드경제(2026.9.14)', shots=mb('m6_yeongjong'), caption=dict(line=0, t1='영종 70.4km', t2='10년 넘게 멈춤'), lines=[
    ('옆 섬 영종은 더해요. 약 1,530억 원을 들여 70km 관을 깔았는데, 10년 넘게 제대로 돌려 보지도 못했어요.', '옆 섬 영종은 더해요. 약 천오백삼십억 원을 들여 칠십 킬로미터 관을 깔았는데, 십 년 넘게 제대로 돌려 보지도 못했어요.')]),
  dict(chap=Q4, loc='songdo', attrib='재활용품 자루 · 사진 Piotrus · CC BY-SA 4.0' + WC, shots=ph('sd23'), lines=[
    ('게다가 재활용품은 지금도 차가 와서 걷어 가요. 쓰레기차는 사라진 게 아니라, 덜 보였던 거예요.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='park', attrib='센트럴파크 · 사진 Jaehyuk Lee · CC BY-SA 2.0' + WC, shots=ph('sd3'), lines=[
    ('다시 센트럴파크예요.', None),
    ('송도에 쓰레기차가 잘 안 보이는 건, 빈 땅에 관을 먼저 묻고 그걸 미래 도시의 얼굴로 삼았기 때문이에요.', None)]),
  dict(chap=Q5, loc='roosevelt', attrib='뉴욕 루스벨트섬 · 사진 Phillip Capper · CC BY 2.0' + WC, note='NPR · 루스벨트섬 운영공사(2026)', shots=ph('sd14'), lines=[
    ('뉴욕 루스벨트섬은 1975년에 깐 관을, 고쳐 가며 지금도 써요. 벌써 50년이 넘었죠.', '뉴욕 루스벨트섬은 천구백칠십오년에 깐 관을, 고쳐 가며 지금도 써요. 벌써 오십 년이 넘었죠.')]),
  dict(chap=Q5, loc='eleven', here=2, mm=True, attrib='송도 11공구 · ' + MBA, note='파이낸셜뉴스(2026.7.8)', shots=mb('m4_11'), lines=[
    ('송도의 바다 쪽 끝에선 마지막 매립이 2027년 말까지 이어져요. 저 새 땅 밑엔, 이번엔 무엇을 묻어야 할까요?', '송도의 바다 쪽 끝에선 마지막 매립이 이천이십칠년 말까지 이어져요. 저 새 땅 밑엔, 이번엔 무엇을 묻어야 할까요?')]),
  dict(chap=Q5, loc='songdo', end=True, attrib=PEX, shots=[('clip', '36017323', 0)], lines=[
    ('세계를 돌아, 우리 도시까지 왔네요. 여러분 동네의 이상한 풍경도 댓글로 알려 주세요.', None)]),
]

S1 = [
  dict(tag='송도', loc='songdo', shots=[('clip', '6966982', 8)], lines=[('이 도시, 30년 전엔 바다였어요.', '이 도시, 삼십 년 전엔 바다였어요.', '바다')]),
  dict(tag='송도 갯벌', attrib='CC BY-SA 3.0 · 밍시기', loc='eleven', shots=phs('sd7'), lines=[('철새가 내려앉던 갯벌이었죠.', None, '갯벌')]),
  dict(tag='1994년', loc='songdo', shots=[('anim', 'reclaim', dict(steps=dict(fill=0)))], lines=[('1994년 9월, 둑을 쌓고 흙을 채우기 시작했어요.', '천구백구십사년 구월, 둑을 쌓고 흙을 채우기 시작했어요.', '1994년')]),
  dict(tag='송도', attrib='CC BY-SA 2.0 · Jaehyuk Lee', loc='park', shots=phs('sd3'), sticker=dict(line=0, delay=0.8, t1='건물보다', t2='땅속이 먼저'), lines=[('빈 땅이라 건물보다 땅속을 먼저 그렸죠.', None, '땅속')]),
  dict(tag='송도', loc='songdo', end=True, shots=[('clip', '6966980', 2)], lines=[('땅속엔 뭘 묻었을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='송도', attrib='CC BY-SA 4.0 · Vincent van Zeijst', loc='apts', shots=phs('sd6'), lines=[('송도에선 쓰레기가 땅속을 날아가요.', None, '땅속')]),
  dict(tag='스페인의 같은 투입구', attrib='CC BY-SA 4.0 · Basotxerri (스페인)', shots=phs('sd10'), lines=[('이런 투입구에 봉투를 넣으면,', None, '투입구')]),
  dict(tag='땅속 관', loc='apts', shots=[('anim', 'vacuum', dict(steps=dict(drop=0, suck=0)))], lines=[('집하장에서 공기로 쭉 빨아들이거든요.', None, '공기')]),
  dict(tag='송도', loc='songdo', shots=[('ge', MB + 'm1_center.jpg', 1.0, 1.3, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='송도 땅속 관', t2='53.6km'), lines=[('이런 관이 2020년 기준 53.6km예요.', '이런 관이 이천이십년 기준 오십삼 점 육 킬로미터예요.', '53.6km')]),
  dict(tag='송도', loc='songdo', end=True, shots=[('clip', '12965441', 1)], lines=[('그런데 왜 굳이 땅속일까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='송도', attrib='CC BY-SA 4.0 · José Carioca', loc='park', shots=phs('sd2'), lines=[("송도가 내건 말, '쓰레기차 없는 도시'예요.", '송도가 내건 말, 쓰레기차 없는 도시예요.', '쓰레기차')]),
  dict(tag='2003년', attrib='CC BY 2.0 · socialwalker', loc='songdo', shots=phs('sd17'), lines=[('첫 경제자유구역이라 미래 도시를 보여 줘야 했거든요.', None, '미래')]),
  dict(tag='20년 뒤', loc='apts', shots=[('anim', 'vacuum', dict(steps=dict(drop=0, rust=0)))], lines=[('그런데 20년이 지나자 관이 녹슬고 고장 났어요.', '그런데 이십 년이 지나자 관이 녹슬고 고장 났어요.', '고장')]),
  dict(tag='2026년 11월', loc='apts', shots=[('ge', MB + 'm5_24.jpg', 1.0, 1.3, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='계속 쓸까', t2='닫을까'), lines=[('지금은 일부를 닫을지 따져 보는 중이에요.', None, '닫을지')]),
  dict(tag='송도', loc='songdo', end=True, shots=[('clip', '6966982', 18)], lines=[('쓰레기차가 돌아올까요? 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['송도', '인천', '송도국제도시', '쓰레기차', '자동집하시설', '갯벌매립', '세계 도시 이야기', '도시의 비밀', '도시이야기', '브동산']

SOURCES = [
    ('인천시 「굿모닝인천」(2024.9) — 1994년 9월 10일 송도 매립 기공식', 'https://www.incheon.go.kr/goodmorning/GOOD010501/view?nttNo=2042126'),
    ('인천경제자유구역청 — 송도국제도시 면적 53.36㎢, 사업기간 2003~2030', 'https://www.fez.go.kr/portal/en/projects.do'),
    ('아시아경제(2020.5.22) — 1~5·7공구 관로 53.6km, 집하시설 7곳, 하루 평균 35톤', 'https://view.asiae.co.kr/en/article/2020052214485308800'),
    ('연수구 보도자료(2022.5) — 6·8공구 집하장 2곳, 관로 12.7km 추가 운영', 'https://www.yeonsu.go.kr/main/community/notify/report.asp?page=v&seq=23705'),
    ('경인일보 — 2003년 청라·영종과 함께 국내 첫 경제자유구역 지정', 'https://www.kyeongin.com/article/1691978'),
    ("데일리안·SBS(2025.11.27) — 2005년부터 운영, 관로 부식·잦은 고장·과도한 운영비·악취, '쓰레기차 없는 도시' 홍보", 'https://news.sbs.co.kr/news/endPage.do?news_id=N1008346988'),
    ('인천시 공고 2026-3416호(2026.11.23) — 송도 생활폐기물 자동집하시설 단계적 폐쇄 기술진단 용역 재공고', 'https://www.incheon.go.kr/IC010307/view?gosigbn=A&sno=68537'),
    ('인천투데이(2026.11.24) — 2·4공구 시설을 계속 쓸지, 단계적으로 닫을지 진단(과업 6개월). ※ 2026년 5월엔 폐쇄 결정 보도도 있었으나 가장 최근 보도·공고를 따름', 'https://www.incheontoday.com/news/articleView.html?idxno=326821'),
    ('헤럴드경제(2026.9.14) — 영종 관로 70.4km·집하장 4곳, 1,530억 원, 2014년 이후 미가동', 'https://www.heraldk.com/article/2026091402441471205'),
    ('NPR(2017)·루스벨트섬 운영공사(2026.3.19 공지) — 1975년 설치한 AVAC, 현재도 운영', 'https://www.npr.org/2017/07/26/539304811/how-new-york-s-roosevelt-island-sucks-away-summer-trash-stink'),
    ('파이낸셜뉴스(2026.7.8) — 송도 11-3공구 매립 2027년 말 완료 예정', 'https://www.fnnews.com/news/202607081023390649'),
]
