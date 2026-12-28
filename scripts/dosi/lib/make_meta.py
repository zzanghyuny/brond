# -*- coding: utf-8 -*-
"""유튜브 제목·설명(챕터·출처)·태그 + credits_log.csv. 렌더 뒤 실행: python3 make_meta.py <에피소드 폴더>
결과: <work>/deliver/{name}-description.txt (본편·쇼츠 2~3), credits_log.csv"""
import os, sys, json, csv, importlib.util, datetime
EPD = sys.argv[1]
spec = importlib.util.spec_from_file_location('script', os.path.join(EPD, 'script.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
EP = S.EP; W = EP['work']; O = W + 'deliver/'; os.makedirs(O, exist_ok=True); N = EP['names']
from dosi_tts import voice_of, VOICE_NAME
VN = VOICE_NAME.get(voice_of(EP), "")
TODAY = datetime.date.today().isoformat()
def mmss(t): t = int(round(t)); return f'{t // 60}:{t % 60:02d}'
tl = json.load(open(W + 'out_LONG/timeline.json'))
chap = [(0, '오프닝')] + [(st, n) for st, n in tl['chapters'] if st > 0]
# 유튜브 챕터는 10초 이상이어야 해서 짧은 챕터는 다음 챕터와 합친다
i = 0
while i < len(chap) - 1:
    if chap[i + 1][0] - chap[i][0] < 10.0 and i > 0:
        chap[i] = (chap[i][0], chap[i][1] + ' · ' + chap[i + 1][1]); del chap[i + 1]
    elif chap[i + 1][0] - chap[i][0] < 10.0:
        chap[i + 1] = (chap[i + 1][0], chap[i + 1][1]); i += 1
    else: i += 1
tags = ' '.join('#' + t.replace(' ', '') for t in S.TAGS[:8])   # 해시태그에는 띄어쓰기가 없어야 한다
src = '\n'.join(f'· {t} — {u}' for t, u in S.SOURCES if not t.startswith('※'))
site = EP.get('site_url', 'https://www.brandongsan.com/city-story.html')
desc = f"""{EP['yt_title']}

{EP.get('yt_intro', '')}

[챕터]
""" + '\n'.join(f'{mmss(t)} {n}' for t, n in chap) + f"""

[글로 보기] {site}

[숫자 출처]
{src}

[화면 출처]
· 영상: Pexels (Pexels License, 상업 이용 가능)
""" + (f"· 위성·3D 화면: {EP['ge_attrib'].replace('위성 ', '', 1)} (화면에 상시 표기)\n" if EP.get('ge_attrib') else '') + ''.join(f"· 사진: {c}\n" for c in EP.get('photo_credits', [])) + f"""· 지도: © OpenStreetMap contributors (ODbL), Natural Earth — 브동산 자체 제작 개략도, 실제 경계·축척과 다를 수 있음
· 음악: 브동산 자체 제작 · 내레이션: AI 음성({VN})

※ 공개 자료를 정리한 교육용 콘텐츠이며 특정 부동산의 분양·투자를 권유하지 않아요.
브동산 brandongsan.com
{tags}
"""
if len(desc) > 4900:   # 유튜브 설명란은 5,000자까지 — 넘으면 출처를 '자료명 — 주소'로 줄인다
    desc = desc.replace(src, '\n'.join(f"· {t.split(' — ')[0]} — {u}" for t, u in S.SOURCES if not t.startswith('※')))
open(O + f"{N['LONG']}-description.txt", 'w', encoding='utf-8').write(
    f"[제목]\n{EP['yt_title']}\n\n[태그]\n{', '.join(S.TAGS)}\n\n[설명]\n" + desc)
SHORTS = [k for k in ('S1', 'S2', 'S3') if k in EP['shorts_title']]   # 세계 도시 이야기(2026.12~)는 쇼츠 3편
for w in SHORTS:
    t = EP['shorts_title'][w]; d = EP.get('shorts_desc', {}).get(w, '')
    open(O + f"{N[w]}-description.txt", 'w', encoding='utf-8').write(
        f"[제목]\n{t}\n\n[설명]\n{d}\n\n본편: {EP['yt_title']}\n글로 보기: {site}\n" + ''.join(f"사진: {c.removeprefix('사진 ')}\n" for c in dict.fromkeys(sc['attrib'] for sc in getattr(S, w) if sc.get('attrib', '').startswith(('사진', 'The Straits', '「')))) + f"{('화면 출처: ' + ' / '.join(dict.fromkeys(sc['attrib'] + ('' if '도식' in sc['attrib'] else ' (' + sc.get('tag', '') + ')') for sc in getattr(S, w) if sc.get('attrib'))) + chr(10)) if EP.get('series') else ''}영상 Pexels{' · ' + EP['ge_attrib'] if EP.get('ge_attrib') else ''} · 지도 © OpenStreetMap contributors · Natural Earth\n{tags} #shorts\n")
rows = []; n = 0
for w in ['LONG'] + SHORTS:
    tlw = tl['timeline'] if w == 'LONG' else json.load(open(W + f'out_{w}/timeline.json'))['timeline'] if os.path.exists(W + f'out_{w}/timeline.json') else None
    for i, s in enumerate(getattr(S, w)):
        for sh in s['shots']:
            if sh[0] == 'anim' and EP.get('series'):   # 사진·지도 위 애니메이션(photo_fx)도 바탕 자료를 남긴다
                n += 1; rows.append([f'A{n:03d}', sh[1], '사진·지도 위 애니메이션', s.get('attrib', ''), '', '', s.get('attrib', ''), TODAY, 'Y(출처 표기)', 'N', w, mmss(tlw[i]['start']) if tlw else '', s.get('tag', s.get('chap', ''))]); continue
            if sh[0] not in ('clip', 'ge'): continue
            n += 1; tc = f"{mmss(tlw[i]['start'])}" if tlw else ''
            if sh[0] == 'ge' and 'gearth' not in sh[1]:   # 구글 어스가 아닌 정지 사진(Pexels 사진·Wikimedia Commons)
                rows.append([f'A{n:03d}', os.path.basename(sh[1]), '사진', s.get('attrib', ''), '', '', s.get('attrib', ''), TODAY, 'Y(출처 표기)', 'Y', w, tc, s.get('tag', s.get('chap', ''))]); continue
            if sh[0] == 'ge':
                rows.append([f'A{n:03d}', os.path.basename(sh[1]), '위성·3D 캡처', 'Google Earth', 'https://earth.google.com/', '', s.get('attrib', 'Google Earth'), TODAY, 'Y(출처 표기)', 'Y', w, tc, s.get('tag', s.get('chap', ''))]); continue
            if str(sh[1]).startswith('nasa'):   # NASA SVS 위성 타임랩스(Landsat, Public domain)
                rows.append([f'A{n:03d}', f'px_{sh[1]}.mp4', '영상', 'NASA Scientific Visualization Studio', 'https://svs.gsfc.nasa.gov/', '', 'Public domain', TODAY, 'Y', 'N', w, tc, s.get('tag', s.get('chap', ''))]); continue
            rows.append([f'A{n:03d}', f'px_{sh[1]}.mp4', '영상', 'Pexels', f'https://www.pexels.com/video/{sh[1]}/', '', 'Pexels License', TODAY, 'Y', 'N', w, tc, s.get('tag', s.get('chap', ''))])
with open(O + 'credits_log.csv', 'w', newline='', encoding='utf-8-sig') as f:
    cw = csv.writer(f); cw.writerow(['번호', '파일', '종류', '출처', '원본 주소', '작가', '라이선스', '확인일', '상업이용', '구글어스', '영상', '시간', '장면']); cw.writerows(rows)
print('meta ok', len(rows))
