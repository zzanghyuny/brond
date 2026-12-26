import os, json, sys
d, folder, uuid, longname = sys.argv[1:5]
root = f"G:\\내 드라이브\\Aside 작업용 폴더\\브동산 도시이야기\\{folder}"
L = [dict(devicePath=root + '\\07_Full_Video\\' + longname, fileUuid=uuid)]
base = f'/mnt/user-data/outputs/{d}/'
for dp, _, fs in os.walk(base):
    for f in sorted(fs):
        p = os.path.join(dp, f); rel = os.path.relpath(p, base).replace('/', '\\')
        L.append(dict(devicePath=root + '\\' + rel, stagedPath=p))
json.dump(L, open(f'/home/claude/work/commit_{d}.json', 'w'), ensure_ascii=False); print(len(L)); print(json.dumps(L, ensure_ascii=False))
