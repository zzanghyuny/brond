"""새 형식 도시이야기 드라이브 전달 폴더 만들기. 사용: python3 package_new.py <ep>"""
import sys, os, shutil, subprocess, importlib.util, glob, json
EPD = sys.argv[1]
spec = importlib.util.spec_from_file_location('s', f'/home/claude/brond/scripts/dosi/{EPD}/script.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
E = m.EP; W = E['work']; N = E['names']
import importlib as _il; sys.path.insert(0, '/home/claude/work/six')
_K = {'ep15b-jakarta': 'jk', 'ep16b-detroit': 'dt', 'ep17b-cooberpedy': 'cp', 'ep18b-venice': 'vn', 'ep19b-shenzhen': 'sz', 'ep20b-vienna': 'vi', 'ep21b-amsterdam': 'am', 'ep22b-paris': 'pa', 'ep23b-kangbashi': 'kb', 'ep24b-helsinki': 'hs', 'ep25b-mumbai': 'mu', 'ep26b-rotterdam': 'rd', 'ep27b-lapaz': 'lp', 'ep28b-copenhagen': 'kh', 'ep29b-istanbul': 'ist', 'ep30b-cairo': 'ca', 'ep31b-losangeles': 'la', 'ep32b-medellin': 'me', 'ep33b-songdo': 'sd', 'ep34-jamsil': 'js', 'ep35-taepyeong': 'tp', 'ep36-bukchon': 'bc', 'ep37-marinecity': 'mc', 'ep38-yeouido': 'yd', 'ep39-songdo': 'sg'}[EPD]
_M = _il.import_module(_K); INFO = _M.INFO
OUT = f"/mnt/user-data/outputs/{INFO['dir']}/"
shutil.rmtree(OUT, ignore_errors=True)
for d in ['01_Research', '07_Full_Video', '08_Shorts', '09_Blog', '10_Thumbnail', '11_Cardnews', '12_Performance']: os.makedirs(OUT + d, exist_ok=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
def mmss(s): s = int(round(s)); return f'{s // 60}분 {s % 60}초' if s >= 60 else f'{s}초'
long_mp4 = f"{W}out_LONG/{N['LONG']}.mp4"
shutil.copy(f'/home/claude/brond/scripts/dosi/{EPD}/research.md', OUT + '01_Research/research.md')
if os.path.exists(W + 'deliver/credits_log.csv'): shutil.copy(W + 'deliver/credits_log.csv', OUT + '01_Research/')
shutil.copy(W + f"deliver/{N['LONG']}-description.txt", OUT + '07_Full_Video/')
sd = {}
for k in ('S1', 'S2', 'S3'):
    nm = N[k]; mp = f'{W}out_{k}/{nm}.mp4'
    shutil.copy(mp, OUT + '08_Shorts/'); sd[k] = dur(mp)
    shutil.copy(f'{W}thumb/{nm}-thumbnail.png', OUT + '08_Shorts/'); shutil.copy(f'{W}deliver/{nm}-description.txt', OUT + '08_Shorts/')
for f in glob.glob(f"{W}thumb/{N['LONG']}-thumbnail*.png"): shutil.copy(f, OUT + '10_Thumbnail/')
for f in glob.glob(W + 'naver/*.html'): shutil.copy(f, OUT + '09_Blog/')
key = INFO['cardkey']
for f in sorted(glob.glob(f'/home/claude/work/cardnews/{key}/*')):
    if os.path.basename(f)[0] != '_': shutil.copy(f, OUT + '11_Cardnews/')
open(OUT + '12_Performance/업로드주소.txt', 'w').write(f"{E['series_id']} 업로드 주소 (게시 후 어사이드가 적어 주세요)\n\n유튜브 본편:\n네이버 클립 롱폼:\n네이버 블로그 글:\n유튜브 쇼츠 1:\n유튜브 쇼츠 2:\n유튜브 쇼츠 3:\n네이버 클립 쇼츠 1:\n네이버 클립 쇼츠 2:\n네이버 클립 쇼츠 3:\n카드뉴스(네이버 클립 게시물):\n카드뉴스(유튜브 이미지 게시물):\n\n조회수 24시간 / 7일 / 30일:\n")
naver = os.path.basename(glob.glob(W + 'naver/*.html')[0])
ntitle = [l for l in open(W + 'naver/' + naver) if l.startswith('title: ')][0][7:].strip()
st = E['story']
R = f"""브동산 {E.get('series_label') or '세계 도시 이야기 No.%03d' % E['no']} · {E['city']}({E['country']}) — 새 형식 (2026.12.18) · Aside 배포용
★ {INFO['date']} 04:00에 이 폴더로 올려 주세요(우리 도시 이야기는 이틀에 한 편, 04:00 — 세계 도시 이야기와 번호·일정이 따로예요).

[새 형식 — 질문 하나를 들고 한 동네를 걷는다]
 질문: {E['title']}?
""" + ''.join(f' {s}\n' for s in st[1:]) + f"""
[본편] 유튜브 가로 영상 ({mmss(dur(long_mp4))})
 파일: 07_Full_Video/{N['LONG']}.mp4 (원본 화질 — 같은 폴더에 따로 올라가요)
 설명: 07_Full_Video/{N['LONG']}-description.txt (제목·태그·설명·챕터 6개)
 제목: {E['yt_title']}
 썸네일(추천 A): 10_Thumbnail/{N['LONG']}-thumbnail.png ({INFO['thumbA']})
  - {INFO['thumbBC']}
  - A안으로 올리고, 유튜브 '테스트 및 비교'가 되면 B·C를 함께 넣어 주세요.

[쇼츠 3편 — 세 겹의 답을 한 편에 하나씩, 끝은 "본편에서 이어져요"]
""" + ''.join(f" 쇼츠 {i} · {INFO['answers'][i-1]}: {E['shorts_title'][k]}\n  08_Shorts/{N[k]}.mp4 ({mmss(sd[k])}) + 썸네일 + 설명\n" for i, k in enumerate(('S1', 'S2', 'S3'), 1)) + f"""
[네이버 블로그] 09_Blog/{naver}
 제목: {ntitle}
 카테고리: 부동산정보 · 대표사진: {INFO['naver_cover']}
 태그: 파일 맨 위 주석의 tags 줄 · 이미지는 브동산 사이트 주소로 들어가 있어요(붙여넣으면 함께 들어옴)
 사이트가 지금 잠금 중이라 '홈페이지에서 더 보기' 링크는 넣지 않았어요.

[카드뉴스] 11_Cardnews/01~08.png + 카드뉴스-캡션.txt
 네이버 클립 게시물 + 유튜브 이미지 게시물 둘 다. 캡션 끝 [사진 출처]를 본문 끝에 그대로 붙여 주세요(CC 라이선스 표기).

[올리는 순서]
 {INFO['date']} 04:00 본편(유튜브 + 네이버 클립 롱폼) + 네이버 글 + 쇼츠 1 → 다음 날 쇼츠 2 · 쇼츠 3 · 카드뉴스
 (하루 게시 개수 제한 없음 · 국내편 앞 번호가 먼저 올라간 뒤에 올려 주세요)

[교차링크]
 1. 네이버 글 '영상으로 보기' 회색 줄 자리에 유튜브 본편을 '링크' 버튼으로 붙여 주세요.
 2. 유튜브 쇼츠 1·2·3: 세부정보 → '관련 동영상'에 이 본편을 지정해 주세요.
 3. 네이버 클립(롱폼·쇼츠): 정보 스티커 → 블로그로 이 네이버 글을 붙이고, 'AI 활용' 설정을 켜 주세요(나레이션 AI 음성 — {INFO['ai']}).
 4. 다 올린 뒤 12_Performance/업로드주소.txt에 주소를 적어 주세요. 24시간·7일·30일 조회수도 적어 주시면 다음 도시 기획에 반영해요.

[출처]
 01_Research/research.md(사실마다 출처) · credits_log.csv(화면 출처: Pexels 영상, Mapbox 위성, Wikimedia Commons·서울역사아카이브 사진)
 역사 장면은 모두 실제 기록사진이에요(AI로 만든 장면 없음). 설명란·캡션의 출처 줄을 지우지 말아 주세요.
"""
open(OUT + '00_README.txt', 'w').write(R)
print(OUT, mmss(dur(long_mp4)), {k: round(v, 1) for k, v in sd.items()})
