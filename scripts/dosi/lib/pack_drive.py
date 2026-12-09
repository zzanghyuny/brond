# -*- coding: utf-8 -*-
"""도시이야기 한 편을 드라이브 전달 폴더 구조로 묶는다(00_README·01_Research·07~12).
사용: python3 pack_drive.py ../ep12-barcelona  → /mnt/user-data/outputs/<NN 도시 (CODE)>/
본편 mp4는 25MB를 넘으므로 묶지 않고 경로만 출력한다(SendUserFile → file_uuid로 device_commit_files).
편마다 <ep>/deliver.json: naver_title, naver_cover, cardnews_note, notes[], thumb_desc{A,B,C}, shorts_kind{S1,S2,S3}, made(날짜), publish(사이트 공개일)"""
import os, sys, json, shutil, glob, subprocess, importlib.util
EPD = os.path.abspath(sys.argv[1])
sp = importlib.util.spec_from_file_location('s', os.path.join(EPD, 'script.py')); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
EP = S.EP; D = json.load(open(os.path.join(EPD, 'deliver.json')))
W = EP['work']; N = EP['names']; no = EP['no']; city = EP['city']; nat = EP['country']
folder = f"{no:02d} {city} ({EP['series_id']})"
OUT = '/mnt/user-data/outputs/' + folder + '/'
shutil.rmtree(OUT, ignore_errors=True)
for d in ['01_Research', '07_Full_Video', '08_Shorts', '09_Blog', '10_Thumbnail', '11_Cardnews', '12_Performance']:
    os.makedirs(OUT + d, exist_ok=True)

def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
def mmss(s):
    s = round(s); return f'{s // 60}:{s % 60:02d}'

cp = lambda a, b: shutil.copy(a, OUT + b)
cp(os.path.join(EPD, 'research.md'), '01_Research/research.md')
cp(W + 'deliver/credits_log.csv', '01_Research/credits_log.csv')
cp(W + f"deliver/{N['LONG']}-description.txt", '07_Full_Video/')
slug = EP['site_url'].rsplit('/', 1)[1][:-5]
cp(W + f'naver/{slug}-naver.html', '09_Blog/')
for k in ['', '-B', '-C']:
    cp(W + f"thumb/{N['LONG']}-thumbnail{k}.png", '10_Thumbnail/')
sh = {}
for s in ['S1', 'S2', 'S3']:
    f = W + f"out_{s}/{N[s]}.mp4"; cp(f, '08_Shorts/'); sh[s] = mmss(dur(f))
    cp(W + f"thumb/{N[s]}-thumbnail.png", '08_Shorts/'); cp(W + f"deliver/{N[s]}-description.txt", '08_Shorts/')
CN = f"/home/claude/work/cardnews/{D['cardnews_key']}/"
for i in range(1, 9):
    cp(CN + f'{i:02d}.png', '11_Cardnews/')
cp(CN + '카드뉴스-캡션.txt', '11_Cardnews/')
LONG = W + f"out_LONG/{N['LONG']}.mp4"; L = mmss(dur(LONG))
nxt = D['next']
open(OUT + '12_Performance/업로드주소.txt', 'w').write(f"""[세계 도시 이야기 No.{no:03d} {city} — 업로드 주소]
게시한 뒤 아래 칸에 주소를 적어 주세요. 다음 회차에서 사이트 글에 영상을 넣습니다.

유튜브 본편:
유튜브 쇼츠 A({D['shorts_kind']['S1']}):
유튜브 쇼츠 B({D['shorts_kind']['S2']}):
유튜브 쇼츠 C({D['shorts_kind']['S3']}):
네이버 클립 본편(롱폼):
네이버 클립 쇼츠 A:
네이버 클립 쇼츠 B:
네이버 클립 쇼츠 C:
네이버 블로그 글:
카드뉴스(클립·유튜브 게시물):

[성과 기록] 24시간 · 7일 · 30일
본편 조회수 / 평균 시청 시간 / 클릭률(썸네일):
쇼츠 A·B·C 조회수:
""")
story = '\n'.join(' ' + s for s in EP['story'])
opts = '\n'.join(f'  {i}. {t}' for i, t in enumerate(EP['title_options'], 1))
place = city if city == nat else f"{city}({nat})"
tail = f" | {place} · 세계 도시 이야기"
st = EP['shorts_title']
notes = '\n'.join('- ' + n for n in D['notes'])
readme = f"""브동산 세계 도시 이야기 No.{no:03d} · {place} ({EP['series_id']}) — Aside 배포용
({D['made']} 미리 제작 · 질문 사슬 · 여성 목소리(선희) · 본편 {L} · 쇼츠 3편 · 카드뉴스 8장)
※ 사이트 글은 {D['publish']} 새벽에 공개돼요. 네이버 글·영상은 그날부터 올려 주세요(앞 편을 먼저 올린 뒤 순서대로).

[이야기 흐름 — 질문 사슬]
{story}

[폴더 구성]
 01_Research       research.md(사실마다 출처·기준일 + 100점 채점) · credits_log.csv(화면 출처)
 07_Full_Video     본편 mp4 + 설명 txt(제목·태그·설명·챕터)
 08_Shorts         쇼츠 A·B·C mp4 + 썸네일 + 설명 txt
 09_Blog           네이버 원고 html
 10_Thumbnail      본편 썸네일 3안(A 추천 · B · C)
 11_Cardnews       01~08.png + 카드뉴스-캡션.txt
 12_Performance    업로드주소.txt(올린 뒤 주소·성과 기록)

[본편] 유튜브 가로 영상
 파일: 07_Full_Video/{N['LONG']}.mp4 ({L}, 1080p · 끝에 세계 지도 여정과 다음 편 {nxt} 예고)
 설명: 07_Full_Video/{N['LONG']}-description.txt
 제목(추천): {EP['yt_title']}
 썸네일(추천 A): 10_Thumbnail/{N['LONG']}-thumbnail.png ({D['thumb_desc']['A']})
  - B안: {D['thumb_desc']['B']} / C안: {D['thumb_desc']['C']}
  - A안으로 올리고, 유튜브 '테스트 및 비교'가 되면 B·C를 함께 넣어 주세요.
 제목 다른 안(바꿔 보고 싶을 때, 뒤에 '{tail}'를 붙여요):
{opts}

[쇼츠 A · 충격] {st['S1']}
 파일: 08_Shorts/{N['S1']}.mp4 ({sh['S1'][2:]}초) · 썸네일 ...-thumbnail.png · 설명 ...-description.txt
[쇼츠 B · 숨은 이유] {st['S2']}
 파일: 08_Shorts/{N['S2']}.mp4 ({sh['S2'][2:]}초) · 썸네일 ...-thumbnail.png · 설명 ...-description.txt
[쇼츠 C · 반전·한국 비교] {st['S3']}
 파일: 08_Shorts/{N['S3']}.mp4 ({sh['S3'][2:]}초) · 썸네일 ...-thumbnail.png · 설명 ...-description.txt

[네이버 블로그] 09_Blog/{slug}-naver.html
 제목: {D['naver_title']}
 카테고리: 부동산정보 · 대표사진: {D['naver_cover']}
 태그: 파일 맨 위 주석의 tags 줄
 이미지는 브동산 사이트 주소로 들어가 있어요(붙여넣기 하면 함께 들어옴). 사진 아래 출처 줄(CC 라이선스)은 지우지 말아 주세요.
 ※ 사이트 글·이미지는 {D['publish']} 새벽 공개 뒤 다음 묶음 배포(3시간마다)부터 열려요. 그 전에는 이미지가 안 보여요.

[카드뉴스] 11_Cardnews/01~08.png + 카드뉴스-캡션.txt (네이버 클립 게시물 · 유튜브 이미지 게시물)
 캡션 끝 [사진 출처]를 게시물 본문 끝에 그대로 붙여 주세요(CC 라이선스 표기).

[사이트 글] {EP['site_url']} ({D['publish']} 공개 예정)

올리는 순서 제안: 본편(유튜브 + 네이버 클립 롱폼 같은 날) → 네이버 글(본편 올린 날) → 쇼츠 A(다음 날) → 쇼츠 B → 쇼츠 C → 카드뉴스
출처 기록: 01_Research/credits_log.csv (Pexels 영상 + Mapbox 위성 + Wikimedia Commons 사진, 사진마다 저작자·라이선스)
- 위성 화면은 Mapbox(화면 왼쪽 아래 '© Mapbox © Maxar' 상시 표기)예요. 썸네일·표지·사이트 글에는 위성 화면을 쓰지 않았어요.
{notes}

[교차링크]
1. 네이버 글: '영상으로 보기' 칸의 회색 줄 자리에 유튜브 본편을 '링크' 버튼으로 붙여 주세요(블로그 안에서 재생되게). 영상은 이 하나만 넣어요.
2. 유튜브 쇼츠 A·B·C: 유튜브 스튜디오 → 세부정보 → '관련 동영상'에 이 {city} 본편을 지정해 주세요(쇼츠 설명란 링크는 눌리지 않아요).
3. 유튜브 본편 설명란: 브동산 사이트 글 주소가 들어 있는지 확인(긴 영상은 설명란 링크가 눌려요).
4. 네이버 클립에 올릴 때: '정보 스티커 → 블로그'로 이 {city} 네이버 글을 붙여 주세요.
5. 본편은 네이버 클립에도 롱폼으로 올려 주세요(유튜브와 같은 날). 올릴 때 'AI 활용' 설정을 켜 주세요(나레이션이 AI 음성 — 여성 선희). 클립 롱폼에도 정보 스티커 → 블로그로 이 네이버 글을 붙여 주세요.
6. 다 올린 뒤 12_Performance/업로드주소.txt에 주소를 적어 주세요. 다음 작업 때 브동산 사이트 글에 영상을 넣어요. 24시간·7일·30일 성과 칸도 채워 주시면 다음 도시 제목·썸네일에 반영해요.
"""
open(OUT + '00_README.txt', 'w').write(readme)
files = sorted(p for p in glob.glob(OUT + '**/*', recursive=True) if os.path.isfile(p))
tot = sum(os.path.getsize(p) for p in files)
print(json.dumps(dict(folder=folder, out=OUT, long=LONG, long_dur=L, shorts=sh, n=len(files), mb=round(tot / 1e6, 1),
                      big=[p for p in files if os.path.getsize(p) > 24e6]), ensure_ascii=False))
