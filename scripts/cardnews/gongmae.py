# -*- coding: utf-8 -*-
"""수도권 공매 주간 카드뉴스 — 10장(1080×1350, 흑백+황동). 네이버 클립 게시물·유튜브 이미지 게시물용.
사용: python3 scripts/cardnews/gongmae.py <주간 JSON> [출력 폴더]
구성: 표지 → 읽는 법 → 아파트 1·2·3위 → 오피스텔 1·2·3위 → 입찰 전 확인할 것 → 전체 순위 보기
- 숫자는 주간 JSON 값 그대로(계산 없음). 사진은 build_post.py가 받아 둔 온비드 물건 사진(posts/images/<slug>/p-*.jpg).
- 결과: <출력 폴더>/01.png … 10.png + 카드뉴스-캡션.txt
"""
import datetime as dt
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'gongmae'))
from cardkit import *  # noqa: F401,F403
from cardkit import C, M, W, H, band, chrome, fit, font, hline, new, text
from PIL import ImageDraw
from build_post import has_rtms, kb_asof_of, label, mdeals, mlabel, week_of_month, when, ymd_dot

ROOT = Path(__file__).resolve().parent.parent.parent
D = json.loads(Path(sys.argv[1]).read_text('utf-8'))
wk = D['week']
mon, sun = dt.date.fromisoformat(wk['start']), dt.date.fromisoformat(wk['end'])
SLUG = f"gongmae-{wk['label']}"
IMG = ROOT / 'posts' / 'images' / SLUG
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else f'/home/claude/work/cardnews/{SLUG}/')
OUT.mkdir(parents=True, exist_ok=True)
WL = week_of_month(mon)
SPAN = f'{mon.month}/{mon.day}~{sun.month}/{sun.day}'
LAB = f'수도권 공매 · {WL}'
TBK = D.get('top_by_kind') or {}
APT, OFFI = (TBK.get('아파트') or [])[:3], (TBK.get('오피스텔') or [])[:3]
NCARD = 4 + len(APT) + len(OFFI)
CREDIT = '사진: 온비드(한국자산관리공사)'
first = (APT or OFFI)[0]
KB_ASOF = kb_asof_of(TBK.get(k) or [] for k in ('아파트', '오피스텔'))
RT = has_rtms([APT, OFFI])  # KB 없이 국토부 실거래가로 맞춘 물건이 카드에 있는가(2026.12.4)


def photo(kind, i):
    p = IMG / f"p-{'apt' if kind == '아파트' else 'offi'}-{i}.jpg"
    return str(p) if p.exists() else None


def head(d, kicker, title, y=130):
    d.text((M, y), kicker, font=font('b', 30), fill=C['brass'], anchor='lt')
    return text(d, (M, y + 52), title, font('xb', 62), C['ink'], maxw=W - 2 * M, lh=1.22)


def cover():
    kind = '아파트' if APT else '오피스텔'
    p = photo(kind, 1)
    im = fit(p, W, H) if p else new()[0]
    band(im, 690, H, 0.9)
    d = ImageDraw.Draw(im)
    chrome(im, d, 1, NCARD, '', credit=CREDIT if p else None)
    d.text((M, 750), f'{SPAN} 입찰 · 온비드', font=font('b', 32), fill=C['brass'], anchor='lt')
    y = text(d, (M, 810), '다음 주 수도권 공매\n시세보다 싸게 나온 집', font('xb', 88), C['ink'], lh=1.17)
    text(d, (M, y + 20), f"아파트·오피스텔 TOP3 · 최저입찰가 ÷ {'시세' if RT else 'KB 시세'}", font('m', 36), C['ink_soft'])
    return im


def howto():
    im, d = new()
    chrome(im, d, 2, NCARD, LAB)
    y = head(d, '읽는 법', '숫자 두 개만\n보면 됩니다')
    rows = [('최저입찰가', '이번 회차에 써 낼 수 있는 가장 낮은 금액. 유찰될 때마다 감정가에서 내려갑니다'),
            (('시세의 몇 %', '같은 지번 단지·같은 전용면적의 KB 일반거래가(없으면 최근 12개월 국토부 실거래가)와 견준 값. 낮을수록 시세보다 싸게 시작합니다')
             if RT else ('KB 시세의 몇 %', '같은 지번 단지·같은 전용면적의 KB 일반거래가와 견준 값. 낮을수록 시세보다 싸게 시작합니다')),
            ('순위에 넣은 물건', f"감정가의 {(D.get('rules') or {}).get('top_min_lowest_to_apsl_pct', 50.0):g}% 이상으로 내려온 물건만. 그보다 더 내려간 물건은 사정이 있는 경우가 많아 뺐습니다")]
    y += 50
    for k, v in rows:
        hline(d, y)
        y += 34
        d.text((M, y), k, font=font('xb', 40), fill=C['brass'], anchor='lt')
        y = text(d, (M, y + 62), v, font('m', 34), C['ink_soft'], maxw=W - 2 * M, lh=1.45) + 30
    return im


def rank_card(kind, i, r, page):
    im, d = new()
    p = photo(kind, i)
    PH = 600
    if p:
        im.paste(fit(p, W, PH), (0, 0))
        band(im, 0, 100, 0.75)
    d = ImageDraw.Draw(im)
    chrome(im, d, page, NCARD, LAB, credit=CREDIT if p else None)
    place, name, area = label(r)
    m = r['market']
    y = PH + 36
    d.text((M, y), f'{kind} {i}위', font=font('xb', 42), fill=C['brass'], anchor='lt')
    y = text(d, (M, y + 60), name, font('xb', 54), C['ink'], maxw=W - 2 * M, lh=1.18)
    d.text((M, y + 4), f"{r.get('sido', '')[:2]} {place} · {area} · {r.get('prpt', '')}", font=font('m', 28), fill=C['ink_soft'], anchor='lt')
    y += 62
    d.text((M, y), f"최저입찰가 {r['lowest_txt']}", font=font('sb', 36), fill=C['ink'], anchor='lt')
    y += 58
    big = f"시세의 {m['lowest_to_market_pct']}%"
    d.text((M, y), big, font=font('xb', 92), fill=C['brass'], anchor='lt')
    y += 120
    d.text((M, y), f"{mlabel(m)} {m['median_txt']} · 감정가 {r['apsl_txt']}의 {r['lowest_to_apsl_pct']}%", font=font('m', 30), fill=C['ink_soft'], anchor='lt')
    y += 48
    if mdeals(m):  # 국토부 실거래가로 맞춘 물건은 거래 건수를 밝힌다
        d.text((M, y), f"{mdeals(m)} 기준 — 시세가 실제와 다를 수 있어요", font=font('m', 28), fill=C['ink_soft'], anchor='lt')
        y += 46
    d.text((M, y), f"입찰 마감 {when(r['bid_end'])} · 온비드 {r.get('cltrMngNo', '')}", font=font('m', 28), fill=C['faint'], anchor='lt')
    return im


def check_card(page):
    im, d = new()
    chrome(im, d, page, NCARD, LAB)
    y = head(d, '입찰 전 확인할 것', '싸게 나온 데는\n이유가 있을 수 있어요')
    rows = [('임차인·점유', '공고문의 임차인 현황과 배분요구. 보증금을 떠안는 물건인지 봅니다'),
            ('명도 책임', '낙찰 뒤 집을 비우게 하는 책임이 누구에게 있는지(공고문 표기)'),
            ('등기부·관리비', '말소되지 않는 권리, 밀린 관리비가 있는지'),
            ('보증금·잔금', '입찰보증금 비율과 잔금 기한. 대출이 되는지도 미리')]
    y += 40
    for k, v in rows:
        hline(d, y)
        y += 28
        d.text((M, y), k, font=font('xb', 38), fill=C['brass'], anchor='lt')
        y = text(d, (M, y + 56), v, font('m', 31), C['ink_soft'], maxw=W - 2 * M, lh=1.42) + 22
    return im


def next_card(page):
    im, d = new()
    chrome(im, d, page, NCARD, LAB)
    y = head(d, '전체 순위', '아파트·오피스텔\n10위까지는 브동산에서', y=200)
    y += 50
    d.rounded_rectangle((M, y, W - M, y + 120), radius=18, fill=C['brass_tint'], outline=C['brass'], width=2)
    d.text((W // 2, y + 60), 'brandongsan.com', font=font('xb', 50), fill=C['brass_ink'], anchor='mm')
    y += 170
    text(d, (M, y), '매주 금요일, 다음 주 입찰이 끝나는 수도권 공매를 정리합니다. 물건마다 사진·감정가·입찰 마감 시각을 함께 실어요.',
         font('m', 32), C['ink_soft'], maxw=W - 2 * M, lh=1.5)
    text(d, (M, H - 250), f"출처: 한국자산관리공사 온비드 공매 물건·사진({D['collected_at'][:10].replace('-', '.')} 수집), KB부동산 일반거래가({KB_ASOF} 기준)" + (", 국토부 실거래가" if RT else "") + ". "
         + ('시세는 같은 지번 단지·같은 전용면적 KB 값(없으면 최근 12개월 실거래가 중앙값)이며' if RT else '시세는 같은 지번 단지·같은 전용면적 값이며') + ' 층·향·상태는 반영하지 않았습니다. 정보 제공용이며 투자 권유가 아닙니다. 브동산은 물건의 권리를 판단하지 않습니다.',
         font('r', 25), C['faint'], maxw=W - 2 * M, lh=1.5)
    return im


def caption():
    a1 = APT[0] if APT else None
    o1 = OFFI[0] if OFFI else None
    ln = [f'다음 주 수도권 공매, 시세보다 싸게 나온 집 ({WL}, {SPAN} 입찰)']
    if a1:
        ln.append(f"아파트 1위 {label(a1)[1]}({label(a1)[0]}) 최저입찰가 {a1['lowest_txt']}, {mlabel(a1['market'])}의 {a1['market']['lowest_to_market_pct']}%.")
    if o1:
        ln.append(f"오피스텔 1위 {label(o1)[1]}({label(o1)[0]}) 최저입찰가 {o1['lowest_txt']}, {mlabel(o1['market'])}의 {o1['market']['lowest_to_market_pct']}%.")
    ln += ['입찰 전 공고문의 임차인·명도 조건을 꼭 확인하세요. 10위까지는 브동산 홈페이지에서.', '',
           '#공매 #온비드 #수도권공매 #아파트공매 #오피스텔공매 #부동산 #브동산', '',
           '[올릴 때 메모]',
           f'- 네이버 클립: 게시물(이미지)로 {NCARD}장 올리고, 정보 스티커로 이번 주 공매 네이버 블로그 글을 연결',
           f'- 유튜브: 이미지 게시물(커뮤니티)로 {NCARD}장, 설명에 사이트 글 주소 한 줄',
           f'- 사이트 글: https://www.brandongsan.com/posts/{SLUG}.html', '',
           '[사진 출처] 온비드(한국자산관리공사) 공매 물건 사진 — 출처 표기를 지우지 마세요']
    return '\n'.join(ln)


if __name__ == '__main__':
    cards = [cover(), howto()]
    pg = 3
    for kind, v in (('아파트', APT), ('오피스텔', OFFI)):
        for i, r in enumerate(v, 1):
            cards.append(rank_card(kind, i, r, pg))
            pg += 1
    cards += [check_card(pg), next_card(pg + 1)]
    for i, im in enumerate(cards, 1):
        im.save(OUT / f'{i:02d}.png')
    (OUT / '카드뉴스-캡션.txt').write_text(caption() + '\n', 'utf-8')
    print('cards', OUT, len(cards))
