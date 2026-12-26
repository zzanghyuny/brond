import sys, importlib, importlib.util, os, json
sys.path.insert(0, '/home/claude/work/six'); from lib6 import naver
k = sys.argv[1]; M = importlib.import_module(k)
naver(M.K, M.META, M.BODY, f"/home/claude/work/ep{M.META['no']}n/naver/{M.SLUG}-naver.html")
# research.md
spec = importlib.util.spec_from_file_location('s', f'/home/claude/brond/scripts/dosi/{M.EPD}/script.py'); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
E = s.EP; tot = sum(x[1] for x in M.SCORE)
R = [f"# {E['series_id']} {E['city']} — 새 형식 리서치 (2026.12.26)\n", f"**질문:** {E['title']}\n", '## 질문 사슬\n'] + [f'- {x}' for x in E['story']]
R += ['', f'## 소재 평가 — {tot}점 / 100 (75점 이상 제작)\n', '| 항목 | 점수 | 근거 |', '|---|---|---|'] + [f'| {a} | {b}/{c} | {d} |' for a, b, c, d in M.SCORE]
R += ['', '## 사실과 출처 (기준일은 각 출처 표기, 확인 2026-12-26)\n'] + [f'- {a}' + (f' — {u}' if u else '') for a, u in s.SOURCES]
R += ['', '## 화면 출처\n'] + [f'- {x}' for x in E['photo_credits']] + ['- 땅·블록·건물 단면 도식은 브동산 자체 제작(실제 축척과 다름)']
open(f'/home/claude/brond/scripts/dosi/{M.EPD}/research.md', 'w').write('\n'.join(R) + '\n')
# card config
json.dump(dict(key=M.INFO['cardkey']), open(f'/home/claude/work/six/{k}.done', 'w'))
print('ok', tot)
