"""새 형식 도시이야기 설명란 후처리: 질문 라벨로 챕터 만들기 + 사이트 링크 줄 지우기(사이트 잠금 중).
사용: python3 fixmeta.py <ep 폴더명>"""
import sys, json, re, glob, importlib.util
EPD = sys.argv[1]
spec = importlib.util.spec_from_file_location('s', f'/home/claude/brond/scripts/dosi/{EPD}/script.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
W = m.EP['work']
tl = json.load(open(W + 'out_LONG/timeline.json'))['timeline']
ch, last = [], None
for s, t in zip(m.LONG, tl):
    lab = s['chap']
    if lab != last:
        lab2 = re.sub(r'^(질문 \d|질문|답 \d|반전)\s+', r'\1 — ', lab)
        lab2 = re.sub(r'^(\d)\s\s', r'질문 \1 — ', lab2)
        if lab == '첫 질문': lab2 = '질문 — ' + m.EP['ask'].rstrip('?')
        mm, ss = divmod(int(round(t['start'])), 60)
        ch.append(f'{mm}:{ss:02d} {lab2}'); last = lab
ch[0] = '0:00' + ch[0][ch[0].index(' '):]
for f in glob.glob(W + 'deliver/*-description.txt'):
    x = open(f).read()
    x = re.sub(r'\n?\[글로 보기\][^\n]*\n', '\n', x)
    x = re.sub(r'\n?글로 보기:[^\n]*', '', x)
    x = x.replace('브동산 brandongsan.com', '브동산')
    if 'youtube-description' in f:
        x = re.sub(r'\[챕터\]\n(?:[^\n]+\n)+', '[챕터]\n' + '\n'.join(ch) + '\n', x, count=1)
    x = re.sub(r'\n{3,}', '\n\n', x)
    open(f, 'w').write(x)
print('\n'.join(ch))
