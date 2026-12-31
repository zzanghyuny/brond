import json,sys,os
d,f,uuid,ln=sys.argv[1:5]
r=f"G:\\내 드라이브\\Aside 작업용 폴더\\브동산 도시이야기\\{f}"; b=f'/mnt/user-data/outputs/{d}/'; L=[dict(devicePath=r+'\\07_Full_Video\\'+ln,fileUuid=uuid)]
for dp,_,fs in os.walk(b):
    for x in sorted(fs):
        if x==ln: continue
        p=os.path.join(dp,x); L.append(dict(devicePath=r+'\\'+os.path.relpath(p,b).replace('/','\\'),stagedPath=p))
print(len(L))
