"""브동산 네이버 블로그 방문자·조회수·수익 칸. 입력 blog.json: [{date,visitors,views,revenue|null}] (어사이드 블로그통계_*.txt·과거.csv 값 그대로)."""
import json,os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'blog.json')
B=sorted(json.load(open(P,encoding='utf-8')),key=lambda r:r['date'])[-30:] if os.path.exists(P) else []
def md(d): return f'{int(d[5:7])}/{int(d[8:])}'
def section():
    if not B: return ''
    w,h,l,t,r,b=640,190,44,16,8,24; iw,ih=w-l-r,h-t-b
    mx=max(x['visitors'] for x in B); mx=(mx//200+1)*200; n=len(B)
    o=[f'<svg viewBox="0 0 {w} {h}" class="bars" role="img" aria-label="브동산 블로그 일별 방문자">']
    for k in range(5):
        v=mx*k/4; y=t+ih*(1-v/mx); o.append(f'<line x1="{l}" x2="{w-r}" y1="{y:.1f}" y2="{y:.1f}" stroke="#E3E3E3"/><text x="{l-6}" y="{y+4:.1f}" text-anchor="end" class="ax">{v:,.0f}</text>')
    bw=iw/n*.62
    for i,x in enumerate(B):
        X=l+iw*(i+.5)/n; H=ih*x['visitors']/mx; last=i==n-1
        o.append(f'<rect x="{X-bw/2:.1f}" y="{t+ih-H:.1f}" width="{bw:.1f}" height="{H:.1f}" fill="{"#C8A45C" if last else "#111111"}"><title>{md(x["date"])} {x["visitors"]:,}명</title></rect>')
        if n<=16 and (n-1-i)%2==0 or n>16 and (n-1-i)%5==0: o.append(f'<text x="{X:.1f}" y="{h-6}" text-anchor="middle" class="ax">{md(x["date"])}</text>')
    o.append('</svg>')
    s7=sum(x['visitors'] for x in B[-7:]); p7=sum(x['visitors'] for x in B[-14:-7])
    rows=''.join(f'<tr><td>{md(x["date"])}</td><td class="num">{x["visitors"]:,}</td><td class="num">{x["views"]:,}</td><td class="num">{"<span class=wait>집계 전</span>" if x["revenue"] is None else format(x["revenue"],",")}</td></tr>' for x in B[::-1][:7])
    return f'''<section id="blog">
  <div class="sec-h"><h2>브동산 네이버 블로그</h2><span>방문자·조회수·애드포스트 수익 · 어사이드 확인값</span></div>
  <div class="two"><div class="chartbox"><div class="mini" style="margin:0 0 8px">일별 방문자 · 최근 7일 <b>{s7:,}명</b>{f" (전주 {p7:,}명)" if len(B)>=14 else ""}</div>{"".join(o)}</div>
  <div class="mx"><table><thead><tr><th>날짜</th><th class="num">방문자</th><th class="num">조회수</th><th class="num">수익(원)</th></tr></thead><tbody>{rows}</tbody></table></div></div>
</section>'''
