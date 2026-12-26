# 도시이야기 새 형식 제작 도구 (2026.12.26 저장소로 옮김)
작업 폴더(`/home/claude/work`)에만 있던 스크립트. 경로는 `/home/claude/...` 기준이다.
- 자료: `mb9.py`(Mapbox 위성), `run9.py`+`prep.py`(geo.json), `fit6.py`(사진 여백 채움), `cs7.py`(사진 목록표). 토큰은 파일로 커밋하지 않는다.
- 원고·카드뉴스: `six/<k>.py`(META·BODY·CARD·SCORE·INFO) → `six/run6.py <k>` → `six/card6.py <k>`
- 렌더·전달: `q6.sh <ep> <작업폴더>` → `finish.sh <ep> <wd> <name>`(썸네일·설명란·`package6.py`) → `commit6.py`(드라이브 쓰기 목록)
- jhi PC 셸(device_bash)에서 쓸 때: `/home`에 쓰기 권한이 없어 `bwrap --dev-bind / / --tmpfs /home --bind ~/hc /home/claude sh -c '…'`로 경로를 만들면 된다(2026.12.26 확인). 다만 그날은 드라이브 폴더가 셸에 마운트되지 않아 결과물을 꺼낼 수 없었고, 렌더는 클라우드에서 했다.
