# -*- coding: utf-8 -*-
"""교통 노선 시리즈 1편 — CTX 서대전 연장. 본문은 body.html, 수치는 공청회안 보도·대전시 발표 기준, 경로는 브동산 추정."""
import os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SLUG = 'ctx-seodaejeon'
TITLE = '대전 - CTX 서대전 연장, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선'
DESC = '충청권 광역급행철도(CTX)를 정부대전청사에서 서대전역까지 약 5km 연장하는 사업이 제5차 국가철도망 공청회안에 들어갔다. 사업비 약 6,727억원, 정거장 1곳 신설. 예상 경로를 위성지도에 얹어 보고 남은 절차를 정리했다.'
IMG = 'images/ctx-seodaejeon/'

def fig(f, alt, cap):
    return f'<figure class="rf"><img src="{IMG}{f}" alt="{alt}" loading="lazy" style="width:100%;display:block;"><figcaption>{cap}</figcaption></figure>'

def build():
    src = open(os.path.join(ROOT, 'posts', 'kimpo-2-line-extension.html'), encoding='utf8').read()
    head = src[:src.find('<body')]
    head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="https://www.brandongsan.com/posts/{SLUG}.html">', head)
    head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, flags=re.S)
    head = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{DESC}">', head)
    head = re.sub(r'<meta property="og:[^>]*>\s*', '', head)
    body = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'body.html'), encoding='utf8').read()
    body = re.sub(r'\{fig:([^|]+)\|([^|]+)\|([^}]+)\}', lambda m: fig(m.group(1), m.group(2), m.group(3)), body)
    body = body.replace('{IMG}', IMG)
    out = os.path.join(ROOT, 'posts', SLUG + '.html')
    open(out, 'w', encoding='utf8').write(head + body)
    print(out)

if __name__ == '__main__':
    build()
