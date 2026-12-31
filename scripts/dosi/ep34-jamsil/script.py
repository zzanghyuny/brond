# -*- coding: utf-8 -*-
"""브동산 우리 도시 이야기 1편 잠실(서울) — 국내 시리즈 첫 편(2026.12.28 Paul 승인: 시각자료 위 애니메이션 적극 활용).
질문: 석촌호수엔 왜 한강물을 부을까?
  답 1(송파나루 터): 호수가 아니라 한강이 흐르던 길 — 바닥이 모래, 한강보다 최대 5.1m 높다
  답 2(옛 지도): 잠실은 섬 — 1971년 4월 16일 남쪽 물길을 막았다
  답 3: 흙이 모자라 연탄재로 메우고, 깊은 웅덩이만 끝내 남았다
  반전: 땅 위의 강은 지웠는데 땅속 물길은 이어져 있었다 → 막은 강을 다시 퍼 왔다
"""
import json, math
PH = '/home/claude/media/photos_js6/'; MB = '/home/claude/media/mapbox_js6/'; CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
PXD = '/home/claude/media/pexels_js6/'; GEOP = '/home/claude/brond/scripts/dosi/ep34-jamsil/geo.json'
MBA = '위성 © Mapbox © Maxar'; PEX = '영상 Pexels'; WC = ' (Wikimedia Commons)'; SA = ' · 서울역사박물관(공공누리 1유형)'
OLD = '옛 지도 서울역사박물관(공공누리 1유형) · ' + MBA; SELF = '브동산 자체 제작 도식'
def clip(i, t=0): return ('clip', PXD + f'px_{i}.mp4', t)
def ph(n, z=1.12): return [('ge', CM + n + '.jpg', 1.0, z, 0.0, 0.0)]
def fx(base, items, **k): return [('anim', 'fx', dict(base=base, items=items, **k))]
_N = 512 * 2 ** 13.2 * 2
def mpx(lo, la): X = lambda l: (l + 180) / 360 * _N; Y = lambda a: (1 - math.asinh(math.tan(math.radians(a))) / math.pi) / 2 * _N; return [round(1280 + X(lo) - X(127.0935), 1), round(960 + Y(la) - Y(37.5130), 1)]
def rings(g): return [[mpx(*c) for c in p[0]] for p in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates'])]
_G = json.load(open(GEOP))
# 옛 지도에서 손으로 따라 그린 물길(화면 1300px 기준) — 지도 밖(아래쪽 굽이)은 추정
SOUTH = [(900,-10),(885,60),(890,110),(870,160),(852,200),(865,260),(895,300),(915,340),(922,400),(918,450),(912,500),(915,560),(910,620),(895,680),(850,725),(800,760),(740,790),(680,820),(610,850),(540,880),(500,920),(460,970),(410,1020),(380,1052),(330,1085),(250,1098),(185,1080),(150,1040),(130,1000),(110,940),(100,850),(90,760),(80,700),(75,620),(55,570),(0,585),(20,640),(30,700),(35,740),(55,790),(60,880),(70,960),(95,1060),(130,1115),(200,1145),(300,1148),(380,1112),(430,1062),(490,1000),(540,985),(600,965),(640,925),(700,880),(770,840),(830,815),(880,790),(920,745),(945,690),(960,620),(968,540),(985,480),(988,420),(975,360),(945,310),(920,260),(925,200),(950,150),(985,100),(1010,60),(1040,-10)]
NORTH = [(900,-10),(760,-10),(750,20),(680,60),(640,100),(605,150),(590,210),(578,270),(565,320),(520,370),(470,410),(430,435),(330,460),(200,490),(130,515),(60,525),(20,500),(-10,490),(-10,590),(55,570),(70,555),(150,545),(240,520),(330,505),(430,485),(480,465),(520,430),(560,390),(605,320),(612,250),(620,190),(660,150),(700,110),(770,60),(820,30),(860,20)]
MAP = dict(sat=MB + 'flat.jpg', old=PH + 'a_map.png', k=1.06, dx=325, dy=5, s=1.3246 * 1.06, south=SOUTH, north=NORTH, lake=rings(_G['lake']), han=rings(_G['han']),
           south_cl=[(945,0),(940,100),(892,200),(903,270),(938,340),(955,410),(948,500),(936,600),(912,700),(860,765),(765,815),(655,870),(570,925),(500,965),(445,1015),(405,1056),(335,1112),(240,1122),(165,1095),(115,1030),(88,900),(70,780),(52,660),(28,590)],
           north_cl=[(870,5),(745,42),(650,128),(602,230),(588,300),(540,392),(455,452),(330,482),(180,512),(60,548),(-5,540)], dam=.17, dam_half=66,
           pump=[mpx(127.0935, 37.5218), mpx(127.0975, 37.5178), mpx(127.1008, 37.5140), mpx(127.1035, 37.5116)])
C0, CI, CL = (0, 0, 1280, 640, 1900), (1, 1.4, 1070, 700, 1500), (0, 0, 1230, 830, 1500)
VC = [(0, 0, 1010, 720, 760)]
LKL = dict(t='석촌호수', xy=(1480, 1235), xy_v=(1480, 1225), color='brass')
STOPS = [('stone', '송파나루 터'), ('dam', '물길을 막은 곳'), ('asia', '부렴마을 터')]
MM = (127.03, 37.482, 127.15, 37.553)
Q0 = '첫 질문'; Q1 = '1  물은 왜 샐까'; Q2 = '2  강은 어디로 갔을까'; Q3 = '3  왜 이 토막만 남았을까'; Q4 = '반전  막은 강을 다시 퍼 오다'; Q5 = '사라진 섬마을'; Q6 = '다시 석촌호수에서'
CUT = dict(kind='lake', photo=CM + 'js15.jpg', cy=.6, cy2=.78)
CUTASH = dict(kind='ash', photo=CM + 'a_aerial.jpg', cy=.7, cy2=.62)
YEARS = [(CM + 'a_lot79.jpg', '1979년', '롯데월드 빈터', 0, .4), (CM + 'a_lw88.jpg', '1988년', '물가에 서는 놀이공원', (1, -.4), .45), (CM + 'js13.jpg', '지금', '123층 타워', (2, -.4), .55)]

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True, question_key='한강물', ask='석촌호수엔 왜 한강물을 부을까?',
    pace=.8, tts={'LONG': ('+21%', '+0Hz'), 'S1': ('+27%', '+0Hz'), 'S2': ('+27%', '+0Hz'), 'S3': ('+27%', '+0Hz')},   # 2026.12.31 Paul: 10% 빠르게
    series='우리 도시 이야기', series_label='우리 도시 이야기 1편',
    story=['석촌호수엔 왜 한강물을 부을까?',
           '→ 답 1: 호수가 아니라 한강이 흐르던 길이라 — 바닥은 물 빠지는 모래, 높이는 한강보다 최대 5.1m 위 → 그럼 그 강은 어디로 갔나?',
           '→ 답 2: 잠실은 섬이었고, 1971년 4월 16일 남쪽 물길을 막아 육지로 만들었다 → 다 막아 놓고 왜 이 토막만 남겼나?',
           '→ 답 3: 흙이 모자라 연탄재로 강을 메웠고, 깊은 웅덩이는 끝내 메우지 않았다',
           '→ 반전: 땅 위의 강은 지웠지만 땅속 물길은 이어져 있었다 — 큰 공사 뒤 호수가 줄자 한강물을 퍼다 부었다',
           '답: 석촌호수는 서울이 지우지 못한 한강이라서'],
    no=34, city='잠실', country='서울', slug='jamsil', key='js', series_id='CITY-034-JAMSIL',
    title='석촌호수엔 왜 한강물을 부을까', subtitle='잠실 땅 밑에 숨은 한강 이야기',
    yt_title='석촌호수엔 왜 한강물을 부을까 | 잠실(서울) · 우리 도시 이야기',
    title_options=['석촌호수엔 왜 한강물을 부을까 (추천)', '잠실은 섬이었다', '1971년, 한강을 막은 날', '잠실 땅 밑에 묻힌 연탄재', '서울이 지우지 못한 한강'],
    shorts={'S1': ('밑 빠진', '석촌호수'), 'S2': ('잠실은', '섬이었다'), 'S3': ('잠실 땅속', '연탄재')},
    shorts_title={'S1': '이 호수는 물이 하루 2천 톤씩 사라져요 | 잠실(서울) · 우리 도시 이야기', 'S2': '1971년 4월 16일, 한강 한 줄기가 끊겼다 | 잠실(서울) · 우리 도시 이야기', 'S3': '잠실을 메운 건 연탄재였다 | 잠실(서울) · 우리 도시 이야기'},
    px=PXD, geo=GEOP, work='/home/claude/work/ep34n/', center=(127.1010, 37.5098),
    stops=STOPS, minimap_bounds=MM, minimap_far={}, minimap_outline=['db'], minimap_layers=['db'], minimap_rivers=[],
    names={'LONG': 'jamsil-river-youtube', 'S1': 'jamsil-river-shorts-1', 'S2': 'jamsil-river-shorts-2', 'S3': 'jamsil-river-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · 옛 지도·기록사진  서울역사박물관(공공누리 1유형)',
    credits_ge='위성  © Mapbox © Maxar · 사진  Wikimedia Commons(CC 사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/jamsil-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
        '서울역사박물관 서울역사아카이브(공공누리 제1유형) — 「잠실섬 육속화 장면」(1971.4.16, H-TRNS-54379-741), 「纛島」 지형도에 나타난 방이동 일대(srd-452388), 「한강 백사장」(1955, srd-452485), 「을축년 대홍수가 지나간 송파지역」(1925, H-TRNS-54685-373), 「잠실지구 전경」(H-TRNS-98887-484), 「잠실 호수공원」(1980.5.28, H-TRNS-97662-770), 「롯데월드 부지」(1979.10.17, H-TRNS-97983-767), 「롯데월드」(1988.9.25, H-TRNS-101737-777), 「송파나루 터」(srd-452472), 「롯데월드몰과 석촌호수 일대」(srd-452833)',
        'Simon Williams-Im, 「View of Seokchon Lake」 · CC BY 2.0 · Wikimedia Commons', 'kallerna, 「Lotte World morning view 9」「Seokchon Lake 2」 · CC BY-SA 4.0 · Wikimedia Commons',
        'Hahyejin, 「몽촌토성」 · CC BY-SA 4.0 · Wikimedia Commons', '쉰지식인, 「Yeontan Ashes」 · CC BY-SA 3.0 · Wikimedia Commons', 'Striker9498, 「20250409 석촌호수공원 1」 · CC0 · Wikimedia Commons'],
    yt_intro='서울 잠실의 석촌호수는 가만히 두면 물이 하루 평균 2천 톤씩 땅속으로 빠져요. 그래서 한강물을 끌어다 부었죠. 왜 그랬을까요? 송파나루 터에서 1971년 물길을 막던 자리, 연탄재가 묻힌 아파트 숲까지 걸으며 답을 세 겹으로 찾아봤어요.',
    shorts_desc={'S1': '석촌호수는 자연히 빠지는 물만 하루 평균 약 2천 톤이에요. 한강이 흐르던 길이라 바닥이 모래이고, 한강보다 최대 5.1m 높거든요.\n출처: 서울시 석촌호수 수위저하 원인조사(2015), 매일신문(2015.8.6)',
        'S2': '잠실은 한강의 섬이었어요. 1971년 4월 16일 남쪽 물길을 막아 육지가 됐어요.\n출처: 서울역사아카이브, 오마이뉴스(2017.7.30)', 'S3': '강을 메울 흙이 모자라 연탄재와 쓰레기로 메우고, 그 위를 흙으로 덮었어요. 백제의 몽촌토성을 헐자는 요청은 서울시가 허락하지 않았어요.\n출처: 매일경제(2024.1), 오마이뉴스(2017.7.30)'},
    thumbs=dict(LONG=dict(img=CM + 'js13.jpg', left=(.66, .55, 1.12), lines=['석촌호수엔', '왜 한강물을', '부을까'], sub='하루에 새는 물 ', accent='2천 톤', credit='사진 kallerna · CC BY-SA 4.0'),
        LONG_B=dict(img=PH + 'th_map.jpg', left=(.75, .5, 1.0), lines=['잠실은', '섬이었다'], sub='막은 날 ', accent='1971.4.16', credit='옛 지도 서울역사박물관 · 위성 Mapbox · Maxar'),
        LONG_C=dict(img=CM + 'a_dam.jpg', left=(.8, .5, 1.25), lines=['한강을', '막은 날'], sub='이날의 사진 ', accent='1971.4.16', credit='사진 서울역사박물관(공공누리 1유형)'),
        S1=dict(kind='photo', img=CM + 'js15.jpg', credit='사진 Simon Williams-Im · CC BY 2.0', cx=.85, cy=.5, big='2천 톤', small='하루에 땅속으로 빠지는 물'),
        S2=dict(kind='photo', img=PH + 'th_map.jpg', credit='옛 지도 서울역사박물관 · 위성 Mapbox', cx=.5, cy=.5, big='1971년', small='한강 한 줄기를 막은 해'),
        S3=dict(kind='photo', img=CM + 'a_aerial.jpg', credit='사진 서울역사박물관(공공누리 1유형)', cx=.4, cy=.6, big='연탄재', small='강을 메운 재료')),
)

LONG = [
  dict(chap=Q0, loc='lake', title=True, attrib=PEX, shots=[('clip', '6966992', 0)], lines=[
    ('서울 잠실의 석촌호수예요. 벚꽃과 놀이공원으로 유명하죠.', None), ('그런데 이 호수엔, 이상한 점이 하나 있어요.', None)]),
  dict(chap=Q0, loc='lake', attrib='석촌호수 · 사진 Simon Williams-Im · CC BY 2.0' + WC, note='서울시 원인조사(2015) · 송파구 자료(2016)', shots=fx(('img', CM + 'js15.jpg'), [
        dict(k='level', x=(.20, .93), y=.80, drop=70, at=(0, .8)),
        dict(k='count', pos=(.06, .30), a=0, b=2000, f='약 {:,.0f}톤', t='하루에 저절로 빠지는 물', at=(0, .9), until=1), dict(k='count', pos=(.06, .30), a=0, b=143, f='{:,.0f}만 톤', t='2015년에 부은 한강물', at=(1, 1.0))], zoom=(1.0, 1.10), cy=.75), lines=[
    ('가만히 두면, 물이 하루 평균 2천 톤씩 땅속으로 사라져요.', '가만히 두면, 물이 하루 평균 이천 톤씩 땅속으로 사라져요.'),
    ('그래서 한강물을 끌어다 부었어요. 2015년 한 해에만 143만 톤이 넘었죠.', '그래서 한강물을 끌어다 부었어요. 이천십오년 한 해에만 백사십삼만 톤이 넘었죠.')]),
  dict(chap=Q0, loc='jamsil', attrib=PEX, shots=fx(clip('38259257', 1), [dict(k='pin', xy=(.638, .16), t='롯데월드타워', at=(0, .5), len=0, dx=170, size=34), dict(k='pin', xy=(.60, .53), t='석촌호수는 이 뒤에', at=(0, 1.4), len=95, dx=-150, size=30, color='brass')]), lines=[
    ('석촌호수엔 왜, 한강물을 부을까요?', None), ('호숫가의 비석 하나에서 시작해, 강을 막은 자리와 아파트 숲 아래까지 들어가 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='stone', here=0, mm=True, attrib='송파나루 터' + SA, shots=fx(('img', FIT + 'a_stone.jpg'), [dict(k='ring', xy=(.5, .60), r=(205, 120), at=(1, .1), spot=.55)], zoom=(1.0, 1.22), cy=.62), lines=[
    ('먼저 호수 동쪽이에요. 뜻밖의 비석이 하나 서 있어요.', None), ('송파나루 터. 배를 타고 내리던 자리죠.', None)]),
  dict(chap=Q1, loc='lake', attrib='석촌호수 · 사진 kallerna · CC BY-SA 4.0' + WC, shots=ph('js5'), lines=[
    ('호수에 웬 나루터일까요? 여긴 호수가 아니라, 한강이 흐르던 길이었거든요.', None)]),
  dict(chap=Q1, loc='lake', attrib=SELF + ' · 사진 Simon Williams-Im · CC BY 2.0', note='서울시(2015) · 매일신문(2015.8.6) · 실제 축척과 다름', shots=[('anim', 'cut', dict(CUT, steps=dict(drip=0, level=1), open=(0, .2)))], lines=[
    ('땅을 갈라 보면 이래요. 호수 바닥이, 물이 잘 빠지는 모래예요.', None),
    ('게다가 호수 물은 한강보다 최대 5.1미터 높아요. 물은 자꾸 낮은 쪽으로 빠져나가죠.', '게다가 호수 물은 한강보다 최대 오 점 일 미터 높아요. 물은 자꾸 낮은 쪽으로 빠져나가죠.'),
    ('강바닥 위에 물을 담아 둔 셈이죠. 그러니, 샐 수밖에요.', None), ('그런데 여기 흐르던 강은, 어디로 갔을까요?', None)]),
  # 답 2
  dict(chap=Q2, loc='jamsil', attrib=OLD, note='물길은 옛 지도를 따라 그린 개략도', shots=[('anim', 'flowmap', dict(map=MAP, cam=[(0, 0, 1330, 780, 1750), ((1, -.4), 1.8, 1240, 700, 2280), ((2, .2), 1.8, 1430, 1040, 1180)], steps=dict(old=(0, .5), water=1, lake=(2, .9), ghost=(2, .3)), labels=[
        dict(t='잠실섬', xy=(1320, 660), at=(1, .3), size=54, until=2), dict(t='신천강', xy=(860, 610), at=(1, 1.4), size=36, until=2), dict(t='송파강', xy=(1760, 800), at=(1, 2.1), size=36, until=2), dict(t='지금의 석촌호수', size=40, xy=(1250, 1130), at=(2, 1.0), color='brass')]))], lines=[
    ('지금 지도 위에, 옛 지도를 겹쳐 볼게요.', None),
    ('잠실은 섬이었어요. 북쪽엔 신천강, 남쪽엔 송파강이 흘렀죠.', None),
    ('석촌호수는, 바로 그 남쪽 물길 위에 있어요.', None)]),
  dict(chap=Q2, loc='jamsil', attrib='1955년 한강 백사장' + SA, shots=ph('a_sand', 1.18), caption=dict(line=0, t1='1955년', t2='한강 백사장'), lines=[
    ('섬사람들은 뽕나무 묘목과 채소를 길렀어요. 강엔 배가 떠 있고, 모래밭이 넓게 펼쳐졌죠.', None)]),
  dict(chap=Q2, loc='stone', attrib='1925년 큰 홍수가 지나간 송파' + SA, note='매일경제(2024.1.28)', shots=ph('a_flood', 1.18), caption=dict(line=0, t1='1925년', t2='홍수가 지나간 송파'), lines=[
    ('하지만 여름이면 강이 넘쳤어요. 1925년 큰 홍수는 송파 장터를 쓸고 갔고,', '하지만 여름이면 강이 넘쳤어요. 천구백이십오년 큰 홍수는 송파 장터를 쓸고 갔고,'),
    ('1966년엔 섬사람 약 1,400명을 헬기와 배로 구해야 했어요.', '천구백육십육년엔 섬사람 약 천사백 명을 헬기와 배로 구해야 했어요.')]),
  dict(chap=Q2, loc='dam', here=1, mm=True, attrib='1971년 4월 16일 잠실섬 물막이 현장' + SA, note='오마이뉴스(2017.7.30)', shots=fx(('img', CM + 'a_dam.jpg'), [
        dict(k='trace', pts=[(.96, .432), (.80, .430), (.75, .425), (.705, .440), (.67, .465), (.635, .497), (.58, .500), (.52, .502), (.47, .500), (.44, .516), (.408, .552)], at=(2, .3), dur=2.0, t='강을 가로지른 흙더미', tp=(.62, .38)), dict(k='trace', pts=[(.215, .514), (.26, .508), (.31, .510), (.36, .512), (.40, .512)], at=(2, 1.6), dur=1.0)], zoom=(1.0, 1.10), cy=.40), lines=[
    ('1971년, 이 섬을 육지에 붙이는 공사가 시작돼요. 남쪽 물길을 막기로 한 거예요.', '천구백칠십일년, 이 섬을 육지에 붙이는 공사가 시작돼요. 남쪽 물길을 막기로 한 거예요.'),
    ('막기 전날엔, 상류의 청평댐까지 12시간 동안 물을 멈췄다고 해요.', '막기 전날엔, 상류의 청평댐까지 열두 시간 동안 물을 멈췄다고 해요.'),
    ('그리고 4월 16일, 흙더미가 강을 가로질렀어요. 이게 바로 그날의 사진이에요.', '그리고 사월 십육일, 흙더미가 강을 가로질렀어요. 이게 바로 그날의 사진이에요.')]),
  dict(chap=Q2, loc='dam', attrib=OLD, note='막은 위치와 물길은 개략 표시', shots=[('anim', 'flowmap', dict(map=MAP, cam=[(0, 0, 1560, 520, 1250), ((0, 1.5), 2.0, 1240, 740, 2280)], steps=dict(old=(0, -9), water=(0, -9), dam=(0, .3), drain=(0, 1.5), north=1, lake=(0, 3.4)), labels=[
        dict(t='물막이', xy=(1820, 470), at=(0, .9), until=1, color='brass'), dict(t='육지가 된 잠실', xy=(1200, 700), at=(1, .3), size=54)]))], lines=[
    ('물길이 끊기고, 강바닥이 드러났어요.', None), ('섬은 육지가 됐죠. 강이 떠난 게 아니라, 사람이 강을 막은 거예요.', None),
    ('그럼 다 막아 놓고, 왜 이 물만 남겼을까요?', None)]),
  # 답 3
  dict(chap=Q3, loc='mongchon', attrib=MBA, note='매일경제(2024.1.28)', shots=fx(('img', MB + 'm5_mongchon.jpg'), [dict(k='ring', xy=(.50, .50), r=(330, 210), at=(0, 1.6), spot=.5)], zoom=(1.0, 1.10)), lines=[
    ('막은 강을 다 메우려니, 흙이 모자랐어요.', None)]),
  dict(chap=Q3, loc='mongchon', attrib='몽촌토성 · 사진 Hahyejin · CC BY-SA 4.0' + WC, note='매일경제(2024.1.28) · 오마이뉴스(2017.7.30)', shots=ph('js9', 1.14), lines=[
    ('업체는 이 언덕을 헐어 쓰자고 했어요.', None), ('하필 백제의 성, 몽촌토성이었죠. 서울시는 허락하지 않았어요.', None)]),
  dict(chap=Q3, loc='apts', attrib='연탄재 자료 사진 쉰지식인 · CC BY-SA 3.0' + WC, shots=ph('js10', 1.15), lines=[('대신 들어간 게, 연탄재예요.', None)]),
  dict(chap=Q3, loc='apts', attrib=SELF + ' · 잠실지구 전경' + SA, note='매일경제(2024.1.28) · 실제 축척과 다름', shots=[('anim', 'cut', dict(CUTASH, steps=dict(drain=(0, .8), ash=(0, 1.2), soil=(0, 4.2), city=(1, .2)), open=(0, -.2)))], lines=[
    ('집집마다 나온 연탄재와 쓰레기로 강을 메우고, 그 위를 공사장 흙으로 덮었어요.', None),
    ('잠실 아파트 숲 아래엔, 그 시절 서울의 겨울이 묻혀 있는 거예요.', None)]),
  dict(chap=Q3, loc='apts', attrib='잠실지구 전경' + SA, shots=fx(('img', CM + 'a_aerial.jpg'), [dict(k='ring', xy=(.205, .103), r=(660, 112), ang=5, at=(1, .2), t='메우지 않고 남은 물', off=(0, 1.15), spot=.5)], zoom=(1.0, 1.55), ease=True, cx=0.0, cy=0.0), lines=[
    ('그런데 끝내 메우지 않은 곳이 있었어요.', None), ('아파트 뒤로 보이는 저 물, 지금의 석촌호수예요.', None)]),
  dict(chap=Q3, loc='lake', attrib='1980년 석촌호수 서호' + SA, note='동아일보(1973.7.23) · 오피니언뉴스 재인용', shots=ph('a_lake80', 1.15), caption=dict(line=0, t1='1980년', t2='공사 중인 석촌호수'), lines=[
    ('1973년 신문은, 깊이 10미터의 이 물을 공원으로 만든다고 전했어요.', '천구백칠십삼년 신문은, 깊이 십 미터의 이 물을 공원으로 만든다고 전했어요.'),
    ('메우는 돈이 땅 판 돈보다 더 들어서였다는 해석도 있어요.', None), ('그렇게 한강 한 토막이, 호수로 남았어요.', None)]),
  # 반전
  dict(chap=Q4, loc='tower', attrib='1979·1988년' + SA + ' · 지금 사진 kallerna · CC BY-SA 4.0', shots=[('anim', 'years', dict(shots=YEARS))], lines=[
    ('이 물가가 잠실을 바꿔 놓아요. 1979년엔 빈터,', '이 물가가 잠실을 바꿔 놓아요. 천구백칠십구년엔 빈터,'), ('1988년엔 놀이공원이 올라가고,', '천구백팔십팔년엔 놀이공원이 올라가고,'), ('지금은 123층 타워가 섰죠.', '지금은 백이십삼 층 타워가 섰죠.')]),
  dict(chap=Q4, loc='tower', attrib=SELF, note='서울시 조사(2015) · 도로 함몰과는 직접 관련 없음 · 실제 축척과 다름', shots=[('anim', 'cut', dict(CUT, steps=dict(drip=(0, -9), build=(0, 1.8)), open=(0, -9)))], lines=[
    ('그런데 2011년부터 2년 동안, 호수 물이 눈에 띄게 줄었어요.', '그런데 이천십일년부터 이 년 동안, 호수 물이 눈에 띄게 줄었어요.'),
    ('타워와 지하철 9호선 같은 주변 큰 공사가 함께 영향을 줬다는 게, 서울시 조사 결과였어요.', '타워와 지하철 구호선 같은 주변 큰 공사가 함께 영향을 줬다는 게, 서울시 조사 결과였어요.'),
    ('땅 위의 강은 지웠는데, 땅속 물길은 아직 이어져 있던 거예요.', None)]),
  dict(chap=Q4, loc='river', attrib=MBA, note='물을 끌어온 길은 개념 표시', shots=[('anim', 'flowmap', dict(map=MAP, cam=[(0, 0, 1330, 800, 1500), ((0, .8), 2.4, 1400, 890, 1400)], steps=dict(lake=(0, 1.2), pump=(0, 2.0)), labels=[dict(t='한강', xy=(1180, 640), at=(0, .4), size=40), LKL | dict(xy=(1700, 1130), size=40, at=(0, 1.4))]))], lines=[
    ('그래서 한강을 막아 만든 땅에, 한강물을 다시 길어다 부은 거예요.', None)]),
  # 사라진 섬마을 → 처음 자리: 질문과 지나온 답을 장면으로 되짚으며 한 문장으로 잇는다(2026.12.31 Paul: 답을 콕 집지 말고 마지막에 자연스럽게 결론)
  dict(chap=Q5, loc='asia', here=2, mm=True, attrib='아시아공원 일대 · ' + MBA, note='서울시 내 손안에 서울 · 환경일보(2005)', shots=[('ge', MB + 'm6_asia.jpg', 1.0, 1.2, 0, 0)], lines=[
    ('섬이 사라지고, 마을 사람들은 흩어졌어요.', None), ('그래도 해마다 이 근처 공원에 모여, 뽕나무 신에게 제사를 지내 왔어요.', None)]),
  dict(chap=Q6, loc='stone', attrib='석촌호수 · 사진 Striker9498 · CC0' + WC, shots=ph('js6'), lines=[
    ('다시, 석촌호수예요. 이 호수엔 왜, 한강물을 부을까요?', None)]),
  dict(chap=Q6, loc='jamsil', hold=0, attrib=OLD, note='물길은 옛 지도를 따라 그린 개략도', shots=[('anim', 'flowmap', dict(map=MAP, cam=[(0, 0, 1240, 720, 2280), ((0, .2), 2.6, 1400, 860, 1750)], steps=dict(old=(0, -9), water=(0, -9)), labels=[dict(t='잠실섬', xy=(1320, 660), at=(0, -9), size=54)]))], lines=[
    ('여긴 원래, 한강이 흐르던 길이었어요.', None)]),
  dict(chap=Q6, loc='dam', hold=0, attrib='1971년 4월 16일 잠실섬 물막이 현장' + SA, shots=fx(('img', CM + 'a_dam.jpg'), [
        dict(k='trace', pts=[(.96, .432), (.80, .430), (.75, .425), (.705, .440), (.67, .465), (.635, .497), (.58, .500), (.52, .502), (.47, .500), (.44, .516), (.408, .552)], at=(0, 0), dur=1.2)], zoom=(1.08, 1.16), cy=.40), lines=[
    ('사람이 그 강을 막았고,', None)]),
  dict(chap=Q6, loc='lake', attrib='1980년 석촌호수 서호' + SA, shots=ph('a_lake80', 1.15), lines=[
    ('다 메우지 못한 한 토막이, 호수로 남았죠.', None)]),
  dict(chap=Q6, loc='lake', hold=0, attrib=SELF + ' · 사진 Simon Williams-Im · CC BY 2.0', note='실제 축척과 다름', shots=[('anim', 'cut', dict(CUT, steps=dict(drip=(0, -9), level=(0, -9)), open=(0, -9)))], lines=[
    ('바닥은 여전히 강바닥이라 물이 새고, 막힌 강에선 더 흘러들 물이 없어요.', None)]),
  dict(chap=Q6, loc='river', hold=0, attrib=MBA, note='물을 끌어온 길은 개념 표시', shots=[('anim', 'flowmap', dict(map=MAP, cam=[(0, 0, 1400, 890, 1400), ((0, 0), 2.4, 1500, 960, 1150)], steps=dict(lake=(0, -9), pump=(0, .1)), labels=[dict(t='한강', xy=(1180, 640), at=(0, -9), size=40), LKL | dict(xy=(1700, 1130), size=40, at=(0, -9))]))], lines=[
    ('그래서, 한강물을 부은 거예요.', None)]),
  dict(chap=Q6, loc='lake', attrib=PEX, shots=[('clip', '6966992', 4)], lines=[
    ('석촌호수는, 서울이 지우지 못한 한강이니까요.', None)]),
  dict(chap=Q6, loc='river', end=True, attrib=PEX, shots=[('clip', '41165436', 0)], lines=[
    ('여러분 동네에도, 지워진 물길이 있나요? 댓글로 알려 주세요.', None)]),
]
S1 = [
  dict(tag='석촌호수', loc='lake', shots=[('clip', '6966992', 1)], lines=[('이 호수, 밑이 빠져 있어요.', None, '밑')]),
  dict(tag='석촌호수', attrib='CC BY 2.0 · Simon Williams-Im', loc='lake', shots=fx(('img', CM + 'js15.jpg'), [dict(k='count', only='v', pos=(.46, .36), anchor='m', a=0, b=2000, f='{:,.0f}톤', t='하루 평균', at=(0, .5), size=150)], cx_v=.80, zoom=(1.0, 1.1)), lines=[('물이 하루 2천 톤씩 땅속으로 사라지거든요.', '물이 하루 이천 톤씩 땅속으로 사라지거든요.', '2천 톤')]),
  dict(tag='송파나루 터', attrib='서울역사박물관 · 공공누리 1유형', loc='stone', shots=[('ge', FITS + 'a_stone.jpg', 1.0, 1.18, 0, 0)], lines=[('원래 배가 다니던, 한강 물길이었어요.', None, '한강')]),
  dict(tag='땅속 단면', attrib='브동산 자체 제작 도식 · 실제 축척과 다름', loc='lake', shots=[('anim', 'cut', dict(CUT, cx=.85, steps=dict(drip=0, level=(0, 1.6)), open=(0, -.3)))], lines=[('바닥은 모래고, 한강보다 최대 5.1미터 높아요.', '바닥은 모래고, 한강보다 최대 오 점 일 미터 높아요.', '5.1미터')]),
  dict(tag='석촌호수', attrib='CC BY-SA 4.0 · kallerna', loc='lake', end=True, shots=[('ge', CM + 'js13.jpg', 1.0, 1.2, 0, 0)], lines=[('그럼 그 강은 어디로 갔을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='잠실', loc='jamsil', shots=[('clip', '38259257', 6)], lines=[('이 아파트 숲이, 원래 섬이었어요.', None, '섬')]),
  dict(tag='옛 지도 + 위성', attrib='옛 지도 서울역사박물관(공공누리 1유형) · 위성 Mapbox · Maxar', shots=[('anim', 'flowmap', dict(map=MAP, cam_v=[(0, 0, 1120, 760, 860)], steps=dict(old=(0, .1), water=(0, 1.3)), labels=[dict(t='잠실섬', xy=(1080, 600), at=(0, 1.4), size=64)]))], lines=[('지금 지도에 옛 지도를 겹치면, 강 두 줄기가 감싸고 있죠.', None, '강 두 줄기')]),
  dict(tag='1971년 4월 16일', attrib='서울역사박물관 · 공공누리 1유형', loc='dam', shots=fx(('img', CM + 'a_dam.jpg'), [dict(k='trace', pts=[(.96, .432), (.80, .430), (.75, .425), (.705, .440), (.67, .465), (.635, .497), (.58, .500), (.52, .502)], at=(0, .7), dur=1.6)], cx_v=.78, zoom=(1.0, 1.08)), lines=[('1971년 4월 16일, 남쪽 물길을 흙으로 막았어요.', '천구백칠십일년 사월 십육일, 남쪽 물길을 흙으로 막았어요.', '4월 16일')]),
  dict(tag='육지가 된 섬', attrib='옛 지도 서울역사박물관(공공누리 1유형) · 물길은 개략 표시', shots=[('anim', 'flowmap', dict(map=MAP, drain_d=1.2, cam_v=[(0, 0, 1370, 889, 1000)], steps=dict(old=(0, -9), water=(0, -9), dam=(0, -.3), drain=(0, .3), lake=(0, 1.0)), labels=[LKL | dict(xy_v=(1480, 905), at=(0, 1.1), size=54)]))], lines=[('강이 사라지고, 물 한 토막만 남았어요.', None, '한 토막')]),
  dict(tag='석촌호수', loc='lake', end=True, shots=[('clip', '6966992', 4)], lines=[('그게 석촌호수예요. 왜 남겼는지는 본편에서!', None, '석촌호수')]),
]
S3 = [
  dict(tag='잠실', loc='apts', shots=[('clip', '38259259', 22)], lines=[('이 아파트 숲 밑에, 뭐가 묻혀 있을까요?', None, '뭐가')]),
  dict(tag='자료 사진', attrib='CC BY-SA 3.0 · 쉰지식인', shots=[('ge', CM + 'js10.jpg', 1.0, 1.2, 0, 0)], lines=[('바로 연탄재예요.', None, '연탄재')]),
  dict(tag='몽촌토성', attrib='CC BY-SA 4.0 · Hahyejin', loc='mongchon', shots=[('ge', CM + 'js9.jpg', 1.0, 1.2, 0, 0)], sticker=dict(line=0, delay=1.4, t1='헐자고?', t2='서울시는 불허'), lines=[('강 메울 흙이 모자라, 백제 성까지 헐자고 했거든요.', None, '백제 성')]),
  dict(tag='땅속 단면', attrib='브동산 자체 제작 도식 · 사진 서울역사박물관(공공누리 1유형)', shots=[('anim', 'cut', dict(CUTASH, cx=.35, steps=dict(drain=(0, 0), ash=(0, .2), soil=(0, 2.8), city=(0, 3.5)), open=(0, -.5)))], lines=[('대신 연탄재와 쓰레기로 강을 메우고, 흙을 덮었어요.', None, '연탄재')]),
  dict(tag='잠실지구', attrib='서울역사박물관 · 공공누리 1유형', loc='apts', end=True, shots=[('ge', CM + 'a_aerial.jpg', 1.0, 1.15, 0, 0)], lines=[('그런데 끝내 못 메운 곳이 있어요. 본편에서 이어져요.', None, '못 메운 곳')]),
]
TAGS = ['잠실', '석촌호수', '송파', '한강', '롯데월드타워', '송파나루', '잠실섬', '서울 역사', '우리 도시 이야기', '도시이야기', '브동산']
SOURCES = [
    ('서울시(2015.8.6) — 석촌호수 수위저하 원인조사: 자연 물빠짐 하루 평균 약 2,000톤, 대형 공사들의 복합 영향, 도로함몰과 직접 관련 없음', 'https://news.seoul.go.kr/safe/archives/41917'),
    ('매일신문(2015.8.6) — 호수가 한강보다 최대 5.1m 높고 바닥은 실트질 모래, 2011년 10월부터 2년간 수위 저하 집중', 'https://www.imaeil.com/page/view/2015080615505371708'),
    ('머니S(2016.6.28) — 송파구 자료: 2015년 한강물 1,437,640톤 공급. ※ 2016년 이후 공급량 자료는 찾지 못해 연도를 밝혀 씀', 'https://www.sidae.com/article/2016062813288027031'),
    ('서울역사아카이브 H-TRNS-54379-741 — 1971년 4월 16일 잠실섬 육속화 장면', 'https://museum.seoul.go.kr/archive/NR_index.do'),
    ('오마이뉴스(2017.7.30) — 1971년 2월 17일 시작, 4월 16일 완료, 전날 청평댐 방류 12시간 중단, 몽촌토성 요청 불허, 연탄재 매립', 'https://www.ohmynews.com/NWS_Web/View/at_pg.aspx?CNTN_CD=A0002345814'),
    ('매일경제(2024.1.28) — 1966년 섬사람 약 1,400명 구조, 토사 부족, 연탄재·쓰레기 매립 후 공사장 흙으로 덮음', 'https://v.daum.net/v/pFdF8QKGeo?f=p'),
    ('오피니언뉴스 — 동아일보 1973.7.23 재인용: 포락지 8만여 평·수심 10m를 공원으로, 비용 때문이라는 해석은 칼럼니스트 의견', 'https://www.opinionnews.co.kr/news/articleView.html?idxno=80710'),
    ('위키백과 「잠실섬」(손정목 인용) — 신천강·송파강, 부렴마을의 뽕나무 묘목, 채소 재배', 'https://ko.wikipedia.org/wiki/잠실섬'),
    ('서울시 「내 손안에 서울」 — 아시아공원 부리도 기념비와 상신제', 'https://mediahub.seoul.go.kr/archives/1286932'),
    ('환경일보(2005) — 부렴마을 53가구, 매년 음력 10월 1일 상신제', 'https://www.hkbs.co.kr/news/articleView.html?idxno=73561'),
    ('※ 공사 기간은 서울역사아카이브 설명(45일)과 오마이뉴스(2월 17일~4월 16일)가 달라 영상에서 며칠인지 말하지 않음. 송파강이 본류였는지도 자료마다 달라 「남쪽 물길」로만 부름', ''),
]
