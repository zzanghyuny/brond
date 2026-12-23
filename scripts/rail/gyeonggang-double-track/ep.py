# -*- coding: utf-8 -*-
# 좌표: Mapbox Search Box 공개 POI(삼동·경기광주·초월·곤지암·신둔도예촌·이천·부발역). 2복선화 선형은 공식 미공개 → 기존 경강선 역 연결 개념 표시.
SAMDONG = (127.2035, 37.4088); GWANGJU = (127.2527, 37.3992); CHOWOL = (127.2999, 37.3733)
GONJIAM = (127.3419, 37.3501); SINDUN = (127.4052, 37.3155); ICHEON = (127.4420, 37.2645); BUBAL = (127.4885, 37.2599)
ROUTE = [SAMDONG, GWANGJU, CHOWOL, GONJIAM, SINDUN, ICHEON, BUBAL]
SPEC = dict(center=(127.3500, 37.3350, 9.8), size=(1080, 1500), title_y=20,
    lines=[dict(pts=ROUTE, kind='route', name='삼동~부발(개략)', name_at=0.45, fs=30, name_off=(-30, -70))],
    areas=[],
    points=[dict(at=SAMDONG, name='삼동역', sub='경강선 · 광주', kind='hub', dx=40, dy=-100, fs=38),
            dict(at=GWANGJU, name='경기광주역', sub='경강선', kind='poi', dx=60, dy=-70, fs=30),
            dict(at=GONJIAM, name='곤지암역', sub='경강선', kind='poi', dx=-40, dy=60, fs=30),
            dict(at=ICHEON, name='이천역', sub='경강선', kind='poi', dx=-60, dy=-80, fs=30),
            dict(at=BUBAL, name='부발역', sub='경강선 · 이천', kind='hub', dx=-110, dy=75, fs=38)],
    title=('교통 리포트 · 5차 철도망', '경강선 삼동~부발', '2복선화'),
    foot=['빨간 선 = 2복선화 대상 구간 개념(기존 경강선 역 연결)', '삼동~부발 사이 별도 선형·정거장은 공개 전', '개념 표시(오차 ±1km) · 실제 노선 아님'])
EP = dict(
    title='경기 - 경강선 삼동~부발 2복선화, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선',
    naver_title='경강선 삼동~부발 2복선화 노선도, 우리 동네 지나갈까요? | 5차 철도망 예상 노선 위성지도로 봤어요',
    subline='광주 삼동~이천 부발 · 선로 병목 개선 3개 구간 가운데 하나 · 개별 연장·사업비 미공개 · 2026.12.4 공청회안 기준, 확정 전',
    region='경기', tagno='교통 리포트 No.020', date='2026-12-23', pubdate='Wed, 23 Dec 2026 04:00:00 +0900',
    desc='경강선 광주 삼동역부터 이천 부발역까지 구간을 2복선으로 늘리는 사업이 제5차 국가철도망 구축계획 공청회안에 전국권 선로 병목 개선 사업으로 담겼다. 공개된 내용과 아직 비어 있는 부분을 정리하고 해당 구간의 역 위치를 위성지도에 얹어 봤다.',
    preview='<p>경강선 삼동~부발 2복선화가 제5차 국가철도망 구축계획 공청회안에 전국권 병목 개선 사업으로 반영됐다.</p><p>병목 개선 3개 구간에 11조 1천억원이 배정됐고, 삼동~부발만의 연장과 사업비는 확인되지 않았다.</p>',
    tags=['경강선', '삼동부발', '2복선화', '경기광주', '곤지암', '이천', '부발', '5차국가철도망', '수서광주선', '경강선부동산'],
    cover='map-route.jpg',
    maps={'map-route.jpg': dict(SPEC, neon=True)},
    neon_anim={'route': dict(SPEC, size=(1080, 1080), center=(127.3450, 37.3350, 10.15), title=None, foot=[], credit='', dur=8, site_clip='neon-route.mp4')},
    fly=[(*SAMDONG, 14.0, 130, 55, '삼동역 일대 · 광주'),
         (*GONJIAM, 14.0, 130, 55, '곤지암역 일대'),
         (*SINDUN, 14.0, 130, 55, '신둔도예촌역 일대 · 이천'),
         (*BUBAL, 14.0, 130, 55, '부발역 일대 · 이천')],
    stills={'drone-samdong.jpg': 0, 'drone-gonjiam.jpg': 18, 'drone-sindun.jpg': 36, 'drone-bubal.jpg': 54},
    shorts=dict(head='교통 리포트 · 경강선 삼동~부발', t1='경강선 삼동~부발 2복선화', t2='우리 동네 지나가나?',
        foot='공청회안 반영 · 구간 표시는 브동산 개념 · 보도 기준', thumb=('경강선, 선로를 더 깐다', '삼동~부발 2복선화 · 개념 표시', 3),
        sc=[dict(id='s1', src=('fly', 0, 70), big='경강선, 선로를 더 깐다', small='삼동~부발 2복선화',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='경강선 삼동에서 부발까지 선로를 늘리는 사업이 5차 철도망 계획안에 들어갔어요. 새 노선이 아니라 병목을 푸는 사업이에요.'),
            dict(id='s2', src=('neon', 'route', 0, 999), big='광주 삼동 ~ 이천 부발', small='역 위치로 본 구간 개념',
                 cred='지도: 브동산 개념 · © Mapbox © OpenStreetMap © Maxar · 실제 노선 아님', narr='광주 삼동역부터 곤지암, 신둔도예촌, 이천을 지나 부발역까지, 역 좌표로 재면 약 31킬로미터예요. 정확한 선형은 아직 공개되지 않았어요.'),
            dict(id='s3', src=('fly', 70, 150), big='병목 개선 3곳 11.1조', small='수서~평택 · 의왕~천안 · 삼동~부발',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='정부는 선로가 부족해질 세 구간에 11조 1천억 원을 배정했어요. 삼동에서 부발까지만의 사업비는 따로 확인되지 않았어요.'),
            dict(id='s4', src=('img', 'map-route.jpg', 1.0, 1.1, 0.5, 0.5), big='5~10년 안에 용량 초과', small='국토부 전망',
                 cred='국토교통부 설명 · 보도 기준', narr='국토부는 앞으로 오 년에서 십 년 안에 이 구간 열차 운행이 선로 용량을 넘을 걸로 봤어요.'),
            dict(id='s5', src=('fly', 150, 215), big='새 역이 생기나?', small='정거장 계획은 공개 전',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='이 사업으로 새 정거장이 생긴다는 내용은 확인되지 않았어요. 기존 경강선 역 위치만 지도에 표시했어요.'),
            dict(id='s6', src=('img', 'map-route.jpg', 1.3, 1.4, 0.5, 0.5), big='확정 전 · 후속 절차', small='고시 → 예타 → 설계',
                 cred='보도 기준 · 확정 아님', narr='계획안 포함이 곧 착공은 아니에요. 확정 고시와 이후 조사를 거쳐야 하고, 지금은 확정 전이에요.'),
            dict(id='end', src=('img', 'map-route.jpg', 1.15, 1.0, 0.5, 0.45), big='개념 표시 · 확정 전', small='자세한 내용은 브동산 홈페이지 글에',
                 cred='지도: 브동산 개념 · © Mapbox © OpenStreetMap © Maxar', narr='지도와 위성 영상은 정리해 뒀습니다.', end=True)]),
)
SKY = dict(keys=[(*SAMDONG, 2.4, '삼동역 일대 · 광주', '삼동'), (*GONJIAM, 2.4, '곤지암역 일대', '곤지암'),
                 (*SINDUN, 2.4, '신둔도예촌역 일대 · 이천', '신둔'), (*BUBAL, 2.4, '부발역 일대 · 이천', '부발')],
    route=ROUTE, route_note='빨간 선 = 브동산 개념 표시 · 실제 노선 아님 · 위치 개략',
    landmarks=[dict(name='삼동역', at=SAMDONG, kind='station', sub='경강선'), dict(name='곤지암역', at=GONJIAM, kind='station', sub='경강선'),
               dict(name='이천역', at=ICHEON, kind='station', sub='경강선'), dict(name='부발역', at=BUBAL, kind='station', sub='경강선')])
EP['skycam'] = SKY
