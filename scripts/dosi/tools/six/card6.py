import sys, importlib, subprocess
sys.path.insert(0, '/home/claude/work/six')
k = sys.argv[1]; M = importlib.import_module(k); key = M.INFO['cardkey']
p = '/home/claude/brond/scripts/cardnews/city_cfg.py'; s = open(p).read()
tag = f"# six:{key}"
if tag not in s:
    open(p, 'a').write(f"\n{tag}\nCITIES.update({{{key!r}: {M.CARD!r}}})\n")
r = subprocess.run(['python3', 'city.py', key], cwd='/home/claude/brond/scripts/cardnews', capture_output=True, text=True); print(r.stdout[-500:], r.stderr[-1500:])
