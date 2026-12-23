import br,json,base64
p,c,g=br.start(8822); g.evaluate('d=>setD(d)',json.load(open('tts/dur.json')))
g.evaluate("async()=>{await Promise.all(['900','800','700','500'].map(w=>document.fonts.load(w+' 50px P','가나다123')))}")
S=dict(nat=dict(c=[127.75,35.15,5.9,30,0],r=dict(cap=.22,rl=.75,rf=.05),arc=1))
for k,o in S.items(): open(f'st_{k}.jpg','wb').write(base64.b64decode(g.evaluate('o=>still(o)',o).split(',')[1])); print(k)
c.close(); p.stop()
