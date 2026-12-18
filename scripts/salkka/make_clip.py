import base64, json, subprocess, numpy as np, wave, sys
from playwright.sync_api import sync_playwright
I='/home/claude/salkka/amh9002/img/'
b=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(I+f,'rb').read()).decode()
BR='#C8A45C'
css=f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;font-family:'Noto Sans CJK KR',sans-serif;word-break:keep-all;overflow:hidden;position:relative;background:#111;color:#fff}}
.c{{position:absolute;left:0;right:0;text-align:center}}.hd{{top:90px;font-size:44px;font-weight:300}}.hd b{{font-weight:900}}
.pill{{display:inline-block;font-size:42px;font-weight:700;color:#111;background:{BR};padding:10px 32px;border-radius:999px}}
.ph{{position:absolute;left:110px;right:110px;border-radius:24px;background-size:cover;background-position:center}}
.bl{{font-size:50px;font-weight:700;margin:26px 0 12px;text-align:left}}.bw{{position:relative;height:56px;background:#2a2a2a;border-radius:8px}}
.bf{{height:100%;border-radius:8px}}.bn{{position:absolute;right:16px;top:0;line-height:56px;font-size:44px;font-weight:900}}.bn small{{font-size:30px;color:#999;font-weight:400}}
.foot{{bottom:250px;font-size:28px;color:#999}}"""
HD='<div class="c hd"><b>브</b>동산 · 살까말까</div>'
def bars(items,col): return ''.join(f'<div class=bl>{t}</div><div class=bw><div class=bf style="width:{n/20*100}%;background:{col}"></div><span class=bn>{n}<small>/20</small></span></div>' for t,n in items)
S=[]
S.append(f"""{HD}<div class=c style="top:220px"><span class=pill>에어메이드 가습기 9002</span></div>
<div class=c style="top:330px;font-size:120px;font-weight:900;line-height:1.18">리뷰 <span style="color:{BR};font-size:200px;vertical-align:-14px">20</span>개<br>장단점 요약</div>
<div class=c style="top:800px"><span style="font-size:60px;font-weight:700;color:#777;text-decoration:line-through">27.9만 원</span><span style="font-size:60px;color:#777;margin:0 18px">→</span><span style="font-size:110px;font-weight:900">14만 원대</span></div>
<div class=ph style="top:990px;bottom:330px;left:150px;right:150px;background-image:url({b('p1_제품.jpg')});background-position:55% 50%"></div>
<div class="c foot">12/18 기준 · 변동 가능 · 쇼핑커넥트 수수료 · 직접 사용 아님</div>""")
S.append(f"""{HD}<div class=c style="top:230px;font-size:64px;font-weight:700;color:#aaa">구매자 리뷰 20개로 본 판정은</div>
<div class=c style="top:340px"><span style="display:inline-block;font-size:110px;font-weight:900;background:#fff;color:#111;padding:20px 64px;border-radius:999px">따져 보고 사요</span></div>
<div class=c style="top:560px;font-size:58px;font-weight:700;line-height:1.45;padding:0 90px">거실 한 대로 넉넉해요<br><span style="color:{BR}">다만 9L 통은 무겁고<br>바퀴는 따로 사야 해요</span></div>
<div class=ph style="top:900px;bottom:330px;background-image:url({b('p12_제품단독.jpg')});background-size:contain;background-repeat:no-repeat;background-color:#fff"></div>""")
S.append(f"""{HD}<div class=c style="top:220px;font-size:96px;font-weight:900">스펙 3줄</div>
<div style="position:absolute;top:380px;left:110px;right:110px;font-size:58px;font-weight:700;line-height:1.75">
<div><span style="color:{BR}">●</span> 물통 9L 대용량</div><div><span style="color:{BR}">●</span> 시간당 최대 500mL</div><div><span style="color:{BR}">●</span> 10평 안팎 거실까지</div></div>
<div class=ph style="top:860px;bottom:330px;background-image:url({b('p7_9L물통.jpg')})"></div>
<div class="c foot">공식몰 스펙표 · 한국소비자원 시험(2025.10)</div>""")
S.append(f"""{HD}<div class=c style="top:220px;font-size:96px;font-weight:900">좋았던 점</div>
<div style="position:absolute;top:360px;left:110px;right:110px">{bars([('디자인이 깔끔해요',9),('분리해서 씻기 쉬워요',7),('가습량이 넉넉해요',6)],BR)}</div>
<div class=ph style="top:1010px;bottom:330px;background-image:url({b('p4_분리구조.jpg')})"></div>""")
S.append(f"""{HD}<div class=c style="top:220px;font-size:96px;font-weight:900">아쉬운 점</div>
<div style="position:absolute;top:360px;left:110px;right:110px">{bars([('에러(E3·E5)로 꺼짐',4),('물 채우면 무겁고 바퀴 별매',3),('처음 분리할 때 헷갈림',2)],'#8a8a8a')}</div>
<div class=ph style="top:1010px;bottom:330px;background-image:url({b('p2_구성품.jpg')})"></div>""")
S.append(f"""<div style="position:absolute;inset:0;background:#fff"></div><div class="c hd" style="color:#111"><b>브</b>동산 · 살까말까</div>
<div class=c style="top:230px;font-size:96px;font-weight:900;color:#111">가격은 지금</div>
<div class=c style="top:400px;font-size:64px;font-weight:700;color:#999;text-decoration:line-through">정가 279,000원</div>
<div class=c style="top:500px;font-size:64px;font-weight:700;color:#111">할인가 159,000원</div>
<div class=c style="top:620px;font-size:52px;font-weight:700;color:#666">쿠폰까지 받으면</div>
<div class=c style="top:700px;font-size:150px;font-weight:900;color:#111">147,870원</div>
<div class=c style="top:900px"><span class=pill style="font-size:48px">홀리데이+세일 12/24까지</span></div>
<div class=c style="top:1010px;font-size:44px;color:#555">선착순 쿠폰 매일 0시 · 10시 · 18시</div>
<div class=ph style="top:1110px;bottom:330px;left:300px;right:300px;background-image:url({b('p12_제품단독.jpg')});background-size:contain;background-repeat:no-repeat"></div>
<div class="c foot" style="color:#888">네이버 쇼핑 12/18 기준 · 변동될 수 있어요</div>""")
S.append(f"""{HD}<div class=c style="top:240px;font-size:84px;font-weight:900;line-height:1.35">리뷰 20개<br>자세한 정리는<br><span style="color:{BR}">블로그에서</span></div>
<div class=c style="top:640px;font-size:52px;font-weight:700;color:#ccc">상품은 아래 링크에 있어요</div>
<div class=ph style="top:780px;bottom:330px;background-image:url({b('p5_무드등.jpg')})"></div>
<div class="c foot">서당댁 · 살까말까 No.1</div>""")
DUR=[3.0,3.6,3.4,3.6,3.6,4.0,3.4]
with sync_playwright() as p:
  br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
  for i,h in enumerate(S):
    pg.set_content(f'<html><head><meta charset=utf-8><style>{css}</style></head><body>{h}</body></html>');pg.screenshot(path=f'sc/{i}.png')
  br.close()
# music: soft warm chords + plucks, ~100bpm
sr=44100;T=sum(DUR)-0.4*(len(DUR)-1)+0.2;n=int(sr*T);t=np.arange(n)/sr
ch=[[261.63,329.63,392.0],[196.0,246.94,293.66],[220.0,261.63,329.63],[174.61,220.0,261.63]]
bar=2.4;out=np.zeros(n)
for k in range(int(T/bar)+1):
  s=int(k*bar*sr);c=ch[k%4];L=min(n-s,int(bar*sr))
  if L<=0:break
  tt=np.arange(L)/sr;env=np.minimum(1,tt/0.4)*np.exp(-tt*0.35)
  for f in c: out[s:s+L]+=0.10*env*(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt))
  for j in range(4):
    ps=s+int(j*bar/4*sr);PL=min(n-ps,int(0.5*sr))
    if PL<=0:continue
    pt=np.arange(PL)/sr;f=c[j%3]*2
    out[ps:ps+PL]+=0.08*np.exp(-pt*7)*np.sin(2*np.pi*f*pt)
fade=np.minimum(1,np.minimum(t/0.8,(T-t)/1.2));out*=fade;out/=np.abs(out).max()*1.6
w=wave.open('music.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
# video with slow zoom + crossfades
inp=[];fl=[]
for i,d in enumerate(DUR):
  inp+=['-loop','1','-t',str(d),'-i',f'sc/{i}.png']
  fr=int(d*30)
  fl.append(f"[{i}:v]scale=1188:2112,zoompan=z='1+0.04*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps=30,format=yuv420p[v{i}]")
prev='v0';off=0
for i in range(1,len(DUR)):
  off+=DUR[i-1]-0.4
  fl.append(f"[{prev}][v{i}]xfade=transition=fade:duration=0.4:offset={off:.2f}[x{i}]");prev=f'x{i}'
cmd=['ffmpeg','-y','-loglevel','error']+inp+['-i','music.wav','-filter_complex',';'.join(fl),'-map',f'[{prev}]','-map',f'{len(DUR)}:a','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','salkka-001_clip.mp4']
subprocess.run(cmd,check=True)
