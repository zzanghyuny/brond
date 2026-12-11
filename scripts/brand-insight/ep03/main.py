# -*- coding: utf-8 -*-
"""BRAND INSIGHT EP.03 메인 영상(16:9) — 진짜 부자는 왜 로고를 숨길까? 조용한 럭셔리의 비밀"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from paths import WORK as WK
from PIL import ImageDraw
import vid, ov, gfx03
from vid import layer, ease

W, H = 1920, 1080
C = WK + '/src/commons/'; P = WK + '/src/pexels/'
I = lambda fn, **k: dict(k='img', fn=fn, **k)
A = lambda fn, **k: dict(k='anim', fn=fn, **k)
LABEL = 'BRAND INSIGHT  EP.03'


def chart(fn, box=(150, 70, 1770, 960), dur=3.0, s=1.05):
    """gfx03 그림을 어두운 판 위에 그리며 자라나게."""
    x0, y0, x1, y1 = box
    def f(t):
        im = layer(W, H)
        ImageDraw.Draw(im).rounded_rectangle(box, radius=24, fill=(8, 8, 9, 220))
        ch = fn('dark', int(x1 - x0 - 40), int(y1 - y0 - 30), prog=ease(t / dur), fam='pt', s=s, bg=False, title=True, src=False)
        im.alpha_composite(ch, (int(x0 + 20), int(y0 + 15)))
        return im
    return f


S = [
 # Hook
 dict(bg=('video', P + 'street_a.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[('로고는 비싼 물건이라는 걸 가장 빨리 알려 주는 장치입니다.', '로고는 비싼 물건이라는 걸 가장 빨리 알려 주는 장치입니다.'),
             ('그런데 가장 비싼 물건일수록, 로고는 오히려 작아집니다.', '그런데 가장 비싼 물건일수록, 로고는 오히려 작아집니다.')],
      ov=[I(lambda: ov.title(W, H, '진짜 부자는 왜\n로고를 숨길까?', 'BRAND INSIGHT EP.03 · 조용한 럭셔리의 비밀', y=330, size=104, box=True), at=1)], tail=1.0),
 dict(bg=('video', P + 'sun_a.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면) · 출처: Berger & Ward(2010) Journal of Consumer Research',
      lines=[('500달러가 넘는 선글라스 가운데 로고가 보이는 건 30%뿐이었습니다.', '오백 달러가 넘는 선글라스 가운데 로고가 보이는 건 삼십 퍼센트뿐이었습니다.')],
      ov=[I(lambda: ov.stat(W, H, [('30%', '500달러 초과 선글라스 · 로고가 보이는 비율')], x=120, y=300), at=0, delay=0.6)]),
 # Data
 dict(bg=('color',), credit='출처: Berger & Ward(2010) · ScienceDaily 2010.6.21 · 브동산 자체 제작',
      lines=[('50달러 미만은 21%, 100에서 300달러대는 84%.', '오십 달러 미만은 이십일 퍼센트, 백에서 삼백 달러대는 팔십사 퍼센트.'),
             ('값이 오를수록 로고가 커지다가, 꼭대기에서 다시 꺾입니다.', '값이 오를수록 로고가 커지다가, 꼭대기에서 다시 꺾입니다.')],
      ov=[A(chart(gfx03.sunglasses, box=(150, 60, 1770, 930), s=1.12), at=0.15)], chrome=True),
 # Background
 dict(bg=('video', P + 'elegant_a.mp4', 1.0), grade=0.55, credit='영상: Pexels (자료 화면) · Veblen(1899)',
      lines=[('로고는 원래 과시를 위한 도구였습니다.', '로고는 원래 과시를 위한 도구였습니다.'),
             ('1899년 경제학자 베블런이 말한 과시적 소비. 부를 남에게 보이려고 쓰는 돈이죠.', '천팔백구십구 년 경제학자 베블런이 말한 과시적 소비. 부를 남에게 보이려고 쓰는 돈이죠.')],
      ov=[I(lambda: ov.chip(W, H, '과시적 소비', 'Conspicuous Consumption · Veblen 1899', y=300), at=1)]),
 # Case A
 dict(bg=('video', P + 'weave_a.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면 · 보테가 베네타 제품 아님)',
      lines=[('그럼 꼭대기 브랜드는 로고 대신 무엇을 썼을까요?', '그럼 꼭대기 브랜드는 로고 대신 무엇을 썼을까요?'),
             ('보테가 베네타는 가죽 끈을 엮은 직조 무늬로 이름을 대신했습니다.', '보테가 베네타는 가죽 끈을 엮은 직조 무늬로 이름을 대신했습니다.')],
      ov=[I(lambda: ov.title(W, H, 'CASE A · 보테가 베네타', None, y=130, size=44, align='left', x=110), at=0)]),
 dict(bg=('video', P + 'thread_a.mp4', 1.0), grade=0.55, credit='영상: Pexels (자료 화면)',
      lines=[('1970년대 광고 문구는 이랬죠. 당신의 이니셜만으로 충분할 때.', '천구백칠십 년대 광고 문구는 이랬죠. 당신의 이니셜만으로 충분할 때.'),
             ('처음 보는 사람에겐 그냥 엮은 가죽. 아는 사람에겐 로고만큼 분명한 표지입니다.', '처음 보는 사람에겐 그냥 엮은 가죽. 아는 사람에겐 로고만큼 분명한 표지입니다.')],
      ov=[I(lambda: ov.quote(W, H, '“당신의 이니셜만으로\n충분할 때”', 'When your own initials are enough · 1970년대', y=290), at=0, until=0)]),
 # Case B
 dict(bg=('image', C + 'vicuna.jpg', (1.0, 1.12), 0.5, 0.4), grade=0.55, credit='사진: Dabit100 / David Torres Costa, Wikimedia Commons (CC BY-SA 3.0)',
      lines=[('로로피아나는 소재가 곧 이름입니다. 비쿠냐, 캐시미어 같은 원료를 직접 다루죠.', '로로피아나는 소재가 곧 이름입니다. 비쿠냐, 캐시미어 같은 원료를 직접 다루죠.'),
             ('2013년 LVMH는 이 회사 지분 80%를 20억 유로에 샀습니다.', '이천십삼 년 엘브이엠에이치는 이 회사 지분 팔십 퍼센트를 이십억 유로에 샀습니다.')],
      ov=[I(lambda: ov.title(W, H, 'CASE B · 로로피아나', None, y=130, size=44, align='left', x=110), at=0),
          I(lambda: ov.stat(W, H, [('20억 유로', 'LVMH · 로로피아나 지분 80% 인수(2013)')], x=1000, y=300), at=1, delay=0.5)]),
 dict(bg=('image', C + 'vicuna_wool.jpg', (1.08, 1.0), 0.5, 0.5), grade=0.55, credit='사진: Ministerio de Cultura de la Nación, Wikimedia Commons (CC BY-SA 2.0) · 출처: AP·Reuters 2013.7.8',
      lines=[('그해 예상 매출의 세 배가 넘는 값이었죠.', '그해 예상 매출의 세 배가 넘는 값이었죠.'),
             ('매출의 85%는 직영 매장에서 나왔습니다. 어디서 파는지도 신호입니다.', '매출의 팔십오 퍼센트는 직영 매장에서 나왔습니다. 어디서 파는지도 신호입니다.')],
      ov=[I(lambda: ov.stat(W, H, [('85%', '직영점·숍인숍 매출 비중(2013)')], x=120, y=300), at=1, delay=0.3)]),
 # Case C
 dict(bg=('image', C + 'solomeo.jpg', (1.0, 1.1), 0.5, 0.45), grade=0.5, credit='사진: trolvag, Wikimedia Commons (CC BY-SA 3.0) · 출처: Brunello Cucinelli 실적 발표',
      lines=[('브루넬로 쿠치넬리는 이탈리아 작은 마을에서 니트를 만듭니다.', '브루넬로 쿠치넬리는 이탈리아 작은 마을에서 니트를 만듭니다.'),
             ('매출은 2022년 9억 유로에서 지난해 14억 유로. 3년 새 53% 늘었습니다.', '매출은 이천이십이 년 구억 유로에서 지난해 십사억 유로. 삼 년 새 오십삼 퍼센트 늘었습니다.')],
      ov=[I(lambda: ov.title(W, H, 'CASE C · 브루넬로 쿠치넬리', None, y=130, size=44, align='left', x=110), at=0),
          I(lambda: ov.stat(W, H, [('14억 유로', '2025 매출 · 2022년 대비 +53%')], x=1000, y=300), at=1, delay=0.5)]),
 # Theory
 dict(bg=('color',), credit='Berger & Ward (2010) Journal of Consumer Research 37(4)',
      lines=[('왜 통할까요? 2010년 연구는 신호를 받는 사람에 주목했습니다.', '왜 통할까요? 이천십 년 연구는 신호를 받는 사람에 주목했습니다.'),
             ('큰 로고는 모두가 읽는 신호. 작은 표지는 아는 사람만 읽는 신호.', '큰 로고는 모두가 읽는 신호. 작은 표지는 아는 사람만 읽는 신호.'),
             ('그 분야를 잘 아는 사람일수록 주류와 구별되려고 조용한 신호를 골랐습니다.', '그 분야를 잘 아는 사람일수록 주류와 구별되려고 조용한 신호를 골랐습니다.')],
      ov=[A(chart(gfx03.signal, box=(150, 40, 1770, 900), dur=3.2, s=1.0), at=0.15)]),
 dict(bg=('video', P + 'tailor_a.mp4', 1.0), grade=0.55, credit='영상: Pexels (자료 화면) · Bourdieu(1979)',
      lines=[('대신 남들은 싼 물건으로 착각하기 쉽습니다. 그 위험을 감수하는 거죠.', '대신 남들은 싼 물건으로 착각하기 쉽습니다. 그 위험을 감수하는 거죠.'),
             ('사회학자 부르디외는 이 알아보는 눈을 문화자본이라고 불렀습니다.', '사회학자 부르디외는 이 알아보는 눈을 문화자본이라고 불렀습니다.')],
      ov=[I(lambda: ov.chip(W, H, '문화자본', 'Cultural Capital · Bourdieu 1979', y=300), at=1)]),
 # Limits
 dict(bg=('color',), credit='출처: Kering 연간 실적 발표 · Brunello Cucinelli 실적 발표 · 규모가 달라 방향만 비교',
      lines=[('하지만 조용해진다고 다 잘 팔리진 않습니다.', '하지만 조용해진다고 다 잘 팔리진 않습니다.'),
             ('2023년 절제된 방향으로 돌아선 구찌는, 3년 새 매출이 43% 줄었습니다.', '이천이십삼 년 절제된 방향으로 돌아선 구찌는, 삼 년 새 매출이 사십삼 퍼센트 줄었습니다.')],
      ov=[A(chart(gfx03.index_chart, box=(150, 60, 1770, 930), dur=3.4, s=1.1), at=0.15)]),
 dict(bg=('video', P + 'sun_c.mp4', 1.0), grade=0.55, credit='영상: Pexels (자료 화면) · Reuters 2025.2.6',
      lines=[('중국 수요 둔화도 겹쳤지만, 분석가들은 이렇게도 봤습니다.', '중국 수요 둔화도 겹쳤지만, 분석가들은 이렇게도 봤습니다.'),
             ('원래 화려한 이름이 갑자기 목소리를 낮춘다고, 조용한 럭셔리가 되진 않는다.', '원래 화려한 이름이 갑자기 목소리를 낮춘다고, 조용한 럭셔리가 되진 않는다.')],
      ov=[I(lambda: ov.chip(W, H, '로고를 뺀 자리를 채울 실체', '소재 · 장인 생산 · 유통 통제', y=300), at=1)]),
 # Real estate
 dict(bg=('color',), credit='출처: 헤럴드경제 2025 · 삼일PwC 2025.1 · 이코노미스트 2021.8',
      lines=[('아파트도 비슷합니다. 한남더힐과 나인원한남엔 건설사 아파트 브랜드가 붙지 않죠.', '아파트도 비슷합니다. 한남더힐과 나인원한남엔 건설사 아파트 브랜드가 붙지 않죠.'),
             ('그 아래 시장에선 브랜드가 여전히 가장 빠른 신호입니다.', '그 아래 시장에선 브랜드가 여전히 가장 빠른 신호입니다.')],
      ov=[I(lambda: ov.title(W, H, '꼭대기 단지엔\n건설사 브랜드가 없다', '한남더힐(대우건설 시공) · 나인원한남(롯데건설 시공)', y=300, size=96, kicker='브동산 인사이트'), at=0)], chrome=True),
 # Ending
 dict(bg=('video', P + 'knit_a.mp4', 1.0), grade=0.5, credit='영상: Pexels (자료 화면)',
      lines=[('로고는 처음 한 번 눈길을 끕니다. 하지만 값은 로고를 떼고도 남는 것으로 매겨지죠.', '로고는 처음 한 번 눈길을 끕니다. 하지만 값은 로고를 떼고도 남는 것으로 매겨지죠.'),
             ('여러분 물건 가운데, 로고 없이도 알아볼 수 있는 건 무엇인가요?', '여러분 물건 가운데, 로고 없이도 알아볼 수 있는 건 무엇인가요?')],
      ov=[I(lambda: ov.title(W, H, '신호를 끈 게 아니라\n받는 사람을 바꿨다', None, y=320, size=92), at=0)], tail=1.0),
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
        ev = [(S[0]['start'] + 1.6, 'lowhit', 0.35), (S[2]['start'] + 3.0, 'ping', 0.25), (S[-1]['start'] - 0.5, 'shimmer', 0.3)]
        vid.render(S, W, H, WK + '/out/EP03_main.mp4', LABEL, sfx_events=ev)
