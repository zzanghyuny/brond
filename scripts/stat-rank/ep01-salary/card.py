import sys, os; sys.path.insert(0,'/home/claude/brond/scripts/cardnews'); sys.path.insert(0,'.')
from cardkit import *; from data import *; import maps
from PIL import Image, ImageDraw
OUT='out/카드뉴스/'; os.makedirs(OUT,exist_ok=True); N=7; LAB='통계 랭킹 · 직장인 연봉'
def won(v): return f'{round(v):,}'
def cover():
    im=fit('/tmp/broll/fr_dusk/0060.jpg',W,H,.5,.35); band(im,0,100,.55); band(im,730,H,.9); d=ImageDraw.Draw(im); chrome(im,d,1,N,'',credit='사진: Pexels(서울, 자료 화면)')
    d.text((M,786),'1위 맞혀 보세요',font=font('b',40),fill=C['brass'],anchor='lt'); y=text(d,(M,850),'직장인 연봉이\n가장 높은 동네는?',font('xb',104),C['ink'],lh=1.16)
    text(d,(M,y+22),'전국 229개 시·군·구 · 2025년 귀속 최신 통계',font('m',38),C['ink_soft']); return im
def lst():
    im,d=new(); chrome(im,d,2,N,LAB,credit='단위: 만 원'); y=text(d,(M,130),'10위부터 4위까지',font('xb',66),C['ink'])
    text(d,(M,222),'1인당 총급여 · 사는 곳 기준',font('m',32),C['ink_soft']); y=310
    for s in TOP[:2:-1]:
        d.text((M,y),str(s['rank']),font=font('xb',56),fill=C['brass'],anchor='lt'); d.text((M+92,y+4),f"{s['sido']} {s['name']}",font=font('b',48),fill=C['ink'],anchor='lt'); d.text((W-M,y),won(s['avg']),font=font('xb',56),fill=C['ink'],anchor='rt')
        x1=M+92+(W-2*M-92)*s['avg']/9411; d.rectangle((M+92,y+76,W-M,y+84),fill=C['hair']); d.rectangle((M+92,y+76,x1,y+84),fill=C['brass']); y+=126
    d.text((M,y+4),'전국 평균은 4,647만 원',font=font('sb',32),fill=C['ink_soft'],anchor='lt'); return im
LINE={3:'직장인 9만 3천 명의 평균입니다.\n1년 전보다 262만 원 올랐습니다.',2:'직장인 24만 명의 평균입니다.\n1위와 100만 원 차이입니다.',1:'직장인 18만 2천 명의 평균입니다.\n전국 평균의 2배가 넘고, 1년 전에도 1위였습니다.'}
def rank(r,p):
    s=TOP[r-1]; im,d=new(); im.paste(fit(f'ph/{PH[r]}.jpg',W,740),(0,0)); band(im,0,100,.6); d=ImageDraw.Draw(im); chrome(im,d,p,N,'',credit='사진: '+cred(r)); m=maps.seoul(270,270,r); im.paste(Image.new('RGB',(290,290),C['paper']),(W-M-290,430)); im.paste(m,(W-M-280,440),m)
    d.text((M,790),f'{r}위',font=font('xb',64),fill=C['brass'],anchor='lt'); d.text((M+130,790),f"{s['sido']} {s['name']}",font=font('xb',64),fill=C['ink'],anchor='lt'); f=font('xb',150); d.text((M,890),won(s['avg']),font=f,fill=C['brass'],anchor='lt'); d.text((M+d.textlength(won(s['avg']),font=f)+18,962),'만 원',font=font('b',52),fill=C['ink_soft'],anchor='lt'); text(d,(M,1070),LINE[r],font('m',38),C['ink_soft'],lh=1.5); return im
WORK=[('경기 이천시',8400,1),('경기 수원시',7241,2),('인천 동구',6994,3),('울산 북구',6919,4),('서울 영등포구',6438,5),('서울 서초구',5678,10)]
def twist():
    im,d=new(); chrome(im,d,6,N,LAB,credit='단위: 만 원'); d.text((M,130),'반전',font=font('b',34),fill=C['brass'],anchor='lt'); text(d,(M,182),'회사가 있는 곳으로\n바꾸면 1위는 이천',font('xb',78),C['ink'],lh=1.2); y=440
    for n,v,r in WORK:
        if r==10: y+=34
        c='#E87860' if r==10 else C['brass'] if r==1 else C['ink']; d.text((M,y),f'{r}위',font=font('xb',42),fill=c,anchor='lt'); d.text((M+120,y),n,font=font('b',42),fill=c,anchor='lt'); d.rectangle((M+420,y+12,M+420+360*v/8400,y+34),fill=c); d.text((W-M,y),won(v),font=font('xb',42),fill=c,anchor='rt'); y+=88
    hline(d,y+20); text(d,(M,y+50),'앞 순위는 ‘사는 곳’, 이 순위는 ‘회사가 세금을 신고한 곳’ 기준입니다. 많이 버는 회사가 있는 동네와 많이 버는 사람이 사는 동네는 달랐습니다.',font('m',34),C['ink_soft'],maxw=W-2*M,lh=1.5); return im
def last():
    im,d=new(); chrome(im,d,7,N,LAB); m=maps.national(700,1000); im.paste(m,(330,200),m); d.text((M,124),'우리 동네는',font=font('xb',62),fill=C['ink'],anchor='lt'); d.text((M,196),'무슨 색?',font=font('xb',96),fill=C['brass'],anchor='lt'); y=700
    for _,lab,c in maps.BINS: d.rectangle((M,y,M+36,y+30),fill=c); d.text((M+50,y+15),lab,font=font('sb',28),fill=C['ink_soft'],anchor='lm'); y+=44
    d.text((M,1040),'댓글에 동네 이름을\n남겨 주세요',font=font('xb',42),fill=C['ink'],spacing=12)
    text(d,(M,1180),'출처: 국세청 국세통계 4-2-14·4-2-15(2025년 귀속 근로소득 연말정산). 1인당 총급여 = 총급여 금액 ÷ 인원, 비과세 제외, 브동산 계산. 경계는 통계청 2018년 자료.',font('r',23),C['faint'],maxw=W-2*M,lh=1.45); return im
for i,im in enumerate([cover(),lst(),rank(3,3),rank(2,4),rank(1,5),twist(),last()],1): im.save(OUT+f'{i:02d}.png')
