# -*- coding: utf-8 -*-
"""비트코인 고점 대비 하락 막대 그래프 (흑백). 출처 수치만 사용: 연합뉴스(2025.10.6 코인베이스 기준),
토큰포스트마켓(2026.12.3 KST 00:02 · 2026.12.4 KST 04:59)."""
import sys, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
B = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc')
R = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
INK, MID, SOFT, HAIR = '#111111', '#555555', '#8A8A8A', '#E3E3E3'
labels = ['2025.10.6\n사상 최고가(코인베이스)', '2026.12.3 KST 00:02', '2026.12.4 KST 04:59']
vals = [126280, 59439, 51346]
fig = plt.figure(figsize=(7.75, 5.2), dpi=200, facecolor='white')
ax = fig.add_axes([0.06, 0.2, 0.9, 0.62])
ax.bar(range(3), vals, width=0.6, color=['#8A8A8A', MID, INK], zorder=3)
for i, v in enumerate(vals):
    ax.text(i, v + 1800, f'{v:,}달러', ha='center', va='bottom', fontproperties=B, fontsize=12, color=INK)
ax.set_xticks(range(3))
ax.set_xticklabels(labels, fontproperties=R, fontsize=9, color=MID)
ax.set_yticks([]); ax.set_ylim(0, 145000)
for s in ['top', 'right', 'left']:
    ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color(HAIR)
ax.text(2, vals[2] + 15000, '최고가 대비 약 -59%', ha='center', fontproperties=B, fontsize=13, color=INK)
fig.text(0.05, 0.93, '비트코인 사상 최고가 대비 하락', fontproperties=B, fontsize=14, color=INK, va='center')
fig.text(0.95, 0.93, '단위: 달러(USD) · 시점별 시세', fontproperties=R, fontsize=8.2, color=SOFT, ha='right', va='center')
fig.text(0.05, 0.03, '출처: 연합뉴스(2025.10.6, 코인베이스 기준 12만6,279.63달러), 토큰포스트마켓(2026.12.3·12.4 KST). 현재가가 아님.', fontproperties=R, fontsize=7.4, color=SOFT)
fig.savefig(os.path.join(OUT, 'chart-btc-drawdown.png'), facecolor='white')
plt.close(fig)
print('ok')
