# -*- coding: utf-8 -*-
"""렌더 전 이야기 점검(2026.12.1 Paul: '각 파트가 이어지지 않고 왜 이 이야기가 나오는지 모르겠다' → 질문 사슬로 짠다).
사용: python3 story_check.py <에피소드 폴더>
- 나레이션만 이어 붙인 '라디오 대본'을 <work>/story_LONG.txt로 뽑는다(영상 없이 읽어도 이야기가 되는지 사람이 읽어 본다).
- 기계 점검(하나라도 '실패'면 고친 뒤 렌더):
  1) 장이 바뀌는 곳마다 앞 장 마지막 줄이 질문(?)으로 끝나거나, 새 장 첫 줄이 잇는 말(그런데·그래서·하지만·답은…)로 시작한다.
  2) '첫 번째는·두 번째는·마지막은' 같은 나열식 시작이 없다(장소 순서가 아니라 질문 순서로 넘어간다). 질문을 다시 말한 뒤의 '첫 번째 답.'은 괜찮다(2026.12.31).
  3) 제목 질문의 열쇠말(EP['question_key'])이 나레이션에 3번 이상 나온다(처음·중간·끝).
  4) EP['story'](질문 사슬 3~8줄)가 있다 — README 맨 위에 그대로 실린다.
"""
import os, re, sys, importlib.util
spec = importlib.util.spec_from_file_location('script', os.path.join(sys.argv[1], 'script.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
EP = S.EP; SC = S.LONG
LINK = ('그런데', '그래서', '그리고', '그러자', '하지만', '그래도', '답은', '이제', '먼저', '물만이', '땅만이', '그때', '그 ', '이 ', '처음', '다음', '결국', '사실', '그곳', '이곳', '여기', '거기')
LIST = re.compile(r'^(첫|두|세|네|다섯|여섯|일곱|여덟|마지막)\s*(번째|째)?(는|은|로)?\s')
txt = lambda ln: ln[0] if isinstance(ln, (tuple, list)) else ln
out, fails, warns = [], [], []
prev_last = ''
for i, s in enumerate(SC):
    ls = [txt(l) for l in s.get('lines', [])]
    if s.get('chapter'): out.append(f"\n## {s['chapter'].replace('  ', ' ')}")
    out.append(f'[{i:02d}] ' + ' '.join(ls))
    if i and s.get('chapter') and ls:
        if not (prev_last.rstrip().endswith('?') or ls[0].startswith(LINK)):
            fails.append(f'장 연결 끊김 [{i:02d}] 앞: "{prev_last}" → 새 장: "{ls[0]}"')
    for l in ls:
        if LIST.match(l) and ' 번째 답.' not in l[:9]: fails.append(f'나열식 시작 [{i:02d}] "{l}"')
    if i and ls and not s.get('chapter') and not (prev_last.rstrip().endswith('?') or ls[0].startswith(LINK)):
        warns.append(f'[{i:02d}] "{ls[0][:30]}…" — 앞 장면과 잇는 말이 없음(괜찮으면 그대로)')
    if ls: prev_last = ls[-1]
key = EP.get('question_key')
allx = ' '.join(txt(l) for s in SC for l in s.get('lines', []))
if not key: fails.append("EP['question_key'] 없음(제목 질문의 열쇠말)")
elif allx.count(key) < 3: fails.append(f"제목 질문 열쇠말 '{key}'가 {allx.count(key)}번뿐(3번 이상: 처음·중간·끝)")
if not EP.get('story'): fails.append("EP['story'] 없음(질문 사슬 3~8줄)")
W = EP['work']; os.makedirs(W, exist_ok=True)
with open(W + 'story_LONG.txt', 'w') as f:
    f.write('# 라디오 대본 — ' + EP['title'] + '\n\n[질문 사슬]\n' + '\n'.join('· ' + x for x in EP.get('story', [])) + '\n' + '\n'.join(out) + '\n')
print('라디오 대본:', W + 'story_LONG.txt')
for w in warns: print('참고', w)
for f in fails: print('실패', f)
print('통과' if not fails else f'실패 {len(fails)}건 — 대본을 고친 뒤 다시 점검')
sys.exit(1 if fails else 0)
