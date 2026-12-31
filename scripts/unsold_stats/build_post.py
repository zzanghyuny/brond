#!/usr/bin/env python3
"""월간 미분양 통계 글 만들기 — 사이트 글 + 그래프 + 도시 사진.
  python3 build_post.py scripts/unsold_stats/2026-10.json <도시사진 폴더(u_<key>.jpg)> <No>
→ posts/unsold-stats-YYYY-MM.html, posts/images/unsold-stats-YYYY-MM/(chart-*.png, city-*.jpg)
숫자는 데이터 JSON(국토교통 통계누리 시·군·구별 미분양현황)에서만 가져온다. 계산은 차이·비중만.
도시 사진: cities.json의 commons(위키미디어 공용, 작가·라이선스 표기). 자유 사진이 없는 도시는 글자 타일(지도·위성사진은 저장소에 넣지 않음).
"""
import json, os, sys, html
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
D = json.load(open(sys.argv[1], encoding='utf8')); PHOTOS = sys.argv[2]; NO = int(sys.argv[3])
CITY = json.load(open(os.path.join(HERE, 'cities.json'), encoding='utf8'))
ym = D['ym']; y, m = ym.split('-'); m = int(m); pm = int(D['prev'].split('-')[1])
SLUG = f'unsold-stats-{ym}'; IMG = os.path.join(ROOT, 'posts', 'images', SLUG); os.makedirs(IMG, exist_ok=True)
N = D['national']; nat, natp = N['cur'], N['prev']; dn = nat - natp
FONT = os.environ.get('QUIZ_FONTS', '/tmp/nanum/')
def F(px, w='B'): return ImageFont.truetype(FONT + 'NanumGothic-%s.ttf' % {'R': 'Regular', 'B': 'Bold', 'X': 'ExtraBold'}[w], px)
INK, SOFT, FAINT, BRASS, LINE = (17, 17, 17), (85, 85, 85), (150, 150, 150), (200, 164, 92), (227, 227, 227)
UP, DOWN = INK, INK   # 주식 색(빨강·파랑) 쓰지 않음 — 브동산 디자인 가이드
def disp(sd, sg): return f'{sd} {sg}' if sg.endswith('구') and sd in ('인천', '대구', '부산', '대전', '광주', '전남광주', '울산', '서울') else sg
def won(v): return f'{v:,}'
def josa(w, a, b):
    """받침 있으면 a(은·과·이), 없으면 b(는·와·가)."""
    c = w[-1]; return w + (a if '가' <= c <= '힣' and (ord(c) - 0xAC00) % 28 else b)
def sgn(v): return ('+' if v > 0 else '−' if v < 0 else '±') + f'{abs(v):,}'
def man(v): return f'{v // 10000}만 {v % 10000:,}' if v >= 10000 else f'{v:,}'

def hbar(rows, path, title, sub, mode):
    """가로 막대(모바일 폭 1000px·글씨 28px 이상). rows: (이름, 값, 꼬리표)."""
    W = 1000; top = 190; rh = 86; H = top + rh * len(rows) + 90
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    d.text((48, 44), title, font=F(40, 'X'), fill=INK); d.text((48, 104), sub, font=F(26, 'R'), fill=SOFT)
    d.line((48, 160, W - 48, 160), fill=INK, width=3)
    mx = max(abs(v) for _, v, _ in rows); x0 = 300; bw = W - 48 - x0 - 150
    for i, (nm, v, tag) in enumerate(rows):
        yy = top + i * rh; c = BRASS if i == 0 else (UP if mode == 'up' else DOWN if mode == 'down' else INK)
        d.text((48, yy + 14), f'{i + 1}', font=F(30, 'X'), fill=BRASS if i == 0 else INK)
        d.text((104, yy + 14), nm, font=F(30, 'B'), fill=INK)
        L = max(6, round(bw * abs(v) / mx)); d.rectangle((x0, yy + 12, x0 + L, yy + 58), fill=c)
        d.text((x0 + L + 14, yy + 14), tag, font=F(30, 'X'), fill=INK)
        d.line((48, yy + rh - 6, W - 48, yy + rh - 6), fill=LINE, width=1)
    d.text((48, H - 58), f'자료: 국토교통부 미분양주택현황보고 · 시·군·구별({y}년 {m}월말) · 브동산 그래프', font=F(24, 'R'), fill=FAINT)
    im.save(path, optimize=True)

rows10 = [(disp(sd, sg), c, won(c) + '호') for sd, sg, p, c in D['top']]
hbar(rows10, f'{IMG}/chart-top10.png', f'미분양 많은 시·군·구 TOP 10', f'{y}년 {m}월말 · 단위 호 · 전국 {won(nat)}호', 'top')
hbar([(disp(sd, sg), c - p, sgn(c - p) + '호') for sd, sg, p, c in D['up']], f'{IMG}/chart-up.png', f'{m}월 미분양 늘어난 곳 TOP 5', f'{pm}월말 → {m}월말 증감 · 단위 호', 'up')
hbar([(disp(sd, sg), c - p, sgn(c - p).replace('−', '-') + '호') for sd, sg, p, c in D['down']], f'{IMG}/chart-down.png', f'{m}월 미분양 줄어든 곳 TOP 5', f'{pm}월말 → {m}월말 증감 · 단위 호', 'down')

def city_img(name):
    c = CITY.get(name)
    if not c: return '', ''
    if c['type'] == 'commons':
        fn = f"city-{c['key']}.jpg"
        if not os.path.exists(f'{IMG}/{fn}'):
            im = Image.open(os.path.join(PHOTOS, f"u_{c['key']}.jpg")).convert('RGB'); w, h = im.size
            if w > 960: im = im.resize((960, round(h * 960 / w)), Image.LANCZOS)
            im.save(f'{IMG}/{fn}', quality=78, optimize=True)
        cap = f"사진: <a href=\"{c['page']}\" rel=\"nofollow noopener\" target=\"_blank\">{html.escape(c['author'])}</a> · {html.escape(c['license'])} · 위키미디어 공용"
        return f'images/{SLUG}/{fn}', cap
    # 자유 이용 사진이 없는 도시: 저장소에 지도·위성사진을 넣지 않고 브동산 글자 타일로 대신한다
    fn = f"city-{c['key']}.png"
    if not os.path.exists(f'{IMG}/{fn}'):
        im = Image.new('RGB', (960, 600), (17, 17, 17)); d = ImageDraw.Draw(im)
        t = name.split(' ')[-1]; f = F(120, 'X'); w = d.textlength(t, font=f)
        d.text(((960 - w) / 2, 220), t, font=f, fill=BRASS)
        sub = name.split(' ')[0] if ' ' in name else ''
        if sub: f2 = F(40, 'B'); d.text(((960 - d.textlength(sub, font=f2)) / 2, 150), sub, font=f2, fill=(150, 148, 142))
        im.save(f'{IMG}/{fn}', optimize=True)
    return f'images/{SLUG}/{fn}', ''

def cards(rows, mode):
    out = ['<div class="city-grid">']
    for i, (sd, sg, p, c) in enumerate(rows):
        nm = disp(sd, sg); src, cap = city_img(nm); dv = c - p
        big = won(c) + '호' if mode == 'top' else sgn(dv) + '호'
        small = f'{sd} · 전국의 {c / nat * 100:.1f}%' + (f' · {pm}월보다 {sgn(dv)}' if dv else '') if mode == 'top' else f'{sd} · {pm}월 {won(p)}호 → {m}월 {won(c)}호'
        img = f'<img src="{src}" alt="{html.escape(nm)} 도시 풍경" loading="lazy" style="width:100%;display:block;">' if src else ''
        out.append(f'<figure class="city-card">{img}<figcaption><span class="cc-rank">{i + 1}</span><b>{html.escape(nm)}</b><span class="cc-v{" up" if mode == "up" else " down" if mode == "down" else ""}">{big}</span><span class="cc-s">{small}</span><span class="cc-c">{cap}</span></figcaption></figure>')
    out.append('</div>'); return ''.join(out)

def table(rows, mode):
    h = '<div class="tablewrap"><table><thead><tr><th>순위</th><th>시·군·구</th><th>' + (f'{m}월말</th><th>{pm}월말 대비' if mode == 'top' else f'{pm}월말</th><th>{m}월말</th><th>증감') + '</th></tr></thead><tbody>'
    for i, (sd, sg, p, c) in enumerate(rows):
        nm = f'{sd} {sg}' if not sg.startswith(sd) else sg
        h += f'<tr><td>{i + 1}</td><td>{html.escape(nm)}</td>' + (f'<td class="figure">{won(c)}</td><td class="figure">{sgn(c - p)}</td>' if mode == 'top' else f'<td class="figure">{won(p)}</td><td class="figure">{won(c)}</td><td class="figure"><b>{sgn(c - p)}</b></td>') + '</tr>'
    return h + '</tbody></table></div>'

t1 = D['top'][0]; u1 = D['up'][0]; d1 = D['down'][0]
date_label = f"{int(D['published'][:4])}. {int(D['published'][5:7])}. {int(D['published'][8:10])}"
def short(sg): return sg[:-1] if sg.endswith(('시', '군')) and len(sg) > 2 else sg
_inc = f"(한 달 새 {sgn(u1[3] - u1[2])}호)" if u1[1] == t1[1] else f"·{short(u1[1])} {sgn(u1[3] - u1[2])}호 최다 증가"
TITLE = f"전국 - {m}월 미분양 통계 | {man(nat)}호, {short(t1[1])} {won(t1[3])}호로 1위{_inc}·{short(d1[1])} {sgn(d1[3] - d1[2])}호 최다 감소"
DESC = f"브동산 미분양 통계 — 국토교통부 {y}년 {m}월말 시·군·구별 미분양. 가장 많은 곳 TOP10, 한 달 새 가장 많이 늘어난 곳·줄어든 곳 TOP5, 시·도별 증감을 그래프와 도시 사진으로 정리."
metro = sum(D['sido'][k][1] for k in ('서울', '인천', '경기')); metrop = sum(D['sido'][k][0] for k in ('서울', '인천', '경기'))
sido = sorted(D['sido'].items(), key=lambda kv: -kv[1][1])
sido_rows = ''.join(f'<tr><td>{k}</td><td class="figure">{won(a)}</td><td class="figure">{won(b)}</td><td class="figure">{sgn(b - a)}</td></tr>' for k, (a, b) in sido)
ups = [k for k, (a, b) in sido if b > a]; dns = [k for k, (a, b) in sido if b < a]
top3_share = sum(r[3] for r in D['top'][:3]) / nat * 100

body = f'''<div class="top-eyebrow"><div class="wrap"><a class="brand-mark" href="https://brandongsan.com/"><span class="bm-b">브</span><span class="bm-rest">동산</span></a><a class="list-btn" href="https://brandongsan.com/realestate.html">☰ 목록</a></div></div>
<div class="wrap">
<div class="titleblock"><h1>{html.escape(TITLE)}</h1></div>
<div class="byline"><span class="avatar">브</span><span class="who">브동산</span><span class="dot">·</span><span class="when">{date_label}</span><span class="tag">미분양 통계 No.{NO:03d}</span></div>
</div>
<div class="hairline"></div>
<div class="wrap content">
<div class="cover"><img src="images/{SLUG}/chart-top10.png" alt="{m}월말 미분양 많은 시·군·구 TOP 10 그래프" style="width:100%;display:block;"></div>
<div class="cover-cap">그래프: {y}년 {m}월말 시·군·구별 미분양 상위 10곳 — 국토교통부 통계를 브동산이 다시 그림</div>
<section id="s1"><h2>1. 핵심 요약 — {m}월 미분양, 어디에 얼마나</h2>{{S1STYLE}}<p class="lede">국토교통부가 {int(D['published'][5:7])}월 {int(D['published'][8:10])}일 공표한 {y}년 {m}월말 전국 미분양 주택은 {won(nat)}호다. {pm}월말보다 {won(abs(dn))}호 {'늘었' if dn > 0 else '줄었'}다. 시·군·구로 나눠 보면 {t1[0]} {t1[1]} 한 곳이 {won(t1[3])}호로 전국의 {t1[3] / nat * 100:.1f}%를 차지한다.</p><dl class="summary-brief" aria-label="핵심 정보"><div><dt>01 · 전국</dt><dd>{m}월말 미분양 <strong>{won(nat)}호</strong>, {pm}월말 {won(natp)}호보다 {sgn(dn)}호. 이 가운데 준공 후 미분양은 {won(N['after_cur'])}호({sgn(N['after_cur'] - N['after_prev'])}호)다.</dd></div><div><dt>02 · 가장 많은 곳</dt><dd><strong>{t1[0]} {t1[1]} {won(t1[3])}호</strong>. 2위 {D['top'][1][0]} {D['top'][1][1]} {won(D['top'][1][3])}호, 3위 {D['top'][2][1]} {won(D['top'][2][3])}호까지 세 곳이 전국의 {top3_share:.1f}%다.</dd></div><div><dt>03 · 가장 많이 늘어난 곳</dt><dd><strong>{u1[0]} {u1[1]} {sgn(u1[3] - u1[2])}호</strong>({won(u1[2])}→{won(u1[3])}호). 2위 {disp(*D['up'][1][:2])} {sgn(D['up'][1][3] - D['up'][1][2])}호, 3위 {disp(*D['up'][2][:2])} {sgn(D['up'][2][3] - D['up'][2][2])}호.</dd></div><div><dt>04 · 가장 많이 줄어든 곳</dt><dd><strong>{d1[0]} {d1[1]} {sgn(d1[3] - d1[2])}호</strong>({won(d1[2])}→{won(d1[3])}호). 2위 {disp(D['down'][1][0], D['down'][1][1])} {sgn(D['down'][1][3] - D['down'][1][2])}호, 3위 {D['down'][2][1]} {sgn(D['down'][2][3] - D['down'][2][2])}호.</dd></div><div><dt>05 · 수도권·지방</dt><dd>수도권(서울·인천·경기) <strong>{won(metro)}호</strong>({sgn(metro - metrop)}호), 지방 <strong>{won(nat - metro)}호</strong>({sgn((nat - metro) - (natp - metrop))}호).</dd></div></dl>
<div class="stat-pair"><div class="stat-box"><div class="sk">{m}월말 미분양 (전국)</div><div class="sv">{won(nat)}<span style="font-size:15px;font-weight:400;"> 호</span></div><div class="premium">{pm}월말보다 {sgn(dn)}호</div><div class="sbar"><div style="width:{round(nat / max(nat, natp) * 100)}%"></div></div></div><div class="stat-box"><div class="sk">{pm}월말 미분양 (전국)</div><div class="sv">{won(natp)}<span style="font-size:15px;font-weight:400;"> 호</span></div><div class="sbar"><div style="width:{round(natp / max(nat, natp) * 100)}%"></div></div><span class="delta">국토교통부 미분양주택현황보고</span></div></div>
</section>
<section id="s2"><h2>2. 미분양 가장 많은 시·군·구 TOP 10</h2><p>{m}월말 기준 미분양이 가장 많은 시·군·구 10곳이다. 1위 {josa(t1[1], '과', '와')} 2위 {D['top'][1][1]}의 차이만 {won(t1[3] - D['top'][1][3])}호다.</p>{table(D['top'], 'top')}{cards(D['top'], 'top')}</section>
<section id="s3"><h2>3. 한 달 새 미분양 가장 많이 늘어난 곳 TOP 5</h2><figure class="photo-block"><img src="images/{SLUG}/chart-up.png" alt="{m}월 미분양 증가 TOP 5 그래프" style="width:100%;display:block;"><figcaption class="note">그래프: {pm}월말 대비 {m}월말 미분양이 가장 많이 늘어난 시·군·구 — 국토교통부 통계를 브동산이 다시 그림</figcaption></figure>{{UPNOTE}}{table(D['up'], 'up')}{cards(D['up'], 'up')}</section>
<section id="s4"><h2>4. 한 달 새 미분양 가장 많이 줄어든 곳 TOP 5</h2><figure class="photo-block"><img src="images/{SLUG}/chart-down.png" alt="{m}월 미분양 감소 TOP 5 그래프" style="width:100%;display:block;"><figcaption class="note">그래프: {pm}월말 대비 {m}월말 미분양이 가장 많이 줄어든 시·군·구 — 국토교통부 통계를 브동산이 다시 그림</figcaption></figure><p>{josa(d1[1], '은', '는')} {won(d1[2])}호에서 {won(d1[3])}호로 한 달 새 {abs(d1[3] - d1[2]) / d1[2] * 100:.0f}% 줄었다.</p>{table(D['down'], 'down')}{cards(D['down'], 'down')}</section>
<section id="s5"><h2>5. 시·도별 미분양</h2><div class="tablewrap"><table><thead><tr><th>시·도</th><th>{pm}월말</th><th>{m}월말</th><th>증감</th></tr></thead><tbody>{sido_rows}<tr><td><b>전국</b></td><td class="figure"><b>{won(natp)}</b></td><td class="figure"><b>{won(nat)}</b></td><td class="figure"><b>{sgn(dn)}</b></td></tr></tbody></table></div><p class="note">늘어난 곳: {', '.join(ups)}. 줄어든 곳: {', '.join(dns)}. 전남광주는 통계표의 시·도 구분을 그대로 썼다.</p></section>
<section id="s6"><h2>6. 이 숫자를 읽는 법</h2><ul class="plain"><li><b>미분양 수는 월말 재고다.</b> 한 달 사이 새로 분양해 남은 물량과 기존 물량의 계약이 함께 반영된다. 늘었다고 해서 그 지역 기존 단지의 계약이 줄었다는 뜻은 아니다.</li><li><b>숫자는 사업주체가 신고한 물량이다.</b> 지자체 집계 시점과 신고 방식에 따라 실제 남은 동·호와 차이가 날 수 있다.</li><li><b>단지를 볼 때는 따로 확인한다.</b> 지금 남은 동·호, 할인·중도금 조건, 입주 시기는 단지마다 다르다. 지역별 선착순 단지는 <a href="https://www.brandongsan.com/jupjup/">브동산 줍줍찬스</a>에 모아 두었다.</li></ul><p>{m}월 미분양은 전국으로는 {won(abs(dn))}호 {'늘었' if dn > 0 else '줄었'}지만, {u1[1]}·{disp(*D['up'][1][:2])}에 늘어난 물량이 몰렸고 {d1[1]}·{D['down'][1][1]} 등에서는 크게 줄었다. 다음 달 통계가 나오면 같은 방식으로 다시 정리한다.</p></section>
<section id="related"><h2>부동산이야기의 다른 포스팅</h2><div class="related-list"><a class="related-item" href="https://www.brandongsan.com/jupjup/"><span class="r-tag">줍줍찬스</span><span class="r-title">전국 미분양 줍줍 현황 — 선착순 동·호 지정 단지 모아 보기</span></a></div><div class="list-more"><a class="btn-list" href="https://brandongsan.com/realestate.html">부동산이야기 목록 전체보기</a></div></section>
</div>

<footer>
  <div class="wrap">
    <div class="hairline" style="margin-bottom:20px;"></div>
    <p>
      본 콘텐츠는 <b>브동산</b>이 {html.escape(D['source'])} 자료를 바탕으로 작성한 정보성 콘텐츠이며, 투자 권유나 매수 대행이 아니다. 그래프는 브동산이 공개 수치로 다시 그렸다. 도시 사진은 위키미디어 공용의 자유 이용 사진이며 사진마다 작가·라이선스를 적었다.
    </p>
  </div>
</footer>
'''
# 머리·스타일·스크립트는 기존 정보 글(입주 리포트)에서 가져온다
tpl = open(os.path.join(ROOT, 'posts', 'dec-2026-move-in.html'), encoding='utf8').read()
headp = tpl[:tpl.index('<body>')]
import re
headp = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="https://www.brandongsan.com/posts/{SLUG}.html">', headp)
headp = re.sub(r'<title>.*?</title><!-- brand-icons -->.*?\n', f'<title>{html.escape(TITLE)}</title>\n', headp, flags=re.S)
headp = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(DESC)}">', headp)
headp = re.sub(r'<style id="cp-style">.*?</style>\n', '', headp, flags=re.S)
headp += '''<style id="city-cards">
.city-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:22px 0 8px}
.city-card{margin:0;border:1px solid #E3E3E3;border-radius:10px;overflow:hidden;background:#fff}
.city-card img{aspect-ratio:16/10;object-fit:cover}
.city-card figcaption{display:grid;grid-template-columns:auto 1fr auto;gap:2px 8px;align-items:baseline;padding:10px 12px 12px}
.city-card .cc-rank{font-weight:800;color:#C8A45C;font-size:18px}
.city-card b{font-size:16px;color:#111}
.city-card .cc-v{font-weight:800;font-size:16px;color:#111;text-align:right}
.city-card .cc-s{grid-column:1/-1;font-size:13px;color:#555}
.city-card .cc-c{grid-column:1/-1;font-size:11px;color:#8A8A8A;line-height:1.4}
.city-card .cc-c a{color:#8A8A8A}
@media(max-width:520px){.city-grid{grid-template-columns:1fr}}
</style>
'''
s1style = tpl[tpl.index('<style>#s1 .summary-brief'):tpl.index('</style>', tpl.index('<style>#s1 .summary-brief')) + 8]
tail = tpl[tpl.index('</footer>') + len('</footer>'):]
ud = u1[3] - u1[2]
upnote = f'<p>{u1[1]} 한 곳의 증가분({won(ud)}호)이 전국 증가분({won(dn)}호)보다 크다. {josa(u1[1], '을', '를')} 빼고 나머지 지역을 모두 합치면 미분양이 {won(abs(dn - ud))}호 줄었다.</p>' if dn > 0 and ud > dn else f'<p>늘어난 물량은 {u1[1]}·{D["up"][1][1]}·{D["up"][2][1]} 세 곳에 몰렸다.</p>'
out = headp + '<body>\n' + body.replace('{S1STYLE}', s1style).replace('{UPNOTE}', upnote) + tail
open(os.path.join(ROOT, 'posts', f'{SLUG}.html'), 'w', encoding='utf8').write(out)
json.dump(dict(id=SLUG, title=TITLE, date=D['published'], dateLabel=date_label, tag=f'미분양 통계 No.{NO:03d}',
               preview=f'<p>{y}년 {m}월말 전국 미분양 {won(nat)}호({sgn(dn)}호). {t1[1]} {won(t1[3])}호로 1위.</p><p>한 달 새 가장 많이 늘어난 곳은 {u1[1]}({sgn(u1[3] - u1[2])}호), 가장 많이 줄어든 곳은 {d1[1]}({sgn(d1[3] - d1[2])}호).</p>'),
          open(os.path.join(IMG, '_entry.json'), 'w', encoding='utf8'), ensure_ascii=False)
print(SLUG, TITLE)
