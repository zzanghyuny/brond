# -*- coding: utf-8 -*-
# 좌표: Mapbox Search Box 공개 POI 확인값(역·고양시청 신청사 예정지). 연장 구간은 브동산 추정.
CITY = (126.8311, 37.6550)   # 고양시청 신청사 예정지(주교동) · 고양은평선 본선 종점
M1 = (126.8228, 37.6610)     # 사이 구간(개략)
SIK = (126.8142, 37.6672)    # 식사동 일대 · 연장 종점(개략)
ROUTE = [CITY, M1, SIK]
HWAJEONG = (126.83267, 37.63459); WONDANG = (126.84306, 37.65328); DAEGOK = (126.81053, 37.63088)
BAEKSEOK = (126.78787, 37.64301); MADU = (126.7774, 37.65208); JUYEOP = (126.76124, 37.67016); DAEHWA = (126.7475, 37.67611)
SAMSONG = (126.89546, 37.65304); HAENGSIN = (126.83381, 37.61223)
LINE3 = [DAEHWA, JUYEOP, (126.7731, 37.6594), MADU, BAEKSEOK, DAEGOK, HWAJEONG, WONDANG, SAMSONG]   # 3호선(주황)
GYEONGUI = [DAEGOK, (126.8203, 37.6180), HAENGSIN]                                               # 경의중앙선(청록)
MAIN = [CITY, (126.8325, 37.6440), HWAJEONG, HAENGSIN]                      # 고양은평선 본선(건설 예정)
ORANGE = (239, 124, 28); TEAL = (119, 196, 163); STEEL = (150, 175, 205)
SPEC = dict(center=(126.8200, 37.6500, 11.95), size=(1080, 1500), title_y=20,
    lines=[dict(pts=LINE3, kind='exist', color=ORANGE, name='3호선', name_at=0.2, fs=30, width=8),
           dict(pts=GYEONGUI, kind='exist', color=TEAL, name='경의중앙선', name_at=0.5, fs=28, width=8),
           dict(pts=MAIN, kind='exist', color=STEEL, width=8),
           dict(pts=ROUTE, kind='route', name='일산 연장(추정)', name_at=0.55, fs=34, name_off=(-130, -20))],
    areas=[dict(center=(126.8115, 37.6760), r=(130, 90))],
    points=[dict(at=CITY, name='고양시청', sub='고양은평선 본선 종점', kind='hub', dx=40, dy=-85, fs=40),
            dict(at=SIK, name='식사동 일대', sub='연장 종점(개략)', kind='new', dx=-30, dy=-120, fs=40),
            dict(at=HWAJEONG, name='화정', sub='3호선', kind='hub', dx=40, dy=-10, fs=34),
            dict(at=DAEGOK, name='대곡', sub='3호선·경의중앙선', kind='hub', dx=-40, dy=-10, fs=34),
            dict(at=HAENGSIN, name='행신', sub='경의중앙선', kind='hub', dx=40, dy=-60, fs=32),
            dict(at=WONDANG, name='원당', sub='3호선', kind='hub', dx=40, dy=-10, fs=32),
            dict(at=BAEKSEOK, name='백석', sub='3호선', kind='hub', dx=-40, dy=-10, fs=32),
            dict(at=SAMSONG, name='삼송', sub='3호선', kind='hub', dx=-30, dy=-70, fs=32)],
    title=('교통 리포트 · 5차 철도망', '고양은평선 일산 연장', ''),
    foot=['민트 점선 = 식사·풍동 개발지구 일대(개략)', '주황 = 3호선, 청록 = 경의중앙선, 회색 = 고양은평선 본선(2031 개통 목표)', '연장 노선·역 위치는 브동산 추정(오차 약 ±1km) · 실제 노선 아님'])
EP = dict(
    title='경기 - 고양은평선 일산 연장, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선',
    naver_title='고양은평선 일산 연장 노선도, 우리 동네 지나갈까요? | 5차 철도망 예상 노선 위성지도로 봤어요',
    subline='고양시청 → 식사동 약 2.04km · 정거장 1곳 · 사업비 약 2,361억(고양시 추정) · 2026.12.4 공청회안 기준, 확정 전',
    region='경기', tagno='교통 리포트 No.014', date='2026-12-19', pubdate='Sat, 19 Dec 2026 04:00:00 +0900',
    desc='고양은평선을 고양시청에서 일산동구 식사동까지 약 2.04km 잇는 일산 연장이 제5차 국가철도망 공청회안(12/4)에 신규사업으로 반영됐다. 예상 경로를 위성지도에 얹어 보고, 정거장·사업비·남은 절차를 정리했다.',
    preview='<p>고양은평선을 고양시청에서 일산동구 식사동까지 약 2.04km 연장하는 사업이 제5차 국가철도망 공청회안에 신규사업으로 반영됐다.</p><p>공식 노선도는 공개되지 않아 고양시 건의 구간을 위성지도에 얹어 봤다. 정거장은 1곳, 사업비는 고양시 추정으로 약 2,361억 원이다.</p>',
    tags=['고양은평선', '고양은평선일산연장', '식사동', '풍동', '고양시청', '일산동구', '5차국가철도망', '식사지구', '고양부동산', '광역철도'],
    cover='map-route.jpg',
    route_km={'예상 경로(그은 선)': ROUTE},
    maps={'map-route.jpg': dict(SPEC, neon=True)},
    neon_anim={'route': dict(SPEC, size=(1080, 1080), center=(126.8200, 37.6500, 11.7), title=None, foot=[], credit='', dur=8, site_clip='neon-route.mp4')},
    fly=[(126.8311, 37.6535, 14.8, 20, 55, '고양시청 일대 · 고양은평선 본선 종점'),
         (126.8228, 37.6590, 14.8, 20, 58, '식사동·고양시청 사이(개략)'),
         (126.8142, 37.6652, 15.0, 20, 55, '식사동 일대 · 연장 종점(개략)'),
         (126.8120, 37.6760, 14.8, 30, 55, '식사지구(위시티) 일대'),
         (126.8000, 37.6670, 14.8, 60, 55, '풍동 일대')],
    stills={'drone-city.jpg': 0, 'drone-mid.jpg': 18, 'drone-sik.jpg': 36, 'drone-wicity.jpg': 54},
    shorts=dict(head='교통 리포트 · 고양은평선 일산 연장', t1='고양은평선 일산 연장', t2='우리 동네 지나가나?',
        foot='공청회안 반영 · 예상 경로는 브동산 추정 · 고양시 발표·보도 기준', thumb=('고양은평선, 식사동까지?', '고양시청 → 식사동 약 2km · 추정', 3),
        sc=[dict(id='s1', src=('fly', 0, 70), big='고양은평선, 식사동까지?', small='고양시청에서 식사동으로',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='고양은평선이 일산 식사동까지 이어질 수 있대요. 우리 동네 지나가는지 볼게요.'),
            dict(id='s2', src=('neon', 'route', 0, 999), big='고양시청 → 식사동 약 2km', small='경로는 브동산 추정',
                 cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar · 실제 노선 아님', narr='고양시가 밝힌 구간은 고양시청에서 식사동까지 약 2킬로미터예요. 정거장은 한 곳이에요.'),
            dict(id='s3', src=('fly', 70, 210), big='사업비 약 2,361억', small='고양시 추정 · 확정 수치 아님',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='사업비는 고양시가 약 2천3백억 원으로 추정했고, 확정 수치는 아니에요.'),
            dict(id='s4', src=('img', 'map-route.jpg', 1.0, 1.1, 0.5, 0.5), big='식사·풍동 약 10만 명', small='2030년까지 개발 인구 전망',
                 cred='고양시 설명·노컷뉴스 보도 기준', narr='식사와 풍동 지역은 개발로 2030년까지 인구가 약 10만 명으로 늘 거라고 시는 보고 있어요.'),
            dict(id='s5', src=('fly', 210, 285), big='본선은 2031년 개통 목표', small='새절~고양시청 15km',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='연장의 기점인 고양은평선 본선은 새절에서 고양시청까지 십오 킬로미터, 2031년 개통이 목표예요.'),
            dict(id='s6', src=('img', 'map-route.jpg', 1.3, 1.4, 0.5, 0.5), big='반영 = 확정 아님', small='예비타당성조사가 관건',
                 cred='보도 기준 · 확정 아님', narr='다만 반영이 곧 확정은 아니에요. 연말 고시 뒤 예비타당성조사를 통과해야 합니다.'),
            dict(id='end', src=('img', 'map-route.jpg', 1.15, 1.0, 0.5, 0.45), big='아직 추정 · 확정 전', small='예상 경로 지도는 브동산 홈페이지 글에',
                 cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar', narr='예상 경로 지도와 위성 영상은 브동산 홈페이지에 정리해 뒀습니다.', end=True)]),
)

# 스카이캠(v1.29): 좌표는 Mapbox Search Box 공개 POI 확인값, 노선은 브동산 추정
SKY = dict(keys=[(*CITY, 0.8, '고양시청 일대 · 고양은평선 본선 종점', '고양시청'), (*M1, 0.6, '고양시청~식사동 사이(개략)', '사이'),
                 (*SIK, 0.8, '식사동 일대 · 연장 종점(개략)', '식사동'), (126.8120, 37.6760, 0.8, '식사지구(위시티) 일대', '위시티')],
    route=ROUTE, route_note='빨간 선 = 브동산 추정 경로 · 실제 노선 아님 · 위치 개략',
    landmarks=[dict(name='원당역', at=WONDANG, kind='station', sub='3호선'),
               dict(name='화정역', at=HWAJEONG, kind='station', sub='3호선')])
EP['skycam'] = SKY
