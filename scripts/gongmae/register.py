#!/usr/bin/env python3
"""공매 주간 글 등록 + 어사이드 전달 묶음.

  python3 scripts/gongmae/register.py <slug>          # posts-data.js · sitemap.xml · feed.xml · posts-manifest.json, _entry.json 삭제
  python3 scripts/gongmae/register.py <slug> --pack [--small]
      # tmp/drive/<폴더 이름>/ 에 드라이브 전달 파일 묶기(커밋 안 됨): 네이버 원고·이미지 + 쇼츠 2편(+썸네일·업로드 정보) + 카드뉴스
      # 쇼츠는 $RANK_OUT(기본 /tmp/rank-out/)의 gongmae-wNN-apt/offi.mp4, 카드뉴스는 tmp/gongmae-cards/
      # --small: 영상을 3MB 이하로 다시 인코딩(Paul 컴퓨터 없이 Google Drive 커넥터로 올릴 때만, 원본은 대화에 SendUserFile)

등록 뒤 python3 scripts/apply_brand_icons.py 를 실행한다(이 스크립트가 끝에 자동 실행).
여러 번 실행해도 결과가 같다(이미 들어 있으면 건너뜀).
"""
import argparse
import datetime as dt
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SITE = "https://www.brandongsan.com"


def js_str(s):
    return json.dumps(s, ensure_ascii=False)


def register(slug):
    img = ROOT / "posts" / "images" / slug
    ef = img / "_entry.json"
    pd = ROOT / "posts-data.js"
    p = pd.read_text("utf-8")
    e = json.loads(ef.read_text("utf-8")) if ef.exists() else None
    if f'id: "{slug}"' not in p:
        if not e:
            sys.exit("_entry.json이 없습니다 — build_post.py를 먼저 실행하세요.")
        line = (f'  {{ id: "{slug}", category: "realestate", region: {js_str(e["region"])}, tag: {js_str(e["tag"])}, title: {js_str(e["title"])}, '
                f'date: "{e["date"]}", dateLabel: {js_str(e["dateLabel"])}, url: "{e["url"]}", thumb: "{e["thumb"]}", preview: `{e["preview"]}` }},\n')
        p = p.replace("const POSTS = [\n", "const POSTS = [\n" + line, 1)
        pd.write_text(p, "utf-8")
    e = e or {}
    date = e.get("date") or re.search(rf'id: "{slug}".*?date: "([\d-]+)"', p, re.S).group(1)
    title = e.get("title") or re.search(rf'id: "{slug}".*?title: "(.*?)", date', p, re.S).group(1)
    sm = ROOT / "sitemap.xml"
    s = sm.read_text("utf-8")
    if f"posts/{slug}.html" not in s:
        new = f"  <url><loc>{SITE}/posts/{slug}.html</loc><lastmod>{date}</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>\n"
        i = s.index("  <url>")
        sm.write_text(s[:i] + new + s[i:], "utf-8")
    fx = ROOT / "feed.xml"
    f = fx.read_text("utf-8")
    if f"posts/{slug}.html</link>" not in f:
        pub = (dt.datetime.fromisoformat(date) + dt.timedelta(hours=8)).strftime("%a, %d %b %Y %H:%M:%S +0900")
        desc = re.sub(r"<[^>]+>", " ", e.get("preview", "")).strip()
        item = f"""    <item>
      <title>{html.escape(title)}</title>
      <link>{SITE}/posts/{slug}.html</link>
      <guid isPermaLink="true">{SITE}/posts/{slug}.html</guid>
      <pubDate>{pub}</pubDate>
      <category>부동산이야기</category>
      <category>공매 브리핑</category>
      <description>{html.escape(re.sub(r"\s+", " ", desc))}</description>
    </item>
"""
        f = f.replace("    <item>\n", item + "    <item>\n", 1)
        f = re.sub(r"<lastBuildDate>.*?</lastBuildDate>", f"<lastBuildDate>{pub}</lastBuildDate>", f, count=1)
        fx.write_text(f, "utf-8")
    nh = ROOT / "naver-html" / f"{slug}.html"
    mf = ROOT / "posts-manifest.json"
    m = json.loads(mf.read_text("utf-8"))
    if nh.exists() and not any(x["slug"] == slug for x in m["posts"]):
        meta = dict(re.findall(r"^(\w+): (.*)$", nh.read_text("utf-8").split("-->")[0], re.M))
        no = int(re.search(r"No\.(\d+)", e.get("tag", "No.0")).group(1))
        m["posts"].insert(0, {"slug": slug, "number": no, "title": title, "category": "부동산", "naver_category": meta.get("naver_category", "부동산정보"),
                              "date": date, "site_url": f"{SITE}/posts/{slug}.html", "naver_html": f"naver-html/{slug}.html",
                              "naver_title": meta.get("title", title), "naver_tags": meta.get("tags", "").split(","),
                              "cover_candidates": [f"{SITE}/posts/images/{slug}/chart-top.png"], "naver_published": False,
                              "naver_post_id": None, "published_at": None})
        mf.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", "utf-8")
    if ef.exists():
        ef.unlink()
    subprocess.run([sys.executable, str(ROOT / "scripts" / "apply_brand_icons.py")], check=True, stdout=subprocess.DEVNULL)
    print("등록:", slug)


def small(src, dst, limit=2.9e6):
    """드라이브 커넥터 한도(약 3.1MB)에 맞춰 다시 인코딩."""
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)],
                               capture_output=True, text=True).stdout.strip() or 50)
    for f in (1.0, 0.85, 0.7, 0.55):
        vb = int((limit * 8 / dur - 64000) * f)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(src), "-c:v", "libx264", "-preset", "veryfast", "-b:v", str(vb),
                        "-maxrate", str(vb), "-bufsize", str(vb * 2), "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", str(dst)], check=True)
        if dst.stat().st_size <= limit:
            return
    print("경고: 3MB 아래로 못 줄임", dst, dst.stat().st_size)


def pack(slug, make_small=False):
    """드라이브 '브동산 공매 브리핑' 폴더에 올릴 묶음. 네이버 원고의 이미지는 나온 순서대로 이미지/NN_<파일> 사본."""
    nh = ROOT / "naver-html" / f"{slug}.html"
    src = nh.read_text("utf-8")
    meta = dict(re.findall(r"^(\w+): (.*)$", src.split("-->")[0], re.M))
    pdj = (ROOT / "posts-data.js").read_text("utf-8")
    date = re.search(rf'id: "{slug}".*?date: "([\d-]+)"', pdj, re.S).group(1)
    wl = re.search(r"공매 (\d+월 \d주)", meta["title"]).group(1)
    folder = ROOT / "tmp" / "drive" / f"{date} {wl} 수도권 공매 ({slug})"
    if folder.exists():
        shutil.rmtree(folder)
    (folder / "이미지").mkdir(parents=True)
    base = f"{SITE}/posts/images/{slug}/"
    names = []
    for k, fn in enumerate(dict.fromkeys(re.findall(re.escape(base) + r"([\w.\-]+)", src)), 1):
        p = ROOT / "posts" / "images" / slug / fn
        if p.exists():
            nm = f"{k:02d}_{fn}"
            shutil.copy(p, folder / "이미지" / nm)
            names.append(nm)
    shutil.copy(nh, folder / "01_네이버원고.html")
    # 쇼츠 2편(유튜브 쇼츠·네이버 클립 공통) + 업로드 정보
    ro = Path(os.environ.get("RANK_OUT", "/tmp/rank-out/"))
    wtag = slug.split("-")[-1]
    shorts = []
    for n, (tag, nm) in enumerate((("apt", "아파트TOP5"), ("offi", "오피스텔TOP5")), 2):
        mp4 = ro / f"gongmae-{wtag}-{tag}.mp4"
        if not mp4.exists():
            continue
        dst = folder / f"0{n}_쇼츠{n - 1}-{nm}.mp4"
        small(mp4, dst) if make_small else shutil.copy(mp4, dst)
        th = ro / f"gongmae-{wtag}-{tag}-thumbnail.png"
        if th.exists():
            shutil.copy(th, folder / f"0{n}_쇼츠{n - 1}-썸네일.png")
        shorts.append(dst.name)
    up = ROOT / "tmp" / "gongmae-shorts" / "업로드정보.txt"
    if up.exists():
        shutil.copy(up, folder / "04_쇼츠-업로드-정보.txt")
    cards = ROOT / "tmp" / "gongmae-cards"
    ncard = 0
    if cards.exists():
        (folder / "05_카드뉴스").mkdir()
        for f in sorted(cards.iterdir()):
            shutil.copy(f, folder / "05_카드뉴스" / f.name)
            ncard += f.suffix == ".png"
    (folder / "00_읽어주세요.txt").write_text(
        f"""브동산 공매 브리핑 — {wl} 수도권 공매 ({slug})

올릴 곳: 네이버 블로그 '{meta.get('naver_category', '부동산정보')}' 카테고리
네이버 제목: {meta['title']}
태그: {meta.get('tags', '')}
대표사진: 이미지/{names[0] if names else '01_chart-top.png'} (종류별 상위 5곳 그래프)

순서 (금요일에 받는 대로 바로 게시)
1. 네이버 블로그: 01_네이버원고.html을 위에서부터 그대로 옮깁니다. 이미지는 '이미지' 폴더의 번호 순서대로(표가 그림으로 들어간 자리는 table 그림). 사이트 글 링크는 그대로 둡니다. 쇼핑커넥트는 넣지 않습니다.
2. 쇼츠 {len(shorts)}편({", ".join(shorts) or "없음"}): 유튜브 쇼츠와 네이버 클립에 같은 영상을 올립니다. 제목·설명·해시태그·고정 댓글은 04_쇼츠-업로드-정보.txt.
3. 카드뉴스 {ncard}장(05_카드뉴스): 네이버 클립 게시물 + 유튜브 이미지 게시물. 캡션은 05_카드뉴스/카드뉴스-캡션.txt.
4. 클립은 정보 스티커로 1번 네이버 글을 연결합니다.
5. 게시를 마치면 이 폴더 이름 앞에 [게시완료]를 붙이고, 올린 주소를 06_업로드주소.txt에 적어 주세요.

사이트 글: {SITE}/posts/{slug}.html
사진 출처: 온비드(한국자산관리공사) 공매 물건 사진 — 캡션·설명의 출처 표기를 지우지 마세요.
""", "utf-8")
    (folder / "06_업로드주소.txt").write_text("네이버 블로그:\n유튜브 쇼츠1:\n유튜브 쇼츠2:\n네이버 클립:\n", "utf-8")
    print(folder)
    for x in sorted(folder.rglob("*")):
        if x.is_file():
            print(" ", x.relative_to(folder), x.stat().st_size)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--pack", action="store_true")
    ap.add_argument("--small", action="store_true")
    a = ap.parse_args()
    pack(a.slug, a.small) if a.pack else register(a.slug)
