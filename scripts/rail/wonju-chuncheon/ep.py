# -*- coding: utf-8 -*-
# 좌표: Mapbox Search Box 공개 POI(춘천역·홍천군청·서원주역·원주역·만종역). 춘원선 선형은 공식 미공개 → 춘천~홍천~원주 개념 추정.
CHUNCHEON = (127.7169, 37.8848); HONGCHEON = (127.8888, 37.6970); SEOWONJU = (127.8370, 37.3498)
WONJU = (127.9218, 37.3163); MANJONG = (127.8964, 37.3564)
MID1 = (127.8200, 37.8000); MID2 = (127.9000, 37.5300)
ROUTE = [CHUNCHEON, MID1, HONGCHEON, MID2, SEOWONJU]
CONNECT = [WONJU, MANJONG]
STEEL = (150, 175, 205)
SPEC = dict(center=(127.7900, 37.6100, 9.0), size=(1080, 1500), title_y=20,
    lines=[dict(pts=ROUTE, kind='route', name='춘원선(추정)', name_at=0.55, fs=34, name_off=(150, 0)),
           dict(pts=CONNECT, kind='exist', color=STEEL, width=8, name='원주연결선(6km)', name_at=0.5, fs=26, name_off=(60, -40))],
    areas=[dict(center=(127.8888, 37.6970), r=(60, 80))],
    points=[dict(at=CHUNCHEON, name='춘천역', sub='경춘선 · 춘천 도심', kind='hub', dx=45, dy=70, fs=40),
            dict(at=HONGCHEON, name='홍천', sub='경유지(도 발표)', kind='new', dx=-45, dy=-10, fs=36),
            dict(at=SEOWONJU, name='서원주역', sub='중앙선 · 원주', kind='hub', dx=-40, dy=-90, fs=38),
            dict(at=WONJU, name='원주역', sub='원주연결선 구간', kind='poi', dx=60, dy=60, fs=30)],
    title=('교통 리포트 · 5차 철도망', '춘천~원주 철도', ''),
    foot=['민트 점선 = 홍천 일대(개략)', '회색 = 원주연결선(원주역~만종역, 개략)', '개념 추정(오차 ±3km) · 선형·정거장 공개 전 · 실제 노선 아님'])
EP = dict(
    title='강원 - 춘천~원주 철도(춘원선), 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선',
    naver_title='춘천~원주 철도(춘원선) 노선도, 우리 동네 지나갈까요? | 5차 철도망 예상 노선 위성지도로 봤어요',
    subline='춘천~홍천~원주 49.3km · 사업비 약 2.1조(강원도 발표) · 정거장 미정 · 2026.12.4 공청회안 기준, 확정 전',
    region='강원', tagno='교통 리포트 No.018', date='2026-12-22', pubdate='Tue, 22 Dec 2026 04:00:00 +0900',
    desc='춘천과 원주를 홍천 경유로 잇는 춘천~원주 철도(춘원선)가 제5차 국가철도망 구축계획안에 강원도 1순위 사업으로 반영됐다. 강원도가 밝힌 연장과 사업비, 남은 절차를 정리하고 경유 개념을 위성지도에 얹어 봤다.',
    preview='<p>춘천과 원주를 홍천 경유로 잇는 춘천~원주 철도(춘원선)가 제5차 국가철도망 구축계획안에 반영됐다.</p><p>강원도 발표 기준 연장 49.3km, 사업비 약 2조 1,000억원이며 정거장은 공개되지 않았다.</p>',
    tags=['춘천원주철도', '춘원선', '서원주', '홍천', '춘천역', '원주연결선', 'GTX-D원주', '5차국가철도망', '춘천부동산', '원주부동산'],
    cover='map-route.jpg',
    maps={'map-route.jpg': dict(SPEC, neon=True)},
    neon_anim={'route': dict(SPEC, size=(1080, 1080), center=(127.7800, 37.6050, 9.1), title=None, foot=[], credit='', dur=8, site_clip='neon-route.mp4')},
    fly=[(127.7169, 37.8848, 14.0, 190, 55, '춘천역 일대 · 춘천 도심'),
         (127.8888, 37.6970, 14.2, 190, 58, '홍천읍 일대 · 경유지(도 발표)'),
         (127.8700, 37.4900, 13.8, 190, 55, '홍천~원주 사이(개략)'),
         (127.8370, 37.3498, 14.2, 190, 55, '서원주역 일대 · 원주')],
    stills={'drone-chuncheon.jpg': 0, 'drone-hongcheon.jpg': 18, 'drone-mid.jpg': 36, 'drone-wonju.jpg': 54},
    shorts=dict(head='교통 리포트 · 춘천~원주 철도', t1='춘천~원주 철도(춘원선)', t2='우리 동네 지나가나?',
        foot='공청회안 반영 · 경유 지도는 브동산 개념 추정 · 강원도 발표·보도 기준', thumb=('춘천~원주, 철도 놓이나?', '홍천 경유 · 개념 추정', 3),
        sc=[dict(id='s1', src=('fly', 0, 70), big='춘천~원주, 철도 놓이나?', small='춘천~원주 철도(춘원선)',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='춘천과 원주를 잇는 춘원선이 5차 철도망 계획안에 들어갔어요. 강원도가 가장 먼저 건의한 사업이에요.'),
            dict(id='s2', src=('neon', 'route', 0, 999), big='춘천 ~ 홍천 ~ 원주', small='경로는 브동산 개념 추정',
                 cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar · 실제 노선 아님', narr='강원도는 홍천을 지나 49.3킬로미터로 잇는다고 밝혔어요. 정확한 선형은 아직이라 개념만 그렸어요.'),
            dict(id='s3', src=('fly', 70, 150), big='사업비 약 2.1조', small='강원도 발표 기준',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='사업비는 약 2조 1천억 원으로 발표됐어요. 정거장 위치는 공개되지 않았어요.'),
            dict(id='s4', src=('img', 'map-route.jpg', 1.0, 1.1, 0.5, 0.5), big='원주연결선도 함께', small='원주역~만종역 6km',
                 cred='강원도 발표 · 파이낸셜뉴스 보도 기준', narr='원주역과 만종역을 잇는 6킬로미터 원주연결선도 다시 반영됐고, 함께 추진한다는 계획이에요.'),
            dict(id='s5', src=('fly', 150, 215), big='GTX-D 원주 연결도', small='함께 반영',
                 cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', narr='GTX-D 원주 연결 사업도 같은 계획안에 함께 담겼어요.'),
            dict(id='s6', src=('img', 'map-route.jpg', 1.3, 1.4, 0.5, 0.5), big='예비타당성조사가 관건', small='계획 반영 = 확정 아님',
                 cred='보도 기준 · 확정 아님', narr='반영이 곧 착공은 아니에요. 예비타당성조사를 통과해야 하고, 지금은 확정 전이에요.'),
            dict(id='end', src=('img', 'map-route.jpg', 1.15, 1.0, 0.5, 0.45), big='아직 추정 · 확정 전', small='개념 지도는 브동산 홈페이지 글에',
                 cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar', narr='개념 지도와 위성 영상은 정리해 뒀습니다.', end=True)]),
)
SKY = dict(keys=[(*CHUNCHEON, 2.4, '춘천역 일대 · 춘천 도심', '춘천'), (*HONGCHEON, 2.4, '홍천읍 일대 · 경유지(도 발표)', '홍천'),
                 (127.8700, 37.4900, 2.4, '홍천~원주 사이(개략)', '사이'), (*SEOWONJU, 2.4, '서원주역 일대 · 원주', '서원주')],
    route=ROUTE, route_note='빨간 선 = 브동산 개념 추정 · 실제 노선 아님 · 위치 개략',
    landmarks=[dict(name='춘천역', at=CHUNCHEON, kind='station', sub='경춘선'), dict(name='서원주역', at=SEOWONJU, kind='station', sub='중앙선')])
EP['skycam'] = SKY
