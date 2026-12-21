# 청약 제작 대기열·인수 메모 (2026-12-21 갱신)

처리 완료: 괴정역 푸르지오 더 센트럴(No.143, 12/20). 규칙: 한 회차 최대 2단지, 접수일 빠른 순, 취소분·잔여세대 제외.

## 대기열 (모두 접수 12/28 시작, 장안 솔렌시아만 12/31)
1. 검단 서해그랑블 라비에 (2026000616, 인천 검단구 왕길동, 620세대 중 일반 289, 84A 229·84B 224·84C 167 총세대, 최고가 5.998/5.918/5.994억, 입주 2030.10, 시행 더시온·시공 서해종합건설, 특공 12/28·1순위 12/29·발표 1/7·계약 1/18~20, 공식 https://www.검단서해그랑블라비에.com) — 가중평균·층별 가격은 공고 PDF(getAtchmnfl.do?...atchmnflSeqNo=2050508&atchmnflSn=6)에서 계산
2. 엘리프 진주 (2026000641, 경남)
3. 에르노 클래식 청주 (2026000569, 충북, 접수 12/28~31)
4. 지웰 엘리움 양주 덕계역 2회차 (2026000642, 경기)
5. 수원당수지구 B-3블록 공공분양 (2026000648, 경기)
6. 장안 솔렌시아 (2026000613, 서울, 접수 12/31~1/6, 공고 12/21)

## 작업 방식 메모
- 사이트 글은 `posts/busan-goejeong-prugio-central.html`을 틀로(점수·비교단지·가격표 부분만 교체). 네이버 원고·쇼츠·카드뉴스는 `scripts/shorts/brief/goejeong-brief.json`(+`make_brief.py`·`brief_assets.py`)과 `scripts/cardnews/cheongyak.py`로. 사이트 잠금 중이라 `brief`에 `"no_link": true`.
- 모델: `scripts/beodongsan/model.py`(calc, hh, pk, cv, man_txt), 차트 `make_naver_charts.py`. 84㎡ 없는 단지(59㎡ 전용)는 59㎡ 기준.
- 국토부 실거래 API는 클라우드 컨테이너에서 막힘 → Paul 컴퓨터 `device_bash`의 curl로 조회(키는 GitHub Secrets/Paul 쪽 보관, 컨테이너 ~/.secrets는 환경 교체 시 사라짐). 실거래는 KB 일반거래가 보완용이다.
- Mapbox 토큰은 `list_public_tokens_tool`의 pk. 비밀 파일은 커밋하지 않는다.
- 푸시 후 vercel.json이 스키마를 어기면 모든 배포가 실패한다(redirects 항목에 임의 속성 금지). 배포 뒤 라이브 URL 200과 닫힌 URL 307을 확인한다.
