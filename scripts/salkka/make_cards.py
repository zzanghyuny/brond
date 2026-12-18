#!/usr/bin/env python3
"""살까말까 판정 — 카드 이미지 생성기 (샘플: 가습기).

데이터(DATA)만 바꾸면 7장의 카드가 폭 1000px PNG로 나온다.
사용: python3 make_cards.py [출력폴더]
"""
import sys, html, pathlib
from playwright.sync_api import sync_playwright

import json
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'img')
DATA_FILE = sys.argv[2] if len(sys.argv) > 2 else None
OUT.mkdir(parents=True, exist_ok=True)

INK, BRASS, BRASS_BG, GRAY, LINE = '#111111', '#C8A45C', '#FBF7EC', '#777777', '#E3E3E3'
VERDICTS = {'사도 돼요': BRASS, '따져 보고 사요': INK}  # 판정 2가지 (2026.12.18 Paul)

DATA = {
    'no': '샘플',
    'sample': True,  # True면 카드 오른쪽 위에 '예시 수치' 표시
    'category': '가습기',
    'product': '○○ 복합식 가습기 4.5L',
    'verdict': '따져 보고 사요',  # 사도 돼요 / 따져 보고 사요
    'verdict_line': '침실·아이방엔 충분, 거실용으론 가습량이 모자라요',
    'review_meta': '구매자 리뷰 20개 정리 · 평균 ★4.6 (리뷰 3,214개) · 2026.12 수집',
    'specs': [
        ('방식', '복합식 (가열 + 초음파)'),
        ('물통', '4.5L'),
        ('가습량', '최대 350mL/h'),
        ('적정 공간', '약 20㎡ (6평) 안팎'),
        ('소비전력', '가열 시 최대 110W'),
        ('소음', '최소 28dB (제조사 표기)'),
        ('크기 · 무게', '24×24×33cm · 2.3kg'),
        ('가격대', '7만 원대'),
    ],
    'spec_note': '제조사 상품정보 기준 · 2026.12 확인',
    'pros': [('밤에 틀어도 조용하다', 13), ('물통째 씻을 수 있어 관리가 쉽다', 9), ('디자인이 깔끔하다', 7)],
    'cons': [('넓은 거실은 습도가 잘 안 오른다', 6), ('물통이 작아 아침이면 비어 있다', 5), ('표시등이 밤에 밝다', 4)],
    'compare': {
        'head': ['제품', '방식', '물통', '가습량', '가격대', '평점'],
        'rows': [
            ['이번 제품', '복합식', '4.5L', '350mL', '7만', '4.6'],
            ['B 제품', '초음파식', '3.0L', '250mL', '3만', '4.5'],
            ['C 제품', '가열식', '3.5L', '400mL', '5만', '4.7'],
            ['D 제품', '기화식', '4.0L', '400mL', '15만', '4.6'],
            ['E 제품', '복합식', '6.0L', '500mL', '12만', '4.7'],
        ],
        'note': '네이버 쇼핑 판매 많은 순 상위 제품 · 가습량은 시간당 최대 · 2026.12 기준',
    },
    'fit': ['침실·아이방처럼 20㎡ 안팎 공간', '자는 동안 소리에 예민한 분', '매일 물통을 씻을 수 있는 분'],
    'unfit': ['30㎡ 넘는 거실 한 대로 끝내려는 분', '물 보충을 하루 한 번 이상 하기 싫은 분'],
}

if DATA_FILE:
    DATA = json.load(open(DATA_FILE, encoding='utf-8'))

# 한국소비자원 「가습기 13개 제품 비교정보」 (2025.10.30, 정책브리핑 공공누리 1유형 텍스트)
KCA = {
    'cost': [  # 방식, 연간 유지관리비용 최소, 최대(원)
        ('초음파식', 4640, 6420), ('기화식', 5330, 108330), ('가열식', 72750, 91070), ('복합식', 15780, 189290)],
    'output': [('초음파식', 267), ('기화식', 433), ('가열식', 499), ('복합식', 606)],  # 방식별 최고 제품 mL/h
    'src': '한국소비자원 가습기 13개 제품 비교정보 (2025.10.30)',
}

FONT = "'Noto Sans CJK KR','Noto Sans KR',sans-serif"
e = html.escape


def frame(body, label='살까말까', sample=DATA['sample']):
    tag = '<span class="tag">예시 수치</span>' if sample else ''
    return f'''<div class="card"><div class="top"><span class="lab">{label}</span>{tag}
<span class="wm"><b>브</b>동산</span></div>{body}</div>'''


def verdict_color(v):
    return VERDICTS[v]


def c_verdict(d):
    col = verdict_color(d['verdict'])
    return frame(f'''<div class="cat">{e(d['category'])}</div>
<div class="prod">{e(d['product'])}</div>
<div class="badge" style="background:{col}">{e(d['verdict'])}</div>
<div class="vline">{e(d['verdict_line'])}</div>
<div class="rule"></div><div class="meta">{e(d['review_meta'])}</div>''')


def c_verdict_photo(d):
    import base64
    b64 = base64.b64encode(open(d['photo'], 'rb').read()).decode()
    col = verdict_color(d['verdict'])
    return frame(f'''<div class="vp"><div class="vt"><div class="cat">{e(d['category'])}</div>
<div class="prod" style="font-size:52px">{e(d['product'])}</div>
<div class="badge" style="background:{col}">{e(d['verdict'])}</div>
<div class="vline" style="font-size:38px">{e(d['verdict_line'])}</div></div>
<div class="vi" style="background-image:url(data:image/jpeg;base64,{b64})"></div></div>
<div class="rule" style="margin-top:36px"></div><div class="meta">{e(d['review_meta'])}</div>
<div class="meta" style="font-size:24px;margin-top:6px">사진: {e(d.get('photo_src', ''))}</div>''')


def c_spec(d):
    rows = ''.join(f'<div class="sk">{e(k)}</div><div class="sv">{e(v)}</div>' for k, v in d['specs'])
    return frame(f'''<div class="h">스펙 한눈에</div><div class="sub">{e(d['product'])}</div>
<div class="spec">{rows}</div><div class="note">{e(d['spec_note'])}</div>''')


def c_reviews(d):
    def bars(items, color):
        return ''.join(f'''<div class="bl">{e(t)}</div><div class="bw"><div class="bf" style="width:{n / 20 * 100:.0f}%;background:{color}"></div>
<span class="bn">{n}<small>/20</small></span></div>''' for t, n in items)
    return frame(f'''<div class="h">리뷰 20개, 이렇게 말해요</div>
<div class="sub">최신순 15개 + 낮은 별점 5개 · 몇 개에서 말했는지</div>
<div class="sec"><span class="dot" style="background:{BRASS}"></span>좋았던 점</div>{bars(d['pros'], BRASS)}
<div class="sec"><span class="dot" style="background:#555"></span>아쉬운 점</div>{bars(d['cons'], '#555')}''')


def c_compare(d):
    c = d['compare']
    th = ''.join(f'<th>{e(h)}</th>' for h in c['head'])
    trs = ''.join('<tr class="me">' + ''.join(f'<td>{e(x)}</td>' for x in r) + '</tr>' if i == 0 else
                  '<tr>' + ''.join(f'<td>{e(x)}</td>' for x in r) + '</tr>' for i, r in enumerate(c['rows']))
    return frame(f'''<div class="h">{e(c.get('title', '판매 상위 제품과 비교'))}</div>
<table class="cmp"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>
<div class="note">{e(c['note'])}</div>''')


def c_fit(d):
    li = lambda xs, m: ''.join(f'<li><span class="mk">{m}</span>{e(x)}</li>' for x in xs)
    return frame(f'''<div class="h">이런 분께 맞아요</div><ul class="fit">{li(d['fit'], '✓')}</ul>
<div class="h" style="margin-top:44px">이런 분은 한 번 더 따져 보세요</div><ul class="fit no">{li(d['unfit'], '✕')}</ul>''')


def c_price(d):
    pr = d['price']
    rows = ''.join(f'<div class="sk">{e(k)}</div><div class="sv"{" style=\"color:%s\"" % BRASS if i == len(pr['rows']) - 1 else ""}>{e(v)}</div>' for i, (k, v) in enumerate(pr['rows']))
    ev = f'<div class="me">{e(pr["event"]).replace(chr(10), "<br>")}</div>' if pr.get('event') else ''
    return frame(f'''<div class="h">가격 한눈에</div><div class="sub">{e(d['product'])}</div>
<div class="spec" style="grid-template-columns:290px 1fr">{rows}</div>{ev}<div class="note">{e(pr['note'])}</div>''')


def c_types(_):
    # 방식별 원리 그림 (단순 도형)
    svg = {
        '초음파식': '''<rect x="30" y="70" width="100" height="60" rx="8" fill="#fff" stroke="#111" stroke-width="4"/>
<path d="M50 118 q10-8 20 0 t20 0 t20 0" fill="none" stroke="#111" stroke-width="4"/>
<circle cx="80" cy="44" r="5" fill="#bbb"/><circle cx="64" cy="30" r="4" fill="#bbb"/><circle cx="96" cy="26" r="6" fill="#bbb"/><circle cx="80" cy="12" r="4" fill="#bbb"/>''',
        '가열식': f'''<rect x="30" y="70" width="100" height="60" rx="8" fill="#fff" stroke="#111" stroke-width="4"/>
<path d="M45 122 h70" stroke="{BRASS}" stroke-width="8" stroke-linecap="round"/>
<path d="M62 58 q-10-14 0-28 q10-14 0-28 M80 58 q-10-14 0-28 q10-14 0-28 M98 58 q-10-14 0-28 q10-14 0-28" fill="none" stroke="#999" stroke-width="4"/>''',
        '기화식': '''<rect x="30" y="70" width="100" height="60" rx="8" fill="#fff" stroke="#111" stroke-width="4"/>
<rect x="58" y="40" width="44" height="70" fill="#E8E8E8" stroke="#111" stroke-width="3"/>
<path d="M58 52 h44 M58 64 h44 M58 76 h44 M58 88 h44" stroke="#999" stroke-width="2"/>
<path d="M80 30 v-22 M70 16 l10-10 l10 10" fill="none" stroke="#111" stroke-width="4"/>''',
        '복합식': f'''<rect x="30" y="70" width="100" height="60" rx="8" fill="#fff" stroke="#111" stroke-width="4"/>
<path d="M45 122 h70" stroke="{BRASS}" stroke-width="8" stroke-linecap="round"/>
<path d="M50 104 q10-8 20 0 t20 0 t20 0" fill="none" stroke="#111" stroke-width="4"/>
<circle cx="80" cy="44" r="5" fill="#bbb"/><circle cx="64" cy="30" r="4" fill="#bbb"/><circle cx="96" cy="26" r="6" fill="#bbb"/>''',
    }
    txt = {
        '초음파식': ('진동으로 물을 잘게 쪼개 차가운 안개로', '전기 적게 · 물통 위생 관리가 관건'),
        '가열식': ('히터로 물을 끓여 수증기로', '가습량 큼 · 전기요금↑ · 뜨거운 증기 주의'),
        '기화식': ('젖은 필터에 바람을 불어 자연 증발', '과습 적음 · 필터 교체비'),
        '복합식': ('물을 데운 뒤 초음파로 내보냄', '가습량 큼 · 제품마다 유지비 차이 큼'),
    }
    cells = ''.join(f'''<div class="ty"><svg viewBox="0 0 160 140" width="160" height="140">{svg[k]}</svg>
<div class="tn">{k}</div><div class="tp">{txt[k][0]}</div><div class="tc">{txt[k][1]}</div></div>''' for k in svg)
    return frame(f'''<div class="h">가습기, 방식부터 고르세요</div>
<div class="sub">물을 어떻게 공기 중으로 보내느냐가 다릅니다</div><div class="types">{cells}</div>''', sample=False)


def c_kca(d):
    mx = max(x[2] for x in KCA['cost'])
    hl = d['specs'][0][1].split()[0]  # 이번 제품 방식
    rows = ''
    for nm, lo, hi in KCA['cost']:
        col = BRASS if nm == hl else '#999'
        l, w = lo / mx * 100, max((hi - lo) / mx * 100, 0.8)
        rows += f'''<div class="kl">{nm}</div><div class="kw"><div class="kb" style="left:{l:.1f}%;width:{w:.1f}%;background:{col}"></div></div>
<div class="kv">{lo / 10000:.1f}~{hi / 10000:.1f}만</div>'''
    omx = max(v for _, v in KCA['output'])
    outs = ''.join(f'''<div class="kl">{nm}</div><div class="kw"><div class="kb" style="left:0;width:{v / omx * 100:.0f}%;background:{BRASS if nm == hl else '#999'}"></div></div>
<div class="kv">{v}mL</div>''' for nm, v in KCA['output'])
    return frame(f'''<div class="h">공식 시험으로 본 방식별 차이</div>
<div class="sub">한국소비자원이 13개 제품을 시험한 결과</div>
<div class="sec">1년 유지관리비 (전기요금 + 필터)</div><div class="kg">{rows}</div>
<div class="sec">시간당 가습량 (방식별 가장 많은 제품)</div><div class="kg">{outs}</div>
{('<div class="me">' + e(d['kca_me']) + '</div>') if d.get('kca_me') else ''}
<div class="note">기화·복합식 최고값에는 공기청정 필터 교체비가 포함 · 출처 {KCA['src']}</div>''', sample=False)


def c_check(_):
    items = [
        ('방 크기', '가습량(mL/h)이 우리 방에 맞는지 — 같은 가습기도 거실과 침실은 다릅니다'),
        ('1년 유지비', '초음파식 연 4천~6천 원대, 가열식 연 7만~9만 원대'),
        ('밤 소음', '가열식은 물이 끓을 때 52~55dB까지 올라갑니다'),
        ('세척 구조', '물통·수조가 통째로 분리되는지'),
        ('화상 위험', '가열식 증기는 99℃ — 아이·반려동물 손 닿는 곳은 피하기'),
    ]
    li = ''.join(f'<li><span class="num">{i}</span><div><b>{e(a)}</b><br><span>{e(b)}</span></div></li>'
                 for i, (a, b) in enumerate(items, 1))
    return frame(f'''<div class="h">사기 전에 5가지만 체크</div><ol class="chk">{li}</ol>
<div class="note">수치 출처 {KCA['src']}</div>''', sample=False)


CARDS = [('01_판정카드', lambda d: c_verdict_photo(d) if d.get('photo') else c_verdict(d)), ('02_스펙카드', c_spec), ('03_리뷰20', c_reviews), ('04_맞는분',
         c_fit), ('05_방식원리', c_types), ('06_소비자원시험', c_kca), ('07_비교표', c_compare), ('08_체크5', c_check), ('09_가격', c_price)]

CSS = f'''*{{box-sizing:border-box;margin:0;padding:0}}body{{background:#fff;font-family:{FONT};color:{INK};word-break:keep-all;}}
.card{{width:1000px;padding:60px 64px 56px;background:#fff;}}
.top{{display:flex;align-items:center;gap:16px;border-bottom:3px solid {INK};padding-bottom:22px;margin-bottom:44px}}
.lab{{font-size:28px;font-weight:700;letter-spacing:.04em}}.lab::before{{content:"";display:inline-block;width:14px;height:14px;background:{BRASS};margin-right:12px;vertical-align:2px}}
.tag{{font-size:24px;color:#fff;background:#999;padding:4px 12px;border-radius:4px}}
.wm{{margin-left:auto;font-size:34px;font-weight:300;letter-spacing:-.02em}}.wm b{{font-weight:900}}
.cat{{font-size:30px;color:{GRAY};margin-bottom:10px}}.prod{{font-size:60px;font-weight:900;line-height:1.25;letter-spacing:-.02em;margin-bottom:44px}}
.badge{{display:inline-block;color:#fff;font-size:56px;font-weight:900;padding:14px 40px;border-radius:999px;margin-bottom:30px}}
.vline{{font-size:44px;font-weight:700;line-height:1.45;letter-spacing:-.02em}}
.vp{{display:flex;gap:36px;align-items:stretch}}.vt{{flex:1 1 0}}.vi{{flex:0 0 330px;min-height:560px;border-radius:14px;background-size:cover;background-position:58% 50%}}
.rule{{height:2px;background:{LINE};margin:48px 0 26px}}.meta{{font-size:28px;color:{GRAY}}}
.h{{font-size:48px;font-weight:900;letter-spacing:-.02em;margin-bottom:12px}}.sub{{font-size:30px;color:{GRAY};margin-bottom:36px}}
.spec{{display:grid;grid-template-columns:230px 1fr;border-top:2px solid {INK}}}
.sk,.sv{{font-size:34px;padding:24px 4px;border-bottom:1px solid {LINE}}}.sk{{color:{GRAY}}}.sv{{font-weight:700}}
.note{{font-size:28px;color:#888;margin-top:30px;line-height:1.5}}
.sec{{font-size:34px;font-weight:700;margin:34px 0 18px;display:flex;align-items:center}}.dot{{width:16px;height:16px;border-radius:50%;margin-right:14px}}
.bl{{font-size:32px;margin:14px 0 10px}}.bw{{position:relative;height:44px;background:#F2F2F2;border-radius:6px;margin-bottom:10px}}
.bf{{height:100%;border-radius:6px}}.bn{{position:absolute;right:14px;top:0;line-height:44px;font-size:32px;font-weight:900}}.bn small{{font-size:24px;color:{GRAY};font-weight:400}}
.cmp{{width:100%;border-collapse:collapse;font-size:28px;text-align:center;border-top:2px solid {INK}}}
.cmp th{{font-weight:700;color:{GRAY};padding:20px 4px;border-bottom:1px solid {LINE}}}.cmp td{{padding:24px 4px;border-bottom:1px solid {LINE}}}
.cmp tr.me td{{background:{BRASS_BG};font-weight:900}}.cmp tr.me td:first-child{{box-shadow:inset 6px 0 0 {BRASS}}}
.fit{{list-style:none}}.fit li{{font-size:38px;padding:22px 0;border-bottom:1px solid {LINE};display:flex;gap:22px;align-items:center}}
.mk{{width:52px;height:52px;flex:none;border-radius:50%;background:{BRASS};color:#fff;font-weight:900;display:flex;align-items:center;justify-content:center;font-size:30px}}
.fit.no .mk{{background:#555}}
.types{{display:grid;grid-template-columns:1fr 1fr;gap:28px}}.ty{{border:2px solid {LINE};border-radius:14px;padding:26px 24px}}
.tn{{font-size:38px;font-weight:900;margin:10px 0 8px}}.tp{{font-size:29px;line-height:1.45;margin-bottom:12px}}.tc{{font-size:28px;color:{GRAY};line-height:1.45}}
.kg{{display:grid;grid-template-columns:150px 1fr 200px;align-items:center;row-gap:20px;column-gap:18px}}
.kl{{font-size:32px;font-weight:700}}.kw{{position:relative;height:36px;background:#F2F2F2;border-radius:6px}}.kb{{position:absolute;top:0;height:100%;border-radius:6px}}
.kv{{font-size:30px;font-weight:700;text-align:right}}
.me{{margin-top:34px;background:{BRASS_BG};border-left:8px solid {BRASS};padding:22px 26px;font-size:32px;font-weight:700;line-height:1.45}}
.chk{{list-style:none}}.chk li{{display:flex;gap:26px;padding:24px 0;border-bottom:1px solid {LINE};font-size:30px;line-height:1.5}}
.chk b{{font-size:36px}}.chk span{{color:#444}}.num{{flex:none;width:56px;height:56px;border-radius:50%;border:3px solid {BRASS};color:{BRASS};font-weight:900;font-size:30px;display:flex;align-items:center;justify-content:center;margin-top:4px}}
'''

if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1000, 'height': 800})
        for name, fn in CARDS:
            pg.set_content(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{fn(DATA)}</body></html>')
            pg.locator('.card').screenshot(path=str(OUT / f'{name}.png'))
            print(name)
        b.close()
