import os
# -*- coding: utf-8 -*-
"""브동산 세계 도시 이야기 No.011 도쿄 2편 — 새 형식(2026.12.18 Paul): 질문 하나를 들고 주택가 골목을 걷는다.
질문: 도쿄 집은 왜 옆집과 50cm씩 떨어져 있을까?
  답 1(스기나미 주택가): 일본 민법 234조 — 경계선에서 50cm 이상 띄워 짓는다, 이웃과 합쳐 약 1m 틈
  답 2(스미다 옛 동네): 1923년 관동대지진 때 도시 44%가 불탔다 — 50cm는 바람·햇빛, 불이 번지지 않게, 고칠 때 지나갈 자리
  답 3(신주쿠 도심): 불에 타지 않는 벽이면 경계에 붙여도 된다(건축기준법, 1989 최고재판소) — 50cm는 '나무집의 거리'
  반전: 그래도 불에 약한 나무집 밀집 동네가 약 6,500ha — 다시 지을 때마다 골목 중심에서 2m 물러나 길이 넓어진다(지난 편과 연결)
  처음 자리로: 그 틈 → 한국 민법 242조도 '반 미터'
"""
PH = '/home/claude/media/photos_tk/'
CM = PH + 'cm/'; FIT = PH + 'fit/'; FITS = PH + 'fits/'
MB = '/home/claude/media/mapbox_tk/'
MBA = '위성 © Mapbox © Maxar'
OSM = '© OpenStreetMap contributors · © Mapbox'
SELF = '브동산 자체 제작 개략도 · 실제 경계·축척과 다를 수 있음'
PEX = '영상 Pexels'
WC = ' (Wikimedia Commons)'
MM = (139.55, 35.60, 139.90, 35.78)
STOPS = [('suginami', '스기나미 주택가'), ('sumida', '스미다 옛 동네'), ('shinjuku', '신주쿠 도심')]
Q0 = '질문  도쿄 집은 왜 옆집과 50cm씩 떨어져 있을까'
Q1 = '답 1  법이 정한 50cm'
Q2 = '질문 2  왜 하필 50cm일까'
Q3 = '질문 3  도심 빌딩은 왜 딱 붙어 있을까'
Q4 = '반전  틈만으론 모자랐다'
Q5 = '다시 처음 자리'

EP = dict(
    voice='ko-KR-SunHiNeural', big_chap=True,
    question_key='50cm',
    story=['도쿄 집은 왜 옆집과 50cm씩 떨어져 있을까?',
           '→ 답 1: 일본 민법 234조 — 경계선에서 50cm 이상 띄워 짓는다, 이웃과 합쳐 약 1m 틈 → 그런데 왜 하필 50cm일까?',
           '→ 답 2: 1923년 관동대지진 때 도시 44%가 불탔다 — 50cm는 불이 번지지 않게, 바람·햇빛, 고칠 때 지나갈 자리 → 그럼 도심 빌딩은 왜 딱 붙어 있을까?',
           '→ 답 3: 불에 타지 않는 벽이면 경계에 붙여도 된다(1989 최고재판소) — 50cm는 나무집의 거리',
           '→ 반전: 불에 약한 나무집 동네가 아직 약 6,500ha — 다시 지을 때마다 골목 중심에서 2m 물러나 길이 넓어진다',
           '답: 50cm는 나무집끼리 불을 막고 서로 고쳐 살기 위한 거리 — 한국 민법 242조도 반 미터'],
    no=11, city='도쿄', country='일본', slug='tokyo', key='tk', series_id='CITY-011-TOKYO',
    title='도쿄 집은 왜 옆집과 50cm씩 떨어져 있을까', subtitle='도쿄 골목을 걸으며 찾은 세 겹의 답',
    yt_title='도쿄 집은 왜 옆집과 50cm씩 떨어져 있을까 | 도쿄(일본) · 세계 도시 이야기',
    title_options=['도쿄 집은 왜 옆집과 50cm씩 떨어져 있을까 (추천)', '집 사이 1m 틈의 비밀', '도쿄 빌딩은 붙어 있고 집은 떨어져 있는 이유',
                   '불에 탄 도시가 남긴 50cm', '우리 민법에도 있는 반 미터 규칙'],
    shorts={'S1': ('도쿄 집 사이', '1m 틈의 비밀'), 'S2': ('왜 하필', '50cm일까'), 'S3': ('빌딩은 붙고', '집은 떨어진 이유')},
    shorts_title={'S1': '도쿄 집 사이 1m 틈의 비밀 | 도쿄(일본) · 세계 도시 이야기',
                  'S2': '왜 하필 50cm일까, 불에 탄 도시가 남긴 거리 | 도쿄(일본) · 세계 도시 이야기',
                  'S3': '도쿄 빌딩은 붙어 있고 집은 떨어진 이유 | 도쿄(일본) · 세계 도시 이야기'},
    px='/home/claude/media/pexels_tk/', geo='/home/claude/brond/scripts/dosi/ep11b-tokyo/geo.json',
    work='/home/claude/work/ep11n/', center=(139.72, 35.69),
    stops=STOPS, minimap_bounds=MM, minimap_outline=[], minimap_layers=[], minimap_rivers=[],
    names={'LONG': 'tokyo-50cm-youtube', 'S1': 'tokyo-50cm-shorts-1', 'S2': 'tokyo-50cm-shorts-2', 'S3': 'tokyo-50cm-shorts-3'},
    credits_map='지도  © OpenStreetMap contributors · © Mapbox · Natural Earth',
    credits_ge='위성 화면  © Mapbox © Maxar · 영상  Pexels · 사진  Wikimedia Commons(1923년 기록사진)', ge_attrib=MBA,
    site_url='https://www.brandongsan.com/posts/tokyo-city-structure.html',
    photo_credits=['Pexels 영상(Pexels License)', '위성 사진 © Mapbox © Maxar',
                   '1923년 관동대지진 당시 기록사진(마루노우치 화재) · Public domain · Wikimedia Commons'],
    yt_intro='도쿄 주택가를 위에서 보면 집과 집 사이에 꼭 1m쯤 틈이 있어요. 땅값 비싼 도쿄에서 왜 이렇게 띄워 지을까요? 스기나미 주택가에서 스미다의 옛 동네, 신주쿠 도심까지 걸으며 답을 세 겹으로 찾아봤어요 — 법이 정한 50cm, 불에 탄 도시가 남긴 거리, 그리고 불에 타지 않는 벽.',
    shorts_desc={'S1': '도쿄 주택가 집 사이엔 약 1m 틈이 있어요. 일본 민법 234조가 집을 지을 때 경계선에서 50cm 이상 띄우라고 정해 두었거든요. 이웃도 50cm, 나도 50cm예요.\n출처: 일본 민법 234조, 에도가와구 안내',
                 'S2': '50cm는 불이 옆집으로 번지지 않게, 바람과 햇빛이 들게, 벽을 고칠 때 지나갈 자리를 남기는 거리예요(도쿄지방재판소 1992년 판결). 1923년 관동대지진 때 도쿄는 도시의 44%가 불탔어요.\n출처: 도쿄 레질리언스 본부, 도쿄지방재판소 1992.1.28 판결',
                 'S3': '도쿄 도심 빌딩은 옆 건물과 딱 붙어 있어요. 불이 잘 나는 지역에서 불에 타지 않는 벽으로 지으면 경계선에 붙여 지어도 된다고 건축기준법이 정했고, 1989년 최고재판소도 이런 건물엔 50cm 규칙이 적용되지 않는다고 판단했어요.\n출처: 일본 건축기준법, 최고재판소 1989.9.19 판결'},
    thumbs=dict(LONG=dict(img=CM + 'pxf_6971150.jpg', cx=0.5, lines=['도쿄 집은 왜', '옆집과', '떨어져 있을까'], sub='집과 집 사이 ', accent='50cm', credit='영상 Pexels'),
                LONG_B=dict(img=CM + 'c02_marunouchi1923.jpg', cx=0.5, lines=['불에 탄 도시가', '남긴', '거리'], sub='1923년 도시 ', accent='44% 불탐', credit='사진 1923년 · Public domain'),
                LONG_C=dict(img=CM + 'pxf_20391410.jpg', cx=0.5, lines=['빌딩은 붙고', '집은', '떨어진 이유'], sub='도쿄 골목 ', accent='1m 틈', credit='영상 Pexels'),
                S1=dict(kind='photo', img=CM + 'pxf_6971150.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='50cm', small='도쿄 집이 띄우는 거리'),
                S2=dict(kind='photo', img=FITS + 'c02_marunouchi1923.jpg', credit='사진 1923년 · Public domain', cx=0.5, cy=0.5, big='44%', small='1923년 불에 탄 도쿄'),
                S3=dict(kind='photo', img=CM + 'pxf_20391410.jpg', credit='영상 Pexels', cx=0.5, cy=0.5, big='0cm', small='도심 빌딩은 딱 붙인다')),
)

ARRIVE = ('anim', 'map', dict(bounds=(139.55, 35.60, 139.90, 35.78),
    markers=[dict(p='suginami', label='스기나미 주택가', at=0, d=0.2, color='brass', r=8, off=(1, -0.9), lcolor='brass', size=28),
             dict(p='sumida', label='스미다 옛 동네', at=1, color='brass', r=8, off=(1, -0.9), lcolor='brass', size=28),
             dict(p='shinjuku', label='신주쿠 도심', at=1, d=0.5, color='ink', r=7, off=(1, 0.9), lcolor='ink', size=26)],
    texts=[dict(s='도쿄만', p=(139.85, 35.62), at=0, size=26, color='soft', alpha=0.9)],
    side=dict(title=('도쿄 23구', 0), big=('세 동네', 0), sub=('주택가 → 옛 동네 → 도심', 0), sub2=('걸으며 찾는 50cm의 답', 1))))

LONG = [
  dict(chap=Q0, loc='suginami', title=True, attrib=PEX, shots=[('clip', '30226809', 2), ('clip', '6971150', 6)], lines=[
    ('도쿄 주택가를 위에서 보면, 집과 집 사이에 꼭 이런 틈이 있어요.', None),
    ('어른 한 명이 겨우 지나갈 만한 틈이죠.', None)]),
  dict(chap=Q0, loc='suginami', attrib=PEX, shots=[('clip', '37420657', 1)], caption=dict(line=0, t1='약 1m', t2='집과 집 사이 틈'), lines=[
    ('땅값 비싼 도쿄에서, 왜 이렇게 띄워 지을까요?', None)]),
  dict(chap=Q0, loc='tokyo', mm=True, attrib=MBA, shots=[('ge', MB + 'm1_wide.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
    ('답을 찾아 서쪽 주택가에서 시작해, 동쪽 옛 동네와 도심까지 걸어 볼게요.', None)]),
  # 답 1
  dict(chap=Q1, loc='suginami', here=0, mm=True, attrib=MBA, shots=[('ge', MB + 'm5_suginami.jpg', 1.3, 1.0, 0.1, -0.1)], lines=[
    ('먼저 도착한 곳은 스기나미, 단독주택이 빽빽한 동네예요.', None),
    ('위에서 보면 지붕마다 가는 틈이 나 있죠.', None)]),
  dict(chap=Q1, loc='suginami', attrib=PEX, shots=[('clip', '31387255', 2)], caption=dict(line=0, t1='50cm', t2='일본 민법 234조'), lines=[
    ('일본 민법은, 집을 지을 때 경계선에서 50cm 이상 띄우라고 정해 두었어요.', '일본 민법은, 집을 지을 때 경계선에서 오십 센티미터 이상 띄우라고 정해 두었어요.'),
    ('이웃도 50cm, 나도 50cm. 그래서 집 사이엔 1m쯤 틈이 생기는 거예요. 이게 첫 번째 답이에요.', '이웃도 오십 센티미터, 나도 오십 센티미터. 그래서 집 사이엔 일 미터쯤 틈이 생기는 거예요. 이게 첫 번째 답이에요.')]),
  # 질문 2 → 답 2
  dict(chap=Q2, loc='suginami', attrib=PEX, shots=[('clip', '37119283', 1)], lines=[
    ('그런데 왜 하필 50cm일까요?', '그런데 왜 하필 오십 센티미터일까요?'),
    ('이번엔 동쪽, 강 건너 옛 동네로 가 볼게요.', None)]),
  dict(chap=Q2, loc='sumida', here=1, mm=True, attrib=MBA, shots=[('ge', MB + 'm2_sumida.jpg', 1.0, 1.3, -0.1, 0.1)], lines=[
    ('여기 스미다는 나무로 지은 집이 다닥다닥 모여 있는 동네예요.', None)]),
  dict(chap=Q2, loc='sumida', attrib='1923년 관동대지진 당시 마루노우치 화재 · Public domain' + WC, shots=[('ge', FIT + 'c02_marunouchi1923.jpg', 1.0, 1.15, 0.0, 0.0)], caption=dict(line=0, t1='44%', t2='1923년 불에 탄 도쿄'), lines=[
    ('이유는 100년 전에 있어요. 1923년 관동대지진 때, 도쿄는 도시의 44%가 불에 탔어요.', '이유는 백 년 전에 있어요. 천구백이십삼년 관동대지진 때, 도쿄는 도시의 사십사 퍼센트가 불에 탔어요.'),
    ('나무집이 붙어 있으니, 불이 집에서 집으로 번진 거죠.', None)]),
  dict(chap=Q2, loc='sumida', attrib=PEX, shots=[('clip', '10545475', 2)], lines=[
    ('그래서 50cm는 불이 옆집으로 바로 옮겨붙지 않게, 바람과 햇빛이 들게,', '그래서 오십 센티미터는 불이 옆집으로 바로 옮겨붙지 않게, 바람과 햇빛이 들게,'),
    ('그리고 벽을 고칠 때 지나갈 자리를 남기는 거리예요. 이게 두 번째 답이에요.', None)]),
  # 질문 3 → 답 3
  dict(chap=Q3, loc='shinjuku', here=2, mm=True, attrib=PEX, shots=[('clip', '18413834', 1), ('clip', '20391410', 2)], lines=[
    ('그런데 도심으로 오면 이상해요.', None),
    ('신주쿠의 빌딩들은, 옆 건물과 딱 붙어 있거든요.', None)]),
  dict(chap=Q3, loc='shinjuku', attrib=PEX, shots=[('clip', '35611750', 2)], caption=dict(line=1, t1='1989', t2='최고재판소 판결'), lines=[
    ('답은 벽이에요. 불이 번지기 쉬운 지역에서 불에 타지 않는 벽으로 지으면, 경계선에 붙여 지어도 된다고 건축법이 정해 두었거든요.', None),
    ('1989년 최고재판소도, 이런 건물엔 50cm 규칙이 적용되지 않는다고 판단했어요.', '천구백팔십구년 최고재판소도, 이런 건물엔 오십 센티미터 규칙이 적용되지 않는다고 판단했어요.')]),
  dict(chap=Q3, loc='shinjuku', attrib=PEX, shots=[('clip', '35462656', 3)], lines=[
    ('그러니까 50cm는, 불에 약한 나무집의 거리였던 거예요. 이게 세 번째 답이에요.', '그러니까 오십 센티미터는, 불에 약한 나무집의 거리였던 거예요. 이게 세 번째 답이에요.')]),
  # 반전
  dict(chap=Q4, loc='tokyo', attrib=PEX, shots=[('clip', '6637691', 6)], caption=dict(line=0, t1='약 6,500ha', t2='불에 약한 나무집 밀집 지역'), lines=[
    ('그런데 도쿄엔 지금도 불에 약한 나무집 밀집 동네가 약 6,500ha 남아 있어요.', '그런데 도쿄엔 지금도 불에 약한 나무집 밀집 동네가 약 육천오백 헥타르 남아 있어요.'),
    ('여의도의 20배가 넘는 넓이예요. 50cm 틈만으론 모자란 거죠.', '여의도의 스무 배가 넘는 넓이예요. 오십 센티미터 틈만으론 모자란 거죠.')]),
  dict(chap=Q4, loc='suginami', attrib=PEX, shots=[('clip', '31025079', 2)], caption=dict(line=1, t1='2m', t2='골목 중심에서 물러나는 거리'), lines=[
    ('그래서 도쿄는 집을 다시 지을 때마다 골목을 넓혀요.', None),
    ('폭 4m가 안 되는 골목에선, 길 가운데서 2m씩 물러나 지어야 하거든요.', '폭 사 미터가 안 되는 골목에선, 길 가운데서 이 미터씩 물러나 지어야 하거든요.'),
    ('도쿄 사람들이 집을 자주 다시 짓는 이유, 지난 편 이야기와도 이어지죠.', None)]),
  # 처음 자리로
  dict(chap=Q5, loc='suginami', attrib=PEX, shots=[('clip', '17506766', 3)], lines=[
    ('다시 처음 그 틈이에요.', None),
    ('50cm는 나무집끼리 불을 막고, 서로 고쳐 가며 살기 위한 거리였어요.', '오십 센티미터는 나무집끼리 불을 막고, 서로 고쳐 가며 살기 위한 거리였어요.')]),
  dict(chap=Q5, loc='tokyo', attrib=PEX, note='한국 민법 제242조', shots=[('clip', '6613462', 4)], lines=[
    ('그런데 우리 민법에도 똑같은 조항이 있어요. 경계에서 반 미터를 띄우라는 242조예요.', '그런데 우리 민법에도 똑같은 조항이 있어요. 경계에서 반 미터를 띄우라는 이백사십이조예요.'),
    ('우리 동네 주택 사이 그 틈도, 같은 규칙에서 나온 거예요.', None)]),
  dict(chap=Q5, loc='tokyo', end=True, attrib=PEX, shots=[('clip', '7197891', 3)], lines=[
    ('다음 편은 바르셀로나. 바르셀로나 블록은 왜 모서리가 잘려 있을까요?', None)]),
]

S1 = [
  dict(tag='도쿄 주택가', loc='suginami', shots=[('clip', '30226809', 2)], lines=[
      ('도쿄 집 사이엔 꼭 1m쯤 틈이 있어요.', '도쿄 집 사이엔 꼭 일 미터쯤 틈이 있어요.', '1m')]),
  dict(tag='골목', loc='suginami', shots=[('clip', '37420657', 1)], lines=[
      ('땅값 비싼 도쿄에서, 왜 띄워 지을까요?', None, '띄워')]),
  dict(tag='일본 민법 234조', loc='suginami', shots=[('clip', '31387255', 2)], lines=[
      ('일본 민법이 경계선에서 50cm 이상 띄우라고 정했거든요.', '일본 민법이 경계선에서 오십 센티미터 이상 띄우라고 정했거든요.', '50cm')]),
  dict(tag='50cm + 50cm', loc='suginami', shots=[('clip', '6971150', 6)], sticker=dict(line=0, delay=0.8, t1='이웃 50cm', t2='+ 나 50cm'), lines=[
      ('이웃도 50cm, 나도 50cm라 1m가 되는 거죠.', '이웃도 오십 센티미터, 나도 오십 센티미터라 일 미터가 되는 거죠.', '1m')]),
  dict(tag='도쿄', loc='tokyo', end=True, shots=[('clip', '18413834', 1)], lines=[('그런데 왜 하필 50cm일까요? 본편에서 이어져요.', '그런데 왜 하필 오십 센티미터일까요? 본편에서 이어져요.', '본편')]),
]
S2 = [
  dict(tag='1923년 관동대지진', attrib='사진 1923년 · Public domain', loc='sumida', shots=[('ge', FITS + 'c02_marunouchi1923.jpg', 1.0, 1.25, 0.0, 0.0)], lines=[
      ('1923년 관동대지진 때, 도쿄는 도시의 44%가 불탔어요.', '천구백이십삼년 관동대지진 때, 도쿄는 도시의 사십사 퍼센트가 불탔어요.', '44%')]),
  dict(tag='나무집 동네', attrib=MBA, loc='sumida', shots=[('ge', MB + 'm2_sumida.jpg', 1.0, 1.35, 0.0, 0.0)], lines=[
      ('나무집이 붙어 있으니, 불이 집에서 집으로 번졌죠.', None, '번졌죠')]),
  dict(tag='50cm의 이유', loc='sumida', shots=[('clip', '10545475', 2)], lines=[
      ('그래서 50cm는 불이 번지지 않게 띄우는 거리예요.', '그래서 오십 센티미터는 불이 번지지 않게 띄우는 거리예요.', '50cm')]),
  dict(tag='고칠 자리', loc='suginami', shots=[('clip', '31025079', 2)], sticker=dict(line=0, delay=0.8, t1='바람 · 햇빛', t2='고칠 때 지나갈 자리'), lines=[
      ('바람과 햇빛, 벽을 고칠 때 지나갈 자리까지 남기죠.', None, '자리')]),
  dict(tag='도쿄', loc='tokyo', end=True, shots=[('clip', '7197891', 3)], lines=[('그럼 도심 빌딩은 왜 딱 붙어 있을까요? 본편에서 이어져요.', None, '본편')]),
]
S3 = [
  dict(tag='신주쿠', loc='shinjuku', shots=[('clip', '20391410', 2)], lines=[
      ('도쿄 도심 빌딩은 옆 건물과 딱 붙어 있어요.', None, '딱 붙어')]),
  dict(tag='불에 타지 않는 벽', loc='shinjuku', shots=[('clip', '35611750', 2)], lines=[
      ('불에 타지 않는 벽이면, 경계에 붙여 지어도 되거든요.', None, '붙여')]),
  dict(tag='1989년 최고재판소', loc='shinjuku', shots=[('clip', '35462656', 3)], sticker=dict(line=0, delay=0.8, t1='50cm는', t2='나무집의 거리'), lines=[
      ('결국 50cm는 불에 약한 나무집의 거리였어요.', '결국 오십 센티미터는 불에 약한 나무집의 거리였어요.', '나무집')]),
  dict(tag='한국 민법 242조', loc='tokyo', shots=[('clip', '6613462', 4)], lines=[
      ('우리 민법에도 반 미터를 띄우라는 조항이 있어요.', None, '반 미터')]),
  dict(tag='도쿄', loc='tokyo', end=True, shots=[('clip', '30226809', 8)], lines=[('틈만으론 모자랐던 이유, 본편에서 이어져요.', None, '본편')]),
]

TAGS = ['도쿄', '일본 주택', '도쿄 골목', '세계 도시 이야기', '도시의 비밀', '민법 234조', '관동대지진', '건축기준법', '세트백', '목조주택',
        '민법 242조', '도시이야기', '브동산']

SOURCES = [
    ('일본 민법 제234조(위키북스 조문) — 건물은 경계선에서 50cm 이상 거리를 둔다 / 최고재판소 1989.9.19 판결: 건축기준법 65조 건물엔 234조 1항이 적용되지 않음', 'https://ja.wikibooks.org/wiki/%E6%B0%91%E6%B3%95%E7%AC%AC234%E6%9D%A1'),
    ('에도가와구 안내 — 50cm 원칙, 외벽이 내화구조이고 방화·준방화지역이면 경계에 붙여도 됨', 'https://www.city.edogawa.tokyo.jp/e021/kurashi/sumai/sumai_tebiki/kinrin/8_3.html'),
    ('도쿄지방재판소 1992.1.28 판결(법률사무소 정리) — 234조의 취지: 통풍·위생, 화재 번짐 방지, 짓고 고칠 때 지나갈 빈터', 'https://www.anamachigroup.com/トラブル解決/不動産-借地借家トラブル/隣地が境界ギリギリに建築するのを止められませんか/'),
    ('도쿄 레질리언스 본부 「관동대지진」 — 1923년 불탄 면적 3,465ha(도시의 44%)', 'https://tokyo-resilience.metro.tokyo.lg.jp/en/kanto-daishinsai/'),
    ('도쿄도 방재도시만들기 추진계획 — 정비지역 약 6,900ha → 약 6,500ha로 조정(목조주택 밀집지역)', 'https://www.funenka.metro.tokyo.lg.jp/2024/03/bosai4_all_v2.pdf'),
    ('오타구 안내 — 폭 4m 미만 2항 도로에 집을 지을 땐 도로 중심에서 2m 후퇴', 'https://www.city.ota.tokyo.jp/seikatsu/sumaimachinami/kenchiku/k_douro/douro.html'),
    ('한국 민법 제242조 — 건물을 축조함에는 특별한 관습이 없으면 경계로부터 반미터 이상의 거리를 두어야 함', 'https://www.law.go.kr/법령/민법'),
    ('여의도 면적 약 2.9㎢ 기준 비교는 브동산 계산(6,500ha ÷ 290ha ≈ 22배)', 'https://www.ydp.go.kr'),
]
