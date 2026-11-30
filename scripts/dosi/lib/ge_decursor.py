# -*- coding: utf-8 -*-
"""구글 어스 캡처에 찍힌 마우스 커서를 찾아 지운다.
사용: python3 ge_decursor.py <캡처 폴더> [출력 폴더(기본: 같은 폴더 덮어쓰기, 원본은 <폴더>_orig에 보관)]
- 커서 모양(cursor_template.png, 검은 화살표+흰 테두리)을 화면 가운데 주변에서 찾는다.
- 찾으면 커서 자리를 가장 잘 맞는 이웃 조각으로 덮고 경계를 부드럽게 섞는다(번진 얼룩보다 무늬가 자연스럽다).
- 점수(score/px)가 400보다 크면 커서가 없는 것으로 보고 그대로 둔다.
캡처할 때 마우스를 화면 밖(잘라낼 툴바 쪽)으로 옮겨 두면 이 단계가 필요 없다(2026.12.1 라스베이거스 편에서 커서가 찍혀 다시 렌더함).
"""
import cv2, numpy as np, sys, glob, os, shutil
LIB = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1].rstrip('/'); dst = sys.argv[2] if len(sys.argv) > 2 else src
if dst == src:
    bk = src + '_orig'; os.makedirs(bk, exist_ok=True)
    for f in glob.glob(src + '/*.jpg'):
        if not os.path.exists(os.path.join(bk, os.path.basename(f))): shutil.copy2(f, bk)
os.makedirs(dst, exist_ok=True)
tp = cv2.imread(os.path.join(LIB, 'cursor_template.png')); T = tp.astype(np.float32)
L = cv2.cvtColor(tp, cv2.COLOR_BGR2GRAY); M = ((L < 70) | (L > 215)).astype(np.uint8)
for f in sorted(glob.glob(src + '/*.jpg')):
    im = cv2.imread(f); h, w = im.shape[:2]
    sx0, sy0 = max(0, w // 2 - 160), max(0, h // 2 - 160)
    win = im[sy0:min(h, h // 2 + 160), sx0:min(w, w // 2 + 160)].astype(np.float32)
    r = cv2.matchTemplate(win, T, cv2.TM_SQDIFF, mask=np.dstack([M] * 3).astype(np.float32))
    mn, _, loc, _ = cv2.minMaxLoc(r); score = mn / M.sum()
    if score > 400:
        if dst != src: shutil.copy2(f, dst)
        print(os.path.basename(f), '커서 없음', round(score)); continue
    px, py = sx0 + loc[0], sy0 + loc[1]
    mask = np.zeros((h, w), np.uint8); mask[py:py + M.shape[0], px:px + M.shape[1]] = M * 255
    mask = cv2.dilate(mask, np.ones((5, 5), np.uint8))
    ring = cv2.dilate(mask, np.ones((9, 9), np.uint8)) - mask
    best = None
    for dx in range(-40, 41, 4):
        for dy in range(-40, 41, 4):
            if abs(dx) < 22 and abs(dy) < 28: continue
            sh = np.roll(np.roll(im, dy, 0), dx, 1)
            d = ((sh.astype(np.float32) - im.astype(np.float32)) ** 2).sum(2)[ring > 0].mean()
            if best is None or d < best[0]: best = (d, dx, dy)
    sh = np.roll(np.roll(im, best[2], 0), best[1], 1)
    soft = cv2.GaussianBlur(cv2.dilate(mask, np.ones((5, 5), np.uint8)).astype(np.float32) / 255, (9, 9), 0)[..., None]
    out = (sh * soft + im * (1 - soft)).astype(np.uint8)
    cv2.imwrite(os.path.join(dst, os.path.basename(f)), out, [cv2.IMWRITE_JPEG_QUALITY, 95])
    print(os.path.basename(f), '커서 지움', (px, py), round(score))
