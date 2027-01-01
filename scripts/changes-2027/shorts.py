import json,subprocess,os,sys,base64,shutil
D=json.load(open('tts/dur.json')); O=['hook','rent','home','first','pay','baby','loss','sub','end']
BG=dict(hook=('sun',3.5,1.45,.5,.25),rent=('night',0,1,.5,.42),home=('lotte',2,2,.62,.42),first=('keys',0,1,.5,.5),pay=('metro',0,1,.5,.55),baby=('baby',0,1,.5,.42),loss=('bus',0,1,.5,.45),sub=('dusk',3,2,.3,.45),end=('river',1,2,.55,.5))
SUB=dict(hook=[(0,'2027년, 바뀌는 제도가 350가지예요'),(4.1,'내 돈과 집에 관련된 것만/골랐어요')],rent=[(0,'월세 사는 분, 세액공제 한도가/1,400만 원으로 늘어요'),(4.2,'청년이 월세 120만 원을 내면'),(6.3,'최대 238만 원을 돌려받아요')],home=[(0,'집 한 채에 직접 사는 분은'),(1.6,'종부세 공제가 14억 원이 돼요'),(4.35,'안 살면 12억, 그대로예요')],first=[(0,'마흔 전에 첫 집을 사면'),(1.5,'취득세를 최대 300만 원까지/깎아 줘요')],pay=[(0,'최저시급은 10,700원'),(2.25,'한 달이면 약 8만 원 올라요'),(4.9,'그런데 국민연금도/10%로 올라요')],baby=[(0,'혼인신고를 하면/부부에게 100만 원을 줘요'),(3.6,'7월부터는 아이를 낳으면'),(5.3,'첫째도 1,000만 원부터 받아요')],loss=[(0,'사라지는 것도 있어요'),(2.2,'대중교통비 40% 공제'),(4.35,'올해 쓴 돈부터는 없어요')],sub=[(0,'서른 넘은 자녀를 넣어/청약하는 분은'),(2.0,'11월 25일을 꼭 기억하세요'),(4.85,'같이 산 기간이/3년으로 늘어요')],end=[(0,'나는 몇 개나 해당되나요?'),(2.45,'댓글로 알려 주세요')])
T={};t=0
for i,k in enumerate(O):
    d=D[k]+.22+(1.0 if k=='end' else 0); d=round(d*30)/30; T[k]=dict(t0=round(t,4),d=d,sub=SUB[k],dk=BG[k][4],cr='영상 Pexels · 자료 재정경제부 등' if k!='end' else '영상 Pexels · 2027.1.1 기준, 예정 항목은 바뀔 수 있어요'); t+=d
DUR=t; NF=round(DUR*30); json.dump(dict(T=T,DUR=DUR),open('sh.json','w'),ensure_ascii=False)
if sys.argv[1]=='bg':
    shutil.rmtree('bg',ignore_errors=True)
    for k in O:
        os.makedirs('bg/'+k); f,ss,sp,cx,_=BG[k]
        subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f'clip/{f}.mp4','-t',str(T[k]['d']+.1),'-vf',f"setpts=PTS/{sp},fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*{cx}:0,tpad=stop_mode=clone:stop_duration=6",'-t',str(T[k]['d']+.1),'-q:v','3',f'bg/{k}/%04d.jpg'],check=True); print(k,len(os.listdir('bg/'+k)),round(T[k]['d']*30))
    print(DUR,NF); sys.exit()
from playwright.sync_api import sync_playwright
for k in T: T[k]['n']=len(os.listdir('bg/'+k))
L=[round(float(x)*30) for x in sys.argv[2:]] if sys.argv[1]=='st' else [n for n in range(NF) if n%int(sys.argv[3])==int(sys.argv[2]) and not os.path.exists(f'fr/{n:05d}.jpg')]
os.makedirs('fr',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files','--disable-web-security']); g=b.new_page(); g.goto('file:///home/claude/work/new27/sh.html'); g.evaluate("Promise.all(['800','600','400'].map(w=>document.fonts.load(w+' 40px P','가나 1')))"); g.evaluate('x=>{T=x.T;DUR=x.DUR}',dict(T=T,DUR=DUR))
    for n in L:
        x=g.evaluate('n=>frame(n)',n); open(f'/tmp/s_{n:05d}.jpg' if sys.argv[1]=='st' else f'fr/{n:05d}.jpg','wb').write(base64.b64decode(x.split(',')[1]))
    b.close()
