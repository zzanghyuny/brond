#!/usr/bin/env python3
"""강남 하락 리포트 — 이미지 만들기(네온 지도·차트). 숫자는 rank.json 그대로.
사용: python3 scripts/gangnam/build_assets.py /home/claude/gangnam posts/images/gangnam-drop-2026-12
"""
import json, math, sys, os
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "rail"))
import neon  # noqa

W = Path(sys.argv[1]); OUT = Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
R = json.load(open(W / "rank.json", encoding="utf-8"))
KB = json.load(open(W / "kb.json", encoding="utf-8")); KB.update(json.load(open(W / "kb_extra.json", encoding="utf-8")))
NAMES = json.load(open(HERE / "names.json", encoding="utf-8"))
def nm(r): return NAMES.get(r["kb_no"], r["name"])
def eok(man): return f"{man / 10000:.2f}억".replace(".00억", "억")

FB = FontProperties(fname="/tmp/nanum/NanumGothic-ExtraBold.ttf"); FR = FontProperties(fname="/tmp/nanum/NanumGothic-Bold.ttf")
INK, MID, SOFT, HAIR, BRASS, RED = "#111111", "#555555", "#8A8A8A", "#E3E3E3", "#C8A45C", "#C0392B"


# ---------- 1) 네온 지도: 강남3구 179개 단지 ----------
def neon_map(size, center, out, top_n=10, title=None, scale=None, panel="right", panel_w=420, foot=None):
    spec = dict(center=center, size=size, title=title, title_band=330 if title else 0, foot_band=200,
                foot=foot or ["점 = 300세대 이상 단지 · 빨간 점 = KB시세 고점 대비 3% 이상 하락(클수록 많이)", "KB부동산 KB시세(2025.1~2026.12) · 브동산 집계"],
                scale=scale or size[0] / 1080)
    S = neon.Scene(spec, str(W / f"_sat_{size[0]}x{size[1]}_{center[0]}_{center[1]}_{center[2]}.jpg"))
    img = S.base.copy(); w, h = size; sc = spec["scale"]
    cv = neon.Canvas(w, h)
    allr = R["all"]
    for r in allr:
        x, y = S.P(r["lon"], r["lat"])
        if r["kb_chg"] <= -3:
            rad = (6 + min(20, -r["kb_chg"]) * 1.1) * sc
            cv.c.arc(x, y, rad, 0, 2 * math.pi); cv.c.set_source_rgba(0.93, 0.16, 0.27, 0.95); cv.c.fill()  # BGR 메모리 → 빨강
        else:
            cv.c.arc(x, y, 4.5 * sc, 0, 2 * math.pi); cv.c.set_source_rgba(1, 1, 1, 0.75); cv.c.fill()
    a = cv.arr()
    img = neon._add(img, neon._glow(a, 6, w, h), 1.1); img = neon._add(img, neon._glow(a, 2, w, h), .6); img = neon._over(img, a)
    # 상위 n곳: 점 위 번호 배지 + 옆 목록 패널(이름이 겹치지 않게)
    lay = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(lay)
    fb = neon.FB(int(22 * sc))
    for i, r in enumerate(R["top20"][:top_n], 1):
        x, y = S.P(r["lon"], r["lat"]); rr = 17 * sc
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, 245), outline=(225, 40, 70, 255), width=max(2, int(3 * sc)))
        d.text((x, y + 1), str(i), font=fb, fill=(17, 17, 17, 255), anchor="mm")
    if not panel:
        img = neon._pil_over(img, lay); lay = None
    if panel:
      pw = int(panel_w * sc); px = w - pw - int(24 * sc) if panel == "right" else int(24 * sc)
      py = int((360 if title else 24) * sc); lh = int(44 * sc)
      d.rounded_rectangle([px, py, px + pw, py + lh * top_n + int(70 * sc)], int(12 * sc), fill=(10, 10, 12, 215), outline=(255, 255, 255, 60))
      d.text((px + 20 * sc, py + 16 * sc), "고점 대비 하락 TOP" + str(top_n), font=neon.FB(int(24 * sc)), fill=(230, 184, 92, 255))
      for i, r in enumerate(R["top20"][:top_n], 1):
          yy = py + int(58 * sc) + (i - 1) * lh
          d.text((px + 20 * sc, yy), f"{i}", font=neon.FB(int(22 * sc)), fill=(255, 90, 110, 255))
          d.text((px + 56 * sc, yy), nm(r), font=neon.FR(int(22 * sc)), fill=(255, 255, 255, 255))
          d.text((px + pw - 20 * sc, yy), f"{r['kb_chg']:.1f}%".replace("-", "-"), font=neon.FB(int(22 * sc)), fill=(255, 90, 110, 255), anchor="ra")
    if lay is not None: img = neon._pil_over(img, lay)
    # 구 이름
    lay = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(lay)
    for g, (lo, la) in {"강남구": (127.050, 37.512), "서초구": (127.010, 37.478), "송파구": (127.118, 37.500)}.items():
        x, y = S.P(lo, la); s = neon.FB(int(40 * sc))
        d.text((x, y), g, font=s, fill=(255, 255, 255, 150), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 120))
    img = neon._pil_over(img, lay)
    img = neon._pil_over(img, S.texts)
    cv2.imwrite(str(out), img, [cv2.IMWRITE_JPEG_QUALITY, 88])


# ---------- 2) 차트 ----------
def chart_top20(out):
    t = R["top20"]; n = len(t)
    fig = plt.figure(figsize=(6.4, 0.46 * n + 1.6), dpi=170); ax = fig.add_axes([0.44, 0.03, 0.53, 0.86])
    ys = np.arange(n)[::-1]; vals = [r["kb_chg"] for r in t]
    cols = [INK if r["verdict"] == "진짜 하락" else SOFT for r in t]
    ax.barh(ys, vals, color=cols, height=0.62)
    for y, r in zip(ys, t):
        ax.text(r["kb_chg"] - 0.3, y, f"{r['kb_chg']:+.1f}%", va="center", ha="right", fontproperties=FB, fontsize=12, color=INK)
        ax.text(-21.5 - 0.3, y, "", va="center")
    ax.set_yticks(ys); ax.set_yticklabels([f"{i}. {nm(r)}" for i, r in enumerate(t, 1)], fontproperties=FR, fontsize=13)
    ax.set_xlim(-22, 0); ax.set_xticks([])
    for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(HAIR); ax.tick_params(axis="y", length=0)
    fig.text(0.03, 0.965, "강남3구 고점 대비 하락률 TOP20", fontproperties=FB, fontsize=17, color=INK)
    fig.text(0.03, 0.935, "KB시세(대표 타입) 2025.1 이후 고점 → 2026.12", fontproperties=FR, fontsize=11, color=MID); fig.text(0.03, 0.912, "진한 막대 = 최근 실거래도 함께 하락(진짜 하락)", fontproperties=FR, fontsize=11, color=MID)
    fig.savefig(out, facecolor="white"); plt.close(fig)


def chart_series(kb_no, excl, title, out):
    t = next(t for t in KB[kb_no]["types"] if abs(t["excl"] - excl) < 0.05)
    ch = [r for r in t["chart"] if r["기준년월"] >= "202501"]
    xs = list(range(len(ch))); kbv = [r["매매일반거래가"] / 10000 for r in ch]
    fig = plt.figure(figsize=(10, 5.6), dpi=110); ax = fig.add_axes([0.07, 0.14, 0.9, 0.66])
    for i, r in enumerate(ch):
        lst = list(r.get("매매실거래금액리스트") or [])
        for x in r.get("직거래금액리스트") or []:
            if x in lst: lst.remove(x)
        if lst: ax.scatter([i] * len(lst), [v / 10000 for v in lst], s=28, color=BRASS, alpha=0.85, zorder=3, linewidths=0)
    ax.plot(xs, kbv, color=INK, lw=2.6, zorder=4)
    pk = int(np.argmax(kbv)); ax.scatter([pk], [kbv[pk]], s=70, color=INK, zorder=5)
    ax.annotate(f"고점 {kbv[pk]:.2f}억\n({ch[pk]['기준년월'][:4]}.{ch[pk]['기준년월'][4:]})", (pk, kbv[pk]), xytext=(10, 12), textcoords="offset points", fontproperties=FB, fontsize=11.5)
    ax.annotate(f"12월 {kbv[-1]:.2f}억", (xs[-1], kbv[-1]), xytext=(-70, -32), textcoords="offset points", fontproperties=FB, fontsize=11.5, color=RED)
    ax.set_xticks([i for i, r in enumerate(ch) if r["기준년월"][4:] in ("01", "04", "07", "10")])
    ax.set_xticklabels([f"{r['기준년월'][2:4]}.{r['기준년월'][4:]}" for r in ch if r["기준년월"][4:] in ("01", "04", "07", "10")], fontproperties=FR, fontsize=11)
    for lab in ax.get_yticklabels(): lab.set_fontproperties(FR)
    ax.set_ylabel("억원", fontproperties=FR); ax.grid(axis="y", color=HAIR); [ax.spines[s].set_visible(False) for s in ("top", "right")]
    fig.text(0.07, 0.92, title, fontproperties=FB, fontsize=17); fig.text(0.07, 0.865, "검은 선 = KB 일반거래가(월) · 황동 점 = 실거래 한 건(직거래 제외)", fontproperties=FR, fontsize=11, color=MID)
    fig.text(0.07, 0.03, "자료: KB부동산 KB시세·실거래(국토교통부 신고) · 2026년 12월은 12월 11일 조회 기준", fontproperties=FR, fontsize=9.5, color=SOFT)
    fig.savefig(out, facecolor="white"); plt.close(fig)


def chart_gu(out):
    s = R["summary"]["by_gu"]; allr = R["all"]
    fig = plt.figure(figsize=(10, 4.6), dpi=110); ax = fig.add_axes([0.13, 0.16, 0.82, 0.62])
    gus = ["강남구", "서초구", "송파구"]; ys = np.arange(3)[::-1]
    for y, g in zip(ys, gus):
        rs = [r for r in allr if r["gu"] == g]; n = len(rs)
        b = [sum(r["kb_chg"] <= -10 for r in rs), sum(-10 < r["kb_chg"] <= -5 for r in rs), sum(-5 < r["kb_chg"] <= -3 for r in rs), sum(r["kb_chg"] > -3 for r in rs)]
        left = 0
        for v, c in zip(b, [INK, MID, SOFT, HAIR]):
            ax.barh(y, v / n * 100, left=left, color=c, height=0.58)
            if v / n > 0.06: ax.text(left + v / n * 50, y, f"{v}", ha="center", va="center", color="white" if c != HAIR else INK, fontproperties=FB, fontsize=12)
            left += v / n * 100
        ax.text(101, y, f"{n}곳", va="center", fontproperties=FR, fontsize=11, color=MID)
    ax.set_yticks(ys); ax.set_yticklabels(gus, fontproperties=FB, fontsize=13); ax.set_xlim(0, 108); ax.set_xticks([])
    [ax.spines[k].set_visible(False) for k in ("top", "right", "bottom", "left")]; ax.tick_params(length=0)
    fig.text(0.04, 0.92, "구별로 보면: 고점 대비 얼마나 빠졌나 (단지 수)", fontproperties=FB, fontsize=16)
    for i, (lab, c) in enumerate(zip(["-10% 이상", "-5~-10%", "-3~-5%", "-3% 미만·보합"], [INK, MID, SOFT, HAIR])):
        fig.patches.append(plt.Rectangle((0.04 + i * 0.22, 0.83), 0.018, 0.035, transform=fig.transFigure, color=c, figure=fig))
        fig.text(0.064 + i * 0.22, 0.838, lab, fontproperties=FR, fontsize=10.5)
    fig.text(0.04, 0.04, "300세대 이상 단지, 대표 타입 KB 일반거래가 기준(2025.1 이후 최고 → 2026.12)", fontproperties=FR, fontsize=9.5, color=SOFT)
    fig.savefig(out, facecolor="white"); plt.close(fig)


if __name__ == "__main__":
    neon_map((1600, 1000), (127.088, 37.503, 11.42), OUT / "map-gangnam3.jpg", top_n=10, scale=1.15)
    neon_map((1080, 1080), (127.052, 37.503, 11.5), OUT / "map-gangnam3-sq.jpg", top_n=10, scale=1.0, panel=None, foot=["빨간 점 = KB시세 고점 대비 3% 이상 하락 · 숫자 = 순위", "KB부동산 KB시세 · 브동산 집계"])
    chart_top20(OUT / "chart-top20.png")
    chart_series("186", 76.79, "대치 은마 전용 76m² — KB시세와 실거래", OUT / "chart-eunma.png")
    chart_series("92", 183.41, "압구정 신현대 전용 183m² — KB시세와 실거래", OUT / "chart-sinhyundai.png")
    chart_gu(OUT / "chart-gu.png")
    print("ok")
