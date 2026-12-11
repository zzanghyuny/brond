#!/usr/bin/env python3
"""강남 하락 리포트 등록: posts-data.js · sitemap · feed · manifest (+썸네일·쿠팡·아이콘)."""
import json, subprocess, sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
W = Path(sys.argv[1])
m = json.load(open(W / "post_meta.json", encoding="utf-8"))
slug, T, D = m["slug"], m["title"], m["date"]
PREVIEW = ("<p>강남3구 300세대 이상 179곳 중 KB시세가 고점보다 3% 넘게 내린 곳은 45곳.</p>"
           "<p>1위 압구정 현대8차 -17.9%, 2위 은마 -17.7%. 실거래로도 확인된 '진짜 하락'은 20곳.</p>")
NAVER_TITLE = "강남 아파트 고점 대비 가장 많이 빠진 곳은? | 은마·압구정 KB시세로 확인해 봤어요"
TAGS = ["강남집값", "강남아파트", "은마아파트", "압구정현대", "강남3구", "집값하락", "KB시세", "대치동", "잠실주공5단지"]

p = ROOT / "posts-data.js"; s = p.read_text(encoding="utf-8")
if f'id: "{slug}"' not in s:
    line = (f'  {{ id: "{slug}", category: "realestate", region: "서울", tag: "{m["tag"]}", title: {json.dumps(T, ensure_ascii=False)}, '
            f'date: "{D}", dateLabel: "{m["dl"]}", url: "posts/{slug}.html", thumb: "posts/images/{slug}/thumb.jpg", preview: `{PREVIEW}` }},\n')
    i = s.index('  { id: "'); p.write_text(s[:i] + line + s[i:], encoding="utf-8")
p = ROOT / "sitemap.xml"; s = p.read_text(encoding="utf-8")
if f"posts/{slug}.html" not in s:
    s = s.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                  f'  <url><loc>https://www.brandongsan.com/posts/{slug}.html</loc><lastmod>{D}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n', 1)
    p.write_text(s, encoding="utf-8")
p = ROOT / "feed.xml"; s = p.read_text(encoding="utf-8")
if f"posts/{slug}.html" not in s:
    item = f"""    <item>
      <title>{escape(T)}</title>
      <link>https://www.brandongsan.com/posts/{slug}.html</link>
      <guid isPermaLink="true">https://www.brandongsan.com/posts/{slug}.html</guid>
      <pubDate>Sat, 12 Dec 2026 09:00:00 +0900</pubDate>
      <category>부동산이야기</category>
      <category>서울</category>
      <description>{escape(m["desc"])}</description>
    </item>
"""
    i = s.index("    <item>"); p.write_text(s[:i] + item + s[i:], encoding="utf-8")
p = ROOT / "posts-manifest.json"; mf = json.load(open(p, encoding="utf-8"))
if not any(x["slug"] == slug for x in mf["posts"]):
    n = max(x.get("number") or 0 for x in mf["posts"]) + 1
    mf["posts"].insert(0, {"slug": slug, "number": n, "title": T, "category": "부동산", "naver_category": "부동산정보", "date": D,
                           "site_url": f"https://www.brandongsan.com/posts/{slug}.html", "naver_html": f"naver-html/{slug}.html",
                           "naver_title": NAVER_TITLE, "naver_tags": TAGS,
                           "cover_candidates": [f"https://www.brandongsan.com/posts/images/{slug}/map-gangnam3.jpg"],
                           "naver_published": False, "naver_post_id": None, "published_at": None})
    json.dump(mf, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
for cmd in (["python3", "scripts/build_thumbs.py", slug], ["python3", "scripts/coupang/apply_coupang.py", f"posts/{slug}.html"], ["python3", "scripts/apply_brand_icons.py"]):
    subprocess.run(cmd, cwd=ROOT)
print("registered", slug)
