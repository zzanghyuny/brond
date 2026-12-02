#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""브동산 네이버 원고(naver-html/*.html)에서 쇼핑커넥트 칸을 **지운다**.

2026-12-02 Paul 결정: 쇼핑커넥트를 붙인 뒤 네이버 블로그 조회수가 오르지 않아, 정보성 글에는 부작용이 있다고 보고
브동산 네이버 글 전체에서 쇼핑커넥트와 관련 문구(대가성 안내 줄, '부동산 공부할 때 곁에 두면 좋은 것' 칸)를 없앤다.
앞으로 새 원고에도 넣지 않는다.

예전에는 이 스크립트가 쇼핑커넥트 자리를 넣었다(2026-11-26 ~ 12-02, 이전 판은 git 기록에 있다).
여러 파이프라인(미분양 통계·공매 브리핑·청약 회차)이 이 파일 이름으로 부르므로 이름은 그대로 두고,
이제는 표식 주석(shopconnect:top / shopconnect:bottom) 사이를 지우기만 한다. 여러 번 실행해도 결과가 같다.

사용: python3 scripts/shopconnect/apply_naver_shop.py            (naver-html 전체)
      python3 scripts/shopconnect/apply_naver_shop.py <slug> ...  (특정 글)
"""
import os, re, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NAVER = os.path.join(ROOT, 'naver-html')


def strip(path):
    s = open(path, encoding='utf-8').read()
    t = re.sub(r'<!-- shopconnect:top -->.*?<!-- /shopconnect:top -->', '', s, flags=re.S)
    t = re.sub(r'<!-- shopconnect:bottom -->.*?<!-- /shopconnect:bottom -->\n?', '', t, flags=re.S)
    if t == s:
        return 'clean'
    open(path, 'w', encoding='utf-8').write(t)
    return 'removed'


if __name__ == '__main__':
    files = [os.path.join(NAVER, a + '.html') for a in sys.argv[1:]] or sorted(glob.glob(os.path.join(NAVER, '*.html')))
    for f in files:
        if os.path.exists(f):
            print(os.path.basename(f), strip(f))
