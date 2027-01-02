/*
  포스팅 데이터 — 새 포스팅을 추가할 때는 이 배열에 객체 하나만 추가하면
  홈("최근 포스팅")과 해당 카테고리 페이지(청약·분양 / 브랜드이야기 / 호치민이야기)에
  자동으로 최신순으로 나타납니다. 순서는 상관없음 — date 기준으로 정렬됩니다.

  각 항목:
  - id        : 파일명과 동일한 슬러그 (참고용)
  - category  : "realestate" 또는 "brand" 또는 "space" 또는 "city"(도시이야기) (vietnam은 보관·비노출)
  - region    : realestate 전용, 2글자 지역명("서울"·"경기"·"인천"·"부산"·"경남" 등).
                brand 포스팅은 생략(비워둠). 청약·분양 페이지의 지역 서브카테고리
                필터와, 포스팅 제목 맨 앞의 "지역 - 단지명" 표기에 함께 쓰입니다.
  - tag       : 카드 상단 태그 문구 (예: "청약 언박싱 No.002")
  - title     : 포스팅 제목. realestate는 "지역 - 단지명 | 한줄평, 예상 프리미엄은 X"
                형식을 반드시 지킵니다(1억 이상은 "X.X억", 1억 미만은 "X천만").
  - date      : "YYYY-MM-DD" (정렬용, 반드시 이 형식)
  - dateLabel : 화면에 보여줄 날짜 문구 (예: "2026. 8. 27")
  - url       : 실제 포스팅 파일 경로 (posts/ 로 시작)
  - preview   : 카드에 보여줄 미리보기 HTML. <p> 1~2개 정도로,
                포스팅 도입부 ~ 핵심요약 수준까지만 담습니다.
                (전체 본문을 넣지 않아도 됩니다 — 어차피 카드 높이만큼만
                보이고 나머지는 흐림 효과로 가려집니다.)
*/

const POSTS = [
  { id: "fair-price-check-2026", category: "realestate", region: "전국", tag: "청약 언박싱 검증 노트", title: "전국 - 브동산 적정가는 얼마나 맞았나 | 접수 전에 판정한 46개 단지를 실제 청약 경쟁률과 맞춰 봤다", date: "2027-01-01", dateLabel: "2027. 1. 1", url: "posts/fair-price-check-2026.html", thumb: "posts/images/fair-price-check-2026/thumb.jpg", preview: `<p>접수 전에 저평가로 본 12곳 중 7곳, 고평가로 본 22곳 중 4곳이 1순위에서 1대 1을 넘겼다. 맞은 단지와 틀린 단지를 모두 공개하고, 모형이 무엇을 놓쳤는지 정리했다.</p>` },
  { id: "sudogwon-firstcome-20270101", category: "realestate", region: "수도권", tag: "미분양 랭킹 No.001", title: "수도권 - 미분양 선착순 단지 TOP58 | 지금 해볼 만한 단지가 있을까?, 1위 엘리프 검단 포레듀 예상 프리미엄은 +6,090만", date: "2027-01-01", dateLabel: "2027. 1. 1", url: "posts/sudogwon-firstcome-20270101.html", thumb: "posts/images/sudogwon-firstcome-20270101/thumb.jpg", preview: `<p>청약통장 없이 동·호수를 골라 계약할 수 있는 서울·경기·인천 미분양 선착순 단지 58곳을 브동산 모형으로 계산해 분양가 대비 증감률 순으로 정리했다. 1위는 엘리프 검단 포레듀(+10.0%, +6,090만)다.</p>` },
  { id: "unsold-stats-2026-11", category: "realestate", region: "전국", tag: "미분양 통계 No.002", title: "전국 - 11월 미분양 통계 | 6만 8,901호, 천안 6,896호로 1위·해운대구 +1,612호 최다 증가·오산 −386호 최다 감소", date: "2026-12-31", dateLabel: "2026. 12. 31", url: "posts/unsold-stats-2026-11.html", thumb: "posts/images/unsold-stats-2026-11/thumb.jpg", preview: `<p>2026년 11월말 전국 미분양 68,901호(+1,489호). 천안시 6,896호로 1위.</p><p>한 달 새 가장 많이 늘어난 곳은 해운대구(+1,612호), 가장 많이 줄어든 곳은 오산시(−386호).</p>` },
  {
    id: "goyang-changneung-s2",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.154",
    title: "경기 고양 - 고양창릉 S-2블록 공공분양 | 773세대 공급, 84㎡ 평균 분양가 8.36억, 예상 프리미엄 +3,800만",
    date: "2026-12-31",
    dateLabel: "2026. 12. 31",
    url: "posts/goyang-changneung-s2.html",
    thumb: "posts/images/goyang-changneung-s2/thumb.jpg",
    preview: `<p>경기 고양시 덕양구 도내동 고양창릉지구 S-2블록 LH 공공분양 773세대(지분적립형 284세대와 혼합 단지), 전용 84㎡ 가중평균 분양가 8.36억, 브동산 적정가 8.74억, 예상 프리미엄은 +3,800만이다. 브동산 판정은 저평가다. 접수 1월 25~27일.</p>`
  },
  {
    id: "guri-galmae-woomi-lean",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.153",
    title: "경기 구리 - 구리갈매역세권 우미 린 더 시그니처 | 734세대 공급, 84㎡ 평균 분양가 7.91억, 예상 프리미엄 +3,790만",
    date: "2026-12-30",
    dateLabel: "2026. 12. 30",
    url: "posts/guri-galmae-woomi-lean.html",
    thumb: "posts/images/guri-galmae-woomi-lean/thumb.jpg",
    preview: `<p>경기 구리시 구리갈매역세권 공공주택지구 S-1블록 734세대(일반 703·이주대책 31), 전용 84㎡ 가중평균 분양가 7.91억, 브동산 적정가 8.29억, 예상 프리미엄은 +3,790만이다. 브동산 판정은 저평가다. 1순위 1월 12일.</p>`
  },
  {
    id: "brand-insight-06-costco-membership",
    category: "brand",
    tag: "BRAND INSIGHT EP.06",
    title: "코스트코 멤버십, 왜 입장료를 낼까? 이중요금과 고객 충성도 분석",
    date: "2026-12-30",
    dateLabel: "2026. 12. 30",
    url: "posts/brand-insight-06-costco-membership.html",
    thumb: "posts/images/brand-insight-06-costco-membership/thumb.jpg",
    preview: `<p>멤버십 수수료 수익 59.07억 달러는 영업이익 116.85억 달러의 약 50.6%였다. 오이의 이중요금 이론과 프렐렉·로웬스타인, 아크스·블러머의 심리 연구, 2025년 한국 연회비 인상까지 코스트코의 입장료 구조를 분석했다.</p>`
  },
  { id: "gyeongnam-honam-jeju-firstcome-20261224", category: "realestate", region: "경남·호남·제주", tag: "미분양 랭킹 No.005", title: "경남·호남·제주 - 미분양 선착순 단지 TOP21 | 시세보다 싼 3곳은 어디?, 1위 창원자이 더 스카이 예상 프리미엄은 +7,430만", date: "2026-12-24", dateLabel: "2026. 12. 24", url: "posts/gyeongnam-honam-jeju-firstcome-20261224.html", thumb: "posts/images/gyeongnam-honam-jeju-firstcome-20261224/thumb.jpg", preview: `<p>청약통장 없이 동·호수를 골라 계약할 수 있는 경남·광주·전북·전남·제주 미분양 선착순 단지 21곳을 브동산 모형으로 계산해 분양가 대비 증감률 순으로 정리했다. 1위는 창원자이 더 스카이(+7.9%, +7,430만)다.</p>` },
  {
    id: "the-h-banpo124",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.152",
    title: "서울 반포동 - 디에이치 반포124 | 1801세대 공급, 84㎡ 평균 분양가 33.86억, 예상 프리미엄 +22.78억",
    date: "2026-12-24",
    dateLabel: "2026. 12. 24",
    url: "posts/the-h-banpo124.html",
    thumb: "posts/images/the-h-banpo124/thumb.jpg",
    preview: `<p>서울 서초구 반포동 일반분양 1,801세대(특별 930·일반 871), 반포주공1단지 재건축·분양가상한제. 전용 84㎡ 가중평균 분양가 33.86억, 브동산 적정가 56.64억, 예상 프리미엄은 +22.78억이다. 브동산 판정은 저평가다. 1순위 1월 5일(서울 2년 이상 거주).</p>`
  },
  {
    id: "seodaemun-forest-hill",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.151",
    title: "서울 홍은동 - 서대문포레스트힐 중앙하이츠 | 77세대 공급, 84㎡ 평균 분양가 12.43억, 예상 프리미엄 +9,240만",
    date: "2026-12-24",
    dateLabel: "2026. 12. 24",
    url: "posts/seodaemun-forest-hill.html",
    thumb: "posts/images/seodaemun-forest-hill/thumb.jpg",
    preview: `<p>서울 서대문구 홍은동 일반분양 77세대(특별 42·일반 35), 가로주택정비사업. 전용 84㎡E 16세대 가중평균 분양가 12.43억, 브동산 적정가 13.35억, 예상 프리미엄은 +9,240만이다. 브동산 판정은 저평가다. 1순위 1월 5일(서울 2년 이상 거주).</p>`
  },
  {
    id: "cheonan-parkdream-recent",
    category: "realestate",
    region: "충남",
    tag: "청약 언박싱 No.150",
    title: "천안 - 천안역 파크드림 리센트 | 267세대 공급, 84㎡ 평균 분양가 5.73억, 예상 프리미엄 -3,420만",
    date: "2026-12-24",
    dateLabel: "2026. 12. 24",
    url: "posts/cheonan-parkdream-recent.html",
    thumb: "posts/images/cheonan-parkdream-recent/thumb.jpg",
    preview: `<p>천안 서북구 성정동 일반분양 267세대(특별 145·일반 122), 전용 84㎡ A·B·C 세 타입. 84㎡ 가중평균 분양가 5.73억, 브동산 적정가 5.38억, 예상 프리미엄은 -3,420만이다. 브동산 판정은 고평가다. 1순위 1월 19일.</p>`
  },
  { id: "daegu-gyeongbuk-gangwon-firstcome-20261220", category: "realestate", region: "대구·경북·강원", tag: "미분양 랭킹 No.004", title: "대구·경북·강원 - 미분양 선착순 단지 TOP13 | 시세보다 싼 3곳은 어디?, 1위 힐스테이트 구미더퍼스트 예상 프리미엄은 +2,160만", date: "2026-12-20", dateLabel: "2026. 12. 20", url: "posts/daegu-gyeongbuk-gangwon-firstcome-20261220.html", thumb: "posts/images/daegu-gyeongbuk-gangwon-firstcome-20261220/thumb.jpg", preview: `<p>청약통장 없이 동·호수를 골라 계약할 수 있는 대구·경북·강원 미분양 선착순 단지 13곳을 브동산 모형으로 계산해 분양가 대비 증감률 순으로 정리했다. 1위는 힐스테이트 구미더퍼스트(+4.2%, +2,160만)다.</p>` },
  {
    id: "yeongdeungpo-xi-dignity",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.149",
    title: "서울 양평동 - 영등포자이 디그니티 조합원 취소분 | 4세대 공급, 84㎡ 평균 분양가 23.70억, 예상 프리미엄 +1,490만",
    date: "2026-12-23",
    dateLabel: "2026. 12. 23",
    url: "posts/yeongdeungpo-xi-dignity.html",
    thumb: "posts/images/yeongdeungpo-xi-dignity/thumb.jpg",
    preview: `<p>서울 영등포구 양평동1가 영등포자이 디그니티 조합원 취소분 4세대(59㎡ 2·84㎡ 2), 전용 84㎡ 평균 분양가 23.70억, 브동산 적정가 23.85억, 예상 프리미엄은 +1,490만이다. 브동산 판정은 적정이다. 1순위 1월 4일(서울 2년 이상 거주).</p>`
  },
  {
    id: "jangan-solensia",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.148",
    title: "서울 장안동 - 장안 솔렌시아 아파트 | 39세대 공급, 59㎡ 평균 분양가 8.50억, 예상 프리미엄 +3.69억",
    date: "2026-12-22",
    dateLabel: "2026. 12. 22",
    url: "posts/jangan-solensia.html",
    thumb: "posts/images/jangan-solensia/thumb.jpg",
    preview: `<p>서울 동대문구 장안동 330-6 민영 아파트 39세대(특별 21·일반 18), 전용 59㎡대 가중평균 분양가 8.50억, 브동산 적정가 12.19억, 예상 프리미엄은 +3.69억이다. 브동산 판정은 저평가다. 1순위 1월 4일(해당지역).</p>`
  },
  {
    id: "suwon-dangsu-b3",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.147",
    title: "수원 당수 - 수원당수 B-3블록 공공분양 | 394세대 공급, 84㎡ 평균 분양가 6.99억, 예상 프리미엄 +1.67억",
    date: "2026-12-22",
    dateLabel: "2026. 12. 22",
    url: "posts/suwon-dangsu-b3.html",
    thumb: "posts/images/suwon-dangsu-b3/thumb.jpg",
    preview: `<p>경기 수원시 권선구 금곡동·당수동 일원 LH 공공분양 394세대(특별 295·일반 99), 전용 84㎡ 가중평균 분양가 6.99억, 브동산 적정가 8.67억, 예상 프리미엄은 +1.67억이다. 브동산 판정은 저평가다. 1순위 12월 29일.</p>`
  },
  {
    id: "cheongju-erno-classic",
    category: "realestate",
    region: "충북",
    tag: "청약 언박싱 No.146",
    title: "충북 청주 - 에르노 클래식 청주 | 612세대 공급, 84㎡ 평균 분양가 5.46억, 예상 프리미엄 -1.16억",
    date: "2026-12-22",
    dateLabel: "2026. 12. 22",
    url: "posts/cheongju-erno-classic.html",
    thumb: "posts/images/cheongju-erno-classic/thumb.jpg",
    preview: `<p>충북 청주시 청원구 오창읍 양청리 일반분양 612세대(특별 375·일반 237), 전용 84㎡ A·B·C와 96㎡ A·B. 84㎡ 가중평균 분양가 5.46억, 브동산 적정가 4.30억, 예상 프리미엄은 -1.16억이다. 브동산 판정은 고평가다. 1순위 12월 30일.</p>`
  },
  {
    id: "jinju-elif-jinju",
    category: "realestate",
    region: "경남",
    tag: "청약 언박싱 No.145",
    title: "경남 진주 - 엘리프 진주 | 588세대 공급, 84㎡ 평균 분양가 5.29억, 예상 프리미엄 +6,370만",
    date: "2026-12-22",
    dateLabel: "2026. 12. 22",
    url: "posts/jinju-elif-jinju.html",
    thumb: "posts/images/jinju-elif-jinju/thumb.jpg",
    preview: `<p>경남 진주시 판문동 일반분양 588세대(특별 315·일반 273), 전용 84㎡ A·B·C와 소수 93·98㎡ 타입. 84㎡ 가중평균 분양가 5.29억, 브동산 적정가 5.92억, 예상 프리미엄은 +6,370만이다. 브동산 판정은 저평가다. 1순위 12월 29일.</p>`
  },
  {
    id: "incheon-geomdan-seohae-larvie",
    category: "realestate",
    region: "인천",
    tag: "청약 언박싱 No.144",
    title: "인천 검단 - 검단 서해그랑블 라비에 | 620세대 공급, 84㎡ 평균 분양가 5.95억, 예상 프리미엄 -7,110만",
    date: "2026-12-22",
    dateLabel: "2026. 12. 22",
    url: "posts/incheon-geomdan-seohae-larvie.html",
    thumb: "posts/images/incheon-geomdan-seohae-larvie/thumb.jpg",
    preview: `<p>인천 검단구 왕길동 일반분양 620세대(특별 331·일반 289), 전용 84㎡ A·B·C 세 타입. 84㎡ 가중평균 분양가 5.95억, 브동산 적정가 6.87억, 예상 프리미엄은 +9,260만이다. 브동산 판정은 저평가다. 1순위 12월 29일.</p>`
  },
  {
    id: "busan-goejeong-prugio-central",
    category: "realestate",
    region: "부산",
    tag: "청약 언박싱 No.143",
    title: "부산 사하 - 괴정역 푸르지오 더 센트럴 | 228세대 공급, 59㎡ 평균 분양가 5.33억, 예상 프리미엄 -5,070만",
    date: "2026-12-20",
    dateLabel: "2026. 12. 20",
    url: "posts/busan-goejeong-prugio-central.html",
    thumb: "posts/images/busan-goejeong-prugio-central/thumb.jpg",
    preview: `<p>부산 사하구 괴정동 괴정3구역 재건축, 총 757세대 중 일반분양 228세대(특별 125·일반 103). 전용 59㎡ 두 타입 228세대 가중평균 분양가 5.33억, 브동산 적정가 4.83억, 예상 프리미엄은 -5,070만이다. 브동산 판정은 고평가다. 1순위 12월 29일.</p>`
  },
  {
    id: "incheon-yeongjong-aether-xirene",
    category: "realestate",
    region: "인천",
    tag: "청약 언박싱 No.142",
    title: "인천 영종 - 영종 에테르자이 르네 | 438세대 공급, 84㎡ 평균 분양가 5.78억, 예상 프리미엄 -8,030만",
    date: "2026-12-18",
    dateLabel: "2026. 12. 18",
    url: "posts/incheon-yeongjong-aether-xirene.html",
    thumb: "posts/images/incheon-yeongjong-aether-xirene/thumb.jpg",
    preview: `<p>인천 영종구 운남동 영종하늘도시 A18블록, 총 438세대(특별 280·일반 158). 84㎡ 4개 타입 358세대 가중평균 분양가 5.78억, 브동산 적정가 4.98억, 예상 프리미엄은 -8,030만이다. 브동산 판정은 고평가다. 1순위 12월 29일.</p>`
  },
  {
    id: "iksan-yeongdeung-haemoro-eclime",
    category: "realestate",
    region: "전북",
    tag: "청약 언박싱 No.141",
    title: "익산 - 영등 해모로 에클라임 | 일반분양 393세대, 84㎡ 평균 분양가 5.01억, 예상 프리미엄 -2,460만",
    date: "2026-12-18",
    dateLabel: "2026. 12. 18",
    url: "posts/iksan-yeongdeung-haemoro-eclime.html",
    thumb: "posts/images/iksan-yeongdeung-haemoro-eclime/thumb.jpg",
    preview: `<p>익산 영등동 영등주공1단지 재건축, 총 607세대 중 일반분양 393세대(84㎡ 206세대). 가중평균 분양가 5.01억, 브동산 적정가 4.77억, 예상 프리미엄은 -2,460만이다. 브동산 판정은 고평가다. 1순위 12월 22일.</p>`
  },
  {
    id: "pyeongtaek-godeok-hillstate-elist-a31-a34-a35",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.140",
    title: "평택 - 힐스테이트 고덕엘리스트 A31·A34·A35BL | 2,122세대 3개 블록, 84㎡ 평균 분양가 5.61억, 예상 프리미엄 +1.42억",
    date: "2026-12-18",
    dateLabel: "2026. 12. 18",
    url: "posts/pyeongtaek-godeok-hillstate-elist-a31-a34-a35.html",
    thumb: "posts/images/pyeongtaek-godeok-hillstate-elist-a31-a34-a35/thumb.jpg",
    preview: `<p>평택 고덕국제신도시, A31·A34·A35BL 총 2,122세대(84㎡는 A31·A35 1,443세대, 일반분양 368세대). 가중평균 분양가 5.61억, 브동산 적정가 7.03억, 예상 프리미엄 +1.42억 (저평가).</p><p>특별공급 12월 22일 · 1순위 12월 23일 · 당첨 발표 2027년 1월 6일.</p>`
  },
  {
    id: "daejeon-doan-raon-private",
    category: "realestate",
    region: "대전",
    tag: "청약 언박싱 No.139",
    title: "대전 - 대전도안 라온프라이빗 | 도솔초 옆 264세대 전부 84㎡, 84㎡ 평균 분양가 6.95억, 예상 프리미엄 -1,960만",
    date: "2026-12-18",
    dateLabel: "2026. 12. 18",
    url: "posts/daejeon-doan-raon-private.html",
    thumb: "posts/images/daejeon-doan-raon-private/thumb.jpg",
    preview: `<p>대전 서구 도안동, 총 264세대 전부 전용 84㎡(일반분양 122세대). 가중평균 분양가 6.95억, 브동산 적정가 6.75억, 예상 프리미엄 -1,960만 (적정).</p><p>특별공급 12월 28일 · 1순위 12월 29일 · 당첨 발표 2027년 1월 6일.</p>`
  },
  { id: "sudogwon-firstcome-20261216", category: "realestate", region: "수도권", tag: "미분양 랭킹 No.001", title: "수도권 - 미분양 선착순 단지 TOP48 | 지금 해볼 만한 단지가 있을까?, 1위 엘리프 검단 포레듀 예상 프리미엄은 +6,090만", date: "2026-12-16", dateLabel: "2026. 12. 16", url: "posts/sudogwon-firstcome-20261216.html", thumb: "posts/images/sudogwon-firstcome-20261216/thumb.jpg", preview: `<p>청약통장 없이 동·호수를 골라 계약할 수 있는 서울·경기·인천 미분양 선착순 단지 48곳을 브동산 모형으로 계산해 분양가 대비 증감률 순으로 정리했다. 1위는 엘리프 검단 포레듀(+10.0%, +6,090만)다.</p>` },
  {
    id: "brand-insight-05-luxury-box",
    category: "brand",
    tag: "BRAND INSIGHT EP.05",
    title: "상자가 더 비싸 보이는 이유? 언박싱은 설계된 경험이다",
    date: "2026-12-16",
    dateLabel: "2026. 12. 16",
    url: "posts/brand-insight-05-luxury-box.html",
    thumb: "posts/images/brand-insight-05-luxury-box/thumb.jpg",
    preview: `<p>와인 병이 무거울수록 비싸고 좋다고 믿는 경향은 스페인 소비자 150명 설문으로 확인됐다. 애플의 느린 뚜껑·티파니 블루 상표·에르메스 주황 상자를 감각 마케팅과 감각 전이 이론으로 분석했다.</p>`
  },
  {"id": "daesin-haemoro-classium", "category": "realestate", "region": "부산", "tag": "청약 언박싱 No.138", "title": "부산 - 대신 해모로 클래시움 | 84㎡ 평균 분양가 7.58억, 예상 프리미엄 −1.24억", "date": "2026-12-14", "dateLabel": "2026. 12. 14", "url": "posts/daesin-haemoro-classium.html", "thumb": "posts/images/daesin-haemoro-classium/thumb.jpg", "preview": "<p>전용 84㎡ 202세대 가중평균 7억 5,781만원. 브동산 적정가 6억 3,378만원, 예상 프리미엄 −1.24억 (고평가). 12월 22일 1순위.</p>"},
  {"id": "siheung-geomo-a10", "category": "realestate", "region": "경기", "tag": "청약 언박싱 No.137", "title": "경기 - 시흥거모 A-10블록 공공분양 본청약 | 59㎡ 평균 분양가 4.63억, 예상 프리미엄 −6,290만", "date": "2026-12-13", "dateLabel": "2026. 12. 13", "url": "posts/siheung-geomo-a10.html", "thumb": "posts/images/siheung-geomo-a10/thumb.jpg", "preview": "<p>총 301세대 중 사전청약 191세대, 신규 특별 83세대, 일반 27세대다. 59형 평균 공급가는 4억 6,258만원, 브동산 적정가는 3억 9,964만원이다.</p>"},
  {"id": "ulsan-station-hillstate-riverfore", "category": "realestate", "region": "울산", "tag": "청약 언박싱 No.136", "title": "울산 - 힐스테이트 울산역리버포레 | 울주군 삼남읍 아파트 436세대, 84㎡ 평균 분양가 6.98억, 예상 프리미엄 −2.09억", "date": "2026-12-15", "dateLabel": "2026. 12. 15", "url": "posts/ulsan-station-hillstate-riverfore.html", "thumb": "posts/images/ulsan-station-hillstate-riverfore/thumb.jpg", "preview": "<p>전용 84㎡ 436세대 가중평균 6억 9,800만원. 브동산 적정가 4억 8,938만원, 예상 프리미엄 −2.09억. 브동산 판정은 고평가다. 12월 22일 1순위.</p>"},
  {"id": "centum-riverluce", "category": "realestate", "region": "부산", "tag": "청약 언박싱 No.135", "title": "부산 - e편한세상 센텀 리버루체 | 84㎡ 평균 분양가 8.12억, 예상 프리미엄 +2,930만", "date": "2026-12-12", "dateLabel": "2026. 12. 12", "url": "posts/centum-riverluce.html", "thumb": "posts/images/centum-riverluce/thumb.jpg", "preview": "<p>전용 84㎡ 93세대 가중평균 8억 1,235만원. 브동산 적정가 8억 4,169만원, 예상 프리미엄 +2,930만 (저평가). 12월 22일 1순위.</p>"},
  {
    id: "namhansanseong-hanshin-thehue-arkel",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.134",
    title: "경기 - 남한산성입구역 한신더휴 아르크엘 | 84㎡ 평균 분양가 13.78억, 예상 프리미엄 -3,730만",
    date: "2026-12-12",
    dateLabel: "2026. 12. 12",
    url: "posts/namhansanseong-hanshin-thehue-arkel.html",
    thumb: "posts/images/namhansanseong-hanshin-thehue-arkel/thumb.jpg",
    preview: `<p>성남 중원구 금광동, 총 236세대 중 140세대 일반분양. 전용 84㎡ 45세대 가중평균 13.78억, 브동산 적정가 13.40억, 예상 프리미엄 -3,730만 (적정).</p><p>특별공급 12월 21일 · 1순위 해당 22일, 기타 23일 · 당첨 발표 12월 31일.</p>`
  },
  {
    id: "brand-insight-04-ten-times-price",
    category: "brand",
    tag: "BRAND INSIGHT EP.04",
    title: "우리는 물건값을 내는 걸까, 이름값을 내는 걸까?",
    date: "2026-12-12",
    dateLabel: "2026. 12. 12",
    url: "posts/brand-insight-04-ten-times-price.html",
    thumb: "posts/images/brand-insight-04-ten-times-price/thumb.jpg",
    preview: `<p>애플의 브랜드 가치는 5,146억 달러, 나이키는 전년 대비 35.5% 하락했다. 브랜드 자산과 가격 프리미엄을 기업 공시·연구·뉴욕 5번가 사례로 분석했다.</p>`
  },
  { id: "gangnam-drop-2026-12", category: "realestate", region: "서울", tag: "강남 하락 리포트 No.001", title: "강남3구 - 고점 대비 가장 많이 빠진 아파트 TOP20 | 1위 압구정 현대8차 -17.9%·은마 -17.7%, KB시세·실거래로 본 '진짜 하락'", date: "2026-12-12", dateLabel: "2026. 12. 12", url: "posts/gangnam-drop-2026-12.html", thumb: "posts/images/gangnam-drop-2026-12/thumb.jpg", preview: `<p>강남3구 300세대 이상 179곳 중 KB시세가 고점보다 3% 넘게 내린 곳은 45곳.</p><p>1위 압구정 현대8차 -17.9%, 2위 은마 -17.7%. 실거래로도 확인된 '진짜 하락'은 20곳.</p>` },
  { id: "gongmae-2026-w51", category: "realestate", region: "수도권", tag: "공매 브리핑 No.002", title: "수도권 - 12월 3주 공매 아파트·오피스텔 TOP10 | 유호루하스 420호 아파트, 최저입찰가 5,750만(실거래가의 47.9%)", date: "2026-12-11", dateLabel: "2026. 12. 11", url: "posts/gongmae-2026-w51.html", thumb: "posts/images/gongmae-2026-w51/thumb.jpg", preview: `<p>12/14~12/20 입찰이 끝나는 수도권 공매 아파트·오피스텔 각 TOP10.</p><p>아파트 1위 유호루하스 420호: 최저입찰가 5,750만, 실거래가의 47.9%.</p><p>오피스텔 1위 벨리지움 501호: 최저입찰가 1억 4,950만, KB 시세의 51.2%.</p>` },
  { id: "2027-rural-admissions-gyeonggi", category: "realestate", region: "경기", tag: "교육·생활정보", title: "2027 정시 농어촌 특별전형｜한국항공대·한국공학대·한양대 ERICA 모집인원과 2026 입결", date: "2026-12-10", dateLabel: "2026. 12. 10", url: "posts/2027-rural-admissions-gyeonggi.html", thumb: "posts/images/2027-rural-admissions-gyeonggi/thumb.jpg", preview: `<p>한국항공대·한국공학대·한양대 ERICA 농어촌 정시 133명. 2027학년도 모집군과 전년도 충원, 통학 동선을 비교했다.</p>` },
  { id: "chungcheong-firstcome-20261208", category: "realestate", region: "충청권", tag: "미분양 랭킹 No.002", title: "충청권 - 미분양 선착순 단지 TOP23 | 새로 들어온 단지 4곳, 실거주로 볼 만한 곳은?, 1위 대전 문화공원 수자인 예상 프리미엄은 +2,900만", date: "2026-12-08", dateLabel: "2026. 12. 8", url: "posts/chungcheong-firstcome-20261208.html", thumb: "posts/images/chungcheong-firstcome-20261208/thumb.jpg", preview: `<p>청약통장 없이 동·호수를 골라 계약할 수 있는 충남·대전·충북·세종 미분양 선착순 단지 23곳을 브동산 모형으로 계산해 분양가 대비 증감률 순으로 정리했다. 1위는 대전 문화공원 수자인(+5.4%, +2,900만)다.</p>` },
  { id: "wirye-sinsa-hanam", category: "realestate", region: "하남", tag: "교통 리포트 No.007", title: "하남 - 위례신사선 하남 연장, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-11", dateLabel: "2026. 12. 11", url: "posts/wirye-sinsa-hanam.html", thumb: "posts/images/wirye-sinsa-hanam/thumb.jpg", preview: `<p>위례신사선을 위례중앙에서 하남 위례를 거쳐 감일지구까지 약 5km 연장하는 사업이 제5차 국가철도망 공청회안에 수도권 신규사업으로 들어갔다. 하남시 연장안은 정거장 3곳 신설, 사업비 약 4,800억원(시 추산)이다.</p><p>공식 노선도가 없어 예상 경로를 위성지도에 얹어 봤다(브동산 추정). 본선 착공이 남은 점과 경제성 과제도 정리했다.</p>` },
  { id: "daegu-line1-yeongcheon", category: "realestate", region: "대구", tag: "교통 리포트 No.008", title: "대구·경북 - 대구 1호선 영천 도심 연장, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-11", dateLabel: "2026. 12. 11", url: "posts/daegu-line1-yeongcheon.html", thumb: "posts/images/daegu-line1-yeongcheon/thumb.jpg", preview: `<p>대구도시철도 1호선을 영천 금호읍에서 영천 도심까지 9.7km 더 잇는 사업이 제5차 국가철도망 공청회안 신규사업에 들어갔다. 사업비는 계획안 기준 3,260억원이다.</p><p>하양~금호 1단계(예타 통과)와 이번 도심 연장 예상 경로를 위성지도에 얹어 봤다(브동산 추정). 같이 반영된 1·2호선 순환선(20.38km)도 정리했다.</p>` },
  { id: "gtx-def-5th-plan", category: "realestate", region: "수도권", tag: "교통 리포트 No.006", title: "수도권 - GTX-D·E·F, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-11", dateLabel: "2026. 12. 11", url: "posts/gtx-def-5th-plan.html", thumb: "posts/images/gtx-def-5th-plan/thumb.jpg", preview: `<p>GTX-D·E·F 3개 노선(투자 21조6천억원)이 제5차 국가철도망 공청회안에 수도권 신규사업으로 들어갔다. D는 인천공항·김포~강남~팔당·원주, E는 인천공항~연신내~덕소, F는 수도권 외곽 순환이다.</p><p>공청회안 정거장은 아직 공개되지 않아 2024년 1월 정부 구상의 역 이름을 위성지도에 얹어 봤다(브동산 개략). 1·2단계 구분과 지자체별 요구도 정리했다.</p>` },
  { id: "line8-uijeongbu", category: "realestate", region: "서울", tag: "교통 리포트 No.009", title: "서울 - 8호선 의정부 연장, 우리 동네 지나갈까? | 제5차 광역교통시행계획안 지도로 본 예상 노선", date: "2026-12-15", dateLabel: "2026. 12. 15", url: "posts/line8-uijeongbu.html", thumb: "posts/images/line8-uijeongbu/thumb.jpg", preview: `<p>8호선을 별내별가람에서 의정부역까지 약 15km 잇는 사업이 제5차 국가철도망 공청회안과 제5차 광역교통 시행계획안에 모두 반영됐다. 정거장은 청학·고산·민락·어룡·의정부 5곳 구상이다.</p><p>공식 노선도가 없어 예상 경로를 위성지도에 얹어 봤다(브동산 추정). 예비타당성조사가 남아 있어 확정은 아니다.</p>` },
  { id: "line6-namyangju", category: "realestate", region: "서울", tag: "교통 리포트 No.010", title: "서울 - 6호선 남양주 연장, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-17", dateLabel: "2026. 12. 17", url: "posts/line6-namyangju.html", thumb: "posts/images/line6-namyangju/thumb.jpg", preview: `<p>서울 지하철 6호선을 신내차량기지에서 구리를 거쳐 남양주 와부까지 약 15.1km 잇는 사업이 제5차 국가철도망 공청회안과 광역교통 시행계획안에 반영됐다. 4차 계획에서는 추가 검토사업이었다.</p><p>공식 노선도가 없어 예상 경로를 위성지도에 얹어 봤다(브동산 추정). 사업비·정거장은 공개 자료가 없고 예비타당성조사가 남아 있어 확정은 아니다.</p>` },
  { id: "gadeok-ulsan-rail", category: "realestate", region: "부산", tag: "교통 리포트 No.011", title: "부산·울산 - 가덕도신공항~울산·녹산~진해 광역철도, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-17", dateLabel: "2026. 12. 17", url: "posts/gadeok-ulsan-rail.html", thumb: "posts/images/gadeok-ulsan-rail/thumb.jpg", preview: `<p>가덕도신공항에서 부전·동부산을 거쳐 울산 태화강역까지 98.42km를 잇는 광역철도가 제5차 국가철도망 공청회안과 광역교통 시행계획안에 반영됐다. 부산 강서 녹산과 창원 진해를 잇는 6.67km 광역철도도 함께 들어갔다.</p><p>공식 노선도가 없어 예상 경로를 위성지도에 얹어 봤다(브동산 추정). 신규 노선은 예비타당성조사가 남아 있어 확정은 아니다.</p>` },
  { id: "wirye-gwacheon-uiwang", category: "realestate", region: "경기", tag: "교통 리포트 No.012", title: "경기 - 위례과천선 의왕 연장, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-18", dateLabel: "2026. 12. 18", url: "posts/wirye-gwacheon-uiwang.html", thumb: "posts/images/wirye-gwacheon-uiwang/thumb.jpg", preview: `<p>위례과천선을 정부과천청사에서 과천지식정보타운을 거쳐 의왕 방면으로 연장하는 사업이 제5차 국가철도망 공청회안에 신규사업으로 반영됐다고 과천시가 밝혔다.</p><p>공식 노선도·연장·사업비는 확인되지 않아 예상 경로를 위성지도에 얹어 봤다(브동산 추정). 의왕시가 내세운 반월역까지 20.79km 안과는 구분해 읽어야 하며, 예비타당성조사가 남아 있어 확정은 아니다.</p>` },
  { id: "gwangju-hwasun-rail", category: "realestate", region: "광주", tag: "교통 리포트 No.013", title: "광주 - 광주~화순 광역철도, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-18", dateLabel: "2026. 12. 18", url: "posts/gwangju-hwasun-rail.html", thumb: "posts/images/gwangju-hwasun-rail/thumb.jpg", preview: `<p>광주 도시철도 1호선 소태역에서 화순까지 잇는 광주~화순 광역철도가 제5차 국가철도망 공청회안과 광역교통 시행계획안에 반영됐다. 2008년부터 추진했지만 경제성이 낮아 2·3·4차 계획에는 들지 못했던 사업이다.</p><p>공식 노선도가 없어 예상 경로를 위성지도에 얹어 봤다(브동산 추정). 정거장은 공개되지 않았고 예비타당성조사가 남아 있어 확정은 아니다.</p>` },
  { id: "goyang-eunpyeong-ilsan", category: "realestate", region: "경기", tag: "교통 리포트 No.014", title: "경기 - 고양은평선 일산 연장, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-19", dateLabel: "2026. 12. 19", url: "posts/goyang-eunpyeong-ilsan.html", thumb: "posts/images/goyang-eunpyeong-ilsan/thumb.jpg", preview: `<p>고양은평선을 고양시청에서 일산동구 식사동까지 약 2.04km 연장하는 사업이 제5차 국가철도망 공청회안에 신규사업으로 반영됐다.</p><p>공식 노선도는 공개되지 않아 고양시 건의 구간을 위성지도에 얹어 봤다. 정거장은 1곳, 사업비는 고양시 추정으로 약 2,361억 원이다.</p>` },
  { id: "tk-airport-andong", category: "realestate", region: "경북", tag: "교통 리포트 No.015", title: "경북 - 대구경북신공항 광역철도 안동 연장, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-19", dateLabel: "2026. 12. 19", url: "posts/tk-airport-andong.html", thumb: "posts/images/tk-airport-andong/thumb.jpg", preview: `<p>서대구~의성을 잇는 대구경북신공항 광역철도를 안동까지 25.13km 연장해 운행하는 사업이 제5차 국가철도망 공청회안에 반영됐다.</p><p>기존 중앙선을 이용하는 방안이라 새 선로 대신 중앙선 위를 달리는 경로를 위성지도에 얹어 봤다. 사업비는 경북도 건의 기준 약 1,615억 원이다.</p>` },
  { id: "gwangmyeong-siheung-line", category: "realestate", region: "경기", tag: "교통 리포트 No.016", title: "수도권 - 광명시흥선, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-22", dateLabel: "2026. 12. 22", url: "posts/gwangmyeong-siheung-line.html", thumb: "posts/images/gwangmyeong-siheung-line/thumb.jpg", preview: `<p>광명시흥 3기 신도시를 남북으로 잇는 광명시흥선이 제5차 국가철도망 공청회안에 신규사업으로 반영됐다.</p><p>연장·사업비·정거장은 아직 공개되지 않아 신도시 남북 방향을 위성지도에 개략으로 얹어 봤다.</p>` },
  { id: "sejong-ktx-link", category: "realestate", region: "세종", tag: "교통 리포트 No.017", title: "충청 - 고속철도 세종 연결선, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-22", dateLabel: "2026. 12. 22", url: "posts/sejong-ktx-link.html", thumb: "posts/images/sejong-ktx-link/thumb.jpg", preview: `<p>고속열차가 세종 도심을 지나게 하는 고속철도 세종 연결선이 제5차 국가철도망 공청회안에 포함됐다.</p><p>선형·정거장·사업비는 공개되지 않아 도심 경유 개념을 위성지도에 얹어 봤다.</p>` },
  { id: "wonju-chuncheon", category: "realestate", region: "강원", tag: "교통 리포트 No.018", title: "강원 - 춘천~원주 철도(춘원선), 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-22", dateLabel: "2026. 12. 22", url: "posts/wonju-chuncheon.html", thumb: "posts/images/wonju-chuncheon/thumb.jpg", preview: `<p>춘천과 원주를 홍천 경유로 잇는 춘천~원주 철도(춘원선)가 제5차 국가철도망 구축계획안에 반영됐다.</p><p>강원도 발표 기준 연장 49.3km, 사업비 약 2조 1,000억원이며 정거장은 공개되지 않았다.</p>` },
  { id: "incheon-ktx-airport", category: "realestate", region: "인천", tag: "교통 리포트 No.019", title: "수도권 - 인천발 KTX 인천공항 연장, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-22", dateLabel: "2026. 12. 22", url: "posts/incheon-ktx-airport.html", thumb: "posts/images/incheon-ktx-airport/thumb.jpg", preview: `<p>인천발 KTX를 인천국제공항까지 잇는 연장 사업이 제5차 국가철도망 구축계획안에 신규사업으로 반영됐다.</p><p>연장·정거장은 공개되지 않아 인천대교 축 개념 경로를 위성지도에 얹어 봤다.</p>` },
  { id: "gyeonggang-double-track", category: "realestate", region: "경기", tag: "교통 리포트 No.020", title: "경기 - 경강선 삼동~부발 2복선화, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-23", dateLabel: "2026. 12. 23", url: "posts/gyeonggang-double-track.html", thumb: "posts/images/gyeonggang-double-track/thumb.jpg", preview: `<p>경강선 삼동~부발 2복선화가 제5차 국가철도망 구축계획 공청회안에 전국권 병목 개선 사업으로 반영됐다.</p><p>병목 개선 3개 구간에 11조 1천억원이 배정됐고, 삼동~부발만의 연장과 사업비는 확인되지 않았다.</p>` },
  { id: "daejeon-jeonju-rail", category: "realestate", region: "충청", tag: "교통 리포트 No.021", title: "충청·전북 - 대전~전주 철도, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-23", dateLabel: "2026. 12. 23", url: "posts/daejeon-jeonju-rail.html", thumb: "posts/images/daejeon-jeonju-rail/thumb.jpg", preview: `<p>대전과 전주를 직접 잇는 대전~전주선이 제5차 국가철도망 구축계획 공청회안에 신규 반영됐다.</p><p>전북도 발표 기준 단선 65km, 사업비 약 3조 5,600억원이고 전주~대전 소요시간은 77분에서 31분으로 줄어든다. 경유지와 정거장은 공개되지 않았다.</p>` },
  { id: "chungcheong-inland-rail", category: "realestate", region: "충청", tag: "교통 리포트 No.022", title: "충청 - 충청내륙철도 태안~대전, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-24", dateLabel: "2026. 12. 24", url: "posts/chungcheong-inland-rail.html", thumb: "posts/images/chungcheong-inland-rail/thumb.jpg", preview: `<p>태안에서 대전 신탄진까지 146.7km를 잇는 충청내륙철도가 제5차 국가철도망 공청회안에 신규 반영됐다.</p><p>총사업비는 4조 4,725억원이고 단선전철이다. 지도로 경유 도시와 남은 절차를 정리했다.</p>` },
  { id: "busan-hubs", category: "realestate", region: "부산", tag: "교통 리포트 No.023", title: "부산 - 부전역·노포터미널 복합환승센터와 하단역 환승센터, 우리 동네에 생길까? | 제5차 광역교통시행계획안 위성지도로 본 위치", date: "2026-12-26", dateLabel: "2026. 12. 26", url: "posts/busan-hubs.html", thumb: "posts/images/busan-hubs/thumb.jpg", preview: `<p>제5차 광역교통시행계획에 부산 부전역·노포터미널 복합환승센터와 하단역 환승센터가 올랐다. 부전역은 부지 7만 7,780㎡, 약 7천억원 규모에 2034년 준공 목표로 보도됐고, 노포·하단의 사업비는 공개되지 않았다.</p><p>세 곳의 위치를 위성지도로 보고, 남은 절차를 정리했다.</p>` },
  { id: "hanam-dream-hub", category: "realestate", region: "하남", tag: "교통 리포트 No.024", title: "하남 - 하남드림 광역환승센터, 우리 동네에 생길까? | 제5차 광역교통시행계획안 위성지도로 본 위치", date: "2026-12-27", dateLabel: "2026. 12. 27", url: "posts/hanam-dream-hub.html", thumb: "posts/images/hanam-dream-hub/thumb.jpg", preview: `<p>하남드림휴게소 일대에 들어서는 하남드림 환승센터가 5차 광역교통시행계획에 올랐다. 총사업비는 1,297억원, 준공 목표는 2030년으로 보도됐다.</p><p>위치를 위성지도로 보고, 남은 절차를 정리했다.</p>` },
  { id: "seongnam-station-hub", category: "realestate", region: "성남", tag: "교통 리포트 No.025", title: "성남 - GTX-A 성남역 복합환승센터, 우리 동네에 생길까? | 제5차 광역교통시행계획안 위성지도로 본 위치", date: "2026-12-28", dateLabel: "2026. 12. 28", url: "posts/seongnam-station-hub.html", thumb: "posts/images/seongnam-station-hub/thumb.jpg", preview: `<p>분당구 이매동 GTX-A 성남역 복합환승센터가 4차 기본계획에 신규 반영되고 5차 광역교통시행계획에도 올랐다. 총사업비는 856억원, 사업기간은 2027~2032년이다.</p><p>위치를 위성지도로 보고, 부지 확보 등 남은 과제를 정리했다.</p>` },
  { id: "gg-transfer-parking", category: "realestate", region: "경기", tag: "교통 리포트 No.026", title: "경기 - 환승주차장 10곳, 우리 동네 역에도 생길까? | 제5차 광역교통시행계획안 위성지도로 본 위치", date: "2026-12-29", dateLabel: "2026. 12. 29", url: "posts/gg-transfer-parking.html", thumb: "posts/images/gg-transfer-parking/thumb.jpg", preview: `<p>5차 광역교통시행계획안에 경기도 환승주차장 10곳이 신규로 올랐다. 소흘·양주·경기광주·세종대왕릉·초지·세류·어천·서화성·화성시청·향남역이다.</p><p>역 위치를 위성지도로 보고, 아직 공개되지 않은 항목을 정리했다.</p>` },
  { id: "daewangpangyo-ic-hub", category: "realestate", region: "성남", tag: "교통 리포트 No.027", title: "성남 - 대왕판교IC 복합환승센터, 우리 동네에 생길까? | 제5차 광역교통시행계획 위성지도로 본 위치", date: "2027-01-01", dateLabel: "2027. 01. 01", url: "posts/daewangpangyo-ic-hub.html", thumb: "posts/images/daewangpangyo-ic-hub/thumb.jpg", preview: `<p>경부고속도로 대왕판교 나들목 일대 복합환승센터가 제5차 광역교통시행계획에 신규 사업으로 들어갔다. 총사업비는 878억원이고 부지는 아직 공개되지 않았다.</p><p>판교IC와 헷갈리기 쉬운 위치, 2027년 준공이 목표인 판교 ex-HUB와의 차이, 남은 절차를 위성지도로 정리했다.</p>` },
  { id: "jukjeon-rest-area-hub", category: "realestate", region: "용인", tag: "교통 리포트 No.028", title: "용인 - 죽전휴게소 복합환승센터, 우리 동네에 생길까? | 제5차 광역교통시행계획안 위성지도로 본 위치", date: "2027-01-02", dateLabel: "2027. 01. 02", url: "posts/jukjeon-rest-area-hub.html", thumb: "posts/images/jukjeon-rest-area-hub/thumb.jpg", preview: `<p>경부고속도로 서울 방향 죽전휴게소에 복합환승센터가 추진된다. 총사업비는 982억원이고 부지와 착공 시기는 공개되지 않았다.</p><p>휴게소에서 신분당선 동천역까지는 이미 약 700m 연결통로가 있다. 지금 가능한 환승, 먼저 논의 중인 버스간이정류장, 남은 절차를 위성지도로 정리했다.</p>` },
  { id: "seongnam-sbrt", category: "realestate", region: "성남", tag: "교통 리포트 No.029", title: "성남 - S-BRT 산성대로·성남대로, 우리 동네 지나갈까? | 수도권 광역BRT 10.2km 위성지도로 본 노선", date: "2027-01-03", dateLabel: "2027. 01. 03", url: "posts/seongnam-sbrt.html", thumb: "posts/images/seongnam-sbrt/thumb.jpg", preview: `<p>모란역에서 남한산성입구까지 산성대로 5.2km에 중앙버스전용차로를 놓는 공사가 진행 중이다. 성남시는 2027년 6월 완공을 예정하고 있다.</p><p>모란역~복정역 2단계까지 더하면 10.2km, 총사업비 460억원이다. 노선과 미뤄진 일정, 공사 구간 주차 감면까지 위성지도로 정리했다.</p>` },
  { id: "ctx-seodaejeon", category: "realestate", region: "대전", tag: "교통 리포트 No.005", title: "대전 - CTX 서대전 연장, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선", date: "2026-12-10", dateLabel: "2026. 12. 10", url: "posts/ctx-seodaejeon.html", thumb: "posts/images/ctx-seodaejeon/thumb.jpg", preview: `<p>충청권 광역급행철도(CTX)를 정부대전청사에서 서대전역까지 약 5km 연장하는 사업이 제5차 국가철도망 공청회안에 들어갔다. 정거장 1곳 신설, 사업비 약 6,727억원.</p><p>공식 노선도가 없어 두 종점 사이 예상 경로를 위성지도에 얹어 봤다(브동산 추정). 서대전역 환승 효과와 남은 절차를 정리했다.</p>` },
  { id: "transfer-centers-5th-plan", category: "realestate", region: "경기", tag: "교통 리포트 No.004", title: "경기 - 판교에만 복합환승센터가 2곳? 수도권 신규 환승센터 9곳 위치 총정리 | 제5차 광역교통시행계획안", date: "2026-12-09", dateLabel: "2026. 12. 9", url: "posts/transfer-centers-5th-plan.html", thumb: "posts/images/transfer-centers-5th-plan/thumb.jpg", preview: `<p>제5차 광역교통시행계획안에 수도권 신규 환승센터 9곳이 들어갔다. 복합환승센터 4곳 중 성남역과 대왕판교IC가 판교 한복판 직선 약 1.5km 거리에 함께 계획됐다.</p><p>성남역은 GTX-A·경강선, 대왕판교IC는 경부고속도로 광역버스를 잇는다. 공식 위치도·위성 지도·비행 영상으로 9곳의 위치와 사업비를 정리했다.</p>` },
  { id: "kimpo-2-line-extension", category: "realestate", region: "경기", tag: "철도 리포트 No.003", title: "경기 - 서울 2호선 신정지선 김포 연장 총정리 | 광역교통시행계획안도 반영, 대광위 지도로 본 예상 노선은 까치산~신월~고촌~풍무", date: "2026-12-09", dateLabel: "2026. 12. 9", url: "posts/kimpo-2-line-extension.html", thumb: "posts/images/kimpo-2-line-extension/thumb.jpg", preview: `<p>12월 8일 제5차 광역교통시행계획안에도 신규 사업으로 들어갔다. 공청회 지도의 ⑥번 선을 위성사진에 옮겨 보면 까치산~신월~김포공항 동측~고촌~풍무·사우 남측으로 이어진다(브동산 추정).</p><p>역 위치는 아직 발표되지 않았고 확정 고시·예타가 남았다. 공청회 자료·위성 비행 영상·현장 사진으로 정리했다.</p>` },
  { id: "crypto-realestate-2026-12", category: "realestate", region: "전국", tag: "정보 리포트 No.002", title: "전국 - 비트코인 고점 대비 59% 하락, 부동산 자금 계획은 이렇게 점검해 보자", date: "2026-12-06", dateLabel: "2026. 12. 6", url: "posts/crypto-realestate-2026-12.html", thumb: "posts/images/crypto-realestate-2026-12/thumb.jpg", preview: `<p>비트코인은 2025년 10월 사상 최고가 12만6천달러대에서 2026년 12월 초 5만달러대까지 내려왔다. 최고가 대비 약 59% 낮은 수준이다.</p><p>보도에 나온 원인과 부동산 청약 자금과의 구조 차이, 자금 계획을 점검할 항목을 정리했다. 투자 권유가 아니다.</p>` },
  { id: "bunsangje-price-history", category: "realestate", region: "서울", tag: "정보 리포트 No.001", title: "서울 - 분양가상한제 가격 역사 | 원베일리 5,669만에서 디에이치 반포124 9,768만까지, 약 6년 만에 72% 올랐다", date: "2026-12-05", dateLabel: "2026. 12. 5", url: "posts/bunsangje-price-history.html", thumb: "posts/images/bunsangje-price-history/thumb.jpg", preview: `<p>12월 4일 디에이치 반포124가 3.3㎡당 9,768만원으로 분양가상한제 역대 최고가를 다시 썼다. 2021년 래미안 원베일리(5,669만원) 이후 최고가 기록이 다섯 번 경신됐다.</p><p>제도 연표와 최고가 계보, 가격이 오르는 구조를 정리했다.</p>` },
  { id: "rail-plan-5th-new-lines", category: "realestate", region: "전국", tag: "철도 리포트 No.002", title: "전국 - 우리 동네에 철도가? 5차 국가철도망 신규 75개 노선 총정리", date: "2026-12-05", dateLabel: "2026. 12. 5", url: "posts/rail-plan-5th-new-lines.html", thumb: "posts/images/rail-plan-5th-new-lines/thumb.jpg", preview: `<p>제5차 국가철도망 구축계획(2026~2035) 공청회 안에 신규 철도사업 75개, 103.6조원이 담겼다.</p><p>수도권 GTX-D·E·F와 지하철 연장, 지방 광역철도·고속철도를 권역별로 정리했다. 확정 전 계획이다.</p>` },
  { id: "gyeonggi-nambu-railway-5th-plan", category: "realestate", region: "경기", tag: "철도 리포트 No.001", title: "경기 - 판교·수지·광교·봉담 잇는 경기남부광역철도, 5차 철도망 들어갔다… 그럼 언제 타나?", date: "2026-12-05", dateLabel: "2026. 12. 5", url: "posts/gyeonggi-nambu-railway-5th-plan.html", thumb: "posts/images/gyeonggi-nambu-railway-5th-plan/thumb.jpg", preview: `<p>경기남부광역철도(잠실종합운동장~수서~판교~용인 신봉·성복~수원 광교~화성 봉담)가 12월 4일 공개된 제5차 국가철도망 구축계획안에 신규사업으로 올랐다. 아직 확정 고시 전인 계획안이다.</p><p>4개 시 용역안 기준 약 50.7km·정거장 22개, 사업비 약 5조2,750억원. 2019년부터의 경과와 개통까지 남은 절차를 정리했다.</p>` },
  { id: "gongmae-2026-w50", category: "realestate", region: "수도권", tag: "공매 브리핑 No.001", title: "수도권 - 12월 2주 공매 아파트·오피스텔 TOP10 | 유호루하스 420호 아파트, 최저입찰가 6,900만(실거래가의 57.5%)", date: "2026-12-04", dateLabel: "2026. 12. 4", url: "posts/gongmae-2026-w50.html", thumb: "posts/images/gongmae-2026-w50/thumb.jpg", preview: `<p>12/7~12/13 입찰이 끝나는 수도권 공매 아파트·오피스텔 각 TOP10.</p><p>아파트 1위 유호루하스 420호: 최저입찰가 6,900만, 실거래가의 57.5%.</p><p>오피스텔 1위 벨리지움 501호: 최저입찰가 1억 7,940만, KB 시세의 61.4%.</p>` },
  {
    id: "brand-insight-03-quiet-logo",
    category: "brand",
    tag: "BRAND INSIGHT EP.03",
    title: "진짜 부자는 왜 로고를 숨길까? 조용한 럭셔리의 비밀 — 브랜드 정체성과 지위 신호 분석",
    date: "2026-12-11",
    dateLabel: "2026. 12. 11",
    url: "posts/brand-insight-03-quiet-logo.html", thumb: "posts/images/brand-insight-03-quiet-logo/thumb.jpg",
    preview: `<p>500달러가 넘는 선글라스는 로고가 보이는 비율이 30%로, 100~300달러대(84%)보다 낮다. 보테가 베네타·로로피아나·브루넬로 쿠치넬리가 로고 대신 무엇으로 알아보게 했는지, 조용해지려다 고전한 구찌까지 미묘한 신호·문화자본 이론으로 따져 봤다.</p>`
  },
  {
    id: "newyork-city-structure",
    category: "city",
    tag: "도시이야기 No.013",
    title: "뉴욕 빌딩은 왜 위로 갈수록 계단처럼 좁아질까 — 거리의 햇빛을 지키려고 하늘을 깎은 도시",
    date: "2026-12-11",
    dateLabel: "2026. 12. 11",
    url: "posts/newyork-city-structure.html", thumb: "posts/images/newyork-city-structure/thumb.jpg",
    preview: `<p>엠파이어 스테이트 빌딩처럼 뉴욕의 옛 빌딩은 위로 갈수록 계단처럼 좁아진다. 1811년 맨해튼 바둑판, 1915년 약 7에이커를 그늘로 덮은 에퀴터블 빌딩, 1916년 미국 첫 종합 조닝이 그 모양을 만들었다. 1961년 바닥 면적 규칙으로 공중권을 사서 올린 435m 연필 빌딩과 센트럴파크로 돌아온 그림자까지 질문을 따라 정리했다.</p>`
  },
  {
    id: "barcelona-city-structure",
    category: "city",
    tag: "도시이야기 No.012",
    title: "바르셀로나 블록은 왜 모서리가 잘려 있을까 — 차를 위해 자른 모서리가 사람의 광장이 되는 도시",
    date: "2026-12-10",
    dateLabel: "2026. 12. 10",
    url: "posts/barcelona-city-structure.html", thumb: "posts/images/barcelona-city-structure/thumb.jpg",
    preview: `<p>하늘에서 보면 바르셀로나 에이샴플라의 블록은 모서리가 잘린 팔각형이다. 1854년까지 성벽에 갇혀 있던 도시는 성벽을 허물고 1859년 세르다 계획으로 113.3m 블록, 20m 길, 45도로 자른 모서리를 얻었다. 비어 있어야 할 안뜰이 채워지고 모서리를 차가 차지한 사연, 그 모서리를 광장으로 되돌리는 슈퍼블록, 관광 아파트 10,101곳 면허 종료까지 질문을 따라 정리했다.</p>`
  },
  {
    id: "tokyo-city-structure",
    category: "city",
    tag: "도시이야기 No.011",
    title: "도쿄, 왜 멀쩡한 집을 허물고 새로 지을까 — 땅을 지키려고 건물을 갈아 끼우는 도시",
    date: "2026-12-08",
    dateLabel: "2026. 12. 8",
    url: "posts/tokyo-city-structure.html", thumb: "posts/images/tokyo-city-structure/thumb.jpg",
    preview: `<p>도쿄 23구는 627.51㎢로 서울과 비슷한 땅에 973만 명이 산다. 일본 세법은 목조 주택을 22년, 철근콘크리트 집을 47년 쓰는 걸로 보고, 1927년에 지은 아파트는 76년을 버티고도 헐렸다. 1923년 관동대지진과 1945년 공습, 1981년 신내진 기준, 땅값이 건물을 갈아 끼우게 만드는 이유, 도쿄 밖 빈집 900만 호까지 질문을 따라 정리했다.</p>`
  },
  {
    id: "dubai-city-structure",
    category: "city",
    tag: "도시이야기 No.010",
    title: "두바이, 땅이 넓은데 왜 바다에 야자수 섬을 만들었을까 — 모자란 바닷가를 그려 넣은 도시",
    date: "2026-12-04",
    dateLabel: "2026. 12. 4",
    url: "posts/dubai-city-structure.html", thumb: "posts/images/dubai-city-structure/thumb.jpg",
    preview: `<p>두바이는 땅이 4,114㎢로 서울의 약 6.8배인데도 바다에 모래를 부어 야자수 모양 섬(팜 주메이라)과 섬 300개짜리 세계지도(더 월드)를 만들었다. 크릭의 작은 포구, 1966년 석유와 1972·1979년 두 항구, 원래 70km쯤이던 바닷가, 2002년 외국인 프리홀드, 아직 대부분 모래뿐인 더 월드까지 질문을 따라 정리했다.</p>`
  },
  {
    id: "brand-insight-02-store-as-museum",
    category: "brand",
    tag: "BRAND INSIGHT EP.02",
    title: "브랜드는 왜 매장을 미술관처럼 만들까? 공간 브랜딩과 경험 마케팅 분석",
    date: "2026-12-02",
    dateLabel: "2026. 12. 2",
    url: "posts/brand-insight-02-store-as-museum.html", thumb: "posts/images/brand-insight-02-store-as-museum/thumb.jpg",
    preview: `<p>매장 면적을 51%로 줄인 더현대 서울은 33개월 만에 연매출 1조원을 넘겼다. 프라다·애플·더현대 서울의 공간 실험과, 공간에 돈을 쓰고도 고전한 젠틀몬스터·b8ta까지 점포 분위기·S-O-R·경험 경제 이론으로 따져 봤다.</p>`
  },
  {
    id: "singapore-city-structure",
    category: "city",
    tag: "도시이야기 No.009",
    title: "싱가포르, 왜 10명 중 8명은 나라가 지은 아파트에 살까 — 나라가 집을 지어 주는 도시",
    date: "2026-12-03",
    dateLabel: "2026. 12. 3",
    url: "posts/singapore-city-structure.html", thumb: "posts/images/singapore-city-structure/thumb.jpg",
    preview: `<p>싱가포르는 10명 중 8명이 나라(HDB)가 지은 아파트에 살고, 열 집 중 아홉 집이 자기 집에 산다. 1961년 부킷호스위 화재, 1966년 토지수용법과 바다를 메운 땅, 1964년 주택 소유 제도와 1968년 CPF, 1989년 민족 비율 상한, 99년 뒤 나라로 돌아가는 집까지 질문을 따라 정리했다.</p>`
  },
  {
    id: "kowloon-walled-city-structure",
    category: "city",
    tag: "도시이야기 No.008",
    title: "구룡성채, 축구장 4개도 안 되는 땅에 어떻게 3만 3천 명이 살았을까 — 규칙이 사라진 땅의 도시",
    date: "2026-12-02",
    dateLabel: "2026. 12. 2",
    url: "posts/kowloon-walled-city-structure.html", thumb: "posts/images/kowloon-walled-city-structure/thumb.jpg",
    preview: `<p>1987년 조사로 2.6ha 땅에 3만 3천 명이 살던 홍콩 구룡성채. 1898년 조약이 이 성만 빼놓은 일, 아무도 다스리지 않은 땅, 1948년 광저우에서 불탄 영국 영사관, 남쪽 800m 카이탁 착륙 길이 정한 13~14층 높이, 1987년 두 정부의 철거 발표까지 질문을 따라 정리했다.</p>`
  },
  { id: "sudogwon-firstcome-20261201", category: "realestate", region: "수도권", tag: "미분양 랭킹 No.001", title: "수도권 - 미분양 선착순 단지 TOP41 | 지금 해볼 만한 단지가 있을까?, 1위 엘리프 검단 포레듀 예상 프리미엄은 +6,090만", date: "2026-12-01", dateLabel: "2026. 12. 1", url: "posts/sudogwon-firstcome-20261201.html", thumb: "posts/images/sudogwon-firstcome-20261201/thumb.jpg", preview: `<p>청약통장 없이 동·호수를 골라 계약할 수 있는 서울·경기·인천 미분양 선착순 단지 41곳을 브동산 모형으로 계산해 분양가 대비 증감률 순으로 정리했다. 1위는 엘리프 검단 포레듀(+10.0%, +6,090만)다.</p>` },
  {
    id: "las-vegas-city-structure",
    category: "city",
    tag: "도시이야기 No.007",
    title: "라스베이거스 스트립은 왜 라스베이거스에 없을까 — 사막 위에 규칙으로 세운 도시",
    date: "2026-12-01",
    dateLabel: "2026. 12. 1",
    url: "posts/las-vegas-city-structure.html", thumb: "posts/images/las-vegas-city-structure/thumb.jpg",
    preview: `<p>라스베이거스 스트립은 라스베이거스시 밖에 있다. 1905년 철도가 고른 샘, 1931년 댐과 도박, 1950년 시 경계 밖에 따로 만든 타운, 콜로라도강 물의 1.8%, 쓴 물을 돌려보내는 물길, 골짜기 땅의 85%를 가진 연방 정부까지 사막 도시를 만든 규칙을 정리했다.</p>`
  },
  {
    id: "brand-insight-01-why-expensive-sells",
    category: "brand",
    tag: "BRAND INSIGHT EP.01",
    title: "왜 비싸야 더 잘 팔릴까? 명품 브랜드의 프리미엄 가격 전략 분석",
    date: "2026-12-01",
    dateLabel: "2026. 12. 1",
    url: "posts/brand-insight-01-why-expensive-sells.html", thumb: "posts/images/brand-insight-01-why-expensive-sells/thumb.jpg",
    preview: `<p>샤넬 클래식 맥시 2,033만원, 에르메스 영업이익률 41%. 값이 오르면 덜 팔린다는 법칙을 거스르는 브랜드들의 공통점과, 값부터 올렸다가 넘어진 버버리까지 실적과 연구로 따져 봤다.</p>`
  },
  {
    id: "kathmandu-city-structure",
    category: "city",
    tag: "도시이야기 No.006",
    title: "카트만두는 왜 호수 바닥에 세워졌을까 — 산에 둘러싸인 분지 도시 이야기",
    date: "2026-11-30",
    dateLabel: "2026. 11. 30",
    url: "posts/kathmandu-city-structure.html", thumb: "posts/images/kathmandu-city-structure/thumb.jpg",
    preview: `<p>네팔의 수도 카트만두는 해발 1,400m, 산에 둘러싸인 옛 호수 바닥에 선 도시다. 스와얌부나트에서 더르바르 광장, 박타푸르, 라나 궁전, 타멜, 링로드 밖 새 동네, 두 번 무너지고 다시 선 다라하라까지 커 온 순서대로 정리했다.</p>`
  },
  {
    id: "baku-city-structure",
    category: "city",
    tag: "도시이야기 No.005",
    title: "바쿠는 왜 바다보다 낮은 곳에 세워졌을까 — 석유가 만든 도시 150년",
    date: "2026-11-29",
    dateLabel: "2026. 11. 29",
    url: "posts/baku-city-structure.html", thumb: "posts/images/baku-city-structure/thumb.jpg",
    preview: `<p>아제르바이잔의 수도 바쿠는 바다보다 28m 낮은, 세계에서 가장 낮은 수도다. 성벽 도시에서 석유 붐 시가지, 블랙 시티, 소련 아파트 단지, 화이트 시티, 플레임 타워, 바다 위 석유 마을까지 석유를 따라 커 온 순서대로 정리했다.</p>`
  },
  {
    id: "brasilia-city-structure",
    category: "city",
    tag: "도시이야기 No.004",
    title: "브라질리아는 왜 비행기 모양일까 — 41개월 만에 세운 수도",
    date: "2026-11-28",
    dateLabel: "2026. 11. 28",
    url: "posts/brasilia-city-structure.html", thumb: "posts/images/brasilia-city-structure/thumb.jpg",
    preview: `<p>브라질리아는 1956년부터 41개월 만에 텅 빈 내륙 고원에 세운 계획 수도다. 하늘에서 보면 비행기 모양인 이유, 6층 슈퍼쿼드라와 위성 도시, 50만 명 계획에 300만 명이 사는 지금까지 정리했다.</p>`
  },
  {
    id: "mexico-city-city-structure",
    category: "city",
    tag: "도시이야기 No.003",
    title: "멕시코시티는 왜 가라앉을까 — 호수를 메워 세운 도시 700년",
    date: "2026-11-28",
    dateLabel: "2026. 11. 28",
    url: "posts/mexico-city-city-structure.html", thumb: "posts/images/mexico-city-city-structure/thumb.jpg",
    preview: `<p>멕시코시티는 서울의 약 2.5배, 인구 922만 명. 1325년 텍스코코 호수 위 작은 섬에 세운 테노치티틀란에서 시작해, 호수의 물을 빼고 그 바닥 위로 커진 도시라 빠른 곳은 해마다 50cm까지 가라앉는다.</p>`
  },
  {
    id: "chongqing-city-structure",
    category: "city",
    tag: "도시이야기 No.002",
    title: "충칭은 왜 8D 도시가 됐을까 — 두 강과 산이 만든 입체 도시",
    date: "2026-11-27",
    dateLabel: "2026. 11. 27",
    url: "posts/chongqing-city-structure.html", thumb: "posts/images/chongqing-city-structure/thumb.jpg",
    preview: `<p>충칭시는 서울의 136배, 인구 3,187만 명. 장강과 자링강이 만나는 좁은 반도에서 시작해 강 건너편과 북쪽 신도시로 커지면서, 길과 집과 철도를 층층이 쌓은 '8D 도시'가 됐다.</p>`
  },
  {
    id: "hcmc-city-structure",
    category: "city",
    tag: "도시이야기 No.001",
    title: "호치민은 왜 이런 모양이 됐을까 — 강을 따라 자란 도시 300년",
    date: "2026-11-26",
    dateLabel: "2026. 11. 26",
    url: "posts/hcmc-city-structure.html", thumb: "posts/images/hcmc-city-structure/thumb.jpg",
    preview: `<p>사이공강과 운하, 프랑스의 격자 도심, 쩌런, 푸미흥·투티엠, 2025년 합병까지 호치민이 지금의 모양이 된 순서를 위성사진으로 정리했다.</p>`
  },
  {
    id: "uijeongbu-beopjo-s3-lh",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.133",
    title: "경기 - 의정부법조타운 S3블록 공공분양 | LH 544세대, 59㎡ 평균 분양가 4.44억, 예상 프리미엄 +1,820만",
    date: "2026-12-04",
    dateLabel: "2026. 12. 4",
    url: "posts/uijeongbu-beopjo-s3-lh.html", thumb: "posts/images/uijeongbu-beopjo-s3-lh/thumb.jpg",
    preview: `
      <p>2026년 12월 4일 LH 입주자모집공고가 나왔다. 의정부 고산동 의정부법조타운 공공주택지구 S3블록 544세대 가운데 59㎡ 412세대의 가중평균 분양가는 4.44억원으로, 브동산 적정가 4.62억원보다 약 1,820만원 낮아 예상 프리미엄은 +1,820만이다. 브동산 판정은 저평가다.</p><p>분양가상한제·전매제한 3년·재당첨제한 10년, 수도권 무주택세대구성원 청약, 특별공급 12월 15~16일, 일반공급 12월 17~18일, 당첨자 발표 2027년 1월 5일, 입주 2030년 1월 예정이다.</p>
    `
  },
  {
    id: "uijeongbu-beopjo-s1-lh",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.132",
    title: "경기 - 의정부법조타운 S1블록 공공분양 | LH 354세대, 84㎡ 평균 분양가 6.09억, 예상 프리미엄 -490만",
    date: "2026-12-04",
    dateLabel: "2026. 12. 4",
    url: "posts/uijeongbu-beopjo-s1-lh.html", thumb: "posts/images/uijeongbu-beopjo-s1-lh/thumb.jpg",
    preview: `
      <p>2026년 12월 4일 LH 입주자모집공고가 나왔다. 의정부 고산동 의정부법조타운 공공주택지구 S1블록 354세대 가운데 84㎡A 50세대의 가중평균 분양가는 6.09억원으로, 브동산 적정가 6.04억원보다 약 490만원 높아 예상 프리미엄은 -490만이다. 브동산 판정은 적정이다.</p><p>분양가상한제·전매제한 3년·재당첨제한 10년, 수도권 무주택세대구성원 청약, 특별공급 12월 15~16일, 일반공급 12월 17~18일, 당첨자 발표 2027년 1월 6일, 입주 2030년 8월 예정이다.</p>
    `
  },
  {
    id: "yongin-raon-private-parkone",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.131",
    title: "경기 - 용인반도체클러스터 라온프라이빗 파크원 | SK하이닉스 산단 D2블록 564세대, 84㎡ 평균 분양가 5.55억, 예상 프리미엄 -1,340만",
    date: "2026-12-04",
    dateLabel: "2026. 12. 4",
    url: "posts/yongin-raon-private-parkone.html", thumb: "posts/images/yongin-raon-private-parkone/thumb.jpg",
    preview: `
      <p>2026년 12월 4일 입주자모집공고가 나왔다. 용인 처인구 원삼면 용인반도체클러스터 일반산업단지 D2블록 564세대 가운데 84㎡ 218세대의 가중평균 분양가는 5.55억원으로, 브동산 적정가 5.42억원보다 약 1,340만원 높아 예상 프리미엄은 -1,340만이다. 브동산 판정은 적정이다.</p><p>분양가상한제·전매제한 3년·거주의무 없음, 전국 청약 가능, 1순위 12월 16일, 당첨자 발표 12월 23일, 입주 2029년 8월 예정이다.</p>
    `
  },
  {
    id: "yongin-yangji-starhills-highview",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.130",
    title: "경기 - 용인 양지 서희스타힐스 하이뷰 | 조합원 취소분 2회차 5세대, 84㎡ 분양가 5.62억, 예상 프리미엄 -170만",
    date: "2026-12-03",
    dateLabel: "2026. 12. 3",
    url: "posts/yongin-yangji-starhills-highview.html", thumb: "posts/images/yongin-yangji-starhills-highview/thumb.jpg",
    preview: `
      <p>2026년 12월 3일 입주자모집공고가 나왔다. 경기 용인시 처인구 양지읍 용인 양지 서희스타힐스 하이뷰의 조합원 취소분 2회차 5세대 가운데 84㎡A 1세대의 분양가는 5.62억원으로, 브동산 적정가 5.60억원과 거의 같아 예상 프리미엄은 -170만이다. 브동산 판정은 적정이다.</p><p>비규제지역(재당첨제한 없음·전매제한 6개월), 계약금 5%, 1순위 12월 14일, 당첨자 발표 12월 21일, 입주 2030년 9월 예정이다.</p>
    `
  },
  {
    id: "uiwang-hanshin-thehue",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.129",
    title: "경기 - 의왕역 한신더휴 | 조합원 취소분 16세대, 84㎡ 평균 분양가 9.45억, 예상 프리미엄 -1,590만",
    date: "2026-12-02",
    dateLabel: "2026. 12. 2",
    url: "posts/uiwang-hanshin-thehue.html", thumb: "posts/images/uiwang-hanshin-thehue/thumb.jpg",
    preview: `
      <p>2026년 12월 2일 입주자모집공고가 나왔다. 경기 의왕시 삼동 의왕역 한신더휴의 조합원 취소분 16세대 가운데 84㎡A 6세대의 가중평균 분양가는 9.45억원으로, 브동산 적정가 9.29억원보다 조금 높아 예상 프리미엄은 -1,590만이다. 브동산 판정은 적정이다.</p><p>투기과열지구(재당첨제한 10년·전매제한 3년), 계약금 10%, 특별공급 12월 14일, 1순위 12월 15일, 당첨자 발표 12월 23일, 입주 2029년 6월 예정이다.</p>
    `
  },
  {
    id: "trivn-gaheung",
    category: "realestate",
    region: "경북",
    tag: "청약 언박싱 No.128",
    title: "경북 - 트리븐 가흥 | 영주 가흥동 29층 765세대, 84㎡ 평균 분양가 5.11억, 예상 프리미엄 -800만",
    date: "2026-11-28",
    dateLabel: "2026. 11. 28",
    url: "posts/trivn-gaheung.html", thumb: "posts/images/trivn-gaheung/thumb.jpg",
    preview: `
      <p>2026년 11월 27일 입주자모집공고가 나왔다. 경북 영주시 가흥동 트리븐 가흥 765세대 가운데 84㎡ 708세대의 가중평균 분양가는 5.11억원으로, 브동산 적정가 5.03억원보다 조금 높아 예상 프리미엄은 -800만이다. 브동산 판정은 적정이다.</p><p>비규제지역·전매제한·재당첨제한 없음, 계약금 5%·중도금 무이자(알선 대출 시), 특별공급 12월 2일, 1순위 12월 3일, 당첨자 발표 12월 10일, 입주 2030년 2월 예정이다.</p>
    `
  },
  {
    id: "ilgwang-the-s",
    category: "realestate",
    region: "부산",
    tag: "청약 언박싱 No.127",
    title: "부산 - 일광 THE S | 일광해수욕장 앞 48층 1,968세대, 84㎡ 평균 분양가 9.30억, 예상 프리미엄 -3.66억",
    date: "2026-11-27",
    dateLabel: "2026. 11. 27",
    url: "posts/ilgwang-the-s.html", thumb: "posts/images/ilgwang-the-s/thumb.jpg",
    preview: `
      <p>2026년 11월 27일 입주자모집공고가 나왔다. 부산 기장군 일광읍 옛 한국유리 부지의 일광 THE S 1,968세대 가운데 84㎡ 656세대의 가중평균 분양가는 9.30억원으로, 브동산 적정가 5.64억원보다 높아 예상 프리미엄은 -3.66억이다. 브동산 판정은 고평가다.</p><p>비규제지역·전매제한 6개월·거주의무 없음, 특별공급 12월 7일, 1순위 12월 8일, 당첨자 발표 12월 15일, 입주 2029년 7월 예정이다.</p>
    `
  },
  {
    id: "yongin-dongil-hivill-parkvalley-2",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.126",
    title: "경기 - 용인반도체클러스터 동일하이빌 파크밸리 2단지 | SK하이닉스 산단 D1-2블록 661세대, 84㎡ 평균 분양가 5.63억, 예상 프리미엄 -3,170만",
    date: "2026-11-27",
    dateLabel: "2026. 11. 27",
    url: "posts/yongin-dongil-hivill-parkvalley-2.html", thumb: "posts/images/yongin-dongil-hivill-parkvalley-2/thumb.jpg",
    preview: `
      <p>2026년 11월 27일 입주자모집공고가 나왔다. 용인 처인구 원삼면 용인반도체클러스터 일반산업단지 D1-2블록 661세대 가운데 84㎡A 176세대의 가중평균 분양가는 5.63억원으로, 브동산 적정가 5.31억원보다 높아 예상 프리미엄은 -3,170만이다. 브동산 판정은 고평가다.</p><p>분양가상한제·전매제한 3년·거주의무 없음, 특별공급 12월 7~8일, 1순위 12월 9일, 당첨자 발표 12월 16일, 입주 2029년 5월 예정이다.</p>
    `
  },
  {
    id: "gyeongbuk-docheong-prugio-firstion",
    category: "realestate",
    region: "경북",
    tag: "청약 언박싱 No.125",
    title: "경북 - 경북도청 푸르지오 퍼스티온 | 도청신도시 2단계 1,165세대, 84㎡ 평균 분양가 4.39억, 예상 프리미엄 -2,440만",
    date: "2026-11-27",
    dateLabel: "2026. 11. 27",
    url: "posts/gyeongbuk-docheong-prugio-firstion.html", thumb: "posts/images/gyeongbuk-docheong-prugio-firstion/thumb.jpg",
    preview: `
      <p>2026년 11월 27일 입주자모집공고가 나왔다. 예천군 호명읍 경북도청신도시 2단계 B-10BL, 전 세대 84㎡ 1,165세대의 가중평균 분양가는 4.39억원으로 브동산 적정가 4.15억원보다 높아 예상 프리미엄은 -2,440만이다. 브동산 판정은 고평가다. 분양가상한제·전매제한 1년, 1순위 12월 8일, 당첨자 발표 12월 15일, 입주 2029년 8월 예정.</p>
    `
  },
  { id: "byeongjeom-bokhap-jubok1-public", category: "realestate", region: "경기", tag: "청약 언박싱 No.123", title: "경기 - 병점복합타운 주복1블록 공공분양 | 병점역 초역세권 LH 726세대, 84㎡ 평균 분양가 6.77억, 예상 프리미엄 +2.70억", date: "2026-11-26", dateLabel: "2026. 11. 26", url: "posts/byeongjeom-bokhap-jubok1-public.html", thumb: "posts/images/byeongjeom-bokhap-jubok1-public/thumb.jpg", preview: `<p>화성 병점역 앞 병점복합타운 주복1블록 LH 공공분양 726세대가 11월 26일 공고를 냈다. 분양가상한제로 84A 평균 분양가는 6.77억원, 특별공급 12월 7~8일·일반공급 9~10일 접수한다.</p><p>병점역아이파크캐슬·반정아이파크캐슬5단지 KB 시세로 계산한 브동산 적정가는 9.48억원, 예상 프리미엄은 +2.70억(저평가)이다. 거주의무 3년, 공급금액 중 9,000만원은 주택도시기금 융자금이다.</p>` },
  { id: "sacheon-seonin-hanlim-fullever", category: "realestate", region: "경남", tag: "청약 언박싱 No.122", title: "경남 - 사천선인 한림풀에버 | 선인지구 첫 분양 562세대, 84㎡ 평균 분양가 4.64억, 예상 프리미엄 -4,630만", date: "2026-11-26", dateLabel: "2026. 11. 26", url: "posts/sacheon-seonin-hanlim-fullever.html", thumb: "posts/images/sacheon-seonin-hanlim-fullever/thumb.jpg", preview: `<p>경남 사천시 사천선인 공공주택지구 S-4블록 한림풀에버 562세대가 11월 26일 공고를 냈다. 1순위는 12월 8일, 비규제지역이라 유주택자도 청약할 수 있지만 당첨되면 재당첨 제한 10년이 붙는다.</p><p>전용 84㎡ 321세대 가중평균 분양가는 4.64억원, 사천KCC스위첸·사천삼정그린코아포레스트 KB 시세로 계산한 브동산 적정가는 4.17억원으로 예상 프리미엄은 -4,630만(고평가)이다.</p>` },
  { id: "sinbunpyeong-efete-thewaycity-musunwi", category: "realestate", region: "충북", tag: "청약 언박싱 No.121", title: "충북 - 신분평 에피트 더웨이시티 무순위 | 992세대 중 395세대 다시 나왔다, 84㎡ 평균 분양가 4.98억, 예상 프리미엄 -4,450만", date: "2026-11-26", dateLabel: "2026. 11. 26", url: "posts/sinbunpyeong-efete-thewaycity-musunwi.html", thumb: "posts/images/sinbunpyeong-efete-thewaycity-musunwi/thumb.jpg", preview: `<p>청주 서원구 장성동 신분평 에피트 더웨이시티 992세대 가운데 395세대가 11월 25일 무순위(사후)로 다시 나왔다. 1순위 2.19대 1로 마감됐던 84A만 254세대다. 전국 무주택세대구성원이면 통장 없이 11월 30일 하루 신청할 수 있다.</p><p>84A 무순위 254세대 가중평균 분양가는 4.98억원, 브동산 적정가는 4.54억원으로 예상 프리미엄은 -4,450만(고평가)이다.</p>` },
  { id: "thesharp-firstworld-seoul-officetel", category: "realestate", region: "서울", tag: "청약 언박싱 No.120", title: "서울 - 더샵 퍼스트월드 서울 오피스텔 | 상봉역 옛 상봉터미널 308실, 84㎡ 평균 분양가 9.80억, 예상 프리미엄 +1.45억", date: "2026-11-26", dateLabel: "2026. 11. 26", url: "posts/thesharp-firstworld-seoul-officetel.html", thumb: "posts/images/thesharp-firstworld-seoul-officetel/thumb.jpg", preview: `<p>서울 중랑구 상봉동 옛 상봉터미널 부지 더샵 퍼스트월드 서울 오피스텔 308실(전 실 전용 84㎡)이 11월 26일 공고를 냈다. 308실 가중평균 분양가는 9.80억원, 청약은 12월 1일 하루, 통장이 필요 없다.</p><p>오피스텔 84㎡를 주변 아파트 59㎡(e편한세상화랑대·사가정센트럴아이파크) 시세로 계산한 12.50억원에서 10%를 감액한 브동산 적정가는 11.25억원, 예상 프리미엄은 +1.45억(저평가)이다.</p>` },
  { id: "unsold-stats-2026-10", category: "realestate", region: "전국", tag: "미분양 통계 No.001", title: "전국 - 10월 미분양 통계 | 6만 7,412호, 천안 6,847호로 1위(한 달 새 +2,303호)·오산 −767호 최다 감소", date: "2026-11-30", dateLabel: "2026. 11. 30", url: "posts/unsold-stats-2026-10.html", thumb: "posts/images/unsold-stats-2026-10/thumb.jpg", preview: `<p>2026년 10월말 전국 미분양 67,412호(+1,471호). 천안시 6,847호로 1위.</p><p>한 달 새 가장 많이 늘어난 곳은 천안시(+2,303호), 가장 많이 줄어든 곳은 오산시(−767호).</p>` },
  { id: "dec-2026-move-in", category: "realestate", region: "전국", tag: "입주 리포트 No.001", title: "전국 - 12월 아파트 입주 1만6,486가구 총정리 | 인천 3,812·부산 3,686·서울 903, 1년 전의 절반", date: "2026-11-26", dateLabel: "2026. 11. 26", url: "posts/dec-2026-move-in.html", thumb: "posts/images/dec-2026-move-in/thumb.jpg", preview: `<p>2026년 12월 전국 아파트 입주 예정은 22개 단지 1만6,486가구로 11월보다 45% 많지만 1년 전의 절반이다.</p><p>인천 3,812가구, 부산 3,686가구, 경기 2,965가구 순이고 서울은 903가구다. 최대 단지는 부산 해링턴마레(2,205가구).</p>` },
  { id: "wirye-xi-the-park", category: "realestate", region: "경기", tag: "청약 언박싱 No.119", title: "경기 - 위례자이더파크 12월 입주 | 1,309세대 중 650세대는 군관사, 55㎡ 6.2억 신혼희망타운의 수익공유형 모기지", date: "2026-11-26", dateLabel: "2026. 11. 26", url: "posts/wirye-xi-the-park.html", thumb: "posts/images/wirye-xi-the-park/thumb.jpg", preview: `<p>성남 위례 A2-7블록 위례자이더파크(1,309세대)가 2026년 12월 입주한다. 650세대는 군관사이고 일반 분양분은 신혼희망타운 공공분양 55㎡ 440세대다.</p><p>분양가는 6억원 안팎(55A 15층 6.20억)이지만 총자산 기준을 넘어 수익공유형 모기지 의무가입 대상이라, 팔 때 시세차익의 10~50%를 기금과 나눈다. 거주의무 5년, 위례선 트램은 2027년으로 연기됐다.</p>` },
  {"id": "jeongja-thesharp-bundanghighest-musunwi", "category": "realestate", "region": "경기", "tag": "청약 언박싱 No.117", "title": "경기 - 더샵 분당하이스트 무순위 | 정자역 34세대 재공급 시세차익 점검, 84㎡ 평균 분양가 27.82억, 예상 프리미엄 -6.89억", "date": "2026-11-23", "dateLabel": "2026. 11. 23", "url": "posts/jeongja-thesharp-bundanghighest-musunwi.html", "thumb": "posts/images/jeongja-thesharp-bundanghighest-musunwi/thumb.jpg", "preview": "<p>분당 정자동 더샵 분당하이스트(1,149세대, 리모델링)에 무순위(사후) 2차 34세대가 나왔다. 1차 무순위와 같은 동·호수이고, 수도권 무주택세대구성원이면 청약통장 없이 11월 30일 하루 신청할 수 있다.</p><p>84㎡ 무순위 32세대 가중평균 27.82억원은 브동산 적정가 20.93억원보다 6.89억원 높아 예상 프리미엄은 -6.89억이다. 9월 기존 글(+9천만) 이후 바뀐 분양가·경쟁률·시세를 함께 정리했다.</p>"},
  {"id": "dongtan-geumgang-penterium-7-musunwi", "category": "realestate", "region": "경기", "tag": "청약 언박싱 No.116", "title": "경기 - 동탄 금강펜테리움 7차 센트럴파크 무순위·불법행위 재공급 | 2023년 분양가 그대로 5세대, 84㎡ 평균 분양가 5.53억, 예상 프리미엄 +1.48억", "date": "2026-11-23", "dateLabel": "2026. 11. 23", "url": "posts/dongtan-geumgang-penterium-7-musunwi.html", "thumb": "posts/images/dongtan-geumgang-penterium-7-musunwi/thumb.jpg", "preview": "<p>동탄2신도시 신동 금강펜테리움 7차 센트럴파크 무순위 4세대와 불법행위 재공급 1세대. 2023년 분양가 그대로인 84㎡ 평균 5.53억원으로, 단지 시세(리치고 7.01억) 기준 예상 프리미엄은 +1.48억이다.</p><p>접수는 11월 30일 하루, 잔금 80%를 2027년 1월 8일에 한 번에 낸다.</p>"},
  {"id": "sangok-xi-hillstate-haneulchae-musunwi", "category": "realestate", "region": "인천", "tag": "청약 언박싱 No.115", "title": "인천 - 산곡역자이힐스테이트앤하늘채 무순위 | 잔여 550세대 전국 무주택 추첨, 84㎡ 평균 분양가 9.68억, 예상 프리미엄 -480만", "date": "2026-11-20", "dateLabel": "2026. 11. 20", "url": "posts/sangok-xi-hillstate-haneulchae-musunwi.html", "thumb": "posts/images/sangok-xi-hillstate-haneulchae-musunwi/thumb.jpg", "preview": "<p>인천 부평구 산곡6구역 산곡역자이힐스테이트앤하늘채(2,706세대)에 무순위(사후) 550세대가 나왔다. 전국 무주택세대구성원이면 청약통장 없이 11월 24일 하루 신청할 수 있다.</p><p>84㎡ 무순위 57세대 가중평균 9.68억원은 브동산 적정가 9.63억원과 거의 같아 예상 프리미엄은 -480만이다. 59B는 적정가보다 약 3,930만원 높다.</p>"},
  {"id": "gochang-desian", "category": "realestate", "region": "전북", "tag": "청약 언박싱 No.114", "title": "전북 - 고창 데시앙 | 덕산지구 888세대 공공·민영 동시 공급, 84㎡ 평균 분양가 4.22억, 예상 프리미엄 +1,360만", "date": "2026-11-20", "dateLabel": "2026. 11. 20", "url": "posts/gochang-desian.html", "thumb": "posts/images/gochang-desian/thumb.jpg", "preview": "<p>2026년 11월 20일 입주자모집공고가 나왔다. 고창 덕산지구 2·3블록 888세대 중 84㎡ 공공분양 711세대의 가중평균 분양가는 4.22억원으로 브동산 적정가 4.36억원보다 낮아 예상 프리미엄은 +1,360만이다. 브동산 판정은 저평가다. 청약은 11월 30일~12월 2일, 당첨자 발표 12월 8일, 입주 2030년 2월 예정.</p>"},
  {"id": "doosan-weve-signature-gwangyang", "category": "realestate", "region": "전남", "tag": "청약 언박싱 No.113", "title": "전남 - 두산위브 시그니처 광양 | 중마동 120세대 공급, 84㎡ 평균 분양가 4.03억, 예상 프리미엄 −1,320만원", "date": "2026-11-20", "dateLabel": "2026. 11. 20", "url": "posts/doosan-weve-signature-gwangyang.html", "thumb": "posts/images/doosan-weve-signature-gwangyang/thumb.jpg", "preview": "<p>광양시 중동 575세대 중 120세대 분양. 전용 84㎡ 평균 4.03억 원. 11월 30일 특별공급.</p>"},
  {"id": "sosa-humanville", "category": "realestate", "region": "경기", "tag": "청약 언박싱 No.112", "title": "경기 - 소사 휴먼빌 | 59㎡ 평균 5.31억·84㎡ 7.51억, 청약 일정", "date": "2026-11-20", "dateLabel": "2026. 11. 20", "url": "posts/sosa-humanville.html", "thumb": "posts/images/sosa-humanville/thumb.jpg", "preview": "<p>부천 소사본동 79세대 중 45세대 분양. 59㎡ 평균 5.31억 원, 84㎡ 7.51억 원. 11월 30일 특별공급.</p>"},
  {"id": "yeonsan-sujain-centrio", "category": "realestate", "region": "부산", "tag": "청약 언박싱 No.111", "title": "부산 - 연산역 수자인 센트리오 | 59㎡ 평균 분양가 6.32억, 예상 프리미엄 +2,540만원", "date": "2026-11-20", "dateLabel": "2026. 11. 20", "url": "posts/yeonsan-sujain-centrio.html", "thumb": "posts/images/yeonsan-sujain-centrio/thumb.jpg", "preview": "<p>부산 연제구 연산역 수자인 센트리오는 139세대를 분양한다. 전용 59㎡ 평균 분양가 6.32억 원, 브동산 적정가 6.57억 원, 예상 프리미엄 +2,540만원이다. 11월 30일 특별공급부터다.</p>"},
  {"id":"xi-beyond-living","category":"space","tag":"공간이야기 No.005","title":"거실이 침실로 바뀐다면? 자이가 공개한 미래 아파트의 가변형 설계","date":"2026-11-20","dateLabel":"2026. 11. 20","url":"posts/xi-beyond-living.html", "thumb": "posts/images/xi-beyond-living/thumb.jpg","preview":"<p>자이 비욘드 리빙의 가변형 벽 IX 월은 거실과 방의 경계를 어떻게 바꿀까. 실제 적용 시 확인할 채광·소음·관리와 AI 홈의 도입 계획을 살펴봅니다.</p>"},
  { id: "gyeyang-a2-a3-first-move-in", category: "realestate", region: "인천", tag: "청약 언박싱 No.118", title: "인천 - 계양신도시 첫 입주 루시안트·리프포레 | 3기 신도시 첫 1,285가구, 84㎡ 분양가 5.84억, 예상 프리미엄 +2,720만", date: "2026-11-25", dateLabel: "2026. 11. 25", url: "posts/gyeyang-a2-a3-first-move-in.html", thumb: "posts/images/gyeyang-a2-a3-first-move-in/thumb.jpg", preview: `<p>3기 신도시 가운데 처음으로 2026년 12월 인천계양 A2블록 계양루시안트(공공분양 747가구)와 A3블록 계양리프포레(신혼희망타운 359가구·행복주택 179가구)가 입주한다.</p><p>2024년 본청약 84㎡ 분양가 5.84억원(5층 이상)을 계양하늘채파크포레·힐스테이트자이계양 KB 시세로 보정한 브동산 적정가 6.11억원과 비교하면 예상 프리미엄은 +2,720만(저평가)이다.</p>` },
  { id: "thesharp-cheonan-lac-one", category: "realestate", region: "충남", tag: "청약 언박싱 No.110", title: "충남 - 더샵 천안라크원 | 84㎡ 평균 분양가 6.17억, 예상 프리미엄 -5,420만", date: "2026-11-19", dateLabel: "2026. 11. 19", url: "posts/thesharp-cheonan-lac-one.html", thumb: "posts/images/thesharp-cheonan-lac-one/thumb.jpg", preview: "<p>천안 부대동 1,032세대 분양. 전용 84㎡ 평균 6.17억, 특별공급 11월 30일.</p>" },
  { id: "goyang-hanshin-thehue-firstone", category: "realestate", region: "경기", tag: "청약 언박싱 No.109", title: "경기 - 고양 한신더휴 퍼스트원 | 덕양구 행신동 일반분양 102세대, 84㎡ 평균 분양가 8.08억, 예상 프리미엄 +5,960만", date: "2026-11-18", dateLabel: "2026. 11. 18", url: "posts/goyang-hanshin-thehue-firstone.html", thumb: "posts/images/goyang-hanshin-thehue-firstone/thumb.jpg", preview: `<p>2026년 11월 19일 입주자모집공고가 나왔다. 고양 덕양구 행신2의1구역 재건축 272세대 중 일반분양 102세대, 84㎡ 31세대의 가중평균 분양가는 8.08억원으로 브동산 적정가 8.68억원보다 낮아 예상 프리미엄은 +5,960만이다. 브동산 판정은 저평가다. 청약은 11월 30일~12월 2일, 당첨자 발표 12월 9일, 입주 2029년 5월 예정.</p>` },
  { id: "gumi-parkone-desian", category: "realestate", region: "경북", tag: "청약 언박싱 No.108", title: "경북 - 구미 파크원 데시앙 | 도량동 1단지 1,355세대, 84㎡ 평균 분양가 5.18억, 예상 프리미엄 +2,730만", date: "2026-11-18", dateLabel: "2026. 11. 18", url: "posts/gumi-parkone-desian.html", thumb: "posts/images/gumi-parkone-desian/thumb.jpg", preview: `<p>2026년 11월 18일 입주자모집공고가 나왔다. 84㎡ 654세대의 가중평균 분양가는 5.18억원으로 브동산 적정가 5.45억원보다 낮아 예상 프리미엄은 +2,730만이다. 브동산 판정은 저평가다. 청약은 11월 23~25일, 당첨자 발표 12월 2일, 입주 2030년 2월 예정.</p>` },
  { id: "doosan-weve-trezium-iksan", category: "realestate", region: "전북", tag: "청약 언박싱 No.107", title: "전북 - 두산위브 트레지움 익산 | 동산동 591세대 중 일반분양 251세대, 84㎡ 평균 분양가 4.53억, 예상 프리미엄 -500만", date: "2026-11-18", dateLabel: "2026. 11. 18", url: "posts/doosan-weve-trezium-iksan.html", thumb: "posts/images/doosan-weve-trezium-iksan/thumb.jpg", preview: `<p>익산 동산동 세경1차 재건축, 591세대 중 일반분양 251세대. 84㎡ 가중평균 분양가 4.53억 대비 브동산 적정가는 4.48억으로, 예상 프리미엄은 -500만 수준이다. 브동산 판정은 적정이다.</p>` },
  { id: "gyeongnam-honam-jeju-firstcome-20261117", category: "realestate", region: "경남·호남·제주", tag: "미분양 랭킹 No.005", title: "경남·호남·제주 - 미분양 선착순 단지 TOP16 | 실거주로 해볼 만한 곳은?, 1위 힐스테이트 양산더스카이 예상 프리미엄은 +3,370만", date: "2026-11-17", dateLabel: "2026. 11. 17", url: "posts/gyeongnam-honam-jeju-firstcome-20261117.html", thumb: "posts/images/gyeongnam-honam-jeju-firstcome-20261117/thumb.jpg", preview: `<p>청약통장 없이 동·호수를 골라 계약할 수 있는 경남·광주·전북·전남·제주 미분양 선착순 단지 16곳을 브동산 모형으로 계산해 분양가 대비 증감률 순으로 정리했다. 1위는 힐스테이트 양산더스카이(+6.4%, +3,370만)다.</p>` },
  { id: "daegu-gyeongbuk-gangwon-firstcome-20261117", category: "realestate", region: "대구·경북·강원", tag: "미분양 랭킹 No.004", title: "대구·경북·강원 - 미분양 선착순 단지 TOP7 | 실거주로 해볼 만한 곳은?, 1위 달서자이 제니크 예상 프리미엄은 +120만", date: "2026-11-17", dateLabel: "2026. 11. 17", url: "posts/daegu-gyeongbuk-gangwon-firstcome-20261117.html", thumb: "posts/images/daegu-gyeongbuk-gangwon-firstcome-20261117/thumb.jpg", preview: `<p>청약통장 없이 동·호수를 골라 계약할 수 있는 대구·경북·강원 미분양 선착순 단지 7곳을 브동산 모형으로 계산해 분양가 대비 증감률 순으로 정리했다. 1위는 달서자이 제니크(+0.2%, +120만)다.</p>` },
  { id: "busan-ulsan-firstcome-20261117", category: "realestate", region: "부산·울산", tag: "미분양 랭킹 No.003", title: "부산·울산 - 미분양 선착순 단지 TOP20 | 시세 수준에 고를 수 있는 곳은?, 1위 그랑라크 에일린의 뜰 예상 프리미엄은 +7,380만", date: "2026-11-17", dateLabel: "2026. 11. 17", url: "posts/busan-ulsan-firstcome-20261117.html", thumb: "posts/images/busan-ulsan-firstcome-20261117/thumb.jpg", preview: `<p>청약통장 없이 동·호수를 골라 계약할 수 있는 부산·울산 미분양 선착순 단지 20곳을 브동산 모형으로 계산해 분양가 대비 증감률 순으로 정리했다. 1위는 그랑라크 에일린의 뜰(+9.6%, +7,380만)다.</p>` },
  { id: "chungcheong-firstcome-20261117", category: "realestate", region: "충청권", tag: "미분양 랭킹 No.002", title: "충청권 - 미분양 선착순 단지 TOP22 | 실거주로 해볼 만한 곳은?, 1위 대전 문화공원 수자인 예상 프리미엄은 +2,900만", date: "2026-11-17", dateLabel: "2026. 11. 17", url: "posts/chungcheong-firstcome-20261117.html", thumb: "posts/images/chungcheong-firstcome-20261117/thumb.jpg", preview: `<p>청약통장 없이 동·호수를 골라 계약할 수 있는 충남·대전·충북·세종 미분양 선착순 단지 22곳을 브동산 모형으로 계산해 분양가 대비 증감률 순으로 정리했다. 1위는 대전 문화공원 수자인(+5.4%, +2,900만)다.</p>` },
  { id: "sudogwon-firstcome-top30-202611", category: "realestate", region: "수도권", tag: "미분양 랭킹 No.001", title: "수도권 - 미분양 선착순 단지 TOP30 | 지금 해볼 만한 단지가 있을까?, 1위 오산헤리티지자이 예상 프리미엄은 +1,450만", date: "2026-11-16", dateLabel: "2026. 11. 16", url: "posts/sudogwon-firstcome-top30-202611.html", thumb: "posts/images/sudogwon-firstcome-top30-202611/thumb.jpg", preview: `<p>청약통장 없이 동·호수를 골라 계약할 수 있는 수도권 미분양 선착순 단지 30곳을 브동산 모형으로 계산해 분양가 대비 증감률 순으로 정리했다. 분양가보다 적정가격이 높게 나온 곳은 2곳뿐이고, 1위 오산헤리티지자이가 +1.8%(+1,450만)다.</p>` },
  { id: "gold-vs-apartment-trading-costs", category: "realestate", region: "전국", tag: "청약 언박싱 No.102", title: "전국 - 금과 아파트 | 금 1돈 사고팔 때 10만 원 차이, 부동산 거래비용과 비교하면", date: "2026-11-14", dateLabel: "2026. 11. 14", url: "posts/gold-vs-apartment-trading-costs.html", thumb: "posts/images/gold-vs-apartment-trading-costs/thumb.jpg", preview: `<p>금값이 내려왔다는 뉴스 뒤에는 늘 같은 질문이 따라온다. 지금 금을 살까, 집을 살까? 어디가 오를지 맞히기 전에 먼저 확인할 것이 있다. 사고팔 때 얼마가 드는가다.</p>` },
  {
    id: "ulsan-hwajeong1-arel",
    category: "realestate",
    region: "울산",
    tag: "청약 언박싱 No.103",
    title: "울산 - 화정1지구 아르엘 | 동구 화정동 802세대, 84㎡ 평균 분양가 5.56억, 예상 프리미엄 -4,930만",
    date: "2026-11-14",
    dateLabel: "2026. 11. 14",
    url: "posts/ulsan-hwajeong1-arel.html", thumb: "posts/images/ulsan-hwajeong1-arel/thumb.jpg",
    preview: `<p>2026년 11월 13일 입주자모집공고가 나왔다. 84㎡ 580세대의 가중평균 분양가는 5.56억원으로 브동산 적정가 5.07억원보다 높아 예상 프리미엄은 -4,930만이다. 브동산 판정은 고평가다. 청약은 11월 23~25일, 입주는 2029년 11월 예정이다.</p>`
  },
  { id: "gyeongsan-richel-eduforet", category: "realestate", region: "경북", tag: "청약 언박싱 No.106", title: "경북 - 리첼 에듀포레 경산역 | 경산역 도보권 일반분양 201세대, 84㎡ 평균 분양가 6.03억, 예상 프리미엄 -1.19억", date: "2026-11-14", dateLabel: "2026. 11. 14", url: "posts/gyeongsan-richel-eduforet.html", thumb: "posts/images/gyeongsan-richel-eduforet/thumb.jpg", preview: `<p>경산역 도보권 지역주택조합 아파트, 일반분양 201세대. 84㎡ 공고 분양가 가중평균 6.03억 대비 브동산 적정가는 4.83억으로 산출됐다.</p>` },
  { id: "ansan-sinkil2-a6-newlywed", category: "realestate", region: "경기", tag: "청약 언박싱 No.105", title: "경기 - 안산신길2 A-6블록 신혼희망타운 | 공공분양 251세대, 55㎡ 분양가 4.47억, 예상 프리미엄 -1,300만", date: "2026-11-14", dateLabel: "2026. 11. 14", url: "posts/ansan-sinkil2-a6-newlywed.html", thumb: "posts/images/ansan-sinkil2-a6-newlywed/thumb.jpg", preview: `<p>LH 신혼희망타운 공공분양 251세대. 55㎡ 분양가 4.47억 대비 브동산 적정가는 4.34억으로, 예상 프리미엄은 -1,300만 수준이다.</p>` },
  { id: "hoban-summit-choryang", category: "realestate", region: "부산", tag: "청약 언박싱 No.102", title: "부산 - 호반써밋 초량 | 초량3구역 재개발 일반분양 236세대, 84㎡ 평균 분양가 7.25억, 예상 프리미엄 -4,900만", date: "2026-11-14", dateLabel: "2026. 11. 14", url: "posts/hoban-summit-choryang.html", thumb: "posts/images/hoban-summit-choryang/thumb.jpg", preview: `<p>부산 동구 초량3구역 재개발 일반분양 236세대. 84㎡A 세대수 가중평균 분양가 7.25억 대비 브동산 적정가는 6.76억으로, 예상 프리미엄은 -4,900만 수준이다.</p>` },
  { id: "bucheon-daejang-haustory-decent", category: "realestate", region: "경기", tag: "청약 언박싱 No.101", title: "경기 - 부천대장 하우스토리 디센트 | 84㎡ 평균 분양가 8.47억, 예상 프리미엄 -5,640만", date: "2026-11-14", dateLabel: "2026. 11. 14", url: "posts/bucheon-daejang-haustory-decent.html", thumb: "posts/images/bucheon-daejang-haustory-decent/thumb.jpg", preview: `<p>분양가상한제가 적용된 3기 신도시 공공분양이라 싸다는 말이 많다. 그런데 역세권·초품아와 3기 신도시 개발잠재력을 반영해 계산한 84㎡ 적정가는 7.91억, 분양가는 8.47억이다. 이 차이는 어떻게 읽어야 할까?</p>` },
  { id: "anyang-xi-the-forest-unranked", category: "realestate", region: "경기", tag: "청약 언박싱 No.100", title: "경기 - 안양자이 더 포레스트 | 무순위 청약, 59㎡ 잔여 1세대 자격과 일정 총정리", date: "2026-11-12", dateLabel: "2026. 11. 12", url: "posts/anyang-xi-the-forest-unranked.html", thumb: "posts/images/anyang-xi-the-forest-unranked/thumb.jpg", preview: `<p>3년 전 청약했던 단지에 이번에는 딱 한 세대가 무순위로 나왔다. 안양자이 더 포레스트 59㎡, 접수는 11월 16일 하루다. 자격과 가격부터 확인하자.</p>` },
  { id: "hannam-the-hill-190", category: "realestate", region: "서울", tag: "청약 언박싱 No.099", title: "서울 - 한남더힐 | 옥주현 190억 거래, 역대 최고가를 숫자로 뜯어보기", date: "2026-11-11", dateLabel: "2026. 11. 11", url: "posts/hannam-the-hill-190.html", thumb: "posts/images/hannam-the-hill-190/thumb.jpg", preview: `<p>서울 한남동 한남더힐에서 190억 원짜리 거래가 나왔다는 보도가 있었다. 한남더힐 역대 최고가라는데, 이 숫자를 어떻게 읽어야 할까?</p>` },
  { id: "elementary-enrollment-30man", category: "space", tag: "공간이야기 No.004", title: "초등 입학생 30만 명 붕괴, 내 집값에는 어떤 영향이 있을까", date: "2026-11-09", dateLabel: "2026. 11. 9", url: "posts/elementary-enrollment-30man.html", thumb: "posts/images/elementary-enrollment-30man/thumb.jpg", preview: `<p>올해 초등학교에 입학한 아이가 30만 명 안팎이라고 한다. 통계를 낸 이래 처음 보는 숫자라는데, 이 숫자가 우리 집값과는 어떤 관계가 있을까?</p>` },
  { id: "mullae-lottecastle-newstay", category: "realestate", region: "서울", tag: "청약 언박싱 No.098", title: "서울 - 문래 롯데캐슬 | 8년 임대 끝나면 내 집 될까? 분양전환·임대조건 총정리", date: "2026-11-08", dateLabel: "2026. 11. 8", url: "posts/mullae-lottecastle-newstay.html", thumb: "posts/images/mullae-lottecastle-newstay/thumb.jpg", preview: "<p>문래 롯데캐슬의 임대조건과 분양전환 여부를 정리했다. 2020년 4월 입주 시작을 기준으로 2028년 무렵 추정하며, 법정 입주지정기간 개시일 및 계약 확인이 필요하다. 공식 분양전환 계획과 가격은 미확정이다.</p>" },
  { id: "siheung-geomo-artera", category: "realestate", region: "경기", tag: "청약 언박싱 No.094", title: "경기 - 시흥 거모 아테라 | 59㎡ 평균 분양가 4.58억, 예상 프리미엄 -9,900만", date: "2026-11-08", dateLabel: "2026. 11. 8", url: "posts/siheung-geomo-artera.html", thumb: "posts/images/siheung-geomo-artera/thumb.jpg", preview: `<p>시흥 거모 아테라의 공식 공고·분양가·청약 조건을 정리했다.</p><p>59㎡ 평균 4.58억원 · 예상 프리미엄 -9,900만</p>` },
  { id: "gwangju-jeil-foredu", category: "realestate", region: "경기", tag: "청약 언박싱 No.095", title: "경기 - 제일풍경채 광주 포에듀 | 84㎡ 평균 분양가 6.71억, 예상 프리미엄 -7,100만", date: "2026-11-08", dateLabel: "2026. 11. 8", url: "posts/gwangju-jeil-foredu.html", thumb: "posts/images/gwangju-jeil-foredu/thumb.jpg", preview: `<p>제일풍경채 광주 포에듀의 공식 공고·분양가·청약 조건을 정리했다.</p><p>84㎡ 가중평균 6.71억원 · 예상 프리미엄 -7,100만</p>` },
  { id: "namchuncheon-centreville", category: "realestate", region: "강원", tag: "청약 언박싱 No.096", title: "강원 - 남춘천 센트레빌 | 84㎡ 평균 분양가 5.96억, 예상 프리미엄 +8,900만", date: "2026-11-08", dateLabel: "2026. 11. 8", url: "posts/namchuncheon-centreville.html", thumb: "posts/images/namchuncheon-centreville/thumb.jpg", preview: `<p>남춘천 센트레빌의 공식 공고·분양가·청약 조건을 정리했다.</p><p>84㎡ 가중평균 5.96억원 · 예상 프리미엄 +8,900만</p>` },
  { id: "jeju-samdo-land-lease", category: "realestate", region: "제주", tag: "청약 언박싱 No.097", title: "제주 - 삼도이동 토지임대부 분양주택 | 건물만 분양받는 72세대, 꼭 알아야 할 조건", date: "2026-11-08", dateLabel: "2026. 11. 8", url: "posts/jeju-samdo-land-lease.html", thumb: "posts/images/jeju-samdo-land-lease/thumb.jpg", preview: `<p>삼도이동 토지임대부 분양주택의 공식 공고·분양가·청약 조건을 정리했다.</p><p>59A 건물분양가 2.90~3.02억원 · 월 토지임대료 298,840원</p>` },
  { id: "gwanggyo-centreville-general-vs-equity", category: "realestate", region: "경기", tag: "청약 언박싱 No.093", title: "경기 - 광교 자연앤 센트레빌 | 일반분양 vs 지분적립형, 실제로 얼마가 필요할까", date: "2026-11-06", dateLabel: "2026. 11. 6", url: "posts/gwanggyo-centreville-general-vs-equity.html", thumb: "posts/images/gwanggyo-centreville-general-vs-equity/thumb.jpg", preview: "<p>84㎡ 일반분양은 입주까지 9.49억원, 59㎡ 지분적립형은 입주 때 2.37억~5.01억원. 같은 단지, 다른 돈의 구조를 공고문 기준으로 계산했다.</p>" },
  { id: "guri-galmae-insville-decent", category: "realestate", region: "경기", tag: "청약 언박싱 No.087", title: "경기 - 구리갈매역세권 신안인스빌 디센트 | 213세대, 84㎡ 적정가 7.83억, 예상 프리미엄 +2,960만", date: "2026-11-05", dateLabel: "2026. 11. 5", url: "posts/guri-galmae-insville-decent.html", thumb: "posts/images/guri-galmae-insville-decent/thumb.jpg", preview: "<p>갈매역세권 B-1블록 213세대. 84㎡ 공고 분양가 7.2~7.9억 대비 브동산 적정가는 7.83억으로 산출됐다.</p>" },
  { id: "ansan-sinkil2-b1-public", category: "realestate", region: "경기", tag: "청약 언박싱 No.088", title: "경기 - 안산신길2 B-1블록 | LH 공공분양 387세대(사전청약 263세대), 84㎡ 평균 분양가 5.84억, 예상 프리미엄 -1,680만", date: "2026-11-05", dateLabel: "2026. 11. 5", url: "posts/ansan-sinkil2-b1-public.html", thumb: "posts/images/ansan-sinkil2-b1-public/thumb.jpg", preview: "<p>LH 공공분양 387세대 중 신규 청약 124세대. 84㎡ 평균 분양가 5.84억 대비 브동산 적정가는 5.67억이다.</p>" },
  { id: "yongin-jungang-hights-guseong", category: "realestate", region: "경기", tag: "청약 언박싱 No.089", title: "경기 - 중앙하이츠 구성 플랫폼시티 | 용인 마북동 가로주택정비 일반분양 76세대, 59㎡ 평균 분양가 6.11억, 예상 프리미엄 +2.42억", date: "2026-11-05", dateLabel: "2026. 11. 5", url: "posts/yongin-jungang-hights-guseong.html", thumb: "posts/images/yongin-jungang-hights-guseong/thumb.jpg", preview: "<p>용인 마북동 가로주택정비 일반분양 76세대. 59㎡ 평균 분양가 6.11억 대비 브동산 적정가는 8.53억으로 산출됐다.</p>" },
  { id: "gyeyang-daebang-elium-eduhpark", category: "realestate", region: "인천", tag: "청약 언박싱 No.090", title: "인천 - 계양신도시 대방 엘리움 에듀파크 | 공고 전 536세대, 84㎡ 적정가 6.49억(분양가 미공개)", date: "2026-11-05", dateLabel: "2026. 11. 5", url: "posts/gyeyang-daebang-elium-eduhpark.html", thumb: "posts/images/gyeyang-daebang-elium-eduhpark/thumb.jpg", preview: "<p>모집공고 전 계양 A21블록 536세대. 84㎡ 브동산 적정가는 6.49억이며 분양가는 공고 후 업데이트한다.</p>" },
  { id: "wangsuk-hanshin-theh-centum", category: "realestate", region: "경기", tag: "청약 언박싱 No.091", title: "경기 - 왕숙 한신더휴 센텀 | 59㎡ 평균 분양가 6.02억, 예상 프리미엄 +1.74억", date: "2026-11-19", dateLabel: "2026. 11. 19", url: "posts/wangsuk-hanshin-theh-centum.html", thumb: "posts/images/wangsuk-hanshin-theh-centum/thumb.jpg", preview: "<p>남양주 왕숙 A-17 공공분양 379세대. 전용 59㎡ 평균 6.02억, 특별공급 11월 30일.</p>" },
  { id: "songdo-the-sharp-granter-g5-6-musunwi", category: "realestate", region: "인천", tag: "청약 언박싱 No.092", title: "인천 - 더샵 송도그란테르 G5-6블록 | 무순위 118K 1세대 17.64억, 예상 프리미엄 +3.57억", date: "2026-11-05", dateLabel: "2026. 11. 5", url: "posts/songdo-the-sharp-granter-g5-6-musunwi.html", thumb: "posts/images/songdo-the-sharp-granter-g5-6-musunwi/thumb.jpg", preview: "<p>송도 G5-6블록 무순위 118K 1세대의 공급금액 17.64억, 타입별 평면·커뮤니티와 브동산 적정가 21.21억을 한 글에 정리했다.</p>" },
  { id: "balcony-story", category: "space", tag: "공간이야기 No.003", title: "우리 집 베란다는 어디로 사라졌을까", date: "2026-11-05", dateLabel: "2026. 11. 5", url: "posts/balcony-story.html", thumb: "posts/images/balcony-story/thumb.jpg", preview: `<p>예전 집에는 빨래도 널고 화분도 두던 베란다가 있었다. 요즘 집에서는 그 자리가 거실이 된 것 같다. 우리 집 베란다는 어디로 사라졌을까?</p>` },
  { id: "same-84-different-space", category: "space", tag: "공간이야기 No.002", title: "같은 84㎡인데 왜 우리 집은 더 좁을까", date: "2026-11-05", dateLabel: "2026. 11. 5", url: "posts/same-84-different-space.html", thumb: "posts/images/same-84-different-space/thumb.jpg", preview: `<p>같은 84㎡라는데 친구 집에 가면 왜 더 넓게 느껴질까? 이유는 계약서에 적히지 않는 면적에 있었다.</p>` },
  {
    id: "songdo-logebien-moaelgaa",
    category: "realestate",
    region: "인천",
    tag: "청약 언박싱 No.086",
    title: "인천 - 송도 대광로제비앙 모아엘가 | 11공구 워터프론트 앞 592세대, 84㎡ 평균 분양가 8.80억, 예상 프리미엄 -1,870만",
    date: "2026-11-27",
    dateLabel: "2026. 11. 27",
    url: "posts/songdo-logebien-moaelgaa.html", thumb: "posts/images/songdo-logebien-moaelgaa/thumb.jpg",
    preview: `
      <p>인천 송도국제도시 11공구 RC2블록 송도 대광로제비앙 모아엘가, 전 세대 전용 84㎡ 592세대. 84㎡ 분양가 가중평균 8.80억원 대비 브동산 적정가는 8.61억원으로 예상 프리미엄은 -1,870만이다. 브동산 판정은 적정이다.</p><p>2026년 11월 27일 입주자모집공고, 특별공급 12월 7일·1순위 12월 8일, 입주는 2030년 1월 예정이며 비규제지역·전매제한 6개월·재당첨제한 없음이다.</p>
    `
  },
  {
    id: "yongdu-lottecastle",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.085",
    title: "서울 - 용두동 롯데캐슬 | 홈플러스 동대문점 부지 417세대, 84㎡ 적정가 20.75억(분양가 미공개)",
    date: "2026-11-04",
    dateLabel: "2026. 11. 4",
    url: "posts/yongdu-lottecastle.html", thumb: "posts/images/yongdu-lottecastle/thumb.jpg",
    preview: `
      <p>서울 동대문구 용두동 33-1 일대 옛 홈플러스 동대문점 부지의 '용두동 롯데캐슬'은 지하 7층~지상 49층 3개 동 417세대(일반분양 340세대 보도) 주상복합이다. 브동산 모형 84㎡ 적정가는 20.75억원이다.</p><p>2026년 12월 분양 예정이며 공사 예정기간은 2027년 1월~2032년 2월이다. 분양가·청약일정·입주예정월은 미정이라 예상 프리미엄은 산출하지 않았고, 공고 후 갱신한다.</p>
    `
  },
  {
    id: "switzen-civilization-clash",
    category: "brand",
    tag: "브랜드 언박싱 No.003",
    title: "아이를 키워본 사람이라면, 이 광고를 그냥 지나치기 어렵다 — 스위첸 ‘문명의 충돌’에서 ‘식구의 부활’까지",
    date: "2026-11-03",
    dateLabel: "2026. 11. 3",
    url: "posts/switzen-civilization-clash.html", thumb: "posts/images/switzen-civilization-clash/thumb.jpg",
    preview: `
      <p>문명의 충돌 2를 보다가 울었다. 아파트 광고였는데, 단지 이름도 평면도도 분양가도 나오지 않는 2분 10초짜리 영상이 왜 이렇게 오래 남는지 궁금해서 스위첸의 세 캠페인을 다시 돌려 봤다.</p>
    `
  },
  {
    id: "why-84-and-59-sqm",
    category: "space",
    tag: "공간이야기 No.001",
    title: "85도 60도 아닌 84와 59 — 국민평형 숫자는 어디서 나왔을까",
    date: "2026-11-03",
    dateLabel: "2026. 11. 3",
    url: "posts/why-84-and-59-sqm.html", thumb: "posts/images/why-84-and-59-sqm/thumb.jpg",
    preview: `
      <p>아파트 타입표에서 84.99는 봐도 85.01은 한 번도 못 봤다. 85도 아니고 왜 84일까, 59는 왜 60이 아닐까. 찾아보니 생각보다 사람 냄새 나는 이유였다.</p>
    `
  },
  {
    id: "uijeongbu-feliztower-yangwoo",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.084",
    title: "경기 - 의정부역 펠리스타워 양우내안애 | 49층 1,252세대 중 일반분양 414세대, 84㎡ 평균 분양가 7.98억, 예상 프리미엄 -290만",
    date: "2026-11-02",
    dateLabel: "2026. 11. 2",
    url: "posts/uijeongbu-feliztower-yangwoo.html", thumb: "posts/images/uijeongbu-feliztower-yangwoo/thumb.jpg",
    preview: `<p>11월 6일 모집공고가 나왔다. 84㎡ 가중평균 분양가 7.98억원 대비 브동산 적정가는 7.95억원, 예상 프리미엄은 -290만으로 사실상 무피다. 입주는 2031년 1월 예정이다.</p>`
  },
  {
    id: "armusee-xi-ansan",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.083",
    title: "경기 - 아르뮤제자이 | 안산 성포동 984세대 49층, 84㎡ 평균 분양가 10.86억, 예상 프리미엄 -1.03억",
    date: "2026-11-02",
    dateLabel: "2026. 11. 2",
    url: "posts/armusee-xi-ansan.html", thumb: "posts/images/armusee-xi-ansan/thumb.jpg",
    preview: `<p>2026년 11월 12일 입주자모집공고가 나왔다. 84㎡ 가중평균 분양가는 10.86억원으로 브동산 적정가 9.83억원보다 높아 예상 프리미엄은 -1.03억이다. 브동산 판정은 고평가다. 청약은 11월 23~25일, 입주는 2031년 3월 예정이다.</p>`
  },
  {
    id: "nonsan-elif-the-edition",
    category: "realestate",
    region: "충남",
    tag: "청약 언박싱 No.104",
    title: "충남 - 엘리프 논산 디에디션 | 499세대 84㎡, 평균 분양가 5.05억, 예상 프리미엄 -5,290만",
    date: "2026-11-14",
    dateLabel: "2026. 11. 14",
    url: "posts/nonsan-elif-the-edition.html", thumb: "posts/images/nonsan-elif-the-edition/thumb.jpg",
    preview: `<p>2026년 11월 13일 입주자모집공고가 나왔다. 전 세대 전용 84㎡ 499세대의 가중평균 분양가는 5.05억원으로 브동산 적정가 4.52억원보다 높아 예상 프리미엄은 -5,290만이다. 브동산 판정은 고평가다. 전매제한·재당첨제한·거주의무는 없고, 청약은 11월 23~25일, 입주는 2030년 1월 예정이다.</p>`
  },
  {
    id: "pyeongtaek-godeok-woomi-lynn-premier",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.082",
    title: "경기 - 평택 고덕 우미 린 더 프리미어 | 고덕 국제화계획지구 623세대 분양가상한제, 84㎡ 평균 분양가 5.82억, 예상 프리미엄 +1.1억",
    date: "2026-11-02",
    dateLabel: "2026. 11. 2",
    url: "posts/pyeongtaek-godeok-woomi-lynn-premier.html", thumb: "posts/images/pyeongtaek-godeok-woomi-lynn-premier/thumb.jpg",
    preview: `
      <p>경기 평택시 고덕 국제화계획지구 Abc-33블록의 '평택 고덕 우미 린 더 프리미어'는 623세대 전 가구가 일반분양이며 84㎡ 평균 분양가는 가중평균 5.82억원이다. 브동산 적정가는 6.93억원으로 예상 프리미엄은 +1.1억이다. 브동산 판정은 저평가다.</p><p>2026년 10월 30일 입주자모집공고 후 11월 9일 특별공급, 10~11일 일반공급 청약, 17일 당첨자 발표를 거쳐 11월 29일~12월 1일 계약하며 입주는 2029년 5월 예정이다. 분양가상한제 적용 단지다.</p>
    `
  },
  {
    id: "hanwha-forena-jije",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.081",
    title: "경기 - 한화포레나 지제역 | 평택 세교동 1,098세대, 84㎡ 평균 분양가 6.95억, 예상 프리미엄 +0.58억",
    date: "2026-11-02",
    dateLabel: "2026. 11. 2",
    url: "posts/hanwha-forena-jije.html", thumb: "posts/images/hanwha-forena-jije/thumb.jpg",
    preview: `
      <p>경기 평택시 세교동 725번지 일원의 '한화포레나 지제역'은 1,098세대 전 가구가 일반분양이며 84㎡ 평균 분양가는 가중평균 6.95억원이다. 브동산 적정가는 7.53억원으로 예상 프리미엄은 +0.58억이다. 브동산 판정은 저평가다.</p><p>2026년 10월 29일 입주자모집공고 후 11월 9일 특별공급, 10~11일 일반공급 청약, 18일 당첨자 발표를 거쳐 11월 29일~12월 1일 계약하며 입주는 2029년 11월 예정이다. 분양가상한제 미적용·비규제지역이다.</p>
    `
  },
  {
    id: "hillstate-isu-central",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.080",
    title: "서울 - 힐스테이트 이수역센트럴 | 사당동 931세대 중 일반분양 170세대, 84㎡ 평균 분양가 21.67억, 예상 프리미엄 +3.08억",
    date: "2026-11-01",
    dateLabel: "2026. 11. 1",
    url: "posts/hillstate-isu-central.html", thumb: "posts/images/hillstate-isu-central/thumb.jpg",
    preview: `
      <p>서울 동작구 사당동 155-4, 사당3동 지역주택조합이 현대건설을 통해 공급한 '힐스테이트 이수역센트럴'은 931세대 중 170세대가 일반분양이며 84㎡ 평균 분양가는 가중평균 21.67억원이다. 브동산 적정가는 24.75억원으로 예상 프리미엄은 +3.08억이다. 브동산 판정은 저평가다.</p><p>2025년 10월 2일 입주자모집공고 후 10월 15일 1순위 청약(평균 326.74대 1)을 거쳐 11월 2~4일 계약까지 이미 끝났고 입주는 2028년 4월 예정이다. 정당계약 개시 8일 만에 전 세대 계약이 완료됐다.</p>
    `
  },
  {
    id: "acro-de-seocho",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.079",
    title: "서울 - 아크로 드 서초 | 강남역 더블역세권 59㎡ 56가구, 예상 프리미엄 +14.50억",
    date: "2026-11-01",
    dateLabel: "2026. 11. 1",
    url: "posts/acro-de-seocho.html", thumb: "posts/images/acro-de-seocho/thumb.jpg",
    preview: `
      <p>서울 서초구 서초동 1333번지 일원, DL이앤씨가 짓는 '아크로 드 서초'다. 1,161세대 중 일반분양은 전용 59㎡대 56세대뿐이며, 2026년 3월 20일 입주자모집공고 후 청약이 이미 끝났다.</p><p>56세대 가중평균 분양가는 18.12억원, 브동산 적정가는 32.62억원으로 예상 프리미엄은 +14.50억이다. 브동산 판정은 저평가다. 1순위 평균 경쟁률 1,099.1대1, 59C형은 당첨 가점 만점(84점) 사례까지 나왔다.</p>
    `
  },
  {
    id: "raemian-trinion",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.078",
    title: "서울 - 래미안 트리니원 | 반포주공1단지 3주구 506세대, 84㎡ 평균 분양가 26.64억(상한제), 예상 프리미엄 +36.44억",
    date: "2026-11-01",
    dateLabel: "2026. 11. 1",
    url: "posts/raemian-trinion.html", thumb: "posts/images/raemian-trinion/thumb.jpg",
    preview: `
      <p>서울 서초구 반포동 1109, 반포주공1단지 3주구를 삼성물산이 재건축한 '래미안 트리니원'은 2,091세대 중 506세대가 일반분양이며 84㎡ 평균 분양가는 분양가상한제 적용으로 26.64억원에 그쳤다. 브동산 적정가는 63.08억원으로 예상 프리미엄은 +36.44억이다. 브동산 판정은 저평가다.</p><p>2025년 10월 31일 입주자모집공고 후 11월 청약·당첨자 발표, 12월 계약까지 이미 끝났고 입주는 2026년 8월 예정이다. 1순위 평균 237.5대 1, 최고 당첨가점 82점을 기록했다.</p>
    `
  },
  {
    id: "junghwa-raon-private-centro",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.077",
    title: "서울 - 중화역 라온프라이빗 센트로 | 7호선 중화역 초역세권 176세대, 84㎡ 평균 분양가 12.51억, 예상 프리미엄 +6,380만",
    date: "2026-11-25",
    dateLabel: "2026. 11. 25",
    url: "posts/junghwa-raon-private-centro.html", thumb: "posts/images/junghwa-raon-private-centro/thumb.jpg",
    preview: `
      <p>서울 중랑구 중화동 303-9번지, 7호선 중화역 도보 2분 거리에 라온건설이 짓는 176세대(일반분양 113세대) 단지다. 2026년 11월 6일 입주자모집공고 기준 84㎡ 세대수 가중평균 분양가는 12.51억원이고, 1순위는 53세대 모집에 1,052건이 접수됐다.</p><p>브동산이 e편한세상화랑대·사가정센트럴아이파크 2곳의 84㎡ KB 시세를 평점·연식 보정해 산출한 적정가는 13.15억원, 예상 프리미엄은 +6,380만(저평가)이다.</p>
    `
  },
  {
    id: "dh-sinbanpo-esterra",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.076",
    title: "서울 - 디에이치 신반포에스테라 | 잠원동 160세대 중 84㎡ 28세대 최고가 입찰, 입찰기준가 평균 43.06억, 예상 프리미엄 +3.2억(입찰기준가 대비)",
    date: "2026-11-01",
    dateLabel: "2026. 11. 1",
    url: "posts/dh-sinbanpo-esterra.html", thumb: "posts/images/dh-sinbanpo-esterra/thumb.jpg",
    preview: `
      <p>서초구 잠원동 신반포22차 재건축 '디에이치 신반포에스테라'가 10월 30일 입찰공고를 냈다. 160세대 중 84㎡ 28세대만 최고가 입찰로 공급되며 입찰기준가 평균은 43.06억원이다.</p><p>브동산 적정가는 46.23억원으로 예상 프리미엄은 +3.2억이지만, 최고가 입찰이라 낙찰가가 기준가보다 오르면 이 폭은 줄어든다. 브동산 판정은 저평가다.</p>
    `
  },
  {
    id: "seocho-lottecastle-artpalace",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.075",
    title: "서울 - 서초 롯데캐슬 아트팰리스 | 청년안심주택 일반분양 146세대, 37㎡ 평균 분양가 9.97억, 예상 프리미엄 -1,380만",
    date: "2026-12-03",
    dateLabel: "2026. 12. 3",
    url: "posts/seocho-lottecastle-artpalace.html", thumb: "posts/images/seocho-lottecastle-artpalace/thumb.jpg",
    preview: `
      <p>2026년 12월 3일 입주자모집공고가 나왔다. 서울 서초구 서초동 서초 롯데캐슬 아트팰리스(청년안심주택) 일반분양 146세대 가운데 주력인 37㎡ 타입군 77세대의 가중평균 분양가는 9.97억원으로, 브동산 적정가 9.83억원보다 조금 높아 예상 프리미엄은 -1,380만이다. 브동산 판정은 적정이다.</p><p>준공 후 분양이라 계약금 10%·잔금 90%(입주 2027년 2월), 투기과열지구(재당첨제한 10년·전매제한 3년), 특별공급 12월 14일, 1순위 12월 15일, 당첨자 발표 12월 23일이다.</p>
    `
  },
  {
    id: "gwacheon-detre-prestige",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.074",
    title: "경기 - 과천 디에트르 퍼스티지 | 과천 거주 무주택세대주 대상 2세대, 예상 프리미엄 +9.67억",
    date: "2026-11-01",
    dateLabel: "2026. 11. 1",
    url: "posts/gwacheon-detre-prestige.html", thumb: "posts/images/gwacheon-detre-prestige/thumb.jpg",
    preview: `
      <p>과천지식정보타운 S2BL 과천 디에트르 퍼스티지의 불법행위재공급 2세대. 전용 59㎡ 공고문상 총 공급비용 평균 8.9132억원을 기준으로, 브동산 적정가 18.58억원과의 평균 예상 프리미엄은 +9.67억원이다.</p><p>과천시 거주 무주택세대주가 청약통장 없이 추첨으로 신청할 수 있으며, 11월 2일 접수·11월 5일 당첨자 발표·11월 12일 계약 일정이다.</p>
    `
  },
  {
    id: "gwanggyo-jayeon-centreville",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.073",
    title: "경기 - 광교 자연앤 센트레빌 | 84㎡ 공공분양, 예상 프리미엄 +5.52억",
    date: "2026-11-01",
    dateLabel: "2026. 11. 1",
    url: "posts/gwanggyo-jayeon-centreville.html", thumb: "posts/images/gwanggyo-jayeon-centreville/thumb.jpg",
    preview: `
      <p>광교 A17BL에 공급되는 600세대 국민주택이다. 84㎡ 공공분양 360세대의 공고문 분양가를 층별 세대수로 가중평균했다.</p><p>광교호반베르디움·광교더샵 84㎡ 실거래를 평점·연령 보정한 적정가와 59㎡ 지분적립형의 구조·리스크를 함께 정리했다.</p>
    `
  },
  {
    id: "geomdan-centreville-grandforet",
    category: "realestate",
    region: "인천",
    tag: "청약 언박싱 No.072",
    title: "인천 - 검단 센트레빌 그랑포레 | 검단 첫 민간공원 특례사업 843세대, 브동산 적정가는 6.2억 (분양가는 공고 후 업데이트)",
    date: "2026-10-31",
    dateLabel: "2026. 10. 31",
    url: "posts/geomdan-centreville-grandforet.html", thumb: "posts/images/geomdan-centreville-grandforet/thumb.jpg",
    preview: `
      <p>인천 검단구 오류동 검단 센트레빌 그랑포레, 동부건설이 짓는 843세대로 검단 최초 민간공원 특례사업이다. 입주자모집공고 전 브동산 84㎡ 적정가는 6.2억원이다.</p><p>분양가와 청약 일정이 공개되면 업데이트하며 예상 프리미엄을 추가할 예정이다.</p>
    `
  },
  {
    id: "sejong-smartcity-el-sujain",
    category: "realestate",
    region: "세종",
    tag: "청약 언박싱 No.071",
    title: "세종 - 세종스마트시티 엘 수자인 | 5-1생활권 국가시범도시 2,191세대, 84㎡ 평균 분양가 6.54억, 예상 프리미엄 +820만",
    date: "2026-11-28",
    dateLabel: "2026. 11. 28",
    url: "posts/sejong-smartcity-el-sujain.html", thumb: "posts/images/sejong-smartcity-el-sujain/thumb.jpg",
    preview: `
      <p>세종 합강동 5-1생활권 스마트시티 선도지구 4개 블록(L6·L7·L8·L11), BS한양 세종스마트시티 엘 수자인은 아파트 2,191세대 전 세대가 전용 84㎡다. 84㎡ 분양가 가중평균 6.54억원 대비 브동산 적정가는 6.62억원으로 예상 프리미엄은 +820만이다. 브동산 판정은 적정이다.</p><p>2026년 11월 27일 입주자모집공고, 특별공급 12월 7일·1순위 12월 8일, 입주는 블록별 2029년 5월~2030년 1월 예정이며 분양가상한제·전매제한 1년·재당첨제한 10년이다.</p>
    `
  },
  {
    id: "siheung-elif-theprime",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.070",
    title: "경기 - 엘리프 시흥 더프라임 | 시흥거모지구 B-5블록 338세대, 84㎡ 평균 분양가 5.95억(상한제), 예상 프리미엄 -1,190만",
    date: "2026-10-31",
    dateLabel: "2026. 10. 31",
    url: "posts/siheung-elif-theprime.html", thumb: "posts/images/siheung-elif-theprime/thumb.jpg",
    preview: `
      <p>경기 시흥시 거모동 시흥거모 공공주택지구 B-5블록 '엘리프 시흥 더프라임'은 총 338세대 중 일반분양 304세대가 모두 전용 84㎡이며, 84㎡ 평균 분양가는 약 5.95억원(분양가상한제 적용)이다. 브동산 적정가는 5.83억원으로 예상 프리미엄은 -1,190만이다. 브동산 판정은 적정이다.</p><p>청약은 2026년 11월 9~11일이며 당첨자는 11월 17일 발표되고, 결과(경쟁률)는 아직 나오지 않았다.</p>
    `
  },
  {
    id: "mullae-harrington-place",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.069",
    title: "서울 - 해링턴 플레이스 문래 | 문래동 218세대 전 가구 84㎡, 평균 분양가 17.92억, 예상 프리미엄 +9,060만",
    date: "2026-11-16",
    dateLabel: "2026. 11. 16",
    url: "posts/mullae-harrington-place.html", thumb: "posts/images/mullae-harrington-place/thumb.jpg",
    preview: `
      <p>서울 영등포구 문래동3가 해링턴 플레이스 문래, 효성중공업 시공 218세대 전 가구 전용 84㎡. 84㎡ 평균 분양가는 약 17.92억원이며 브동산 적정가는 18.83억원으로 예상 프리미엄은 +9,060만이다. 브동산 판정은 저평가다.</p><p>청약은 2026년 11월 23일 특별공급, 11월 24~25일 1순위로 진행되고 당첨자는 12월 2일 발표된다. 투기과열지구로 전매제한 3년이 적용되며 경쟁률은 접수 전이다.</p>
    `
  },
  {
    id: "gyeyang-kive-yubora-ac34",
    category: "realestate",
    region: "인천",
    tag: "청약 언박싱 No.068",
    title: "인천 - 계양신도시 카이브 유보라 | 3기 신도시 첫 민간분양 1,110세대, 84㎡ 평균 분양가 7.77억(상한제), 예상 프리미엄 -1.1억",
    date: "2026-10-31",
    dateLabel: "2026. 10. 31",
    url: "posts/gyeyang-kive-yubora-ac34.html", thumb: "posts/images/gyeyang-kive-yubora-ac34/thumb.jpg",
    preview: `
      <p>인천 계양구 동양동 계양테크노밸리 AC3·AC4블록에 반도건설이 짓는 3기 신도시 첫 민간분양 1,110세대로 분양가상한제가 적용된다. 84㎡ 평균 분양가는 약 7.77억원이고 브동산 적정가는 6.70억원으로 예상 프리미엄은 -1.07억이다. 브동산 판정은 고평가다.</p><p>청약은 11월 2일 특별공급, 3일 1순위, 4일 2순위이며 결과는 아직 나오지 않았다.</p>
    `
  },
  {
    id: "hyangnam-lottecastle-signature",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.067",
    title: "경기 - 화성 향남 롯데캐슬 시그니처 | 향남 첫 메이저 브랜드 1,542세대, 84㎡ 5.3억 분양가, 예상 프리미엄 +5,570만",
    date: "2026-10-31",
    dateLabel: "2026. 10. 31",
    url: "posts/hyangnam-lottecastle-signature.html", thumb: "posts/images/hyangnam-lottecastle-signature/thumb.jpg",
    preview: `
      <p>경기 화성시 향남읍 상신리 롯데건설 '향남 롯데캐슬 시그니처', 향남 첫 롯데캐슬 1,542세대 대단지다. 84㎡ 분양가는 층별 가중평균 5.28억원이고 브동산 적정가는 5.84억원으로 예상 프리미엄은 +5,570만이다. 브동산 판정은 저평가다.</p><p>청약은 11월 2일 특별공급, 3일 1순위, 4일 2순위이며 계약은 11월 23~25일, 입주는 2029년 12월 예정이다. 청약 결과는 미정이다.</p>
    `
  },
  {
    id: "cheongna-arcone-prugio",
    category: "realestate",
    region: "인천",
    tag: "청약 언박싱 No.066",
    title: "인천 - 청라 아크원 푸르지오 | 청라국제업무단지 868세대 분양가상한제, 84㎡ 평균 분양가 8.75억, 예상 프리미엄 +7,780만",
    date: "2026-10-31",
    dateLabel: "2026. 10. 31",
    url: "posts/cheongna-arcone-prugio.html", thumb: "posts/images/cheongna-arcone-prugio/thumb.jpg",
    preview: `
      <p>인천 서해구(옛 서구) 청라동 청라국제업무단지 M5블록에 대우건설이 공급하는 분양가상한제 푸르지오 아파트 868세대로, 84㎡ 평균 분양가는 8.75억원이고 브동산 적정가는 9.53억원으로 예상 프리미엄은 +7,780만이다. 브동산 판정은 저평가다.</p><p>청약은 11월 2일 특별공급, 3일 1순위, 4일 2순위 접수이며 입주는 2031년 8월 예정이다.</p>
    `
  },
  {
    id: "sangdaewon2-redevelopment",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.065",
    title: "경기 - 상대원2구역 재개발 | 성남 중원구 4,885세대 대단지, 브동산 적정가는 15.2억 (분양 시기 미정)",
    date: "2026-10-05",
    dateLabel: "2026. 10. 5",
    url: "posts/sangdaewon2-redevelopment.html", thumb: "posts/images/sangdaewon2-redevelopment/thumb.jpg",
    preview: `
      <p>경기 성남 중원구 상대원2구역 재개발, 4,885가구 초대형 단지. 시공사 갈등으로 분양 시기는 미정이며 브동산 84㎡ 적정가는 15.2억원이다.</p><p>분양 시기와 분양가가 정해지면 업데이트하며 예상 프리미엄을 추가할 예정이다.</p>
    `
  },
  {
    id: "godeokgangil3-land-lease",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.064",
    title: "서울 - 고덕강일3단지 토지임대부 | SH 공공분양 1,305세대, 59㎡ 건물분양가 3.7억에 월 임대료 51만원, 예상 프리미엄 +6.4억(토지 미소유·전매 10년 반영 전 이론치)",
    date: "2026-10-05",
    dateLabel: "2026. 10. 5",
    url: "posts/godeokgangil3-land-lease.html", thumb: "posts/images/godeokgangil3-land-lease/thumb.jpg",
    preview: `
      <p>서울 강동구 강일동 고덕강일3단지 토지임대부 분양주택, SH 공급 1,305세대(전용 49㎡ 590·59㎡ 715)로 59㎡ 건물분양가는 평균 3.75억원에 월 토지임대료 51만 1,500원이다. 브동산 적정가는 12.63억원으로 토지임대부 환산 예상 프리미엄은 +6.4억이나, 토지 소유권이 없고 전매제한 10년이 걸린 구조라 시세차익으로 읽을 수 없는 이론치다. 브동산 판정은 저평가다.</p><p>청약은 특별공급 11월 2~3일, 일반공급 11월 4~6일이며 결과는 미정이다.</p>
    `
  },
  {
    id: "bangbae-forest-xi",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.063",
    title: "서울 - 방배 포레스트자이 | 방배13구역 GS건설 2,228세대, 브동산 적정가는 36.3억 (분양가는 공고 후 업데이트)",
    date: "2026-10-05",
    dateLabel: "2026. 10. 5",
    url: "posts/bangbae-forest-xi.html", thumb: "posts/images/bangbae-forest-xi/thumb.jpg",
    preview: `
      <p>서울 서초구 방배13구역 방배 포레스트자이, GS건설 2,228세대 대단지. 입주자모집공고 전 브동산 84㎡ 적정가는 36.3억원이다.</p><p>분양가는 공고 후 업데이트하며 예상 프리미엄을 추가할 예정이다.</p>
    `
  },
  {
    id: "bangbae-leel",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.062",
    title: "서울 - 방배 르엘 | 방배14구역 롯데건설 492세대, 브동산 적정가는 34.1억 (분양가는 공고 후 업데이트)",
    date: "2026-10-05",
    dateLabel: "2026. 10. 5",
    url: "posts/bangbae-leel.html", thumb: "posts/images/bangbae-leel/thumb.jpg",
    preview: `
      <p>서울 서초구 방배14구역 방배 르엘, 롯데건설 492세대 소단지. 입주자모집공고 전 브동산 84㎡ 적정가는 34.1억원이다.</p><p>분양가는 공고 후 업데이트하며 예상 프리미엄을 추가할 예정이다.</p>
    `
  },
  {
    id: "heukseok-dh-kentronine",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.061",
    title: "서울 - 디에이치 켄트로나인 | 흑석뉴타운 1,500세대 대단지, 브동산 적정가는 33.4억 (분양가는 공고 후 업데이트)",
    date: "2026-10-05",
    dateLabel: "2026. 10. 5",
    url: "posts/heukseok-dh-kentronine.html", thumb: "posts/images/heukseok-dh-kentronine/thumb.jpg",
    preview: `
      <p>서울 동작구 흑석9구역 디에이치 켄트로나인, 현대건설 흑석뉴타운 1,500세대대 단지. 입주자모집공고 전 브동산 84㎡ 적정가는 33.4억원이다.</p><p>분양가는 공고 후 업데이트하며 예상 프리미엄을 추가할 예정이다.</p>
    `
  },
  {
    id: "paju-unjeong-jungang-city-pradium",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.060",
    title: "경기 - GTX 운정중앙역 시티프라디움 | 파주 운정3지구 GTX 역세권 944세대, 84㎡ 평균 분양가 7.52억(상한제), 예상 프리미엄 -1,160만",
    date: "2026-10-02",
    dateLabel: "2026. 10. 2",
    url: "posts/paju-unjeong-jungang-city-pradium.html", thumb: "posts/images/paju-unjeong-jungang-city-pradium/thumb.jpg",
    preview: `
      <p>GTX 운정중앙역 시티프라디움은 파주 운정3지구 주상복합 3·4블록 944세대 단지이며 84㎡ 가중평균 분양가는 7.52억원, 브동산 적정가는 7.4억원으로 예상 프리미엄은 -1,160만이다. 브동산 판정은 적정이다.</p><p>청약은 11월 2~4일 접수, 당첨자는 3블록 11월 10일·4블록 11월 11일 발표, 입주는 2030년 7월 예정이다.</p>
    `
  },
  {
    id: "daegu-thesharp-dongin-centriche",
    category: "realestate",
    region: "대구",
    tag: "청약 언박싱 No.057",
    title: "대구 - 더샵 동인센트리체 | 대구시청 옆 49층 314세대, 84㎡ 8억대 분양가, 예상 프리미엄 -2.4억",
    date: "2026-10-02",
    dateLabel: "2026. 10. 2",
    url: "posts/daegu-thesharp-dongin-centriche.html", thumb: "posts/images/daegu-thesharp-dongin-centriche/thumb.jpg",
    preview: `
      <p>대구 중구 동인동1가 더샵 동인센트리체, 포스코이앤씨 지하 4층~지상 49층 2개 동 314세대. 84㎡ 분양가 평균 약 8.36억원 기준 브동산 적정가는 5.93억원으로 예상 프리미엄은 -2.4억이다. 브동산 판정은 고평가다.</p><p>청약은 10월 12일 특별공급, 13일 1순위이며 전매제한 6개월·거주의무 없음이다.</p>
    `
  },
  {
    id: "gyeonghuigung-efit",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.056",
    title: "서울 - 경희궁 에피트 | 종로 교남동 사대문 안 일반분양 134세대, 84㎡ 평균 분양가 24.78억, 예상 프리미엄 -3.06억",
    date: "2026-11-16",
    dateLabel: "2026. 11. 16",
    url: "posts/gyeonghuigung-efit.html", thumb: "posts/images/gyeonghuigung-efit/thumb.jpg",
    preview: `
      <p>서울 종로구 교남동 경희궁 에피트, 도시정비형 재개발 228세대 중 일반분양 134세대. 84㎡ 분양가 가중평균 24.78억원 대비 브동산 적정가는 21.71억원으로 예상 프리미엄은 -3.06억이다. 브동산 판정은 고평가다.</p><p>2026년 11월 13일 입주자모집공고, 특별공급 11월 25일·1순위 11월 26일, 입주는 2030년 8월 예정이며 투기과열지구·재당첨제한 10년·전매제한 최대 3년이다.</p>
    `
  },
  { id: "banpo-dh-classtre", category: "realestate", region: "서울", tag: "청약 언박싱 No.055", title: "서울 - 디에이치 반포124 | 분양가 3.3㎡당 9,768만원 확정, 84㎡ 약 33.2억, 예상 프리미엄 +24.07억", date: "2026-12-05", dateLabel: "2026. 12. 5", url: "posts/banpo-dh-classtre.html", thumb: "posts/images/banpo-dh-classtre/thumb.jpg", preview: `<p>서초구 분양가심사위원회가 12월 4일 디에이치 반포124(5,007세대, 일반분양 1,801세대)의 분양가를 3.3㎡당 9,768만원으로 확정했다. 분상제 역대 최고가이며 전용 84㎡는 약 33.2억원이다.</p><p>브동산 적정가는 57.28억원, 예상 프리미엄은 +24.07억이다. 브동산 판정은 저평가다.</p>` },
  {
    id: "acmer-dongtan",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.054",
    title: "경기 - 아크메르 동탄 | 동탄1신도시 49층 1,808세대, 84㎡ 17억대 분양가, 예상 프리미엄 +2.9억",
    date: "2026-10-02",
    dateLabel: "2026. 10. 2",
    url: "posts/acmer-dongtan.html", thumb: "posts/images/acmer-dongtan/thumb.jpg",
    preview: `
      <p>경기 화성 동탄1신도시 아크메르 동탄, 포스코이앤씨 시공 최고 49층 1,808세대. 전용 84㎡ 분양가는 층별 16.51억~17.17억원, 세대수 가중평균 약 16.85억원이고 입주는 2032년 1월 예정이다. 브동산 적정가는 19.7억원으로 예상 프리미엄은 +2.9억이다. 브동산 판정은 저평가다.</p><p>청약은 특별공급 0.37대 1, 1순위 두 블록 합산 1.02대 1에 그쳤고 95블록 84㎡C만 1순위에서 마감됐다.</p>
    `
  },
  {
    id: "ulsan-jungsan-diachae",
    category: "realestate",
    region: "울산",
    tag: "청약 언박싱 No.053",
    title: "울산 - 중산디아채 | LH 분양전환 잔여세대 선착순 8호, 2억원대 국평 예상 프리미엄 +8,160만",
    date: "2026-10-02",
    dateLabel: "2026. 10. 2",
    url: "posts/ulsan-jungsan-diachae.html", thumb: "posts/images/ulsan-jungsan-diachae/thumb.jpg",
    preview: `
      <p>울산 북구 중산동 중산디아채, LH 분양전환 잔여세대 선착순 8호(전용 84㎡ 2억 100만~2억 2,450만원, 12월 23일까지). 브동산 적정가는 2.95억원으로 예상 프리미엄은 +8,160만이다.</p><p>다만 같은 단지 시세(2.06~2.26억원)와 분양가가 비슷해 모형 결과는 구축 감가 미반영분을 감안해 해석해야 한다.</p>
    `
  },
  {
    id: "incheon-gajeong2-b2-lh",
    category: "realestate",
    region: "인천",
    tag: "청약 언박싱 No.052",
    title: "인천 - 인천가정2 B2블록 공공분양 | 마지막 공공분양 잔여세대 252세대, 예상 프리미엄 -2,730만",
    date: "2026-10-02",
    dateLabel: "2026. 10. 2",
    url: "posts/incheon-gajeong2-b2-lh.html", thumb: "posts/images/incheon-gajeong2-b2-lh/thumb.jpg",
    preview: `
      <p>인천 서구 인천가정2지구 마지막 공공분양, B2블록 잔여세대 252세대. 84㎡ 분양가 중앙값 6.05억원 기준 브동산 적정가는 5.78억원으로 예상 프리미엄은 -2,730만이다.</p><p>접수는 10월 6~7일이며 전매제한 3년·거주의무 3년이 붙는다.</p>
    `
  },
  {
    id: "thesharp-bundang-centro",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.051",
    title: "경기 - 더샵 분당센트로 | 오리역 리모델링 647세대, 임의공급 5차까지 이어진 20억 국평, 예상 프리미엄 +6.3억",
    date: "2026-10-01",
    dateLabel: "2026. 10. 1",
    url: "posts/thesharp-bundang-centro.html", thumb: "posts/images/thesharp-bundang-centro/thumb.jpg",
    preview: `
      <p>경기 성남 구미동 더샵 분당센트로, 무지개마을4단지 리모델링 647세대(일반분양 84세대). 1차 1순위 평균 51.3대 1이었으나 고분양가 탓에 계약 포기가 이어져 임의공급이 5차까지 진행됐다.</p><p>5차 공급가 84N 20.72억원 기준 브동산 적정가는 27.05억원, 예상 프리미엄은 +6.3억이다. 브동산 판정은 저평가다. 다만 비교단지 연식 보정 상한의 영향이 커 해석에 유의가 필요하다.</p>
    `
  },
  {
    id: "incheon-gyeyang-a17-lh",
    category: "realestate",
    region: "인천",
    tag: "청약 언박싱 No.050",
    title: "인천 - 인천계양 A17블록 신혼희망타운 | 3기 신도시 전용 55㎡ 단일면적 309세대, 예상 프리미엄 -520만",
    date: "2026-10-01",
    dateLabel: "2026. 10. 1",
    url: "posts/incheon-gyeyang-a17-lh.html", thumb: "posts/images/incheon-gyeyang-a17-lh/thumb.jpg",
    preview: `
      <p>인천 계양구 3기 신도시 인천계양 A17블록, LH 신혼희망타운(공공분양) 309세대. 전용 55㎡ 평균 분양가 5.04억원 기준 브동산 적정가는 4.99억원으로 예상 프리미엄은 -520만이다. 브동산 판정은 적정이다.</p><p>본청약 신규 신청자 물량은 176세대이며 접수는 10월 26~27일이다. 수익공유형 모기지 의무가입과 전매제한 3년 조건을 함께 봐야 한다.</p>
    `
  },
  {
    id: "drefine-artia-noryangjin2",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.046",
    title: "서울 - 드파인 아르티아 | 노량진뉴타운2구역 초고층 404세대, 예상 프리미엄 -1.59억",
    date: "2026-09-30",
    dateLabel: "2026. 9. 30",
    url: "posts/drefine-artia-noryangjin2.html", thumb: "posts/images/drefine-artia-noryangjin2/thumb.jpg",
    preview: `
      <p>서울 동작구 노량진2구역, SK에코플랜트의 한강 이남 첫 단독 시공 단지 드파인 아르티아 404세대. 7호선 장승배기역 바로 앞 초역세권이다. 84㎡ 분양가 26.24억원(무순위 공고 범위 중간값) 기준 브동산 적정가는 24.65억원으로 예상 프리미엄은 -1.59억이다. 브동산 판정은 고평가다.</p><p>1순위 평균 16.5대 1로 마감됐으나 8월 무순위 청약으로 15가구가 다시 나왔다.</p>
    `
  },
  {
    id: "jangwi-prugio-markone",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.047",
    title: "서울 - 장위 푸르지오 마크원 | 6호선 돌곶이역 초품아 1,931세대, 예상 프리미엄 -1,960만",
    date: "2026-09-30",
    dateLabel: "2026. 9. 30",
    url: "posts/jangwi-prugio-markone.html", thumb: "posts/images/jangwi-prugio-markone/thumb.jpg",
    preview: `
      <p>서울 성북구 장위뉴타운10구역, 6호선 돌곶이역 도보 5분권의 장위 푸르지오 마크원 1,931세대(일반분양 1,032세대). 84㎡ 평균 분양가 17.11억원 기준 브동산 적정가는 16.92억원으로 예상 프리미엄은 -1,960만이다. 브동산 판정은 적정이다.</p><p>1순위 평균 9.55대 1로 마감됐으나 강화된 대출 규제로 미계약 39가구가 무순위로 나왔다. 단기 차익보다 실거주 관점에서 접근할 단지다.</p>
    `
  },
  {
    id: "guri-lottecastle-signature",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.048",
    title: "경기 - 구리역 롯데캐슬 시그니처 | 인창C구역 1,180세대 불법행위 재공급 1가구, 예상 프리미엄 +4.85억",
    date: "2026-09-30",
    dateLabel: "2026. 9. 30",
    url: "posts/guri-lottecastle-signature.html", thumb: "posts/images/guri-lottecastle-signature/thumb.jpg",
    preview: `
      <p>경기 구리시 인창C구역, 1,180세대 대단지 구리역 롯데캐슬 시그니처에서 나온 전용 82㎡B 1가구 불법행위 재공급. 공급가 8.77억원 기준 브동산 적정가는 13.62억원으로 예상 프리미엄은 +4.85억이다. 브동산 판정은 저평가다.</p><p>구리시 거주 무주택 세대주만 신청할 수 있고 추첨 1가구라는 특수성이 있어, 참고 사례로 봐야 한다.</p>
    `
  },
  {
    id: "incheon-gyeyang-a6-lh",
    category: "realestate",
    region: "인천",
    tag: "청약 언박싱 No.049",
    title: "인천 - 인천계양 A6블록 | 3기 신도시 LH 공공분양 663세대, 예상 프리미엄 -4,210만",
    date: "2026-09-30",
    dateLabel: "2026. 9. 30",
    url: "posts/incheon-gyeyang-a6-lh.html", thumb: "posts/images/incheon-gyeyang-a6-lh/thumb.jpg",
    preview: `
      <p>인천 계양구 박촌동 3기 신도시 인천계양 A6블록, LH 공공분양 663세대. 84㎡ 평균 분양가 7.10억원 기준 브동산 적정가는 6.68억원으로 예상 프리미엄은 -4,210만이다. 브동산 판정은 고평가다.</p><p>공급의 약 80%가 59㎡(529세대)이고 84㎡는 42세대뿐이다. 이번 본청약 일반공급은 38세대이며 접수는 9월 30일~10월 2일이다.</p>
    `
  },
  {
    id: "chungjeongno-station-xi-rene",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.045",
    title: "서울 - 충정로역자이르네 | 2·5호선 충정로역 직통연결 299세대, 예상 프리미엄 +5,880만",
    date: "2026-09-29",
    dateLabel: "2026. 9. 29",
    url: "posts/chungjeongno-station-xi-rene.html", thumb: "posts/images/chungjeongno-station-xi-rene/thumb.jpg",
    preview: `
      <p>서울 중구 중림동, 2·5호선 충정로역과 직통 연결되는 자이S&D의 충정로역자이르네 299세대. 84㎡ 가중평균 분양가(23.47억원) 기준 브동산 적정가는 24.06억원으로, 예상 프리미엄은 +5,880만이다. 브동산 판정은 적정이다. 일반공급 1순위 평균 44.5대 1로 흥행했다.</p>
    `
  },
  {
    id: "gangbyeon-station-central-ipark",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.044",
    title: "서울 - 강변역 센트럴 아이파크 | 한양연립 모아타운 재건축 68세대, 예상 프리미엄 +5.76억",
    date: "2026-09-29",
    dateLabel: "2026. 9. 29",
    url: "posts/gangbyeon-station-central-ipark.html", thumb: "posts/images/gangbyeon-station-central-ipark/thumb.jpg",
    preview: `
      <p>서울 광진구 구의동, 한양연립 등을 모아타운 방식으로 재건축하는 HDC현대산업개발의 강변역 센트럴 아이파크 68세대. 84㎡ 기준 브동산 적정가는 18.46억원, 실제 분양가(12.70억원) 대비 예상 프리미엄은 +5.76억이다. 브동산 판정은 저평가다. 특별공급 263대 1, 일반공급 1순위 평균 494대 1로 100% 완판됐다.</p>
    `
  },
  {
    id: "gwacheon-prugio-labienoo",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.043",
    title: "경기 - 과천 푸르지오 라비엔오 | 과천지식정보타운 지하2~35층 679세대, 예상 프리미엄 +15.71억",
    date: "2026-09-29",
    dateLabel: "2026. 9. 29",
    url: "posts/gwacheon-prugio-labienoo.html", thumb: "posts/images/gwacheon-prugio-labienoo/thumb.jpg",
    preview: `
      <p>과천지식정보타운 S4블록, 2021년 12월 입주를 마친 대우건설의 과천 푸르지오 라비엔오. 2020년 원분양가(84D 7.45억원) 기준 브동산 적정가는 23.16억원으로 예상 프리미엄은 +15.71억이다. 브동산 판정은 저평가다. 최근에도 신혼부부·노부모부양 특별공급 2세대가 2020년 분양가 그대로 재공급되고 있다.</p>
    `
  },
  {
    id: "gwacheon-prugio-bellarte",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.042",
    title: "경기 - 과천 푸르지오 벨라르테 | 과천지식정보타운 초품아 504세대, 예상 프리미엄 +16.95억",
    date: "2026-09-29",
    dateLabel: "2026. 9. 29",
    url: "posts/gwacheon-prugio-bellarte.html", thumb: "posts/images/gwacheon-prugio-bellarte/thumb.jpg",
    preview: `
      <p>과천지식정보타운 S6블록, 2022년 10월 입주를 마친 대우건설 컨소시엄의 과천 푸르지오 벨라르테. 2020년 원분양가(84㎡ 약 6.09억원) 기준 브동산 적정가는 23.04억원으로 예상 프리미엄은 +16.95억이다. 브동산 판정은 저평가다. 최근 99㎡ B형 1세대가 2020년 분양가 그대로 "반값 로또" 무순위로 재공급됐다.</p>
    `
  },
  {
    id: "acro-riversky",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.041",
    title: "서울 - 아크로 리버스카이 | 노량진뉴타운8구역 하이엔드 987세대, 예상 프리미엄 -1.94억",
    date: "2026-09-29",
    dateLabel: "2026. 9. 29",
    url: "posts/acro-riversky.html", thumb: "posts/images/acro-riversky/thumb.jpg",
    preview: `
      <p>서울 동작구 노량진동, 노량진뉴타운8구역을 재개발하는 DL이앤씨의 아크로 리버스카이 987세대. 84㎡ 최고 분양가(27.96억원) 기준 브동산 적정가는 26.02억원으로 예상 프리미엄은 -1.94억이다. 브동산 판정은 고평가다. 다만 1순위 평균 19.8대 1로 전 주택형이 마감돼 모형과 시장 반응이 엇갈리는 사례다.</p>
    `
  },
  {
    id: "thesharp-cheongju-greenity",
    category: "realestate",
    region: "충북",
    tag: "청약 언박싱 No.040",
    title: "충북 - 더샵 청주그리니티 | 개신동 구룡공원 앞 1,191세대, 예상 프리미엄 +3.0억",
    date: "2026-09-29",
    dateLabel: "2026. 9. 29",
    url: "posts/thesharp-cheongju-greenity.html", thumb: "posts/images/thesharp-cheongju-greenity/thumb.jpg",
    preview: `
      <p>충북 청주시 서원구 개신동, 구룡공원을 앞마당처럼 누리는 포스코건설의 더샵 청주그리니티 1,191세대. 84㎡ 기준 브동산 적정가는 6.64억원, 실제 분양가(3.65억원) 대비 예상 프리미엄은 +2.99억이다. 브동산 판정은 저평가다. 1순위 평균 15.0대 1로 전 타입이 마감됐다.</p>
    `
  },
  {
    id: "hoecheon-central-paragon",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.039",
    title: "경기 - 회천중앙역 파라곤 | 양주 회천지구 비규제지역 845세대, 예상 프리미엄 +5,060만",
    date: "2026-09-29",
    dateLabel: "2026. 9. 29",
    url: "posts/hoecheon-central-paragon.html", thumb: "posts/images/hoecheon-central-paragon/thumb.jpg",
    preview: `
      <p>경기 양주시 회정동, 회천지구 A10-1블록에 공급된 이지건설의 회천중앙역 파라곤 845세대. 84㎡ 기준 브동산 적정가는 5.65억원으로 실제 분양가(5.14억원) 대비 예상 프리미엄은 +5,060만이다. 브동산 판정은 저평가다. 비규제지역이지만 일부 매체는 "역대 최고가 분양"이라며 우려를 제기했다.</p>
    `
  },
  {
    id: "hillstate-songpa-thegrid",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.038",
    title: "서울 - 힐스테이트 송파더그리드 | 복정역 더블역세권 주거형 오피스텔 1,393실, 예상 프리미엄 +4.2억",
    date: "2026-09-28",
    dateLabel: "2026. 9. 28",
    url: "posts/hillstate-songpa-thegrid.html", thumb: "posts/images/hillstate-songpa-thegrid/thumb.jpg",
    preview: `
      <p>서울 송파구 장지동 909번지, 8호선·수인분당선 복정역 더블역세권의 주거형 오피스텔 힐스테이트 송파더그리드. 전용 84㎡ 타입(55실)을 인근 아파트(송파파인타운8·9단지)의 84㎡와 같은 크기로 놓고 비교한 브동산 적정가는 18.41억원, 실제 분양가(14.18억원)보다 높아 예상 프리미엄은 +4.2억으로 나타났다. 브동산 판정은 저평가다. 다만 오피스텔은 아파트와 취득세·대출 규제 체계가 달라 이 신호를 단순하게 해석하기는 어렵다.</p>
    `
  },
  {
    id: "samcheon-hanulche-ravielle",
    category: "realestate",
    region: "전북",
    tag: "청약 언박싱 No.037",
    title: "전북 - 삼천 하늘채 라비엘 | 삼천주공3단지 재건축 602세대, 예상 프리미엄 +7,172만",
    date: "2026-09-28",
    dateLabel: "2026. 9. 28",
    url: "posts/samcheon-hanulche-ravielle.html", thumb: "posts/images/samcheon-hanulche-ravielle/thumb.jpg",
    preview: `
      <p>전북 전주시 완산구 삼천동1가, 삼천주공3단지를 재건축하는 코오롱글로벌 '하늘채' 602세대. 84㎡ 타입이 없어 59㎡ 기준으로 인근 전주태평아이파크·힐스테이트어울림효자와 비교한 브동산 적정가는 4.40억원, 실제 분양가(3.69억원)보다 높아 예상 프리미엄은 +7,172만으로 나타났다. 브동산 판정은 저평가다. 이번 조사 대상 중 드물게 뚜렷한 저평가 신호가 나온 단지다.</p>
    `
  },
  {
    id: "sungui-station-norway-forest-the-sky",
    category: "realestate",
    region: "인천",
    tag: "청약 언박싱 No.036",
    title: "인천 - 숭의역 노르웨이숲 더 스카이 | 숭의역 도보 1분 지역주택조합 아파트 324세대, 예상 프리미엄 -1.1억",
    date: "2026-09-28",
    dateLabel: "2026. 9. 28",
    url: "posts/sungui-station-norway-forest-the-sky.html", thumb: "posts/images/sungui-station-norway-forest-the-sky/thumb.jpg",
    preview: `
      <p>인천 미추홀구 숭의동, 수인분당선 숭의역 도보 1분을 내세우는 지역주택조합 아파트+오피스텔 복합단지. 84㎡ 기준 브동산 적정가는 5.74억원, 실제 분양가(6.84억원)보다 낮아 예상 프리미엄은 -1.1억으로 나타났다. 브동산 판정은 고평가다. 무엇보다 이 단지는 지역주택조합 사업이라 사업 지연·분담금 변동 리스크를 별도로 감안해야 한다.</p>
    `
  },
  {
    id: "hcmc-meat-and-meet-buffet",
    category: "vietnam",
    hidden: true,
    tag: "베트남 호치민 이야기 No.3",
    title: "호치민 고기부페 미트앤미트 — 두 아들과 다녀온 가성비 숯불 부페",
    date: "2026-09-30",
    dateLabel: "2026. 9. 30",
    url: "posts/hcmc-meat-and-meet-buffet.html", thumb: "posts/images/hcmc-meat-and-meet-buffet/thumb.jpg",
    preview: `
      <p>1인 249,000동에 숯불 고기와 부페를 마음껏 즐길 수 있는 투티엠 티소몰 안 한국식 고기부페 미트앤미트. 깔끔한 매장에 치킨·라면·아이스크림까지 아이들이 좋아할 메뉴가 많고, 아이 요금도 키에 따라 무료·50%라 2살·6살 두 아들과 가기 좋은 가성비 외식 장소로 정리했다.</p>
    `
  },
  {
    id: "hcmc-lime-photodermatitis",
    category: "vietnam",
    hidden: true,
    tag: "베트남 호치민 이야기 No.2",
    title: "쌀국수 먹을 때 라임 짜고 손 안 씻으면 생기는 일 — 베트남 여행객이 꼭 기억해야 할 라임 색소침착",
    date: "2026-09-29",
    dateLabel: "2026. 9. 29",
    url: "posts/hcmc-lime-photodermatitis.html", thumb: "posts/images/hcmc-lime-photodermatitis/thumb.jpg",
    preview: `
      <p>쌀국수에 라임을 짜 넣고 손을 안 씻은 채 햇빛을 쐬었더니 손등에 갈색 얼룩이 생겼다. 라임즙과 햇빛이 만나 생기는 식물광선피부염("라임 색소침착")으로, 베트남 어디서나 여행객이 기억해둘 원인과 예방법을 정리했다.</p>
    `
  },
  {
    id: "hcmc-taodien-thuthiem-commute",
    category: "vietnam",
    hidden: true,
    tag: "베트남 호치민 이야기 No.1",
    title: "타오디엔에서 투티엠까지 — 메트로로 가본 주재원 출근길",
    date: "2026-09-28",
    dateLabel: "2026. 9. 28",
    url: "posts/hcmc-taodien-thuthiem-commute.html", thumb: "posts/images/hcmc-taodien-thuthiem-commute/thumb.jpg",
    preview: `
      <p>브동산에 카테고리를 하나 새로 만들었어요. "베트남 호치민 이야기". 부동산이랑 브랜드 얘기만 하던 곳에, 저희 가족이 호치민에서 지내며 겪는 소소한 이야기들도 이제 하나씩 풀어보려고 해요. 첫 편은 신랑의 타오디엔 집에서 투티엠 사무실까지, 메트로 출근길 사진 따라가기예요.</p>
    `
  },
  {
    id: "hoban-summit-cheomdan3",
    category: "realestate",
    region: "광주",
    tag: "청약 언박싱 No.034",
    title: "광주 - 호반써밋 첨단3지구 A7BL | 광주·전남 두 지자체에 걸친 마지막 공공택지 805가구, 예상 프리미엄 -2,541만",
    date: "2026-09-28",
    dateLabel: "2026. 9. 28",
    url: "posts/hoban-summit-cheomdan3.html", thumb: "posts/images/hoban-summit-cheomdan3/thumb.jpg",
    preview: `
      <p>호반건설이 광주연구개발특구 첨단3지구에 공급하는 호반써밋 첨단3지구는 A7블록(전용 84㎡, 356세대)과 A8블록(전용 117~135㎡, 449세대)을 합쳐 총 805세대 규모다. 같은 사업이면서도 A7블록은 광주광역시 북구, A8블록은 전남 장성군에 걸쳐 있다는 점이 특징이다. 브동산이 세대수가 많은 84㎡ 타입을 기준으로 인근 첨단2지구 중흥S클래스·첨단자이2차 두 단지의 가격을 보정해 산출한 적정가는 5.12억원으로, 실제 분양가(5.37억원)보다 약 5% 낮았다.</p>
    `
  },
  {
    id: "gimhae-sinmun-central-ipark",
    category: "realestate",
    region: "경남",
    tag: "청약 언박싱 No.033",
    title: "경남 - 김해 신문 센트럴 아이파크 | 장유신문지구 마침표 찍는 1,379세대 리버뷰 대단지, 예상 프리미엄 +3,100만",
    date: "2026-09-28",
    dateLabel: "2026. 9. 28",
    url: "posts/gimhae-sinmun-central-ipark.html", thumb: "posts/images/gimhae-sinmun-central-ipark/thumb.jpg",
    preview: `
      <p>경상남도 김해시 신문동, 장유신문지구 A34-1블록에 HDC현대산업개발이 짓는 김해 신문 센트럴 아이파크는 지하 2층~지상 최고 25층, 13개 동, 전용 84~128㎡ 총 1,379세대 규모의 대단지다. 2026년 7월 정당계약 이후에도 865세대가 남아 8월 무순위 청약을 추가 진행했고 현재도 선착순 계약이 이어지고 있다. 브동산이 같은 신문동 생활권의 더샵신문그리니티·장유자이더파크 두 단지의 84㎡ 가격을 보정해 산출한 적정가는 5.21억원으로, 실제 분양가(4.90억원)보다 약 6% 낮았다.</p>
    `
  },
  {
    id: "eopseong-prugio-lakecity-2danji",
    category: "realestate",
    region: "충남",
    tag: "청약 언박싱 No.032",
    title: "충남 - 업성 푸르지오 레이크시티 2단지 | 성성호수 곁 대우건설 랜드마크 448세대, 예상 프리미엄 +500만",
    date: "2026-09-28",
    dateLabel: "2026. 9. 28",
    url: "posts/eopseong-prugio-lakecity-2danji.html", thumb: "posts/images/eopseong-prugio-lakecity-2danji/thumb.jpg",
    preview: `
      <p>충남 천안시 서북구 업성동, 성성호수공원을 남향으로 두른 업성 푸르지오 레이크시티 2단지(대우건설·448세대)를 브동산 모형으로 분석했다. 같은 성성동 생활권의 '푸르지오' 완공 단지 두 곳(천안푸르지오레이크사이드·천안레이크타운3차푸르지오)과 비교한 결과 적정가는 5.63억, 실제 분양가는 5.58억으로 거의 일치하는 수준(브동산 판정 적정, 차이 약 1%)이 나왔지만, 실제 청약은 특별공급 0.03대 1·1·2순위 평균 0.17대 1로 전 타입이 대거 미달돼 모형 신호와 정반대의 냉정한 결과를 보였다.</p>
    `
  },
  {
    id: "pentahills-w-1danji",
    category: "realestate",
    region: "경북",
    tag: "청약 언박싱 No.031",
    title: "경북 - 펜타힐즈 더블유 1단지 | 경산 중산지구 첫 초고층 랜드마크 1,712세대, 예상 프리미엄 -1.5억",
    date: "2026-09-27",
    dateLabel: "2026. 9. 27",
    url: "posts/pentahills-w-1danji.html", thumb: "posts/images/pentahills-w-1danji/thumb.jpg",
    preview: `
      <p>경북 경산시 중산동, 아이에스동서 하이엔드 브랜드 'W'가 처음 적용된 최고 59층 랜드마크 펜타힐즈 더블유 1단지(1,712세대)를 브동산 모형으로 분석했다. 같은 펜타힐즈 지구의 브랜드 만점 기존 단지 두 곳(펜타힐즈 푸르지오·힐스테이트 펜타힐즈)과 비교한 결과 적정가는 5.22억, 실제 분양가는 6.75억으로 약 23% 고평가 신호가 나왔지만, 실제 청약에서는 전용 84㎡B 타입이 18배 넘는 경쟁률로 마감되는 등 모형 신호와 반대되는 흥행을 기록했다.</p>
    `
  },
  {
    id: "hoban-summit-pungmu-3",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.030",
    title: "경기 - 호반써밋 풍무Ⅲ | 풍무역 도보 5분 '호반써밋' 브랜드타운 완성 660세대, 예상 프리미엄 +1,100만",
    date: "2026-09-27",
    dateLabel: "2026. 9. 27",
    url: "posts/hoban-summit-pungmu-3.html", thumb: "posts/images/hoban-summit-pungmu-3/thumb.jpg",
    preview: `
      <p>경기도 김포시 사우동 458번지 일원, 김포풍무역세권 도시개발사업 B4블록에 호반건설이 짓는 호반써밋 풍무Ⅲ는 지하 2층~지상 29층, 8개동, 전용 59㎡·84㎡로만 구성된 총 660세대 규모의 단지다. 김포골드라인 풍무역을 도보 5분 거리에 둔 초역세권 입지로, 앞서 공급된 B5블록 호반써밋 풍무(1차)·C5블록 호반써밋 풍무Ⅱ(2차)에 이어 이 지구에 총 2,577세대 규모의 '호반써밋' 브랜드타운을 완성하는 마지막 단지다. 브동산 모형상 적정가는 7.47억원으로 실제 분양가(7.36억원)와 거의 같아, 약 1.5% 수준의 근소한 저평가 신호로 나타났다.</p>
    `
  },
  {
    id: "chuncheon-riverview-ipark",
    category: "realestate",
    region: "강원",
    tag: "청약 언박싱 No.029",
    title: "강원 - 춘천 리버뷰 아이파크 | 동면권역 15년 만의 아이파크 브랜드타운 262세대, 예상 프리미엄 -2,445만",
    date: "2026-09-27",
    dateLabel: "2026. 9. 27",
    url: "posts/chuncheon-riverview-ipark.html", thumb: "posts/images/chuncheon-riverview-ipark/thumb.jpg",
    preview: `
      <p>강원특별자치도 춘천시 동면 장학리 883번지 일원에 HDC현대산업개발이 짓는 춘천 리버뷰 아이파크는 지하 2층~지상 최고 27층, 2개 동, 전용 59㎡·84㎡ 총 262세대 규모의 단지다. 동면권역에 아이파크 브랜드가 공급되는 것은 2012년 춘천장학아이파크 이후 약 15년 만이다. 브동산이 인접한 춘천장학아이파크·삼천동 춘천파크자이 두 단지의 84㎡ 가격을 보정해 산출한 적정가는 5.37억원으로, 실제 분양가(5.61억원)보다 약 5% 낮았다.</p>
    `
  },
  {
    id: "thesharp-tricente",
    category: "realestate",
    region: "부산",
    tag: "청약 언박싱 No.027",
    title: "부산 - 더샵 트리센트 | 지게골역 곁 대연·문현 더블생활권 803세대, 예상 프리미엄 +9천만",
    date: "2026-09-27",
    dateLabel: "2026. 9. 27",
    url: "posts/thesharp-tricente.html", thumb: "posts/images/thesharp-tricente/thumb.jpg",
    preview: `
      <p>부산광역시 남구 문현동 334번지 일원, 문현동 재개발정비사업으로 조성되는 더샵 트리센트는 포스코이앤씨가 짓는 지하 4층~지상 35층, 6개동, 전용 59~84㎡ 총 803세대 규모의 단지다. 2026년 8월 1순위 청약에서 평균 18.29대 1의 경쟁률로 전 타입이 마감됐다. 브동산이 같은 남구 대연동의 대연롯데캐슬레전드·대연자이 두 단지의 84㎡ 가격을 보정해 산출한 적정가는 9.21억원으로, 실제 분양가(8.32억원)보다 약 11% 낮았다.</p>
    `
  },
  {
    id: "hangang-prugio-riverfront",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.026",
    title: "경기 - 한강 푸르지오 리버프론트 | 김포 고촌 한강변 최고 38층 2,432세대, 예상 프리미엄 +5천만",
    date: "2026-09-27",
    dateLabel: "2026. 9. 27",
    url: "posts/hangang-prugio-riverfront.html", thumb: "posts/images/hangang-prugio-riverfront/thumb.jpg",
    preview: `
      <p>경기 김포시 고촌읍 향산리에 대우건설이 짓는 한강 푸르지오 리버프론트는 지하 4층~지상 최고 38층, 12개 동, 전용 84~180㎡ 아파트 2,432세대에 주거형 오피스텔 250실을 더해 총 2,682세대 규모로 조성된다. 대부분 세대가 한강을 향한 영구 조망을 확보한다는 점이 최대 강점으로 꼽힌다. 브동산이 같은 고촌읍의 힐스테이트리버시티1단지·고촌센트럴자이 두 단지의 84㎡ 가격을 보정해 산출한 적정가는 7.61억원으로, 실제 분양가(7.09억원)보다 약 7% 낮았다.</p>
    `
  },
  {
    id: "yongin-dongil-hivill-parkvalley",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.023",
    title: "경기 - 용인반도체클러스터 동일하이빌 파크밸리 | SK하이닉스 곁 산단 첫 아파트 589세대, 예상 프리미엄 +6천만",
    date: "2026-09-25",
    dateLabel: "2026. 9. 25",
    url: "posts/yongin-dongil-hivill-parkvalley.html", thumb: "posts/images/yongin-dongil-hivill-parkvalley/thumb.jpg",
    preview: `
      <p>경기 용인시 처인구 원삼면, 용인반도체클러스터 일반산업단지(D1-1블록)에 동일토건이 짓는 동일하이빌 파크밸리는 이 산업단지 안에 공급되는 첫 공동주택입니다. 전체 1,250세대 중 1단지 589세대가 먼저 분양됐고, SK하이닉스 600조원 투자·2027년 1기 팹 가동이 핵심 호재입니다.</p>
      <p>브동산이 같은 처인구의 힐스테이트용인둔전역·용인드마크데시앙 두 단지의 84㎡ 가격을 보정해 산출한 적정가는 5.72억원으로, 실제 분양가(5.13억원)보다 약 11% 높았습니다(저평가 신호). 다만 SITE와 비교단지의 입지 점수 격차가 극심해 평점보정을 최대치로 제한해 계산했다는 한계가 있습니다.</p>
    `
  },
  {
    id: "doosan-weve-the-zenith-bucheon",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.022",
    title: "경기 - 두산위브더제니스 부천 | 소사역 더블역세권 최고 49층 2,008가구, 예상 프리미엄 +4.6억",
    date: "2026-09-25",
    dateLabel: "2026. 9. 25",
    url: "posts/doosan-weve-the-zenith-bucheon.html", thumb: "posts/images/doosan-weve-the-zenith-bucheon/thumb.jpg",
    preview: `
      <p>경기 부천시 소사구 소사본동, 소사본1-1구역 재개발로 짓는 두산위브더제니스 부천은 두산건설과 쌍용건설이 함께 시공하는 최고 49층, 총 2,008세대 규모의 랜드마크 주상복합입니다. 1호선과 서해선이 만나는 소사역 더블역세권이 강점입니다.</p>
      <p>브동산이 같은 소사본동의 힐스테이트소사역·부천소사역푸르지오 두 단지의 84㎡ 가격을 입지·브랜드·연식 차이만큼 보정해 산출한 적정가는 10.10억원으로, 실제 분양가(84A/B 최저가 기준 5.50억원)보다 매우 크게 낮았습니다. 다만 정당계약 후 229세대가 무순위로 다시 나왔다는 점은 함께 봐야 할 리스크입니다.</p>
    `
  },
  {
    id: "jeil-punggyeongchae-cheomdan3-a6bl",
    category: "realestate",
    region: "광주",
    tag: "청약 언박싱 No.021",
    title: "광주 - 제일풍경채 첨단3지구 A6BL | 반도체·AI산업단지 곁 638세대, 예상 프리미엄 -8,200만",
    date: "2026-09-25",
    dateLabel: "2026. 9. 25",
    url: "posts/jeil-punggyeongchae-cheomdan3-a6bl.html", thumb: "posts/images/jeil-punggyeongchae-cheomdan3-a6bl/thumb.jpg",
    preview: `
      <p>광주 북구 월출동, 광주연구개발특구 첨단3지구의 사실상 마지막 민간분양인 제일풍경채 첨단3지구 A6블록은 제일건설이 시공하는 638세대 규모의 단지입니다. 반도체·AI 국가산업단지가 인근에 조성되고 있어 견본주택에 사흘간 1만 8,000명이 몰렸습니다.</p>
      <p>브동산이 같은 북구 첨단2지구의 중흥S클래스·첨단자이2차 두 단지의 84㎡ 가격을 입지·브랜드·연식 차이만큼 보정해 산출한 적정가는 4.07억원으로, 실제 분양가(4.89억원)보다 약 20% 높았습니다(고평가 신호). 정당계약 후 638세대 중 187세대가 무순위로 다시 공급됐다는 점도 함께 봐야 합니다.</p>
    `
  },
  {
    id: "forena-hillstate-jinju",
    category: "realestate",
    region: "경남",
    tag: "청약 언박싱 No.020",
    title: "경남 - 포레나힐스테이트 진주 | 이현동 21년 만의 재건축 1,032세대, 예상 프리미엄 +3천만",
    date: "2026-09-25",
    dateLabel: "2026. 9. 25",
    url: "posts/forena-hillstate-jinju.html", thumb: "posts/images/forena-hillstate-jinju/thumb.jpg",
    preview: `
      <p>경남 진주시 이현동, 이현1-5구역을 재건축하는 포레나힐스테이트 진주는 한화 건설부문과 현대건설이 함께 짓는 1,032세대 규모의 단지입니다. 진주 첫 대형 건설사 컨소시엄이자, 이현동에는 21년 만에 공급되는 신규 분양입니다.</p>
      <p>브동산이 같은 남강 이북 생활권인 초전동의 더샵 진주피에르테·힐스테이트 초전 두 단지의 84㎡ 가격을 입지·브랜드·연식 차이만큼 보정해 산출한 적정가는 6.03억원으로, 실제 분양가(84A 최고가 5.77억원)보다 약 5% 낮았습니다. 실제 1순위 청약은 평균 21.2대 1을 기록했지만, 모형상 가격 메리트는 크지 않아 흥행은 희소성·브랜드 영향이 큰 것으로 풀이됩니다.</p>
    `
  },
  {
    id: "brownstone-wolgok-central",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.019",
    title: "서울 - 브라운스톤 월곡 센트럴 | 트리플역세권 품은 소규모재건축 145세대, 예상 프리미엄 +4.7억",
    date: "2026-09-25",
    dateLabel: "2026. 9. 25",
    url: "posts/brownstone-wolgok-central.html", thumb: "posts/images/brownstone-wolgok-central/thumb.jpg",
    preview: `
      <p>서울 성북구 하월곡동, 동신아파트를 소규모재건축한 브라운스톤 월곡 센트럴은 이수건설이 시공하는 145세대 규모의 단지입니다. 6호선 월곡역이 단지 바로 앞, 4호선 미아사거리역도 도보권인 트리플역세권이 강점입니다.</p>
      <p>브동산이 같은 성북구 장위동의 꿈의숲 아이파크·래미안 장위 포레카운티 두 브랜드 단지의 59㎡ 가격을 입지·브랜드·연식 차이만큼 보정해 산출한 적정가는 13.60억원으로, 실제 분양가(8.91억원)보다 약 53% 낮았습니다. 실제 1순위 청약도 62대 1의 높은 경쟁률을 기록해, 모형과 시장 반응이 같은 방향을 가리켰습니다.</p>
    `
  },
  {
    id: "changwon-hanshin-thehue",
    category: "realestate",
    region: "경남",
    tag: "청약 언박싱 No.017",
    title: "경남 - 창원 한신더휴 메가센텀 | 마산 20년 만의 2,016세대 재개발 랜드마크, 예상 프리미엄 +7천만",
    date: "2026-09-25",
    dateLabel: "2026. 9. 25",
    url: "posts/changwon-hanshin-thehue.html", thumb: "posts/images/changwon-hanshin-thehue/thumb.jpg",
    preview: `
      <p>경남 창원시 마산회원구 회원동, 회원2구역 주택재개발정비사업으로 공급되는 '창원 한신더휴 메가센텀'은 지하 3층~지상 최고 27층, 21개 동, 총 2,016세대(일반분양 1,139세대) 규모다. 한신공영의 '한신더휴' 브랜드가 적용됐으며, 마산회원구에 20년 만에 들어서는 2,000세대급 대단지라는 점이 가장 큰 특징이다.</p>
      <p>같은 마산회원구에서 이미 입주를 마친 창원롯데캐슬센텀골드·창원메트로시티석전 두 단지의 전용 84㎡ 가격을 입지·브랜드·연식 차이만큼 보정해 브동산 모형으로 산출한 적정가는 6.59억원, 실제 분양가(84㎡ 가중평균) 5.93억원 대비 약 11%(+7천만원) 저평가 신호다. 다만 정당계약 이후 일반분양의 약 38%(430세대)가 무순위로 남아 다시 공급됐다는 점은 함께 봐야 한다.</p>
    `
  },
  {
    id: "cityociel-9danji",
    category: "realestate",
    region: "인천",
    tag: "청약 언박싱 No.016",
    title: "인천 - 시티오씨엘 9단지 오션파크뷰 | 용현학익 미니신도시 마지막 퍼즐 1,949세대, 예상 프리미엄 +2천만",
    date: "2026-09-25",
    dateLabel: "2026. 9. 25",
    url: "posts/cityociel-9danji.html", thumb: "posts/images/cityociel-9danji/thumb.jpg",
    preview: `
      <p>인천 미추홀구 학익동, DCRE가 폐석회 공장 부지를 개발해 온 '용현·학익 1블록' 도시개발사업(시티오씨엘)의 사실상 마지막 분양 단지다. 1단지부터 8단지까지 이어진 1군 컨소시엄(HDC현대산업개발·현대건설·포스코이앤씨) 미니신도시의 마지막 퍼즐답게 총 1,949세대 규모로 지어진다.</p>
      <p>브동산은 같은 개발지구 안에서 이미 입주를 마친 두 개의 자매 단지 — 1단지와 3단지 — 의 전용 84㎡ 가격을 입지·연식 차이만큼 보정해 적정가를 산출했다. 결과는 약 3% 저평가(+2천만원) 신호지만, 2026년 9월 1순위 청약이 대규모 미달로 마감된 만큼 가격 수용성 리스크도 함께 봐야 한다.</p>
    `
  },
  {
    id: "grandlac-eileen-ddeul",
    category: "realestate",
    region: "울산",
    tag: "청약 언박싱 No.015",
    title: "울산 - 그랑라크 에일린의 뜰 | 선암호수공원 품은 남구 최대 재개발 1,521세대, 예상 프리미엄 +9천만",
    date: "2026-09-24",
    dateLabel: "2026. 9. 24",
    url: "posts/grandlac-eileen-ddeul.html", thumb: "posts/images/grandlac-eileen-ddeul/thumb.jpg",
    preview: `
      <p>울산 남구 야음1동 일대, 남구비14구역 주택재개발정비사업으로 조성되는 1,521세대 대단지다. 전용 39~102㎡ 8개 타입 중 가장 물량이 많은 전용 84㎡(709세대)를 기준으로 브동산이 적정가를 산출했다.</p>
      <p>브동산 모형상 적정가는 8.14억원으로, 실제 분양가 평균(7.26억원) 대비 예상 프리미엄은 +9천만원이다. 브동산 판정은 저평가다. 다만 울산에 지하철이 없어 교통 입지가 제한적이고, 인접 B-04구역에 래미안 브랜드의 1,441세대 대단지가 뒤이어 예정돼 있다는 점은 유의할 변수다.</p>
    `
  },
  {
    id: "yeoju-station-thesharp-thefirst",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.014",
    title: "경기 - 더샵 여주역더퍼스트 | 여주 첫 더샵, 84㎡ 단일평형 696세대, 예상 프리미엄 -1,373만",
    date: "2026-09-24",
    dateLabel: "2026. 9. 24",
    url: "posts/yeoju-station-thesharp-thefirst.html", thumb: "posts/images/yeoju-station-thesharp-thefirst/thumb.jpg",
    preview: `
      <p>경기도 여주시 홍문동 홍문2지구에 들어서는 696세대 규모의 단지로, 포스코이앤씨의 '더샵' 브랜드가 여주·이천 권역에 처음 공급된다. 전 세대가 전용 84㎡ 단일면적(84A·84B·84C)으로만 구성되며, 이름과 달리 경강선 여주역과는 직선거리 약 1㎞ 떨어져 있다는 점이 눈여겨볼 지점이다.</p>
      <p>브동산은 같은 여주시의 완공 단지(여주아이파크)와 인근 준공예정 단지(여주역자이헤리티지)의 84㎡ 가격을 입지·브랜드·연식 차이만큼 보정해 적정가 약 4.90억원을 산출했다. 실제 분양가 평균(약 5.04억원) 대비 약 3% 고평가 신호로, 사실상 오차범위 안쪽이다.</p>
    `
  },
  {
    id: "cheonan-ipark-city-4danji",
    category: "realestate",
    region: "충남",
    tag: "청약 언박싱 No.013",
    title: "충남 - 천안 아이파크시티 4단지 | 성성호수공원 곁 부성역(예정) 250m 818세대, 예상 프리미엄 -734만",
    date: "2026-09-24",
    dateLabel: "2026. 9. 24",
    url: "posts/cheonan-ipark-city-4danji.html", thumb: "posts/images/cheonan-ipark-city-4danji/thumb.jpg",
    preview: `
      <p>충남 천안시 서북구 부대동, 성성호수공원을 곁에 둔 '천안 아이파크시티' 브랜드타운의 마지막 퍼즐인 3·4단지 중 4단지다. 818세대(일반분양 777세대) 규모로 HDC현대산업개발의 '아이파크'가 시공을 맡았고, 부성역(수도권전철 1호선 연장, 예정)에서 약 250m 거리라는 입지가 강점이다.</p>
      <p>브동산이 같은 서북구 성성동의 완공된 두 단지(천안푸르지오레이크사이드·천안레이크타운3차푸르지오)의 84㎡ 가격을 보정해 산출한 적정가는 5.69억원, 실제 분양가 평균은 5.76억원으로 예상 프리미엄은 -734만에 그친다. 브동산 판정은 적정이다. 다만 실제 1순위 청약은 평균 경쟁률 0.17:1로 전 타입이 미달됐다.</p>
    `
  },
  {
    id: "godeok-hillstate-elist-a65bl",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.012",
    title: "경기 - 힐스테이트 고덕엘리스트 A65BL | 평택 고덕국제신도시 분상제 84㎡ 단일평형 837세대, 예상 프리미엄 +1.7억",
    date: "2026-09-24",
    dateLabel: "2026. 9. 24",
    url: "posts/godeok-hillstate-elist-a65bl.html", thumb: "posts/images/godeok-hillstate-elist-a65bl/thumb.jpg",
    preview: `
      <p>평택 고덕국제신도시 A65블록에 들어서는 837세대 규모의 공공분양 단지다. 분양가상한제가 적용되고 전 세대가 전용 84㎡ 단일평형으로만 구성된 것이 특징이며, 브동산은 같은 고덕동 안에서 이미 준공된 두 단지의 가격을 보정해 적정가를 직접 산출해봤다.</p>
      <p>브동산 모형상 적정가는 약 7.16억원으로, 실제 분양가 평균(5.50억원)보다 약 1.7억원, 30% 가량 저평가된 것으로 나타났다. 다만 두 비교단지(2019년 준공 포레스트자이·2024년 준공 힐스테이트 고덕센트럴)의 가격 격차가 이례적으로 커 이 저평가 신호는 참고용으로 보는 게 안전하다.</p>
    `
  },
  {
    id: "munsuro-vista-the-park",
    category: "realestate",
    region: "울산",
    tag: "청약 언박싱 No.010",
    title: "울산 - 문수로 비스타 더파크 | 삼호산 조망 숲세권 신축 700세대, 예상 프리미엄 -1,909만",
    date: "2026-09-24",
    dateLabel: "2026. 9. 24",
    url: "posts/munsuro-vista-the-park.html", thumb: "posts/images/munsuro-vista-the-park/thumb.jpg",
    preview: `
      <p>문수로 비스타 더파크는 울산 남구 무거삼호지구 11블록에 동원개발이 짓는 700세대 신축 아파트다. 9월 22~23일 청약을 마치고 당첨자 발표를 기다리는 이 단지의 전용 84㎡ 분양가(평균 8.07억)를, 같은 남구 안 비교단지 2곳의 시세와 견줘 보면 브동산 적정가는 7.88억 — 예상 프리미엄은 -1,909만으로, 고평가도 저평가도 아닌 오차범위 안쪽이다.</p>
      <p>삼호산 조망을 살린 전 세대 유리난간과 삼성물산 에버스케이프 조경이 강점이지만, 시공사는 중견 등급(동원개발)이고 같은 무거동 생활권에 비슷한 시기 입주하는 경쟁 단지가 약 2,096세대나 몰려 있다는 점은 실거주 목적이 아니라면 감안해야 할 리스크다.</p>
    `
  },
  {
    id: "jinju-panmun-lakesummit-wellga",
    category: "realestate",
    region: "경남",
    tag: "청약 언박싱 No.009",
    title: "경남 - 진주 판문지구 레이크써밋 웰가 | 진양호를 품은 690세대, 예상 프리미엄 +1.1억",
    date: "2026-09-24",
    dateLabel: "2026. 9. 24",
    url: "posts/jinju-panmun-lakesummit-wellga.html", thumb: "posts/images/jinju-panmun-lakesummit-wellga/thumb.jpg",
    preview: `
      <p>진양호를 남쪽으로 낀 진주 판문지구, 흥한주택종합건설의 690세대 '레이크써밋 웰가'. 브동산 적정가(84㎡) 6.4억원 · 실제 분양가 평균 5.3억원 — 예상 프리미엄 +1.1억 신호가 나왔지만, 비교단지 간 편차가 커 해석에는 유의가 필요합니다. 브동산 판정은 저평가입니다.</p>
      <p>특별공급은 9월 28일부터 시작되며, 세대당 1.88대의 넉넉한 주차와 27층 스카이라운지의 진양호 조망이 특징입니다. 다만 진주 전역이 공통으로 안고 있는 철도·지하철 접근성의 한계도 함께 짚어봤습니다.</p>
    `
  },
  {
    id: "ssangyong-the-platinum-centum",
    category: "realestate",
    region: "부산",
    tag: "청약 언박싱 No.008",
    title: "부산 - 쌍용 더 플래티넘 센텀 | 지역주택조합 490세대, 예상 프리미엄 -4.1억",
    date: "2026-09-23",
    dateLabel: "2026. 9. 23",
    url: "posts/ssangyong-the-platinum-centum.html", thumb: "posts/images/ssangyong-the-platinum-centum/thumb.jpg",
    preview: `
      <p>부산 수영구 망미동, 지역주택조합 방식으로 짓는 490세대 쌍용건설 '더 플래티넘' 브랜드. 브동산 적정가(84㎡) 8.46억원 · 실제 분양가 평균 12.6억원 — 예상 프리미엄 -4.1억(약 49%)이라는 이례적으로 큰 폭의 고평가 신호가 나왔습니다.</p>
      <p>망미초등학교 바로 앞 초품아 입지와 센텀 생활권 인프라는 강점이지만, 공식 홍보와 달리 망미역까지 약 790m로 역세권이라 보기엔 애매하고 배산역은 도보권 밖입니다. 특별공급은 9월 28일부터 시작됩니다.</p>
    `
  },
  {
    id: "marketing-is-brand-management",
    category: "brand",
    tag: "브랜드 언박싱 No.002",
    title: "마케팅은 브랜드 관리다 — 세스 고딘의 40년 마케팅론을 관통하는 결론 하나",
    date: "2026-09-23",
    dateLabel: "2026. 9. 23",
    url: "posts/marketing-is-brand-management.html", thumb: "posts/images/marketing-is-brand-management/thumb.jpg",
    preview: `
      <p>마케팅과 브랜딩은 정말 다른 일일까. 세스 고딘의 책 네 권을 20년 순서대로 읽으며 확인해 봤다. 단어는 책마다 달랐는데, 결과는 의외로 단순했다.</p>
    `
  },
  {
    id: "gwangmyeong-city-pradium-eduheim",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.007",
    title: "경기 - 광명 시티프라디움 에듀하임 | 구름산지구 A6블록, 예상 프리미엄 -930만",
    date: "2026-09-23",
    dateLabel: "2026. 9. 23",
    url: "posts/gwangmyeong-city-pradium-eduheim.html", thumb: "posts/images/gwangmyeong-city-pradium-eduheim/thumb.jpg",
    preview: `
      <p>광명 구름산지구 A6블록에 들어서는 시티건설의 426세대, 광명 시티프라디움 에듀하임. 브동산 적정가(84㎡) 11.21억원 · 실제 분양가 평균 11.3억원 — 예상 프리미엄 -930만으로 사실상 무피 수준입니다. 브동산 판정은 적정입니다.</p>
      <p>특별공급은 9월 29일부터 시작되며, "서울 옆세권" 마케팅과 달리 실제로는 도보권 지하철역이 없는 도로교통 중심 입지라는 점이 눈에 띕니다.</p>
    `
  },
  {
    id: "hwaseo-lakepark-honorsville",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.005",
    title: "경기 - 화서역 호수공원 아너스빌 | 수원시 유일 비규제지역, 예상 프리미엄 +1200만",
    date: "2026-09-13",
    dateLabel: "2026. 9. 13",
    url: "posts/hwaseo-lakepark-honorsville.html", thumb: "posts/images/hwaseo-lakepark-honorsville/thumb.jpg",
    preview: `
      <p>서호공원·여기산공원을 마주한 수원시 유일 비규제지역 청약, 화서역 호수공원 아너스빌. 브동산 적정가(84㎡) 8.62억원 · 실제 분양가 평균(추정) 8.5억원 — 예상 프리미엄 +0.12억 신호가 나왔지만, 해석에는 유의가 필요합니다. 브동산 판정은 적정입니다.</p>
      <p>9월 22~23일 청약을 앞두고 있으며, 탑동 이노베이션밸리·수원 R&D사이언스파크 등 권선구 개발 호재와 함께 대출·전매 규제에서 자유로운 비규제지역이라는 점이 특징입니다.</p>
    `
  },
  {
    id: "mokdong-yunseulxi",
    category: "realestate",
    region: "서울",
    tag: "청약 언박싱 No.004",
    title: "서울 - 목동 윤슬자이 | 오목교역 초역세권 하이엔드 오피스텔, 예상 프리미엄 +4.8억",
    date: "2026-09-13",
    dateLabel: "2026. 9. 13",
    url: "posts/mokdong-yunseulxi.html", thumb: "posts/images/mokdong-yunseulxi/thumb.jpg",
    preview: `
      <p>오목교역(5호선) 도보권, 등기상 오피스텔이지만 전용 114~203㎡ 중대형 위주라 사실상 아파트에 가까운 목동 윤슬자이. 브동산 적정가(114㎡≈84㎡ 환산) 34.37억원 · 실제 분양가 평균(가중평균) 29.6억원 — 예상 프리미엄 +4.8억 신호가 나왔지만, 해석에는 유의가 필요합니다. 브동산 판정은 저평가입니다.</p>
      <p>9월 3일 모집공고를 시작으로 이미 당첨자 발표까지 끝나 9월 13~14일 정당계약이 진행 중이며, 조선호텔앤리조트가 위탁 운영하는 웰니스 클럽과 47층 스카이 커뮤니티가 특징입니다.</p>
    `
  },
  {
    id: "brand-is-not-the-hero",
    category: "brand",
    tag: "브랜드 언박싱 No.001",
    title: "브랜드가 사라져야 광고가 산다 — 나이키부터 아파트 광고까지, 좋은 광고 12편의 공통점",
    date: "2026-09-13",
    dateLabel: "2026. 9. 13",
    url: "posts/brand-is-not-the-hero.html", thumb: "posts/images/brand-is-not-the-hero/thumb.jpg",
    preview: `
      <p>나이키 광고에서 기억나는 건 신발이 아니라 길을 달리던 소년이다. 오래 남는 광고는 왜 제품 얘기를 안 할까. 유명 광고 5편과 주거 광고 7편을 “이 광고의 주인공은 누구인가”라는 질문 하나로 다시 봤다.</p>
    `
  },
  {
    id: "jeongja-thesharp-bundanghighest",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.003",
    title: "경기 - 더샵 분당하이스트 | 정자역 리모델링 대장주, 예상 프리미엄 +9천만",
    date: "2026-09-12",
    dateLabel: "2026. 9. 12",
    url: "posts/jeongja-thesharp-bundanghighest.html", thumb: "posts/images/jeongja-thesharp-bundanghighest/thumb.jpg",
    preview: `
      <p>정자역(신분당선·수인분당선) 도보 약 500m, 리모델링으로 143세대를 새로 공급하는 더샵 분당하이스트. 브동산 적정가(84㎡) 27.36억원 · 실제 분양가 평균(추정) 26.5억원 — 예상 프리미엄 +9천만으로 격차는 크지 않습니다. 브동산 판정은 저평가입니다.</p>
      <p>9월 22~23일 청약을 앞두고 있으며, 분당·수지권은 향후 3년간 신규 입주물량이 사실상 이 단지와 더샵분당티에르원뿐인 공급 절벽 구간입니다.</p>
    `
  },
  {
    id: "sangdong-lottecastle-signature",
    category: "realestate",
    region: "경기",
    tag: "청약 언박싱 No.002",
    title: "경기 - 상동역 롯데캐슬 시그니처 | 7호선 초역세권 대단지, 예상 프리미엄 -2,976만",
    date: "2026-08-27",
    dateLabel: "2026. 8. 27",
    url: "posts/sangdong-lottecastle-signature.html", thumb: "posts/images/sangdong-lottecastle-signature/thumb.jpg",
    preview: `
      <p>공식 분양 정보만으로는 "비싸다/싸다"를 판단하기 어렵습니다. 브동산은 같은 84㎡ 타입 기준으로 인근 준공 단지의 KB시세를 입지·브랜드·연식 차이만큼 보정해 이 단지의 적정가를 직접 산출합니다.</p>
      <p>브동산 적정가(84㎡) 14.90억원 · 실제 분양가 평균 15.2억원 — 예상 프리미엄 -2,980만으로 나타났습니다. 브동산 판정은 적정입니다.</p>
      <p>청약 성적은 일반공급 평균 1.68대 1. 국민평형(84㎡) 6개 타입 중 일부는 미달권까지 발생했는데, 그 이유는 본문에서 자세히 다룹니다.</p>
    `
  },
  {
    id: "geomam-prugio-pravenue",
    category: "realestate",
    region: "인천",
    tag: "청약 언박싱 No.001",
    title: "인천 - 검암역 푸르지오 프라베뉴 | 더블역세권 공공분양, 예상 프리미엄 -1,554만",
    date: "2026-08-30",
    dateLabel: "2026. 8. 30",
    url: "posts/geomam-prugio-pravenue.html", thumb: "posts/images/geomam-prugio-pravenue/thumb.jpg",
    preview: `
      <p>공식 분양 정보만으로는 "비싸다/싸다"를 판단하기 어렵습니다. 브동산은 같은 84㎡ 타입 기준으로 인근 준공 단지의 시세를 입지·브랜드·연식 차이만큼 보정해 이 단지의 적정가를 직접 산출합니다.</p>
      <p>인천 서구 검암동 공공주택지구, 441세대 규모의 민간참여 공공분양(분양가상한제 적용). 브동산 적정가(84㎡) 5.99억원 · 실제 분양가 평균 6.15억원 — 예상 프리미엄 -1,550만입니다. 브동산 판정은 고평가입니다.</p>
    `
  }
];

/* lockdown-cheongyak-only */
POSTS.splice(0, POSTS.length, ...POSTS.filter(p => /청약 언박싱/.test(p.tag || "")));
/* site-curation */
var SITE_KEEP = ["posts/fair-price-check-2026.html", "posts/goyang-changneung-s2.html", "posts/guri-galmae-woomi-lean.html", "posts/the-h-banpo124.html", "posts/seodaemun-forest-hill.html", "posts/cheonan-parkdream-recent.html", "posts/jinju-elif-jinju.html", "posts/incheon-yeongjong-aether-xirene.html", "posts/pyeongtaek-godeok-hillstate-elist-a31-a34-a35.html", "posts/namhansanseong-hanshin-thehue-arkel.html", "posts/seocho-lottecastle-artpalace.html", "posts/trivn-gaheung.html", "posts/sejong-smartcity-el-sujain.html", "posts/ilgwang-the-s.html", "posts/gyeyang-a2-a3-first-move-in.html", "posts/thesharp-cheonan-lac-one.html", "posts/goyang-hanshin-thehue-firstone.html", "posts/gumi-parkone-desian.html", "posts/mullae-harrington-place.html", "posts/gyeonghuigung-efit.html", "posts/bucheon-daejang-haustory-decent.html", "posts/mullae-lottecastle-newstay.html", "posts/gwanggyo-centreville-general-vs-equity.html", "posts/yongin-jungang-hights-guseong.html", "posts/armusee-xi-ansan.html", "posts/cheongna-arcone-prugio.html", "posts/hyangnam-lottecastle-signature.html", "posts/paju-unjeong-jungang-city-pradium.html"];
POSTS.splice(0, POSTS.length, ...POSTS.filter(p => SITE_KEEP.indexOf(p.url) > -1));
