import br,json,base64
p,c,g=br.start(8821); g.evaluate('d=>setD(d)',json.load(open('tts/dur.json')))
S=dict(seoul=dict(c=[126.9800,37.5610,15.35,66,-30]),nat=dict(c=[127.75,35.95,6.22,30,0],r=dict(cap=.22,rl=.75,rf=.05),arc=1),bar=dict(c=[127.8,35.62,6.2,54,0],r=dict(rl=.6,rf=.34,bar=1,H=5400),bar=1),
 sejong=dict(c=[127.2650,36.5030,15.25,64,40]),busan=dict(c=[129.0660,35.1465,15.2,66,24]),dj=dict(c=[127.4345,36.3325,15.2,64,-20]),sejongapt=dict(c=[127.2515,36.5125,15.2,67,-45]),daegu=dict(c=[128.6280,35.8780,14.9,64,20]),jj=dict(c=[127.0640,35.8370,14.6,60,30]),jinju=dict(c=[128.1460,35.1790,14.8,64,10]),ulsan=dict(c=[129.3250,35.5620,14.8,64,20]),naju=dict(c=[126.7880,35.0230,14.7,62,-20]))
for k,o in S.items(): open(f'st_{k}.jpg','wb').write(base64.b64decode(g.evaluate('o=>still(o)',o).split(',')[1])); print(k)
c.close(); p.stop()
