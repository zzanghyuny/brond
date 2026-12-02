#!/usr/bin/env python3
"""3D 집들이 주문 결과물 만들기 (2026.12.3).

사용법:
  python3 scripts/3d/build_order.py <plan.json> <신청번호> <스타일: empty 또는 white,brown,wood,grey,hotel 중 여러 개(쉼표), 한글 이름도 됨> [--token 기존토큰] [--market] [--out 폴더]

결과:
  1) 3d/r/<토큰>/index.html  — 사이트에 올릴 비공개 링크(검색 제외, 목록·사이트맵에 넣지 않음)
  2) <out>/<신청번호>-3d.html — 메일에 첨부할 단독 파일(three.js·viewer.js를 안에 넣어 인터넷 없이 열림)
  3) <out>/<신청번호>-link.txt — 고객용 주소

plan.json 형식은 3d/viewer.html 안의 예시 평면과 같다(rooms·openings·furniture·walkStart 등).
고객 이름·이메일은 페이지에 넣지 않는다. 토큰은 신청번호를 짐작할 수 없게 무작위로 만든다.
"""
import json, os, re, secrets, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SITE = 'https://www.brandongsan.com'
STYLE_NAMES = {'white': '화이트톤', 'brown': '브라운톤', 'wood': '내추럴 우드', 'grey': '모던 그레이',
               'hotel': '호텔식'}
KR2KEY = {v: k for k, v in STYLE_NAMES.items()}
KR2KEY['화이트'] = 'white'  # 2026.12.3 이전 신청서 표기


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = os.path.join(ROOT, 'tmp', '3d-orders')
    if '--out' in sys.argv:
        out = sys.argv[sys.argv.index('--out') + 1]
        args = [a for a in args if a != out]
    token = None
    if '--token' in sys.argv:  # 이미 보낸 링크를 같은 주소로 다시 만들 때
        token = sys.argv[sys.argv.index('--token') + 1]
        args = [a for a in args if a != token]
    if len(args) < 3:
        print(__doc__); sys.exit(1)
    plan_path, order_id, style = args[0], args[1], args[2]
    keys = [] if style.strip() in ('', 'empty', '빈 집') else [KR2KEY.get(t.strip(), t.strip()) for t in style.split(',')]
    bad = [k for k in keys if k not in STYLE_NAMES]
    if bad:
        sys.exit('모르는 스타일: ' + ', '.join(bad) + ' (가능: ' + '/'.join(STYLE_NAMES) + ')')
    keys = [k for k in STYLE_NAMES if k in keys]

    plan = json.load(open(plan_path, encoding='utf-8'))
    plan['lockStyles'] = ['empty'] + keys
    plan['defaultStyle'] = keys[0] if keys else 'empty'
    plan.pop('preview', None)
    # 하단 공유 줄(우리 집도 만들기 · 청약 단지 미리 둘러보기). 크몽·숨고 주문은 외부 링크 금지라 --market으로 끈다
    plan['delivered'] = '--market' not in sys.argv
    plan.setdefault('note', '보내 주신 평면도로 브동산이 만든 3D입니다. 치수는 평면도 기준 근사치입니다.')

    tpl = open(os.path.join(ROOT, '3d', 'viewer.html'), encoding='utf-8').read()
    pj = json.dumps(plan, ensure_ascii=False).replace('</', '<\\/')
    page = re.sub(r'(<script type="application/json" id="plan">).*?(</script>)',
                  lambda m: m.group(1) + '\n' + pj + '\n' + m.group(2), tpl, count=1, flags=re.S)
    page = page.replace('<title>3D 집들이 뷰어 — 브동산</title>',
                        '<title>%s — 브동산 3D 집들이</title>' % plan.get('name', '우리 집 3D'))
    if '<meta name="robots"' not in page:
        page = page.replace('<head>', '<head>\n<meta name="robots" content="noindex,nofollow">', 1)
    else:
        page = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex,nofollow">', page)

    # 1) 사이트용
    token = token or secrets.token_urlsafe(9).replace('-', 'x').replace('_', 'y')
    site_dir = os.path.join(ROOT, '3d', 'r', token)
    os.makedirs(site_dir, exist_ok=True)
    open(os.path.join(site_dir, 'index.html'), 'w', encoding='utf-8').write(page)

    # 2) 단독 파일(메일 첨부)
    three = open(os.path.join(ROOT, '3d', 'three.min.js'), encoding='utf-8').read()
    viewer = open(os.path.join(ROOT, '3d', 'viewer.js'), encoding='utf-8').read()
    solo = page.replace('<script src="/3d/three.min.js"></script>', '<script>\n' + three + '\n</script>')
    solo = solo.replace('<script src="/3d/viewer.js"></script>', '<script>\n' + viewer + '\n</script>')
    os.makedirs(out, exist_ok=True)
    solo_path = os.path.join(out, '%s-3d.html' % order_id)
    open(solo_path, 'w', encoding='utf-8').write(solo)

    url = '%s/3d/r/%s/' % (SITE, token)
    open(os.path.join(out, '%s-link.txt' % order_id), 'w', encoding='utf-8').write(url + '\n')
    print(json.dumps({'order': order_id, 'token': token, 'url': url,
                      'site_file': os.path.relpath(os.path.join(site_dir, 'index.html'), ROOT),
                      'attachment': solo_path, 'attachment_kb': os.path.getsize(solo_path) // 1024,
                      'styles': plan['lockStyles']}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
