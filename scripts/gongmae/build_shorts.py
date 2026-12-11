#!/usr/bin/env python3
"""공매 주간 → 랭킹 쇼츠 2편(아파트 TOP10 · 오피스텔 TOP10) 설정과 사진 프레임 만들기. 같은 영상을 유튜브 쇼츠·네이버 클립에 올린다.

  python3 scripts/gongmae/build_shorts.py <주간 JSON>
→ tmp/gongmae-shorts/gongmae-apt.json · gongmae-offi.json (렌더 설정, 커밋하지 않음). 영상은 종류별 TOP5(45초 안팎), 10위까지는 사이트 글.
  $RANK_IMG/gongmae-apt/{1..10}.jpg, hook.jpg (온비드 사진 → 1080×1920, scripts/unsold_stats/compose.py)
그다음:  cd scripts/shorts && for k in apt offi; do python3 make_rank.py ../../tmp/gongmae-shorts/gongmae-$k.json tts && python3 make_rank.py ../../tmp/gongmae-shorts/gongmae-$k.json render; done
→ $RANK_OUT/gongmae-<wNN>-apt.mp4 + -thumbnail.png (기본 /tmp/rank-out/)

사이트 글(build_post.py)을 먼저 만들어 posts/images/<slug>/p-apt-N.jpg·p-offi-N.jpg가 있어야 한다.
숫자는 JSON 값 그대로(계산 없음). 투자 권유·권리 판단 문구 없음.
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from build_post import has_rtms, kb_asof_of, label, mlabel, week_of_month, when, ymd_dot  # noqa: E402

D = json.loads(Path(sys.argv[1]).read_text("utf-8"))
wk = D["week"]
mon, sun = dt.date.fromisoformat(wk["start"]), dt.date.fromisoformat(wk["end"])
SLUG = f"gongmae-{wk['label']}"
IMG = ROOT / "posts" / "images" / SLUG
OUTCFG = ROOT / "tmp" / "gongmae-shorts"
OUTCFG.mkdir(parents=True, exist_ok=True)
RANK_IMG = Path(os.environ.get("RANK_IMG", "/tmp/rank-img/"))
WL = week_of_month(mon)
SPAN = f"{mon.month}/{mon.day}~{sun.month}/{sun.day}"
SIDO = {"서울특별시": "서울", "경기도": "경기", "인천광역시": "인천"}
CREDIT = "사진: 온비드(한국자산관리공사) 공매 물건 사진"
tbk = D.get("top_by_kind") or {}
first = next((r for k in ("아파트", "오피스텔") for r in (tbk.get(k) or [])[:1]), None)
if not first:
    sys.exit("순위가 비어 있어 쇼츠를 만들지 않습니다.")
KB_ASOF = kb_asof_of(tbk.get(k) or [] for k in ("아파트", "오피스텔"))


def src_lines(v):
    """출처 두 줄 — 이 영상 순위에 국토부 실거래가로 맞춘 물건이 있으면 함께 밝힌다(2026.12.4)."""
    rt = has_rtms([v])
    s1 = f"온비드 공매({D['collected_at'][:10].replace('-', '.')} 수집) · KB부동산 일반거래가({KB_ASOF})" + (" · 국토부 실거래가" if rt else "")
    return [s1, "사진: 온비드(한국자산관리공사) · 권리관계는 공고문 확인 · 투자 권유 아님"]


N_SHORT = 5   # 쇼츠는 종류별 TOP5(나레이션 1.2배 기준 45초 안팎, 2026.12.02 쇼츠 속도 개정). TOP10 전체는 사이트 글.


def clean(s):
    return re.sub(r"\s*\(.*?\)", "", s or "").strip()


def say_time(v):
    """'202612091700' → '12월 9일 수요일 오후 5시' (나레이션용)."""
    v = str(v)
    d = dt.date(int(v[:4]), int(v[4:6]), int(v[6:8]))
    h, mi = int(v[8:10]), int(v[10:12])
    ap = "오전" if h < 12 else "오후"
    h12 = h if h <= 12 else h - 12
    return f"{d.month}월 {d.day}일 {'월화수목금토일'[d.weekday()]}요일 {ap} {h12}시" + (f" {mi}분" if mi else "")


def blank(out, text):
    """사진이 없는 물건: 어두운 바탕 + 작은 안내(정보 띠는 렌더러가 그린다)."""
    im = Image.new("RGB", (1080, 1920), (20, 20, 22))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/tmp/nanum/NanumGothic-Regular.ttf", 30)
    d.text((540, 700), text, font=f, fill=(120, 118, 112), anchor="mm")
    im.save(out, quality=90)


def frame(src, out):
    if src and Path(src).exists():
        subprocess.run([sys.executable, str(ROOT / "scripts" / "unsold_stats" / "compose.py"), str(src), str(out), CREDIT], check=True)
    else:
        blank(out, "온비드에 사진이 없는 물건")


for kind, tag in (("아파트", "apt"), ("오피스텔", "offi")):
    v = (tbk.get(kind) or [])[:N_SHORT]
    if not v:
        print(kind, "순위 없음 — 건너뜀")
        continue
    key = f"gongmae-{tag}"
    d = RANK_IMG / key
    d.mkdir(parents=True, exist_ok=True)
    items = []
    for i, r in enumerate(v, 1):
        place, name, area = label(r)
        m = r["market"]
        cx = clean(m.get("complex")) or name
        sgg = f"{SIDO.get(r.get('sido'), '')} {(r.get('sgg') or '').split()[0] if r.get('sgg') else ''}".strip()
        frame(IMG / f"p-{tag}-{i}.jpg", d / f"{i}.jpg")
        pct = m["lowest_to_market_pct"]
        it = dict(rank=i, name=name, hh=0, photo=True,
                  sub=f"{r.get('sido', '')[:2]} {r.get('sgg') or ''} · 최저입찰가 {r['lowest_txt']}".strip(),
                  val=f"{mlabel(m)}의 {pct}%", short=f"{pct}%", end_name=cx,
                  narr=(f"{i}위, {sgg} {cx}. 최저입찰가 {r['lowest_txt']}, 시세의 {pct}퍼센트." if i <= 3
                        else f"{i}위, {sgg} {cx}. 시세의 {pct}퍼센트."))
        if i == 1:
            it["narr"] = (f"1위는 {sgg} {cx}. 최저입찰가는 {r['lowest_txt']}. {mlabel(m)} {m['median_txt']}의 {pct}퍼센트입니다. "
                          + ("최근 실거래 한 건 기준이에요. " if m.get("few_deals") and m.get("deals") == 1 else
                             "실거래가 적은 곳이에요. " if m.get("few_deals") else "")
                          + f"입찰 마감은 {say_time(r['bid_end'])}.")
        items.append(it)
    frame(IMG / f"p-{tag}-1.jpg", d / "hook.jpg")
    t1 = v[0]
    C = dict(out=f"gongmae-{wk['label'].split('-')[1]}-{tag}", ring=False, min_item=3.4, min_top=4.6, src=src_lines(v),
             hook=dict(q1=f"다음 주 수도권 공매 {kind}", q2="가장 싸게 나온 곳은?",
                       sub=f"{SPAN} 입찰 · 최저입찰가 ÷ {'시세' if has_rtms([v]) else 'KB 시세'} · 온비드"),
             end=dict(title=f"수도권 공매 {kind} TOP{len(v)} · {WL}", q=f"1위 시세의 {t1['market']['lowest_to_market_pct']}%",
                      note="10위까지·사진은 브동산 · 권리관계는 공고문 확인"),
             narr=dict(s1=f"다음 주 수도권 공매 {kind}, 시세보다 가장 싸게 시작하는 곳은? {len(v)}위부터 갑니다.",
                       end="입찰 전엔 온비드 공고문의 임차인과 명도 조건을 꼭 확인하세요. 10위까지는 브동산에서."),
             items=items)
    (OUTCFG / f"{key}.json").write_text(json.dumps(C, ensure_ascii=False, indent=1), "utf-8")
    print(key, C["out"], len(items))

# 업로드 정보(유튜브 쇼츠·네이버 클립 공통) — register.py --pack이 드라이브 묶음에 넣는다
site = f"https://www.brandongsan.com/posts/{SLUG}.html"
lines = [f"브동산 공매 브리핑 — {WL} 수도권 공매 쇼츠 2편 (유튜브 쇼츠 + 네이버 클립에 같은 영상)", ""]
for n, (kind, tag) in enumerate((("아파트", "apt"), ("오피스텔", "offi")), 2):
    v = (tbk.get(kind) or [])[:N_SHORT]
    if not v:
        continue
    t1 = v[0]
    lines += [f"[0{n}] {kind} TOP{len(v)}",
              f"제목: 다음 주 수도권 공매 {kind}, 시세보다 가장 싸게 나온 곳 TOP{len(v)} | 1위 {mlabel(t1['market'])}의 {t1['market']['lowest_to_market_pct']}% #공매",
              f"설명: {SPAN} 입찰이 끝나는 서울·경기·인천 공매 {kind}{'를' if kind == '아파트' else '을'} 최저입찰가 ÷ "
              + ("시세(KB 일반거래가, 없으면 국토부 실거래가) " if has_rtms([v]) else "KB 시세 ")
              + f"순으로 줄 세운 TOP5입니다(10위까지는 사이트). "
              f"1위 {label(t1)[1]}({label(t1)[0]}) 최저입찰가 {t1['lowest_txt']}. 권리관계·명도 조건은 온비드 공고문으로 꼭 확인하세요. 투자 권유가 아닙니다.",
              f"전체 순위와 사진: {site}",
              "해시태그: #공매 #온비드 #수도권공매 #" + kind + "공매 #부동산 #브동산",
              f"고정 댓글: 6~10위와 물건 사진, 감정가·입찰 마감 시각은 브동산 사이트 글에 있어요 → {site}",
              ""]
lines += ["[올릴 때 메모]",
          "- 유튜브 쇼츠: 스튜디오 '관련 동영상'은 채널의 최신 가로 영상(미분양 랭킹 본편 등)으로.",
          "- 네이버 클립: 같은 영상 업로드, 정보 스티커로 이번 주 공매 네이버 블로그 글 연결, AI 활용 설정 켜기.",
          "- 영상 속 사진은 온비드(한국자산관리공사) 공매 물건 사진입니다. 설명에서 출처 문구를 지우지 마세요."]
(OUTCFG / "업로드정보.txt").write_text("\n".join(lines) + "\n", "utf-8")
print("upload info", OUTCFG / "업로드정보.txt")
