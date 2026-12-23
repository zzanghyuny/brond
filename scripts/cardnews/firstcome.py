# -*- coding: utf-8 -*-
"""미분양 선착순 랭킹 카드뉴스 — '청약통장 없이 고르는 TOP5' 10장 (docs/cardnews-plan.md ②, 첫 샘플 2026.12.01 수도권).
사용: RID=<rid> python3 scripts/cardnews/firstcome.py [출력 폴더]
- 숫자·문구는 그 회차 사이트 글과 같은 값(regions/<rid>-result.json, texts, meta)만 쓴다. 새로 계산하지 않는다.
- 결과: <출력 폴더>/01.png … 10.png + 카드뉴스-캡션.txt
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'firstcome'))
from cardkit import *
import fcdata as F

D, T, META = F.D, F.T, F.META
IMG = F.IMG_DIR
OUT = sys.argv[1] if len(sys.argv) > 1 else f'/home/claude/work/cardnews/{F.SLUG}/'
os.makedirs(OUT, exist_ok=True)
NCARD = 10
LAB = f'{F.LABEL} 미분양 선착순 · {F.D_DOT}'

def verdict(o):
    return '저평가' if o['pct'] >= 3 else '고평가' if o['pct'] <= -3 else '적정'

def eok(v): return f'{v:.2f}억'

def photo(key, kind='aerial'):
    p = IMG + f'{key}-{kind}.jpg'
    return p if os.path.exists(p) else None

def src_of(key, kind='aerial'):
    return (F.IMGJ.get(key, {}).get(kind) or {}).get('src', '')

def head(d, kicker, title, y=130):
    d.text((M, y), kicker, font=font('b', 30), fill=C['brass'], anchor='lt')
    return text(d, (M, y + 52), title, font('xb', 62), C['ink'], maxw=W - 2 * M, lh=1.22)

def cover():
    top = D[0]; p = photo(top['key'])
    im = fit(p, W, H) if p else new()[0]
    band(im, 700, H, 0.9)
    d = ImageDraw.Draw(im)
    chrome(im, d, 1, NCARD, '', credit=f"조감도: {src_of(top['key'])} · CG" if p else None)
    d.text((M, 760), LAB, font=font('b', 32), fill=C['brass'], anchor='lt')
    y = text(d, (M, 820), f'청약통장 없이 고르는\n{F.LABEL} TOP5', font('xb', 92), C['ink'], lh=1.17)
    text(d, (M, y + 20), f'선착순 {F.N}곳 예상 프리미엄 계산 · 플러스 {F.NP}곳', font('m', 36), C['ink_soft'])
    return im

def howto():
    im, d = new(); chrome(im, d, 2, NCARD, LAB)
    y = head(d, '읽는 법', '숫자 세 개만\n보면 됩니다')
    rows = [('선착순 동·호 지정', '청약이 끝나고 남은 세대를 청약통장 없이 원하는 동·호수로 먼저 계약하는 방식'),
            ('예상 프리미엄', '브동산 적정가 − 분양가. 같은 동네 신축 시세를 평점·연식으로 보정해 적정가를 냅니다'),
            ('판정', '분양가 대비 +3% 이상 저평가 · ±3% 안 적정 · −3% 이하 고평가')]
    y += 50
    for k, v in rows:
        hline(d, y); y += 34
        d.text((M, y), k, font=font('xb', 40), fill=C['brass'], anchor='lt')
        y = text(d, (M, y + 62), v, font('m', 34), C['ink_soft'], maxw=W - 2 * M, lh=1.45) + 30
    text(d, (M, H - 150), '분양가는 대표 84㎡ 최고가(없으면 59㎡), 확정된 현금 페이백만 뺐습니다.', font('r', 26), C['faint'], maxw=W - 2 * M)
    return im

def rank_card(o, page):
    im, d = new()
    p = photo(o['key']); kind = '조감도'
    if not p and photo(o['key'], 'location'): p = photo(o['key'], 'location'); kind = '위치도'
    PH = 620
    if p:
        im.paste(fit(p, W, PH), (0, 0)); band(im, 0, 100, 0.75)
    d = ImageDraw.Draw(im)
    chrome(im, d, page, NCARD, LAB, credit=(f"{kind}: {src_of(o['key'], 'aerial' if kind == '조감도' else 'location')}" + (' · CG' if kind == '조감도' else '') if p else None))
    y = PH + 40
    d.text((M, y), f"No.{o['rank']}", font=font('xb', 44), fill=C['brass'], anchor='lt')
    y = text(d, (M, y + 62), o['name'], font('xb', 58), C['ink'], maxw=W - 2 * M, lh=1.18)
    st = '준공' if o.get('done') else f"{o['yr']}.{o['mo']:02d} 입주예정"
    d.text((M, y + 6), f"{o['region']} · {o['n']:,}세대 · {st}", font=font('m', 30), fill=C['ink_soft'], anchor='lt')
    y += 66
    sz = o.get('size', '84')
    d.text((M, y), f"분양가 {eok(o['base'])}  →  적정가 {eok(o['fair'])}  ({sz}㎡)", font=font('sb', 34), fill=C['ink'], anchor='lt')
    y += 64
    d.text((M, y), F.fmt(o['final']), font=font('xb', 96), fill=C['brass'] if o['final'] > 0 else C['ink'], anchor='lt')
    x = M + d.textlength(F.fmt(o['final']), font=font('xb', 96)) + 20
    d.text((x, y + 46), f"({verdict(o)}) · {F.pct(o)}", font=font('b', 38), fill=C['ink_soft'], anchor='lt')
    y += 130
    text(d, (M, y), T.get(o['key'], ['', ''])[1], font('m', 30), C['ink_soft'], maxw=W - 2 * M, lh=1.45)
    return im

def compare_card():
    im, d = new(); chrome(im, d, 8, NCARD, LAB)
    pd, prev = F.prev_result()
    y = head(d, '지난 회차 대비', f'{pd[5:7].lstrip("0")}월 {pd[8:].lstrip("0")}일 회차와 비교' if pd else '이번이 첫 회차')
    if not prev:
        return im
    pk = {o['key']: o for o in prev}; ck = {o['key'] for o in D}
    new_ = [o for o in D if o['key'] not in pk]; gone = [o for o in prev if o['key'] not in ck]
    y += 40; hline(d, y); y += 30
    d.text((M, y), f'새로 들어온 단지 {len(new_)}곳', font=font('xb', 40), fill=C['brass'], anchor='lt'); y += 64
    names = ' · '.join(o['name'] for o in new_[:8]) + (f' 외 {len(new_) - 8}곳' if len(new_) > 8 else '')
    y = text(d, (M, y), names, font('m', 30), C['ink_soft'], maxw=W - 2 * M, lh=1.5) + 26
    hline(d, y); y += 30
    d.text((M, y), f'빠진 단지 {len(gone)}곳', font=font('xb', 40), fill=C['ink'], anchor='lt'); y += 64
    y = text(d, (M, y), (' · '.join(o['name'] for o in gone) or '없음') + ' (' + META.get('dropped_note', '선착순 종료·조건 미확인') + ')', font('m', 30), C['ink_soft'], maxw=W - 2 * M, lh=1.5) + 26
    mv = sorted([(o, pk[o['key']]) for o in D if o['key'] in pk], key=lambda x: -abs(x[0]['rank'] - x[1]['rank']))[:3]
    hline(d, y); y += 30
    d.text((M, y), '순위가 크게 바뀐 곳', font=font('xb', 40), fill=C['ink'], anchor='lt'); y += 64
    for o, p in mv:
        d.text((M, y), f"{o['name']}", font=font('sb', 30), fill=C['ink'], anchor='lt')
        d.text((W - M, y), f"{p['rank']}위 → {o['rank']}위", font=font('b', 30), fill=C['brass'], anchor='rt'); y += 50
    text(d, (M, H - 160), META.get('card_note', '비교단지 가격은 KB 일반거래가 기준입니다.'), font('r', 26), C['faint'], maxw=W - 2 * M)
    return im

def check_card():
    im, d = new(); chrome(im, d, 9, NCARD, LAB)
    y = head(d, '실거주 체크', '계약 전에\n꼭 확인할 것')
    y += 40
    for k, v in META.get('risk_items', [])[:4]:
        hline(d, y); y += 30
        d.text((M, y), k, font=font('xb', 38), fill=C['brass'], anchor='lt')
        y = text(d, (M, y + 58), v, font('m', 32), C['ink_soft'], maxw=W - 2 * M, lh=1.45) + 24
    return im

def _site_locked():
    # 2026.12.18 사이트 잠금(청약 언박싱만 공개): /jupjup이 임시 리디렉션이면 카드·캡션에 사이트 주소를 넣지 않는다.
    try:
        import json
        v = json.load(open(os.path.join(os.path.dirname(__file__), '..', '..', 'vercel.json'), encoding='utf-8'))
        return any(r.get('source') == '/jupjup' and not r.get('permanent') for r in v.get('redirects', []))
    except Exception:
        return False
LOCKED = _site_locked()

def next_card_locked():
    im, d = new(); chrome(im, d, 10, NCARD, LAB)
    y = head(d, '다음 행동', '계약 전에\n이것만 나란히 놓고 보세요', y=200)
    y += 40
    for k, v in (('호실별 금액', '견본주택에서 원하는 동·호수의 공급금액과 옵션을 받아 둡니다'),
                 ('주변 최근 거래', '같은 동네 신축 84㎡의 최근 실거래와 비교합니다'),
                 ('계약 조건', '계약금·중도금 조건과 판촉 혜택을 서면으로 확인합니다')):
        hline(d, y); y += 30
        d.text((M, y), k, font=font('xb', 38), fill=C['brass'], anchor='lt')
        y = text(d, (M, y + 58), v, font('m', 32), C['ink_soft'], maxw=W - 2 * M, lh=1.45) + 24
    text(d, (M, H - 250), f'출처: 각 단지 입주자모집공고·분양 홍보 페이지, KB부동산 일반거래가({F.D_DOT} 확인), 국토부 실거래. '
         '브동산 모형 추정치이며 투자 권유가 아닙니다. 분양 조건은 수시로 바뀌니 계약 전 공고와 분양 사무실 안내를 확인하세요.',
         font('r', 25), C['faint'], maxw=W - 2 * M, lh=1.5)
    return im

def next_card():
    if LOCKED: return next_card_locked()
    im, d = new(); chrome(im, d, 10, NCARD, LAB)
    y = head(d, '다음 행동', '전국 선착순 단지는\n줍줍찬스에서', y=200)
    y += 50
    d.rounded_rectangle((M, y, W - M, y + 120), radius=18, fill=C['brass_tint'], outline=C['brass'], width=2)
    d.text((W // 2, y + 60), 'brandongsan.com/jupjup', font=font('xb', 46), fill=C['brass_ink'], anchor='mm')
    y += 170
    y = text(d, (M, y), f'단지별 비교단지와 계산 과정은 브동산 홈페이지 {F.LABEL} TOP{F.N} 글에 있습니다.', font('m', 32), C['ink_soft'], maxw=W - 2 * M, lh=1.5)
    text(d, (M, H - 250), f'출처: 각 단지 입주자모집공고·분양 홍보 페이지, KB부동산 일반거래가({F.D_DOT} 확인), 국토부 실거래. '
         '브동산 모형 추정치이며 투자 권유가 아닙니다. 분양 조건은 수시로 바뀌니 계약 전 공고와 분양 사무실 안내를 확인하세요.',
         font('r', 25), C['faint'], maxw=W - 2 * M, lh=1.5)
    return im

def caption():
    top = D[0]
    tags = ' '.join('#' + t for t in META.get('tags', ['미분양아파트', '선착순분양', '브동산']))
    if LOCKED:
        return '\n'.join([
            f'청약통장 없이 고르는 {F.LABEL} 미분양 TOP5 ({F.D_DOT} 기준)',
            f'선착순 {F.N}곳 중 플러스 {F.NP}곳, 1위 {top["name"]} 예상 프리미엄 {F.fmt(top["final"])} ({verdict(top)}).',
            '단지별 비교단지와 계산 과정은 네이버 블로그 글에 정리했어요.', '', tags, '',
            '[올릴 때 메모]',
            '- 네이버 클립: 게시물(이미지)로 10장 올리고, 정보 스티커로 이 회차 네이버 블로그 글을 연결',
            '- 유튜브: 이미지 게시물(커뮤니티)로 10장(사이트 잠금 중이라 사이트 주소는 넣지 않음)', '',
            '[사진 출처] 조감도: 각 단지 공식 홈페이지·분양 홍보 페이지 CG'])
    return '\n'.join([
        f'청약통장 없이 고르는 {F.LABEL} 미분양 TOP5 ({F.D_DOT} 기준)',
        f'선착순 {F.N}곳 중 플러스 {F.NP}곳, 1위 {top["name"]} 예상 프리미엄 {F.fmt(top["final"])} ({verdict(top)}).',
        '단지별 계산 과정은 브동산 홈페이지에서 확인하세요.', '', tags, '',
        '[올릴 때 메모]',
        '- 네이버 클립: 게시물(이미지)로 10장 올리고, 정보 스티커로 이 회차 네이버 블로그 글을 연결',
        '- 유튜브: 이미지 게시물(커뮤니티)로 10장, 설명에 사이트 글 주소 한 줄',
        f'- 사이트 글: https://www.brandongsan.com/posts/{F.SLUG}.html', '',
        '[사진 출처] 조감도: 각 단지 분양 홍보 페이지(아파트투유·분양홈) CG'])

if __name__ == '__main__':
    cards = [cover(), howto()] + [rank_card(o, 3 + i) for i, o in enumerate(D[:5])] + [compare_card(), check_card(), next_card()]
    for i, im in enumerate(cards, 1):
        im.save(OUT + f'{i:02d}.png')
    open(OUT + '카드뉴스-캡션.txt', 'w', encoding='utf-8').write(caption() + '\n')
    print('cards', OUT, len(cards))
