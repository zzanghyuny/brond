from playwright.sync_api import sync_playwright
H='''<meta charset=utf-8><style>@font-face{font-family:P;src:url(file:///tmp/fonts/Pretendard-ExtraBold.otf);font-weight:800}@font-face{font-family:P;src:url(file:///tmp/fonts/Pretendard-Regular.otf);font-weight:400}*{margin:0}body{width:1080px;height:1920px;background:#050507;font-family:P;font-weight:800;color:#F8F5EE;text-align:center;letter-spacing:-.045em;position:relative}div{position:absolute;left:0;width:1080px}</style>
<div style="top:600px;height:760px;background:url(ph/서울일출_20.jpg) 48% center/cover"></div><div style="top:590px;height:780px;background:linear-gradient(#050507 0,#05050700 22%,#05050700 72%,#050507 100%)"></div>
<div style="top:110px;font-size:58px">브<span style="font-weight:400">동산</span></div><div style="top:215px;font-size:64px;color:#E2C27C">내 돈과 집에 관련된 것만</div><div style="top:300px;font-size:300px;line-height:1;color:#FFD27A">2027</div><div style="top:1290px;font-size:150px;line-height:1.16">새해부터<br>달라지는 것</div><div style="top:1665px;font-size:62px;color:#E2C27C;letter-spacing:-.03em">월세 · 종부세 · 월급 · 청약</div>'''
open('th.html','w').write(H)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport=dict(width=1080,height=1920)); g.goto('file:///home/claude/work/new27/th.html'); g.wait_for_timeout(600); g.screenshot(path='/mnt/user-data/outputs/new2027/02_쇼츠-썸네일.png'); b.close()
