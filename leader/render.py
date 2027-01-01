#!/usr/bin/env python3
"""python3 render.py <작업폴더> plan|stills [초…]|video — script.json(대본) → 음성 → plan.json → 영상"""
import asyncio,base64,http.server,json,os,re,ssl,subprocess,sys,threading,wave,functools
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import audio_orig,sfx
SR=44100; VOICE=('ko-KR-InJoonNeural','+39%','-3Hz')
def wl(p):
    with wave.open(p) as w: return w.getnframes()/w.getframerate()
def tts(t,p):
    import edge_tts,edge_tts.communicate as EC
    ca='/root/.ccr/ca-bundle.crt'
    if os.path.exists(ca): EC._SSL_CTX=EC.SSL_CTX=ssl.create_default_context(cafile=ca)
    if os.path.exists(p+'.txt') and open(p+'.txt').read()==t and os.path.exists(p+'.wav'): return
    for k in range(4):
        try: asyncio.run(edge_tts.Communicate(t,VOICE[0],rate=VOICE[1],pitch=VOICE[2]).save(p+'.mp3')); break
        except Exception:
            if k==3: raise
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',p+'.mp3','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','1',p+'.wav'],check=True); open(p+'.txt','w').write(t)
def plan(d):
    D=json.load(open(d+'/d.json')); S=json.load(open(d+'/script.json')); M=D['M']; ix=M.index; os.makedirs(d+'/tts',exist_ok=True)
    nar=[]; t=.15; tts(S['hook']['say'],d+'/tts/hook'); nar.append([t,'hook']); t+=wl(d+'/tts/hook.wav')+.25; hd=t; seg=[];close=[];ev=[];kf=[]
    for j,s in enumerate(S['seg']):
        tts(s['say'],f'{d}/tts/s{j}'); L=wl(f'{d}/tts/s{j}.wav'); m0=ix(s['from']); m1=ix(S['seg'][j+1]['from'])-1 if j+1<len(S['seg']) else len(M)-1
        cz=s.get('close',True) and not D['C'][D['R'][m0][0]].get('hide'); hold=(1.9 if cz else .2) if j else .9; tail=s.get('tail',.12)
        if cz and j: close.append(dict(t=round(t+.1,3),d=1.75,k=D['R'][m0][0],m=m0))
        E=sorted([dict(e,i=ix(e['at'])) for e in S.get('ev',[]) if m0<=ix(e['at'])<=m1],key=lambda e:e['i']); pz=sum(e.get('d',1.7)+.25 for e in E)
        dur=max(L+.28,hold+(m1-m0)/24+tail+pz,s.get('min',0)); nar.append([t+.1,f's{j}']); seg.append(dict(t0=round(t,3),t1=round(t+dur,3),m0=m0,m1=m1)); v=(dur-hold-tail-pz)/max(1,m1-m0); x=t+hold; kf+=[[t,m0],[x,m0]]; p=m0
        for e in E:
            x+=(e['i']-p)*v; p=e['i']; kf.append([x,p]); ev.append(dict(t=round(x,3),d=e.get('d',1.7)-.1,a=e['a'],b=e['b'],tint=e.get('tint'))); x+=e.get('d',1.7)+.25; kf.append([x,p])
        kf.append([t+dur-tail,m1]); t+=dur
    def when(m):
        for (a,p),(b,q) in zip(kf,kf[1:]):
            if p<=m<=q: return a+(b-a)*((m-p)/(q-p) if q>p else 0)
    et=t; tts(S['end']['say'],d+'/tts/end'); nar.append([t+.25,'end']); dur=max(wl(d+'/tts/end.wav')+.9,4.6); t+=dur
    for l in S.get('lines',[])+S.get('sta',[]):
        if l.get('open'): l['at']=when(ix(l['open'])) if l['open']>=M[0] else None
    el=[dict(k=D['R'][g['m0']][0],y=M[g['m0']][:4],v=D['C'][D['R'][g['m0']][0]]['s'][g['m0']]) for g in seg]; nk=D['R'][-1][0]
    if el[-1]['k']==nk and seg[-1]['m0']<len(M)-1:
        if el[-1]['v']!=D['C'][nk]['s'][-1]: el.append(dict(k=nk,y='지금',v=D['C'][nk]['s'][-1]))
    elif el[-1]['k']==nk: el[-1]['y']='지금'
    P=dict(title=S['title'],hook=dict(d=round(hd,3),l=S['hook']['lines'],hi=S['hook'].get('hi',1),s=S['hook']['sub']),seg=seg,kf=[[round(a,3),b] for a,b in kf],close=close,ev=ev,lines=S.get('lines',[]),sta=S.get('sta',[]),end=dict(t=round(et,3),h=S['end']['head'],q=S['end']['q'],l=el),nar=nar,dur=round(t,3),vmax=max(max(c['s']) for c in D['C']))
    json.dump(P,open(d+'/plan.json','w'),ensure_ascii=False); print('길이',P['dur'],'초',[(s['from'],round(g['t0'],1)) for s,g in zip(S['seg'],seg)],'사건',[(e['a'],e['t']) for e in ev]); return P
def serve(d):
    class Q(http.server.SimpleHTTPRequestHandler):
        def translate_path(self,p):
            p=p.split('?')[0]; return '/tmp'+p if p.startswith('/nanum/') else (os.path.join(HERE,'frame.html') if p=='/' else os.path.join(os.path.abspath(d),p[3:]))
        def log_message(self,*a): pass
    h=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=h.serve_forever,daemon=True).start(); return h.server_address[1]
def audio(d,P,out):
    n=int(P['dur']*SR)+SR; starts=[z['t'] for z in P['close']]; tmp=d+'/_m.wav'; audio_orig.make_audio(tmp,P['dur']+1,RISE=tuple(starts),BOOM=tuple((x+.1,.6) for x in starts))
    with wave.open(tmp) as w: m=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32).reshape(-1,2)/32768
    mus=np.zeros((n,2)); L=min(n,len(m)); mus[:L]=m[:L]; nar=np.zeros(n)
    for t,i in P['nar']:
        with wave.open(f'{d}/tts/{i}.wav') as w: x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
        a=int(t*SR); nar[a:a+len(x)]+=x[:max(0,n-a)]
    nar*=.85/max(1e-6,np.abs(nar).max()); env=np.convolve(np.abs(nar),np.ones(int(.25*SR))/int(.25*SR),'same'); o=mus*.16*(1-.55*np.clip(env/.08,0,1))[:,None]+nar[:,None]
    lib={k:getattr(sfx,k)() for k in('whoosh','ping','shimmer','lowhit')}; E=[(x-.15,'whoosh',.16) for x in starts]+[(x+.15,'lowhit',.26) for x in starts]+[(e['t'],'ping',.12) for e in P['ev']]+[(P['hook']['d']-.3,'whoosh',.14),(P['end']['t']-.2,'shimmer',.2)]
    for t,k,g in E:
        a=int(max(0,t)*SR); x=lib[k]*g; l=min(len(x),n-a)
        if l>0: o[a:a+l]+=x[:l,None]
    o=o[:int(P['dur']*SR)]; f=int(.4*SR); o[-f:]*=np.linspace(1,0,f)[:,None]; o=np.tanh(o*1.05); o*=.89/np.abs(o).max()
    with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype(np.int16).tobytes())
def page(p,d,port):
    b=p.chromium.launch(args=['--force-color-profile=srgb']); g=b.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto(f'http://127.0.0.1:{port}/'); g.evaluate("boot('/w')"); return b,g,er
def main():
    d,cmd=sys.argv[1],sys.argv[2]; from playwright.sync_api import sync_playwright as SP
    if cmd=='plan': plan(d); return
    P=plan(d); port=serve(d)
    if cmd=='stills':
        with SP() as p:
            b,g,er=page(p,d,port)
            for t in sorted(map(float,sys.argv[3:])): open(f'{d}/st_{t:05.1f}.jpg','wb').write(base64.b64decode(g.evaluate(f'grab({int(t*30)},{int(t*30)+1})')[0]))
            print(er)
        return
    N=int(P['dur']*30)
    def part(a,z,i):
        with SP() as p:
            b,g,er=page(p,d,port); q=subprocess.Popen(['ffmpeg','-nostdin','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30',f'{d}/_p{i}.mp4'],stdin=subprocess.PIPE)
            for f in range(a,z,15):
                for x in g.evaluate(f'grab({f},{min(z,f+15)})'): q.stdin.write(base64.b64decode(x))
            q.stdin.close(); assert q.wait()==0 and not er,er
    K=2; cut=[N*i//K for i in range(K+1)]; pr=[]; import multiprocessing as mp; ctx=mp.get_context('fork'); pr=[ctx.Process(target=part,args=(cut[i],cut[i+1],i)) for i in range(K)]; [x.start() for x in pr]; [x.join() for x in pr]; assert all(x.exitcode==0 for x in pr)
    open(d+'/_l.txt','w').write(''.join(f"file '_p{i}.mp4'\n" for i in range(K))); audio(d,P,d+'/_a.wav')
    subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-f','concat','-i',d+'/_l.txt','-i',d+'/_a.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',d+'/out.mp4'],check=True); print('완성',d+'/out.mp4',os.path.getsize(d+'/out.mp4')//1024,'KB')
if __name__=='__main__': main()
