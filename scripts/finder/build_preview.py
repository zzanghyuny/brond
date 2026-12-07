#!/usr/bin/env python3
"""맞춤단지 찾기 한 파일 미리보기 — 사이트 배포 전(또는 배포가 막혔을 때) Paul께 보내 크롬으로 열어 보게 한다.

데이터·시세·스타일·스크립트를 한 HTML에 넣는다(지도 타일과 MapLibre만 인터넷에서 받음).
  python3 scripts/finder/build_preview.py  →  scripts/finder/data/preview/맞춤단지찾기-미리보기.html (저장소에는 안 올림)
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'scripts', 'finder', 'data', 'preview', '맞춤단지찾기-미리보기.html')


def main():
    r = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()  # noqa: E731
    h = r('finder/index.html')
    css = r('styles.css') + r('calc/calc.css') + r('finder/finder.css')
    h = re.sub(r'<link rel="stylesheet" href="/styles.css">\s*<link rel="stylesheet" href="/calc/calc.css">\s*'
               r'<link rel="stylesheet" href="/finder/finder.css">', lambda m: '<style>' + css + '</style>', h)
    h = re.sub(r'<!-- Google tag \(gtag.js\) -->.*?</script>\s*<script>.*?</script>', '', h, flags=re.S)
    h = re.sub(r'<script async src="https://pagead2[^>]*>\s*</script>', '', h, flags=re.S)
    data = r('finder/data.json').replace('</', '<\\/')
    series = r('finder/series.json')
    nearby = r('finder/nearby.json').replace('</', '<\\/')
    js = r('finder/finder.js')
    h = h.replace('<script src="/finder/finder.js" defer></script>',
                  '<script>window.FINDER_DATA=' + data + ';window.FINDER_SERIES=' + series + ';window.FINDER_NEARBY=' + nearby + ';</script><script>' + js + '</script>')
    assert 'FINDER_SERIES' in h and 'finder.css"' not in h
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(h)
    print(OUT, len(h))


if __name__ == '__main__':
    main()
