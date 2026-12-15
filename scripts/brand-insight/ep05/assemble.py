"""EP.05 사이트 글 조립 — EP.03 글의 <head>(스타일·아이콘 묶음)를 가져와 slug·제목·설명·og:image만 바꾼다."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from paths import WORK as WK, SCRIPTS

SL = 'brand-insight-05-luxury-box'
PREV = 'brand-insight-03-quiet-logo'
TITLE = '상자가 더 비싸 보이는 이유? 언박싱은 설계된 경험이다 | 브동산 BRAND INSIGHT'
DESC = '와인 병이 무거울수록 비싸고 좋다고 믿는 경향은 스페인 소비자 150명 설문으로 확인됐다. 애플의 느린 뚜껑·티파니 블루 상표·에르메스 주황 상자를 감각 마케팅과 감각 전이 이론으로 분석했다.'
src = open(os.path.join(SCRIPTS, '..', 'posts', PREV + '.html'), encoding='utf-8').read()
head = src[:src.find('<div class="top-eyebrow">')]
head = head.replace(PREV, SL)
head = re.sub(r'<title>.*?</title>', '<title>' + TITLE + '</title>', head, count=1)
head = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), head, count=1)
head = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + DESC + m.group(2), head)
head = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + TITLE.replace(' | 브동산 BRAND INSIGHT', '') + m.group(2), head)
for bad in ('로고', '선글라스', '쿠치넬리', '구찌', PREV):
    assert bad not in head, bad
html = head + open(WK + '/site/body.html', encoding='utf-8').read()
open(WK + f'/site/{SL}.html', 'w', encoding='utf-8').write(html)
for tag in ['div', 'section', 'table', 'ul', 'ol', 'p', 'a']:
    a = html.count('<' + tag + ' ') + html.count('<' + tag + '>'); b = html.count('</' + tag + '>')
    assert a == b, (tag, a, b)
print('ok', len(html))
