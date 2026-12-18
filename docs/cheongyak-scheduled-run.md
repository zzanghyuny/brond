# 브동산 청약 예약 회차 지시서 (3시간마다 — 매일 02:47·05:47·08:47·11:47·14:47·17:47·20:47·23:47 베트남 시간, 2026.12.03 Paul)

2026.11.28 Paul 결정: 청약 자동 글 배포는 클라우드 새 세션이 아니라 **Paul과의 브동산 대화 세션 안에서** 예약 메시지(send_later)로 돈다. 결과 보고는 그 대화로 오고, 결과물은 Paul 컴퓨터(`jhi`)의 구글 드라이브 동기화 폴더에 바로 저장한다. 예약 메시지는 "이 문서를 읽고 그대로 하라"만 담고, 절차는 이 문서가 기준이다. 충돌하면 `CLAUDE.md`가 이긴다.


## ⚠ 사이트 잠금 모드 (Paul 2026.12.18, 애드센스 승인 대응 — 모든 규칙보다 우선)
- 사이트는 **청약 언박싱 글만** 공개한다. 교통·도시이야기·미분양 랭킹·브랜드·공간·공매·강남·통계 등 다른 시리즈, 줍줍찬스·맞춤단지·시뮬레이터·3D 집들이 페이지는 닫혀 있다(vercel.json 임시 리디렉션). 이 시리즈의 새 글은 만들지 않는다.
- 청약 언박싱 글에는 **내부·외부 링크를 넣지 않는다**: 쿠팡 카드·대가성 문구, 3D CTA, 영상 칸(embed_video), 관련 포스팅, 교차링크, 본문 링크 모두 넣지 않는다(`apply_coupang.py`·`apply_cta.py`·`embed_video.py` 실행 금지).
- 새 글을 등록한 뒤 push 전에 `python3 scripts/lockdown_cheongyak_only.py`를 실행한다(여러 번 돌려도 같은 결과, 새 글의 링크·광고 블록을 걷어낸다).
- 해제·되돌리기는 Paul이 지시할 때만(잠금 커밋 revert).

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
- **취소분·조합원 취소분·부적격 취소분·잔여세대 등 소규모 재공급은 만들지 않는다**(Paul 2026.12.18 '취소분 이런 거는 하지 말자, 3세대 의미도 없어, 새 단지만'). 처리 목록에도 넣지 않고 보고에 한 줄만 적는다.
- 이미 '공고 전' 글이 있는 단지는 새 글 대신 그 글을 공고 기준으로 갱신(폴더 이름 끝 ` — 수정 발행`).
  - 단, 네이버에 이미 올라간 단지면 네이버는 **새 글로** 발행하게 `00_읽어주세요`에 적는다(2026.12.3 Paul — 기존 글 수정 금지, 제목 앞이나 첫 줄에 `M월 D일 입주자모집공고 기준`).
- 한 회차 최대 2단지(접수일이 빠른 순). 나머지는 processed에 넣지 않고 다음 회차로 넘긴다.
- 새 공고가 없으면 아무것도 바꾸지 않고 6단계 한 줄 보고만 한다.

## 3. 단지마다 한 세트 (빠지면 그 단지는 미완성 — push하지 않는다)
1. **사이트 글** `posts/<slug>.html`: realestate-post 스킬 1-1번 배치. 비교단지는 `scripts/beodongsan/comp_scan.py`로 전수 스캔 후 고정 기준(같은 생활권 이웃 1 + 가까운 중심권 신축 대단지 1), 후보 표 포함. 오피스텔 84는 아파트 59와 비교 후 ×0.9. 커버 = `chart-map-naver.png`(입지 개략도). 공식 홈페이지 이미지(조감도·위치도·배치도·동호수·평면 전부·커뮤니티) 최대한. 광고 문의 카드 금지. 등록: `posts-data.js`, `posts-manifest.json`(cover_candidates = 개략도 URL), `sitemap.xml`, `feed.xml`, `apply_coupang.py`, `scripts/3d/apply_cta.py posts/<slug>.html`(맨 아래 3D 집들이 칸, 2026.12.3), `scripts/build_thumbs.py`(목록 카드 대표사진).
2. **네이버 원고**: `naver-html/goyang-hanshin-thehue-firstone.html`과 똑같은 양식. 대표사진은 입지 개략도. 섹션 5는 공식 이미지를 **번호 없이** 쭉 나열한 뒤 청약 일정 인포그래픽. 예상 프리미엄은 금액 먼저, 판정은 괄호(`+5,960만 (저평가)`). 표는 `scripts/naver_tables_to_png.py`로 PNG.
3. **쇼츠 1편 = 1분 총정리만** (2026.12.18 Paul 재확인: 한 회차 = 사이트 글 + 네이버 원고 + 쇼츠 1편 + 카드뉴스. 가격 맞히기·분양가 총정리는 만들지 않는다)
   `scripts/shorts/make_brief.py brief/<키>.json` — 현금 → 예상프리미엄 → 입지 → 단지·평면 → 모집공고 속 유의사항. JSON 쓰는 법·재료 모으기(`brief_assets.py`)는 `scripts/shorts/README.md` '1분 총정리', 기준 예 `brief/trivn-gaheung.json`. Google Earth 캡처·Pexels 실사 영상은 브라우저가 될 때만, 안 되면 Mapbox 위성으로 대신한다. **최대 60초**(넘으면 렌더가 멈춘다), 유의사항은 유해시설·이례적 조항·특수 조건만, 현금은 핵심 숫자 2~3개.
   **썸네일(2026.12.18 Paul 확정 = N안)**: 도시이야기 썸네일 문법 — 검정 바탕, 맨 위 가운데 '브동산' 작은 워드마크(+황동 짧은 선, 유튜브 쇼츠 하단 제목·우측 버튼에 가리지 않는 위치), 지역 라벨, 큰 흰 단지명 2줄, 조감도 풀폭 띠, 하단 큰 황동 '예상 프리미엄 알려줄게', 맨 아래 작은 캡션 '1분 총정리 · 84㎡ 분양가, 적정할까?'. 금액은 넣지 않는다. `make_brief.py brief/<키>.json thumb`(렌더 때 자동 생성). 예전 M·O안·'1분이면 끝' 안은 쓰지 않는다.
   영상은 ffprobe 길이, `-af volumedetect` 음량, 정지 화면을 직접 본다.
4. **카드뉴스(2026.12.18 Paul 추가·설계)**: 주제는 **'예상 프리미엄 분석방법'** — 브동산 적정분양가 산정 모형으로 계산해 나가는 과정을 한 장씩 보여 준다. 첫 장 표지 제목 = `예상 프리미엄 분석방법`(단지명·84㎡ 분양가 병기, 금액은 마지막에). 구성(8장 안팎, 사이트 글과 같은 숫자):
   ① 표지 → ② 지도 한 장에 SITE와 비교단지 2곳의 위치가 함께 보이게(Mapbox, '개략'·`© Mapbox © OpenStreetMap` 표기, 선정 기준 한 줄) → ③ 교통 비교(역·간선도로·터미널 거리, 점수) → ④ 생활·교육 비교 → ⑤ 상품 비교(공식 조감도·평면 사진을 SITE와 비교단지 나란히, 세대수·연식·브랜드) → ⑥ 종합평점과 평점 보정 → ⑦ 연령 보정과 보정가격 두 개의 평균 = 적정가격(브릿지) → ⑧ 예상 프리미엄(금액 먼저, 판정 괄호)과 다음 행동(사이트 글·계산기 링크).
   생성기는 `scripts/cardnews/cheongyak.py`(`docs/cardnews-plan.md` 청약 절). 저장 위치 드라이브 `07_카드뉴스\`.
5. 모든 이미지·정지 화면은 Read로 열어 글자 잘림·겹침을 확인하고, 사이트 글은 390px 폭 스크린샷으로 순서를 확인한다.

## 4. 어사이드 전달물 저장 (Paul 컴퓨터 우선)
- 위치: `G:\내 드라이브\Aside 작업용 폴더\브동산 청약\YYYY-MM-DD 단지명 (slug)\` (드라이브 '브동산 청약' 폴더, id `1s1qEU2ykR2P8UCC25OLgbu0foKssSEoX`).
- 파일: `00_읽어주세요.txt`(올릴 순서·네이버 제목·카테고리·태그·대표사진), `01_네이버원고.html` + `이미지\NN_<파일명>`(원고 img src도 `이미지/NN_<파일명>`), `02_쇼츠-1분총정리.mp4`·`02_쇼츠-썸네일-M·N·O.png`, `07_카드뉴스\`, `05_쇼츠-업로드-정보.txt`(영상 1편의 제목·설명·해시태그·고정 댓글).
  - 네이버 원고 맨 아래에 '같이 보면 좋은 글'(링크 카드 1개, 2026.12.18 Paul 기본): 같은 지역 가장 최근 청약 단지 네이버 글(주소는 해당 폴더 `06_업로드주소.txt`)을 골라 `01_네이버원고.html` 끝에 칸 제목+대상(제목·주소)을 적고, `00_읽어주세요.txt`에 "맨 아래 같이 보면 좋은 글에 이 주소를 링크 카드로 붙여 주세요"를 쓴다. 대상이 없으면 칸을 생략한다.
- 방법: 결과물을 `/mnt/user-data/outputs/<slug>/`에 위 이름으로 모으고 `device_commit_files`로 쓴다(폴더는 자동 생성, 원본 화질 그대로). 쓴 뒤 `device_list_dir`로 파일 수·크기를 대조한다.
- 컴퓨터가 응답하지 않으면(한 번 재시도 후) Google Drive 커넥터 `create_file`로 같은 구조를 만든다(파일당 약 3.1MB 한도 — 넘는 영상은 3MB 이하로 다시 인코딩해 올리고 원본은 `SendUserFile`로 대화에 남긴다).
- `naver-html/`·`shorts-upload/`에 새 파일을 커밋하지 않는다(작업 원본으로 `naver-html/<slug>.html`이 필요하면 CLAUDE.md 규칙대로).

## 4-1. 교차링크 (2026.11.28, 기준 `docs/cross-linking.md`)
- 네이버 원고 맨 아래(면책 문구 바로 위)에 3D 집들이 칸: `python3 scripts/3d/apply_naver_cta.py naver-html/<slug>.html` (2026.12.3 Paul — 예시 3D 이미지 + '3D로 평면 확인하기' 링크. 이 이미지도 드라이브 `이미지/` 폴더에 원고 순서대로 넣는다).
- 네이버 원고 결론의 홈페이지 링크 문장 바로 뒤에 한 줄: `<p>이 단지에 당첨되면 언제 얼마가 필요한지는 <a href="https://www.brandongsan.com/calc/cash-plan.html?apt=<slug>">브동산 계산기</a>에서 바로 계산해 볼 수 있습니다.</p>`
- `05_쇼츠-업로드-정보.txt` 맨 위에 '교차링크 할 일' 블록: ① 각 쇼츠 '관련 동영상' = 같은 권역 최신 미분양 랭킹 본편(없으면 채널 최신 가로 영상) ② 네이버 클립은 '정보 스티커 → 블로그'로 이 단지 네이버 글 ③ 다 올린 뒤 `06_업로드주소.txt`에 주소 적기.
- `06_업로드주소.txt`(빈 양식: 유튜브 쇼츠 가격 맞히기·1분 총정리 / 네이버 블로그 글 / 네이버 클립)를 폴더에 함께 넣는다.
- 회차 시작 때(2단계 전): `device_list_dir`로 '브동산 청약' 최근 14일 폴더의 `06_업로드주소.txt`를 보고, 유튜브 주소가 채워졌는데 사이트 글에 영상이 없거나 **사이트 글의 영상 주소와 다르면**(재업로드로 주소가 바뀐 경우) `python3 scripts/embed_video.py <slug> <주소...>`로 넣는다(이번 회차 push에 포함, 보고에 한 줄). 폴더에 `00_[재업로드 요청]` 파일이 있으면 어사이드가 [완료]를 붙인 뒤의 주소를 쓴다.

## 5. 배포 (회차당 push 한 번)
- 완성된 단지만 커밋, 관리번호를 `scripts/applyhome-processed.json`에 추가. `~/.secrets/`, `scripts/beodongsan/kbcache.json` 등 캐시, `*-result.json`, `__pycache__` 커밋 금지.
- 커밋 trailer는 이 세션의 저자 표기를 따른다. push 직전 `git fetch origin main` → 바뀌었으면 merge 후 등록 파일 4종을 대조 → `git push origin HEAD:main`.
- 1~4분 뒤 글·이미지 URL 200 확인. Vercel 'rate limited'면 다시 push하지 않고 보고한다.

## 6. 보고 (이 대화로, 한국어 존댓말, 짧게)
- 새 공고 없음: `MM.DD 오전|오후 청약 확인 — 신규 공고 없음` 한 줄.
- 있으면 단지마다: 단지명·지역, 84㎡ 평균 분양가, 예상 프리미엄(금액 먼저, 판정 괄호), 1순위 날짜, 사이트 글 주소, 컴퓨터 폴더 경로, 확인 필요 사항(미공개 평면 등). 다음 회차로 넘긴 공고가 있으면 그 이름.
