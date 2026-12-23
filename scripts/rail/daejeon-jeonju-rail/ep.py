# -*- coding: utf-8 -*-
# 좌표: Mapbox Search Box 공개 POI(대전역·서대전역·전주역). 대전~전주선 선형·정거장은 공식 미공개 → 두 도시 사이 개념선.
DAEJEON = (127.4335, 36.3299); SEODAEJEON = (127.4039, 36.3225); JEONJU = (127.1618, 35.8498)
MID1 = (127.3500, 36.1500); MID2 = (127.2400, 35.9800)
ROUTE = [DAEJEON, MID1, MID2, JEONJU]
SPEC = dict(center=(127.2900, 36.0700, 8.95), size=(1080, 1500), title_y=20,
    lines=[dict(pts=ROUTE, kind='route', name='대전~전주선(추정)', name_at=0.5, fs=32, name_off=(150, 0))],
    areas=[],
    points=[dict(at=DAEJEON, name='대전', sub='대전역 일대', kind='hub', dx=-150, dy=40, fs=40),
            dict(at=JEONJU, name='전주', sub='전주역 일대', kind='hub', dx=140, dy=-95, fs=40)],
    title=('교통 리포트 · 5차 철도망', '대전~전주 철도', ''),
    foot=['빨간 선 = 대전~전주선 개념 연결(브동산 추정)', '경유지·정거장·선형은 공개 전', '개념 추정(오차 ±5km) · 실제 노선 아님'])
EP = dict(
    title='충청·전북 - 대전~전주 철도, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선',
    naver_title='대전~전주 철도 노선도, 우리 동네 지나갈까요? | 5차 철도망 예상 노선 위성지도로 봤어요',
    subline='대전~전주 단선 65km · 사업비 약 3.56조(전북도 발표) · 소요 77분→31분 · 정거장·경유지 미공개 · 2026.12.4 공청회안 기준, 확정 전',
    region='충청', tagno='교통 리포트 No.021', date='2026-12-23', pubdate='Wed, 23 Dec 2026 04:00:00 +0900',
    desc='대전과 전주를 직접 잇는 대전~전주선이 제5차 국가철도망 구축계획 공청회안에 신규 사업으로 담겼다. 전북도가 밝힌 연장과 사업비, 소요시간 단축 효과와 아직 비어 있는 경유지·정거장을 정리하고 두 도시 사이 개념선을 위성지도에 얹어 봤다.',
    preview='<p>대전과 전주를 직접 잇는 대전~전주선이 제5차 국가철도망 구축계획 공청회안에 신규 반영됐다.</p><p>전북도 발표 기준 단선 65km, 사업비 약 3조 5,600억원이고 전주~대전 소요시간은 77분에서 31분으로 줄어든다. 경유지와 정거장은 공개되지 않았다.</p>',
    tags=['대전전주철도', '대전전주선', '전주', '대전', '5차국가철도망', '전북철도', '충청권철도', '전주부동산', '대전부동산', '철도신규사업'],
    cover='map-route.jpg',
    maps={'map-route.jpg': dict(SPEC, neon=True)},
    neon_anim={'route': dict(SPEC, size=(1080, 1080), center=(127.2900, 36.0900, 9.3), title=None, foot=[], credit='', dur=8, site_clip='neon-route.mp4')},
    fly=[(*DAEJEON, 14.0, 200, 55, '대전역 일대 · 대전 도심'),
         (*MID1, 13.6, 200, 55, '대전~전주 사이(개략)'),
         (*MID2, 13.6, 200, 55, '전북 완주 방면(개략)'),
         (*JEONJU, 14.0, 200, 55, '전주역 일대 · 전주 도심')],
    stills={'drone-daejeon.jpg': 0, 'drone-mid1.jpg': 18, 'drone-mid2.jpg': 36, 'drone-jeonju.jpg': 54},
    shorts=dict(head='교통 리포트 · 대전~전주 철도', t1='대전~전주 철도', t2='우리 동네 지나가나?',
        foot='공청회안 반영 · 경유 지도는 브동산 개념 추정 · 전북도 발표·보도 기준', thumb=('대전~전주, 31분 된다?', '단선 65km · 개념 추정', 3),
        sc=[dict(id='s1', src=('fly', 0, 70), big='대전~전주, 31분 된다?', small='대전~전주 철도(신규)',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='대전과 전주를 직접 잇는 대전전주선이 5차 철도망 계획안에 들어갔어요. 전북도가 밝힌 신규 사업 여섯 개 중 하나예요.'),
            dict(id='s2', src=('neon', 'route', 0, 999), big='대전 ~ 전주 65km', small='경로는 브동산 개념 추정',
                 cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar · 실제 노선 아님', narr='단선 65킬로미터에 사업비는 약 3조 5천6백억 원이에요. 경유지와 정거장은 공개되지 않아서 두 도시 사이 개념만 그렸어요.'),
            dict(id='s3', src=('fly', 70, 150), big='77분 → 31분', small='전북도 발표 기준',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='전북도는 전주에서 대전까지 77분 걸리던 걸 31분으로 줄인다고 밝혔어요.'),
            dict(id='s4', src=('img', 'map-route.jpg', 1.0, 1.1, 0.5, 0.5), big='충청과 전북을 직접', small='우회 없이',
                 cred='전북도 발표 · 보도 기준', narr='충청권과 전북을 최단 거리로 직접 잇는다는 계획이에요.'),
            dict(id='s5', src=('fly', 150, 215), big='6개 사업 함께 반영', small='서해안선 · 영호남내륙선 등',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='같은 계획안에 서해안선, 영호남내륙선, 전북권 광역철도도 함께 담겼어요.'),
            dict(id='s6', src=('img', 'map-route.jpg', 1.3, 1.4, 0.5, 0.5), big='확정 전 · 후속 절차', small='고시 → 예타 → 설계',
                 cred='보도 기준 · 확정 아님', narr='계획안 포함이 곧 착공은 아니에요. 확정 고시와 예비타당성조사를 거쳐야 하고, 지금은 확정 전이에요.'),
            dict(id='end', src=('img', 'map-route.jpg', 1.15, 1.0, 0.5, 0.45), big='개념 추정 · 확정 전', small='자세한 내용은 브동산 홈페이지 글에',
                 cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar', narr='개념 지도와 위성 영상은 정리해 뒀습니다.', end=True)]),
)
SKY = dict(keys=[(*DAEJEON, 4.8, '대전역 일대 · 대전 도심', '대전'), (*MID1, 4.8, '대전~전주 사이(개략)', '사이1'),
                 (*MID2, 4.8, '전북 완주 방면(개략)', '사이2'), (*JEONJU, 4.8, '전주역 일대 · 전주 도심', '전주')],
    route=ROUTE, route_note='빨간 선 = 브동산 개념 추정 · 실제 노선 아님 · 위치 개략',
    landmarks=[dict(name='대전역', at=DAEJEON, kind='station', sub='경부선·호남선'), dict(name='서대전역', at=SEODAEJEON, kind='station', sub='호남선'),
               dict(name='전주역', at=JEONJU, kind='station', sub='전라선')])
EP['skycam'] = SKY  # 넓은 노선: 렌더 때 SKYCAM_Z=14 (키 scale 2배)
