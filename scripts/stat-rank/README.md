# 통계 랭킹 (2026.12.23 Paul 확정) — 쇼츠 + 네이버 글 + 카드뉴스 7장
기획·편성·자료별 주의: `docs/stat-ranking-plan.md`. 첫 편 예: `ep01-salary/`(직장인 연봉, 12.25 게시분).

작업 폴더는 `/home/claude/work/r1`로 적혀 있다. 다음 편은 폴더를 복사해 경로·제목·숫자·사진 키를 바꾼다.
1. 원자료를 Chrome으로 받아 `raw*.txt` → `calc.py`(순위·시도 합계 대조) → `rank*.json`
2. `geo.py`: 시·군·구 경계(southkorea-maps `kostat/2018/json/skorea-municipalities-2018-geo.json`을 `geo/muni.json`으로) → `poly.pkl`. 229곳이 표와 모두 맞는지 출력으로 확인
3. 도시 사진: 관광공사 API(키는 저장소 Secrets `DATA_GO_KR_KEY`). `galPhotographyLocation`에 그 시·군·구가 있는 것만. 목록 예 `photos-meta.json`
4. 위성: Mapbox Static(토큰은 연결 도구로 받아 환경변수, 커밋 금지) → `sat/<순위>_<줌>.jpg`, `sat/c.json`, `sat/logo.png`
5. `narr.py`(음성) → `blur.py`(첫 화면 스톡 영상의 번호판, 영상마다 조건을 다시 맞춘다) → `short.py st <초…>`(확인) → `short.py render`
6. `card.py`(카드 7장) → `naver.py`(원고·그래프) → `scripts/naver_tables_to_png.py`(표를 이미지로)
7. 드라이브 `브동산 랭킹 쇼츠\YYYY-MM-DD 랭킹 쇼츠\`: 00 읽어주세요 · 01 네이버원고 · 이미지 · 02 쇼츠·썸네일 · 카드뉴스 · 06 업로드주소 · 07 전국순위표.csv(댓글 답변용)
