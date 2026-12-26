# 공매 브리핑 — '이번 주 수도권 공매' 운영 절차 (2026.11.29)

> **2026.12.26 Paul 지시로 중지.** 자동 수집(`.github/workflows/gongmae.yml`의 schedule)과 금요일 발행을 멈췄다. 다시 시작하려면 workflow의 schedule 주석을 풀고 금요일 정기 작업을 새로 만든다.

작업지시서 원본: https://claude.ai/artifact/SLRJVHxjJD3L3b6Mzc9qdm (범위·글 구성·하지 않는 것·4주 판단 기준)

## 한 줄 요약
매주 **목요일 23:00(KST)** GitHub Actions가 다음 주(월~일)에 입찰이 끝나는 온비드 공매(서울·경기·인천 아파트·오피스텔, 매각)와 KB 시세를 받아 계산하고, 결과 JSON을 `gongmae-data` 브랜치에 쌓는다. **금요일 아침**에 Claude가 그 JSON으로 사이트 글·네이버 원고를 쓰고, `check.py`로 숫자를 대조한 뒤 발행한다. AI는 숫자를 계산하지 않는다.

## 파일
| 경로 | 내용 |
|---|---|
| `scripts/gongmae/collect.py` | 수집·매칭·계산. `--probe`는 API별 원본 1페이지만 저장 |
| `scripts/gongmae/check.py` | 글의 금액·비율이 JSON 표기(`*_txt`, `%`)와 같은지 대조 |
| `scripts/gongmae/test_collect.py` | 가짜 응답 오프라인 테스트(코드 고친 뒤 실행) |
| `scripts/gongmae/build_post.py` | 주간 JSON → 사이트 글·그래프·썸네일·등록 항목 |
| `.github/workflows/gongmae.yml` | 목요일 23:00(KST) 자동 실행 + 수동 실행(week·probe 입력). 대상 주 = 실행 시각 +4일이 속한 주(목→다음 주, 예약이 하루 늦어도 같은 주) |
| 브랜치 `gongmae-data` | `YYYY-wNN.json`, `latest.json`, `cache/`(실거래 월별 캐시). Vercel 배포 꺼 둠(`vercel.json` git.deploymentEnabled) |

인증키: 저장소 Secrets `DATA_GO_KR_KEY`(공공데이터포털 일반 인증키 Decoding, 2026.11.29 등록). 키는 저장소·대화에 쓰지 않는다.

## 사용하는 API (공공데이터포털, 2026.11.29 명세 확인)
| API | 엔드포인트 | 쓰는 필드 |
|---|---|---|
| 온비드 부동산 물건목록 | `B010003/OnbidRlstListSrvc2/getRlstCltrList2` | cltrMngNo, pbctCdtnNo, onbidCltrNm, cltrUsg*Nm, lctnSdnm/Sggnm/EmdNm, ltnoPnu, bldSqms, apslEvlAmt, lowstBidPrcIndctCont, usbdNft, cltrBidBgngDt/EndDt, alcYn, batcBidYn |
| 온비드 물건 입찰결과목록 | `B010003/OnbidCltrBidRsltListSrvc2/getCltrBidRsltList2` | pbctStatCd(0010 낙찰·0011 유찰·0012 취소), scfbAmt, apslPrcCtrsScfbPrcRto, vldBddrNope |
| 국토부 아파트 매매 실거래가 | `1613000/RTMSDataSvcAptTrade/getRTMSDataSvcAptTrade` | sggCd, umdNm, jibun, aptNm, excluUseAr, dealAmount(만원), deal*, cdealType |
| 국토부 오피스텔 매매 실거래가 | `1613000/RTMSDataSvcOffiTrade/getRTMSDataSvcOffiTrade` | 같음(offiNm) |
| 행정안전부 법정동코드 | `1741000/StanReginCd/getStanReginCdList` | region_cd(앞 5자리 = 시군구), PNU가 없는 물건용. 결과는 `cache/lawd.json` |

## 계산 규칙
- 대상: 발행 주 월~일에 입찰이 끝나는 물건. 제외: 지분(alcYn=Y), 일괄입찰, 감정가·최저가 없음/비공개. 제외 건수는 JSON `counts.excluded`.
- **시세 기준(2026.11.29 변경)**: ① KB 일반거래가 — 물건 지번주소와 KB 단지 지번주소가 정확히 같고 전용면적 ±1.5㎡인 타입(`scripts/beodongsan/kb.py` 재사용, 브동산 적정가 모형의 기준가와 같은 소스) ② 없으면 국토부 실거래 중앙값. 국토부 실거래 API는 GitHub(해외 서버)에서 'HTTP_ERROR 04'로 막혀 있다(2026.11.29 확인, 1주 전 승인된 API도 동일). JSON `market.source`·`market_sources`에 어느 소스를 썼는지 남는다.
- 위치 찾기: 물건 PNU(19자리) → 시군구코드 + 지번. **PNU가 비어 있는 물건이 많아(2026.11.29 확인)** 그때는 물건명 주소에서 읍면동 바로 뒤 지번을 읽고 시군구 코드는 법정동코드 API로 찾는다(`market.matched_by`). 지번이 같고, 법정동 이름이 같고, 전용면적 ±3㎡인 최근 12개월 실거래(해제 거래 제외)의 **중앙값**. 단지명으로 추측해서 맞추지 않는다. 못 맞추면 시세 비교 없음.
- 최저가율 = 최저입찰가 ÷ 감정가, 시세 대비 = 최저입찰가 ÷ 실거래 중앙값(소수 첫째 자리 %). 금액 표기는 만 원 반올림(`4억 2,345만`).
- **순위(아파트·오피스텔 각 TOP10) = 최저가가 감정가의 50% 이상인 물건 중** 시세 대비 낮은 순(Paul 2026.11.29). 50% 미만은 낙찰자가 떠안는 부담(임차인 보증금 등)이 있을 가능성이 커 순위에 넣지 않고 `deep_discount`(최저가율 낮은 순 5개, 전체 건수 `counts.deep_discount_total`)로 따로 둔다. 글에는 '많이 유찰된 물건' 표로 **가격만** 싣고 "가격이 크게 내려간 데는 이유가 있는 경우가 많으니 공고문의 임차인·권리 내용을 꼭 확인하세요"를 붙인다.
- `fail_count`(온비드 usbdNft)는 **이번 공고 안의 유찰 횟수**다. 압류재산은 0회로 나와도 이미 감정가의 50%까지 내려온 경우가 많다(2026.11.29 첫 수집에서 확인). 글에는 최저가율을 중심으로 쓰고, 유찰 횟수를 쓸 땐 '이번 공고 기준'이라고 밝힌다. 거래 3건 미만은 `few_deals: true` → 글에 '거래 적음'. 시세 없는 유찰 2회 이상 물건(50% 이상만)은 `no_market_failed2plus`(최대 5).
- 지난주 결과: 낙찰·유찰·취소 건수, 낙찰가율(감정가 대비) 중앙값.
- **출처 표기(2026.12.4)**: w50 수집부터 GitHub에서 국토부 실거래 API가 열려(실거래 매칭 51건) KB 시세가 없는 물건은 실거래 중앙값으로 순위에 들어온다. 생성기 4종(build_post·build_naver·build_shorts·cardnews/gongmae)은 물건마다 출처를 따로 적는다 — KB면 'KB 시세의 N%', 실거래면 '실거래가의 N%' + '실거래 n건 · 거래 적음'(3건 미만). 제목도 1위 물건의 출처대로(`최저입찰가 X(실거래가의 N%)`). 함수는 `build_post.py`의 `mlabel`·`mdeals`·`mdetail`.

## 왜 목요일 수집·금요일 발행인가 (Paul 2026.12.1)
- 압류재산 공매(물량의 대부분)는 **월 14:00 입찰 시작 → 수 17:00 마감 → 목 개찰**로 돈다(2026-w50: 수 17시 마감 105건 중 97건이 압류재산). 다음 주 물건은 한 주 전부터 온비드에 올라와 있다.
- 목요일 밤에 모으면 ① 다음 주 입찰 물건과 ② 이번 주 개찰 결과(월~목)를 한 번에 잡는다. 금요일 아침 글 → 독자는 주말에 공고문·감정평가서·현장을 보고 월요일 14시 시작에 맞춰 보증금을 준비한다.

## 글 구성 (2026.12.1 개정, 시험 글 미리보기 https://claude.ai/artifact/TpAw88m1si3aiFUZhBKXnS)
아파트·오피스텔을 나눠 **각 TOP10**(`top_by_kind`, `collect.py`의 `TOP_PER_KIND`, 그래프는 각 상위 5곳). 4장 'TOP3 자세히'에서 종류별 1~3위를 큰 사진·온비드 번호·입찰 전 확인할 것과 함께 다룬다(Paul 2026.12.1). 물건마다 온비드 사진(`thnlImgUrlAdr`에서 `downloadImageKind`를 뺀 원본, 긴 변 720px로 줄여 `posts/images/<slug>/p-apt-N.jpg`·`p-offi-N.jpg`)을 붙이고 '사진: 온비드(한국자산관리공사)'를 밝힌다. 사진을 못 받으면 칸만 비운다(`--no-photo`로 끌 수 있음). 표 대신 폰 폭에 맞춘 카드 목록(사진 + 시세 대비 막대 + 최저입찰가·KB 시세·감정가·마감). 같은 물건이 한 주에 여러 회차로 나오면(오전 유찰 → 오후 재입찰 등) 순위에는 가장 낮은 회차 하나만 두고 '같은 주 다른 회차 n번'으로 적는다. 네이버 원고는 종류별 TOP3를 사진 + 짧은 글로, 4~10위는 4열 표(→ 그림)로. 제목: `수도권 - 12월 2주 공매 아파트·오피스텔 TOP10 | <아파트 1위> 아파트, 최저입찰가 X(KB 시세의 N%)`.

## 주간 절차(금요일 아침 — 정기 작업 '브동산 공매 브리핑 주간 발행', 매주 금 7:37 베트남 = 9:37 KST)
목요일 23:00(KST) 수집이 끝난 JSON으로 사이트 글·네이버 원고·쇼츠 2편(유튜브 쇼츠·네이버 클립)·카드뉴스 10장을 **한 번에** 만들어 **묻지 않고** 배포한다(Paul 2026.12.1 "자동수집하고 매주 배포", 12.2 "카드뉴스·쇼츠·클립도 같이 동시에").

1. **데이터**: `git fetch origin gongmae-data` → `git show origin/gongmae-data:latest.json`. `week.start`가 **다음 주 월요일**(오늘+3일)이어야 한다. 아니면(목요일 수집 실패·지연) 1시간 뒤 한 번 더 보고, 그래도 아니면 발행하지 않고 "공매 데이터 수집 안 됨(GitHub Actions gongmae-weekly 확인 필요)"을 보고한다. `counts.candidates`가 0이거나 `top_by_kind`가 비면 발행하지 않고 보고.
   - JSON을 `tmp/gongmae.json`으로 꺼낸다(`git show origin/gongmae-data:<파일> > tmp/gongmae.json`).
   - `top_by_kind`가 없는 옛 JSON이면 `python3 scripts/gongmae/collect.py --rerank tmp/gongmae.json`.
   - `market_sources.kb_reachable`이 false면 `python3 scripts/gongmae/collect.py --enrich tmp/gongmae.json`(KB는 키 없이 동작).
2. **회차 번호** No = `posts-data.js`의 `공매 브리핑 No.` 최댓값 + 1(처음이면 1). 같은 slug 글이 이미 있으면 이미 발행한 것이니 끝낸다(보고 없음).
3. **사이트 글**: 폰트 `/tmp/nanum/`(scripts/shorts/README.md의 curl 한 줄) → `python3 scripts/gongmae/build_post.py tmp/gongmae.json <No>` → `python3 scripts/gongmae/check.py posts/<slug>.html tmp/gongmae.json`(실패하면 배포하지 않고 보고). 사진 수(`사진 n/m`)가 절반 아래면 보고에 적는다(온비드 사진 서버 문제일 수 있음).
4. **네이버 원고**: `build_naver.py tmp/gongmae.json` → `check.py naver-html/<slug>.html tmp/gongmae.json`(**표를 그림으로 바꾸기 전에**) → `python3 scripts/naver_tables_to_png.py naver-html/<slug>.html posts/images/<slug> <slug>`. 쇼핑커넥트는 넣지 않는다(2026.12.02 Paul, `apply_naver_shop.py`는 남은 칸을 지우기만 함).
5. **쇼츠 2편(유튜브 쇼츠·네이버 클립 공통)**: `python3 scripts/gongmae/build_shorts.py tmp/gongmae.json` → `cd scripts/shorts && for k in apt offi; do python3 make_rank.py ../../tmp/gongmae-shorts/gongmae-$k.json tts && python3 make_rank.py ../../tmp/gongmae-shorts/gongmae-$k.json render; done`(edge-tts 필요: `pip install --break-system-packages edge-tts`). 종류별 TOP5, 온비드 사진 + 정보 띠 + 남자 나레이션(+39%), 45~50초. `/tmp/rank-out/gongmae-wNN-apt|offi.mp4` + 썸네일. 정지 화면 2~3장을 열어 글자 잘림을 본다.
6. **카드뉴스 10장**: 글꼴 `/tmp/fonts/Pretendard-*.otf`(cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/public/static/) → `python3 scripts/cardnews/gongmae.py tmp/gongmae.json tmp/gongmae-cards`. 표지 → 읽는 법 → 아파트 1~3위 → 오피스텔 1~3위 → 입찰 전 확인할 것 → 전체 순위 보기.
7. **등록**: `python3 scripts/gongmae/register.py <slug>`(posts-data.js·sitemap.xml·feed.xml·posts-manifest.json, `_entry.json` 삭제, apply_brand_icons 자동). 390px 폭으로 글을 열어 가로 넘침·사진 깨짐을 본다.
8. **배포**: `naver-html/<slug>.html`·`tmp/`는 커밋하지 않는다(나머지 글·이미지·등록 파일만). 커밋 → push 직전 `git fetch origin main`, 바뀌었으면 merge 후 등록 파일 대조 → push 한 번 → 1~3분 뒤 글·그래프·사진 URL 200 확인.
9. **드라이브**: `python3 scripts/gongmae/register.py <slug> --pack [--small]` → `tmp/drive/<YYYY-MM-DD M월 N주 수도권 공매 (slug)>/`(00 읽어주세요 · 01 네이버원고 · 이미지/ · 02·03 쇼츠+썸네일 · 04 쇼츠 업로드 정보 · 05_카드뉴스/ · 06 업로드주소)를 드라이브 `Aside 작업용 폴더/브동산 공매 브리핑`(id `18bLRX4ujd1Pdxo1V49QBxpqSknDuyXTu`)에 같은 이름 폴더로 올린다. Paul 컴퓨터가 연결돼 있으면 `--small` 없이 `G:\내 드라이브\Aside 작업용 폴더\브동산 공매 브리핑\`에 `device_commit_files`로 원본을 쓰고, 아니면 `--small`(영상을 2.9MB 이하로 다시 인코딩)로 묶어 Google Drive 커넥터 `create_file`로 올린 뒤 원본 영상 2편은 `SendUserFile`로 대화에 남긴다.
10. **보고**(한국어 존댓말, 결론부터): 아파트·오피스텔 1위(최저입찰가·KB 시세 %), 후보·순위 건수, 가장 빠른 마감, 사이트 주소(200 확인), 쇼츠 2편 길이·제목, 카드뉴스 장수, 드라이브 폴더, 사진 수, 확인 못 한 것.
11. 첫 4주는 TOP10 매칭 단지명(`market.complex`)이 물건명과 맞는지 눈으로 보고 이상하면 보고에 적는다.

## 운영 기록
- 2026.12.4(첫 발행 No.001, w50): 12.3(목) 23:00 예약 실행이 GitHub에서 아예 돌지 않았다(실행 기록 없음, latest.json은 11.30 수집본). 발행 회차가 `workflow_dispatch`(week=2026-12-07)로 수집을 다시 돌려 12.4 09:39 수집본으로 발행했다. 아파트 TOP10 중 1~7위가 실거래 1건 기준이었다(1~4위는 같은 건물, 온비드 물건명 '(유)갈현상가' ↔ 실거래 단지명 '유호루하스', 같은 지번 548·면적 일치).

## 금지
권리분석 판정('안전'·'추천'), 투자 권유·수익 약속, 물건별 개별 페이지, 원문 대량 복제. 고지 문구는 작업지시서 그대로.

## 첫 수집 기록 (2026.11.29, 2026-w49 리허설)
후보 215건(서울 오피스텔 93·경기 오피스텔 48·경기 아파트 31·인천 오피스텔 20·서울 아파트 14·인천 아파트 9), 제외 66건(최저가 비공개 56·일괄입찰 7·지분 3). 위치는 PNU 95건·물건명 주소 111건·실패 9건. KB 시세 매칭 102건, 50% 규칙 적용 후 TOP 대상 89건, 50% 미만 33건. GitHub에서 KB 접속 정상, 국토부 실거래 차단.
