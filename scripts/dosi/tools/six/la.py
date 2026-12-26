K = 'la'; EPD = 'ep31b-losangeles'; SLUG = 'losangeles-city-structure'
WC = ' · Wikimedia Commons'; SELF = '브동산 자체 제작 도식'
META = dict(slug=SLUG, no=31, sid='CITY-031-LOSANGELES', date='2027. 6. 1',
    title='LA 단독주택 | LA는 왜 끝없이 단독주택만 펼쳐질까요? 걸으며 찾은 세 겹의 답',
    tags='LA,로스앤젤레스,미국,단독주택,용도지역,샌퍼낸도밸리,세계도시이야기,도시의비밀,도시이야기,브동산',
    cover='cover-n.jpg', cover_desc='하늘에서 본 LA 단독주택지 사진',
    lead='미국 로스앤젤레스를 하늘에서 보면 단독주택이 지평선까지 이어져요. 왜 아파트가 아니라 단독주택일까요? 샌퍼낸도 밸리에서 405번 고속도로를 지나 다시 밸리의 뒷마당까지 걸으며 답을 세 겹으로 찾아봤어요.',
    video='세 겹의 답을 드론 영상과 옛 항공사진, 위성 화면으로 따라가는 약 3분 30초 영상이에요.', yt='LA는 왜 끝없이 단독주택만 펼쳐질까',
    src='LAist·UC버클리 OBI(2022, LA시 주거용 땅 74% 단독주택 전용); NARA(1928년 샌퍼낸도 밸리 항공사진); LA Almanac·waterandpower.org(1913년 수로, 1915년 편입 투표 681 대 25, 밸리 인구 약 180만); cahighways.org(1962년 405번 개통); SCA Roadside(밸리 인구 1940년 15만 → 1960년 85만); UC버클리 터너센터·LA시 도시계획국(계획 수용 인구 1,000만 → 약 400만, 연구마다 395만~450만); LA Business Journal·The Cool Down(2025년 ADU 7,439건, 41%); 찾기쉬운 생활법령(제1종전용주거지역); 국가데이터처(2025 인구주택총조사 아파트 65.8%). 사진은 Wikimedia Commons(사진마다 표기), 영상은 Pexels, 위성은 Mapbox·Maxar예요.')
BODY = [
    ('img', 'cover-n.jpg', 'LA의 단독주택지', '하늘에서 본 LA 주택지 · 사진 Alfred Twu · CC0' + WC, ('cm', 'la12.jpg')),
    ('h2', '오늘의 질문'),
    ('p', '로스앤젤레스는 약 390만 명이 사는, 미국에서 두 번째로 큰 도시예요. 그런데 조금만 높이 올라가서 보면 집 한 채에 마당 하나, 차고 하나인 블록이 끝없이 이어져요.'),
    ('img', 'sea-n.jpg', 'LA 주택가', 'LA 주택가 · 영상 Pexels', ('px', '35178012', 6)),
    ('p', '<b>LA는 왜 끝없이 단독주택만 펼쳐질까요?</b>'),
    ('table', [('단독주택만 허용한 땅', '주거용 땅의 74%'), ('샌퍼낸도 밸리 인구', '1940년 15만 → 1960년 85만 명'), ('계획한 수용 인구', '1960년 약 1,000만 → 1990년 약 400만 명'), ('뒷마당 집 비중(2025)', '주택 허가의 41%')]),
    ('h2', '첫 번째 답 — 그렇게만 짓게 한 규칙'),
    ('p', '샌퍼낸도 밸리의 밴나이스에 가 보면 가로수 뒤로 낮은 집들이 줄지어 있어요. 이유는 규칙이에요. LA시 주거용 땅의 <b>74%</b>는 단독주택만 지을 수 있게 정해 놓은 땅이거든요. 땅 주인이 원해도 아파트를 올릴 수 없었어요.'),
    ('img', 'street-n.jpg', '밴나이스 주택가', '밴나이스 주택가 · 사진 JGKlein · 퍼블릭 도메인' + WC, ('cm', 'la11.jpg')),
    ('img', 'chart-zone-n.jpg', '단독주택만 지을 수 있는 땅', SELF, ('dg', 'yards', dict(steps=dict(zone=0)), 4.0)),
    ('h2', '두 번째 답 — 물과 길'),
    ('p', '이 골짜기는 1928년만 해도 닭과 토끼를 키우던 농장이었어요. 먼저 온 건 물이에요. 1913년 먼 산골 오언스 밸리의 물이 수로를 타고 들어왔고, 주민들은 그 물을 쓰려고 1915년 투표로 LA에 들어왔어요. 681 대 25였죠.'),
    ('img', 'farm-n.jpg', '1928년 샌퍼낸도 밸리', '1928년 샌퍼낸도 밸리 · 사진 NARA · 퍼블릭 도메인' + WC, ('cm', 'la6.jpg')),
    ('p', '그다음은 길이에요. 1962년 산을 깎아 만든 405번 고속도로가 밸리와 산 너머 서쪽 동네를 이었어요. 인구는 1940년 15만 명에서 1960년 <b>85만 명</b>이 됐어요.'),
    ('img', 'freeway-n.jpg', '1963년 405번 고속도로', '1963년 405번 고속도로 · 사진 FHWA · 퍼블릭 도메인' + WC, ('cm', 'la8.jpg')),
    ('h2', '세 번째 답 — 지켜 낸 사람들'),
    ('p', '1960년의 LA는 약 1천만 명까지 살 수 있게 계획된 도시였어요. 그런데 1970년대부터 집주인들이 동네가 빽빽해지는 건 싫다며 나섰고, 지을 수 있는 집의 수를 계속 줄였어요. 1990년엔 그 그릇이 <b>약 400만 명</b>으로 작아졌죠.'),
    ('img', 'chart-cap-n.jpg', 'LA가 담을 수 있게 계획한 인구', SELF + ' · UC버클리 터너센터', ('dg', 'bars', dict(title='LA가 담을 수 있게 계획한 인구', items=[('1960년', 1000, '약 1,000만 명', 'ink', 0), ('1990년', 400, '약 400만 명', 'brass', 0)]), 3.0)),
    ('h2', '반전 — 뒷마당에 집이 생긴다'),
    ('p', '요즘 이 조용한 동네의 뒷마당이 바뀌고 있어요. 마당에 작은 집을 한 채 더 짓는 거예요. 2025년 LA에서 허가받은 집의 <b>41%</b>, 7,400여 채가 이런 뒷마당 집(ADU)이었어요.'),
    ('img', 'adu-n.jpg', '뒷마당 집', '캘리포니아의 뒷마당 집 · 사진 SnapADU · CC BY-SA 4.0' + WC, ('cm', 'la13.jpg')),
    ('h2', '우리 동네 이야기로 돌아오면'),
    ('p', 'LA에 단독주택만 펼쳐지는 건, 그렇게만 짓게 한 규칙과 물과 길, 그리고 그걸 지킨 집주인들 때문이에요.'),
    ('p', '우리나라에도 단독주택 위주로만 짓는 땅이 있어요. 제1종전용주거지역, 서울 평창동 산자락 같은 곳이죠. 하지만 우리는 집 100채 중 <b>66채가 아파트</b>예요. 마당 있는 집이 이어지는 도시와 높은 집이 모인 도시, 여러분은 어디에 살고 싶으세요?'),
    ('img', 'end-n.jpg', '서울 평창동', '서울 평창동 · 사진 Korea.net · CC BY-SA 2.0' + WC, ('cm', 'la14.jpg')),
]
_C = '/home/claude/media/photos_la6/cm/'; _P = '/home/claude/brond/posts/images/' + SLUG + '/'; _M = '/home/claude/media/mapbox_la6/'
CARD = dict(
    label='세계 도시 이야기 No.031 · 로스앤젤레스', px='/home/claude/media/pexels_la6/', ge=_M, site=_P, skip=['three', 'scenes'],
    cover=dict(photo=('img', _C + 'la12.jpg'), cx=0.5, kicker='세계 도시 이야기 No.031 · 로스앤젤레스(미국)', title='LA는 왜 끝없이\n단독주택만 펼쳐질까', sub='걸으며 찾은 세 겹의 답, 8장으로 봐요', credit='사진: Alfred Twu · CC0 · Wikimedia Commons'),
    numbers=dict(title='숫자로 보는 LA의 집', photo=('img', _M + 'm1_valley.jpg'), rows=[('74%', '단독주택만 짓는 주거용 땅', True), ('85만 명', '1960년 샌퍼낸도 밸리', False), ('41%', '2025년 허가 중 뒷마당 집', False)],
        src='출처: UC버클리 OBI · SCA Roadside · LA Business Journal', credit='위성: © Mapbox © Maxar'),
    reasons=[
        dict(no=1, title='답 1 · 그렇게만 짓게 한 규칙', hh=330, pair=[(('img', _C + 'la11.jpg'), '밴나이스', '가로수와 낮은 집', 0.5), (('img', _P + 'chart-zone-w.jpg'), '74%', '단독주택만 되는 땅', 0.5)],
             body='LA시 주거용 땅의 74%는 단독주택만 지을 수 있게 정한 땅이에요.', credit='사진: JGKlein · 퍼블릭 도메인 · Wikimedia Commons · 도식: 브동산'),
        dict(no=2, title='답 2 · 물과 길이 바꾼 농장', hh=330, pair=[(('img', _C + 'la6.jpg'), '1928년', '닭과 토끼 농장', 0.5), (('img', _C + 'la8.jpg'), '1963년', '산을 넘은 고속도로', 0.5)],
             body='수로와 고속도로가 놓이며 20년 만에 15만 명이 85만 명이 됐어요.', credit='사진: NARA · FHWA · 퍼블릭 도메인 · Wikimedia Commons'),
        dict(no=3, title='답 3 · 지켜 낸 사람들', hh=330, pair=[(('img', _C + 'la1.jpg'), '언덕에서', '지금의 밸리', 0.5), (('img', _P + 'chart-cap-w.jpg'), '400만', '1천만에서 줄인 그릇', 0.5)],
             body='집주인들이 나서 도시가 담을 수 있는 인구를 크게 줄였어요.', credit='사진: Michael Adams · CC BY-SA 3.0 · Wikimedia Commons · 도식: 브동산')],
    features=[
        dict(kicker='반전', title='뒷마당에 집이 생긴다', photo=('img', _C + 'la13.jpg'), cy=0.5, h=560, tag='뒷마당 집(ADU)', body='2025년 LA 주택 허가의 41%, 7,400여 채가 마당에 지은 작은 집이었어요.', src='출처: LA Business Journal(2026)', credit='사진: SnapADU · CC BY-SA 4.0 · Wikimedia Commons'),
        dict(kicker='우리나라', title='평창동의 전용주거지역', photo=('img', _C + 'la14.jpg'), cy=0.6, h=560, tag='서울 평창동', body='우리나라에도 단독주택 위주로만 짓는 땅이 있어요. 하지만 집 100채 중 66채는 아파트예요.', src='출처: 생활법령 · 2025 인구주택총조사', credit='사진: Korea.net · CC BY-SA 2.0 · Wikimedia Commons')],
    end=dict(photo=('img', _M + 'm2_vannuys.jpg'), ph=330, head=('저절로 된 게 아니라,', '지켜 낸 풍경'), q='마당 있는 집의 도시와 높은 집의 도시, 어디에 살고 싶으세요?',
             yt='「LA는 왜 끝없이 단독주택만 펼쳐질까」', where='유튜브·네이버 클립 브동산 채널, 약 3분 30초 본편', cta='본편 영상으로 보기', src='출처: UC버클리 · NARA · LA시 외 (본편 설명란에 전체 목록)', credit='위성: © Mapbox © Maxar'),
    caption=['미국 LA를 하늘에서 보면 단독주택이 끝없이 이어져요. 왜 그럴까요?', '샌퍼낸도 밸리를 걸으며 찾은 세 겹의 답 — 그렇게만 짓게 한 규칙, 농장을 바꾼 물과 길, 그리고 지켜 낸 집주인들. 8장으로 정리했어요.', '그런데 요즘 LA의 뒷마당이 바뀌고 있대요. 자세한 이야기는 본편 영상에서 이어져요.'],
    tags=['LA', '로스앤젤레스', '단독주택', '용도지역', '미국집', '세계도시이야기', '도시의비밀', '브동산'],
    photo_credits=['01: Alfred Twu, 「South-Los-Angeles-subdivision-houses」 · CC0 · Wikimedia Commons', '02: 위성 사진 © Mapbox © Maxar', '03: JGKlein · 퍼블릭 도메인 · Wikimedia Commons', '04: NARA(1928) · FHWA(1963) · 퍼블릭 도메인 · Wikimedia Commons',
        '05: Michael Adams · CC BY-SA 3.0 · Wikimedia Commons', '06: SnapADU · CC BY-SA 4.0 · Wikimedia Commons', '07: Korea.net · CC BY-SA 2.0 · Wikimedia Commons', '08: 위성 사진 © Mapbox © Maxar'])
SCORE = [('호기심(질문의 힘)', 21, 25, '영화로 익숙한 풍경의 이유'), ('세 겹 답의 깊이', 23, 25, '규칙 → 물과 길 → 지켜 낸 사람들'), ('반전', 13, 15, '뒷마당 집 41%'), ('걸을 동네·화면', 14, 15, '드론 영상과 1928·1963년 항공사진'), ('한국 연결', 8, 10, '전용주거지역·아파트 비중'), ('자료 확실성', 8, 10, '수용 인구 추정이 연구마다 조금 다름')]
INFO = dict(dir='31l', date='6/1(화)', thumbA="하늘에서 본 주택지 + 'LA는 왜 단독주택만 펼쳐질까'", thumbBC="B안: 1928년 항공사진 + '닭 농장이 주택가로' / C안: 1963년 405번 고속도로 + '산을 넘어온 고속도로'",
     answers=['답 1 그렇게만 짓게 한 규칙', '답 2 물과 길', '답 3 지켜 낸 사람들'], naver_cover='맨 위 하늘에서 본 주택지 사진(Alfred Twu · CC0)', ai='여성 선희', cardkey='losangeles14')
