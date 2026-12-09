# -*- coding: utf-8 -*-
"""바르셀로나 편(세계 도시 이야기 No.012) 사이트 글 + 네이버용 HTML + 이미지. 사용: python3 make_posts.py
사이트 글(평서문)은 영상의 질문 사슬을 따르고, 네이버용(해요체)은 한눈에 표 → 질문 다섯 개 → 숫자 → 걸어서 볼 곳 → 가는 법 → 영상 → 마무리로 순서·표현을 바꾼다.
공통 도구는 lib/post_common.py. 위성 사진(Mapbox)은 영상에만 쓰고 글에는 넣지 않는다."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'lib'))
from post_common import Post, load_script, PX, WC, MAPCAP, CHART, GRAY, h2, table
S = load_script(HERE); P = Post(S, 'barcelona-city-structure'); img = P.img
DATE, DATEL, TAG = '2026-12-10', '2026. 12. 10', '도시이야기 No.012'
TITLE = '바르셀로나 블록은 왜 모서리가 잘려 있을까 — 차를 위해 자른 모서리가 사람의 광장이 되는 도시'
NTITLE = '바르셀로나 에이샴플라 총정리 | 팔각형 블록 모서리가 잘린 이유, 슈퍼블록 광장 21곳'
PH = '/home/claude/media/photos_bc/cm/'

for k, (c, t) in dict(cover=('3143890', 8), grid=('3143824', 3), corner=('37277254', 4), oldtown=('28115463', 2), arch=('28115459', 4),
                      full=('3143825', 6), balcony=('19699325', 2), street=('29218982', 3), avenue=('28663640', 4), tourists=('1088376', 6),
                      night=('40445601', 12), pgracia=('20073241', 10), sagrada=('37181057', 6), beach=('10801859', 4)).items():
    P.photo(c, t, k)
for f, name in (('c01_wall1909.jpg', 'wall-1909'), ('c02_gate_drawing.jpg', 'gate-drawing'), ('c03_cerda_portrait.jpg', 'cerda'),
                ('c04b_plan_zoom.jpg', 'plan-1859'), ('c05_pgracia1902.jpg', 'pgracia-1902'), ('c06_balmes_train.jpg', 'balmes-train'),
                ('c07_balmes_station.jpg', 'balmes-station'), ('c08_consell_cent.jpg', 'consell-cent'), ('c10_santantoni.jpg', 'santantoni')):
    P.still(PH + f, name)
A = P.anims()
for key, name, o in (('chart-size', 'card', A['card'][0]), ('map-flight', 'flight', A['flight'][0]), ('map-walls', 'map', S.WALLS[2]),
                     ('chart-cerda', 'card', A['card'][1]), ('chart-superilla', 'card', A['card'][2]), ('chart-housing', 'card', A['card'][3]),
                     ('chart-seoul', 'card', A['card'][4]), ('map-route', 'recap', A['recap'][0])):
    P.render_last(name, o, key)

C_WALL = '1909년쯤 남은 성벽 · 사진 Juli Vintró i Casallachs · Public domain(AFCEC)' + WC
C_GATE = '옛 성문 탑을 그린 그림(1882~1929 복제) · Public domain' + WC
C_CERDA = '일데폰스 세르다 초상(1878) · 그림 Ramon Martí Alsina · Public domain' + WC
C_PLAN = '세르다의 확장 계획 지도 일부(1859) · Public domain(BnF)' + WC
C_PG = '그라시아 거리(1902) · 사진 Màrius Aguirre i Serrat-Calvó · Public domain(AFCEC)' + WC
C_TRAIN = '발메스 거리를 지나는 증기기차(1888~1910) · 사진 Màrius Aguirre i Serrat-Calvó · Public domain(AFCEC)' + WC
C_STATION = '발메스 거리의 기차역(1888~1910) · 사진 Màrius Aguirre i Serrat-Calvó · Public domain(AFCEC)' + WC
C_CONSELL = '콘셀 데 센트 녹색 거리(2023) · 사진 Cataleirxs · CC BY-SA 4.0' + WC
C_SANT = '산안토니 슈퍼블록(2023) · 사진 Cataleirxs · CC BY-SA 4.0' + WC
DESC = '하늘에서 보면 바르셀로나 에이샴플라의 블록은 모서리가 잘린 팔각형이다. 1854년까지 성벽에 갇혀 있던 도시는 성벽을 허물고 1859년 세르다 계획으로 113.3m 블록, 20m 길, 45도로 자른 모서리를 얻었다. 비어 있어야 할 안뜰이 채워지고 모서리를 차가 차지한 사연, 그 모서리를 광장으로 되돌리는 슈퍼블록, 관광 아파트 10,101곳 면허 종료까지 질문을 따라 정리했다.'

sections = f'''{img('cover', '하늘에서 내려다본 바르셀로나 에이샴플라의 팔각형 블록', '하늘에서 본 바르셀로나 에이샴플라 · ' + PX)}
<section><p class="lede">도쿄는 땅을 지키려고 건물을 갈아 끼우는 도시였다. 그렇다면 도시를 처음부터 자로 그어 설계한 곳은 어떤 모습일까. 하늘에서 바르셀로나를 보면 똑같은 블록이 끝없이 이어진다. 그런데 자세히 보면 블록마다 네 모서리가 비스듬히 잘려 있다. 바르셀로나 블록은 왜 모서리가 잘려 있을까?</p>
<p class="note">이 글은 브동산 '세계 도시 이야기 — 도시의 비밀' No.012(CITY-012-BARCELONA) 영상과 함께 만들었다. 질문 하나를 따라가며, 답이 다음 질문을 낳는 순서로 썼다.</p></section>

<section><h2>1. 모퉁이마다 비스듬한 벽</h2>
<p>에이샴플라의 길모퉁이에 서 보면 건물 벽이 모퉁이를 비스듬히 감싸고 있다. 네거리 하나가 작은 광장처럼 넓다. 이 모양은 우연이 아니라 150여 년 전 한 장의 계획에서 나왔다.</p>
{img('corner', '바르셀로나 에이샴플라의 비스듬히 잘린 길모퉁이', '모퉁이를 비스듬히 감싼 건물 · ' + PX)}
{img('grid', '바르셀로나 도심을 낮게 날며 본 블록들', '바르셀로나 도심 · ' + PX)}
</section>

<section><h2>2. 얼마나 큰 도시일까, 어디에 있을까</h2>
<p>바르셀로나시의 넓이는 101.4㎢로 서울(605㎢)의 약 6분의 1이다. 여기에 약 170만 명(INE 2024.11, 170만 2,547명)이 산다. 인천에서 직항으로 14시간쯤, 직선으로 약 9,600km 떨어진 스페인 카탈루냐의 지중해 도시다. 모서리가 왜 잘렸는지 알려면 먼저 성벽부터 봐야 한다.</p>
{img('chart-size', '바르셀로나시 101.4㎢, 서울의 약 6분의 1, 약 170만 명', '바르셀로나시 · ' + CHART + '(바르셀로나시 통계 · INE 2024.11)')}
{img('map-flight', '인천에서 바르셀로나로 가는 항로 개략도', '인천 → 바르셀로나(개략) · ' + MAPCAP)}
<p class="note">서울 비교는 브동산 계산(101.4 ÷ 605 ≈ 0.17). 직항 시간은 항공사 시간표 기준이며 바뀔 수 있다.</p>
</section>

<section><h2>3. 성벽 안에는 몇 명이 살았을까</h2>
<p>바르셀로나는 1854년까지 중세 성벽 안에 갇힌 도시였다. 지금의 고딕 지구, 좁은 골목이 그때의 흔적이다. 성벽 안 사람은 1802년 11만 5천 명에서 1850년 18만 7천 명으로 늘었다. 하수도도 물도 모자란 좁은 성벽 안에 사람만 늘어난 것이다. 결국 시민들의 요구로 1854년부터 1856년까지 성벽을 허물었다. 성벽 밖에는 넓은 들판이 남았다. 그렇다면 빈 들판에는 어떤 도시를 그렸을까?</p>
{img('oldtown', '바르셀로나 고딕 지구의 좁은 골목', '고딕 지구의 골목 · ' + PX)}
{img('gate-drawing', '옛 바르셀로나 성문 탑을 그린 그림', '옛 성문 탑 · ' + C_GATE)}
{img('map-walls', '옛 성벽 안 도시와 성벽 밖 들판 위치 개략도', '옛 성벽 안 도시와 에이샴플라(개략) · ' + MAPCAP)}
{img('wall-1909', '1909년쯤 바닷가에 남아 있던 바르셀로나 성벽', '바닷가에 남은 성벽 · ' + C_WALL)}
<p class="note">출처: 바르셀로나대학교 「The old city and the walls」, Wikipedia 「Cerdà Plan」.</p>
</section>

<section><h2>4. 숨은 비밀 — 자로 그은 도시 (1859)</h2>
<p>답을 그린 사람은 토목 기술자 일데폰스 세르다다. 1859년 왕령으로 승인된 그의 계획은 들판 전체에 같은 크기의 블록을 바둑판처럼 깔았다. 블록 한 변은 113.3m, 기본 길 너비는 20m다. 그리고 모든 블록의 모서리를 45도로 잘라 냈다.</p>
{img('cerda', '일데폰스 세르다의 초상화', '일데폰스 세르다 · ' + C_CERDA)}
{img('plan-1859', '1859년 세르다 확장 계획 지도의 바둑판 부분', '1859년 세르다 계획 · ' + C_PLAN)}
{img('chart-cerda', '블록 한 변 113.3m, 기본 길 너비 20m, 모서리 45도', '세르다가 그은 선 · ' + CHART + '(Wikipedia 「Cerdà Plan」 · Geography Fieldwork)')}
<p>모서리를 자른 까닭은 길 위의 탈것 때문이다. 네거리마다 마차와 기차가 쉽게 돌고 멀리까지 내다보이게 한 것이다. 실제로 이 블록들 사이로 증기기차가 지나다녔다. 잘린 모서리는 처음부터 탈것을 위한 자리였다.</p>
{img('balmes-train', '1900년 무렵 발메스 거리를 지나는 증기기차', '발메스 거리의 증기기차 · ' + C_TRAIN)}
{img('balmes-station', '1900년 무렵 발메스 거리의 기차역과 건물들', '발메스 거리의 기차역 · ' + C_STATION)}
{img('pgracia-1902', '1902년 그라시아 거리의 가로수길', '그라시아 거리(1902) · ' + C_PG)}
<p class="note">출처: 바르셀로나대학교 「The Cerdà Plan」, Wikipedia 「Cerdà Plan」, Geography Fieldwork 「The Eixample」.</p>
</section>

<section><h2>5. 숨은 비밀 — 비어 있어야 할 안뜰</h2>
<p>세르다는 블록의 두 면에만 건물을 짓고 가운데는 정원으로 비워 두려 했다. 햇빛과 바람이 모든 집에 들게 하려는 것이었다. 하지만 땅 주인들의 압력에 결국 네 면을 모두 짓게 됐고, 안뜰까지 건물로 채워진 곳이 많다. 하늘에서 보면 블록마다 꽉 차 있다. 그래서 시는 1987년부터 안뜰을 하나씩 되찾고 있다. 지금 공개된 안뜰 정원이 50곳쯤이다. 그런데 잘라 낸 모서리는 지금 누구 차지일까?</p>
{img('full', '하늘에서 본 바르셀로나 블록, 안뜰까지 건물로 찬 모습', '꽉 찬 블록 · ' + PX)}
{img('balcony', '바르셀로나 블록 안쪽의 발코니와 화분', '블록 안쪽 · ' + PX)}
<p class="note">출처: 바르셀로나시 BCN Metròpolis 「Petits paradisos」, Barcelona Bus Turístic 「Eixample Block Interiors」.</p>
</section>

<section><h2>6. 반전 — 모서리는 누구의 것일까</h2>
<p>기차가 사라진 자리를 차가 채웠다. 넓은 모서리는 차가 돌고, 서고, 세워 두는 곳이 됐다. 그러다 2016년 바르셀로나는 블록 몇 개를 묶어 차를 줄이는 슈퍼블록을 포블레노우에서 시작했고, 2018년 산안토니에서는 모서리 교차로가 벤치와 나무가 있는 광장이 됐다. 에이샴플라에는 2030년까지 녹색 거리 21개와 교차로 광장 21곳(한 곳 약 2,000㎡)을 만든다. 바로 잘라 낸 모서리들이 모인 자리다. 차가 돌라고 자른 모서리가 150여 년 만에 사람이 머무는 자리가 되는 것이다.</p>
{img('avenue', '차가 지나가는 바르셀로나의 넓은 네거리', '차가 지나는 네거리 · ' + PX)}
{img('santantoni', '나무와 벤치가 놓인 산안토니 슈퍼블록 교차로', '산안토니 슈퍼블록 · ' + C_SANT)}
{img('chart-superilla', '녹색 거리 21개, 교차로 광장 21곳, 2030년 완성 목표', '에이샴플라 슈퍼블록 계획 · ' + CHART + '(바르셀로나시 「Superilla Barcelona」)')}
{img('consell-cent', '나무와 벤치가 있는 콘셀 데 센트 녹색 거리', '콘셀 데 센트 녹색 거리 · ' + C_CONSELL)}
<p class="note">출처: WHO, 바르셀로나시 「Turning Barcelona into a big superblock」·Superilles.</p>
</section>

<section><h2>7. 반전 2 — 누가 이 도시에 살 수 있을까</h2>
<p>도시가 살기 좋아지면 그 도시엔 누가 살게 될까. 바르셀로나는 스페인에서 외국인 관광객이 가장 많이 찾는 도시다. 관광객에게 빌려주는 집이 늘면서 사는 사람의 집값이 올랐다. 콜보니 시장은 10년 새 월세가 68% 올랐다고 밝히고, 관광 아파트 10,101곳의 면허를 2028년 11월에 모두 끝내겠다고 했다.</p>
{img('tourists', '바르셀로나 람블라 거리의 관광객과 가게', '관광객이 많은 거리 · ' + PX)}
{img('chart-housing', '10년 새 월세 68% 상승, 관광 아파트 10,101곳, 2028년 11월 면허 종료', '바르셀로나의 집 문제 · ' + CHART + '(Reuters · Irish Times 2024.6.22)')}
</section>

<section><h2>8. 통찰 — 처음 그은 선을 고쳐 쓰는 도시</h2>
{img('map-route', '이 글에서 간 네 곳 개략도', '고딕 지구 → 그라시아 거리 → 발메스 거리 → 산안토니 · ' + MAPCAP)}
<div class="tbl-wrap"><table class="rule"><thead><tr><th>때</th><th>무슨 일이 있었나</th><th>모서리에 남긴 것</th></tr></thead><tbody>
<tr><td>1854~1856</td><td>성벽 철거</td><td>성벽 밖 빈 들판</td></tr>
<tr><td>1859</td><td>세르다 계획 승인</td><td>113.3m 블록, 45도로 자른 모서리</td></tr>
<tr><td>1888~1910</td><td>블록 사이 증기기차</td><td>탈것이 도는 자리</td></tr>
<tr><td>1987~</td><td>안뜰 되찾기</td><td>공개 안뜰 정원 약 50곳</td></tr>
<tr><td>2016·2018</td><td>포블레노우·산안토니 슈퍼블록</td><td>모서리가 광장으로</td></tr>
<tr><td>~2030</td><td>녹색 거리 21개·광장 21곳</td><td>사람이 머무는 네거리</td></tr>
</tbody></table></div>
<p>결국 바르셀로나 블록의 모서리는 마차와 기차가 돌라고 잘라 낸 자리였다. 그리고 150여 년 뒤 그 모서리는 사람이 머무는 광장이 되고 있다. 바르셀로나는 처음 그은 선을 버리지 않고 고쳐 쓰는 도시다.</p>
<p>서울은 어떨까. 서울시는 2025년 보도 약 85km를 고치고, 9곳을 걷기 좋은 길로 바꾼다. 우리 동네 길모퉁이는 지금 누구를 위한 자리일까?</p>
{img('chart-seoul', '서울 2025년 보도 약 85km 정비, 보행환경 개선 9곳', '한국 서울의 길 · ' + CHART + '(서울시 2025)')}
{img('night', '밤에 하늘에서 본 바르셀로나 바둑판', '밤의 에이샴플라 · ' + PX)}
<p class="note">다음 세계 도시 이야기 No.013은 미국의 뉴욕이다.</p>
</section>

<section><h2>참고한 자료</h2><ul class="src">
{P.src_list()}
</ul>
<p class="note">사진: Wikimedia Commons(AFCEC·BnF 소장 공개 도메인 기록사진, Ramon Martí Alsina 그림, Cataleirxs CC BY-SA 4.0), Pexels 영상 캡처(Pexels License). 지도: 브동산 자체 제작 개략도(© OpenStreetMap contributors · © Mapbox · Natural Earth).</p></section>'''
P.write_site(TITLE, DESC, TAG, DATEL, sections, 'cover')

NTAGS = '바르셀로나,스페인,에이샴플라,세르다계획,슈퍼블록,바둑판도시,도시계획,바르셀로나여행,관광아파트,세계도시이야기,도시의비밀,도시이야기,브동산'
nbody = f'''{img('cover', '하늘에서 본 바르셀로나 에이샴플라', '하늘에서 본 에이샴플라 · ' + PX, True)}

{h2('바르셀로나, 한눈에 보기')}
{table([('시 넓이', '101.4㎢ · 서울의 약 6분의 1'), ('인구', '약 170만 명(2024)'), ('성벽 철거', '1854~1856년'), ('세르다 계획', '1859년 · 블록 한 변 113.3m · 길 20m'), ('모서리', '모든 블록을 45도로 잘라 냄'), ('슈퍼블록', '2016년 포블레노우 → 녹색 거리 21개·광장 21곳(2030)')])}
{img('chart-size', '바르셀로나시 크기', CHART, True)}

{h2('질문 다섯 개로 보는 바르셀로나')}
<p><b>Q1. 바둑판 도시는 왜 생겼을까요?</b><br>1854년까지 바르셀로나는 성벽 안에 갇혀 있었어요. 성벽 안 인구가 1850년 18만 7천 명까지 늘자 1854~1856년 성벽을 허물었고, 빈 들판에 새 도시를 그려야 했죠.</p>
{img('wall-1909', '바닷가에 남은 성벽', C_WALL, True)}
<p><b>Q2. 누가, 어떻게 그렸나요?</b><br>토목 기술자 일데폰스 세르다가 1859년 계획을 냈어요. 한 변 113.3m 블록을 바둑판처럼 깔고, 기본 길 너비는 20m로 잡았어요.</p>
{img('plan-1859', '1859년 세르다 계획', C_PLAN, True)}
<p><b>Q3. 모서리는 왜 잘랐나요?</b><br>네거리에서 마차와 기차가 쉽게 돌고 멀리 보이게 하려고요. 실제로 블록 사이로 증기기차가 다녔어요.</p>
{img('balmes-train', '발메스 거리의 증기기차', C_TRAIN, True)}
<p><b>Q4. 블록 가운데는 뭐가 있나요?</b><br>원래는 두 면만 짓고 가운데를 정원으로 비울 계획이었어요. 그런데 네 면이 다 지어지고 안뜰까지 채워졌죠. 1987년부터 시가 안뜰을 되찾아, 지금 공개된 안뜰 정원이 50곳쯤이에요.</p>
{img('full', '꽉 찬 블록', PX, True)}
<p><b>Q5. 잘린 모서리는 지금 누구 차지인가요?</b><br>오랫동안 차 차지였어요. 그런데 2016년부터 슈퍼블록이 생기면서 교차로가 광장으로 바뀌고 있어요. 2030년까지 녹색 거리 21개, 교차로 광장 21곳을 만든대요.</p>
{img('santantoni', '산안토니 슈퍼블록', C_SANT, True)}
{img('chart-superilla', '에이샴플라 슈퍼블록 계획', CHART, True)}

{h2('숫자로 보는 바르셀로나')}
{table([('18만 7천 명', '1850년 성벽 안 인구'), ('113.3m · 20m', '블록 한 변 · 기본 길 너비'), ('45도', '잘라 낸 블록 모서리'), ('약 50곳', '공개된 블록 안뜰 정원'), ('약 2,000㎡', '교차로 광장 한 곳 넓이'), ('10,101곳', '2028년 11월 면허가 끝나는 관광 아파트'), ('68%', '10년 새 오른 월세(시장 발표)')])}
{img('chart-housing', '바르셀로나의 집 문제', CHART, True)}

{h2('바르셀로나에서 걸어서 볼 곳')}
<p><b>그라시아 거리</b> — 에이샴플라의 큰길이에요. 네거리마다 비스듬히 잘린 모퉁이를 직접 볼 수 있어요.</p>
{img('corner', '비스듬히 잘린 모퉁이', PX, True)}
<p><b>산안토니 시장 일대</b> — 슈퍼블록으로 바뀐 동네예요. 차가 다니던 교차로에 벤치와 나무가 놓였어요.</p>
{img('consell-cent', '콘셀 데 센트 녹색 거리', C_CONSELL, True)}
<p><b>고딕 지구</b> — 성벽 안 옛 도시의 좁은 골목이 남아 있어요. 바둑판과 비교해 걸어 보면 차이가 확 느껴져요.</p>
{img('oldtown', '고딕 지구의 골목', PX, True)}

{h2('한국에서 가는 법')}
{table([('비행', '인천 → 바르셀로나 직항 약 14시간(약 9,600km)'), ('공항', '바르셀로나 엘프라트(BCN)')])}
<p>항공 일정은 자주 바뀌어요. 출국 전에 항공사 일정을 꼭 다시 확인하세요.</p>

{h2('영상으로 보기')}
<p>기록사진과 지도로 질문을 따라가는 영상이에요.</p>
<p {GRAY}>[영상 넣는 자리] 유튜브 '바르셀로나 블록은 왜 모서리가 잘려 있을까' 본편 주소를 글쓰기 창 '링크' 버튼으로 붙여 영상 카드로 넣고, 이 회색 줄은 지워 주세요.</p>

{h2('마무리')}
<p>바르셀로나 블록의 모서리는 마차와 기차가 돌라고 잘라 낸 자리였어요. 150여 년 뒤 그 모서리가 사람이 머무는 광장이 되고 있죠. 서울도 2025년 보도 약 85km를 고치고 9곳을 걷기 좋은 길로 바꿔요. 우리 동네 길모퉁이는 누구를 위한 자리일까요?</p>
{img('chart-seoul', '한국 서울의 길', CHART, True)}
<p>연표와 지도, 사진 출처를 더 자세히 담은 글은 브동산 홈페이지에 있어요: <a href="{P.URL}">{P.URL}</a></p>
{img('night', '밤의 에이샴플라', PX, True)}'''
P.write_naver(NTITLE, NTAGS, 'cover-n.jpg (대표사진 = 하늘에서 본 에이샴플라 팔각형 블록, Pexels)', '세계 도시 이야기 No.012 · ' + DATEL,
              '세계 도시 이야기 — 도시의 비밀 No.012 (CITY-012-BARCELONA)',
              '하늘에서 보면 바르셀로나 블록은 모서리가 잘린 팔각형이에요. 1859년 세르다가 마차와 기차를 위해 잘라 낸 그 모서리가, 지금은 사람이 머무는 광장으로 바뀌고 있어요. 질문 다섯 개로 따라가 봤어요.', nbody)
P.cleanup()
