# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.02 메인 영상(16:9) — 브랜드는 왜 매장을 미술관처럼 만들까?"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK
from PIL import ImageDraw
import vid, ov, gfx02
from vid import layer, ease

W, H = 1920, 1080
C = WK + '/src/commons/'; P = WK + '/src/pexels/'
I = lambda fn, **k: dict(k='img', fn=fn, **k)
A = lambda fn, **k: dict(k='anim', fn=fn, **k)
LABEL = 'BRAND INSIGHT  EP.02'


def chart(fn, box=(150, 70, 1770, 960), dur=3.0, s=1.05, vertical=False):
    """gfx02 그림을 어두운 판 위에 그리며 막대가 자라나게."""
    x0, y0, x1, y1 = box
    def f(t):
        im = layer(W if not vertical else 1080, H if not vertical else 1920)
        ImageDraw.Draw(im).rounded_rectangle(box, radius=24, fill=(8, 8, 9, 220))
        ch = fn('dark', int(x1 - x0 - 40), int(y1 - y0 - 30), prog=ease(t / dur), fam='pt', s=s, bg=False, title=True, src=False)
        im.alpha_composite(ch, (int(x0 + 20), int(y0 + 15)))
        return im
    return f


S = [
 # Hook
 dict(bg=('video', P + 'mall_a.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면 · 더현대 서울 아님) · 출처: 현대백화점(2021.2)',
      lines=[('2021년 여의도의 한 백화점이 팔 자리를 절반으로 줄였습니다.', '이천이십일 년, 여의도의 한 백화점이 팔 자리를 절반으로 줄였습니다.')],
      ov=[I(lambda: ov.stat(W, H, [('51%', '더현대 서울 · 영업면적 가운데 매장 면적')], x=120, y=300), at=0, delay=0.6)], tail=1.0),
 dict(bg=('video', P + 'gal_a.mp4', 1.0), grade=0.45, credit='영상: Pexels (자료 화면)',
      lines=[('그런데 33개월 만에 연매출 1조 원. 국내 백화점 최단 기록입니다.', '그런데 삼십삼 개월 만에 연매출 일조 원. 국내 백화점 최단 기록입니다.'),
             ('브랜드는 왜 매장을 미술관처럼 만들까요?', '브랜드는 왜 매장을 미술관처럼 만들까요?')],
      ov=[I(lambda: ov.title(W, H, '브랜드는 왜 매장을\n미술관처럼 만들까?', 'BRAND INSIGHT EP.02 · 브랜드의 비밀', y=330, size=104), at=1)], tail=1.0),
 # Background
 dict(bg=('video', P + 'online_a.mp4', 0.5), grade=0.55, credit='영상: Pexels (자료 화면) · 출처: 국가데이터처 2025년 연간 온라인쇼핑 동향(2026.2.2)',
      lines=[('지난해 국내 온라인 쇼핑은 272조 원. 사는 일은 이미 화면으로 넘어갔습니다.', '지난해 국내 온라인 쇼핑은 이백칠십이조 원. 사는 일은 이미 화면으로 넘어갔습니다.')],
      ov=[I(lambda: ov.stat(W, H, [('272조원', '2025 온라인쇼핑 거래액 · 증가율 4.9%는 역대 최저')], x=1000, y=300), at=0, delay=0.8)]),
 dict(bg=('video', P + 'shop_b.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[('그럼 매장은 무엇으로 버틸까요?', '그럼 매장은 무엇으로 버틸까요?'),
             ('화면이 줄 수 없는 것, 몸으로 겪는 경험입니다.', '화면이 줄 수 없는 것, 몸으로 겪는 경험입니다.')],
      ov=[I(lambda: ov.chip(W, H, '경험 마케팅', 'Experiential Marketing', y=330), at=1)]),
 # Case A 더현대 서울
 dict(bg=('video', P + 'mall_c.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면 · 더현대 서울 아님) · 출처: 현대백화점(2021.2)',
      lines=[('더현대 서울은 건물 가운데를 천장까지 뚫어 햇빛을 들였고,', '더현대 서울은 건물 가운데를 천장까지 뚫어 햇빛을 들였고,'),
             ('5층에는 나무 30여 그루를 심은 1,000평짜리 실내 정원을 만들었습니다.', '오층에는 나무 서른 그루 남짓을 심은 천 평짜리 실내 정원을 만들었습니다.')],
      ov=[I(lambda: ov.title(W, H, 'CASE A · 더현대 서울', None, y=130, size=44, align='left', x=110), at=0),
          I(lambda: ov.stat(W, H, [('3,300㎡', '5층 실내 정원 · 층고 20m')], x=120, y=300), at=1)]),
 dict(bg=('color',), credit='출처: 현대백화점(2021.2) · 브동산 자체 제작',
      lines=[('같은 회사 다른 점포의 매장 비중은 평균 65%.', '같은 회사 다른 점포의 매장 비중은 평균 육십오 퍼센트.'),
             ('더현대 서울은 51%. 팔 자리를 일부러 줄인 겁니다.', '더현대 서울은 오십일 퍼센트. 팔 자리를 일부러 줄인 겁니다.')],
      ov=[A(chart(gfx02.floor_chart, box=(150, 120, 1770, 900), s=1.15), at=0.15)], chrome=True),
 dict(bg=('color',), credit='출처: 현대백화점 발표(뉴시스·더팩트 2023.12.3) · 2023년은 12월 2일까지 누적',
      lines=[('결과는 첫해 6,700억, 이듬해 9,509억, 그리고 33개월 만에 1조 원.', '결과는 첫해 육천칠백억, 이듬해 구천오백구억, 그리고 삼십삼 개월 만에 일조 원.'),
             ('2년 동안 이틀에 한 번꼴로 팝업을 열었고, 2년 반 만에 1억 명이 다녀갔습니다.', '이 년 동안 이틀에 한 번꼴로 팝업을 열었고, 이 년 반 만에 일억 명이 다녀갔습니다.')],
      ov=[A(chart(gfx02.sales_chart, box=(150, 60, 1770, 930), s=1.12), at=0.15)]),
 # Case B 프라다
 dict(bg=('video', P + 'arch_a.mp4', 1.0), grade=0.45, credit='영상: Pexels (자료 화면 · 프라다 매장 아님) · 출처: Prada·OMA',
      lines=[('2001년 프라다는 뉴욕의 옛 구겐하임 미술관 자리에 매장을 열었습니다.', '이천일 년 프라다는 뉴욕의 옛 구겐하임 미술관 자리에 매장을 열었습니다.'),
             ('한가운데 나무 계단은 평소엔 진열대, 펼치면 공연 무대와 객석이 됩니다.', '한가운데 나무 계단은 평소엔 진열대, 펼치면 공연 무대와 객석이 됩니다.')],
      ov=[I(lambda: ov.title(W, H, 'CASE B · 프라다 에피센터', None, y=130, size=44, align='left', x=110), at=0),
          I(lambda: ov.chip(W, H, '부티크 · 갤러리 · 공연장', 'OMA가 설명한 뉴욕 에피센터(2001)', x=120, y=280), at=1)]),
 dict(bg=('image', C + 'prada_aoyama.jpg', (1.0, 1.1), 1.0, 0.35), grade=0.55, credit='사진: Facial expression, Wikimedia Commons (CC BY-SA 4.0) · 프라다 아오야마(도쿄, 2003)',
      lines=[('설계한 렘 콜하스는 쇼핑을 마지막 남은 공공 활동이라고 봤습니다.', '설계한 렘 콜하스는 쇼핑을 마지막 남은 공공 활동이라고 봤습니다.'),
             ('2003년 도쿄 매장은 건물 전체를 유리 조각처럼 지었죠.', '이천삼 년 도쿄 매장은 건물 전체를 유리 조각처럼 지었죠.')],
      ov=[I(lambda: ov.quote(W, H, '“쇼핑은 아마도\n마지막 남은 공공 활동”', '렘 콜하스 · OMA', y=290), at=0, until=0)]),
 # Case C 애플
 dict(bg=('image', C + 'apple_mbs.jpg', (1.0, 1.12), 0.4, 0.5), grade=0.6, credit='사진: Diego Delso(delso.photo), Wikimedia Commons (CC BY-SA 4.0) · 출처: Apple Newsroom 2017·2020',
      lines=[('애플은 2017년, 495개 매장 전체에서 무료 수업을 시작했습니다.', '애플은 이천십칠 년, 사백구십오 개 매장 전체에서 무료 수업을 시작했습니다.'),
             ('목표는 현대판 타운 스퀘어, 누구나 오는 동네 광장이었죠.', '목표는 현대판 타운 스퀘어, 누구나 오는 동네 광장이었죠.'),
             ('싱가포르 매장은 아예 물 위에 띄운 유리 돔입니다.', '싱가포르 매장은 아예 물 위에 띄운 유리 돔입니다.')],
      ov=[I(lambda: ov.title(W, H, 'CASE C · 애플', None, y=130, size=44, align='left', x=110), at=0),
          I(lambda: ov.stat(W, H, [('495개', '매장 전체 · Today at Apple 무료 수업(2017)')], x=1040, y=260), at=0, delay=0.8, until=0),
          I(lambda: ov.chip(W, H, '“현대판 타운 스퀘어”', '앤젤라 아렌츠 · 애플 리테일 총괄(2017)', x=1040, y=260), at=1, until=1)]),
 # Theory
 dict(bg=('color',), credit='Mehrabian & Russell (1974) · Donovan & Rossiter (1982) Journal of Retailing',
      lines=[('왜 통할까요? 1974년 심리학 연구는 순서를 이렇게 정리합니다.', '왜 통할까요? 천구백칠십사 년 심리학 연구는 순서를 이렇게 정리합니다.'),
             ('빛과 소리, 공간이 감정을 만들고, 그 감정이 행동을 만든다.', '빛과 소리, 공간이 감정을 만들고, 그 감정이 행동을 만든다.'),
             ('매장에서 즐거웠던 사람은 더 오래 머물고, 더 쓰고, 다시 옵니다.', '매장에서 즐거웠던 사람은 더 오래 머물고, 더 쓰고, 다시 옵니다.')],
      ov=[A(chart(gfx02.sor, box=(150, 90, 1770, 900), dur=3.6, s=1.12), at=0.15)]),
 dict(bg=('color',), credit='Pine & Gilmore (1998) Harvard Business Review',
      lines=[('커피로 보면 더 쉽습니다. 원두는 한 잔에 1~2센트, 포장하면 5~25센트.', '커피로 보면 더 쉽습니다. 원두는 한 잔에 일에서 이 센트, 포장하면 오에서 이십오 센트.'),
             ('카페에서 내려 주면 수고에, 특별한 기억이 되면 경험에 값을 냅니다.', '카페에서 내려 주면 수고에, 특별한 기억이 되면 경험에 값을 냅니다.'),
             ('경험 경제. 기억 자체가 상품이 된다는 뜻입니다.', '경험 경제. 기억 자체가 상품이 된다는 뜻입니다.')],
      ov=[A(chart(gfx02.ladder, box=(150, 60, 1770, 930), dur=3.6, s=1.12), at=0.15)]),
 # Limits
 dict(bg=('video', P + 'neon_a.mp4', 1.0), grade=0.55, credit='영상: Pexels (자료 화면 · 젠틀몬스터 매장 아님) · 출처: 딜사이트 2026.7',
      lines=[('하지만 멋진 공간이 매출을 보장하지는 않습니다.', '하지만 멋진 공간이 매출을 보장하지는 않습니다.'),
             ('매장을 설치미술처럼 꾸미는 젠틀몬스터의 운영사는 지난해 영업이익이 24% 줄었습니다.', '매장을 설치미술처럼 꾸미는 젠틀몬스터의 운영사는 지난해 영업이익이 이십사 퍼센트 줄었습니다.')],
      ov=[I(lambda: ov.title(W, H, 'CASE D · 젠틀몬스터', None, y=130, size=44, align='left', x=110), at=1),
          I(lambda: ov.stat(W, H, [('−24.3%', '아이아이컴바인드 2025 영업이익 · 매출 −2.1%')], x=120, y=300), at=1, delay=0.8)]),
 dict(bg=('video', P + 'cafe_a.mp4', 1.0), grade=0.6, credit='영상: Pexels (자료 화면) · 출처: Modern Retail 2022.3.2',
      lines=[('체험 매장 b8ta는 방문객이 끊기자 2022년 미국 매장을 모두 닫았습니다.', '체험 매장 베타는 방문객이 끊기자 이천이십이 년 미국 매장을 모두 닫았습니다.'),
             ('공간은 사람이 다시 와야 의미가 있습니다.', '공간은 사람이 다시 와야 의미가 있습니다.')],
      ov=[I(lambda: ov.stat(W, H, [('−98%', 'b8ta 일부 매장 방문객(팬데믹, 정점 대비 최대)')], x=120, y=300), at=0, delay=0.6)]),
 # Ending
 dict(bg=('video', P + 'showroom_a.mp4', 0.5), grade=0.5, credit='영상: Pexels (자료 화면 · 견본주택 아님)',
      lines=[('아파트 견본주택도 같은 원리입니다. 집보다 먼저, 그 집에 사는 나를 보여 주죠.', '아파트 견본주택도 같은 원리입니다. 집보다 먼저, 그 집에 사는 나를 보여 주죠.'),
             ('그래서 연출을 걷어 내고, 기본형 평면과 실제 마감재를 따로 봐야 합니다.', '그래서 연출을 걷어 내고, 기본형 평면과 실제 마감재를 따로 봐야 합니다.')],
      ov=[I(lambda: ov.chip(W, H, '견본주택 = 점포 분위기', 'Atmospherics · Kotler 1973', y=300), at=0, delay=1.0)]),
 dict(bg=('video', P + 'gal_c.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[('공간은 감정을 움직입니다. 하지만 값은 그 감정이 오래갈 이유로 매겨집니다.', '공간은 감정을 움직입니다. 하지만 값은 그 감정이 오래갈 이유로 매겨집니다.'),
             ('여러분이 일부러 찾아가는 매장은 어디인가요?', '여러분이 일부러 찾아가는 매장은 어디인가요?')],
      ov=[I(lambda: ov.title(W, H, '물건이 아니라\n머물 이유를 판다', None, y=320, size=96), at=0)], tail=1.0),
 dict(bg=('color',), lines=[], min=4.5, chrome=False, vig=False, ov=[I(lambda: ov.endcard(W, H), at=0.0, rise=0)]),
]

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'tts'
    tot = vid.prepare(S, WK + '/tts/main', rate='+8%')
    T = vid.build_timeline(S)
    print(f'narration {tot:.1f}s  total {T:.1f}s')
    for i, s in enumerate(S): print(i, f"{s['start']:.1f}+{s['dur']:.1f}", [round(l['dur'], 1) for l in s['lines_meta']])
    if mode == 'preview':
        pv = {int(a): [float(b)] for a, b in (x.split(':') for x in sys.argv[2:])}
        vid.render(S, W, H, WK + '/work/pv_main', LABEL, preview=pv)
    elif mode == 'render':
        ev = [(S[0]['start'] + 1.6, 'lowhit', 0.35), (S[6]['start'] + 3.4, 'ping', 0.25), (S[-1]['start'] - 0.5, 'shimmer', 0.3)]
        vid.render(S, W, H, WK + '/out/EP02_main.mp4', LABEL, sfx_events=ev)
