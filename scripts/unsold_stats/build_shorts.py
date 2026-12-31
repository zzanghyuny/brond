#!/usr/bin/env python3
"""월간 미분양 통계 → 랭킹 쇼츠 3편 설정(JSON) 만들기.
  python3 build_shorts.py scripts/unsold_stats/2026-10.json
→ scripts/shorts/rank/unsold-sigungu.json(가장 많은 곳 TOP10) · unsold-up.json(증가 TOP5) · unsold-down.json(감소 TOP5)
도시 이미지는 cities.json(위키미디어 공용 사진 또는 Mapbox 항공사진)을 쓰고, 렌더 전에 prep_images.py로 프레임을 만든다.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
RANK = os.path.join(HERE, '..', 'shorts', 'rank')
D = json.load(open(sys.argv[1], encoding='utf8'))
CITY = json.load(open(os.path.join(HERE, 'cities.json'), encoding='utf8'))
ym = D['ym']; y, m = ym.split('-'); m = int(m); pm = int(D['prev'].split('-')[1])
nat = D['national']['cur']; dn = nat - D['national']['prev']
LOCK = '/* lockdown-cheongyak-only */' in open(os.path.join(HERE, '..', '..', 'posts-data.js'), encoding='utf8').read()   # 사이트 잠금 중엔 줍줍찬스 안내를 넣지 않는다
KN = {2: '두', 3: '세', 4: '네', 5: '다섯', 6: '여섯', 7: '일곱', 8: '여덟', 9: '아홉', 10: '열', 20: '스무'}

def disp(sd, sg):
    """화면 이름: 광역시 구는 '인천 남동구'처럼 시·도를 붙인다."""
    return f'{sd} {sg}' if sg.endswith('구') and sd in ('인천', '대구', '부산', '대전', '광주', '전남광주', '울산', '서울') else sg
def area(sd, sg):
    """나레이션 이름: '충남 천안시', '제주시', '인천 남동구'."""
    n = disp(sd, sg)
    return n if n.startswith(sd) or sd == '제주' else f'{sd} {n}'
def man(v):
    s = f'{abs(v):,}'
    return s
def src_lines(items):
    has_photo = any(CITY.get(it['name'], {}).get('type') == 'commons' for it in items)
    return [f"국토교통부 미분양주택현황보고({y}년 {m}월말, 시·군·구별 미분양현황 · {D['published'][5:].replace('-', '.')} 공표) · 브동산 집계 · 투자 권유 아님",
            ('도시 사진: 위키미디어 공용(작가·라이선스는 사진 아래·설명란) · ' if has_photo else '') + '항공사진 © Mapbox © Maxar']
def mk_item(r, sd, sg, prev, cur, mode):
    n = disp(sd, sg); c = CITY.get(n, {})
    it = dict(rank=r, name=n, hh=0, photo=c.get('type') == 'commons')
    if mode == 'top':
        it.update(sub=f'{sd} · 전국 미분양의 {cur / nat * 100:.1f}%', val=f'미분양 {cur:,}호', short=f'{cur:,}호',
                  narr=f'{r}위, {area(sd, sg)}. {cur:,}호.' + (f' 한 달 새 {cur - prev:,}호 늘었습니다.' if cur - prev >= 1000 else ''))
    else:
        d = cur - prev; sign = '+' if d > 0 else '-'   # 나눔고딕에 U+2212(−)가 없어 ASCII 하이픈
        it.update(sub=f'{sd} · {pm}월 {prev:,}호 → {m}월 {cur:,}호', val=f'{sign}{abs(d):,}호', short=f'{sign}{abs(d):,}호',
                  narr=f"{r}위, {area(sd, sg)}. {prev:,}호에서 {cur:,}호로, {abs(d):,}호 {'늘었' if d > 0 else '줄었'}습니다.")
    return it

def dump(key, C):
    json.dump(C, open(os.path.join(RANK, key + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(key, len(C['items']))

# ① 가장 많은 곳 TOP10
items = [mk_item(i + 1, *row, 'top') for i, row in enumerate(D['top'])]
t1 = items[0]; p1 = D['top'][0]
items[0]['narr'] = f"1위는 {area(p1[0], p1[1])}. {p1[3]:,}호. 전국 미분양 {KN.get(round(nat / p1[3]), str(round(nat / p1[3])) + '')} 채 중 한 채가 {p1[1][:-1] if p1[1].endswith('시') else p1[1]}에 있습니다." + (f' 한 달 새 {p1[3] - p1[2]:,}호 늘었습니다.' if p1[3] - p1[2] >= 1000 else '')
dump('unsold-sigungu', dict(out='unsold-most-sigungu-top10', ring=False, min_item=3.0, min_top=4.6, src=src_lines(items),
    hook=dict(q1='지금 미분양이', q2='가장 많은 곳은?', sub=f'{y}년 {m}월말 · 시·군·구별 · 국토교통부 통계', video='apt-lights', vstart=0, thumb_t=1.0),
    interlude=dict(before=3, video='goyang-aerial', vstart=2, text='이제 TOP 3', sub=f'전국 미분양 {nat // 10000}만 {nat % 10000:,}호', dur=2.6),
    end=dict(title='미분양 많은 시·군·구 TOP 10', q=f"1위 {t1['name'].replace('시', '')} {p1[3]:,}호", note='미분양은 위기일까, 기회일까? 매달 미분양 통계는 브동산' if LOCK else '미분양은 위기일까, 기회일까? 브동산 줍줍찬스'),
    narr=dict(s1=f'지금 전국에서 미분양이 가장 많은 곳은 어디일까요? {m}월 말 전국 미분양은 {nat // 10000}만 {nat % 10000:,}호. 10위부터 갑니다.',
              end='미분양은 위기일까요, 기회일까요? 다음 달 미분양 통계도 브동산이 정리해 드립니다.' if LOCK else '미분양은 위기일까요, 기회일까요? 지역별 미분양 단지는 브동산 줍줍찬스에서 확인하세요.'), items=items))

# ② 증가 TOP5 / ③ 감소 TOP5
for key, rows, mode, q2, word, hv, iv in (('unsold-up', D['up'], 'up', '가장 많이 늘어난 곳은?', '늘어난', 'towers-aerial', 'complex-aerial'),
                                           ('unsold-down', D['down'], 'down', '가장 많이 줄어든 곳은?', '줄어든', 'residential-aerial', 'river-skyline')):
    items = [mk_item(i + 1, *row, mode) for i, row in enumerate(rows)]
    sd, sg, pv, cv = rows[0]; d1 = cv - pv; sign = '+' if d1 > 0 else '-'
    first = f"1위는 {area(sd, sg)}. 한 달 새 {pv:,}호에서 {cv:,}호로, {abs(d1):,}호 {'늘었' if d1 > 0 else '줄었'}습니다."
    if mode == 'up' and d1 > dn: first += f' 전국 증가분 {dn:,}호보다 많습니다.'
    if mode == 'down' and pv and abs(d1) / pv >= 0.5: first += f' 절반 넘게 줄었습니다.'
    items[0]['narr'] = first
    third = abs(rows[2][3] - rows[2][2])
    dump(key, dict(out=f'unsold-{mode}-sigungu-top5', ring=False, min_item=3.4, min_top=4.6, src=src_lines(items),
        hook=dict(q1=f'{m}월 미분양이', q2=q2, sub=f'{y}년 {pm}월말 → {m}월말 · 시·군·구별 · 국토교통부 통계', video=hv, vstart=0, thumb_t=1.0),
        interlude=dict(before=3, video=iv, vstart=1, text='이제 TOP 3', sub=f'한 달 새 {third:,}호 이상 {word} 곳', dur=2.4),
        end=dict(title=f'{m}월 미분양 {word} 곳 TOP 5', q=f"1위 {items[0]['name'].replace('시', '')} {sign}{abs(d1):,}호",
                 note='매달 미분양 통계는 브동산' if LOCK else f'{word} 곳의 미분양 단지는 브동산 줍줍찬스'),
        narr=dict(s1=f"{m}월 한 달 동안 미분양이 가장 많이 {'늘어난' if mode == 'up' else '줄어든'} 곳은 어디일까요? 전국 미분양은 {abs(dn):,}호 {'늘었' if dn > 0 else '줄었'}{'지만, 크게 줄어든 곳도 있습니다' if (mode == 'down') == (dn > 0) else '습니다'}. 5위부터 갑니다.",
                  end=(f"미분양이 {word} 곳, 기회일까요 위험일까요? 다음 달 미분양 통계도 브동산이 정리해 드립니다." if LOCK else f"미분양이 {word} 곳, 기회일까요 위험일까요? 지역별 미분양 단지는 브동산 줍줍찬스에서 확인하세요.")), items=items))
