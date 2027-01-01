import sys,json,wave,numpy as np
sys.path.insert(0,'/home/claude/zzanghyuny/brond/scripts/shorts'); import audio_orig,sfx
SR=44100; J=json.load(open('sh.json')); T=J['T']; DUR=J['DUR']; st=[v['t0'] for v in T.values()]; n=int(DUR*SR)+SR
def rd(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768,w.getnchannels()
audio_orig.make_audio('mus.wav',DUR+1,RISE=tuple(st[1:]),BOOM=((T['loss']['t0']+3.2,.6),(T['end']['t0']+.2,.5)))
m,_=rd('mus.wav'); m=m.reshape(-1,2); mus=np.zeros((n,2)); L=min(n,len(m)); mus[:L]=m[:L]; nar=np.zeros(n)
for k in T:
    x,c=rd(f'tts/{k}.wav'); x=x.reshape(-1,c)[:,0]; i=int((T[k]['t0']+.04)*SR); nar[i:i+len(x)]+=x
nar*=.85/np.abs(nar).max(); w=int(.25*SR); cs=np.cumsum(np.r_[0,np.abs(nar)]); env=np.zeros(n); env[w//2:w//2+n-w]=(cs[w:n]-cs[:n-w])/w
out=mus*.17*(1-.6*np.clip(env/.08,0,1))[:,None]+nar[:,None]; lib={k:getattr(sfx,k)() for k in('whoosh','lowhit','tick','shimmer','ping')}
ev=[(s-.3,'whoosh',.17) for s in st[1:]]+[(i*.07,'tick',.09) for i in range(16)]+[(1.3,'lowhit',.28)]
for k,a in(('rent',.5),('home',.6),('first',.4),('pay',.3),('sub',4.5)): ev+=[(T[k]['t0']+a+.5+i*.07,'tick',.08) for i in range(11)]+[(T[k]['t0']+a+1.35,'ping',.13)]
ev+=[(T['rent']['t0']+4.1,'shimmer',.1),(T['baby']['t0']+.5,'ping',.12),(T['baby']['t0']+3.6,'ping',.12),(T['loss']['t0']+3.2,'lowhit',.3),(DUR-2,'shimmer',.15)]+[(T['end']['t0']+.3+i*.16,'tick',.16) for i in range(6)]
for t0,k,g in ev:
    i=int(max(0,t0)*SR); x=lib[k]*g; L=min(len(x),n-i); out[i:i+L]+=x[:L,None]
out=out[:int(DUR*SR)]; f=int(.5*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out=np.tanh(out*1.05); out/=np.abs(out).max()/.89
with wave.open('aud.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes())
