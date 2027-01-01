# 대장 아파트 변천사 — 구별 영상 제작기
자료: `kb-series-data` 브랜치 `regions/<지역 id>.json` (지역 이름은 `areas.json`)
1. `MAPBOX_TOKEN=… python3 prep.py regions/<id>.json w/<id>` 지도·위성 확대·순위
2. `python3 auto.py regions/<id>.json w/<id> rail-seoul.json` 대본 초안(대장 단지 위치가 미확인이면 멈춤, `--check`는 확인만)
   `python3 hooks.py` 구별 첫 화면 문구·첫 내레이션·업로드 제목 적용(새 지역은 hooks.py에 추가)
3. `python3 render.py w/<id> video` 영상, `python3 thumb.py w/<id> <구 이름>` 썸네일
준비: 나눔고딕 3종을 /tmp/nanum에, edge-tts, playwright(chromium), ffmpeg
위치 규칙: KB 좌표를 오픈스트리트맵 단지 경계와 대조해 확인된 단지만 지도에 표시한다. 경계 안에 있고 이름이 사실상 같은 단지는 prep.py의 ALIAS에 추가한다.
