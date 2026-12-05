#!/usr/bin/env python3
"""네이버 청약 원고 맨 아래(면책 문구 바로 위)에 '3D 집들이' 칸을 넣는다 (2026.12.3 Paul).

넣는 것: 예시 3D 이미지(promo-3d-v2.jpg, 1000px 폭 — 네이버에는 가격·처리 기간 문구를 넣지 않는다, 2026.12.3 Paul) + 한 줄 설명 + '3D로 평면 확인하기' 링크.
여러 번 실행해도 결과가 같다. 새 청약 네이버 원고를 만든 뒤 한 번 실행한다.

사용: python3 scripts/3d/apply_naver_cta.py naver-html/<slug>.html [...]
"""
import re, sys

IMG = "https://www.brandongsan.com/3d/img/promo-3d-v2.jpg"  # 가격·기간 문구 없는 판 (2026.12.3 Paul)
LINK = "https://www.brandongsan.com/3d/?utm_source=naver&utm_medium=blog&utm_campaign=3d_launch"

BLOCK = (
    "<!--d3-naver:start-->\n"
    "<p> </p><p> </p>\n"
    f'<img src="{IMG}" alt="브동산 3D 집들이 예시: 평면도로 만든 3D 집을 위에서 보고 걸어 보는 화면" style="width:100%;display:block;">\n'
    "<p><b>평면도 한 장으로 우리 집을 3D로 미리 걸어 보세요.</b> 위에서 보고, 직접 걸어 보고, 스타일도 바꿔 볼 수 있습니다.</p>\n"
    f'<p><a href="{LINK}">3D로 평면 확인하기 →</a></p>\n'
    "<!--d3-naver:end-->\n"
)
RE_OLD = re.compile(r"<!--d3-naver:start-->.*?<!--d3-naver:end-->\n?", re.S)


def apply(path):
    s0 = open(path, encoding="utf8").read()
    s = RE_OLD.sub("", s0)
    m = re.search(r'<hr style="margin:40px 0 20px', s)
    if m:
        i = m.start()
    elif "</body>" in s:
        i = s.rfind("</body>")
    else:
        return "skip: no position"
    s = s[:i] + BLOCK + s[i:]
    if s != s0:
        open(path, "w", encoding="utf8").write(s)
        return "applied"
    return "unchanged"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    for p in sys.argv[1:]:
        print(p, apply(p))
