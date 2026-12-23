import br,sys,json,base64,time,os
port=int(sys.argv[1]); mode=sys.argv[2]
p,c,g=br.start(port); D=json.load(open('tts/dur.json')); m={a[3:-4]:b for a,b in json.load(open('ph/meta.json'))}
PH=dict(sejong='sejong_09',daejeon='daejeon_23',jj1='jeonju_26',jj2='jeonju_27')
g.evaluate('b=>{window.BY=b}',{k:m[v]['by'] or '' for k,v in PH.items()}); R=g.evaluate('d=>setD(d)',D); print({k:round(v[0],2) for k,v in R['T0'].items()},R['TOT'])
for k,v in PH.items(): g.evaluate('([k,u])=>loadIm(k,u)',[k,f'/ph/{v}.jpg'])
g.evaluate("async()=>{for(let i=1;i<=40;i++)await loadIm('bs'+(i-1),'/vf/bs'+i+'.jpg');for(let i=1;i<=160;i++)await loadIm('se'+(i-1),'/vf/se'+i+'.jpg');await Promise.all(['900','800','700','500'].map(w=>document.fonts.load(w+' 50px P','가나다123')))}")
sv=lambda t,f: open(f,'wb').write(base64.b64decode(g.evaluate('t=>frame(t)',t).split(',')[1]))
if mode=='st':
    for a in sys.argv[3:]:
        k,u=a.split(':'); t=R['T0'][k][0]+float(u); s=time.time(); sv(t,f'/tmp/st_{k}_{u}.jpg'); print(a,round(time.time()-s,1))
else:
    a,b=float(sys.argv[3]),float(sys.argv[4]); N=round(R['TOT']*30); os.makedirs('fr',exist_ok=True); i0,i1=int(N*a),int(N*b); s=time.time()
    for i in range(i0,i1):
        f=f'fr/{i:05d}.jpg'
        if os.path.exists(f) and '--force' not in sys.argv: continue
        sv(i/30,f)
        if i%60==0: print(i,round(time.time()-s),flush=True)
    print('done',i0,i1,N)
c.close(); p.stop()
