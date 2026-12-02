#!/usr/bin/env python3
"""청약 단지 글 맨 아래에 '3D 집들이' 칸(예시 3D 이미지 + '3D로 평면 확인하기' 링크)을 넣는다 (2026.12.3 Paul).

대상: posts-data.js에서 tag에 '청약 언박싱'이 들어간 글 (줍줍찬스로 내린 글 파일도 posts-data.js에 없으면 건드리지 않는다).
위치: 본문 맨 아래 — '관련 포스팅'(<section id="related">) 바로 앞. 없으면 쿠팡 카드 바로 뒤, 그것도 없으면 </article> 앞.
여러 번 실행해도 결과가 같다(이전에 넣은 블록을 지우고 다시 넣는다).

사용: 저장소 루트에서  python3 scripts/3d/apply_cta.py [--dry-run]
      특정 파일만:      python3 scripts/3d/apply_cta.py posts/xxx.html
"""
import json, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LINK = "/3d/?utm_source=brondpost&utm_medium=cta&utm_campaign=3d_launch"
IMG = "/3d/img/sample-top.jpg"

STYLE = """<style id="d3-style">
.d3-cta{margin:40px 0 8px;border:1px solid #E3E3E3;border-radius:12px;background:#FFF;overflow:hidden}
.d3-cta a.d3-img{display:block;background:#EEEDEA}
.d3-cta a.d3-img img{width:100%;display:block;aspect-ratio:900/570;object-fit:cover}
.d3-cta .d3-body{padding:18px 22px 22px}
.d3-cta .d3-badge{display:inline-block;font-size:11px;letter-spacing:.04em;color:#8a6d32;border:1px solid #C8A45C;border-radius:999px;padding:3px 10px}
.d3-cta .d3-title{word-break:keep-all;margin:12px 0 4px;font-size:17px;font-weight:700;color:#111;line-height:1.45}
.d3-cta .d3-desc{word-break:keep-all;margin:0 0 14px;font-size:14px;color:#555;line-height:1.6}
.d3-cta a.d3-btn{display:inline-flex;align-items:center;gap:6px;padding:10px 18px;border-radius:999px;background:#111;color:#FFF;font-size:14.5px;font-weight:700;text-decoration:none}
.d3-cta a.d3-btn:hover{background:#333}
</style>"""

BLOCK = (
    '<!--d3-cta:start-->'
    '<aside class="d3-cta" aria-label="브동산 3D 집들이">'
    f'<a class="d3-img" href="{LINK}"><img src="{IMG}" alt="평면도로 만든 3D 집 예시 — 위에서 본 모습" loading="lazy" width="900" height="570"></a>'
    '<div class="d3-body">'
    '<span class="d3-badge">브동산 3D 집들이</span>'
    '<p class="d3-title">평면도 한 장으로, 우리 집을 3D로 미리 걸어 보세요</p>'
    '<p class="d3-desc">평면도 이미지를 올리면 위에서 보고 직접 걸어 보는 3D 집을 만들어 드립니다. 빈 집 4,900원부터 · 인테리어 스타일 5종 · 입금 확인 후 24시간 안에.</p>'
    f'<a class="d3-btn" href="{LINK}">3D로 평면 확인하기 <span aria-hidden="true">→</span></a>'
    '</div></aside>'
    '<!--d3-cta:end-->'
)

RE_BLOCKS = [
    re.compile(r'<style id="d3-style">.*?</style>\n?', re.S),
    re.compile(r"<!--d3-cta:start-->.*?<!--d3-cta:end-->", re.S),
]


def load_posts():
    js = ("global.window={};const fs=require('fs');"
          "eval(fs.readFileSync('posts-data.js','utf8')+';global.P=POSTS;');"
          "console.log(JSON.stringify(P.map(p=>({url:p.url,tag:p.tag||''}))));")
    return json.loads(subprocess.check_output(["node", "-e", js], cwd=ROOT, text=True))


def apply(path, dry):
    s0 = open(path, encoding="utf8").read()
    s = s0
    for r in RE_BLOCKS:
        s = r.sub("", s)
    if "</head>" not in s:
        return "skip: no </head>"
    i = s.find('<section id="related"')
    how = "before-related"
    if i == -1 and "<!--cp-card:end-->" in s:
        i = s.find("<!--cp-card:end-->") + len("<!--cp-card:end-->"); how = "after-coupang"
    if i == -1:
        i = s.rfind("</article>"); how = "before-article-end"
    if i == -1:
        return "skip: no position"
    s = s[:i] + BLOCK + s[i:]
    s = s.replace("</head>", STYLE + "\n</head>", 1)
    if s != s0 and not dry:
        open(path, "w", encoding="utf8").write(s)
    return how + ("" if s != s0 else " (unchanged)")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    targets = args or [p["url"] for p in load_posts() if "청약 언박싱" in p["tag"]]
    result = {}
    for t in targets:
        p = os.path.join(ROOT, t)
        r = apply(p, dry) if os.path.exists(p) else "skip: missing"
        result.setdefault(r, []).append(t)
    for k, v in result.items():
        print(f"{k}: {len(v)}")
        if k.startswith("skip") or k.startswith("before-article"):
            for x in v:
                print("   ", x)


if __name__ == "__main__":
    main()
