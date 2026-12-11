"""EP.03 사이트 글 조립 — EP.02 글의 <head>(아이콘·공유 이미지 묶음 포함)를 가져와 slug·제목·설명만 바꾼다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from paths import WORK as WK, SCRIPTS

SL = 'brand-insight-03-quiet-logo'
PREV = 'brand-insight-02-store-as-museum'
src = open(os.path.join(SCRIPTS, '..', 'posts', PREV + '.html'), encoding='utf-8').read()
head = src[:src.find('<div class="top-eyebrow">')]
head = head.replace(PREV, SL)
head = head.replace('<title>브랜드는 왜 매장을 미술관처럼 만들까? 공간 브랜딩과 경험 마케팅 분석 | 브동산 BRAND INSIGHT</title>',
                    '<title>진짜 부자는 왜 로고를 숨길까? 조용한 럭셔리의 비밀 | 브동산 BRAND INSIGHT</title>')
head = head.replace('매장 면적을 51%로 줄인 더현대 서울은 33개월 만에 연매출 1조원을 넘겼다. 프라다·애플·더현대 서울의 공간 실험과 젠틀몬스터·b8ta의 한계를 점포 분위기·S-O-R·경험 경제 이론으로 분석했다.',
                    '500달러가 넘는 선글라스는 로고가 보이는 비율이 30%로, 100~300달러대(84%)보다 낮다. 보테가 베네타·로로피아나·브루넬로 쿠치넬리의 조용한 신호와 구찌의 한계를 미묘한 신호·문화자본 이론으로 분석했다.')
assert PREV not in head and '더현대' not in head and '미술관' not in head
html = head + open(WK + '/site/body.html', encoding='utf-8').read()
open(WK + f'/site/{SL}.html', 'w', encoding='utf-8').write(html)
for tag in ['div', 'section', 'table', 'ul', 'ol', 'p', 'a']:
    a = html.count('<' + tag + ' ') + html.count('<' + tag + '>'); b = html.count('</' + tag + '>')
    assert a == b, (tag, a, b)
print('ok', len(html))
