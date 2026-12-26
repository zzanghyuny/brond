K = 'me'; EPD = 'ep32b-medellin'; SLUG = 'medellin-city-structure'
WC = ' · Wikimedia Commons'; SELF = '브동산 자체 제작 도식'; BG = '사진 Bernard Gagnon · CC BY-SA 4.0' + WC
META = dict(slug=SLUG, no=32, sid='CITY-032-MEDELLIN', date='2027. 6. 8',
    title='메데인 코무나 13 | 위험한 산동네는 어떻게 에스컬레이터 마을이 됐을까요? 걸으며 찾은 세 겹의 답',
    tags='메데인,콜롬비아,코무나13,산동네,에스컬레이터,케이블카,세계도시이야기,도시의비밀,도시이야기,브동산',
    cover='cover-n.jpg', cover_desc='코무나 13 산비탈 동네 사진',
    lead='콜롬비아 메데인의 산비탈 동네엔 골목을 오르내리는 에스컬레이터가 있어요. 한때 세계에서 가장 위험하다던 도시의 산동네가 어떻게 이렇게 바뀌었을까요? 산하비에르역에서 산토도밍고, 코무나 13까지 걸으며 답을 세 겹으로 찾아봤어요.',
    video='세 겹의 답을 드론 영상과 사진, 도식으로 따라가는 약 3분 30초 영상이에요.', yt='위험한 산동네는 어떻게 에스컬레이터 마을이 됐을까',
    src='메데인시·Next City(1991년 10만 명당 381건); Taipei Times·AFP(28층 높이 계단, 주민 약 1만 2천 명); Telemedellín(콘크리트 계단 350개 대체); WRI·UITP(2004년 메트로케이블 K선); Axios(2시간 → 30분); Q Costa Rica(K선 동네 살인율 188 → 30); 메데인시·Atlas Obscura·Exoticca(2011년 12월, 6구간 384m, 30분 넘던 길이 약 6분); El Colombiano(2025년 방문객 1,981,579명); Medellín Cómo Vamos(2025년 13.9건, 시 발표 약 12건); 내 손안에 서울(이화마을 꽃계단). 사진은 Wikimedia Commons(사진마다 표기), 영상은 Pexels, 위성은 Mapbox·Maxar예요.')
BODY = [
    ('img', 'cover-n.jpg', '코무나 13', '코무나 13 · ' + BG, ('cm', 'me3.jpg')),
    ('h2', '오늘의 질문'),
    ('p', '콜롬비아 메데인은 산으로 둘러싸인 골짜기 도시예요. 이 도시 서쪽 산비탈, 코무나 13엔 골목을 오르내리는 <b>에스컬레이터</b>가 있어요. 쇼핑몰이 아니라 사람들이 사는 산동네 한가운데예요.'),
    ('img', 'esc-n.jpg', '코무나 13 에스컬레이터', '코무나 13 에스컬레이터 · 사진 Juan Gómez · CC BY 2.0' + WC, ('cm', 'me5.jpg')),
    ('p', '<b>위험한 산동네는 어떻게 에스컬레이터 마을이 됐을까요?</b>'),
    ('table', [('1991년 살인율', '10만 명당 381건'), ('예전 오르막', '계단 약 350개 · 28층 높이'), ('에스컬레이터(2011년)', '6구간 · 384m'), ('2025년 방문객', '약 198만 명')]),
    ('h2', '첫 번째 답 — 산이 동네를 떼어 놓았다'),
    ('p', '산하비에르역을 지나면 비탈이 시작돼요. 도시로 몰려온 사람들이 산비탈에 벽돌집을 손수 지어 올렸고, 길보다 집이 먼저 생겼어요. 집에 가려면 계단 <b>약 350개</b>, 28층 높이를 걸어 올라야 했죠.'),
    ('img', 'chart-walk-n.jpg', '걸어 오르던 비탈', SELF, ('dg', 'climb', dict(steps=dict(slope=0, walk=0), labels=dict(walk='계단 약 350개', top='윗동네', base='아랫길')), 4.0)),
    ('p', '마약 조직의 싸움까지 겹쳐, 1991년 메데인에선 인구 10만 명당 381건의 살인이 일어났어요. 길이 닿지 않는 산동네는 버스도, 일자리도, 경찰도 멀었어요.'),
    ('img', 'alley-n.jpg', '코무나 13 골목', '코무나 13 골목 · ' + BG, ('cm', 'me4.jpg')),
    ('h2', '두 번째 답 — 하늘길로 이었다'),
    ('p', '2004년, 산토도밍고로 가는 지하철역에 <b>케이블카</b>를 붙였어요. 관광용이 아니라 매일 타고 출퇴근하는 대중교통이에요. 시내까지 두 시간 걸리던 길이 30분으로 줄었어요. 정류장 옆 언덕엔 도서관과 공원도 지었고요.'),
    ('img', 'cable-n.jpg', '메트로케이블', '메트로케이블 · 사진 JoranL · CC BY-SA 4.0' + WC, ('cm', 'me9.jpg')),
    ('p', '도시 전체가 나아지던 때이긴 했지만, 케이블카가 지나는 동네의 살인율은 2003년 10만 명당 188건에서 2008년 30건으로 내려갔어요.'),
    ('img', 'chart-rate-n.jpg', '케이블카 동네의 살인율', SELF, ('dg', 'bars', dict(title='케이블카가 지나는 동네의 살인율 (10만 명당)', items=[('2003년', 188, '188건', 'ink', 0), ('2008년', 30, '30건', 'brass', 0)]), 3.0)),
    ('h2', '세 번째 답 — 계단 자리를 그대로 썼다'),
    ('p', '코무나 13은 가파른 비탈에 집이 빈틈없이 붙어 있어요. 새 길을 내는 대신 있던 콘크리트 계단을 걷어 내고, 2011년 12월 그 자리에 <b>여섯 구간 384m</b> 에스컬레이터를 놓았어요. 30분 넘게 오르던 길이 6분이 됐죠. 올라가는 길 벽엔 청년들이 벽화를 그렸어요.'),
    ('img', 'chart-esc-n.jpg', '에스컬레이터가 놓인 비탈', SELF, ('dg', 'climb', dict(steps=dict(esc=0), labels=dict(esc='에스컬레이터 6구간 · 384m', top='윗동네', base='아랫길')), 5.0)),
    ('img', 'mural-n.jpg', '코무나 13의 벽화', '코무나 13의 벽화 · ' + BG, ('cm', 'me20.jpg')),
    ('h2', '반전 — 사람이 너무 많이 온다'),
    ('p', '2025년 이 에스컬레이터를 찾은 사람은 <b>약 198만 명</b>, 절반이 넘게 외국인이었어요. 골목이 관광지가 되자 조용한 일상을 잃었다는 주민이 생겼고, 관광 장사에서 돈을 뜯는 조직도 아직 남아 있어요.'),
    ('img', 'view-n.jpg', '코무나 13 전경', '코무나 13 전경 · 사진 Juan Gómez · CC BY 2.0' + WC, ('cm', 'me8.jpg')),
    ('h2', '우리 동네 이야기로 돌아오면'),
    ('p', '산동네가 에스컬레이터 마을이 된 건, 산이 갈라놓은 동네를 하늘길과 계단으로 도시에 다시 이었기 때문이에요. 2025년 메데인의 살인율은 10만 명당 12~14건까지 내려왔어요(기관마다 달라요).'),
    ('p', '서울 이화동도 계단 그림으로 유명해진 산동네예요. 그런데 2016년, 소음에 지친 주민 몇 명이 그 꽃계단을 회색 페인트로 지웠죠. <b>보러 오는 동네와 살기 좋은 동네</b>, 둘 다 될 수 있을까요?'),
    ('img', 'end-n.jpg', '서울 이화동 계단', '서울 이화동 · 사진 travel oriented · CC BY-SA 2.0' + WC, ('cm', 'me18.jpg')),
]
_C = '/home/claude/media/photos_me6/cm/'; _P = '/home/claude/brond/posts/images/' + SLUG + '/'; _M = '/home/claude/media/mapbox_me6/'
CARD = dict(
    label='세계 도시 이야기 No.032 · 메데인', px='/home/claude/media/pexels_me6/', ge=_M, site=_P, skip=['three', 'scenes'],
    cover=dict(photo=('img', _C + 'me5.jpg'), cx=0.5, kicker='세계 도시 이야기 No.032 · 메데인(콜롬비아)', title='산동네 골목에\n왜 에스컬레이터가?', sub='걸으며 찾은 세 겹의 답, 8장으로 봐요', credit='사진: Juan Gómez · CC BY 2.0 · Wikimedia Commons'),
    numbers=dict(title='숫자로 보는 코무나 13', photo=('img', _C + 'me2.jpg'), rows=[('384m', '6구간 에스컬레이터', True), ('28층 높이', '예전엔 걸어 올랐던 계단', False), ('약 198만 명', '2025년 방문객', False)],
        src='출처: 메데인시 · AFP · El Colombiano', credit='사진: Bernard Gagnon · CC BY-SA 4.0 · Wikimedia Commons'),
    reasons=[
        dict(no=1, title='답 1 · 산이 떼어 놓은 동네', hh=330, pair=[(('img', _C + 'me4.jpg'), '좁은 비탈', '길보다 먼저 생긴 집', 0.5), (('img', _P + 'chart-walk-w.jpg'), '350계단', '매일 걸어 오른 높이', 0.5)],
             body='길이 닿지 않는 산동네는 버스도, 일자리도, 경찰도 멀었어요.', credit='사진: Bernard Gagnon · CC BY-SA 4.0 · Wikimedia Commons · 도식: 브동산'),
        dict(no=2, title='답 2 · 하늘길로 이었다', hh=330, pair=[(('img', _C + 'me9.jpg'), '2004년', '지하철에 붙인 케이블카', 0.6), (('img', _C + 'me12.jpg'), '도서관', '정류장 옆 검은 건물', 0.5)],
             body='시내까지 두 시간 걸리던 길이 30분으로 줄었어요.', credit='사진: JoranL · CC BY-SA 4.0 · Albeiror24 · 퍼블릭 도메인 · Wikimedia Commons'),
        dict(no=3, title='답 3 · 계단 자리의 에스컬레이터', hh=330, pair=[(('img', _P + 'chart-esc-w.jpg'), '30분 → 6분', '계단 자리를 그대로', 0.5), (('img', _C + 'me20.jpg'), '벽화', '청년들이 그린 벽', 0.5)],
             body='2011년 계단을 걷어 낸 자리에 여섯 구간 384m를 놓았어요.', credit='사진: Bernard Gagnon · CC BY-SA 4.0 · Wikimedia Commons · 도식: 브동산')],
    features=[
        dict(kicker='반전', title='사람이 너무 많이 온다', photo=('img', _C + 'me8.jpg'), cy=0.5, h=560, tag='2025년 약 198만 명', body='골목이 관광지가 되자 조용한 일상을 잃었다는 주민이 생겼어요.', src='출처: 메데인시 · El Colombiano(2026.8)', credit='사진: Juan Gómez · CC BY 2.0 · Wikimedia Commons'),
        dict(kicker='우리나라', title='주민이 지운 이화동 꽃계단', photo=('img', _C + 'me16.jpg'), cy=0.5, h=560, tag='서울 이화동', body='2016년, 소음에 지친 주민 몇 명이 유명한 계단 그림을 회색 페인트로 지웠어요.', src='출처: 내 손안에 서울(2016.5.3)', credit='사진: Stephen Kelly · CC BY 4.0 · Wikimedia Commons')],
    end=dict(photo=('img', _C + 'me11.jpg'), ph=330, head=('산이 갈라놓은 동네를', '다시 이은 길'), q='보러 오는 동네와 살기 좋은 동네, 둘 다 될 수 있을까요?',
             yt='「위험한 산동네는 어떻게 에스컬레이터 마을이 됐을까」', where='유튜브·네이버 클립 브동산 채널, 약 3분 30초 본편', cta='본편 영상으로 보기', src='출처: 메데인시 · WRI · AFP 외 (본편 설명란에 전체 목록)', credit='사진: JoranL · CC BY-SA 4.0 · Wikimedia Commons'),
    caption=['콜롬비아 메데인의 산동네 골목엔 에스컬레이터가 있어요. 쇼핑몰이 아니라 사람들이 사는 동네예요.', '산하비에르역에서 산토도밍고, 코무나 13까지 걸으며 찾은 세 겹의 답 — 산이 떼어 놓은 동네, 하늘로 이은 길, 계단 자리의 에스컬레이터. 8장으로 정리했어요.', '그런데 주민들은 또 다른 고민이 생겼대요. 자세한 이야기는 본편 영상에서 이어져요.'],
    tags=['메데인', '콜롬비아', '코무나13', '에스컬레이터', '산동네', '세계도시이야기', '도시의비밀', '브동산'],
    photo_credits=['01: Juan Gómez, 「Escaleras eléctricas de la comuna 13, Medellín - 01」 · CC BY 2.0 · Wikimedia Commons', '02: Bernard Gagnon · CC BY-SA 4.0 · Wikimedia Commons', '03: Bernard Gagnon · CC BY-SA 4.0 · Wikimedia Commons', '04: JoranL · CC BY-SA 4.0 · Albeiror24 · 퍼블릭 도메인 · Wikimedia Commons',
        '05: Bernard Gagnon · CC BY-SA 4.0 · Wikimedia Commons', '06: Juan Gómez · CC BY 2.0 · Wikimedia Commons', '07: Stephen Kelly, 「Ihwa Mural Village, Ihwa-dong」 · CC BY 4.0 · Wikimedia Commons', '08: JoranL, 「Metrocable cabin high over Medellín」 · CC BY-SA 4.0 · Wikimedia Commons'])
SCORE = [('호기심(질문의 힘)', 25, 25, '산동네 골목의 에스컬레이터'), ('세 겹 답의 깊이', 22, 25, '고립 → 하늘길 → 계단 자리'), ('반전', 13, 15, '관광객 198만 명과 주민'), ('걸을 동네·화면', 15, 15, '드론 영상·CC 사진 풍부'), ('한국 연결', 9, 10, '이화동 꽃계단'), ('자료 확실성', 8, 10, '살인율은 기관마다 다름(범위 표기)')]
INFO = dict(dir='32m', date='6/8(화)', thumbA="에스컬레이터 사진 + '산동네에 왜 에스컬레이터가 있을까'", thumbBC="B안: 코무나 13 비탈 + '28층 높이를 걸어 오른 동네' / C안: 케이블카 + '케이블카로 출근하는 도시'",
     answers=['답 1 산이 떼어 놓은 동네', '답 2 하늘길로 이었다', '답 3 계단 자리의 에스컬레이터'], naver_cover='맨 위 코무나 13 비탈 사진(Bernard Gagnon · CC BY-SA 4.0)', ai='여성 선희', cardkey='medellin14')
