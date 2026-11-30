# 미분양 통계(월간) 런북 — 국토부 공표 당일 바로 배포

2026.11.30 Paul 지시: 국토교통부 '주택통계'(미분양주택현황보고)가 공표되면 **그날 바로** 사이트 글·네이버 원고·쇼츠 3편을 만들어 배포한다. 한 달에 한 번이라 속도가 중요하다.

## 무엇을 만드나
| 산출물 | 내용 | 위치 |
|---|---|---|
| 사이트 글 | `posts/unsold-stats-YYYY-MM.html` — 핵심 요약, 미분양 가장 많은 시·군·구 TOP10, 한 달 새 가장 많이 늘어난 곳 TOP5, 가장 많이 줄어든 곳 TOP5, 시·도별 증감, 읽는 법. 도시마다 대표 사진 카드 | GitHub main push |
| 네이버 원고 | 6섹션(결론부터 → TOP10 → 증가 → 감소 → 한줄평 → 결론), 표는 PNG, 쇼핑커넥트 칸 | 드라이브 |
| 쇼츠 ① | 미분양 가장 많은 시·군·구 TOP10 (`rank/unsold-sigungu.json`) | 드라이브 |
| 쇼츠 ② | 미분양 가장 많이 늘어난 곳 TOP5 (`rank/unsold-up.json`) | 드라이브 |
| 쇼츠 ③ | 미분양 가장 많이 줄어든 곳 TOP5 (`rank/unsold-down.json`) | 드라이브 |

드라이브: `Aside 작업용 폴더\브동산 미분양 통계\YYYY-MM-DD M월 미분양 통계 (unsold-stats-YYYY-MM)\` — `00_읽어주세요.txt`, `01_네이버원고.html` + `이미지\NN_…`, `02_쇼츠1-미분양TOP10`, `03_쇼츠2-미분양증가TOP5`, `04_쇼츠3-미분양감소TOP5`(각 `.mp4` + `-썸네일.png`), `05_쇼츠-업로드-정보.txt`. 어사이드는 받는 대로 바로 올린다(쇼츠는 1~2시간 간격).

## 공표 확인
- 국토부 '○월 주택통계'는 보통 다음 달 말일 무렵 공표된다(10월분 = 11.30). 보도자료·기사로 전국 숫자를 먼저 확인한다.
- 시·군·구 숫자는 **국토교통 통계누리**(`stat.molit.go.kr/portal/cate/statView.do?hRsId=32&hFormId=2082`, 시·군·구별 미분양현황)에 공표 당일 올라온다. KOSIS(`DT_MLTM_2082`)는 며칠 늦다. 작업 공간에서는 사이트가 막혀 있어 **Claude in Chrome**으로 연다.
  - 기간 select `sStart`/`sEnd`를 같은 달로 맞추고 `goAjax()` → 표 `table[3]`(시·도·시군구)·`table[4]`(값)를 읽는다. 전월·당월을 각각 받는다.
  - **검증:** 시·도 '계' 합계가 보도자료 전국 숫자와 같아야 한다(10월: 65,941 → 67,412).

## 만드는 순서 (약 30~40분)
1. `scripts/unsold_stats/YYYY-MM.json` 작성 — `2026-10.json`을 본떠 national(전국·준공 후·수도권/지방), sido(전월·당월), top(10), up(5), down(5). 시군구 이름 표기는 통계표 그대로(전남광주 등).
2. 새로 나온 도시 사진: `scripts/unsold_stats/cities.json`에 없는 도시만 찾는다.
   - **위키미디어 공용**의 자유 이용 사진(KOGL 1유형·CC BY/BY-SA·CC0·퍼블릭 도메인)만 쓴다. 나무위키 사진은 라이선스가 불분명해 쓰지 않는다. 작가·라이선스·원본 페이지를 cities.json에 적고, 쇼츠는 사진 아래, 글은 카드 캡션, 업로드 설명란에 출처를 남긴다.
   - 작업 공간에서 wikimedia가 429로 막히면 Paul 컴퓨터 셸(`device_bash`)에서 Commons API로 받아(1200px) base64 묶음으로 옮긴다(호출당 약 25만 자까지).
   - 쓸 만한 사진이 없으면 쇼츠는 Mapbox 항공사진(기울기 55°, `type: mapbox`), 사이트 글은 도시 이름 글자 타일로 대신한다(지도·위성 이미지는 저장소에 넣지 않는다, Mapbox 토큰도 넣지 않는다).
3. 사이트 글: `python3 scripts/unsold_stats/build_post.py scripts/unsold_stats/YYYY-MM.json <사진폴더(u_<key>.jpg)> <No>` → `posts-data.js` 등록(`_entry.json` 내용, 등록 뒤 삭제) → `thumb.jpg`(TOP10 그래프) → `apply_coupang.py` → `apply_brand_icons.py` → sitemap → push.
4. 네이버 원고: `build_naver.py` → `naver_tables_to_png.py naver-html/<slug>.html posts/images/<slug> <slug>` → `apply_naver_shop.py <slug>` → 표 PNG만 push(`naver-html/` 새 파일은 커밋하지 않음).
5. 쇼츠: `build_shorts.py` → 사진 프레임(`compose.py`, Mapbox는 `fetch_sat` 대신 기울인 정적 이미지) → `make_rank.py rank/<키>.json tts` → `stills`로 확인 → `render`(세 편, 2개씩 병렬은 `RANK_OUT`을 따로).
6. 드라이브 업로드(25MB 넘는 영상은 `SendUserFile` 후 fileUuid로 `device_commit_files`), 보고.

## 표기 주의
- 쇼츠·그래프 PNG의 마이너스는 ASCII `-`(나눔고딕에 `−` U+2212가 없어 빈칸이 된다). HTML·네이버 글에서는 `−`.
- 증감 색은 쓰지 않는다(주식 색 금지) — 1위만 황동, 나머지 검정.
- 미분양 수는 월말 재고다. '늘었다 = 계약이 줄었다'로 해석하지 않는다. 투자 권유 문구 금지.
