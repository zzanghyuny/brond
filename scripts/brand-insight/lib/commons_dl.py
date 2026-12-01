import hashlib, urllib.parse, subprocess, sys, json, os
UA="BrandongsanBot/1.0 (https://www.brandongsan.com; seodangdog81@gmail.com)"
files=json.load(open(sys.argv[1]))
out=sys.argv[2]
for key,(title,w) in files.items():
    name=title.replace(' ','_')
    h=hashlib.md5(name.encode()).hexdigest()
    q=urllib.parse.quote(name)
    if w>1920:
        url=f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/1920px-{q}"
        if name.lower().endswith(('.tif','.tiff')): url+='.jpg'
    else:
        url=f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"
    dst=os.path.join(out,key+'.jpg')
    r=subprocess.run(['curl','-s','-L','-m','60','-A',UA,'-o',dst,'-w','%{http_code}',url],capture_output=True,text=True)
    import time; time.sleep(20)
    print(key,r.stdout,os.path.getsize(dst) if os.path.exists(dst) else 0)
