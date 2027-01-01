import os,base64
from playwright.sync_api import sync_playwright
b64=lambda p:'data:image/jpeg;base64,'+base64.b64encode(open(p,'rb').read()).decode()
CSS='''@font-face{font-family:P;src:url(file:///tmp/fonts/Pretendard-%s.otf);font-weight:%d}'''
F=''.join(CSS%x for x in(('Regular',400),('Medium',500),('SemiBold',600),('Bold',700),('ExtraBold',800)))
F+='''*{box-sizing:border-box;margin:0;padding:0;word-break:keep-all}body{font-family:P;width:1080px;height:1350px;background:#0a0a0b;color:#F4F1EA;position:relative;overflow:hidden;letter-spacing:-.02em}
.ph{position:absolute;left:0;top:0;width:1080px;background-size:cover}.sh{position:absolute;left:0;top:0;width:1080px;height:1350px}
.pg{position:absolute;right:56px;top:48px;font-size:28px;font-weight:600;color:#F4F1EA;opacity:.85}.ft{position:absolute;left:64px;right:64px;bottom:42px;display:flex;justify-content:space-between;align-items:flex-end;font-size:21px;color:#96948E}.wm{font-size:34px;color:#F4F1EA}.wm b{font-weight:800}.wm span{font-weight:400}
.hd{position:absolute;left:64px;top:140px;right:64px}.k{display:inline-block;font-size:30px;font-weight:700;color:#0a0a0b;background:#C8A45C;padding:9px 20px;border-radius:8px;margin-bottom:22px}h1{text-shadow:0 2px 18px #000a;font-size:66px;line-height:1.24;font-weight:800;letter-spacing:-.035em}
.rows{position:absolute;left:64px;right:64px;top:396px;bottom:118px;display:flex;flex-direction:column;justify-content:space-between;gap:16px}
.r{flex:1;min-height:0;background:rgba(24,24,27,.94);border:1px solid #2f2f33;border-radius:22px;padding:12px 32px;display:flex;flex-direction:column;justify-content:center}
.t{display:flex;justify-content:space-between;align-items:center;font-size:33px;font-weight:700}.d{font-size:25px;font-weight:600;color:#D9BC7E}
.v{display:flex;align-items:baseline;gap:20px;margin-top:0;font-size:34px;color:#96948E;font-weight:500}.v b{font-size:54px;font-weight:800;color:#FFD27A;letter-spacing:-.03em}.v i{font-style:normal;color:#C8A45C;font-size:36px}.n{font-size:25px;line-height:1.4;color:#B9B5AC;margin-top:2px}.red b{color:#FF9C86}
.g{position:absolute;left:64px;right:64px;top:430px;bottom:120px;display:grid;grid-template-columns:1fr 1fr;gap:20px}.g .r{padding:26px 30px;justify-content:space-between}.g .w{font-size:30px;color:#D9BC7E;font-weight:700}.g .b{font-size:62px;font-weight:800;color:#FFD27A;line-height:1.1;letter-spacing:-.04em}.g .s{font-size:27px;line-height:1.38;color:#E4E0D6}
.c{display:flex;gap:28px;align-items:center;flex:1;border-bottom:1px solid #2f2f33;}.c .m{width:128px;font-size:40px;font-weight:800;color:#FFD27A}.c .x{font-size:29px;line-height:1.42;color:#F4F1EA}'''
N=10
def page(i,body,cr,ph=None,h=560,pos='center',sh='linear-gradient(#0a0a0b66 0,#0a0a0baa 260px,#0a0a0b 560px)'):
    a=f'<div class="ph" style="height:{h}px;background-image:url({b64(ph)});background-position:{pos}"></div><div class="sh" style="background:{sh}"></div>' if ph else ''
    p=f'<div class="pg">{i}/{N}</div>' if PAGED else ''
    return f'<meta charset=utf-8><style>{F}</style>{a}{p}{body}<div class="ft"><div class="wm"><b>브</b><span>동산</span></div><div>{cr}</div></div>'
hd=lambda k,t:f'<div class="hd"><div class="k">{k}</div><h1>{t}</h1></div>'
def r(t,d,a,b,n='',red=0): return f'<div class="r"><div class="t"><span>{t}</span><span class="d">{d}</span></div><div class="v{" red" if red else ""}">{f"{a} <i>→</i> " if a else ""}<b>{b}</b></div>{f"<div class=n>{n}</div>" if n else ""}</div>'
rows=lambda *x:'<div class="rows">'+''.join(x)+'</div>'
K=lambda b:'사진 한국관광공사 '+b
def cards():
    L=[]
    L.append(page(1,'<div style="position:absolute;left:64px;right:64px;bottom:150px"><div style="font-size:250px;font-weight:800;line-height:1;color:#FFD27A;letter-spacing:-.05em">2027</div><div style="font-size:98px;font-weight:800;line-height:1.2;letter-spacing:-.04em;margin-top:14px">새해부터<br>달라지는 것 총정리</div><div style="font-size:38px;font-weight:600;color:#E4E0D6;margin-top:26px">집 · 월급 · 육아 · 노후, 꼭 볼 것만 골랐어요</div></div>',K('송승욱'),'ph/서울일출_20.jpg',1350,'42% center','linear-gradient(#0a0a0b33 0,#0a0a0b00 300px,#0a0a0bcc 760px,#0a0a0b 1180px)'))
    g=lambda w,b,s:f'<div class="r"><div class="w">{w}</div><div class="b">{b}</div><div class="s">{s}</div></div>'
    L.append(page(2,hd('한눈에 보기','나는 뭐가 달라질까?')+'<div class="g">'+g('월세 사는 분','1,400만 원','세액공제 받는 월세 한도<br>작년까지 1,000만 원')+g('집 한 채에 사는 분','14억 원','종부세 기본공제<br>작년까지 12억 원')+g('첫 집 사는 40세 미만','300만 원','취득세 최대 감면<br>작년까지 200만 원')+g('일하는 분','10,700원','최저 시급<br>작년 10,320원')+g('결혼하는 분','100만 원','혼인지원금(부부 합계)<br>소득을 따지지 않아요')+g('아이 낳는 가정','1,000만 원~','7월부터 아이맞이지원금<br>최대 2,000만 원')+'</div>','자료 재정경제부 책자 등(2027.1.1) · '+K('고요한'),'ph/서울야경_2.jpg'))
    L.append(page(3,hd('집이 있다면','직접 살면 세금이 줄어요')+rows(r('1주택 종부세 기본공제','6월 1일 기준부터','12억','14억 원','직접 살 때만 14억이에요. 안 살면 12억 그대로예요.'),r('10년 넘게 산 집 팔 때 기본공제','1월부터','250만','2,500만 원','양도세 기본공제예요. 30억 원 이하 1주택이 대상이에요.'),r('2주택자 양도세 중과','2027년에 팔면','+20%p','+5%p','조정대상지역 기준이에요. 2028년은 +10%p예요.'),r('수도권 집 팔고 지방으로 이사','2028년까지','','양도세 최대 50% 감면','60세 이상, 5년 넘게 산 1주택이 대상이에요.')),'자료 재정경제부 · '+K('안영관'),'ph/서울일출_6.jpg'))
    L.append(page(4,hd('전월세로 산다면','월세 돌려받는 돈이 늘어요')+rows(r('월세 세액공제 한도','1월 낸 월세부터','1,000만','1,400만 원','월 120만 원 내는 30대, 150만 → 238만 원 돌려받아요.'),r('전세 반환보증료 지원','상반기','40만','50만 원','보증금 수도권 7억, 지방 5억 원까지 넓어져요.'),r('청년월세 소득 기준','상반기','154만','274만 원','월 소득 기준이에요. 월 최대 20만 원을 24개월 지원해요.'),r('청년 보편형 전세임대','2~3월 모집','1.2억','2.4억 원','전세금 지원 한도예요. 1년에 5천 호, 추첨이에요.')),'자료 재정경제부·국토교통부 · '+K('고요한'),'ph/서울야경_2.jpg'))
    L.append(page(5,hd('집을 사거나 청약한다면','첫 집은 가볍게, 대출은 깐깐하게')+rows(r('40세 미만 첫 집 취득세 감면','1월 취득부터','200만','300만 원','12억 원 이하예요. 주거용 오피스텔도 들어가요.'),r('1주택자 전세대출 보증비율','1월부터','80%','70%','수도권·규제지역이에요. 그 밖은 90% → 80%예요.',1),r('DSR 소득 계산','1월부터','','2~3년 평균','소득이 1년 새 20% 넘게 늘면 평균으로 계산해요.',1),r('30세 이상 자녀 청약 부양가족','11월 25일 공고부터','같이 산 기간 1년','3년','미혼 자녀를 넣어 가점을 받던 분은 꼭 확인하세요.',1)),'자료 행정안전부·금융위원회·국토교통부 · '+K('안영관'),'ph/서울일출_12.jpg',560,'center 45%'))
    L.append(page(6,hd('월급을 받는다면','월급도 오르고, 연금도 올라요')+rows(r('최저시급','1월부터','10,320','10,700원','주 40시간이면 월 2,236,300원, 79,420원 늘어요.'),r('국민연금 보험료율','1월부터','9.5%','10%','절반은 회사가 내요. 월급 300만 원이면 본인 7,500원 더 내요.',1),r('부양가족 소득 기준','2027년 소득부터','연 500만','750만 원','알바하는 배우자도 공제받기 쉬워져요(총급여 기준).'),r('근로장려금 최대','2027년 소득부터','330만','360만 원','맞벌이 소득 기준도 4,400만 → 5,200만 원이 돼요.')),'자료 고용노동부·재정경제부·국민연금법 · '+K('한건우'),'ph/서울야경_16.jpg'))
    L.append(page(7,hd('결혼하고 아이를 키운다면','7월부터 지원금이 커져요')+rows(r('혼인지원금','1월 혼인신고부터','','부부 100만 원','소득·나이를 안 따져요. 하반기에 지급을 시작해요.'),r('아이맞이지원금(첫째)','7월부터','','1,000만~1,500만 원','셋째는 최대 2,000만 원이에요. 1~6월생은 차액을 줘요.'),r('아동기본수당','7월부터','월 10만','월 20만~30만 원','2027년 1월 1일 뒤에 태어난 아이부터예요.'),r('자영업자·프리랜서 육아수당','6월부터','없음','150만 원','0세 자녀가 있고 일정 소득이 넘으면 받아요.')),'자료 보건복지부·성평등가족부·고용노동부 · '+K('서문교'),'ph/한강야경_9.jpg'))
    L.append(page(8,hd('청년과 어르신이라면','18세도, 65세도 챙길 게 있어요')+rows(r('저소득 어르신 기초연금','4월부터','','월 최대 38만 원','소득 하위 30%예요. 하위 45%까지는 부부 감액도 절반으로 줄어요.'),r('18세 첫 국민연금 보험료','1월부터','없음','1개월분 지원','2009년생부터예요. 26세까지 신청하면 돼요.'),r('청년문화패스 대상','3월 예정','19~20세','19~34세','1년에 수도권 10만, 비수도권 15만 원이에요.'),r('지방 국립대 신입생 등록금','3월 입학부터','','전액 지원','30개 대학이에요. 의약학 계열은 빠져요.')),'자료 보건복지부·문화체육관광부·교육부 · '+K('정규진'),'ph/서울야경_15.jpg'))
    L.append(page(9,hd('줄어드는 것도 있어요','이 6가지는 꼭 확인하세요')+rows(*[f'<div class="r" style="padding:12px 32px"><div class="t"><span>{a}</span><span class="d" style="color:#FF9C86;font-size:29px;font-weight:700">{b}</span></div><div class="n">{c}</div></div>' for a,b,c in (('대중교통비 소득공제 40%','사라져요','1월 1일 쓴 돈부터예요. 일반 카드 공제율이 적용돼요.'),('출산·입양 세액공제','사라져요','2027년에 태어난 아이부터예요. 지원금으로 바뀌어요.'),('결혼 세액공제','끝났어요','2026년 혼인신고까지만이에요. 이제 혼인지원금을 받아요.'),('안 사는 1주택의 전세대출','막혀요','수도권·규제지역 아파트에 부부가 산 적 없이 세를 놨다면요.'),('하이브리드차 개별소비세 감면','끝났어요','전기차 감면도 최대 300만 → 200만 원으로 줄어요.'),('전기차 취득세 감면','140만 → 90만','2028년부터는 최대 70만 원이에요.'))]),'자료 국회 통과 세법·금융위원회·행정안전부 · '+K('안영관'),'ph/서울일출_9.jpg'))
    cal=(('1월','월세 공제 · 최저시급 · 국민연금 10%<br>첫 집 취득세 · 혼인신고 기준일'),('2~3월','청년 전세임대 모집 · 3~5세 무상보육<br>설 연휴부터 휴게소 2천 원 이하 커피'),('4월','저소득 어르신 기초연금 최대 38만 원'),('6월','1일 종부세 기준일 · 10일부터 반차 쓸 권리<br>프리랜서 육아수당'),('7월','아이맞이지원금 · 아동기본수당'),('9월','30일까지 옛 청약통장 전환'),('11월','25일 공고부터 청약 부양가족 3년'))
    L.append(page(10,hd('저장해 두세요','2027년 달력에 적어 둘 날')+'<div class="rows" style="gap:0;bottom:190px">'+''.join(f'<div class="c"><div class="m">{a}</div><div class="x">{b}</div></div>' for a,b in cal)+'</div><div style="position:absolute;left:64px;right:64px;bottom:106px;font-size:25px;color:#D9BC7E;font-weight:600;line-height:1.5">'+('나는 몇 가지나 해당되나요? 자세한 조건은 네이버 블로그 글에 정리했어요.' if PAGED else '저장해 두고 하나씩 챙겨 보세요.')+'</div>','2027.1.1 기준, 시행 전 항목은 바뀔 수 있어요 · '+K('이윤정'),'ph/서울일출_18.jpg'))
    return L
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(viewport=dict(width=1080,height=1350))
        for PAGED,d in((1,'cards'),(0,'plain')):
            os.makedirs(d,exist_ok=True)
            for i,h in enumerate(cards(),1):
                open('/tmp/card.html','w').write(h); g.goto('file:///tmp/card.html'); g.evaluate('document.fonts.ready'); g.screenshot(path=f'{d}/{i:02d}.png')
                if PAGED:
                    o=g.evaluate("[...document.querySelectorAll('.r,.t,.v,.n,.c,h1')].filter(e=>e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+6).map(e=>e.className+':'+e.innerText.slice(0,30))")
                    w=g.evaluate("[...document.querySelectorAll('.v,.n,h1,.t')].filter(e=>e.getBoundingClientRect().height>(e.tagName=='H1'?100:e.className=='n'?48:72)).map(e=>e.innerText.slice(0,40))")
                    print(i,o,w)
        b.close()
