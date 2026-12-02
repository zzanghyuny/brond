# suenai 일일 업무보고 대시보드 (2026.12.03 Paul 지시)

- 매일 **07:30(베트남 시간)** 이 대화의 예약 회차가 대시보드를 갱신하고 짧게 보고한다. 링크는 늘 같다: https://claude.ai/artifact/EVM1HCCD7s9PgAipqNrr3M (artifact slug `6d3bf4e0-15fa-4aa0-ab45-9a8d35c8f1a4`, 비공개).
- 범위: suenai의 모든 사업 — 브동산 · 효도노트 · 멍냥노트 · Soi Gia Du An. **효도노트와 멍냥노트는 따로 집계**한다.
- 디자인: 브동산 디자인 가이드(흑백 + 황동 `#C8A45C`). 생성기 `scripts/dashboard/build2.py`(+ `tpl2.html`, `style.css.part`). 작업 폴더는 `/home/claude/dash`(state.json·ledger.json·deposits.json은 **저장소에 올리지 않는다** — 수입 숫자).

## 수입 규칙 (Paul)
- 비용은 넣지 않고 **수입만** 센다. 월 누적·전체 누적을 함께 보여 준다.
- **발생 수입**(각 서비스 화면 값)은 Claude가 `ledger.json`에 넣는다.
  - 네이버 애드포스트는 **블로그별·일 단위**로 넣는다(브동산 bds_unboxing / 효도노트 / 멍냥노트). 숫자는 **어사이드가** 맡는다(2026.12.3 Paul) — 과거분은 어사이드의 `애드포스트_과거수익_블로그별.txt`, 이후는 일일보고.
  - 다른 수입(애드센스·쇼핑커넥트·브랜드커넥트·쿠팡·클립·유튜브·상담사 카드·3D 집들이 등)은 **생기는 즉시** 그 자리에서 넣는다 — 어느 대화에서 알게 되든.
  - 행 형식: `{"date":"YYYY-MM-DD","biz":"브동산|효도노트|멍냥노트|Soi Gia Du An","source":"네이버 애드포스트|구글 애드센스|…","amount":원,"by":"Paul|Aside|Claude","note":""}`. `source` 이름은 state.json `rev_meta`와 같게.
- **입금**(통장에 들어온 돈)은 **Paul이 직접** 드라이브 시트 「suenai 입금 장부 (사장님 직접 입력)」(id `1fClUR-xckHI2wCk6d38baLRA0zwNyY3HKtbhAcuXVS8`, 폴더 「suenai 경영 (일일 대시보드·수입 장부)」 `1RQ9O2pFu_-io_FhhFWJ8yyQ6Y7i9F3dK`)에 적는다. Claude는 읽기만 해서 `deposits.json`으로 옮긴다.

## 어사이드 일일보고
- 지시서: 드라이브 'Aside 작업용 폴더'의 `00_지시서_어사이드_일일보고(대시보드) — 2026-12-03 수정.txt`(03시 수정본, 먼저 올린 것은 [대체됨]). 매일 07:00까지 `일일보고_YYYY-MM-DD.txt`(어제 값): 애드포스트·애드센스·쇼핑커넥트·브랜드커넥트·쿠팡·클립·유튜브 수익(블로그·사이트별), 블로그·클립·유튜브 조회, **채널별 반응 좋은 콘텐츠 상위 3개**, 어제 게시. 시간별 `실적_…` 파일은 따로 계속.

## 사업별 카드 — 4개 모두 같은 항목·같은 순서 (2026.12.3 Paul)
큰 숫자 = 어제 사이트 방문자, 그 아래 8줄: 방문자 · 30일 / 페이지뷰 · 30일 / 검색 클릭 / 노출 · 28일 / 블로그 조회 · 어제 / 블로그 조회 · 11월(전월) / 클립 조회 · 어제 / 유튜브 조회 · 어제 / 어제 게시. 해당 채널이 없으면 '해당 없음', 아직 숫자가 없으면 '대기'로 칸을 비우지 않는다. 화면 순서는 요약 → 핵심 숫자 → 사업별 현황 → 방문자 추이 → 수입 → 일별 수입 → 입금 → 반응 좋은 콘텐츠 → 어제 한 일 → 확인 필요 → 오늘 예정. 방문자 추이 선은 브동산 굵은 검정 실선, 효도노트 회색 실선, 멍냥노트 진회색 점선.

## 07:30 회차 절차
0. 다음 회차(내일 07:30, Asia/Ho_Chi_Minh)를 먼저 `send_later`로 예약한다.
1. `/home/claude/dash`가 없으면 `scripts/dashboard/`를 복사하고, ledger는 드라이브 경영 폴더의 최신 `발생수입장부_*.csv` 백업에서 되살린다.
2. 사이트 숫자(Windsor.ai): `googleanalytics4` 최근 30일 `date, account_name, active_users, screen_page_views`(Brond·효도노트·멍냥노트 — 멍냥노트는 12.03 설치), `searchconsole` 최근 28일 `clicks, impressions`(4개 사이트). Soi Gia Du An 애널리틱스는 측정 ID를 받으면 `soigiaduan` 저장소에 설치하고 Windsor에 연결.
3. 드라이브: 어사이드 `일일보고_<어제>.txt`(+`_수정`) → ledger에 어제 발생 수입 행 추가(0원도 0으로), 카드의 블로그·클립·유튜브 숫자 갱신. 없으면 '대기'로 두고 확인 필요에 적는다. `실적_*` 파일 → 어사이드 한 일.
3-1. 반응 좋은 콘텐츠(state.json `top`): GA4 `page_path` 30일 페이지뷰 상위 5(브동산·효도·멍냥), 서치콘솔 `page` 28일 클릭 상위 5, 어사이드 일일보고의 블로그·클립·유튜브 상위 3. 제목은 posts-data.js 등에서 찾아 붙인다.
4. Claude 한 일: 4개 저장소(brond·hyodonote·meongnyangnote·soigiaduan) 최근 24시간 커밋 + `00_Claude-작업로그.txt`를 주제별 4~6줄로.
5. 입금 장부 시트를 읽어 `deposits.json`.
6. `state.json`(요약 문장·카드·확인 필요·오늘 예정·갱신 시각, `banner`는 비움) → `python3 build2.py` → 390px·1100px 스크린샷으로 넘침·겹침 확인 → `publish_files`로 같은 slug에 갱신(base_version은 `get_artifact`).
7. 드라이브 경영 폴더에 `발생수입장부_YYYY-MM-DD.csv`(ledger 전체) 백업.
8. 이 대화에 보고: 결론 3줄(어제 발생 수입·월 누적, 방문자 변화, 확인 필요) + 링크. 숫자는 화면 값 그대로, 추정하지 않는다.
