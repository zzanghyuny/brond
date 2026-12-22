# -*- coding: utf-8 -*-
# 좌표: Mapbox Search Box 공개 POI(송도역·인천대교·인천국제공항 제1여객터미널). 연장 선형은 공식 미공개 → 인천대교 축 개념 추정.
SONGDO = (126.6545, 37.4297); BRIDGE = (126.5665, 37.4137); TOLL = (126.5131, 37.4700); AIRPORT = (126.4523, 37.4476)
MID0 = (126.6150, 37.4150)
ROUTE = [SONGDO, MID0, BRIDGE, TOLL, AIRPORT]
SUIN = [SONGDO, (126.7200, 37.3900), (126.7600, 37.3500)]   # 수인선(개략)
STEEL = (150, 175, 205)
SPEC = dict(center=(126.5500, 37.4300, 10.15), size=(1080, 1500), title_y=20,
    lines=[dict(pts=SUIN, kind='exist', color=STEEL, width=8, name='수인선·인천발 KTX(개략)', name_at=0.7, fs=26, name_off=(0, 40)),
           dict(pts=ROUTE, kind='route', name='KTX 공항 연장(추정)', name_at=0.45, fs=34, name_off=(0, -60))],
    areas=[dict(center=(126.5665, 37.4137), r=(60, 40))],
    points=[dict(at=SONGDO, name='송도역', sub='인천발 KTX', kind='hub', dx=-60, dy=-90, fs=40),
            dict(at=BRIDGE, name='인천대교', sub='송도~영종 연결축(개념)', kind='new', dx=-30, dy=60, fs=34),
            dict(at=AIRPORT, name='인천공항', sub='제1여객터미널', kind='hub', dx=40, dy=-90, fs=40)],
    title=('교통 리포트 · 5차 철도망', '인천발 KTX 인천공항 연장', ''),
    foot=['민트 점선 = 인천대교 일대(개념 축)', '회색 = 수인선·인천발 KTX 직결(개략)', '개념 추정(오차 ±3km) · 선형·정거장 공개 전 · 실제 노선 아님'])
EP = dict(
    title='수도권 - 인천발 KTX 인천공항 연장, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선',
    naver_title='인천발 KTX 인천공항 연장 노선도, 우리 동네 지나갈까요? | 5차 철도망 예상 노선 위성지도로 봤어요',
    subline='송도역~인천공항 · 인천시 건의 사업비 약 1.66조 · 연장·정거장 공개 전 · 2026.12.4 공청회안 기준, 확정 전',
    region='인천', tagno='교통 리포트 No.019', date='2026-12-22', pubdate='Tue, 22 Dec 2026 04:00:00 +0900',
    desc='송도역에서 출발하는 인천발 KTX를 인천국제공항까지 잇는 연장 사업이 제5차 국가철도망 구축계획안에 신규사업으로 반영됐다. 인천시 건의 내용과 남은 절차를 정리하고 개념 경로를 위성지도에 얹어 봤다.',
    preview='<p>인천발 KTX를 인천국제공항까지 잇는 연장 사업이 제5차 국가철도망 구축계획안에 신규사업으로 반영됐다.</p><p>연장·정거장은 공개되지 않아 인천대교 축 개념 경로를 위성지도에 얹어 봤다.</p>',
    tags=['인천발KTX', '인천공항KTX', '송도역', '영종도', '인천대교', '제물포구', '영종구', '5차국가철도망', '인천부동산', '송도부동산'],
    cover='map-route.jpg',
    maps={'map-route.jpg': dict(SPEC, neon=True)},
    neon_anim={'route': dict(SPEC, size=(1080, 1080), center=(126.5550, 37.4400, 10.3), title=None, foot=[], credit='', dur=8, site_clip='neon-route.mp4')},
    fly=[(126.6545, 37.4297, 14.6, 250, 55, '송도역 일대 · 인천발 KTX'),
         (126.6150, 37.4230, 13.4, 280, 50, '송도 서쪽 해안 · 인천대교 방향(개념 축)'),
         (126.5131, 37.4700, 14.4, 240, 55, '영종도 북단 일대(개략)'),
         (126.4523, 37.4476, 14.4, 250, 55, '인천공항 일대')],
    stills={'drone-songdo.jpg': 0, 'drone-bridge.jpg': 18, 'drone-yeongjong.jpg': 36, 'drone-airport.jpg': 54},
    shorts=dict(head='교통 리포트 · 인천발 KTX 공항 연장', t1='인천발 KTX 인천공항 연장', t2='우리 동네 지나가나?',
        foot='공청회안 반영 · 경로는 브동산 개념 추정 · 인천시 발표·보도 기준', thumb=('KTX가 인천공항까지?', '송도역~공항 · 개념 추정', 3),
        sc=[dict(id='s1', src=('fly', 0, 70), big='KTX가 인천공항까지?', small='인천발 KTX 인천공항 연장',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='송도역에서 출발하는 인천발 KTX를 인천공항까지 잇는 사업이 5차 철도망 계획안에 들어갔어요.'),
            dict(id='s2', src=('neon', 'route', 0, 999), big='송도역 ~ 인천공항', small='경로는 브동산 개념 추정',
                 cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar · 실제 노선 아님', narr='정확한 선형은 아직이에요. 송도와 영종을 잇는 인천대교 축으로 개념만 그렸어요.'),
            dict(id='s3', src=('fly', 70, 150), big='사업비 약 1.66조', small='인천시 건의 기준',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='인천시가 건의할 때 밝힌 사업비는 약 1조 6천6백억 원이에요. 확정된 수치는 아니에요.'),
            dict(id='s4', src=('img', 'map-route.jpg', 1.0, 1.1, 0.5, 0.5), big='환승 없이 공항으로', small='지방 이용객 접근성',
                 cred='인천시 설명 · 보도 기준', narr='지방에서 인천공항까지 환승 부담을 줄이는 게 목적이에요.'),
            dict(id='s5', src=('fly', 150, 215), big='연장·정거장 미공개', small='확정 수치 없음',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='연장과 정거장 위치는 아직 공개되지 않았어요.'),
            dict(id='s6', src=('img', 'map-route.jpg', 1.3, 1.4, 0.5, 0.5), big='예비타당성조사가 관건', small='계획 반영 = 확정 아님',
                 cred='보도 기준 · 확정 아님', narr='반영이 곧 착공은 아니에요. 예비타당성조사를 통과해야 하고, 지금은 확정 전이에요.'),
            dict(id='end', src=('img', 'map-route.jpg', 1.15, 1.0, 0.5, 0.45), big='아직 추정 · 확정 전', small='개념 지도는 브동산 홈페이지 글에',
                 cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar', narr='개념 지도와 위성 영상은 정리해 뒀습니다.', end=True)]),
)
SKY = dict(keys=[(*SONGDO, 0.8, '송도역 일대 · 인천발 KTX', '송도역'), (*BRIDGE, 0.8, '인천대교 일대 · 송도~영종(개념 축)', '인천대교'),
                 (*TOLL, 0.8, '영종도 북단 일대(개략)', '영종'), (*AIRPORT, 0.8, '인천공항 일대', '인천공항')],
    route=ROUTE, route_note='빨간 선 = 브동산 개념 추정 · 실제 노선 아님 · 위치 개략',
    landmarks=[dict(name='송도역', at=SONGDO, kind='station', sub='인천발 KTX'), dict(name='인천공항', at=AIRPORT, kind='station', sub='공항철도')])
EP['skycam'] = SKY
