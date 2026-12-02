#!/usr/bin/env python3
"""크몽·숨고 입점용 이미지(썸네일 4:3 + 상세 이미지) 만들기 (2026.12.3).
입력: 예시 3D 캡처 폴더(k-<style>.png, k-kitchen.png, s-top.png, s-walk.png). 외부 주소·연락처는 넣지 않는다(마켓 규정).
사용: python3 scripts/3d/make_market_imgs.py <캡처폴더> <출력폴더>
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

FB = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
FR = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
INK, SOFT, BRASS, BG, LINE = (17, 17, 17), (95, 95, 95), (200, 164, 92), (255, 255, 255), (227, 227, 227)
f = lambda p, s: ImageFont.truetype(p, s)


def fit(im, w, h):
    k = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def tag(d, x, y, t, size=26):
    tw = d.textlength(t, font=f(FB, size))
    d.rounded_rectangle((x, y, x + tw + 32, y + size + 22), radius=(size + 22) // 2, fill=INK)
    d.text((x + 16, y + 8), t, font=f(FB, size), fill=(255, 255, 255))


def thumb(src, out):
    W, H = 1304, 978
    c = Image.new('RGB', (W, H), (17, 17, 17)); d = ImageDraw.Draw(c)
    c.paste(fit(Image.open(os.path.join(src, 's-top.png')).convert('RGB'), 760, H), (W - 760, 0))
    d.text((64, 96), '아파트 평면도', font=f(FB, 50), fill=BRASS)
    for i, t in enumerate(['한 장이면', '걸어 보는', '3D 집']):
        d.text((64, 170 + i * 104), t, font=f(FB, 92), fill=(255, 255, 255))
    d.text((64, 540), '입금 확인 후 24시간', font=f(FB, 40), fill=(255, 255, 255))
    d.text((64, 600), '인테리어 스타일 5종 비교', font=f(FB, 40), fill=(255, 255, 255))
    d.text((64, 660), '폰·PC로 바로 보는 3D 파일', font=f(FB, 40), fill=(255, 255, 255))
    d.rectangle((64, 760, 140, 766), fill=BRASS)
    d.text((64, 790), '브동산 3D 집들이', font=f(FB, 34), fill=BRASS)
    c.save(out, quality=88)


def page(out, title, sub, body_imgs, notes=None, H=None):
    W = 860
    blocks = []
    H = H or (220 + sum(h + 30 for _, h, _ in body_imgs) + (60 + 44 * len(notes) if notes else 0) + 40)
    c = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(c)
    d.text((48, 48), title, font=f(FB, 44), fill=INK)
    d.text((48, 118), sub, font=f(FR, 27), fill=SOFT)
    y = 200
    for im, h, t in body_imgs:
        c.paste(fit(im, W - 96, h), (48, y))
        if t:
            tag(d, 64, y + 16, t)
        y += h + 30
    if notes:
        y += 10
        for n in notes:
            d.text((48, y), '· ' + n, font=f(FR, 27), fill=INK); y += 44
    c.save(out, quality=86)


def grid(src, out):
    W = 860
    keys = [('empty', '빈 집'), ('white', '화이트톤'), ('brown', '브라운톤'), ('wood', '내추럴 우드'), ('grey', '모던 그레이'), ('hotel', '호텔식')]
    cw, ch = (W - 96 - 20) // 2, 250
    H = 200 + 3 * (ch + 20) + 40
    c = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(c)
    d.text((48, 48), '같은 집, 스타일 5종을 버튼 하나로', font=f(FB, 44), fill=INK)
    d.text((48, 118), '빈 집과 고르신 스타일을 바꿔 가며 비교합니다', font=f(FR, 27), fill=SOFT)
    for i, (k, n) in enumerate(keys):
        x, y = 48 + (i % 2) * (cw + 20), 200 + (i // 2) * (ch + 20)
        c.paste(fit(Image.open(os.path.join(src, f'k-{k}.png')).convert('RGB'), cw, ch), (x, y))
        tag(d, x + 12, y + 12, n, 22)
    c.save(out, quality=86)


def table_img(out):
    W, H = 860, 980
    c = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(c)
    d.text((48, 48), '가격', font=f(FB, 44), fill=INK)
    d.text((48, 118), '평면 하나 기준 · 스타일은 많이 고를수록 한 가지당 값이 내려갑니다', font=f(FR, 25), fill=SOFT)
    rows = [('빈 집 3D', '4,900원'), ('+ 스타일 1가지', '9,900원'), ('+ 스타일 2가지', '12,900원'),
            ('+ 스타일 3가지', '14,900원'), ('+ 스타일 4가지', '15,900원'), ('+ 스타일 5가지 모두', '16,900원')]
    y = 200
    for i, (a, b) in enumerate(rows):
        if i == 0 or i == 5:
            d.rounded_rectangle((48, y, W - 48, y + 92), radius=14, fill=(247, 244, 238) if i == 5 else (245, 245, 245))
        d.text((80, y + 24), a, font=f(FB, 34), fill=INK)
        tw = d.textlength(b, font=f(FB, 38)); d.text((W - 80 - tw, y + 21), b, font=f(FB, 38), fill=INK)
        y += 104
    y += 20
    for n in ['스타일: 화이트톤 · 브라운톤 · 내추럴 우드 · 모던 그레이 · 호텔식',
              '모두 위에서 보기 + 걸어 보기(평면 지도로 위치 표시) 포함',
              '무료 수정은 제공하지 않습니다(가구 위치 변경 등)']:
        d.text((48, y), '· ' + n, font=f(FR, 26), fill=SOFT); y += 44
    c.save(out, quality=88)


def steps_img(out):
    W, H = 860, 1090
    c = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(c)
    d.text((48, 48), '진행 순서와 꼭 알아 두실 점', font=f(FB, 44), fill=INK)
    steps = [('1', '평면도 보내기', '분양 카탈로그·모집공고·부동산 앱 평면도 캡처 1장'),
             ('2', '구매', '빈 집만, 또는 원하는 스타일 개수 선택'),
             ('3', '24시간 안에 전달', '폰·PC에서 여는 3D 파일(인터넷 없이 열림)'),
             ('4', '가족과 함께 보기', '파일을 그대로 보내면 같이 볼 수 있습니다')]
    y = 150
    for n, a, b in steps:
        d.ellipse((48, y, 112, y + 64), fill=INK); tw = d.textlength(n, font=f(FB, 32)); d.text((80 - tw / 2, y + 10), n, font=f(FB, 32), fill=(255, 255, 255))
        d.text((136, y + 2), a, font=f(FB, 34), fill=INK); d.text((136, y + 50), b, font=f(FR, 25), fill=SOFT)
        y += 130
    d.line((48, y, W - 48, y), fill=LINE, width=2); y += 34
    for n in ['사진 같은 투시도가 아니라, 직접 돌리고 걸어 보는 웹 3D입니다.',
              '치수가 적힌 평면도는 치수대로, 없으면 전용면적으로 비율을 맞춥니다.',
              '가구 배치 참고용입니다. 실측·시공용이 아닙니다.',
              'AI 도구로 만들고 화면을 확인한 뒤 전달합니다.',
              '제작을 시작한 뒤에는 단순 변심 환불이 어렵습니다.',
              '받은 평면도와 파일은 전달 90일 뒤 지웁니다.']:
        d.text((48, y), '· ' + n, font=f(FR, 26), fill=INK); y += 52
    c.save(out, quality=88)


def main(src, out):
    os.makedirs(out, exist_ok=True)
    o = lambda n: os.path.join(out, n)
    im = lambda n: Image.open(os.path.join(src, n)).convert('RGB')
    thumb(src, o('01_썸네일_4x3.jpg'))
    page(o('02_상세_소개.jpg'), '평면도 한 장으로 만드는 3D 집', '이사 전에, 가구를 사기 전에 먼저 걸어 보세요',
         [(im('s-top.png'), 520, '위에서 보기 — 집 전체를 모형처럼')])
    page(o('03_상세_걸어보기.jpg'), '눈높이로 걸어 보기', '현관에서 거실·주방·방까지 직접 걸어 다닙니다',
         [(im('s-walk.png'), 470, '평면 지도에 지금 위치·방향 표시'), (im('k-kitchen.png'), 470, '주방·식당')])
    grid(src, o('04_상세_스타일5종.jpg'))
    table_img(o('05_상세_가격.jpg'))
    steps_img(o('06_상세_진행순서.jpg'))
    print('\n'.join(sorted(os.listdir(out))))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
