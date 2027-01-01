# BRAND INSIGHT 한 편 만들기 — 런북 (2026.12.1, EP.01 기준)

> **Paul 2026.12.1 지시: "앞으로 일정에 맞게 자동 게시하고 구글 드라이브에 저장까지."**
> 작업지시서(「브동산 BRAND INSIGHT 브랜드 마케팅 콘텐츠 제작 및 운영 작업지시서 Ver.1.0」)의 STEP 06 '운영자 승인'은 생략한다.
> 검수(아래 7단계)를 통과하면 **사이트 글을 바로 push**하고, 나머지는 **구글 드라이브**에 원본 화질로 저장한 뒤 Paul께 짧게 보고한다.
> 작업지시서 원문은 Paul이 갖고 있고, 제작에 필요한 기준은 이 런북에 옮겨 적었다. 이 런북과 작업지시서가 다르면 **통합 지침서 → CLAUDE.md → 이 런북 → 작업지시서** 순서로 앞의 것이 이긴다.

한 편 = **심층 리서치 1 + 사이트 글 1(배포) + 네이버판 원고 1(사이트 원문 기반, 순서·표현 절반 이상 변경) + 메인 영상 1(16:9, 2분 30초 안팎) + 숏폼 2(9:16, 30~45초) + 카드뉴스 1세트(6~8장)** = 7건.
기준 예시는 `ep01/`(메인 `main.py`, 숏폼 `shorts.py`, 카드 `cards.py`, 썸네일 `thumbs.py`, 글 조립 `assemble.py`, 리서치 `research.md`)이고, 공용 코드는 `lib/`(`vid.py` 영상 엔진, `ov.py` 화면 요소, `gfx.py` 글꼴·그래프, `paths.py` 경로, `commons_dl.py` 위키미디어 받기)다.

## 일정과 순서 (작업지시서 16장 주 3편 → 2026.12.2 Paul: 주 2편)
- **매주 수요일 베트남 02:00 제작, 04:00 사이트 push**(2026.12.15 Paul: 주 2편→주 1편; 04:05 묶음 배포에 실린다)에 한 편씩 만든다(EP.01 2026.12.1 화, EP.02 12.2 수). 청약홈 공고가 목(약 24%)·금(약 57%)에 몰려(브동산 청약 글 2025~ 62건 기준) 그 이틀을 피했다. 예약은 Paul과의 브동산 대화(send_later)로 들어오고 회차마다 다음 회차를 예약한다. **수 02:00 회차는 만들어 커밋만 하고(드라이브 저장 포함), 04:00 회차 예약 메시지가 fetch·병합 후 push·작업로그·보고를 한다.** 회차마다 다음 주 수요일 02:00 예약을 먼저 건다. 다음 편 번호 = `posts-data.js`에 있는 `brand-insight-NN-` 중 가장 큰 NN + 1.
- 라인업(작업지시서 4장, 순서는 검색 트렌드·소스 확보 결과에 따라 바꿀 수 있다 — 바꾸면 보고에 이유를 적는다):

| EP | 제목(2026.12.2 Paul 확정) | 핵심 학습 | slug(제안) |
|---|---|---|---|
| 01 | 왜 비싸야 더 잘 팔릴까? | 베블런 효과, 프리미엄 가격 | brand-insight-01-why-expensive-sells (게시) |
| 02 | 브랜드는 왜 매장을 미술관처럼 만들까? | 공간 브랜딩, 경험 마케팅 | brand-insight-02-store-as-museum |
| 03 | 진짜 부자는 왜 로고를 숨길까? 조용한 럭셔리의 비밀 | 브랜드 정체성, 지위 신호 | brand-insight-03-quiet-logo |
| 04 | 우리는 물건값을 내는 걸까, 이름값을 내는 걸까? | 브랜드 자산, 가격 프리미엄 | brand-insight-04-ten-times-price |
| 05 | 상자가 더 비싸 보이는 이유, 언박싱은 설계된 경험이다 | 감각 브랜딩, 패키지 전략 | brand-insight-05-luxury-box |
| 06 | 코스트코 멤버십, 왜 입장료를 낼까? | 멤버십, 고객 충성도 | brand-insight-06-costco-membership |
| 07 | 세계적인 로고는 왜 점점 단순해질까? | 브랜드 식별 자산 | brand-insight-07-simple-logos |
| 08 | 리브랜딩은 왜 욕을 먹을까? | 리브랜딩, 브랜드 일관성 | brand-insight-08-rebranding-backlash |
| 09 | 명품 브랜드는 왜 호텔을 지을까? | 브랜드 확장, 브랜드 희석 | brand-insight-09-branded-residences |
| 10 | 레드불은 음료일까, 미디어일까? | 콘텐츠 마케팅 | brand-insight-10-red-bull-media |
| 11 | 무인양품은 왜 로고가 없을까? | 브랜드 철학, 차별화 | brand-insight-11-muji |
| 12 | 제네시스는 왜 따로 만들었을까? | 브랜드 아키텍처 | brand-insight-12-genesis |
| 13 | 에르메스는 왜 기다림을 팔까? | 희소성, 유통 전략 | brand-insight-13-hermes-scarcity |
| 14 | 스타벅스는 비싸도 왜 갈까? | 브랜드 포지셔닝 | brand-insight-14-starbucks |
| 15 | 래미안·자이·힐스테이트, 브랜드값은 있을까? | 부동산 브랜드 프리미엄 | brand-insight-15-apartment-brand |

- **제목 규칙(2026.12.19 Paul)**: 짧고 구체적으로 — 브랜드·검색어를 앞에 두고 질문 하나로 끝낸다(부제·학술어 없음). EP.06~15 제목을 위 표처럼 줄였다(EP.01~05는 이미 나간 제목 유지). 아래 옛 문장은 EP.05 이전 기준이다.
- 제목은 위 표 그대로 쓴다(Paul이 3안 중 고름). 숫자를 넣지 않았으니 리서치 결과에 맞춰 바꿀 필요가 없다. 사이트 글 h1은 표 제목 뒤에 부제(" — 핵심 학습 분석")를 붙여도 된다.
- 겹침 주의: EP.03은 EP.01의 '로고 크기' 연구(Han·Nunes·Drèze 2010)를 다시 설명하지 말고 링크로 넘긴다. EP.13은 EP.01과 같은 버킨 사진을 쓰지 않고 유통·구매 이력·공급 통제 쪽으로 각도를 잡는다. EP.15는 브동산 청약 데이터(사이트 글)와 이어 준다.
- EP.15 다음은 만들지 않는다: "라인업 15편 완료 — 다음 라인업 필요(초기 10편 성과 분석 포함, 작업지시서 17장)"를 보고하고 끝낸다.

## 0. 준비 (새 세션마다)
- 저장소: `git fetch origin main && git merge origin/main`. `CLAUDE.md`(최우선)와 통합 지침서 `docs/brond-master-guide.md`, 이 런북을 먼저 읽는다.
- 작업 폴더: `export BI_WORK=/home/claude/bi/epNN` 아래 `src/commons`, `src/pexels`, `tts`, `out`, `work`, `cards`, `site/images/<slug>`. 스크립트는 `scripts/brand-insight/epNN/`(ep01을 복사해 고친다)에 두고 커밋한다(소스 사진·영상·tts·out은 커밋하지 않는다).
- 글꼴: `/tmp/fonts/Pretendard-{ExtraBold,Bold,SemiBold,Medium,Regular,Light}.otf`(raw.githubusercontent.com `orioncactus/pretendard` 또는 `https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/public/static/`), `/tmp/nanum/NanumGothic-{Regular,Bold,ExtraBold}.ttf`(`google/fonts` ofl/nanumgothic, 막히면 `cdn.jsdelivr.net/gh/google/fonts@main/ofl/nanumgothic/`). 나눔고딕에는 è 같은 글자가 없다 — Hermès·Drèze는 Pretendard로 쓰거나 한글로 적는다.
- `pip install --break-system-packages edge-tts pillow numpy playwright && python3 -m playwright install chromium`, ffmpeg.
- 나레이션: edge-tts `ko-KR-InJoonNeural`. 이 환경에서는 **`SSL_CERT_FILE=/root/.ccr/ca-bundle.crt`와 `proxy=os.environ['HTTPS_PROXY']`가 있어야** 붙는다(`lib/vid.py`의 `tts()`가 처리). 메인 `+8% -3Hz`, 숏폼 `+16%`. 숫자는 한글로 풀어 쓴 문장을 tts용으로 따로 넣는다(`lines=[(자막, 읽을 문장)]`).
- 효과음: `scripts/shorts/sfx.py`(`vid.py`가 불러 쓴다). 카드: `scripts/cardnews/cardkit.py`.

## 1. 심층 리서치 (`epNN/research.md`, 작업지시서 6장)
핵심 질문·배경 / 시장 현황 / 대표 브랜드 사례 2~4개 / 마케팅 이론 3~5개(한글·영문, 최초 연구자·논문 서지까지) / 실제 전략·실행 / 매출·가격·수익성 데이터 / 성공 요인·실패 사례 / 한계·리스크 / 다른 산업 시사점 / 브랜드·부동산 실무 적용 / 참고문헌 / **사진·영상 소스 목록(라이선스 표)**.
- 숫자마다 출처와 기준일. 연차보고서·IR·논문·공신력 있는 언론 우선. 회사 공식 발표와 외부 추정(예: 모건스탠리 추정치)을 구분해 적는다. 확인 못 한 숫자는 쓰지 않는다(EP.01에서 '7.8%'처럼 출처를 못 찾은 숫자는 뺐다).
- 기업이 스스로 하는 설명은 "○○ 설명에 따르면"으로 단다. 언론 해석은 매체명을 단다.

## 2. 사진·영상 소스 (작업지시서 10장 + 통합 지침 1장 5번)
- **위키미디어 공용**: 셸에서 API를 부르면 429가 난다 → **Claude in Chrome**으로 `commons.wikimedia.org` 탭을 열고 `javascript_tool`에서 같은 도메인 `fetch('/w/api.php?action=query&...&format=json')`로 검색·`imageinfo`(extmetadata: Artist, LicenseShortName, 크기)를 본다. 파일은 셸에서 `lib/commons_dl.py <목록.json> <폴더>`(upload.wikimedia.org, User-Agent, 20초 간격, 폭이 크면 표준 폭 1920 썸네일)로 받는다. 특별 표기 문구를 요구하는 파일은 뺀다.
- **Pexels**: 셸에서 403 → Chrome에서 `pexels.com` 탭, `fetch('/search/videos/<q>/?orientation=landscape')`(세로는 `portrait`) → `__NEXT_DATA__`에서 id·파일이름만 짧게 꺼낸다. 파일은 셸에서 `https://videos.pexels.com/video-files/<id>/<파일이름>`. 다른 도메인 fetch는 막히니 페이지를 옮겨 가며 한다. 받은 목록은 `epNN/pexels_list.txt`.
- 금지: 브랜드 로고·광고 영상·공식 홈페이지 사진의 임의 사용, 연예인·공인 사진, 생성형 AI 이미지(통합 지침 — 출처를 밝힌 실사만; 개념 설명은 직접 그린 그래픽으로), 구글 어스를 썸네일·표지에.
- 스톡 영상이 특정 브랜드처럼 보이면 화면에 `자료 화면 · ○○ 공방 아님`처럼 밝힌다(EP.01). 사진은 장면·카드마다 저작자·라이선스 표기.
- 그래프는 단일 축(이중 축 금지), 흑백 + 황동 `#C8A45C`, 출처·기준일을 그림 안에.

## 3. 사이트 글 (`posts/<slug>.html`, 작업지시서 7장)
- 구성: 호기심 제목 → 핵심 질문 → 실제 사례 → 이론·학술 배경 → 데이터·그래프 → 성공 요인 → 실패·한계 → 실무 시사점 → 브동산 종합 인사이트 → 참고문헌. 한글 3,500~5,000자(공백 제외), 평서형(~다), 전문용어 한·영 병기, 데이터 기준 시점 표기.
- 틀: 기존 브랜드 글 `<head>`를 가져와 조립(`ep01/assemble.py`, 본문은 `$BI_WORK/site/body.html`). 이미지는 `posts/images/<slug>/`, 대표 `thumb.jpg`(`python3 scripts/build_thumbs.py`로 확인), 새 페이지 후 `python3 scripts/apply_brand_icons.py`.
- 등록: `posts-data.js` 맨 위(category `brand`, tag `BRAND INSIGHT EP.NN`, title, date, url, thumb, preview), `feed.xml` item(category 브랜드이야기, pubDate 게시 시각) + lastBuildDate, `sitemap.xml`. 다른 BRAND INSIGHT·브랜드이야기 글의 '관련 포스팅' 목록에 새 글을 최신순으로 넣는다.
- 광고 문의 카드·쿠팡 카드는 넣지 않는다(브랜드 글). 본문에 네이버 링크 금지.
- Playwright로 390px·1280px 화면을 찍어 가로 넘침·이미지 잘림을 본다.

## 4. 네이버판 원고 (`01_네이버원고.html`) — Paul 2026.12.1 개정
> 따로 쓰는 짧은 공부 에세이는 쓰지 않는다. **사이트 원문 내용을 그대로 살리되, 순서와 표현을 절반 이상 바꾼 네이버판**을 만든다(사이트 글과 중복 문서가 되지 않게). 기준 예: EP.01 드라이브 폴더의 `01_네이버원고.html`.
- 바꾸는 법: ① 문체를 해요체로(사이트는 평서형) ② 첫 사례·장 순서를 바꾼다(EP.01: 실패 사례 버버리 → 에르메스 → 샤넬 → 롤렉스 → 실험 → 개념 → 시장 숫자 → 공통점·위험 → 부동산 → 체크리스트) ③ 문장을 새로 쓰고, 표·목록으로 묶을 곳은 묶는다 ④ 맨 앞에 굵은 두 문장(검색 미리보기) → 회색 바이라인 → 제목 → '먼저 결론 세 줄'.
- 확인: 사이트 본문과 글자 유사도(difflib) 0.5 미만, 사이트와 똑같은 문장 거의 없음, 네이버판의 숫자는 모두 사이트 원문(=research.md)에 있는 숫자.
- 제목은 사이트와 다르게, 구분자 ` | `(예: `명품은 왜 값을 올려도 더 잘 팔릴까? | 에르메스·샤넬·롤렉스·버버리로 본 프리미엄 가격 전략`). 태그 12~15개.
- 이미지: 사이트 이미지 전부를 본문 순서대로 `01_네이버원고-이미지/NN_<이름>`(가로 ≤1000px, ≤400KB)로 두고 원고의 img src도 그 경로로. 그래프는 폰 폭(1000×1000, 글씨 26px 이상)으로 다시 그린다. 사진 아래 회색 출처 줄(저작자·라이선스)은 빼지 않는다.
- 나눔고딕, 표는 4열 이하, 문단 2~3문장. 지어낸 경험·일화 금지, 쿠팡 링크 금지, 링크는 맨 끝 원문(개별 글 주소) 1개. 맨 아래 주요 출처·사진 출처·면책 한 줄.

## 5. 메인 영상 (16:9, 1920×1080, 작업지시서 9장) — `epNN/main.py`
- 2분 30초 안팎(90초~3분). Hook(0~10초 질문) → Background → Case Study → Theory(+데이터) → Insight → Ending(결론·질문) → 엔드카드(브동산 워드마크).
- 장면 = `dict(bg=('video'|'image'|'color', …), lines=[(자막, tts)], ov=[…], credit=…, grade=…)`. 실사 영상·사진·모션그래픽을 섞고 사진 슬라이드쇼처럼 만들지 않는다. 숫자 장면에는 출처.
- `python3 epNN/main.py tts`(길이 확인) → `preview <장면>:<초> …`(정지 화면 확인) → `render`. 끝나면 장 시작 시각으로 유튜브 챕터를 만든다.
- 썸네일 `epNN/thumbs.py`(실사 + 짧은 질문, 구글 어스·로고 금지).

## 6. 숏폼 4편 (EP.06부터, 이전 편은 2편 — 2026.12.19 Paul: 긴 영상 1 + 쇼츠 더 많이) (9:16, 1080×1920, 각 30~45초, 작업지시서 11장) — `epNN/shorts.py`
- A: 대중적 호기심(의외의 전략·반전), B: 이론 하나를 사례로(저장 가치). 첫 1~3초에 질문, 인트로 없음. 메인 영상을 자르지 말고 따로 짠다. 끝 장면에 '본편에서 더 보기'.
- 숏폼 4편 = A 호기심 질문 · B 이론 · C 사례 반전 · D 부동산·한국 연결(청약 글로 이어 줌). 편마다 장면 소재를 겹치지 않게 나눈다. `python3 epNN/shorts.py A|B|C|D tts|preview|render`.
- **나레이션 속도(2026.12.19 Paul, 지금보다 1.1배)**: 메인 `vid.MAIN_RATE`(+19%, 이전 +8%), 숏폼 `vid.SHORTS_RATE`(+53%, 이전 +39%). EP.06부터 적용하고 기존 영상은 다시 만들지 않는다. **EP.06 첫 영상은 보고에 `[새 속도 첫 샘플 — 확인 부탁드립니다]`를 쓰고 `SendUserFile`로 보낸다.**
- **속도(2026.12.02 Paul)**: 나레이션 `vid.SHORTS_RATE`(+39%, 이전 +16%의 1.2배), 장면 머무름은 `vid.fast_shorts(S)`로 0.55배, 줄 간격 `vid.SHORTS_TL`. 새 편 `shorts.py`는 ep02를 복사해 이 세 줄을 그대로 쓴다. 빨라져 30초보다 짧으면 장면을 늘리지 말고 대본을 한두 줄 보탠다. 개정 후 첫 숏폼은 보고에 `[새 속도 첫 샘플 — 확인 부탁드립니다]`를 쓰고 영상을 보낸다(`docs/shorts-speed-2026-12.md`).

## 7. 카드뉴스 (1080×1350, 6~8장, 작업지시서 12장) — `epNN/cards.py`
1 대표 이미지+제목 / 2 핵심 질문 / 3 사례 A / 4 사례 B / 5 이론 / 6 데이터 / 7 실무 인사이트 / 8 결론 + 브동산. 한 장에 메시지 하나, 사진·도식 위주, 쪽 번호·워드마크·사진 출처, 마지막 장 투자 권유 아님.

## 8. 검수 (STEP 06 대신 Claude가 직접)
- 사실: research.md의 숫자·인용과 글·영상·카드의 숫자가 같은지 하나씩 대조. 단정이 지나친 문장(예: "진짜 부자는 로고를 숨긴다")은 연구가 말한 범위로 고친다.
- 화면: 메인·숏폼 장면마다 정지 화면 시트, 카드 8장, 썸네일 3장을 직접 열어 잘림·겹침·자막 가림을 본다. 영상은 ffprobe(길이·해상도)와 음량(평균 약 −16dB).
- 저작권: 모든 사진·영상의 원본 URL·저작자·라이선스가 research.md 표와 글 하단 '사진 출처'에 있는지.
- 하나라도 못 고치면 그 편은 push하지 않고(미완성 세트 금지) 보고한다.

## 9. 게시와 전달
- **사이트**: 사이트 잠금 중에는 커밋 전에 `python3 scripts/lockdown_cheongyak_only.py`를 실행한다(12.30 EP.06이 잠금 없이 공개된 일 재발 방지, 이때는 URL이 홈으로 307이면 정상) → 커밋(메시지 끝 Co-Authored-By) → push 직전 `git fetch origin main`, 바뀌었으면 병합 후 등록 파일 대조 → push 한 번 → 1~3분 뒤 글·이미지 URL 200 확인(처음 404면 재시도, Vercel 'rate limited'면 다시 push하지 않는다).
- **드라이브**(Paul 컴퓨터 `jhi`, `device_commit_files`, 원본 화질): `G:\내 드라이브\Aside 작업용 폴더\브동산 BRAND INSIGHT\YYYY-MM-DD BRAND INSIGHT EPNN <제목, ?·: 등 뺀 것> (<slug>)\`
  `00_읽어주세요.txt` · `01_네이버원고.html` + `01_네이버원고-이미지/` · `02_메인영상.mp4`+`-썸네일.jpg` · `03_숏폼A.mp4`+썸네일 · `04_숏폼B.mp4`+썸네일 · `05_업로드정보.txt`(유튜브·클립 제목·설명(원문 URL)·챕터·해시태그·고정 댓글, 카드 캡션) · `06_업로드주소.txt`(빈 칸) · `07_카드뉴스/01~08.png` · `08_심층리서치.md`(내부용).
  25MB 넘는 파일은 `SendUserFile`로 file_uuid를 받아 `fileUuid`로 쓴다. 쓴 뒤 `device_list_dir`로 크기를 확인한다.
- 사이트 글이 아직 안 올라간 상태로 드라이브에 먼저 넣었다면 `00_읽어주세요.txt` 맨 위에 `[사이트 게시 대기]` 줄을 넣고, 게시를 확인한 뒤 그 줄을 지운다.

## 10. 보고 (한국어 존댓말, 결론부터, 짧게)
편 번호·제목, 사이트 주소(200 확인), 메인 영상 길이, 숏폼 2편 제목, 드라이브 폴더 이름, 확인하지 못한 것. 다음 편 예정(요일·주제) 한 줄.

## 네이버판 글 구성 (2026.01.01 Paul 지시, 항상 적용)
- 네이버판에는 '먼저 결론 세 줄' 같은 청약 언박싱식 요약 블록을 넣지 않는다. 굵은 첫 두 문장(질문) → 바이라인 → 제목 → 사진 → 짧은 도입 1~2문장 → 질문형 소제목 본문 → '브동산의 결론'(짧은 마무리) → 원문과 출처 순서로 쓴다(기준: EP.04, EP.06 수정본).

## 네이버판 섹션 간격 (2026.01.01 Paul 지시, 항상 적용) — 번호 항목 사이를 눈에 보이게 띄운다
- 네이버 에디터는 붙여넣을 때 h2 margin 같은 CSS를 무시해서 번호 항목이 붙어 보인다. 원고를 만든 뒤 `python3 scripts/brand-insight/lib/naver_spacing.py <원고.html>`을 꼭 실행한다(빈 줄 + 가는 구분선 + 빈 줄 + 제목, 사진 출처 줄 아래 한 줄 띄움, 여러 번 실행해도 같음).
- 소제목은 질문형으로 쓰고, 끝은 '브동산의 결론'. EP.01~06에 적용했고 어사이드에게 수정 발행을 지시했다(드라이브 `00_지시 브랜드 네이버 구성·간격 수정 발행 (2027-01-01).txt`).
