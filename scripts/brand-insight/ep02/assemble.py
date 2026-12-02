"""EP.02 사이트 글 조립 — EP.01 글의 <head>(아이콘·공유 이미지 묶음 포함)를 가져와 slug·제목·설명만 바꾼다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from paths import WORK as WK, SCRIPTS

SL = 'brand-insight-02-store-as-museum'
PREV = 'brand-insight-01-why-expensive-sells'
src = open(os.path.join(SCRIPTS, '..', 'posts', PREV + '.html'), encoding='utf-8').read()
head = src[:src.find('<div class="top-eyebrow">')]
head = head.replace(PREV, SL)
head = head.replace('<title>왜 비싸야 더 잘 팔릴까? 명품 브랜드의 프리미엄 가격 전략 분석 | 브동산 BRAND INSIGHT</title>',
                    '<title>브랜드는 왜 매장을 미술관처럼 만들까? 공간 브랜딩과 경험 마케팅 분석 | 브동산 BRAND INSIGHT</title>')
head = head.replace('샤넬 2,033만원, 에르메스 영업이익률 41%. 값이 오르면 덜 팔린다는 법칙을 거스르는 명품 브랜드의 프리미엄 가격 전략을 실적·연구·실패 사례(버버리)로 분석했다.',
                    '매장 면적을 51%로 줄인 더현대 서울은 33개월 만에 연매출 1조원을 넘겼다. 프라다·애플·더현대 서울의 공간 실험과 젠틀몬스터·b8ta의 한계를 점포 분위기·S-O-R·경험 경제 이론으로 분석했다.')
assert PREV not in head and '샤넬' not in head and '왜 비싸야' not in head
html = head + open(WK + '/site/body.html', encoding='utf-8').read()
open(WK + f'/site/{SL}.html', 'w', encoding='utf-8').write(html)
for tag in ['div', 'section', 'table', 'ul', 'ol', 'p', 'a']:
    a = html.count('<' + tag + ' ') + html.count('<' + tag + '>'); b = html.count('</' + tag + '>')
    assert a == b, (tag, a, b)
print('ok', len(html))
