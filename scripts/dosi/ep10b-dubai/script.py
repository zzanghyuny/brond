import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.010 두바이 — 새 형식(2026.12.18 Paul): 질문 하나를 들고 해안을 걷는다.
질문: 사막 나라는 왜 바다에 섬을 만들었을까?
  답 1(주메이라 해변): 원래 바닷가는 약 70km — 야자수 모양은 짧은 섬으로 해안선을 늘리는 모양(약 56km 추가)
  답 2(팜 주메이라): 석유가 한때 GDP의 절반 → 지금 1% 미만, 2002년 5월 외국인에게 집을 팔기 시작 — 섬은 세계에 파는 '바닷가'
  답 3(더 월드): 섬 300개, 2008년 금융위기 — 대부분 아직 모래섬, 2025년까지 전기선도 없음: 바닷가는 만들어도 사람은 못 만든다
  반전(팜 제벨알리): 그래도 또 만든다 — 2023년 다시 시작, 해안선 약 110km, 3만 5천 가구 / 2024년 1천만 달러 넘는 집 435채
  처음 자리로: 팜 → 인천 송도(바다를 메운 도시)
"""
PH = '/home/claude/media/photos_db/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_db/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (54.90, 24.95, 55.45, 25.35)
STOPS = [('jumeirah', '주메이라 해변'), ('palm', '팜 주메이라'), ('world', '더 월드'), ('pja', '팜 제벨알리')]
Q0 = '질문  사막 나라는 왜 바다에 섬을 만들었을까'
Q1 = '답 1  바닷가가 모자랐다'
Q2 = '질문 2  왜 그렇게까지 바닷가가 필요했을까'
Q3 = '질문 3  섬만 만들면 팔렸을까'
Q4 = '반전  그래도 또 섬을 만든다'
Q5 = '다시 처음 자리'

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='바닷가',
    story=['사막 나라는 왜 바다에 섬을 만들었을까?',
           '→ 답 1: 원래 바닷가가 약 70km뿐 — 야자수 모양은 짧은 섬으로 해안선을 늘리는 모양 → 그런데 왜 그렇게까지 바닷가가 필요했을까?',
           '→ 답 2: 석유가 GDP의 절반에서 1% 미만으로, 2002년부터 외국인에게 집을 팔기 시작 — 섬은 세계에 파는 바닷가 → 그럼 섬만 만들면 팔렸을까?',
           '→ 답 3: 섬 300개 더 월드는 2008년 금융위기 뒤 대부분 모래섬, 전기선도 없다 — 바닷가는 만들어도 사람은 못 만든다',
           '→ 반전: 그래도 또 만든다 — 팜 제벨알리(2023 재개, 해안선 약 110km), 뭍과 이어진 바닷가는 여전히 모자라다',
           '답: 사막 나라가 바다에 섬을 만든 건, 석유 대신 팔 바닷가가 필요해서 — 인천 송도와 비교'],
    no=10, city='두바이', country='아랍에미리트', slug='dubai', key='db', series_id='CITY-010-DUBAI',
    title='사막 나라는 왜 바다에 섬을 만들었을까', subtitle='두바이 해안을 걸으며 찾은 세 겹의 답',
    yt_title='사막 나라는 왜 바다에 섬을 만들었을까 | 두바이(아랍에미리트) · 세계 도시 이야기',
    title_options=['사막 나라는 왜 바다에 섬을 만들었을까 (추천)', '석유 대신 바닷가를 판 나라', '야자수 섬은 왜 야자수 모양일까',
                   '섬 300개 세계지도는 왜 아직 모래뿐일까', '빈 섬이 있는데 또 섬을 만드는 이유'],
    shorts={'S1': ('야자수 섬은 왜', '야자수 모양일까'), 'S2': ('석유 대신', '바닷가를 판 나라'), 'S3': ('섬 300개는', '왜 아직 모래뿐일까')},
    shorts_title={'S1': '두바이 야자수 섬은 왜 야자수 모양일까 | 두바이(아랍에미리트) · 세계 도시 이야기',
                  'S2': '석유 대신 바닷가를 판 나라 | 두바이(아랍에미리트) · 세계 도시 이야기',
                  'S3': '섬 300개 세계지도는 왜 아직 모래뿐일까 | 두바이(아랍에미리트) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_db/', geo='/home/claude/brond/scripts/dosi/ep10b-dubai/geo.json',
    work='/home/claude/work/ep10n/', center=(55.20, 25.15),
    stops=STOPS, minimap_bounds=MM, minimap_outline=['palm', 'world'], minimap_layers=['palm', 'world'], minimap_rivers=[],
    names={'LONG': 'dubai-islands-youtube', 'S1': 'dubai-islands-shorts-1', 'S2': 'dubai-islands-shorts-2', 'S3': 'dubai-islands-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  NASA · Wikimedia Commons(Imre Solt · Noor Ali 외)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/dubai-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   'NASA(2003), 「Palm Island ISS006-E-35516」 · Public domain · Wikimedia Commons',
                   'NASA(2010), 「Artificial Archipelagos, Dubai ISS022-E-024940」 · Public domain · Wikimedia Commons',
                   'NASA(2016) ISS 사진 · Public domain · Wikimedia Commons',
                   'Noor Ali(1960년대 중반), 「AlRas Deira Mid1960s」 · Public domain · Wikimedia Commons',
                   'Imre Solt(2007), 「The World on 1 May 2007」 · CC BY-SA 3.0 · Wikimedia Commons',
                   'NASA Goddard(Landsat), 「Landsat View, Dubai, United Arab Emirates」 · Public domain · Wikimedia Commons'],
    yt_intro='사막 나라 두바이는 왜 바다에 모래를 부어 섬을 만들었을까요? 원래 바닷가 주메이라에서 야자수 섬 팜 주메이라, 섬 300개 세계지도 더 월드, 새로 짓는 팜 제벨알리까지 해안을 따라가며 답을 세 겹으로 찾아봤어요 — 모자란 바닷가, 석유 대신 세계에 파는 바닷가, 그리고 만들어도 채워지지 않는 섬.',
    shorts_desc={'S1': '두바이의 원래 바닷가는 약 70km였어요. 야자수 모양 섬 팜 주메이라는 바다 쪽으로 약 5km 나간 섬 하나로 해안선을 약 56km 늘렸죠. 잎사귀 하나하나가 모두 바닷가예요.\n출처: The B1M, Wikipedia(Palm Islands)',
                 'S2': '석유는 한때 두바이 경제의 절반이었지만 지금은 1%도 안 돼요. 2002년 5월 두바이는 외국인도 집을 살 수 있게 했고, 같은 시기 야자수 섬의 집을 팔기 시작했어요. 섬은 세계 부자에게 파는 바닷가였던 거예요.\n출처: Wikipedia(Economy of Dubai), Oxford Business Group, Dawn(2003)',
                 'S3': '두바이 앞바다 더 월드는 섬 300개로 세계지도를 그렸지만, 2008년 금융위기 뒤 지금도 대부분 모래섬이에요. 2025년까지 전기선도 깔리지 않아 섬마다 발전기를 돌려요. 그런데도 두바이는 2023년 새 야자수 섬 팜 제벨알리를 다시 시작했어요.\n출처: AGBI(2024), Wikipedia(The World), 두바이 미디어오피스(2023)'},
    thumbs=dict(LONG=dict(img=CM + 'px_palm.jpg', cx=0.5, lines=['사막 나라는', '왜 바다에', '섬을 만들었을까'], sub='원래 바닷가 ', accent='약 70km', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'c02_world07a.jpg', cx=0.5, lines=['섬 300개', '세계지도는', '왜 아직 모래뿐일까'], sub='더 월드 ', accent='300개', credit='사진 Imre Solt(2007) · CC BY-SA 3.0'),
                LONG_C=dict(img=CM + 'c17_iss2016.jpg', cx=0.5, lines=['석유 대신', '바닷가를', '판 나라'], sub='석유 비중 ', accent='1% 미만', credit='사진 NASA · Public domain'),
                S1=dict(kind='photo', img=CM + 'px_palm.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='+56km', small='야자수 섬이 늘린 바닷가'),
                S2=dict(kind='photo', img=CM + 'px_beach.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='1% 미만', small='두바이 경제에서 석유'),
                S3=dict(kind='photo', img=CM + 'c02_world07a.jpg', credit='사진 Imre Solt · CC BY-SA 3.0', cx=0.5, cy=0.5, big='300개', small='아직 대부분 모래섬')),
)

ARRIVE = ('anim', 'map', dict(bounds=(54.92, 24.96, 55.42, 25.32), city_land=True,
    layers=[dict(g='palm', color='brass', width=1.6, alpha=1.0, fill=0.55, at=0, d=0.4),
            dict(g='world', color='brass', width=1.2, alpha=1.0, fill=0.5, at=1)],
    markers=[dict(p='jumeirah', label='주메이라 해변', at=0, color='ink', r=6, off=(1, 0.9), lcolor='ink', size=24),
             dict(p='palm', label='팜 주메이라', at=0, d=0.5, color='brass', r=0, off=(-1, -1.4), anchor='rm', lcolor='brass', size=26),
             dict(p='world', label='더 월드', at=1, color='brass', r=0, off=(1, -1.5), lcolor='brass', size=26),
             dict(p='pja', label='팜 제벨알리', at=1, d=0.5, color='ink', r=6, off=(1, -0.9), lcolor='ink', size=24)],
    side=dict(title=('두바이 해안', 0), big=('약 70km', 0), sub=('원래 바닷가 길이', 0), sub2=('오늘 걸을 네 곳', 1))))

LONG = [
  dict(chap=Q0, loc='palm', title=True, attrib=PEX, shots=[('clip', '19444055', 1), ('clip', '8396975', 2)], lines=[
    ('사막 나라 두바이 앞바다에, 야자수 모양 섬이 떠 있어요.', None),
    ('모래와 돌만 부어, 바다 위에 새로 만든 섬이에요.', None)]),
  dict(chap=Q0, loc='palm', attrib='사진 NASA(2003) · Public domain' + WC, shots=[('ge', CM + 'c01_iss2003.jpg', 1.0, 1.4, 0.2, -0.1)], caption=dict(line=0, t1='2003', t2='우주에서 본 공사 중인 섬'), lines=[
    ('2003년 우주정거장에서 찍은 사진에도, 이 섬이 바다 위에 그려지고 있죠.', '이천삼년 우주정거장에서 찍은 사진에도, 이 섬이 바다 위에 그려지고 있죠.'),
    ('땅이라면 사막이 끝없이 펼쳐진 나라가, 왜 굳이 바다에 섬을 만들었을까요?', None)]),
  dict(chap=Q0, attrib=OSM, note=SELF, shots=[ARRIVE], lines=[
    ('답을 찾아 두바이 해안을 따라 걸어 볼게요.', None),
    ('원래 바닷가에서 시작해, 야자수 섬과 세계지도 섬, 그리고 지금 짓는 새 섬까지요.', None)]),
  # 답 1
  dict(chap=Q1, loc='jumeirah', here=0, mm=True, attrib=PEX, shots=[('clip', '11849894', 2), ('clip', '11095788', 4)], lines=[
    ('먼저 도착한 곳은 주메이라 해변이에요.', None),
    ('두바이의 원래 바닷가죠.', None)]),
  dict(chap=Q1, loc='jumeirah', attrib=PEX, shots=[('clip', '10593888', 1)], caption=dict(line=0, t1='약 70km', t2='두바이의 원래 바닷가'), lines=[
    ('그런데 이 바닷가가 다 합쳐도 70km 남짓이었어요.', '그런데 이 바닷가가 다 합쳐도 칠십 킬로미터 남짓이었어요.'),
    ('호텔과 해변 별장을 지을 자리가, 금세 바닥났죠.', None)]),
  dict(chap=Q1, loc='palm', attrib=MBA, shots=[('ge', MB + 'm1_palm.jpg', 1.0, 1.35, -0.1, 0.1)], caption=dict(line=1, t1='+56km', t2='야자수 섬이 늘린 해안선'), lines=[
    ('그래서 야자수 모양이에요. 잎사귀 하나하나가 전부 바닷가거든요.', None),
    ('바다로 5km쯤 나간 섬 하나가, 해안선을 56km 늘렸어요. 이게 첫 번째 답이에요.', '바다로 오 킬로미터쯤 나간 섬 하나가, 해안선을 오십육 킬로미터 늘렸어요. 이게 첫 번째 답이에요.')]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='palm', here=1, mm=True, attrib=PEX, shots=[('clip', '8396976', 2), ('clip', '8396980', 3)], lines=[
    ('그런데 왜 그렇게까지 바닷가가 필요했을까요?', None),
    ('이번엔 야자수 섬 안으로 들어가 볼게요.', None)]),
  dict(chap=Q2, loc='creek', attrib='사진 Noor Ali(1960년대) · Public domain' + WC, shots=[('ge', FIT + 'c06_alras60s.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=1, t1='1% 미만', t2='지금 두바이 경제에서 석유'), lines=[
    ('작은 포구였던 두바이는, 한때 경제의 절반을 석유로 벌었어요.', None),
    ('그런데 석유는 금세 줄었고, 지금은 경제의 1%도 안 돼요.', '그런데 석유는 금세 줄었고, 지금은 경제의 일 퍼센트도 안 돼요.')]),
  dict(chap=Q2, loc='palm', attrib=PEX, shots=[('clip', '31676968', 2), ('clip', '10518489', 2)], caption=dict(line=0, t1='2002.5', t2='외국인에게 집을 팔기 시작'), lines=[
    ('그래서 2002년 5월, 두바이는 외국인도 집을 살 수 있게 했어요.', '그래서 이천이년 오월, 두바이는 외국인도 집을 살 수 있게 했어요.'),
    ('바로 그때, 이 야자수 섬의 집을 팔기 시작했죠.', None)]),
  dict(chap=Q2, loc='palm', attrib=PEX, shots=[('clip', '31977028', 3)], lines=[
    ('섬은 땅이 아니라, 세계 부자에게 파는 바닷가였던 거예요.', None),
    ('석유 대신 팔 상품, 이게 두 번째 답이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='world', here=2, mm=True, attrib='사진 NASA(2010) · Public domain' + WC, shots=[('ge', CM + 'c10_iss2010.jpg', 1.0, 1.35, 0.1, -0.2)], lines=[
    ('그럼 섬만 만들면, 다 팔렸을까요?', None),
    ('바다 쪽으로 4km, 섬 300개로 세계지도를 그린 더 월드로 가 볼게요.', '바다 쪽으로 사 킬로미터, 섬 삼백 개로 세계지도를 그린 더 월드로 가 볼게요.')]),
  dict(chap=Q3, loc='world', attrib='사진 Imre Solt(2007) · CC BY-SA 3.0' + WC, shots=[('ge', CM + 'c02_world07a.jpg', 1.0, 1.25, 0.3, 0.0)], caption=dict(line=0, t1='2008', t2='섬은 다 생겼지만 금융위기'), lines=[
    ('섬은 2008년에 다 만들어졌어요. 그런데 그해 세계 금융위기가 터졌죠.', '섬은 이천팔년에 다 만들어졌어요. 그런데 그해 세계 금융위기가 터졌죠.')]),
  dict(chap=Q3, loc='world', attrib=PEX, shots=[('clip', '18073365', 1), ('clip', '18073366', 1)], lines=[
    ('지금도 섬 대부분은 이렇게 모래뿐이에요.', None),
    ('2025년 봄까지도 전기선이 깔리지 않아, 섬마다 발전기를 돌렸어요.', '이천이십오년 봄까지도 전기선이 깔리지 않아, 섬마다 발전기를 돌렸어요.')]),
  dict(chap=Q3, loc='world', attrib=MBA, shots=[('ge', MB + 'm2_world.jpg', 1.25, 1.0, 0.0, 0.0)], lines=[
    ('바닷가는 만들 수 있어도, 사람과 길은 한꺼번에 못 만드는 거예요.', None),
    ('이게 세 번째 답이에요.', None)]),
  # 반전
  dict(chap=Q4, loc='pja', here=3, mm=True, attrib=MBA, shots=[('ge', MB + 'm10_pja.jpg', 1.0, 1.3, 0.1, 0.0)], caption=dict(line=1, t1='약 110km', t2='새 섬이 늘릴 해안선'), lines=[
    ('그런데 두바이는, 2023년 또 하나의 야자수 섬을 다시 시작했어요.', '그런데 두바이는, 이천이십삼년 또 하나의 야자수 섬을 다시 시작했어요.'),
    ('팜 제벨알리, 해안선을 110km 늘리는 섬이에요.', '팜 제벨알리, 해안선을 백십 킬로미터 늘리는 섬이에요.')]),
  dict(chap=Q4, loc='palm', attrib=PEX, shots=[('clip', '31676960', 2)], caption=dict(line=0, t1='435채', t2='2024년 1천만 달러 넘게 팔린 집'), lines=[
    ('2024년 두바이에선 1천만 달러 넘는 집이 435채 팔렸어요. 세계 어느 도시보다 많았죠.', '이천이십사년 두바이에선 천만 달러 넘는 집이 사백삼십오 채 팔렸어요. 세계 어느 도시보다 많았죠.'),
    ('빈 섬이 있어도, 뭍과 이어진 바닷가는 아직 모자란 거예요.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='palm', attrib='사진 NASA(2016) · Public domain' + WC, shots=[('ge', CM + 'c17_iss2016.jpg', 1.0, 1.3, 0.0, 0.2)], lines=[
    ('다시 야자수 섬이에요.', None),
    ('사막 나라가 바다에 섬을 만든 건, 석유 대신 세계에 팔 바닷가가 필요했기 때문이에요.', None)]),
  dict(chap=Q5, loc='dubai', attrib=PEX, shots=[('clip', '5737392', 2)], lines=[
    ('우리도 바다를 메워 도시를 만들었어요. 인천 송도예요.', None),
    ('송도엔 어떤 바닷가가 남았는지, 나중에 따로 찾아가 볼게요.', None)]),
  dict(chap=Q5, loc='dubai', end=True, attrib=PEX, shots=[('clip', '8464868', 3)], lines=[
    ('다음 편은 도쿄. 도쿄 집은 왜 옆집과 50cm씩 떨어져 있을까요?', '다음 편은 도쿄. 도쿄 집은 왜 옆집과 오십 센티미터씩 떨어져 있을까요?')]),
]

S1 = [
  dict(tag='팜 주메이라', loc='palm', shots=[('clip', '19444055', 1)], lines=[
      ('두바이 야자수 섬은, 왜 야자수 모양일까요?', None, '야자수 모양')]),
  dict(tag='원래 바닷가', loc='jumeirah', shots=[('clip', '11849894', 2)], lines=[
      ('두바이의 원래 바닷가는 70km 남짓뿐이었어요.', '두바이의 원래 바닷가는 칠십 킬로미터 남짓뿐이었어요.', '70km')]),
  dict(tag='위성에서 본 섬', attrib=MBA, loc='palm', shots=[('ge', MB + 'm1_palm.jpg', 1.0, 1.4, 0.0, 0.0)], lines=[
      ('잎사귀 하나하나가 전부 바닷가가 되는 모양이죠.', None, '바닷가')]),
  dict(tag='+56km', loc='palm', shots=[('clip', '31676968', 2)], sticker=dict(line=0, delay=0.8, t1='섬 하나로', t2='해안선 +56km'), lines=[
      ('섬 하나가 해안선을 56km 늘렸어요.', '섬 하나가 해안선을 오십육 킬로미터 늘렸어요.', '56km')]),
  dict(tag='두바이', loc='dubai', end=True, shots=[('clip', '8396975', 3)], lines=[('그런데 왜 그렇게까지 바닷가가 필요했을까요? 본편에서 이어져요.', None, '본편')]),
]
S2 = [
  dict(tag='1960년대 두바이', attrib='사진 Noor Ali · Public domain', loc='creek', shots=[('ge', FITS + 'c06_alras60s.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('작은 포구 두바이는 한때 경제의 절반을 석유로 벌었어요.', None, '석유')]),
  dict(tag='석유 1% 미만', loc='dubai', shots=[('clip', '8359171', 2)], lines=[
      ('지금 석유는 두바이 경제의 1%도 안 돼요.', '지금 석유는 두바이 경제의 일 퍼센트도 안 돼요.', '1%')]),
  dict(tag='2002년 5월', loc='palm', shots=[('clip', '10518489', 2)], lines=[
      ('그래서 2002년, 외국인에게 바닷가 집을 팔기 시작했죠.', '그래서 이천이년, 외국인에게 바닷가 집을 팔기 시작했죠.', '외국인')]),
  dict(tag='야자수 섬', loc='palm', shots=[('clip', '31977028', 3)], sticker=dict(line=0, delay=0.8, t1='섬 =', t2='세계에 파는 바닷가'), lines=[
      ('섬은 석유 대신 세계에 파는 바닷가였어요.', None, '바닷가')]),
  dict(tag='두바이', loc='dubai', end=True, shots=[('clip', '8464868', 3)], lines=[('그럼 섬만 만들면 다 팔렸을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='더 월드', attrib='사진 NASA(2010) · Public domain', loc='world', shots=[('ge', FITS + 'c10_iss2010.jpg', 1.0, 1.3, 0.0, 0.0)], lines=[
      ('두바이 앞바다, 섬 300개로 그린 세계지도예요.', '두바이 앞바다, 섬 삼백 개로 그린 세계지도예요.', '300개')]),
  dict(tag='2008년', attrib='사진 Imre Solt · CC BY-SA 3.0', loc='world', shots=[('ge', FITS + 'c02_world07a.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('섬이 다 생긴 2008년, 금융위기가 터졌죠.', '섬이 다 생긴 이천팔년, 금융위기가 터졌죠.', '금융위기')]),
  dict(tag='지금의 더 월드', loc='world', shots=[('clip', '18073366', 1)], lines=[
      ('지금도 섬 대부분은 모래뿐, 전기선도 없었어요.', None, '모래뿐')]),
  dict(tag='팜 제벨알리', attrib=MBA, loc='pja', shots=[('ge', MB + 'm10_pja.jpg', 1.0, 1.35, 0.0, 0.0)], sticker=dict(line=0, delay=0.8, t1='그래도', t2='또 섬을 만든다'), lines=[
      ('그런데도 두바이는 새 야자수 섬을 또 짓고 있어요.', None, '또')]),
  dict(tag='두바이', loc='dubai', end=True, shots=[('clip', '19444055', 6)], lines=[('빈 섬을 두고 또 짓는 이유, 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['두바이', '팜 주메이라', '더 월드', '인공섬', '세계 도시 이야기', '도시의 비밀', '팜 제벨알리', '두바이 부동산', '아랍에미리트', '바다 매립',
        '송도', '도시이야기', '브동산']

SOURCES = [
    ('The B1M — 두바이의 원래 해안선 약 70km, 팜 주메이라가 해안선을 늘림', 'https://theb1m.com/video/dubais-15bn-palm-island-gamble'),
    ('Wikipedia(Palm Islands)·IFLScience — 팜 주메이라가 해안선 약 56km 추가', 'https://www.iflscience.com/the-palm-jumeirah-is-the-worlds-largest-archipelago-of-artificial-islands-72992'),
    ('Royal IHC — 팜 주메이라는 바다 쪽으로 약 5km, 폭 약 4.5km', 'https://www.royalihc.com/dredging/project-type/creating-palm-islands'),
    ('Wikipedia(Economy of Dubai) — 한때 GDP의 50%였던 석유가 지금 1% 미만', 'https://en.wikipedia.org/wiki/Economy_of_Dubai'),
    ('Oxford Business Group·Dawn(2003) — 2002년 5월 외국인 부동산 소유 허용, 같은 때 팜 섬 분양 시작', 'https://www.dawn.com/news/115702/property-boom-lures-foreigners-to-dubai'),
    ('Bayut — 더 월드는 해안에서 약 4km', 'https://bayut.com/area-guides/the-world-islands'),
    ('AGBI(2024.10) — 더 월드 섬 300개 대부분이 아직 개발되지 않음', 'https://agbi.com/real-estate/2024/10/kleindienst-world-islands-still-a-decade-away'),
    ('Wikipedia(The World) — 2025년 5월까지 전기 케이블 없이 섬마다 디젤 발전기', 'https://en.wikipedia.org/wiki/The_World_(archipelago)'),
    ('두바이 미디어오피스(2023.5.31) — 팜 제벨알리 새 마스터플랜, 해안선 약 110km·약 3만 5천 가구', 'https://www.mediaoffice.ae/en/news/2023/May/31-05/Mohammed-bin-Rashid-approves-new-futuristic-masterplan-for-Palm-Jebel-Ali'),
    ('Arabian Business — 2024년 1천만 달러 이상 주택 거래 435건, 세계 도시 중 최다', 'https://www.arabianbusiness.com/gcc/uae/dubais-world-islands-show-signs-of-revival-as-new-capital-pours-in-projects-advance'),
]
