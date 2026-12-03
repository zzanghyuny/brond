# 브동산 청약 예약 회차 지시서 (3시간마다 — 매일 02:47·05:47·08:47·11:47·14:47·17:47·20:47·23:47 베트남 시간, 2026.12.03 Paul)

2026.11.28 Paul 결정: 청약 자동 글 배포는 클라우드 새 세션이 아니라 **Paul과의 브동산 대화 세션 안에서** 예약 메시지(send_later)로 돈다. 결과 보고는 그 대화로 오고, 결과물은 Paul 컴퓨터(`jhi`)의 구글 드라이브 동기화 폴더에 바로 저장한다. 예약 메시지는 "이 문서를 읽고 그대로 하라"만 담고, 절차는 이 문서가 기준이다. 충돌하면 `CLAUDE.md`가 이긴다.

## 0. 다음 회차 예약 (가장 먼저)
- `mcp__claude-code-remote__send_later`로 다음 회차를 건다: **지금 회차 시각 + 3시간**(02:47·05:47·08:47·11:47·14:47·17:47·20:47·23:47 중 다음 시각, 2026.12.03 Paul '주기를 매 세 시간으로'), `YYYY-MM-DDTHH:MM:00[Asia/Ho_Chi_Minh]`, `initiation: human_schedule`, 이름 `브동산 청약 회차 (3시간마다, MM.DD HH:MM)`, 메시지는 받은 예약 메시지와 같은 문장.
- 새 공고도 없고 사이트에 넣을 영상 주소도 없으면 **push하지 않고** 보고는 한 줄로 한다(하루 8회라 Vercel 하루 100회 한도를 아낀다).
- 이미 같은 시각 예약이 걸려 있으면(`list_triggers`) 새로 걸지 않는다. Paul이 "청약 예약 멈춰"라고 하면 더 걸지 않는다.

## 1. 저장소 준비
- 작업 폴더 `/home/claude/brond-wt`(없으면 `/home/claude/brond`, 둘 다 없으면 `add_repo` owner zzanghyuny repo brond access push → clone → `register_repo_root`).
- `git fetch origin main` 후 깨끗하면 `git merge --ff-only origin/main`. 작업 중인 변경이 있으면 건드리지 말고 보고한다.
- 읽기: `CLAUDE.md` 전체, `docs/handoff-cheongyak-pipeline.md`, `.claude/skills/beodongsan-realestate-post/SKILL.md`, `.claude/skills/beodongsan-naver-copy/SKILL.md`, `scripts/shorts/README.md`.

## 2. 새 공고 찾기
- 청약홈 APT 분양정보 목록을 브라우저 UA로 받는다: `curl -s -A 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36' ...` → `<tr data-pbno data-hmno data-honm>` 행.
- `scripts/applyhome-processed.json`의 `processed`에 없는 **아파트** 입주자모집공고만 후보(청약홈 APT 목록만 본다. 오피스텔·도생·민간임대·무순위·임의공급은 보지 않는다 — Paul 2026.11.28 '아파트만 봐').
- 이미 '공고 전' 글이 있는 단지는 새 글 대신 그 글을 공고 기준으로 갱신(폴더 이름 끝 ` — 수정 발행`).
  - 단, 네이버에 이미 올라간 단지면 네이버는 **새 글로** 발행하게 `00_읽어주세요`에 적는다(2026.12.3 Paul — 기존 글 수정 금지, 제목 앞이나 첫 줄에 `M월 D일 입주자모집공고 기준`).
- 한 회차 최대 2단지(접수일이 빠른 순). 나머지는 processed에 넣지 않고 다음 회차로 넘긴다.
- 새 공고가 없으면 아무것도 바꾸지 않고 6단계 한 줄 보고만 한다.

## 3. 단지마다 한 세트 (빠지면 그 단지는 미완성 — push하지 않는다)
1. **사이트 글** `posts/<slug>.html`: realestate-post 스킬 1-1번 배치. 비교단지는 `scripts/beodongsan/comp_scan.py`로 전수 스캔 후 고정 기준(같은 생활권 이웃 1 + 가까운 중심권 신축 대단지 1), 후보 표 포함. 오피스텔 84는 아파트 59와 비교 후 ×0.9. 커버 = `chart-map-naver.png`(입지 개략도). 공식 홈페이지 이미지(조감도·위치도·배치도·동호수·평면 전부·커뮤니티) 최대한. 광고 문의 카드 금지. 등록: `posts-data.js`, `posts-manifest.json`(cover_candidates = 개략도 URL), `sitemap.xml`, `feed.xml`, `apply_coupang.py`, `scripts/3d/apply_cta.py posts/<slug>.html`(맨 아래 3D 집들이 칸, 2026.12.3), `scripts/build_thumbs.py`(목록 카드 대표사진).
2. **네이버 원고**: `naver-html/goyang-hanshin-thehue-firstone.html`과 똑같은 양식. 대표사진은 입지 개략도. 섹션 5는 공식 이미지를 **번호 없이** 쭉 나열한 뒤 청약 일정 인포그래픽. 예상 프리미엄은 금액 먼저, 판정은 괄호(`+5,960만 (저평가)`). 표는 `scripts/naver_tables_to_png.py`로 PNG.
3. **쇼츠 3편** (2026.11.28 Paul: 시네마틱 분양가 총정리 + 가격 맞히기 + 1분 총정리 세 편이 매 단지 기본. 숨은 한 줄은 요청할 때만):
   ① 시네마틱 분양가 총정리(나레이션 없음) `scripts/shorts/make_gen.py <키>` — `CFG`에 단지 추가(`slow=True`, `bridge`는 사이트 글 브릿지 숫자, 기준 예 `trivn`·`firstion`), `SHORTS_OUT=… python3 make_gen.py <키> <초…>`로 정지 화면 확인 → 렌더 → `<out>-shorts.mp4`·`<out>-thumbnail.png`
   ② 가격 맞히기 `scripts/shorts/make_quiz.py quiz/<키>.json` (tts → stills 확인 → render)
   ③ **1분 총정리** `scripts/shorts/make_brief.py brief/<키>.json` — 현금 → 예상프리미엄 → 입지 → 단지·평면 → 모집공고 속 유의사항(개수 제한 없음). JSON 쓰는 법·재료 모으기(`brief_assets.py`)는 `scripts/shorts/README.md` '1분 총정리', 기준 예 `brief/trivn-gaheung.json`. Google Earth 캡처·Pexels 실사 영상은 브라우저가 될 때만 넣고, 안 되면 Mapbox 위성(city·area)으로 대신한다.
   각각 썸네일 포함. ffprobe 길이, `-af volumedetect` 음량, 정지 화면을 직접 본다.
   **속도(2026.12.02 Paul, `docs/shorts-speed-2026-12.md`)**: ① 시네마틱 약 45초(생성기 기본 `pace` 0.85), ② 가격 맞히기 약 45초(나레이션 +39%), ③ 1분 총정리 **최대 60초**(넘으면 `make_brief.py`가 렌더를 멈춘다) — 유의사항은 개수를 채우지 않고 **유해시설·이례적 조항·특수 조건만**, 현금은 계약금·직접 낼 중도금·잔금 같은 핵심 숫자 2~3개로 짧게. 종류별 개정 후 첫 영상은 6단계 보고에 `[새 속도 첫 샘플 — 확인 부탁드립니다]`를 쓰고 영상을 `SendUserFile`로 보낸 뒤 그 문서 표에 기록한다.
4. 모든 이미지·정지 화면은 Read로 열어 글자 잘림·겹침을 확인하고, 사이트 글은 390px 폭 스크린샷으로 순서를 확인한다.

## 4. 어사이드 전달물 저장 (Paul 컴퓨터 우선)
- 위치: `G:\내 드라이브\Aside 작업용 폴더\브동산 청약\YYYY-MM-DD 단지명 (slug)\` (드라이브 '브동산 청약' 폴더, id `1s1qEU2ykR2P8UCC25OLgbu0foKssSEoX`).
- 파일: `00_읽어주세요.txt`(올릴 순서·네이버 제목·카테고리·태그·대표사진), `01_네이버원고.html` + `이미지\NN_<파일명>`(원고 img src도 `이미지/NN_<파일명>`), `02_쇼츠1-분양가총정리.mp4`·`02_쇼츠1-썸네일.png`, `03_쇼츠2-가격퀴즈.mp4`·`03_쇼츠2-썸네일.png`, `04_쇼츠3-1분총정리.mp4`·`04_쇼츠3-썸네일.png`, `05_쇼츠-업로드-정보.txt`(영상 3편의 제목·설명·해시태그·고정 댓글).
- 방법: 결과물을 `/mnt/user-data/outputs/<slug>/`에 위 이름으로 모으고 `device_commit_files`로 쓴다(폴더는 자동 생성, 원본 화질 그대로). 쓴 뒤 `device_list_dir`로 파일 수·크기를 대조한다.
- 컴퓨터가 응답하지 않으면(한 번 재시도 후) Google Drive 커넥터 `create_file`로 같은 구조를 만든다(파일당 약 3.1MB 한도 — 넘는 영상은 3MB 이하로 다시 인코딩해 올리고 원본은 `SendUserFile`로 대화에 남긴다).
- `naver-html/`·`shorts-upload/`에 새 파일을 커밋하지 않는다(작업 원본으로 `naver-html/<slug>.html`이 필요하면 CLAUDE.md 규칙대로).

## 4-1. 교차링크 (2026.11.28, 기준 `docs/cross-linking.md`)
- 네이버 원고 맨 아래(면책 문구 바로 위)에 3D 집들이 칸: `python3 scripts/3d/apply_naver_cta.py naver-html/<slug>.html` (2026.12.3 Paul — 예시 3D 이미지 + '3D로 평면 확인하기' 링크. 이 이미지도 드라이브 `이미지/` 폴더에 원고 순서대로 넣는다).
- 네이버 원고 결론의 홈페이지 링크 문장 바로 뒤에 한 줄: `<p>이 단지에 당첨되면 언제 얼마가 필요한지는 <a href="https://www.brandongsan.com/calc/cash-plan.html?apt=<slug>">브동산 계산기</a>에서 바로 계산해 볼 수 있습니다.</p>`
- `05_쇼츠-업로드-정보.txt` 맨 위에 '교차링크 할 일' 블록: ① 각 쇼츠 '관련 동영상' = 같은 권역 최신 미분양 랭킹 본편(없으면 채널 최신 가로 영상) ② 네이버 클립은 '정보 스티커 → 블로그'로 이 단지 네이버 글 ③ 다 올린 뒤 `06_업로드주소.txt`에 주소 적기.
- `06_업로드주소.txt`(빈 양식: 유튜브 쇼츠 1·2·3 / 네이버 블로그 글 / 네이버 클립)를 폴더에 함께 넣는다.
- 회차 시작 때(2단계 전): `device_list_dir`로 '브동산 청약' 최근 14일 폴더의 `06_업로드주소.txt`를 보고, 유튜브 주소가 채워졌는데 사이트 글에 영상이 없거나 **사이트 글의 영상 주소와 다르면**(재업로드로 주소가 바뀐 경우) `python3 scripts/embed_video.py <slug> <주소...>`로 넣는다(이번 회차 push에 포함, 보고에 한 줄). 폴더에 `00_[재업로드 요청]` 파일이 있으면 어사이드가 [완료]를 붙인 뒤의 주소를 쓴다.

## 5. 배포 (회차당 push 한 번)
- 완성된 단지만 커밋, 관리번호를 `scripts/applyhome-processed.json`에 추가. `~/.secrets/`, `scripts/beodongsan/kbcache.json` 등 캐시, `*-result.json`, `__pycache__` 커밋 금지.
- 커밋 trailer는 이 세션의 저자 표기를 따른다. push 직전 `git fetch origin main` → 바뀌었으면 merge 후 등록 파일 4종을 대조 → `git push origin HEAD:main`.
- 1~4분 뒤 글·이미지 URL 200 확인. Vercel 'rate limited'면 다시 push하지 않고 보고한다.

## 6. 보고 (이 대화로, 한국어 존댓말, 짧게)
- 새 공고 없음: `MM.DD 오전|오후 청약 확인 — 신규 공고 없음` 한 줄.
- 있으면 단지마다: 단지명·지역, 84㎡ 평균 분양가, 예상 프리미엄(금액 먼저, 판정 괄호), 1순위 날짜, 사이트 글 주소, 컴퓨터 폴더 경로, 확인 필요 사항(미공개 평면 등). 다음 회차로 넘긴 공고가 있으면 그 이름.
