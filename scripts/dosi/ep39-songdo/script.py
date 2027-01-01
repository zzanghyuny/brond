# -*- coding: utf-8 -*-
"""브동산 우리 도시 이야기 6편 송도(인천) — 2027.1.1. 세계편 No.033을 국내편으로 옮겨 잠실 v2 방식으로 다시 만든 판.
질문: 송도엔 왜 쓰레기차가 안 보일까? → 바다를 메운 빈 땅 → 땅속으로 빨아들이는 관 → 미래 도시의 얼굴 → 반전: 관이 늙고 있다"""
import sys; sys.path.insert(0, '/home/claude/brond/scripts/dosi/lib')
from krx import *
k = K('sd6'); clip, ph, mb, fxp, fx = k.clip, k.ph, k.mb, k.fxp, k.fx; CM, MB = k.CM, k.MB; FITS = k.PH + 'fits/'; GEOP = '/home/claude/brond/scripts/dosi/ep39-songdo/geo.json'
LAND = [(660, 262), (980, 250), (1010, 380), (1290, 445), (1440, 600), (1640, 790), (1920, 945), (2060, 990), (2200, 1010), (2215, 1130), (2080, 1340), (1900, 1560), (1800, 1700), (1720, 1690), (1660, 1640), (1520, 1680), (1390, 1560), (1180, 1390), (960, 1180), (760, 1050), (660, 900), (640, 760), (625, 680), (660, 600)]
def pl(items, cam, **o): return A('plan', base=MB + 'wide.jpg', cam=cam, items=items, **o)
SEA = dict(k='poly', pts=LAND, tex='sea', alpha=.97, dir=(1, 1)); SAND = dict(k='poly', pts=LAND, tex='sand', alpha=.93, dir=(-.4, 1))
PIPES = [[(1560, 1130), (1430, 1000), (1290, 860), (1150, 720)], [(1290, 860), (1400, 740), (1290, 620)], [(1430, 1000), (1560, 880), (1480, 790)], [(1290, 860), (1160, 980), (1040, 870)], [(1430, 1000), (1300, 1130), (1180, 1010)], [(1560, 1130), (1690, 1010), (1800, 1110)], [(1560, 1130), (1440, 1260), (1330, 1160)]]
def pipes(at, d=1.5): return [dict(k='line', pts=p, at=(at[0], at[1] + .22 * i) if at[1] >= 0 else at, dur=d) for i, p in enumerate(PIPES)]
CAMW = [(0, 0, 1400, 980, 2400), ((0, .3), 3.4, 1400, 960, 1900)]; CAMP = [(0, 0, 1420, 960, 1700), ((0, .2), 4, 1420, 950, 1250)]
VAC = lambda **s: A('vacuum', steps=s)
Q0 = '첫 질문'; Q1 = '1  여긴 어떤 땅이었을까'; Q2 = '2  쓰레기는 어디로 갈까'; Q3 = '3  왜 굳이 땅속까지'; Q4 = '반전  쓰레기차가 돌아올까'; Q5 = '다시 센트럴파크에서'
EP = dict(BASE, question_key='쓰레기차', ask='송도엔 왜 쓰레기차가 안 보일까?', series_label='우리 도시 이야기 6편',
    story=['송도엔 왜 쓰레기차가 안 보일까?', '→ 30여 년 전엔 바다와 갯벌이었다. 1994년부터 메운 빈 땅이라, 건물보다 땅속을 먼저 그릴 수 있었다 → 그 땅속에 뭘 묻었을까?',
           '→ 투입구에 넣은 봉투를 공기로 빨아들이는 관. 2020년 기준 53.6km → 왜 굳이 비싼 관까지 깔았을까?', "→ 2003년 첫 경제자유구역, '쓰레기차 없는 도시'를 미래 도시의 얼굴로 내세웠다",
           '→ 반전: 2005년부터 쓴 관이 녹슬어, 2026년 11월 먼저 지은 시설을 계속 쓸지 닫을지 따지는 용역이 다시 나왔다', '답: 쓰레기차를 없앤 게 아니라, 빈 땅에 묻은 관으로 옮긴 도시라서'],
    no=39, city='송도', country='인천', slug='songdo', key='sd', series_id='KCITY-006-SONGDO',
    title='송도엔 왜 쓰레기차가 안 보일까', subtitle='갯벌 위 신도시, 땅속의 비밀', yt_title='송도엔 왜 쓰레기차가 안 보일까 | 송도(인천) · 우리 도시 이야기',
    title_options=['송도엔 왜 쓰레기차가 안 보일까 (추천)', '송도 땅속 53km 관의 정체', '쓰레기가 땅속으로 날아가는 도시', "'쓰레기차 없는 도시'의 20년 뒤", '바다를 메운 도시의 땅속'],
    shorts={'S1': ('송도는', '바다였다'), 'S2': ('쓰레기가', '땅속을 난다'), 'S3': ('쓰레기차', '없는 도시')},
    shorts_title={'S1': '이 도시, 30년 전엔 바다였어요 | 송도(인천) · 우리 도시 이야기', 'S2': '쓰레기가 땅속을 날아가는 도시 | 송도(인천) · 우리 도시 이야기', 'S3': "'쓰레기차 없는 도시'의 20년 뒤 | 송도(인천) · 우리 도시 이야기"},
    minimap_img=(MB + 'wide.jpg', (126.6450, 37.3850), 12.6, (2560, 1920)), px=k.PXD, geo=GEOP, work='/home/claude/work/ep39n/', center=(126.6450, 37.3850), stops=[('park', '센트럴파크')], minimap_bounds=(126.54, 37.335, 126.73, 37.445),
    names={'LONG': 'songdo-pipe-youtube', 'S1': 'songdo-pipe-shorts-1', 'S2': 'songdo-pipe-shorts-2', 'S3': 'songdo-pipe-shorts-3'},
    credits_map='위성  © Mapbox © Maxar', credits_ge='사진  Wikimedia Commons(CC 사진) · 영상  Pexels', site_url='',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   '밍시기, 「송도갯벌」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'G43, 「Songdo Central Park 20080927」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Jaehyuk Lee, 「Songdo Central Park and Posco Tower Songdo」 · CC BY-SA 2.0 · Wikimedia Commons',
                   'José Carioca, 「Songdo Central Park in 2021」 · CC BY-SA 4.0 · Wikimedia Commons',
                   "Vincent van Zeijst, 「Songdo (05), the 'Sharp Central City' apartment blocks」 · CC BY-SA 4.0 · Wikimedia Commons",
                   'Ken Eckert, 「Central Park Lake, Songdo IBD」「View of Buildings from Central Park Bridge」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'socialwalker, 「Songdo2」 · CC BY 2.0 · Wikimedia Commons', 'JNicol, 「Songdo Central」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'Basotxerri, 「Recogida basura neumatica Zabalgana」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Piotrus, 「Soju bottles in a glass recycling bin, near apartment complex, in Korea」 · CC BY-SA 4.0 · Wikimedia Commons',
                   'Phillip Capper, 「Roosevelt Island aerial view」 · CC BY 2.0 · Wikimedia Commons'],
    yt_intro='인천 송도를 걷다 보면 쓰레기차가 잘 안 보여요. 왜 그럴까요? 바다를 메운 빈 땅에서 시작해, 쓰레기를 빨아들이는 땅속 관, 그리고 그 관이 늙어 가는 지금까지 따라가 봤어요.',
    shorts_desc={'S1': '송도는 1994년 9월 갯벌을 메우기 시작해 만든 도시예요. 빈 땅이라 건물보다 땅속을 먼저 그릴 수 있었어요.\n출처: 인천시 「굿모닝인천」, 인천경제자유구역청',
        'S2': '봉투를 투입구에 넣으면 공기로 빨아들여 땅속 관을 타고 집하장으로 가요. 2020년 기준 송도의 관은 53.6km예요.\n출처: 아시아경제(2020.5), 인천경제자유구역청',
        'S3': "송도는 '쓰레기차 없는 도시'를 내걸었지만, 관이 녹슬고 고장 나 2026년 11월 일부 시설을 닫을지 따지는 용역이 다시 공고됐어요. 결정은 아직이에요.\n출처: 인천시 공고 2026-3416, 인천투데이"},
    thumbs=dict(LONG=dict(img=CM + 'sd3.jpg', cx=0.5, lines=['송도엔 왜', '쓰레기차가', '안 보일까'], sub='땅속 관 ', accent='53.6km', credit='사진 Jaehyuk Lee · CC BY-SA 2.0'),
        LONG_B=dict(img=CM + 'sd2.jpg', cx=0.5, lines=['쓰레기가', '땅속을 난다'], sub='공기로 빨아들이는 ', accent='관 53.6km', credit='사진 José Carioca · CC BY-SA 4.0'),
        LONG_C=dict(img=CM + 'sd17.jpg', cx=0.5, lines=['30년 전엔', '바다였다'], sub='1994년 ', accent='갯벌 매립', credit='사진 socialwalker · CC BY 2.0'),
        S1=dict(kind='photo', img=CM + 'sd3.jpg', credit='사진 Jaehyuk Lee · CC BY-SA 2.0', cx=0.5, cy=0.5, big='1994년', small='갯벌을 메우기 시작'),
        S2=dict(kind='photo', img=CM + 'sd2.jpg', credit='사진 José Carioca · CC BY-SA 4.0', cx=0.5, cy=0.5, big='53.6km', small='송도 땅속 쓰레기 관'),
        S3=dict(kind='photo', img=CM + 'sd6.jpg', credit='사진 Vincent van Zeijst · CC BY-SA 4.0', cx=0.5, cy=0.5, big='20년 뒤', small='닫을지 따지는 중')))
NMAP = '땅 모양은 위성지도를 따라 그린 개략 표시'; NPIPE = '관 위치는 개략 표시 · 실제 경로와 다름'
LONG = [
  dict(chap=Q0, loc='songdo', title=True, attrib='송도 · ' + PEX, shots=[clip('6966982', 2)], lines=[('인천 송도예요. 바다를 메운 땅 위에 세운 신도시죠.', None)]),
  dict(chap=Q0, loc='songdo', attrib='자료 화면(해외) · ' + PEX, shots=[clip('38805964', 1)], lines=[('그런데 이 도시에선, 잘 안 보이는 게 있어요.', None), ('봉투를 싣고 다니는, 쓰레기차예요.', None)]),
  dict(chap=Q0, loc='songdo', attrib='송도 · ' + PEX, shots=[clip('6966982', 9)], lines=[('송도엔 왜, 쓰레기차가 안 보일까요?', None)]),
  dict(chap=Q1, loc='songdo', attrib=MBA, note=NMAP, shots=pl([dict(SEA, at=(1, .1), dur=2.2, line='brass'), dict(k='label', t='지금의 송도', xy=(1400, 980), at=(0, .8), until=(1, .1), size=46), dict(k='label', t='30년 전, 바다', xy=(1400, 980), at=(1, 1.6), size=46, color='brass')], CAMW), lines=[
    ('먼저 땅부터 볼게요. 지금의 송도를, 30년 전으로 돌리면,', '먼저 땅부터 볼게요. 지금의 송도를, 삼십 년 전으로 돌리면,'), ('도시가 아니라, 전부 바다와 갯벌이었어요.', None)]),
  dict(chap=Q1, loc='songdo', attrib='송도 갯벌 · 사진 밍시기 · CC BY-SA 3.0' + WC, shots=ph('sd7', 1.14), lines=[('밀물과 썰물이 드나들고, 철새가 내려앉던 자리죠.', None)]),
  dict(chap=Q1, loc='songdo', attrib=MBA, note='인천시 「굿모닝인천」 · 인천경제자유구역청 · ' + NMAP, shots=pl([dict(SEA, at=PAST, until=(0, .5), udur=2.4), dict(SAND, at=(0, .4), dur=2.4, dir=(1, 1), until=(1, .3), udur=2.2, line='brass'), dict(k='count', a=0, b=53, f='{:.0f}㎢', t='계획한 넓이', pos=(.05, .30), at=(1, .3), size=100)], CAMW), lines=[
    ('1994년 9월, 그 갯벌에 둑을 쌓고 흙을 채웠어요.', '천구백구십사년 구월, 그 갯벌에 둑을 쌓고 흙을 채웠어요.'), ('계획한 넓이가, 53제곱킬로미터나 됐죠.', '계획한 넓이가, 오십삼 제곱킬로미터나 됐죠.')]),
  dict(chap=Q1, loc='park', attrib='2008년 센트럴파크 · 사진 G43 · CC BY-SA 3.0' + WC, shots=[('ge', k.PH + 'fit/sd1.jpg', 1.0, 1.08, 0, 0)], caption=dict(line=0, t1='2008년', t2='센트럴파크'), lines=[('2008년의 센트럴파크예요. 바다였던 땅에, 공원이 생겼죠.', '이천팔년의 센트럴파크예요. 바다였던 땅에, 공원이 생겼죠.')]),
  dict(chap=Q1, loc='songdo', attrib=SELF, note='실제 축척과 다름', shots=A('reclaim', steps=dict(fill=PAST, pipe=(0, .9), city=(1, .1))), lines=[('빈 땅이니, 건물보다 땅속을 먼저 그릴 수 있었어요.', None), ('그럼 그 땅속에, 뭘 묻었을까요?', None)]),
  dict(chap=Q2, loc='apts', attrib='송도의 아파트 · 사진 Vincent van Zeijst · CC BY-SA 4.0' + WC, shots=ph('sd6', 1.14), lines=[('아파트가 이렇게 많은데, 쓰레기는 어디로 갈까요?', None)]),
  dict(chap=Q2, loc='apts', attrib='같은 방식의 투입구, 스페인 비토리아 · 사진 Basotxerri · CC BY-SA 4.0' + WC, shots=fxp('sd10', [], zoom=(1.0, 1.10), cy=.12), lines=[('비밀은 이런 통이에요. 같은 방식을 쓰는 스페인의 투입구죠.', None), ('봉투를 넣고, 문을 닫으면 끝이에요.', None)]),
  dict(chap=Q2, loc='apts', attrib=SELF, note='실제 축척과 다름', shots=VAC(drop=(0, 0), suck=(0, .5)), lines=[('그러면 땅속 관이, 공기로 봉투를 빨아들여요.', None), ('봉투는 관을 타고, 집하장까지 날아가죠.', None)]),
  dict(chap=Q2, loc='songdo', attrib=MBA, note='아시아경제(2020.5.22) · ' + NPIPE, shots=pl(pipes((0, .3)) + [dict(k='count', a=0, b=53.6, f='{:.1f}km', t='송도 땅속 관(2020년)', pos=(.05, .30), at=(0, 1.0), size=100)], CAMP, dim=.35), lines=[
    ('송도에 깔린 이런 관이, 2020년 기준 53.6킬로미터.', '송도에 깔린 이런 관이, 이천이십년 기준 오십삼 점 육 킬로미터.'), ('하루 35톤쯤이, 땅속으로 움직였어요.', '하루 삼십오 톤쯤이, 땅속으로 움직였어요.')]),
  dict(chap=Q2, loc='songdo', attrib='송도 · ' + PEX, shots=[clip('6966980', 1)], lines=[('쓰레기차가 다닐 길을, 땅속에 만든 셈이에요.', None), ('그런데 왜 굳이, 비싼 관까지 깔았을까요?', None)]),
  dict(chap=Q3, loc='songdo', attrib='바다에서 본 송도 · 사진 socialwalker · CC BY 2.0' + WC, note='경인일보', shots=fxp('sd17', [], zoom=(1.0, 1.10), cy=.97), caption=dict(line=0, t1='2003년', t2='첫 경제자유구역'), lines=[
    ('2003년, 송도는 우리나라 첫 경제자유구역이 돼요.', '이천삼년, 송도는 우리나라 첫 경제자유구역이 돼요.'), ('세계의 기업과 사람을, 불러와야 했죠.', None)]),
  dict(chap=Q3, loc='songdo', attrib=PEX, note='데일리안(2025.11.27)', shots=[clip('12965441', 1)], lines=[("그래서 내건 말이, '쓰레기차 없는 도시'예요.", '그래서 내건 말이, 쓰레기차 없는 도시예요.')]),
  dict(chap=Q3, loc='park', attrib='센트럴파크 · 사진 José Carioca · CC BY-SA 4.0' + WC, shots=ph('sd2', 1.14), lines=[('매연도, 길가에 쌓인 봉투도 없는, 미래 도시요.', None)]),
  dict(chap=Q3, loc='park', attrib='센트럴파크 · 사진 Ken Eckert · CC BY-SA 4.0' + WC, shots=ph('sd22', 1.14), lines=[('안 보이는 쓰레기차가, 송도의 자랑이었던 거예요.', None), ('그 약속, 지금도 그대로일까요?', None)]),
  dict(chap=Q4, loc='apts', attrib=SELF, note='SBS · 데일리안(2025.11.27) · 실제 축척과 다름', shots=VAC(drop=PAST, suck=PAST, rust=(0, .8)), lines=[('2005년부터 쓴 관이, 녹슬기 시작했어요.', '이천오년부터 쓴 관이, 녹슬기 시작했어요.'), ('잦은 고장과 냄새, 많은 운영비가 문제였죠.', None)]),
  dict(chap=Q4, loc='apts', attrib='먼저 지은 2·4공구 일대 · ' + MBA, note='인천시 공고 2026-3416(2026.11.23) · 인천투데이', shots=mb('m5_24', 1.18), caption=dict(line=0, t1='2026년 11월', t2='2·4공구 시설 진단'), lines=[
    ('2026년 11월, 먼저 지은 두 구역의 시설을 두고,', '이천이십육년 십일월, 먼저 지은 두 구역의 시설을 두고,'), ('계속 쓸지 닫을지, 따져 보는 용역이 다시 나왔어요.', None), ('결정은, 아직이에요.', None)]),
  dict(chap=Q4, loc='yeongjong', attrib='영종하늘도시 · ' + MBA, note='헤럴드경제(2026.9.14)', shots=mb('m6_yeongjong', 1.16), caption=dict(line=0, t1='영종 70.4km', t2='2014년 이후 멈춤'), lines=[
    ('옆 섬 영종은 더해요. 70킬로미터 관을 깔아 놓고,', '옆 섬 영종은 더해요. 칠십 킬로미터 관을 깔아 놓고,'), ('10년 넘게, 제대로 돌려 보지도 못했어요.', '십 년 넘게, 제대로 돌려 보지도 못했어요.')]),
  dict(chap=Q4, loc='roosevelt', attrib='뉴욕 루스벨트섬 · 사진 Phillip Capper · CC BY 2.0' + WC, note='NPR · 루스벨트섬 운영공사(2026)', shots=ph('sd14', 1.14), lines=[('반대로 뉴욕 루스벨트섬은, 1975년에 깐 관을 지금도 고쳐 써요.', '반대로 뉴욕 루스벨트섬은, 천구백칠십오년에 깐 관을 지금도 고쳐 써요.')]),
  dict(chap=Q4, loc='songdo', attrib='재활용품 자루 · 사진 Piotrus · CC BY-SA 4.0' + WC, shots=ph('sd23', 1.14), lines=[('게다가 송도도 재활용품은, 지금도 차가 와서 걷어 가요.', None), ('쓰레기차는, 사라진 게 아니었던 거죠.', None)]),
  dict(chap=Q5, loc='park', attrib='센트럴파크 · 사진 Ken Eckert · CC BY-SA 4.0' + WC, shots=ph('sd21', 1.12), lines=[('다시, 센트럴파크예요. 송도엔 왜, 쓰레기차가 안 보일까요?', None)]),
  dict(chap=Q5, loc='songdo', hold=0, attrib=MBA, note=NMAP, shots=pl([dict(SEA, at=PAST, until=(0, .2), udur=1.8)], [(0, 0, 1400, 960, 1900)]), lines=[('바다를 메운 빈 땅이라,', None)]),
  dict(chap=Q5, loc='songdo', hold=0, attrib=MBA, note=NPIPE, shots=pl(pipes((0, 0), 1.0), [(0, 0, 1420, 950, 1300)], dim=.35), lines=[('도시보다 먼저, 땅속에 관을 묻을 수 있었고,', None)]),
  dict(chap=Q5, loc='park', attrib='센트럴파크 · 사진 Jaehyuk Lee · CC BY-SA 2.0' + WC, shots=ph('sd3', 1.14), lines=[('그걸 미래 도시의 얼굴로, 내세웠기 때문이에요.', None)]),
  dict(chap=Q5, loc='songdo', attrib='송도 · ' + PEX, shots=[clip('6966982', 18)], lines=[('쓰레기차를 없앤 게 아니라, 땅속으로 옮긴 도시인 거죠.', None)]),
  dict(chap=Q5, loc='eleven', attrib='송도 11공구 · ' + MBA, note='파이낸셜뉴스(2026.7.8)', shots=mb('m4_11', 1.16), lines=[('송도 끝에선, 2027년 말까지 마지막 땅을 메워요.', '송도 끝에선, 이천이십칠년 말까지 마지막 땅을 메워요.'), ('저 새 땅 밑엔, 이번엔 무엇을 묻게 될까요?', None)]),
  dict(chap=Q5, loc='songdo', end=True, attrib=PEX, shots=[clip('36017323', 0)], lines=[('여러분 동네 쓰레기는, 어떻게 사라지나요? 댓글로 알려 주세요.', None)]),
]
V = lambda items, w=1150: A('plan', base=MB + 'wide.jpg', cam=[(0, 0, 1400, 960, 1900)], cam_v=[(0, 0, 1400, 970, w)], items=items)
S1 = [
  dict(tag='송도', loc='songdo', shots=[clip('6966982', 8)], lines=[('이 도시, 30년 전엔 바다였어요.', '이 도시, 삼십 년 전엔 바다였어요.', '바다')]),
  dict(tag='위성 + 개략 표시', attrib='위성 Mapbox · Maxar · 개략 표시', shots=V([dict(SEA, at=(0, .2), dur=1.8, line='brass')]), lines=[('지금 땅을 지우면, 이만큼이 다 갯벌이었죠.', None, '갯벌')]),
  dict(tag='송도 갯벌', attrib='CC BY-SA 3.0 · 밍시기', loc='songdo', shots=[('ge', CM + 'sd7.jpg', 1.0, 1.18, 0, 0)], lines=[('1994년 9월부터, 여기에 흙을 채웠어요.', '천구백구십사년 구월부터, 여기에 흙을 채웠어요.', '1994년')]),
  dict(tag='땅속 단면', attrib='브동산 자체 제작 도식 · 실제 축척과 다름', shots=A('reclaim', steps=dict(fill=PAST, pipe=(0, .4), city=(0, 2.0))), lines=[('빈 땅이라, 건물보다 땅속을 먼저 그렸거든요.', None, '땅속')]),
  dict(tag='송도', loc='songdo', end=True, shots=[clip('6966980', 2)], lines=[('땅속엔 뭘 묻었을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='송도', attrib='CC BY-SA 4.0 · Vincent van Zeijst', loc='apts', shots=[('ge', CM + 'sd6.jpg', 1.0, 1.2, 0, 0)], lines=[('이 동네에선, 쓰레기가 땅속을 날아가요.', None, '땅속')]),
  dict(tag='스페인의 같은 투입구', attrib='CC BY-SA 4.0 · Basotxerri (스페인)', shots=[('ge', CM + 'sd10.jpg', 1.0, 1.18, 0, 0)], lines=[('이런 투입구에 봉투를 넣으면,', None, '투입구')]),
  dict(tag='땅속 관', attrib='브동산 자체 제작 도식', shots=VAC(drop=0, suck=0), lines=[('집하장에서 공기로 쭉 빨아들이거든요.', None, '공기')]),
  dict(tag='위성 + 개략 표시', attrib='위성 Mapbox · Maxar · 관 위치는 개략 표시', shots=A('plan', base=MB + 'wide.jpg', dim=.35, cam=[(0, 0, 1420, 950, 1300)], cam_v=[(0, 0, 1420, 950, 900)], items=pipes((0, .1)) + [dict(k='count', only='v', a=0, b=53.6, f='{:.1f}km', t='송도 땅속 관', pos=(.5, .34), anchor='m', at=(0, .5), size=150)]), lines=[('이런 관이 2020년 기준 53.6km예요.', '이런 관이 이천이십년 기준 오십삼 점 육 킬로미터예요.', '53.6km')]),
  dict(tag='송도', loc='songdo', end=True, shots=[clip('12965441', 1)], lines=[('그런데 왜 굳이 땅속일까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='송도', attrib='CC BY-SA 4.0 · José Carioca', loc='park', shots=[('ge', CM + 'sd2.jpg', 1.0, 1.2, 0, 0)], lines=[("송도가 내건 말, '쓰레기차 없는 도시'예요.", '송도가 내건 말, 쓰레기차 없는 도시예요.', '쓰레기차')]),
  dict(tag='2003년', attrib='CC BY 2.0 · socialwalker', loc='songdo', shots=[('ge', CM + 'sd17.jpg', 1.0, 1.2, 0, 0)], lines=[('첫 경제자유구역이라, 미래 도시를 보여 줘야 했거든요.', None, '미래')]),
  dict(tag='20년 뒤', attrib='브동산 자체 제작 도식', shots=VAC(drop=PAST, rust=(0, .6)), lines=[('그런데 20년이 지나자, 관이 녹슬고 고장 났어요.', '그런데 이십 년이 지나자, 관이 녹슬고 고장 났어요.', '고장')]),
  dict(tag='2026년 11월', attrib='위성 Mapbox · Maxar', loc='apts', shots=[('ge', MB + 'm5_24.jpg', 1.0, 1.3, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='계속 쓸까', t2='닫을까'), lines=[('지금은 일부를 닫을지, 따져 보는 중이에요.', None, '닫을지')]),
  dict(tag='송도', loc='songdo', end=True, shots=[clip('6966982', 18)], lines=[('쓰레기차가 돌아올까요? 본편에서 이어져요.', None, '본편')]),
]
TAGS = ['송도', '인천', '송도국제도시', '쓰레기차', '자동집하시설', '갯벌매립', '센트럴파크', '인천 역사', '우리 도시 이야기', '도시이야기', '브동산']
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
