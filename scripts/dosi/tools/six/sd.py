K = 'sd'; EPD = 'ep33b-songdo'; SLUG = 'songdo-city-structure'
WC = ' · Wikimedia Commons'; SELF = '브동산 자체 제작 도식'
META = dict(slug=SLUG, no=33, sid='CITY-033-SONGDO', date='2027. 6. 15',
    title='송도 쓰레기 자동집하시설 | 송도엔 왜 쓰레기차가 안 보일까요? 걸으며 찾은 세 겹의 답',
    tags='송도,인천,송도국제도시,쓰레기차,자동집하시설,크린넷,갯벌매립,세계도시이야기,도시이야기,브동산',
    cover='cover-n.jpg', cover_desc='송도 센트럴파크 사진',
    lead='인천 송도를 걷다 보면 다른 동네에서 흔히 보던 쓰레기차가 잘 안 보여요. 왜 그럴까요? 센트럴파크에서 먼저 지은 아파트 단지, 바다 쪽 마지막 매립지까지 걸으며 답을 세 겹으로 찾아봤어요. 그런데 그 쓰레기차가 돌아올지도 몰라요.',
    video='세 겹의 답을 드론 영상과 사진, 땅속 단면 도식으로 따라가는 약 3분 30초 영상이에요.', yt='갯벌 위 신도시, 송도엔 왜 쓰레기차가 안 보일까',
    src='인천시 굿모닝인천(1994년 9월 10일 매립 기공); 인천경제자유구역청(면적 53.36㎢); 아시아경제(2020.5.22, 관로 53.6km·집하시설 7곳·하루 평균 35톤); 연수구(2022년 6·8공구 12.7km 추가); 경인일보(2003년 첫 경제자유구역); SBS·데일리안(2025.11.27, 부식·고장·운영비·악취); 인천시 공고 2026-3416(2026.11.23)·인천투데이(2026.11.24, 계속 사용 또는 단계적 폐쇄 진단); 헤럴드경제(2026.9.14, 영종 70.4km·1,530억 원·미가동); NPR·루스벨트섬 운영공사(1975년 시설 현재도 운영); 파이낸셜뉴스(2026.7.8, 마지막 매립 2027년 말). 사진은 Wikimedia Commons(사진마다 표기), 영상은 Pexels, 위성은 Mapbox·Maxar예요.')
BODY = [
    ('img', 'cover-n.jpg', '송도 센트럴파크', '송도 센트럴파크 · 사진 Jaehyuk Lee · CC BY-SA 2.0' + WC, ('cm', 'sd3.jpg')),
    ('h2', '오늘의 질문'),
    ('p', '인천 송도는 바다를 메운 땅 위에 세운 신도시예요. 그런데 이 도시를 걷다 보면 다른 동네에서 흔히 보던 게 잘 안 보여요. 쓰레기봉투를 싣고 다니는 차예요.'),
    ('p', '<b>갯벌 위 신도시, 송도엔 왜 쓰레기차가 안 보일까요?</b>'),
    ('table', [('매립을 시작한 날', '1994년 9월 10일'), ('땅속 쓰레기 관(2020년)', '53.6km'), ('먼저 지은 시설', '2005년부터 사용'), ('지금', '일부를 닫을지 진단 중(2026.11)')]),
    ('h2', '첫 번째 답 — 빈 땅이라 땅속을 먼저 그렸다'),
    ('p', '배가 다니는 센트럴파크 물길도, 빌딩도 30여 년 전엔 전부 바다와 갯벌이었어요. <b>1994년 9월</b> 갯벌에 둑을 쌓고 흙을 채우기 시작했죠.'),
    ('img', 'mud-n.jpg', '송도 갯벌', '송도 갯벌 · 사진 밍시기 · CC BY-SA 3.0' + WC, ('cm', 'sd7.jpg')),
    ('img', 'chart-fill-n.jpg', '갯벌을 메운 땅의 단면', SELF, ('dg', 'reclaim', dict(steps=dict(fill=0, pipe=0, city=0)), 5.0)),
    ('p', '아무것도 없는 빈 땅이니 건물보다 땅속을 먼저 그릴 수 있었어요. 오래된 도시엔 없는 기회예요.'),
    ('h2', '두 번째 답 — 쓰레기는 땅속 관으로 간다'),
    ('p', '아파트 단지 안 투입구에 봉투를 넣고 문을 닫으면 끝이에요. 집하장에서 공기를 빨아들이면 봉투가 땅속 관을 타고 날아가요. 송도에 깔린 관은 2020년 기준 <b>53.6km</b>, 2022년엔 6·8공구에 12.7km가 더 생겼어요.'),
    ('img', 'inlet-n.jpg', '같은 방식의 투입구', '같은 방식의 투입구, 스페인 비토리아 · 사진 Basotxerri · CC BY-SA 4.0' + WC, ('cm', 'sd10.jpg')),
    ('img', 'chart-pipe-n.jpg', '땅속 쓰레기 관', SELF, ('dg', 'vacuum', dict(steps=dict(drop=0, suck=0)), 4.0)),
    ('h2', '세 번째 답 — 미래 도시의 얼굴'),
    ('p', "2003년 송도는 우리나라 첫 경제자유구역이 됐어요. 세계의 기업과 사람을 불러오려면 미래 도시를 보여 줘야 했죠. 그래서 내건 말이 <b>'쓰레기차 없는 도시'</b>예요. 매연도, 길가에 쌓인 봉투도 없는 도시요."),
    ('img', 'sea-n.jpg', '바다에서 본 송도', '바다에서 본 송도 · 사진 socialwalker · CC BY 2.0' + WC, ('cm', 'sd17.jpg')),
    ('h2', '반전 — 쓰레기차가 돌아올까'),
    ('p', '2005년부터 쓴 관이 녹슬기 시작했어요. 잦은 고장과 냄새, 많은 운영비가 문제가 됐죠. 2026년 11월 인천경제청은 먼저 지은 2·4공구 시설을 <b>계속 쓸지, 단계적으로 닫을지</b> 따져 보는 용역을 다시 공고했어요. 결정은 아직이에요.'),
    ('img', 'chart-rust-n.jpg', '녹슬고 막힌 관', SELF, ('dg', 'vacuum', dict(steps=dict(drop=0, rust=0)), 4.0)),
    ('p', '옆 섬 영종은 약 1,530억 원을 들여 70km 관을 깔았는데 10년 넘게 제대로 돌려 보지도 못했어요. 게다가 재활용품은 지금도 차가 와서 걷어 가요. 쓰레기차는 사라진 게 아니라 덜 보였던 거예요.'),
    ('img', 'yeongjong-n.jpg', '영종하늘도시', '영종하늘도시 · 위성 © Mapbox © Maxar', ('mb', 'm6_yeongjong.jpg')),
    ('h2', '다시 센트럴파크에서'),
    ('p', '송도에 쓰레기차가 잘 안 보이는 건, 빈 땅에 관을 먼저 묻고 그걸 미래 도시의 얼굴로 삼았기 때문이에요.'),
    ('p', '뉴욕 루스벨트섬은 1975년에 깐 관을 고쳐 가며 지금도 써요. 송도의 바다 쪽 끝에선 마지막 매립이 2027년 말까지 이어져요. <b>저 새 땅 밑엔, 이번엔 무엇을 묻어야 할까요?</b>'),
    ('img', 'end-n.jpg', '뉴욕 루스벨트섬', '뉴욕 루스벨트섬 · 사진 Phillip Capper · CC BY 2.0' + WC, ('cm', 'sd14.jpg')),
]
_C = '/home/claude/media/photos_sd6/cm/'; _P = '/home/claude/brond/posts/images/' + SLUG + '/'; _M = '/home/claude/media/mapbox_sd6/'
CARD = dict(
    label='세계 도시 이야기 No.033 · 송도', px='/home/claude/media/pexels_sd6/', ge=_M, site=_P, skip=['three', 'scenes'],
    cover=dict(photo=('img', _C + 'sd3.jpg'), cx=0.5, kicker='세계 도시 이야기 No.033 · 송도(인천)', title='송도엔 왜\n쓰레기차가 안 보일까', sub='걸으며 찾은 세 겹의 답, 8장으로 봐요', credit='사진: Jaehyuk Lee · CC BY-SA 2.0 · Wikimedia Commons'),
    numbers=dict(title='숫자로 보는 송도의 땅속', photo=('img', _M + 'm1_center.jpg'), rows=[('53.6km', '땅속 쓰레기 관(2020년)', True), ('1994년', '갯벌을 메우기 시작한 해', False), ('20년째', '2005년부터 쓴 시설', False)],
        src='출처: 아시아경제(2020.5) · 인천시 · SBS', credit='위성: © Mapbox © Maxar'),
    reasons=[
        dict(no=1, title='답 1 · 빈 땅이라 땅속부터', hh=330, pair=[(('img', _C + 'sd7.jpg'), '갯벌', '철새가 내려앉던 자리', 0.5), (('img', _P + 'chart-fill-w.jpg'), '1994년', '메운 땅에 관을 먼저', 0.5)],
             body='아무것도 없는 땅이라 건물보다 땅속을 먼저 그릴 수 있었어요.', credit='사진: 밍시기 · CC BY-SA 3.0 · Wikimedia Commons · 도식: 브동산'),
        dict(no=2, title='답 2 · 쓰레기는 땅속 관으로', hh=330, pair=[(('img', _C + 'sd10.jpg'), '투입구', '같은 방식의 스페인 통', 0.4), (('img', _P + 'chart-pipe-w.jpg'), '53.6km', '공기로 빨아들이는 관', 0.5)],
             body='투입구에 봉투를 넣으면 집하장에서 공기로 빨아들여요.', credit='사진: Basotxerri · CC BY-SA 4.0 · Wikimedia Commons · 도식: 브동산'),
        dict(no=3, title='답 3 · 미래 도시의 얼굴', hh=330, pair=[(('img', _C + 'sd17.jpg'), '2003년', '첫 경제자유구역', 0.5), (('img', _C + 'sd2.jpg'), '약속', "'쓰레기차 없는 도시'", 0.5)],
             body='매연도, 길가에 쌓인 봉투도 없는 도시를 보여 주고 싶었어요.', credit='사진: socialwalker · CC BY 2.0 · José Carioca · CC BY-SA 4.0 · Wikimedia Commons')],
    features=[
        dict(kicker='반전', title='쓰레기차가 돌아올까', photo=('img', _M + 'm5_24.jpg'), cy=0.5, h=560, tag='2·4공구 일대', body='관이 녹슬고 고장이 잦아, 2026년 11월 일부 시설을 닫을지 따지는 용역이 다시 공고됐어요. 결정은 아직이에요.', src='출처: 인천시 공고 2026-3416 · 인천투데이', credit='위성: © Mapbox © Maxar'),
        dict(kicker='바다 건너', title='50년 된 관, 루스벨트섬', photo=('img', _C + 'sd14.jpg'), cy=0.5, h=560, tag='미국 뉴욕', body='1975년에 깐 관을 고쳐 가며 지금도 써요.', src='출처: NPR · 루스벨트섬 운영공사(2026)', credit='사진: Phillip Capper · CC BY 2.0 · Wikimedia Commons')],
    end=dict(photo=('img', _C + 'sd21.jpg'), ph=330, head=('사라진 게 아니라,', '덜 보였던 쓰레기차'), q='새로 메우는 땅 밑엔, 이번엔 무엇을 묻어야 할까요?',
             yt='「갯벌 위 신도시, 송도엔 왜 쓰레기차가 안 보일까」', where='유튜브·네이버 클립 브동산 채널, 약 3분 30초 본편', cta='본편 영상으로 보기', src='출처: 인천시 · 인천경제청 · 아시아경제 외 (본편 설명란에 전체 목록)', credit='사진: Ken Eckert · CC BY-SA 4.0 · Wikimedia Commons'),
    caption=['인천 송도를 걷다 보면 쓰레기차가 잘 안 보여요. 왜 그럴까요?', '센트럴파크에서 바다 쪽 마지막 매립지까지 걸으며 찾은 세 겹의 답 — 빈 땅이라 먼저 그린 땅속, 쓰레기를 빨아들이는 관, 그리고 미래 도시의 얼굴. 8장으로 정리했어요.', '그런데 그 쓰레기차가 돌아올지도 모른대요. 자세한 이야기는 본편 영상에서 이어져요.'],
    tags=['송도', '인천', '송도국제도시', '쓰레기차', '자동집하시설', '세계도시이야기', '도시의비밀', '브동산'],
    photo_credits=['01: Jaehyuk Lee, 「Songdo Central Park and Posco Tower Songdo」 · CC BY-SA 2.0 · Wikimedia Commons', '02: 위성 사진 © Mapbox © Maxar', '03: 밍시기, 「송도갯벌」 · CC BY-SA 3.0 · Wikimedia Commons', '04: Basotxerri, 「Recogida basura neumatica Zabalgana」 · CC BY-SA 4.0 · Wikimedia Commons',
        '05: socialwalker · CC BY 2.0 · José Carioca · CC BY-SA 4.0 · Wikimedia Commons', '06: 위성 사진 © Mapbox © Maxar', '07: Phillip Capper · CC BY 2.0 · Wikimedia Commons', '08: Ken Eckert, 「Central Park Lake, Songdo IBD」 · CC BY-SA 4.0 · Wikimedia Commons'])
SCORE = [('호기심(질문의 힘)', 23, 25, '늘 보던 게 안 보이는 도시'), ('세 겹 답의 깊이', 22, 25, '빈 땅 → 땅속 관 → 미래 도시의 얼굴'), ('반전', 15, 15, '2026년 11월 폐쇄 여부 진단'), ('걸을 동네·화면', 12, 15, '투입구는 해외 사진으로 대신'), ('한국 연결', 10, 10, '우리 도시 이야기'), ('자료 확실성', 9, 10, '인천시 공고·최근 보도로 확인')]
INFO = dict(dir='33s', date='6/15(화)', thumbA="센트럴파크 + '송도엔 왜 쓰레기차가 안 보일까'", thumbBC="B안: 투입구 + '쓰레기가 땅속을 난다' / C안: 바다에서 본 송도 + '30년 전엔 바다였다'",
     answers=['답 1 빈 땅이라 땅속부터', '답 2 쓰레기는 땅속 관으로', '답 3 미래 도시의 얼굴'], naver_cover='맨 위 센트럴파크 사진(Jaehyuk Lee · CC BY-SA 2.0)', ai='여성 선희', cardkey='songdo14')
