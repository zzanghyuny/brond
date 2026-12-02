# 쇼츠·클립·릴스 영상 생성기 (2026.11.15)

> **2026.11.26 개정 — 청약 새 글마다 1번·2번 두 편, 천천히, 브릿지 애니메이션**
> - 1번 시네마틱 `make_gen.py`(나레이션 없음, `thumb_style='title'` 검정 타이틀 썸네일) + 2번 가격 맞히기 `make_quiz.py`(나레이션)를 **둘 다** 만든다.
> - 두 편 모두 적정가는 `bridge_anim.py`로 보여 준다: 비교단지 KB 막대(회색) → 평점·연령 보정으로 늘거나 줄며 황동으로 바뀜(KB 위치에 흰 눈금, `보정 ×1.133` 칩) → 두 막대 끝이 한 점으로 모여 평균 → (오피스텔이면 ×0.9 감액) → 브동산 적정가 → 분양가 막대와의 차이를 판정색으로 칠하고 `+1.45억 (저평가)`.
>   단계 사이 최소 간격 `GAP`(2.0~3.0초)와 마지막 3.2초 머무름을 지키도록 장면 길이가 자동으로 늘어난다.
> - `make_gen.py`: CFG에 `slow=True`와 `bridge=dict(...)`를 넣고 장면 목록에서 `comps`·`gap` 대신 `('bridge', 15.0)`. slow에서는 애니메이션을 늘리지 않고 원래 속도로 그린 뒤 남는 시간은 머문다(사진 줌만 장면 전체에 걸쳐 천천히). 장면 길이 기준: title 3.4 · aerial 5.2 · price 4.8 · bridge 15+ · 사진 4.8 · info 5.6 · end 4.2 — **2026.12.02 Paul부터 생성기가 이 길이에 `pace`(기본 0.85)를 곱하고 브릿지 간격·여운도 줄여 약 45초**로 만든다(CFG에 `pace=1.0`이면 예전 길이).
> - `make_quiz.py`: JSON에 `bridge`를 넣으면 s6·s7 대신 `bridge` 장면 하나가 들어간다. **2026.12.02 Paul('전개가 너무 느려 지루하다')부터 기본은 빠른 전개**(장면 뒤 머무름 짧게, 브릿지 단계 간격 0.6배·최소 6초·여운 1.8초, 약 45초). 예전처럼 느리게 하려면 JSON에 `"slow": true`.
> - bridge 스펙(두 파일 공통): `title, sub, vmax, comps=[{name, meta, kb, mult, adj}], avg, avg_label, disc={label, mult}(오피스텔만), fair, fair_label, price, price_label, prem, judge, kind('plus'|'minus'), phase(선택)`. 숫자는 포스팅의 평점표·보정값을 그대로 옮기고 새로 계산하지 않는다. 기준 예: `make_gen.py`의 `firstworld`, `quiz/firstworld.json`.

단지 하나당 9:16(1080×1920) 30~33초 시네마틱 영상을 코드로 렌더링한다. 외부 AI 서비스 없음.

```
SHORTS_OUT=/tmp/shorts-out/ python3 scripts/shorts/make_gen.py <키>      # 렌더 + 음악 + 효과음 믹스 → <out>-shorts.mp4
SHORTS_OUT=/tmp/shorts-out/ python3 scripts/shorts/make_gen.py <키> 4.5 17  # 정지 화면만 (시각 확인용)
```
- 키는 `make_gen.py`의 `CFG`(armusee / ulsan / choryang / daejang). **새 단지는 `CFG`에 항목 하나를 추가한다**(이미지 파일명·가격·비교단지·청약 정보·장면 목록).
- 의존: Python, Pillow, numpy, ffmpeg, 폰트 WQY Zen Hei(`/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc`).
- 스타일: 검정 바탕 + 황동 `#C8A45C` 포인트 + 크림 흰색 글씨. 음악은 `audio_orig.py`(저음 드론·패드·펄스, 나레이션 없음).
- **효과음(`sfx.py`, 2026.11.15부터 새 영상에 적용)**: 장면 전환마다 whoosh, 예상 프리미엄 공개에 lowhit+ping, 마무리 직전 shimmer, 평균 분양가 카운트업에 tick(약하게).
- 구성: 오프닝 → 조감도 → 평균 분양가 → 비교단지 KB시세 → 예상 프리미엄 → 단지 배치도/특징 → 입지 → 청약 체크 → 마무리. 단지별로 쓸 수 있는 공식 이미지에 따라 장면을 가감한다(`scenes`).
- 영상을 줄 때는 항상 **제목**도 함께 준다(`단지명 | 예상프리미엄 -N, 분양가 총정리` 형식 기본).
- 효과음 적용 전 4편(아르뮤제자이·울산 아르엘·부천대장·초량)은 효과음 없이 발행됨.
- 영상과 함께 썸네일 `<out>-thumbnail.png`도 항상 생성·전달한다.

---

# 1안 '가격 맞히기 퀴즈' 쇼츠 (2026.11.22 개정, 나레이션 포함)

기존 시네마틱 쇼츠(나레이션 없음)를 대신하는 기본 포맷. 기획·검수 절차는 `beodongsan-video-team` 스킬.

- `make_quiz.py` — 렌더러. **단지마다 `quiz/<단지>.json` 하나만 쓰면 된다**(예: `quiz/sangok.json`). 장면 s1~s8:
  s1 훅(조감도 + 질문 2줄 + **단지명·지역**) → s2 **입지 개략도**(`chart-map-naver.png`를 어두운 테마로 바꿔 SITE에 황동 고리, 아래 힌트 3줄) → s3 A·B·C + 3초 카운트다운 → s4 정답 → s5 첫 반전(막대) → s6 비교단지 시세 → 적정가 → s7 판정 배지(plus·minus·even) → s8 조건·일정 → 첫 화면으로 루프.
  장면 길이는 나레이션 길이로 자동 결정. 나눔고딕, dark 테마, 음악 `audio_orig.py` + 효과음 `sfx.py` + 나레이션 덕킹.
- 채널 보이스 `ko-KR-InJoonNeural`, 속도 `+39%`(2026.12.02 Paul: 이전 `+16%`의 1.2배), 피치 `-3Hz`(edge-tts). `tts` 명령이 JSON의 `narration`으로 s1~s8.wav를 만든다.
- `quiz/bucheon-daejang.txt` — 첫 편(2026.11.21, 개정 전 구성) 원고 기록.

```
pip install edge-tts
mkdir -p /tmp/nanum
for w in Regular Bold ExtraBold; do curl -sSL -o /tmp/nanum/NanumGothic-$w.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/nanumgothic/NanumGothic-$w.ttf; done
cd scripts/shorts
python3 make_quiz.py quiz/sangok.json tts                    # 나레이션(장면별 길이 출력) — 합계 34초 안팎이면 영상 40초대
python3 make_quiz.py quiz/sangok.json stills 4.5 8 13 22.6   # 정지 화면 확인 → /tmp/shorts-out/still_*.png
python3 make_quiz.py quiz/sangok.json render                 # → /tmp/shorts-out/sangok-quiz.mp4 + -thumbnail.png (약 2분)
```

주의
- 나눔고딕에는 `㎡`·`−`(U+2212)·`①` 글자가 없다. 화면 글자는 `m²`, `-`, `1`로 쓴다(나레이션은 '제곱미터').
- 입지 개략도는 포스팅마다 만드는 `posts/images/<slug>/chart-map-naver.png`를 그대로 쓴다. SITE는 황동 사각형 위치로 자동으로 찾는다.
- Edge 음성은 브라우저 '소리 내어 읽기' 서비스라 수익 채널의 상업적 사용 조건이 불분명하다. 수익화하면 같은 목소리를 Azure TTS(유료)로 다시 만들거나 Higgsfield 음성으로 바꾼다.
- 완성 영상·썸네일·업로드 정보는 **구글 드라이브 'Aside 작업용 폴더'**에 원본 화질로 올린다(2026.11.28부터, GitHub `shorts-upload/`에는 새 파일 금지 — CLAUDE.md '어사이드 전달물'). 25MB 넘는 파일은 `SendUserFile`로 file_uuid를 받아 `device_commit_files`로 쓴다.

## 4안 '진짜 걸어보면' 도보 검증 쇼츠 — `make_walk.py` (2026.11.22)

단지 → 역 2곳의 실제 도보 경로를 Mapbox 어두운 지도(dark-v11) 위에 그리고 타이머로 시간을 보여 주는 27~29초 영상. 나레이션·음악·효과음은 퀴즈와 같다.
**구도심·기존 시가지 단지에만 쓴다** — 신규 택지·신도시는 Mapbox 지도에 새 길과 예정역이 없어 경로가 엉뚱하게 나온다(천안라크원 시험작에서 확인).

준비(단지마다, Mapbox MCP 사용)
1. SITE 좌표: KB 통합검색 결과의 `WGS84_LAT/LNG`(`scripts/beodongsan/kb.py`의 `get('land-complex/serch/intgraSerch', …)`). Mapbox는 한국 지번 주소를 못 찾는다.
2. 역 좌표: Mapbox `search_and_geocode_tool`(types=poi, proximity=SITE)로 역 POI.
3. 경로: `directions_tool`(mapbox/walking, geometries=geojson, overview=full) SITE → 역 2곳.
4. `walk/<키>.routes.json`에 site·routes(dest, distance, duration, coords)·map(center, zoom, size=1280)을 넣는다. map은 경로 전체가 1280px 중 가로 ~760px·세로 ~780px에 들도록 bbox로 계산.
5. 지도: `static_map_image_tool`(mapbox/dark-v11, 1280×1280, routes.json의 center·zoom 그대로) → `$WALK_MAPS/<키>.png`(기본 /tmp/walk-maps). **지도 이미지는 저장소에 넣지 않는다.** 하단 Mapbox 로고·저작권 표기는 자르지 않는다.
6. `walk/<키>.json`에 훅·라벨·결과 문구·정리 카드·나레이션을 쓴다(`s1.img/kb`는 퀴즈 설정에서 가져옴). 예: `walk/mullae.json`.

렌더
```
python3 make_walk.py walk/<키>.json tts      # $WALK_TTS/<out>/s1~s5.wav
python3 make_walk.py walk/<키>.json stills   # 장면 시간표 출력 (뒤에 초를 주면 정지 화면 저장)
python3 make_walk.py walk/<키>.json render   # $WALK_OUT/<out>.mp4 + -thumbnail.png
```
정직성 규칙: 홍보 문구는 공식 표기만 인용하고(출구 기준 직선거리인지 밝힘) 비꼬지 않는다. 도보는 '단지 중심 → 역 중심점' 기준이라 출구에 따라 1~2분 차이 날 수 있다는 문구를 화면 하단과 설명에 넣는다. 걸어보니 광고와 맞으면 맞다고 쓴다(문래).

## 조회수형 기획 쇼츠 — `make_viral.py` (2026.11.22)

장면 목록 JSON(`viral/<키>.json`)으로 5가지 기획을 만든다: 가격 대결(`duel-*`), 이번 주 랭킹(`dec1-top7`), 당첨 시 필요한 돈(`cash-*`), 옆 단지 격차(`gap-*`), 공고문 탐정(`detective-*`).
장면 type: `hook`(layout single·split·grid·map·doc) · `cards`(countdown 가능) · `bars` · `pay` · `rank` · `floors` · `table` · `close`(첫 화면으로 루프).
```
python3 make_viral.py viral/<키>.json tts | stills [초…] | render     # 출력 $VIRAL_OUT (기본 /tmp/viral-out)
```
원칙: 첫 화면은 단지명이 아니라 질문·숫자. 예상 프리미엄은 금액 먼저, 판정은 괄호. 숫자를 바꾸는 조건(공공분양 자격, 대출 '알선 예정', 저층 비중 등)은 화면 하단 출처 줄이나 본문에 넣는다. map 레이아웃의 지도는 Mapbox 정적 지도(`$WALK_MAPS`, 저장소에 넣지 않음).

## '가장 ○○한 곳은?' 랭킹 쇼츠 — `make_rank.py` (2026.11.26)

채널 인기순 상위 형식(지역 + 가장 ○○한 단지)을 현재 KB 데이터로 만드는 렌더러. 전체 화면 위성사진 + 10위→1위 + 남자 나레이션.
```
python3 rank/kb_rank.py hh  /tmp/x.json --addr 서울 "강남구 아파트" …          # 세대수 순위 (KB 통합검색 구 단위 전수 수집)
python3 rank/kb_rank.py p84 /tmp/x.json --addr 인천 "연수구 아파트" …          # 84㎡ KB 일반거래가 순위(300세대 이상)
MAPBOX_TOKEN=pk... python3 rank/fetch_sat.py rank/<키>.json                   # 위성사진 1080×1920 → $RANK_IMG/<키>/ (저장소에 넣지 않음)
python3 make_rank.py rank/<키>.json tts | stills [초…] | render                 # $RANK_OUT/<out>.mp4 + -thumbnail.png
```
**면적은 '평'으로 쓰지 않고 `84m²`(나레이션 '84제곱미터')로 쓴다** — '33평' 표기 경기 편만 조회수가 낮아 2026.11.27 84㎡로 다시 만들었다. 규칙: 임대·장기전세 집계분과 입주 전 단지는 빼고, 같은 단지 여러 블록은 최고가 1곳만. 동률은 `label: "공동 N위"`, `lrank`. 위성 좌표(KB)가 단지 중심과 어긋나면 `ring: false`.
출처 줄에 위성사진 © Mapbox © Maxar(촬영 시점 다를 수 있음)과 KB 기준일을 항상 넣는다. Mapbox 공개 토큰은 Mapbox MCP `list_public_tokens_tool`로 받는다(코드에 넣지 않음).

**2026.11.27 확장(통계 랭킹 5편)** — `rank/build_stats_2026-11.py`가 수집 결과(/tmp/rk/*.json)로 JSON을 만든다.
- 실사 영상: `hook.video`(+`vstart`, `thumb_t`)와 `interlude`(TOP 3 직전 전환 장면: `before`, `video`, `text`, `sub`, `dur`)에 Pexels 무료 세로 영상 이름을 넣는다. 영상은 `$RANK_BROLL`(/tmp/broll/)에 받아 두고 저장소에 넣지 않는다. Pexels 검색은 Chrome에서 `/search/videos/<검색어>/?orientation=portrait`를 fetch해 슬러그를 얻고, 상세 페이지 HTML에서 `videos.pexels.com/video-files/…1080_1920…mp4`를 찾아 작업 공간에서 curl로 받는다(www.pexels.com은 작업 공간에서 막혀 있음). 영상보다 장면이 길면 앞뒤 왕복 재생.
- 도보 경로: 항목에 `route`([[lon,lat]…], Mapbox walking), `sat_center`, `sat_zoom`을 넣으면 위성사진 위에 경로가 그려지고 역 표시(M)가 뜬다. 역 좌표는 Wikidata SPARQL(지하철역 Q928830·철도역 Q55488, P625).
- 25개 같은 긴 목록: 항목 `label`(구 이름)·`end_name`, 마무리 목록은 12개 초과 시 2열. `min_item`/`min_top`으로 장면 최소 길이.
- 미분양: KOSIS '시·군·구별 미분양현황'(DT_MLTM_2080 화면 왼쪽 목록)을 Chrome으로 열어 표를 읽는다. 시·군 좌표는 Wikidata.
- Google Earth: 한국은 3D 건물 데이터가 거의 없고 화면 캡처 해상도가 낮아 쓰지 않는다(2026.11.27 시험).

### 예약 업로드(하루 3편) — `release_queue.sh` (2026.11.26)
~~`shorts-queue` 브랜치 + `release_queue.sh`~~(2026.11.27~28만 사용). **2026.11.28부터는 미리 만든 영상을 드라이브 '브동산 랭킹 쇼츠\YYYY-MM-DD 랭킹 쇼츠 3편' 폴더에 날짜별로 바로 넣어 둔다.**

## 청약 '1분 총정리' (2026.11.28, `make_brief.py`, 첫 편 트리븐 가흥)
- 구성(60초 이내): 오프닝(위성지도 위 단지 위치 깜빡임 + 단지명 + "청약하실 분은 이것만 보세요" + 체크리스트 5: 당첨되면 현금 얼마? / 예상프리미엄 얼마? / 어떤 동네인가? / 단지·평면은 어떤가? / 모집공고 속 유의사항은?) → 01 현금(납부 일정별 필요 현금) → 02 예상프리미엄(`bridge_anim`, 나레이션 길이에 맞춰 짧게 — 늘어지지 않게) → 03 입지(실사 영상·Google Earth 캡처·Mapbox 거리 지도) → 04 단지·평면(`prod`: 공식 배치도 위 배치 형태 표시 → 커뮤니티 시설 칩 → 평면 베이·알파룸 표시) → 05 모집공고 속 유의사항(가격 조건 문구 → 위성 사진 위 주변 시설 → 배치도 위 단지 안·경계 항목. 2026.12.02부터 **개수를 채우지 않고 유해·이례적·특수 조건만**) → 요약·일정.
- 나레이션: edge-tts InJoon **+40%**(2026.11.28 Paul '1.1~1.2배 빠르게'), 장면은 나레이션 비율(`at`)에 맞춰 빨리 넘긴다.
- **썸네일 = '1분 체크리스트'(2026.12.02 Paul, 시안 5개 중 2안)**: 공식 조감도 + 단지명 → 황동 띠 '청약 전 1분 총정리' → 질문 5개(답 일부만 공개, 궁금한 것은 `?`) → '60초면 다 나와요'. JSON에 `"thumb": {"photo": "aerial.jpg", "answers": ["계약금 9,450만", "?", "의왕역 0.7km", "84㎡A 6세대", "?개"]}`처럼 쓴다(예상 프리미엄은 항상 `?`로 가린다, 숫자는 영상과 같은 값만). 없으면 계약금만 공개. 썸네일만 다시: `python3 make_brief.py brief/<키>.json thumb`. 기준 예 `brief/uiwang-brief.json`.
- **길이는 최대 60초**(2026.12.02 Paul). `tts`가 나레이션 합계를 알려 주고, 영상이 60초를 넘으면 `render`가 멈춘다(`BRIEF_MAX`로 바꿀 수 있음, 강제는 `BRIEF_ALLOW_LONG=1`). 나레이션 합계는 53초 이내로 쓴다. 줄이는 순서: **유의사항(trap)** — 개수를 채우지 않고 유해시설·이례적 조항·특수 조건만(흔한 '사다리차 불가'·'견본주택 유닛 없음' 같은 건 뺀다) → **현금(cash)** — 계약금·직접 낼 중도금·잔금(+취득세) 중 핵심 2~3개, 문장은 짧게 → 상품 → 입지.
- 스타일: Pretendard 고딕(명조 안 씀), 검정·황동, 필름 그레인·비네팅·장 전환 빛 번짐. 썸네일 = 위성지도 + 단지 위치 표시 + 큰 단지명 + 체크리스트(같은 함수 `thumbnail`). Google Earth는 본문에만, 썸네일에는 쓰지 않는다.
- 유의사항은 사업주체 관련 조항은 빼고 **가격 조건**(중도금 무이자 조건·분양조건 변경 소급 등)과 **주변·단지 안 시설**(방음벽·도로·산업단지·공원·주차장 빛공해·커뮤니티 소음·분리수거장·TV 안테나·정압기 등, 공식 위치도·배치도로 위치 확인)만 고른다. 유해시설 쪽은 관심이 높으니 우선 싣되, 60초 안에 들어갈 만큼 **유해·이례적·특수한 것만** 고른다(2026.12.02).
- 자료: `brief/<키>.json`. 이미지 폴더(`img`)에 Mapbox `open.jpg`(540×960@2x, 단지 중심)·`dist.jpg`(거리 지도), Google Earth 캡처(Chrome 화면, 1568×778 — `ge_crop`이 메뉴를 잘라냄), 위키미디어 사진을 둔다(저장소에 넣지 않음). 단지 좌표는 공식 위치도와 대조한다.
- **청약 단지마다 만드는 기본 쇼츠 3편 중 ③**(① 시네마틱 분양가 총정리 `make_gen.py` ② 가격 맞히기 `make_quiz.py` ③ 1분 총정리, 2026.11.28 Paul. 숨은 한 줄은 요청 시만). 드라이브 단지 폴더 이름은 `04_쇼츠3-1분총정리.mp4`·`04_쇼츠3-썸네일.png`.
- 만드는 순서
  1. `brief/<키>.json`을 `brief/trivn-gaheung.json`을 본떠 쓴다. 숫자·문구는 모두 사이트 글과 입주자모집공고(pdftotext 후 검색)에서 가져온다.
     - `site_ll` [lon, lat](KB 좌표, 공식 위치도와 대조), `slug`, `img`(재료 폴더, 저장소 밖), `voice` `["ko-KR-InJoonNeural","+40%","-3Hz"]`
     - `checklist` 5줄 + `tick_at`(오프닝 나레이션에서 각 항목 단어가 나오는 글자 비율), `chapters` ["현금","예상프리미엄","입지","상품","유의사항"]
     - `narration` open·cash·prem·loc·prod·trap·end(빼면 그 장이 빠진다). 장면 전환 `at`은 나레이션 글자 비율로 맞춘다.
     - `cash` 납부 일정 막대·카드(공고문 납부일정·발코니 확장·취득세 가정), `bridge` 사이트 글 브릿지 숫자 그대로
     - `loc` 컷: `video`(Pexels, 선택) · `image`(Google Earth 캡처 또는 `city.jpg`/`area.jpg`) · `map`(`dist.jpg`, 점은 `{"ll":[lon,lat],"view":"dist"}`로 쓰면 픽셀이 자동 계산)
     - `prod` 컷: `site`(배치도 위 가운데 정원 등 링+핀) · `comm`(커뮤니티 칩 B1/1F) · `plan`(평면 베이 번호·알파룸 링). 좌표는 공식 이미지 픽셀.
     - `trap`: `quotes`(가격 조건 공고문 원문, 사업주체 조항 제외) · `shots`(위성 위 주변 시설 링, `{"ll":…,"r":…}` 가능) · `site`(배치도 위 단지 안·경계 유의사항 번호 링 + 목록). 공고문의 비선호·소음·빛공해·정압기·안테나 등 시설 문구는 최대한 싣는다.
     - `end` rows 5줄·일정·질문
  0. `python3 brief_prep.py <slug> <청약홈 키워드> [KB 키워드]` → `/tmp/brief/<slug>/`에 사이트 글·공고문 텍스트·KB 좌표·유의사항 후보(hits.txt). 취득세는 6억 이하 1.1%, 6~9억 (가액×2/3−3)%+교육세, 9억 초과 3.3%, 오피스텔 4.6%로 계산한다.
  2. `MAPBOX_TOKEN=<list_public_tokens_tool의 pk> python3 brief_assets.py brief/<키>.json` → open·dist·city·area 위성 + 공식 이미지 복사(평면·배치도 크롭은 필요하면 따로).
  3. (선택) Google Earth 캡처: Claude in Chrome으로 `earth.google.com/web/@lat,lon,alt a,dist d,35y,heading h,tilt t,0r` → 약 17초 대기 → 커서를 위로 치우고 스크린샷(1568×778, `ge_crop`이 메뉴를 자름). Pexels 실사 영상은 `$RANK_BROLL`. 안 되면 city·area 위성으로 대신한다.
  4. `python3 make_brief.py brief/<키>.json tts` → `stills <초…>`로 정보가 가장 많은 컷을 Read로 확인 → 렌더(`BRIEF_OUT`, 약 2~3분) → `<out>.mp4` + `<out>-thumbnail.png`.
