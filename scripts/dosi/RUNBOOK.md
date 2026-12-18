# 도시이야기 한 편 만들기 — 런북

> **2026.12.18 Paul 새 형식(맨 앞, 아래 모든 구조 규칙보다 우선)**: 질문 하나를 들고 한 동네를 걷는다 — 답 세 겹 → 반전 → 처음 자리로(한국 비교). 기준 예 `ep8b-kowloon/script.py`, 기획·라인업 `../../docs/city-question-plan.md`. 엔진 추가: `EP["big_chap"]`(위 띠 질문 크게), 장면 `mm=True`(장 카드 없이 미니맵), `ceiling=dict(y, t, line)`(사진 위 높이 선), 지도 `planes=[dict(g, at, span, repeat, size)]`(선 따라 움직이는 비행기). 장 번호 카드(`chapter`)·`overlay` 면적 비교·`flight` 항로·`series` 세계지도는 쓰지 않는다.
 (2026.12.1 개정: 세계 도시 이야기 — 도시의 비밀, 라스베이거스 편 기준)

> **2026.12.1 Paul 개선 지시 — 이야기가 이어지게(질문 사슬) + 여성 목소리. 라스베이거스를 이 방식으로 다시 만들었고 구룡성채부터 계속 적용(아래 규칙보다 우선).**
> Paul: "각 파트별로 내용이 이어지지 않아 스토리가 없다. 영상미는 좋은데 '이 이야기가 왜 나오지?' 싶다." 원인은 장소 순서(여행 6곳)로 짜고 그 위에 이야기를 얹은 것.
> 1. **한 편 = 질문 하나.** 제목 질문을 처음(훅)·중간(부분 답)·끝(완전한 답)에 다시 꺼낸다. `EP['question_key']`(열쇠말)가 나레이션에 3번 이상.
> 2. **'왜' 사다리로 짠다.** 지금의 이상한 모습 → 왜? → 그 답이 다음 질문을 낳게. **대본을 쓰기 전에 `EP['story']`(질문 사슬 3~8줄)를 먼저 쓰고**, 장소·화면은 그 사슬에 맞춰 고른다(장소 순서가 이야기를 정하지 않게).
> 3. **장면 첫 줄은 앞과 잇는 말로**(그런데·그래서·하지만·답은·그 ○○…). "첫 번째는·두 번째는·마지막은" 같은 나열 금지. 장이 바뀌는 곳은 앞 장 마지막 줄을 질문(?)으로 끝내 다음 장을 연다.
> 4. **장 제목 카드는 그 장이 푸는 질문으로**(`chapter='3 / 6  카지노는 왜 시 밖에 섰을까'`, 반전은 `'반전  잔디는 왜 불법이 될까'`). 6장 미만 여행이면 번호를 맞춰 쓴다.
> 5. **질문에 쓰이는 사실만 넣는다.** 면적 비교·항로·지형도 질문을 키우는 문장으로(예: '태평양을 건너 내려앉는 곳은 사막 한가운데'). 쓰이지 않는 사실(예: CES 853곳)은 뺀다. **뒤에서 쓸 사실은 앞에서 한 번 깔아 둔다**(지형 장면에서 '골짜기 땅은 대부분 정부 땅' → 6장에서 '처음에 본 정부 땅' 회수).
> 6. **마무리는 '이제 처음 질문으로 돌아가 볼게요' → 다녀온 곳 다시 보기 → 제목 질문의 완전한 답 → 한국 비교 → 질문 → 다음 편을 이번 편과 이어서 예고**(예: 라스베이거스 '규칙이 만든 도시' → 다음은 '그 반대, 규칙이 없던 동네 구룡성채').
> 7. **렌더 전에 `python3 lib/story_check.py ../epN-<도시>`** — 나레이션만 이은 라디오 대본(`<work>/story_LONG.txt`)을 뽑고, 장 연결·나열식 시작·열쇠말 횟수·질문 사슬을 점검한다. '실패'가 있으면 고친 뒤 렌더. 라디오 대본은 직접 한 번 읽어 영상 없이도 이야기가 되는지 본다. README 맨 위에 질문 사슬(`EP['story']`)을 그대로 싣는다.
> 8. **목소리: 여성 선희(`ko-KR-SunHiNeural`) — 본편 +10%, 쇼츠 +15%**(인준 +15%와 거의 같은 빠르기). `lib/dosi_tts.py`가 No.007부터 기본으로 쓰고 `EP['voice']`로 바꿀 수 있다(No.006까지는 인준). 화면 끝 출처·설명란의 '내레이션 AI 음성(선희)'은 자동.
> 9. 쇼츠 3편도 같은 원칙(한 질문 → 이유 → 답 → '본편에서 이어져요').
> 기준 예: `ep7-las-vegas/script.py`(다시 만든 판, 2026.12.1). 처음 판은 `/home/claude/work/ep7/script_v1.py`에 남겨 둠(저장소 밖).
> 첫 적용 회차: `ep8-kowloon/`(No.008 구룡성채, 2026.12.2 예약 회차) — 질문 사슬 7줄, 라디오 대본 점검 통과, 본편 5:29.
> - **구글 어스 캡처가 안 되는 날**(Chrome 화면 캡처 시간 초과)은 Mapbox Static 위성(satellite-v9, `© Mapbox © Maxar` 상시 표기)으로 대신한다. 토큰·받은 위성 그림은 저장소에 넣지 않는다. 표지·썸네일에는 쓰지 않는다.
> - **항구 도시 확대 지도**: `('anim', 'map', dict(..., city_land=True))`이면 `geo['land_city']`(시내 해안선)로 바다·육지를 칠하고 오른쪽 설명 자리를 어둡게 누른다. 쇼츠 미니맵도 `land_city`가 있으면 그것을 쓴다(구룡성채 편 `geo_prep.py`: Mapbox Streets v8 물 레이어 → 육지).
> - **세로 사진·작은 옛 사진**은 `ep8-kowloon/fit_prep.py`로 흐린 배경 위에 화면 비율로 놓은 판(`fit/` 본편, `fits/` 쇼츠)을 만들어 쓴다(작업 폴더에만).
> - **한자 이름 저작자**(예: 姒姓賢寧)는 영상·카드뉴스 글꼴에 없어 네모로 깨진다 — 화면 출처 줄에는 'CC0 · 2025년'처럼 쓰고, 이름은 설명란·credits_log·카드뉴스 캡션 텍스트에 적는다.
> - **Wikimedia 원본 주소(upload.wikimedia.org/…/파일)는 429로 막힌다** — `thumb.wikimedia.org/wikipedia/commons/thumb/<h0>/<h0h1>/<파일>/<폭>px-<파일>`(폭은 500·960·1280·1920 같은 표준값)로 받는다.

> **2026.12.1 Paul 승인: No.007 라스베이거스부터 「세계 도시 이야기 — 도시의 비밀」 작업지시서 기준(기준 예 `ep7-las-vegas/`, 통합 기획안 https://claude.ai/artifact/68Yv75kePfjUSUisRJyAgb).**
> - **정체성**: 편 번호 `CITY-NNN-<도시>`(예 CITY-007-LASVEGAS), 글 태그는 그대로 `도시이야기 No.00N`. `EP['series_id']`를 넣으면 제목 카드·썸네일·쇼츠 표기가 '세계 도시 이야기 No.00N'이 된다.
> - **본편 6단 구조(4:45~5:30)**: Hook(0:00~0:15, 가장 강한 실사 + 믿기 어려운 사실 + 질문) → 배경(~0:45: 서울과 면적 비교 8초·인천 항로·지형→미니맵, 우리 방식 그대로) → 탄생(~1:40) → 숨겨진 비밀(~3:00) → 반전(~4:20) → 시사점(~5:00: 다녀온 곳 다시 보기 → 한 줄 통찰 → 한국 도시와 비교 → 생각할 질문) → 세계지도 여정(`series`, 제목 '브동산 세계 도시 이야기', 다음 편 예고). 30~45초마다 새 질문. 장소는 '지금 여기' 미니맵 6곳 안팎.
> - **역사 장면은 기록사진만**(Paul 2026.12.1: AI 재현 쓰지 않음). 미국은 NARA·의회도서관(Public domain), Wikimedia Commons 'Category:<도시> in the 1900s' 같은 연대 분류·'Satellite pictures of <도시>'(NASA SVS 위성 타임랩스, PD)를 먼저 본다. Commons 원본은 `upload.wikimedia.org`가 429로 막히면 `thumb.wikimedia.org/.../<폭>px-<이름>`(tif는 `lossy-page1-<폭>px-<이름>.jpg`), 영상은 `transcoded/.../<이름>.1080p.vp9.webm`.
> - **같은 사진·영상은 한 편 안에서 되풀이하지 않는다**(작업지시서). 쇼츠는 본편 화면을 다시 써도 된다.
> - **쇼츠 3편(S1·S2·S3, 각 30~60초, 혼자 봐도 이해되게)**: A 가장 충격적인 특징 / B 그 특징이 생긴 숨은 이유 / C 반전·통계·한국과 비교. 각 편 끝은 '본편에서 이어져요'. 제목은 질문을 앞에, `<질문> | <도시>(<나라>) · 세계 도시 이야기`.
> - **제목 5안**(`EP['title_options']`, 하나를 고르고 나머지는 쇼츠·네이버·카드뉴스 제목에 돌려 씀), **본편 썸네일 3안**(`EP['thumbs']`의 LONG·LONG_B·LONG_C → `-thumbnail.jpg`·`-B`·`-C`, 실사만·구글 어스 금지, README에 추천 1안).
> - **카드뉴스 8장**(Paul 2026.12.1): 표지 → 숫자 → 이유 3장(`reasons`, 사진 두 장 `pair`) → 도시의 비밀 2장(`features`) → 통찰·한국 질문 + 본편(`end`의 `head`·`q`). 설정에 `skip=['three', 'scenes']`.
> - **research.md**(편 폴더): 작업지시서 3.2의 100점 표(호기심 25·시각 충격 20·5분 서사 20·검색·SNS 15·브동산 전문성 10·자료 신뢰성 10)로 채점 + 사실마다 출처·기준일. 75점 미만이거나 자료·저작권이 막히면 미루고 다음 도시를 먼저 만든다.
> - **도시 순서(No.8~)**: 구룡성채 → 싱가포르 → 두바이 → 도쿄 → 바르셀로나 → 뉴욕 → 모나코 → 자카르타 → 디트로이트 → 쿠버페디 → 베네치아 → 선전 → 빈 → 암스테르담 → 파리 → 칸바시 → 헬싱키 → 뭄바이 → 로테르담 → 라파스 → 코펜하겐 → 이스탄불 → 카이로 → 로스앤젤레스 → 메데인 → 송도. 제작 주기: 하루 1편, 새벽 2시(베트남 시간), Paul과의 브동산 대화 안에서.
> - **드라이브 폴더**: `브동산 도시이야기\NN 도시명 (CITY-NNN-<도시>)\` 안에 `00_README.txt`(올릴 순서·제목·추천 썸네일·교차링크), `01_Research\`(research.md·credits_log.csv), `07_Full_Video\`(본편 원본 mp4 + 설명란), `08_Shorts\`(쇼츠 3 + 썸네일 + 설명란), `09_Blog\`(네이버 원고 html), `10_Thumbnail\`(본편 썸네일 3안), `11_Cardnews\`(01~08.png + 캡션), `12_Performance\`(업로드주소.txt, 24시간·7일·30일 성과). 작업지시서의 02~06(기획·대본·스토리보드·소스·그래픽)은 저장소 `scripts/dosi/epN-<도시>/`.
> - **구글 어스 캡처에 마우스 커서가 찍히지 않게**(2026.12.1 라스베이거스 편에서 10장 모두 커서가 찍혀 본편 8장면·쇼츠·글 사진을 다시 만듦): 캡처 전에 마우스를 잘라낼 위 툴바 쪽으로 옮기고, 캡처를 모은 뒤 `python3 lib/ge_decursor.py /home/claude/media/gearth_<key>`를 한 번 돌린다(커서를 찾아 이웃 조각으로 덮음, 원본은 `_orig`에 보관, 커서 없으면 그대로).
> - **쇼츠 미니맵**은 `EP['minimap_layers']`(황동으로 칠할 시 경계)·`EP['minimap_rivers']`(파란 선)를 읽는다. 본편용 `minimap_outline`만 넣으면 쇼츠 미니맵이 빈 회색 상자가 되니 둘 다 넣는다(예 `ep7-las-vegas`: `minimap_layers=['lv']`, `minimap_rivers=['lvwash']`). 해시태그는 `make_meta.py`가 띄어쓰기를 빼서 만든다.
> - 코드: `dosi_tts.py`(S3, 여성 선희 기본 — 위 상자 8), `story_check.py`(렌더 전 이야기 점검), `thumbs.py`(LONG_B·C·S3, `img` 사진 썸네일), `make_meta.py`(쇼츠 3편, NASA 영상 출처), `render_long.py`(series_id 표기), `dosi_gfx.anim_recap`(`layers` — 내륙 도시 시가지·호수 윤곽), `cardnews/city.py`(`skip`·`end.head/q/ph`).

> (아래는 2026.11.29 바쿠 편 기준 — 표현 방식은 그대로 유효)

> **2026.11.29 Paul 새 구성(바쿠부터, 기준 예 `ep5-baku/`): '가 보기 힘든 도시를 대신 여행하는' 흐름.** 본편은 **항상 5분 안팎**.
> ① 나라 이름을 썸네일·첫 화면에 쓴다(`EP['country']` — `thumbs.py`·`render_long.py`·`render_shorts.py`가 자동 표기).
> ② 오프닝 훅(구글 어스 우주 → 바다·땅 → 도시, 질문 하나) → ③ 서울과 면적 비교(8초) → ④ 인천→도시 항로 애니메이션(10초, `flight`에 `via=[경유지]`) → ⑤ 지형 지도(15초, `map`에 `shrink=dict(bounds=EP['minimap_bounds'], rect=(1480,22,400,262))`로 끝에 미니맵 자리로 줄어듦)
> → ⑥ **주거축 변천 순서대로 여행 6~7곳**: 장면마다 `here=<번호>`를 단다. 각 장소의 첫 장면(`chapter` 있는 장면)에서만 오른쪽 위 '지금 여기' 미니맵(지나온 곳 회색 점·점선, 지금 황동 점)이 0.3초에 떴다가 3.6초에 사라진다(2026.11.29 Paul: 계속 떠 있지 않게)(`EP['stops']=[(장소키, 이름)...]`, 먼 곳은 `EP['minimap_far']={번호: 범위}`). 곳마다 구글 어스 3D → 드론 영상 → 사진(사람·집·거리, Pexels 사진·Commons 옛 사진)을 차례로.
> → ⑦ 마무리 직전 `('anim', 'recap', dict(bounds=..., stops=..., far=[먼 곳 번호]))` 장면(5초 안팎)으로 다녀온 곳을 지도에 1→N 순서로 다시 이어 보여 주고 → 마무리 질문(예: '석유가 끝나면 바쿠는?', `end` 없이 클립 장면) → ⑧ **시리즈 여정 장면(맨 끝, `end=True`, 2026.11.29 Paul: 모든 편 공통)** `('anim', 'series', SERIES)`: 세계지도에 1편부터 이번 편까지 순서대로 황동 선이 이어지고 편마다 유튜브 썸네일(저장소 `scripts/dosi/series/ep<N>.jpg`, 가로 640px — **이번 편 썸네일을 만든 뒤 이 폴더에 추가하고 커밋**)과 'No.N 도시'가 뜬 뒤, 다음 편 도시까지 점선 + 'No.N · 다음 편' 카드. 나레이션 2줄('브동산 도시이야기는 호치민에서 시작해 … ○○까지 왔어요.' / '다음 도시는 …, ○○예요.'). 이어서 기존 브동산 엔드카드·출처가 그대로 나온다. 태평양을 건너는 구간은 도착하는 편(또는 `next`)에 `wrap=True`(동쪽으로 가면 오른쪽 끝으로 나가 왼쪽에서 들어오고, 서쪽이면 반대). 편이 늘면 썸네일이 겹치니 `off=(dx, dy)`·`bounds`·`tw`(썸네일 폭, 기본 210)를 조정하고 마지막 프레임을 꼭 눈으로 확인한다. 다음 편이 정해지지 않았으면 `next=dict(no=N, name='다음 도시', country='곧 이어집니다')`(좌표 없이 → 화면 아래 가운데 카드). 기준 예 `ep5-baku/script.py`의 `SERIES`. **표·숫자 개요 장면(`numbers`)은 넣지 않는다**(이탈 지점). 숫자는 장면 위 금색 캡션(`caption`)으로만.
> 내륙 분지 도시(카트만두 편, 2026.11.30): 지형 지도 `map`에 `raster=(음영 png, (서, 남, 동, 북), 불투명도)`로 Copernicus DEM 지형 음영을 깔 수 있다(`ep6-kathmandu/geo_prep.py` 끝, DEM은 `copernicus-dem-30m` S3에서 셸로 받음). 바다가 없는 도시는 `EP['minimap_outline']=['시 경계', '강']`으로 '지금 여기' 미니맵에 윤곽을 그린다. 면적 비교에서 비교 영역이 작으면 `compare_label_at`으로 이름표 자리를 직접 준다. Wikimedia Commons 사진은 `upload.wikimedia.org`가 막히면 `thumb.wikimedia.org/wikipedia/commons/thumb/<a>/<ab>/<이름>/<폭>px-<이름>`(폭은 960·1280·1920 같은 표준 단계)으로 받는다.
> 시내 해안선이 Natural Earth로 거칠면 OSM `natural=coastline`(Overpass, Chrome에서 받기)으로 `geo['land_city']`를 만들면 미니맵이 그걸 쓴다(`ep5-baku/geo_prep.py`).


> **2026.11.28 Paul 새 기준(브라질리아부터, 멕시코시티는 다시 제작):** ① 나레이션을 예전보다 약 1.2배 빠르게 — 본편 `+15% -2Hz`, 쇼츠 `+20%`(`lib/dosi_tts.py` 기본값). ② 실사를 최대한 많이 — Pexels 드론 영상에 더해 **구글 어스 위성·3D 캡처를 장면으로 적극 쓴다**(`('ge', 캡처, 시작배율, 끝배율, 가로이동, 세로이동)` 샷). 지도·표 그래픽 사이사이와 장소 설명에는 그 장소의 구글 어스 화면을 붙인다. 한 장면에 실사·구글 어스·그래픽을 섞지 말고 장면을 나눈다(아래 화면 출처가 장면 단위라서).

한 도시 = **가로 본편 1 + 쇼츠 2 + 썸네일 3 + 사이트 글 1(배포) + 네이버용 HTML 1**.
사이트 글은 직접 배포하고, 나머지(영상·썸네일·네이버용 HTML·설명란)는 **Google 드라이브 'Aside 작업용 폴더'**에 올린다(GitHub `shorts-upload/`에는 올리지 않는다, Paul 2026.11.27). Aside가 유튜브·네이버에 게시한다.
기준 예시는 `ep4-brasilia/`(대본 `script.py`, 지도 `geo_prep.py`, 글 `make_posts.py`; 충칭 `ep2-chongqing/`도 참고)이고, 공용 코드는 `lib/`다. 스킬 `beodongsan-city-video`가 보이면 함께 따른다.

## 0. 준비
- 작업 폴더: `/home/claude/work/epN/`, 실사: `/home/claude/media/pexels_<key>/`.
- 글꼴: `/tmp/fonts`(Pretendard 5종, NotoSerifKR.ttf), `/tmp/nanum`(NanumGothic Regular/ExtraBold). 없으면 받는다
  (Pretendard: `https://github.com/orioncactus/pretendard` 릴리스, NotoSerifKR: `https://github.com/google/fonts/raw/main/ofl/notoserifkr/NotoSerifKR%5Bwght%5D.ttf`, 나눔고딕: `https://github.com/google/fonts/tree/main/ofl/nanumgothic`).
- `pip install --break-system-packages edge-tts pycairo shapely pyproj pillow numpy playwright`.
- 글꼴이 GitHub raw에서 막히면(예약 실행 세션): Pretendard는 `https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/public/static/Pretendard-<굵기>.otf`, 노토 세리프는 `curl https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;500;600;700;800`(기본 UA)이 주는 굵기별 TTF를 `/tmp/fonts/NotoSerifKR-<굵기>.ttf`로 받는다(공용 코드가 이 파일을 먼저 쓴다), 나눔고딕은 `https://cdn.jsdelivr.net/gh/google/fonts@main/ofl/nanumgothic/`.
- Natural Earth: `/home/claude/media/geo/`에 `ne_land10.geojson`, `ne_admin1.geojson`, `ne_countries50.geojson`, `ne_rivers10.geojson`이 없으면 `raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/`에서 받는다.
- 서울 경계: `ep2-chongqing/geo.json`의 `seoul`을 그대로 복사해 쓴다.

## 1. 사실 확인 (WebSearch)
면적·인구(공식 통계, 최신 연도), 강·지형, 도시 역사(연도), 주거 중심 이동 3단계(동네 이름·시기), 사람들(도시화율·인구 흐름·생활), 교통(철도 km·공항·특이 교통), 한국과의 연결(역사·한국 기업, 공개 보도 범위), 가는 법(인천 직항 시간·시차·비자·항공권). 모든 숫자에 출처 URL을 붙여 `SOURCES`에 넣는다. 확인 못 한 숫자는 쓰지 않는다. 서울 비교값은 면적 605㎢, 인구 934만 명(통계청 2025).

## 2. 실사 모으기 (Pexels, Chrome)
- 셸에서는 pexels.com 검색이 막힌다(403). **Claude in Chrome**으로 `https://www.pexels.com/search/videos/<도시>/`를 열고 `javascript_tool`에서 같은 도메인 `fetch('/search/videos/<q>/?page=N')` → `__NEXT_DATA__` JSON의 `type=='video'` 항목을 모은다. 제목·설명·태그에 도시 이름이 있는 것만 쓴다.
- 결과가 1,000자에서 잘리므로 `id, 파일이름(예: 15333206_1920_1080_60fps.mp4)`만 짧게 꺼낸다. 파일 주소는 `https://videos.pexels.com/video-files/<id>/<파일이름>`이고 **셸 curl로 받을 수 있다**(`px_<id>.mp4`).
- 쿼리: `<도시>`, `<도시> drone`, `<도시> night`, `<도시> aerial`, 대표 명소 이름 3~5개. 앞 120개 중 도시 영상 수를 세어 둔다.
- **본편은 항상 5분 안팎**(Paul 2026.11.29). 영상이 모자라면 Pexels 사진(`/search/<q>/` → `type=='photo'`, `images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?auto=compress&w=1800`)·Wikimedia Commons 옛 사진(CC BY/BY-SA/PD, 저작자·라이선스를 장면 `attrib`과 `EP['photo_credits']`에)·구글 어스로 채운다. 실사 없는 그래픽으로 길이를 채우지 않는다.
- 금지: 생성형 이미지, 구글 어스를 썸네일·표지에, 건물 하나를 크게 잡은 사진을 썸네일에, Editorial 전용·CC-NC.
- 받은 클립으로 접촉 시트(장면 40% 지점 프레임 모음)를 만들어 눈으로 고른다.
- Chrome 확장이 끊겨 있으면 같은 PC의 **Claude 데스크톱 앱 내장 브라우저**(`mcp__remote-devices__Claude_Browser__*`, `preview_start`로 pexels 검색 페이지 열고 `javascript_tool`)로도 같은 방법이 된다(2026.11.28 멕시코시티 편). 세로(1080×1920) 원본은 쇼츠용으로만 쓰고 본편에는 가로 원본만 쓴다.
- 태평양을 건너는 지도(인천→아메리카)는 도착지 경도에 360을 더한 장소 키(예: `aicm360`)를 geo.json에 넣어 쓴다. 공용 `land_frame`이 육지를 ±360° 옮겨 함께 그린다.

## 2-1. 구글 어스 캡처 (Chrome, 2026.11.28)
- Claude in Chrome으로 `https://earth.google.com/web/@<위도>,<경도>,<고도>a,<거리>d,35y,<방위>h,<기울기>t,0r`을 연다. 처음 한 번만 왼쪽 위 '지도 스타일 → 깔끔하게(라벨 없음)'로 바꾼다.
- 장면 종류: 도시 전체(거리 30~80km, 기울기 0), 동네 위에서(2.5~3.5km, 기울기 0), 3D 비스듬히(1~4km, 기울기 62~72, 방위로 방향). 8~10초 기다린 뒤 `computer zoom`(region 0,0~1568,778, scale 1, save_to_disk)으로 저장하고, 위 툴바·아래 출처줄을 잘라(`crop((0,52,1568,708))`) `/home/claude/media/gearth_<key>/gN_<이름>.jpg`로 둔다.
- 대본에서 `('ge', GE + 'gN_이름.jpg', 1.0, 1.15, 0.0, 0.0)`(5~25% 천천히 다가감)으로 쓰고, 그 장면에 `attrib='Google Earth · <영상 연도> 이미지'`를 단다(화면 왼쪽 아래에 계속 표시). 출처 줄은 `EP['credits_ge']`·`EP['ge_attrib']`로 끝 크레딧·설명란·credits_log.csv에 자동으로 들어간다.
- 썸네일·사이트 표지에는 쓰지 않는다. 사이트 글 본문 사진으로는 출처를 달아 쓴다.

## 3. 지도 데이터 (`geo_prep.py`)
Natural Earth로 시 경계(`ne_admin1`)·비교 영역(남한 `KOR`)·강, OSM Nominatim(`polygon_geojson=1`)으로 구 경계와 장소 좌표, 강은 OSM `waterway` 관계(필요하면 `viewbox`+`bounded=1`)로 받아 도심 창으로 자른다. Nominatim은 1.2초 간격, 629 오류면 쉬었다 재시도. 결과는 `epN-<city>/geo.json`.
- 강 선은 반드시 구 경계 위에 그린다(레이어 순서: 구 경계 → 강조 구역 → 강).

## 4. 대본 (`script.py`) — `ep2-chongqing/script.py`를 복사해 고친다
- 제목: `{도시}은/는 왜 …` 질문형. 쇼츠 제목도 도시 이름으로 시작하는 질문.
- **본편 순서(2026.11.29~)**: 맨 위 '새 구성' 상자대로 — 훅 → 면적 비교 → 항로 → 지형 → 주거축 순서 여행 6~7곳 → 마무리 질문·다음 도시. (예전 '숫자로 보는 도시 표 + 9꼭지' 순서는 쓰지 않는다.) 가는 법·비자·한국과의 연결은 영상에선 항로 장면 한 줄, 글·네이버에서 자세히.
- **실사 없는 장면은 짧게**: 면적 비교 8초 안팎, 숫자 표 12초 안쪽(표는 줄마다 읽지 않고 핵심 1~2개만 말한다), 다른 지도·카드도 한 장면 12초 이하. `render_long.py <ep> timeline`으로 확인하고 넘으면 문장을 줄인다. 실사 없는 화면이 연달아 12초 넘게 이어지지 않게 한다.
- 나레이션 해요체·담백. 읽을 문장(2번째 값)에서 숫자는 한글로 푼다. 쇼츠 줄은 `(자막, 읽을 문장, 황동 강조어)`.
- 그래픽 이름: `overlay`(면적 비교), `numbers`(표), `map`(강·구역·점·단계), `route`(연도 경로), `flight`(인천→도시), `card`(큰 숫자), `stack`(건물 단면 등 층 구간).

## 5. 만들기
```
cd scripts/dosi/lib
python3 story_check.py ../epN-<city>              # 렌더 전 이야기 점검(실패면 대본부터 고친다, 2026.12.1~)
python3 dosi_tts.py ../epN-<city> LONG S1 S2 S3   # 선희(본편 +10%, 쇼츠 +15% — 2026.12.1~ / No.006까지 인준)
python3 render_long.py ../epN-<city> timeline      # 그래픽 장면 길이 확인
python3 preview_gfx.py ../epN-<city> LONG          # 그래픽 마지막 프레임 모아 보기(잘린 글자·강 위치 확인)
python3 render_long.py ../epN-<city> check 0:4 5:8 # 장면 몇 개 미리 렌더해 프레임 확인
python3 render_long.py ../epN-<city> render        # 본편(A안)
python3 render_shorts.py ../epN-<city> S1; python3 render_shorts.py ../epN-<city> S2   # 쇼츠(B안)
python3 thumbs.py ../epN-<city>                    # 썸네일 3장 (쇼츠 썸네일은 2026.11.30 Paul 확정 배치: 제목·사진·황동 숫자를 위 200~1600px 안에, 맨 아래 1/4은 비움 — 폰 앱은 아래를 제목·조회수가 덮고 PC는 위아래를 잘라 낸다)
python3 make_meta.py ../epN-<city>                 # 제목·설명(챕터·출처)·태그, credits_log.csv
python3 ../epN-<city>/make_posts.py                # 사이트 글 + 네이버용 HTML + 이미지
```
- 2코어라 본편 렌더는 15~25분 걸린다. 백그라운드로 돌리고 그동안 글을 쓴다.
- 검수: 프레임 샘플, `ffprobe` 길이, `ffmpeg -af volumedetect`(max -1dB 안팎), 그래픽 글자 잘림, 자막이 아래 띠(본편)·안전영역(쇼츠) 안인지.

## 6. 글 (`make_posts.py`)
- 사이트 글: 평서문(~다), 장 순서는 영상 흐름. 표지는 실사(구글 어스 금지). 지도 이미지는 1920×804, 사진은 1600px.
- 네이버용 HTML: 해요체, **구성을 사이트 글과 절반 이상 다르게**(굵은 첫 두 문장 → 바이라인 → 제목 → 한눈에 표 → '○○이 이렇게 된 이유 3가지' → 꼭 보는 장면 4곳 → 주거 이동 표 → 숫자 표 → 한국과의 인연 → 가는 법 체크리스트 → **영상으로 보기**(한 문장 + 회색 `[영상 넣는 자리]` 줄: 유튜브 본편을 글쓰기 창 '링크' 버튼으로 영상 카드로 붙이라는 안내, 2026.11.28) → 마무리·출처·태그). 이미지는 모바일 폭(지도 1000×1400 세로·글자 배율 1.35, 사진 1000px·400KB 이하), 사이트 이미지 절대 주소로 넣는다. 쇼핑커넥트·쿠팡 칸은 넣지 않는다.
- 사이트 등록: `posts-data.js`에 `category: "city"`, 태그 `도시이야기 No.00N`(영상 번호와 같게), `city-story.html` 정적 목록 맨 위에 한 줄, `sitemap.xml`, `feed.xml` 맨 위 item, `archive.html` '도시이야기' 묶음. **이전 도시 글들의 '도시이야기의 다른 포스팅' 목록도 새 글을 넣어 고친다**(최신순 최대 5개, 하드코딩).
- Playwright 390px로 열어 가로 넘침·깨진 이미지가 없는지 확인(외부 요청은 막고 `wait_until='domcontentloaded'`).

## 7. 배포·전달
- 커밋 → push 직전 `git fetch origin main`, 바뀌었으면 병합 → push → 1~3분 뒤 글·이미지 URL 200 확인.
- Google 드라이브: 'Aside 작업용 폴더'(id `1_JKxY2Q9wIX0o3e_xXMtNhc5CsRhzbd-`) 안 '브동산 도시이야기'(id `1v1ySIq0dpNMCwkg8SIlAZ4G7wHeqTHpV`)에 `NN 도시명` 폴더를 만들고 썸네일 3장(png·jpg), 네이버용 HTML, 설명란 txt 3개, credits_log.csv, `README.txt`(제목·업로드 순서)를 올린다. 연결 도구는 파일당 약 3MB까지라 `create_file`의 `base64Content`에 `sha256:<hex>:<절대경로>` 참조를 쓴다(작업 폴더 아래 파일만).
- 영상(mp4): **Paul 컴퓨터의 구글 드라이브 폴더에 직접 저장한다(Paul 2026.11.28 확정, 도시이야기는 용량이 커서).** 경로는 `G:\내 드라이브\Aside 작업용 폴더\브동산 도시이야기\NN 도시명\`(컴퓨터 `jhi`). 본편은 **압축하지 않은 원본**(`out_LONG/<name>.mp4`, 약 10Mbps)을 넣는다 — 5Mbps 압축본은 만들지 않아도 된다.
  - 방법: `get_device_info`의 connectedFolders에 `G:\내 드라이브\Aside 작업용 폴더`가 있는지 본다. 없으면 `device_request_folder_access`로 그 폴더 하나만 한 번 요청한다. 연결되면 쇼츠(25MB 이하)는 `/mnt/user-data/outputs/`에 복사해 `device_commit_files`의 `stagedPath`로, 본편(25MB 초과)은 먼저 `SendUserFile`로 보내 받은 `file_uuid`를 `fileUuid`로 넘긴다(파일당 400MB까지). 쓴 뒤 `device_list_dir`로 크기를 확인한다.
  - 폴더가 연결되지 않으면(승인 없음·컴퓨터 꺼짐) `SendUserFile`로 대화에 올리고, 보고에 "영상은 대화에만 있음 — 드라이브에 직접 넣어 주세요"라고 적는다.
- 교차링크(2026.11.28, 기준 `docs/cross-linking.md`): `README.txt` 끝에 '[교차링크]' 블록(네이버 글 영상 칸, 쇼츠 관련 동영상 = 이 도시 본편, 본편 설명란 사이트 주소, 클립 블로그 스티커, 업로드주소.txt 적기)을 넣고, 빈 `업로드주소.txt`(유튜브 본편·쇼츠1·쇼츠2·네이버 글·클립)를 함께 둔다. 다음 회차에서 주소가 채워져 있으면 `python3 scripts/embed_video.py <slug> <본편> <쇼츠...>`로 사이트 글에 영상을 넣는다. 예: 04 브라질리아 폴더.
- 카드뉴스(2026.11.28 Paul, 10장): `scripts/cardnews/city_cfg.py`에 도시 설정을 넣고 `python3 scripts/cardnews/city.py <키>`로 만든다. **실제 사는 모습·희한한 주거형태 사진**(Pexels 사진·영상 정지 화면, Wikimedia Commons CC BY/BY-SA)을 꼭 넣고, 장마다 사진 출처·라이선스를 적는다. 만든 10장을 모두 열어 잘림·겹침을 본 뒤 드라이브 `NN 도시명/카드뉴스/`(01~10.png + 카드뉴스-캡션.txt)에 올린다. 구성은 `docs/cardnews-plan.md` ④.
- 네이버 클립 롱폼(2026.11.28 Paul): 본편은 유튜브와 **같은 날 네이버 클립에도 롱폼으로** 올린다(네이버TV는 2026.9.30 종료, 롱폼은 클립으로 통합). 업로드할 때 'AI 활용' 설정을 켠다(AI 나레이션). README의 '[교차링크]' 블록과 업로드 순서에 이 줄을 넣고, 업로드주소.txt에 '네이버 클립 본편' 칸을 둔다.
- 보고: SendUserMessage + PushNotification — 도시, 본편 길이·제목, 쇼츠 제목 2개, 사이트 글 주소, 드라이브 폴더 주소, 확인이 필요한 것.
