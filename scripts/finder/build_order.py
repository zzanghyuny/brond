#!/usr/bin/env python3
"""맞춤단지 리포트(유료 4,900원) 결과물 만들기 — Paul이 "입금완료"라고 하면 실행한다(2026.12.3, 3D 집들이와 같은 흐름).

사용법:
  python3 scripts/finder/build_order.py <신청번호> '<조건 JSON>' [--token 기존토큰] [--out 폴더]
  조건 JSON은 신청 메일의 '조건(JSON):' 줄을 그대로 붙인다.
  예) python3 scripts/finder/build_order.py FD261203-AB12 '{"regions":["서울특별시 강동구"],"band":"84","budget":13,"age":99,"kid":"elem","pri":["school","transit","price"]}'

결과:
  1) finder/r/<토큰>/index.html — 사이트에 올릴 비공개 링크(검색 제외, 목록·사이트맵에 넣지 않음). 지금 데이터를 안에 넣어
     나중에 시세가 갱신돼도 발행 당시 리포트 그대로 열린다.
  2) <out>/<신청번호>-report.html — 메일에 첨부할 단독 파일(스타일·데이터·스크립트를 안에 넣음, 지도 타일만 인터넷)
  3) <out>/<신청번호>-link.txt — 고객용 주소
  그리고 scripts/finder/deliveries.json에 {token, order, delivered, delete_after(+90일)}를 더한다(이름·이메일은 넣지 않는다).
"""
import datetime as dt
import json
import os
import re
import secrets
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SITE = 'https://www.brandongsan.com'
KST = dt.timezone(dt.timedelta(hours=9))


def read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def page(order: dict, inline_css: bool) -> str:
    h = read('finder/index.html')
    h = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex,nofollow">', h)
    if '<meta name="robots"' not in h:
        h = h.replace('<meta name="viewport"', '<meta name="robots" content="noindex,nofollow">\n<meta name="viewport"', 1)
    h = re.sub(r'<link rel="canonical"[^>]*>\s*', '', h)
    h = h.replace('<title>우리 가족 맞춤 단지 찾기 (시범) — 브동산</title>',
                  '<title>맞춤 분석 리포트 %s — 브동산</title>' % order['id'])
    h = re.sub(r'<script async src="https://pagead2[^>]*>\s*</script>', '', h, flags=re.S)
    if inline_css:
        css = read('styles.css') + read('calc/calc.css') + read('finder/finder.css')
        h = re.sub(r'<link rel="stylesheet" href="/styles.css">\s*<link rel="stylesheet" href="/calc/calc.css">\s*'
                   r'<link rel="stylesheet" href="/finder/finder.css">', lambda m: '<style>' + css + '</style>', h)
        h = re.sub(r'<!-- Google tag \(gtag.js\) -->.*?</script>\s*<script>.*?</script>', '', h, flags=re.S)
    data = read('finder/data.json').replace('</', '<\\/')
    series = read('finder/series.json')
    nearby = read('finder/nearby.json').replace('</', '<\\/')
    od = json.dumps(order, ensure_ascii=False).replace('</', '<\\/')
    js = read('finder/finder.js')
    h = h.replace('<script src="/finder/finder.js" defer></script>',
                  '<script>window.FINDER_DATA=' + data + ';window.FINDER_SERIES=' + series + ';window.FINDER_NEARBY=' + nearby + ';window.FINDER_ORDER=' + od +
                  ';</script><script>' + js + '</script>')
    assert 'FINDER_ORDER' in h
    return h


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = os.path.join(ROOT, 'tmp', 'finder-orders')
    token = None
    if '--out' in sys.argv:
        out = sys.argv[sys.argv.index('--out') + 1]
        args = [a for a in args if a != out]
    if '--token' in sys.argv:
        token = sys.argv[sys.argv.index('--token') + 1]
        args = [a for a in args if a != token]
    if len(args) < 2:
        print(__doc__)
        sys.exit(1)
    order_id, cond = args[0], json.loads(args[1])
    for k in ('regions', 'band', 'budget', 'age', 'kid', 'pri'):
        if k not in cond:
            sys.exit('조건에 %s가 없습니다' % k)
    import subprocess
    subprocess.run([sys.executable, os.path.join(HERE, 'build_nearby.py')], check=True)   # 근처 청약 글 목록 최신화
    now = dt.datetime.now(KST).date()
    order = {'id': order_id, 'cond': cond, 'issued': now.strftime('%Y.%m.%d')}
    token = token or secrets.token_urlsafe(9).replace('-', 'x').replace('_', 'y')

    d = os.path.join(ROOT, 'finder', 'r', token)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(order, inline_css=False))
    os.makedirs(out, exist_ok=True)
    att = os.path.join(out, order_id + '-report.html')
    open(att, 'w', encoding='utf-8').write(page(order, inline_css=True))
    link = SITE + '/finder/r/' + token + '/'
    open(os.path.join(out, order_id + '-link.txt'), 'w', encoding='utf-8').write(link + '\n')

    dp = os.path.join(HERE, 'deliveries.json')
    rows = json.load(open(dp, encoding='utf-8')) if os.path.exists(dp) else []
    rows = [r for r in rows if r.get('token') != token]
    rows.append({'token': token, 'order': order_id, 'delivered': now.isoformat(),
                 'delete_after': (now + dt.timedelta(days=90)).isoformat()})
    json.dump(rows, open(dp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps({'link': link, 'attachment': att, 'token': token}, ensure_ascii=False))


if __name__ == '__main__':
    main()
