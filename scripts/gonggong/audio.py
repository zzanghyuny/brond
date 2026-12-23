import sys,json,wave,numpy as np
sys.path.insert(0,'/home/claude/zzanghyuny/brond/scripts/shorts'); import audio_orig,sfx
SR=44100; D=json.load(open('tts/dur.json')); O=['hook','move','sejong','daejeon','gangwon','jeonbuk','busan','rank','twist','seoul','end']
T={};t=0
for i,k in enumerate(O): T[k]=(t,t+(0 if i else .25)); t+=D[k]+.2+(0 if i else .25)+(1.3 if k=='end' else 0)
DUR=t; st=[T[k][0] for k in O]; n=int(DUR*SR)+SR
def rd(p):
    with wave.open(p) as w: x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; assert w.getframerate()==SR,(p,w.getframerate()); return x,w.getnchannels()
audio_orig.make_audio('mus.wav',DUR+1,RISE=tuple(st[1:]),BOOM=((T['sejong'][0]+.9,.7),(T['rank'][0]+.3,.7),(T['twist'][0]+3,.5)))
m,_=rd('mus.wav'); m=m.reshape(-1,2); mus=np.zeros((n,2)); L=min(n,len(m)); mus[:L]=m[:L]
nar=np.zeros(n)
for k in O:
    x,c=rd(f't44/{k}.wav'); x=x.reshape(-1,c)[:,0]; i=int(T[k][1]*SR); nar[i:i+len(x)]+=x[:n-i]
nar*=.85/np.abs(nar).max(); w=int(.25*SR); cs=np.cumsum(np.r_[np.abs(nar),np.zeros(w)]); env=np.zeros(n); env[w//2:w//2+n-w]=(cs[w:n]-cs[:n-w])/w
out=mus*.16*(1-.6*np.clip(env/.08,0,1))[:,None]+nar[:,None]
lib={k:getattr(sfx,k)() for k in('whoosh','lowhit','tick','shimmer','ping')}
ev=[(s-.3,'whoosh',.16) for s in st[1:]]+[(.3,'lowhit',.3),(T['move'][0]+1.15,'whoosh',.16),(T['move'][0]+1.3,'shimmer',.12),(T['sejong'][0]+.9,'lowhit',.28),(T['sejong'][0]+4.2,'whoosh',.14),(T['jeonbuk'][0]+2.5,'whoosh',.1),(T['busan'][0]+2.2,'whoosh',.12),(T['rank'][0]+.9,'lowhit',.26),(T['rank'][0]+1.0,'ping',.12),(DUR-2,'shimmer',.18)]
ev+=[(T['rank'][0]+.1+i*.055,'tick',.10) for i in range(13)]+[(T[k][0]+a+i*.13,'tick',.12) for k,a in(('daejeon',1.0),('gangwon',.7)) for i in range(4)]
for t0,k,g in ev:
    i=int(max(0,t0)*SR); x=lib[k]*g; L=min(len(x),n-i); out[i:i+L]+=x[:L,None]
out=out[:int(DUR*SR)]; f=int(.5*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out=np.tanh(out*1.05); out/=np.abs(out).max()/.89
with wave.open('aud.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes())
print(DUR)
