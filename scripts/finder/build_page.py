#!/usr/bin/env python3
"""맞춤단지 찾기 페이지 만들기 — scripts/finder/web/index.html 본문 + 사이트 공통 머리·바닥(계산기와 같음) → finder/index.html.

2026.12.5 정식 공개: 검색 허용, 상단 메뉴·시뮬레이터 모음·사이트맵에 넣었다(PUBLIC = True). 비공개로 돌리려면 False.

  python3 scripts/finder/build_page.py
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'calc'))
import build_calc as calc  # noqa: E402

PUBLIC = True
CANON = 'https://www.brandongsan.com/finder/'
TITLE = '우리 가족 맞춤 단지 찾기 — 브동산'
DESC = ('예산·평형·아이 나이·우선순위를 넣으면 서울특별시(25개 구)와 하남시 아파트 가운데 우리 가족에게 맞는 단지 5곳을 '
        'KB시세와 학교·역·병원 거리로 골라 드립니다.')


def main():
    head = calc.HEAD.format(canon=CANON, title=TITLE, desc=DESC)
    if not PUBLIC:
        head = head.replace('<meta name="viewport"', '<meta name="robots" content="noindex,nofollow">\n<meta name="viewport"', 1)
    head = head.replace('<link rel="stylesheet" href="/calc/calc.css">',
                        '<link rel="stylesheet" href="/calc/calc.css">\n<link rel="stylesheet" href="/finder/finder.css">')
    body = open(os.path.join(HERE, 'web', 'index.html'), encoding='utf-8').read()
    out = os.path.join(ROOT, 'finder', 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(head + body + calc.FOOT)
    if PUBLIC:
        sm_p = os.path.join(ROOT, 'sitemap.xml')
        sm = open(sm_p, encoding='utf-8').read()
        if CANON not in sm:
            sm = sm.replace('</urlset>', '  <url><loc>%s</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>\n</urlset>' % CANON)
            open(sm_p, 'w', encoding='utf-8').write(sm)
    subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'apply_brand_icons.py')], check=False)
    print('finder/index.html')


if __name__ == '__main__':
    main()
