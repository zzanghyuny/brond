import sys, os, wave, subprocess, json, math, numpy as np, cv2
sys.path.insert(0,'/home/claude/brond/scripts/shorts'); sys.path.insert(0,'.')
from PIL import Image, ImageDraw, ImageFont
from data import *; import maps
W,H,FPS=1080,1920,30; L_,R_=54,900; CX=(L_+R_)//2
BG=(8,8,9); INK=(244,241,234); SOFT=(196,192,183); FAINT=(160,157,150); BR=(214,176,100)
_f={}
def F(px,w='Bold'):
    if (px,w) not in _f: _f[(px,w)]=ImageFont.truetype(f'/tmp/fonts/Pretendard-{w}.otf',px)
    return _f[(px,w)]
def tw(s,px,w): return F(px,w).getlength(s)
_t={}
def T(s,px,color=INK,w='Bold',maxw=None,shadow=False):
    k=(s,px,color,w,maxw,shadow)
    if k not in _t:
        while maxw and tw(s,px,w)>maxw: px-=2
        im=Image.new('RGBA',(int(tw(s,px,w))+24,int(px*1.36)+16),(0,0,0,0)); d=ImageDraw.Draw(im)
        d.text((12,8),s,font=F(px,w),fill=color+(255,),stroke_width=3 if shadow else 0,stroke_fill=BG+(255,)); _t[k]=np.asarray(im)
    return _t[k]
def put(f,s,x,y,a=1.0):
    if a<=0.01: return
    x,y=int(round(x)),int(round(y)); h,w=s.shape[:2]; x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    q=s[y0-y:y1-y,x0-x:x1-x]; al=(q[...,3:].astype(np.uint16)*int(256*min(1,a)))>>8; r=f[y0:y1,x0:x1]
    r[:]=((r.astype(np.uint32)*(255-al)+q[...,:3].astype(np.uint32)*al)//255).astype(np.uint8)
def tx(f,x,y,s,px,color=INK,w='Bold',an='l',a=1.0,maxw=None,shadow=False):
    if a<=0.01: return
    q=T(s,px,color,w,maxw,shadow); ww=q.shape[1]-24
    put(f,q,(x if an=='l' else x-ww/2 if an=='c' else x-ww)-12,y-8,a)
def box(f,x0,y0,x1,y1,c=BG,a=1.0):
    if a<=0.01 or x1<=x0: return
    r=f[int(y0):int(y1),int(x0):int(x1)]; r[:]=cv2.addWeighted(r,1-a,np.full_like(r,c),a,0)
def ease(x): x=max(0.,min(1.,x)); return x*x*(3-2*x)
def out(x): x=max(0.,min(1.,x)); return 1-(1-x)**3
def won(v): return f'{int(round(v)):,}'
# ---- 사진
PY0,PY1=270,1130; PH_=PY1-PY0
_p={}
def photo(k):
    if k not in _p:
        im=cv2.cvtColor(cv2.imread(f'ph/{PH[k]}.jpg'),cv2.COLOR_BGR2RGB); h,w=im.shape[:2]; s=max(W/w,PH_/h); 
        big=cv2.resize(im,(math.ceil(w*s),math.ceil(h*s)),interpolation=cv2.INTER_LANCZOS4); 
        s2=max(W/w,H/h); bg=cv2.resize(im,(math.ceil(w*s2)//8,math.ceil(h*s2)//8)); bg=cv2.GaussianBlur(bg,(0,0),9); y=(bg.shape[0]-H//8)//2; x=(bg.shape[1]-W//8)//2
        bg=cv2.resize(bg[y:y+H//8,x:x+W//8],(W,H)); bg=cv2.convertScaleAbs(bg,alpha=0.34); _p[k]=(big,bg)
    return _p[k]
def photo_frame(k,p,dirn=1):
    big,bg=photo(k); f=bg.copy(); h,w=big.shape[:2]; z=1.0+0.07*p; 
    fx=(w-W/z)*(0.5+0.35*(p-0.5)*dirn) if w>W+30 else (w-W/z)/2; fy=(h-PH_/z)*(0.45+(0.35*(0.5-p) if h>PH_+30 else 0))
    M=np.float32([[z,0,-fx*z],[0,z,-fy*z]]); f[PY0:PY1]=cv2.warpAffine(big,M,(W,PH_),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return f
_s={}
SC_=json.load(open('sat/c.json')); LOGO=np.asarray(Image.open('sat/logo.png').convert('RGBA'))
def merc(lo,la,z): ws=512*2**z; return (lo+180)/360*ws,(1-math.log(math.tan(math.radians(la))+1/math.cos(math.radians(la)))/math.pi)/2*ws
def sat(k,key,z):
    if (k,z) not in _s:
        im=Image.open(f'sat/{k}_{z}.jpg').convert('RGB'); a=np.asarray(im).astype(np.float32); im=Image.fromarray(np.clip(255*(a/255)**0.95*1.0,0,255).astype(np.uint8)).convert('RGBA')
        lo,la=SC_[str(k)]; x0,y0=merc(lo,la,z); lay=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
        for ps in POLY[key]:
            q=[((merc(x/K,y,z)[0]-x0)*2+1080,(merc(x/K,y,z)[1]-y0)*2+1080) for x,y in ps]; d.polygon(q,fill=(214,176,100,70)); d.line(q+[q[0]],fill=(255,214,120,255),width=9,joint='curve')
        im.alpha_composite(lay); _s[(k,z)]=np.asarray(im.convert('RGB'))
    return _s[(k,z)]
def sat_frame(k,key,p,z0,z1):
    e=ease(p); z=z0+(z1+0.1-z0)*e; f=np.empty((H,W,3),np.uint8); f[:]=BG
    def view(src,zs):
        s=2**(z-zs)*0.5*1.02; s=max(s,PH_/2160,W/2160); M=np.float32([[s,0,W/2-1080*s],[0,s,PH_/2-1080*s]]); return cv2.warpAffine(src,M,(W,PH_),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a=view(sat(k,key,z0),z0); m=ease((e-0.55)/0.35)
    if m>0: a=cv2.addWeighted(a,1-m,view(sat(k,key,z1),z1),m,0)
    f[PY0:PY1]=a; q=LOGO[-60:,:250]; g=f[PY1-70:PY1-10,10:260]; g[:]=np.maximum(g,(q[...,:3]*(q[...,:3].min(2,keepdims=True)>200)).astype(np.uint8)); return f
VID={}
def vid(n,t0,t):
    if n not in VID:
        d=f'/tmp/broll/fr_{n}/'
        if not os.path.exists(d+'ok'): os.makedirs(d,exist_ok=True); subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/broll/{n}.mp4','-vf','fps=30,scale=1080:1920','-q:v','2',d+'%04d.jpg'],check=True); open(d+'ok','w').close()
        VID[n]=(d,len(os.listdir(d))-1)
    d,c=VID[n]; i=int((t0+t)*30)%(2*c-2); i=i if i<c else 2*c-2-i; return cv2.cvtColor(cv2.imread(d+f'{i+1:04d}.jpg'),cv2.COLOR_BGR2RGB)
def mark(f):
    a,b=tw('브',42,'ExtraBold'),tw('동산',42,'Regular'); x=CX-(a+b)/2; box(f,x-22,186,x+a+b+22,252,a=.72); tx(f,x,190,'브',42,INK,'ExtraBold'); tx(f,x+a,190,'동산',42,SOFT,'Regular')
def foot(f,lines):
    for i,s in enumerate(lines): tx(f,L_,1476+34*i,s,25,FAINT,'Medium',maxw=R_-L_)
S1='출처: 국세청 국세통계 4-2-15, 2025년 귀속 근로소득 연말정산'; S2='1인당 총급여(비과세 제외) · 사는 곳 기준 · 브동산 계산'
SEO={r:np.asarray(maps.seoul(360,360,r)) for r in range(1,11)}
def panel_map(f,r,t):
    box(f,30,PY0+20,390,PY0+380,a=.88); a=ease((t-.1)/.35); prev=SEO[r+1] if r<10 else SEO[10]
    put(f,prev,30,PY0+20,1 if r<10 else a)
    if r<10: put(f,SEO[r],30,PY0+20,a)
NARR={r:TOP[r-1] for r in range(1,11)}
SUBT={10:'서울 종로구',9:'서울 마포구',8:'서울 중구',7:'서울 성동구',6:'경기 성남시',5:'서울 송파구',4:'경기 과천시',3:'서울 용산구',2:'서울 강남구',1:'서울 서초구'}
TAG={6:'인구 50만 넘는 시 1위',4:'서울 밖 1위'}
def s_rank(S,t,d):
    r=S['r']; s=NARR[r]; top=r<=3; ts=1.25 if top else 0
    if t<ts: f=sat_frame(r,(s['sido'],s['name']),t/ts,9.2,11.6)
    else:
        f=photo_frame(r,(t-ts)/(d-ts),1 if r%2 else -1)
        if top and t<ts+.18: f=cv2.addWeighted(f,ease((t-ts)/.18),sat_frame(r,(s['sido'],s['name']),1,9.2,11.6),1-ease((t-ts)/.18),0)
    panel_map(f,r,t); box(f,0,PY1,W,1462,a=.93)
    n0=S['n0']; an=ease((t-n0+.05)/.22); 
    px=150 if top else 118; tx(f,L_,PY1+14,f'{r}',px,BR,'ExtraBold'); x=L_+tw(str(r),px,'ExtraBold')+6; tx(f,x,PY1+(98 if top else 76),'위',46,BR,'Bold'); x+=72
    if an<1: tx(f,x,PY1+40,'?',92,FAINT,'ExtraBold',a=1-an)
    tx(f,x,PY1+34,SUBT[r],78,INK,'ExtraBold',a=an,maxw=R_+110-x)
    p=out((t-S['v0'])/.75); v=s['avg']*p
    if p>0:
        tx(f,L_,PY1+(172 if top else 158),won(v),92 if not top else 100,BR if top else INK,'ExtraBold'); q=tw(won(v),92 if not top else 100,'ExtraBold'); tx(f,L_+q+12,PY1+(218 if top else 200),'만 원',42,SOFT,'Bold')
        if r in TAG:
            g=TAG[r]; ta=ease((t-S['v0']-.7)/.25); wq=tw(g,34,'Bold'); box(f,R_+100-wq-36,PY1+186,R_+100,PY1+240,c=BR,a=ta); tx(f,R_+82-wq,PY1+191,g,34,BG,'Bold',a=ta)
        full=R_+100-L_; y=PY1+300 if top else PY1+290; box(f,L_,y,L_+full,y+12,c=(48,48,52)); box(f,L_,y,L_+full*v/9411,y+12,c=BR); xn=L_+full*NAT/9411; box(f,xn-2,y-10,xn+2,y+22,c=INK)
    foot(f,[S1,(f'사진: {cred(r)}' if t>=ts else '위성사진 © Mapbox © Maxar © OpenStreetMap')+' · 흰 선 = 전국 평균 4,647만']); return f
def s_hook(S,t,d,still=False):
    f=vid('dusk',0.3,t); f=cv2.convertScaleAbs(f,alpha=.82); A=(lambda q:1.) if still else (lambda q:ease((t-q)/.25))
    box(f,0,640,W,1130,a=.62); tx(f,CX,668,'직장인 연봉이',88,INK,'ExtraBold','c',A(-.2)); tx(f,CX,782,'가장 높은 동네는?',118,BR,'ExtraBold','c',A(.15),maxw=930)
    tx(f,CX,946,'1위  ?,???만 원',72,INK,'ExtraBold','c',A(.5)); tx(f,CX,1054,'전국 229개 시·군·구 · 2025년 최신',36,SOFT,'Bold','c',A(.7))
    box(f,0,1462,W,1552,a=.6); foot(f,[S1,'영상: Pexels(서울, 자료 화면)']); return f
BIG=np.asarray(maps.seoul(1000,848,1,ss=2,big=True))
def s_sum(S,t,d):
    f=np.empty((H,W,3),np.uint8); f[:]=BG; tx(f,CX,280,'톱 10, 전부 서울·경기',66,INK,'ExtraBold','c',ease(t/.2)); 
    m=BIG[:, 200:]; put(f,cv2.resize(BIG,(620,526),interpolation=cv2.INTER_AREA),460,400,ease(t/.3))
    for i,s in enumerate(TOP):
        a=ease((t-.05-.04*i)/.2); y=400+i*88; tx(f,L_,y,f'{i+1}',44,BR,'ExtraBold',a=a); tx(f,L_+64,y,s['name'],44,BR if i<3 else INK,'Bold',a=a); tx(f,L_+390 if i>4 else L_+390,y+0,won(s['avg']),44,BR if i<3 else INK,'ExtraBold','r',a=a)
    a=ease((t-.3)/.25); tx(f,R_+90,960,'단위: 만 원',30,FAINT,'Medium','r',a); tx(f,CX,1310,'그런데 이건 ‘사는 곳’ 기준',64,BR,'ExtraBold','c',ease((t-.25)/.25)); foot(f,[S1,S2]); return f
WORK=[('경기 이천시',8399.7,1),('경기 수원시',7240.6,2),('인천 동구',6994.1,3),('울산 북구',6918.51,4),('서울 영등포구',6438.0,5),('서울 서초구',5678.0,10)]
def s_twist(S,t,d):
    if t<S['v0']+1.0 and t>=S['v0']-.55: f=sat_frame('이천',('경기','이천시'),(t-S['v0']+.55)/1.55,8.2,10.2); src='위성사진 © Mapbox © Maxar © OpenStreetMap'
    elif t<S['v0']-.55: f=vid('sub2',0.5,t); f=cv2.resize(cv2.GaussianBlur(cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA),(0,0),2.6),(W,H)); f=cv2.convertScaleAbs(f,alpha=.72); box(f,0,1462,W,1552,a=.7); src='영상: Pexels(서울, 자료 화면)'
    else: f=photo_frame('이천',(t-S['v0'])/(d-S['v0'])); src=f'사진: {cred("이천")}'
    box(f,0,264,W,372,a=.85); tx(f,CX,280,'‘회사가 있는 곳’으로 바꾸면?',62,INK,'ExtraBold','c',ease(t/.2),maxw=960)
    ba=ease((t-S['v0']-.55)/.25); box(f,0,820,W,1462,a=.93*max(ba,0)); box(f,0,820,W,940,a=.93*ease((t-S['v0'])/.2)*(1-ba)); y=846
    for i,(n,v,r) in enumerate(WORK):
        t0=S['v0'] if i==0 else S['v0']+.9+.12*i if i<5 else S['v1']; a=ease((t-t0)/.25); p=out((t-t0)/.6); yy=y+i*92+(14 if i==5 else 0); c=BR if i==0 else (232,120,96) if i==5 else INK
        if a<=0: continue
        tx(f,L_,yy,f'{r}위',44,c,'ExtraBold',a=a); tx(f,L_+118,yy,n,44,c,'Bold',a=a); box(f,L_+410,yy+18,L_+410+(R_+100-L_-410-170)*v*p/8400,yy+42,c=c,a=a); tx(f,R_+100,yy,won(v),44,c,'ExtraBold','r',a=a)
    foot(f,['출처: 국세청 국세통계 4-2-14(원천징수지), 2025년 귀속 · 1인당 총급여, 만 원',src]); return f
NM=[np.asarray(maps.national(720,1020,upto=u)) for u in range(-1,7)]
def s_end(S,t,d):
    lp=ease((t-(d-.7))/.6); f=np.empty((H,W,3),np.uint8); f[:]=BG; g=min(6.999,max(0,(t-.1)/.16)); i=int(g); q=NM[min(7,i)]; x0,y0=150,300; put(f,q,x0,y0,1); 
    if i<7: put(f,NM[i+1],x0,y0,g-i)
    box(f,0,264,560,440,a=.0); tx(f,L_,272,'우리 동네는',66,INK,'ExtraBold'); tx(f,L_,352,'무슨 색?',92,BR,'ExtraBold')
    for j,(lo,lab,c) in enumerate(maps.BINS):
        y=968+j*46; a=ease((t-.3-.05*j)/.2); box(f,R_-130,y+6,R_-94,y+36,c=c,a=a); tx(f,R_-80,y,lab,30,SOFT,'Bold',a=a)
    a=ease((t-S['c0'])/.25); box(f,0,1340,W,1438,c=BR,a=a); tx(f,W/2-20,1356,'댓글에 동네 이름을 남겨 주세요',54,BG,'ExtraBold','c',a); foot(f,[S1,S2])
    if lp>0: h=s_hook(None,0,1,True); mark(h); f=cv2.addWeighted(f,1-lp,h,lp,0)
    return f
def wl(k):
    with wave.open(f'tts/{k}.wav') as w: return w.getnframes()/44100
SC=[dict(id='hook',fn=s_hook,lead=.1,tail=.35)]
for r in range(10,0,-1): SC.append(dict(id=str(r),r=r,fn=s_rank,lead=.12 if r>3 else .35,tail=.3 if r>3 else .75))
SC+=[dict(id='sum',fn=s_sum,lead=.9,tail=.35),dict(id='twist',fn=s_twist,lead=.12,tail=.6),dict(id='end',fn=s_end,lead=.35,tail=1.5)]
T0=0
for S in SC:
    n=wl(S['id']); S['nar']=n; S['d']=S['lead']+n+S['tail']; S['t0']=T0; T0+=S['d']
    if 'r' in S: S['n0']=S['lead']+{10:.75,9:.62,8:.6,7:.62,6:.62,5:.6,4:.65,3:.62,2:.65,1:.75}[S['r']]; S['v0']=S['n0']+(.75 if S['r']>1 else .95)
    if S['id']=='twist': S['v0']=S['lead']+2.75; S['v1']=S['lead']+5.2
    if S['id']=='end': S['c0']=S['lead']+1.75
DUR=T0
def frame(t):
    i=next((i for i,S in enumerate(SC) if t<S['t0']+S['d']),len(SC)-1); S=SC[i]; u=t-S['t0']; f=S['fn'](S,u,S['d']); mark(f)
    if i and u<.12: f=cv2.convertScaleAbs(f,alpha=.35+.65*u/.12)
    return f
def audio(path):
    import audio_orig,sfx; SR=44100; n=int(DUR*SR)+SR; st=[S['t0'] for S in SC]; hits=[S['t0']+S['n0'] for S in SC if S.get('r',9)<=3]+[SC[12]['t0']+SC[12]['v0']]
    audio_orig.make_audio('out/_m.wav',DUR+1,RISE=tuple(st[1:]),BOOM=tuple((x,.6) for x in hits))
    rd=lambda p:np.frombuffer(wave.open(p).readframes(10**9),np.int16).astype(np.float32)/32768
    m=rd('out/_m.wav').reshape(-1,2); mus=np.zeros((n,2)); q=min(n,len(m)); mus[:q]=m[:q]; nar=np.zeros(n)
    for S in SC: x=rd(f"tts/{S['id']}.wav"); i=int((S['t0']+S['lead'])*SR); nar[i:i+len(x)]+=x
    nar*=.85/np.abs(nar).max(); env=np.convolve(np.abs(nar),np.ones(11025)/11025,'same'); o=mus*.16*(1-.55*np.clip(env/.08,0,1))[:,None]+nar[:,None]
    lib=dict(w=sfx.whoosh(),k=sfx.tick(),l=sfx.lowhit(),s=sfx.shimmer(),p=sfx.ping()); ev=[(s-.2,'w',.13) for s in st[1:]]+[(S['t0']+S['v0'],'k',.16) for S in SC if S.get('r',0)>3]+[(x,'l',.3) for x in hits]+[(SC[12]['t0']+SC[12]['v1'],'p',.2),(DUR-1.6,'s',.2)]
    for t,k,g in ev:
        i=int(max(0,t)*SR); x=lib[k]*g; q=min(len(x),n-i); o[i:i+q]+=x[:q,None]
    o=o[:int(DUR*SR)]; o[-13230:]*=np.linspace(1,0,13230)[:,None]; o=np.tanh(o*1.05); o*=.89/np.abs(o).max()
    with wave.open(path,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype(np.int16).tobytes())
if __name__=='__main__':
    print(round(DUR,2),[(S['id'],round(S['t0'],1)) for S in SC])
    if sys.argv[1]=='st':
        for t in map(float,sys.argv[2:]): cv2.imwrite(f'out/s_{t:05.1f}.png',cv2.cvtColor(frame(t),cv2.COLOR_RGB2BGR))
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','out/_v.mp4'],stdin=subprocess.PIPE)
        for i in range(int(DUR*FPS)): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); assert p.wait()==0; audio('out/_a.wav')
        subprocess.run(['ffmpeg','-y','-v','error','-i','out/_v.mp4','-i','out/_a.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','out/salary-top10.mp4'],check=True)
        h=s_hook(None,0,1,True); mark(h); cv2.imwrite('out/salary-top10-thumbnail.png',cv2.cvtColor(h,cv2.COLOR_RGB2BGR))
