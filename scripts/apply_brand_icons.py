#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""브동산 파비콘·공유 이미지 태그를 사이트 HTML에 넣는다 (2026.11.29 Paul, B안: 검정 바탕 황동 '브').

- 모든 페이지 <title> 바로 뒤에 아이콘 태그 묶음(<!-- brand-icons -->)을 넣는다.
- og:image가 없는 페이지에는 공유 이미지를 넣는다: 글(posts/<slug>.html)은 그 글의 thumb.jpg,
  없으면 사이트 공통 /og-image.png. twitter:card도 없으면 넣는다.
- 여러 번 실행해도 결과가 같다. 인자 없이 실행하면 전체, 파일 경로를 주면 그 파일만.
  새 글 등록·build_jupjup.py·build_calc.py 뒤에 실행한다.
아이콘 원본: scripts/brand/make_icons.py (favicon.ico, favicon-32/16.png, apple-touch-icon.png,
icon-192/512.png, og-image.png, profile-800.png).
"""
import os, re, sys, glob

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SITE = 'https://www.brandongsan.com'
SKIP_DIRS = ('naver-html', 'shorts-upload', 'drafts', 'docs', 'claude', 'scripts', 'node_modules', '.git', '.claude')
MARK = '<!-- brand-icons -->'
ICONS = (MARK + '<link rel="icon" href="/favicon.ico" sizes="any">'
         '<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">'
         '<link rel="apple-touch-icon" href="/apple-touch-icon.png">'
         '<link rel="manifest" href="/site.webmanifest">'
         '<meta name="theme-color" content="#111111">')


def targets():
    out = []
    for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
        rel = os.path.relpath(p, ROOT)
        if rel.split(os.sep)[0] in SKIP_DIRS:
            continue
        out.append(p)
    return sorted(out)


def og_for(rel):
    m = re.match(r'posts/([^/]+)\.html$', rel.replace(os.sep, '/'))
    if m and os.path.exists(os.path.join(ROOT, 'posts', 'images', m.group(1), 'thumb.jpg')):
        return f'{SITE}/posts/images/{m.group(1)}/thumb.jpg'
    return f'{SITE}/og-image.png'


def apply(path):
    s = open(path, encoding='utf-8').read()
    m = re.search(r'</title>', s, re.I)
    if not m:
        return False
    rel = os.path.relpath(path, ROOT)
    add = ''
    if MARK not in s:
        add += ICONS
    if 'og:image' not in s:
        add += f'<meta property="og:image" content="{og_for(rel)}">'
    if 'twitter:card' not in s:
        add += '<meta name="twitter:card" content="summary_large_image">'
    if not add:
        return False
    s = s[:m.end()] + add + s[m.end():]
    open(path, 'w', encoding='utf-8').write(s)
    return True


def main():
    files = [os.path.abspath(a) for a in sys.argv[1:]] or targets()
    n = sum(apply(f) for f in files)
    print(f'브랜드 아이콘 태그: {n}개 파일 갱신 / 대상 {len(files)}개')


if __name__ == '__main__':
    main()
