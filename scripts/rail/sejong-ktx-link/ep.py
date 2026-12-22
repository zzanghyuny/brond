# -*- coding: utf-8 -*-
# 좌표: Mapbox Search Box 공개 POI(오송역·정부세종청사·공주역). 세종 연결선 선형은 공식 미공개 → 세종 도심 경유 개념 추정.
OSONG = (127.3278, 36.6208); SEJONG = (127.2653, 36.5047); GONGJU = (127.0969, 36.3325)
MID1 = (127.2950, 36.5600); MID2 = (127.1900, 36.4200)
ROUTE = [OSONG, MID1, SEJONG, MID2, GONGJU]
HONAM = [OSONG, (127.2500, 36.5500), (127.1700, 36.4600), GONGJU]   # 호남고속선(개략)
GYEONGBU = [(127.3600, 36.7300), OSONG, (127.3100, 36.5000), (127.3600, 36.3500)]      # 경부고속선(개략)
STEEL = (150, 175, 205)
SPEC = dict(center=(127.2100, 36.4700, 9.95), size=(1080, 1500), title_y=20,
    lines=[dict(pts=GYEONGBU, kind='exist', color=STEEL, width=8, name='경부고속선', name_at=0.2, fs=26),
           dict(pts=HONAM, kind='exist', color=STEEL, width=8, name='호남고속선', name_at=0.7, fs=26),
           dict(pts=ROUTE, kind='route', name='세종 연결선(추정)', name_at=0.78, fs=34, name_off=(120, 0))],
    areas=[dict(center=(127.2653, 36.5047), r=(65, 88))],
    points=[dict(at=OSONG, name='오송역', sub='경부·호남 KTX', kind='hub', dx=-40, dy=10, fs=40),
            dict(at=SEJONG, name='세종 도심', sub='정부세종청사 일대(KTX 세종중앙역 건의)', kind='new', dx=-40, dy=-10, fs=36),
            dict(at=GONGJU, name='공주역', sub='호남 KTX', kind='hub', dx=40, dy=-60, fs=40)],
    title=('교통 리포트 · 5차 철도망', '고속철도 세종 연결선', ''),
    foot=['민트 점선 = 세종 도심 일대(개략)', '회색 = 경부·호남고속선(개략)', '개념 추정(오차 ±3km) · 선형·정거장 공개 전 · 실제 노선 아님'])
EP = dict(
    title='충청 - 고속철도 세종 연결선, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선',
    naver_title='고속철도 세종 연결선 노선도, 우리 동네 지나갈까요? | 5차 철도망 예상 노선 위성지도로 봤어요',
    subline='충청권 광역급행철도(CTX)와 경부·호남 고속철도 연결 · 세종 도심 통과 · 연장·사업비 공개 전 · 2026.12.4 공청회안 기준, 확정 전',
    region='세종', tagno='교통 리포트 No.017', date='2026-12-22', pubdate='Tue, 22 Dec 2026 04:00:00 +0900',
    desc='충청권 광역급행철도를 경부·호남 고속철도망과 이어 고속열차가 세종 도심을 지나게 하는 고속철도 세종 연결선이 제5차 국가철도망 공청회안(12/4)에 포함됐다. 공개된 내용과 충북의 입장, 남은 절차를 정리하고 도심 경유 개념을 위성지도에 얹어 봤다.',
    preview='<p>고속열차가 세종 도심을 지나게 하는 고속철도 세종 연결선이 제5차 국가철도망 공청회안에 포함됐다.</p><p>선형·정거장·사업비는 공개되지 않아 도심 경유 개념을 위성지도에 얹어 봤다.</p>',
    tags=['고속철도세종연결선', 'KTX세종역', '세종중앙역', '세종시', '오송역', '공주역', 'CTX', '충청권광역급행철도', '5차국가철도망', '세종부동산'],
    cover='map-route.jpg',
    route_km={'예상 경로(그은 선)': ROUTE},
    maps={'map-route.jpg': dict(SPEC, neon=True)},
    neon_anim={'route': dict(SPEC, size=(1080, 1080), center=(127.2100, 36.4700, 9.9), title=None, foot=[], credit='', dur=8, site_clip='neon-route.mp4')},
    fly=[(127.3278, 36.6208, 14.2, 200, 55, '오송역 일대 · 경부·호남 KTX'),
         (127.2653, 36.5047, 14.4, 200, 58, '정부세종청사 일대 · 세종 도심'),
         (127.1900, 36.4200, 13.8, 210, 55, '세종~공주 사이(개략)'),
         (127.0969, 36.3325, 14.2, 200, 55, '공주역 일대 · 호남 KTX')],
    stills={'drone-osong.jpg': 0, 'drone-sejong.jpg': 18, 'drone-mid.jpg': 36, 'drone-gongju.jpg': 54},
    shorts=dict(head='교통 리포트 · 고속철도 세종 연결선', t1='고속철도 세종 연결선', t2='우리 동네 지나가나?',
        foot='공청회안 포함 · 도심 경유는 브동산 개념 추정 · 세종시·충북도 발표·보도 기준', thumb=('KTX가 세종 도심으로?', '오송·공주 사이 · 개념 추정', 3),
        sc=[dict(id='s1', src=('fly', 0, 70), big='KTX가 세종 도심으로?', small='고속철도 세종 연결선',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='고속열차가 세종 도심을 지나게 하는 고속철도 세종 연결선이 5차 철도망 계획안에 들어갔어요.'),
            dict(id='s2', src=('neon', 'route', 0, 999), big='오송 ~ 세종 도심 ~ 공주', small='경로는 브동산 개념 추정',
                 cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar · 실제 노선 아님', narr='충청권 광역급행철도를 경부선과 호남선 고속철도와 잇는 내용이에요. 선형은 아직이라 개념만 그렸어요.'),
            dict(id='s3', src=('fly', 70, 150), big='세종 KTX역은 숙원', small='세종시 11/13 건의',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='세종시는 지난 11월 세종중앙역 신설을 정부에 건의했어요.'),
            dict(id='s4', src=('img', 'map-route.jpg', 1.0, 1.1, 0.5, 0.5), big='충북은 오송 역할 유지', small='충북도 입장',
                 cred='충북도·충북범도민비상대책위 보도 기준', narr='충북도는 오송역의 관문 기능이 유지돼야 한다는 입장이고, 반대 단체도 있어요.'),
            dict(id='s5', src=('fly', 150, 215), big='연장·사업비 미공개', small='확정 수치 없음',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='연장과 사업비, 정거장 위치는 아직 공개되지 않았어요.'),
            dict(id='s6', src=('img', 'map-route.jpg', 1.3, 1.4, 0.5, 0.5), big='예비타당성조사가 관건', small='계획 포함 = 확정 아님',
                 cred='보도 기준 · 확정 아님', narr='사업이 되려면 예비타당성조사를 통과해야 하고, 지금은 확정이 아니에요.'),
            dict(id='end', src=('img', 'map-route.jpg', 1.15, 1.0, 0.5, 0.45), big='아직 추정 · 확정 전', small='개념 지도는 브동산 홈페이지 글에',
                 cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar', narr='개념 지도와 위성 영상은 정리해 뒀습니다.', end=True)]),
)
SKY = dict(keys=[(*OSONG, 0.8, '오송역 일대 · 경부·호남 KTX', '오송역'), (*SEJONG, 0.6, '정부세종청사 일대 · 세종 도심', '세종 도심'),
                 (*MID2, 0.8, '세종~공주 사이(개략)', '사이'), (*GONGJU, 0.8, '공주역 일대 · 호남 KTX', '공주역')],
    route=ROUTE, route_note='빨간 선 = 브동산 개념 추정 · 실제 노선 아님 · 위치 개략',
    landmarks=[dict(name='오송역', at=OSONG, kind='station', sub='KTX'), dict(name='공주역', at=GONGJU, kind='station', sub='KTX')])
EP['skycam'] = SKY
