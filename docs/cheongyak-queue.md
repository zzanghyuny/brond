# 청약 제작 대기열·인수 메모 (2026-12-21 갱신)

처리 완료: 괴정역 푸르지오 더 센트럴(No.143, 12/20), 검단 서해그랑블 라비에(No.144, 12/22). 하루·회차 제한 없음(Paul 12/22): 남은 단지를 모두 만든다. 규칙: 한 회차 최대 2단지, 접수일 빠른 순, 취소분·잔여세대 제외.

## 대기열 (모두 접수 12/28 시작, 장안 솔렌시아만 12/31)
1. 검단 서해그랑블 라비에 (2026000616, 인천 검단구 왕길동, 620세대 중 일반 289, 84A 229·84B 224·84C 167 총세대, 최고가 5.998/5.918/5.994억, 입주 2030.10, 시행 더시온·시공 서해종합건설, 특공 12/28·1순위 12/29·발표 1/7·계약 1/18~20, 공식 https://www.검단서해그랑블라비에.com) — 공고 PDF 확인(2026-12-21): 지하3~지상36층 6개동 620세대 전부 일반분양 대상(특별 331·일반 289), 주차 지하 866+지상 8, 전매제한 6개월(비규제·상한제 미적용·재당첨제한 없음), 계약금 5%(1,000만+30일 내)·중도금 60% 6회(2027.04.27~2030.01.28)·잔금 35%. 가중평균 분양가 84A 5.98억·84B 5.90억·84C 5.97억, 전체 5.95억(층별 5.816~5.998억). 공식 사이트(xn--c79ax1al2i8sf8co86bwja37q08l3m3b.com)는 쿠키 챌린지(AES, 매 요청 갱신)와 비정상 응답으로 curl 수집이 불안정 → 조감도·배치도는 Paul 컴퓨터 Chrome(claude-in-chrome)으로 페이지 캡처하거나 도면 파일을 직접 받아야 함. 비교단지는 인천 서구·검단 84㎡(KB 일반거래가) 스캔 필요(comp_scan.py)
2. 엘리프 진주 (2026000641, 경남)
3. 에르노 클래식 청주 (2026000569, 충북, 접수 12/28~31)
4. 지웰 엘리움 양주 덕계역 2회차 (2026000642, 경기)
5. 수원당수지구 B-3블록 공공분양 (2026000648, 경기)
6. 장안 솔렌시아 (2026000613, 서울, 접수 12/31~1/6, 공고 12/21)

## 작업 방식 메모
- **제작 키트(2026-12-22)**: `python3 scripts/beodongsan/cheongyak_kit.py scripts/beodongsan/specs/<slug>.py model charts register post naver brief`. spec 예: `specs/incheon-geomdan-seohae-larvie.py`(가격표·점수·비교단지·문구를 값으로 채움). 이어서 `brief_assets.py`(MAPBOX_TOKEN=list_public_tokens_tool pk) → `make_brief.py … tts` → `make_brief.py …`(렌더) → `scripts/cardnews/cheongyak.py`(글꼴 Pretendard를 /tmp/fonts에 jsdelivr로 받아 둠, `overview.jpg`·`sizeup.jpg`·`sat.jpg` 필요) → 드라이브 패키징·`device_commit_files` → `lockdown_cheongyak_only.py` → push 1회.
- 공식 사이트가 쿠키 챌린지(AES, 요청마다 갱신)를 걸면 `fetch2.py`처럼 응답에서 toNumbers 값을 꺼내 openssl aes-128-cbc로 풀어 CUPID 쿠키를 넣고 여러 번 재시도한다.
- 국토부 실거래 API 키는 컨테이너에 없다. Paul 컴퓨터 device_bash에서 조회(키 값은 대화에서 쓴 것을 재사용하되 저장소에 쓰지 않는다). 인천 검단구 법정동코드는 28290.
- 사이트 글은 `posts/busan-goejeong-prugio-central.html`을 틀로(점수·비교단지·가격표 부분만 교체). 네이버 원고·쇼츠·카드뉴스는 `scripts/shorts/brief/goejeong-brief.json`(+`make_brief.py`·`brief_assets.py`)과 `scripts/cardnews/cheongyak.py`로. 사이트 잠금 중이라 `brief`에 `"no_link": true`.
- 모델: `scripts/beodongsan/model.py`(calc, hh, pk, cv, man_txt), 차트 `make_naver_charts.py`. 84㎡ 없는 단지(59㎡ 전용)는 59㎡ 기준.
- 국토부 실거래 API는 클라우드 컨테이너에서 막힘 → Paul 컴퓨터 `device_bash`의 curl로 조회(키는 GitHub Secrets/Paul 쪽 보관, 컨테이너 ~/.secrets는 환경 교체 시 사라짐). 실거래는 KB 일반거래가 보완용이다.
- Mapbox 토큰은 `list_public_tokens_tool`의 pk. 비밀 파일은 커밋하지 않는다.
- 푸시 후 vercel.json이 스키마를 어기면 모든 배포가 실패한다(redirects 항목에 임의 속성 금지). 배포 뒤 라이브 URL 200과 닫힌 URL 307을 확인한다.

## 지웰 엘리움 양주 덕계역 2회차 — 12/23 08:47 회차 조사 메모 (제작 미완, 다음 회차가 이어서)
- 공고 2026000642, 총 1,595세대(1회차 1,355 / 2회차 240, 100세대 이상이라 제작 대상). 2회차는 **전용 49.9922㎡ 한 타입 240세대**(특별 132·일반 108, 최하층 8), 공급금액 2.87억(101동 2층)~최고 3.51억, 입주 2029.04, 시행 신영피에프브이제3호·시공 대방산업개발, 접수 특공 12/28·1순위 12/29·2순위 12/30·발표 1/6·서류 1/15~16·계약 1/18~20, 전매제한 6개월(수도권 성장관리권역), 비규제·상한제 미적용. 납부 계약금 5%(계약 시 500만 + 30일 내) 중도금 60%(15%씩 4회 27.04~28.09) 잔금 35%.
- 공고 PDF: https://sales.g-well.co.kr/yjdg/home/img/gong_02.pdf (69쪽, 컨테이너 curl 가능, pdftotext -layout). 공급금액 표는 텍스트 287행 부근부터.
- 공식 사이트 https://sales.g-well.co.kr/yjdg/ (컨테이너 curl 가능). 이미지: home/img/business_img_n.jpg(조감), plan_img_n.jpg(조경 조감·커뮤니티 광장), block_img_n.jpg(배치도), community_img.jpg, location_img1_n.jpg(입지), map_img.jpg(오시는 길), premium_img.jpg, gonggo_img_n.jpg, unit/49.jpg(2회차 49㎡ 평면). 1회차 84A·B·C·122A·B 평면은 2회차가 아니라 제외.
- 비교단지 난점: comp_scan.py는 --kw를 무시하고 지역 인자도 '양주시'가 남양주까지 잡는다. KB에 양주 49㎡ 일반거래가가 없고 옥정센트럴파크푸르지오(2016.12, 1,862세대) 59㎡ 3.67억만 보였다. 49㎡ 기준 비교는 KB 49㎡가 있는 같은 생활권(덕계·덕정·옥정·의정부 호원)을 `kb.py`/`kb_detail.py`로 직접 찾아야 한다. 없으면 59㎡ 환산 대신 '49㎡ 비교 불가' 사유를 글에 밝히고 국토부 실거래로 보완.

