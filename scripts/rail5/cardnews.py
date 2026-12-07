# -*- coding: utf-8 -*-
"""5차 철도망 카드뉴스 8장(1080×1350). python3 cardnews.py <출력폴더>"""
import os, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import maps
from lines import LINES
F = maps.F
W, H = 1080, 1350
BG = (10, 10, 11); INK = (244, 241, 234); SOFT = (175, 171, 163); FAINT = (130, 128, 122); BRASS = (200, 164, 92)
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
N = 8

def card(i, title=None, kicker='5차 국가철도망 · 공청회 안'):
    c = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(c, 'RGBA')
    return c, d

def foot(c, d, i, credit='© Mapbox © OpenStreetMap · 경계 통계청 · 선은 개략(실제 노선 아님)'):
    d.text((60, H - 56), f'{i}/{N}', font=F(26), fill=FAINT, anchor='lm')
    d.text((W // 2, H - 56), credit, font=F(19, 'R'), fill=FAINT, anchor='mm')
    d.text((W - 60, H - 56), '브동산', font=F(30, 'X'), fill=SOFT, anchor='rm')

def head(d, kick, t1, t2=None, y=70):
    d.text((60, y), kick, font=F(30), fill=BRASS)
    d.text((60, y + 50), t1, font=F(62, 'X'), fill=INK)
    if t2: d.text((60, y + 130), t2, font=F(62, 'X'), fill=INK)

def names(reg): return [l[0] for l in LINES if l[2] == reg and l[3] == 'new']

def bullets(d, items, x, y, px=34, gap=60, col=INK, maxw=960):
    for t in items:
        f = F(px)
        while f.getlength('· ' + t) > maxw and px > 22: px -= 2; f = F(px)
        d.text((x, y), '· ' + t, font=f, fill=col); y += gap
    return y

# 1 표지
img, _ = maps.draw('korea', 1080, 1350, labels=False, lw=6, crop=(125.6, 34.0, 130.0, 38.6))
c = img.convert('RGB'); d = ImageDraw.Draw(c, 'RGBA')
d.rectangle([0, 0, W, 470], fill=(10, 10, 11, 225))
d.text((60, 70), '제5차 국가철도망 구축계획(2026~2035)', font=F(32), fill=BRASS)
d.text((60, 130), '5차 철도망,', font=F(88, 'X'), fill=INK)
d.text((60, 240), '우리 동네도', font=F(88, 'X'), fill=INK)
d.text((60, 350), '들어갔을까?', font=F(88, 'X'), fill=BRASS)
d.rectangle([0, 1180, W, 1350], fill=(10, 10, 11, 230))
d.text((60, 1215), '12월 4일 공청회 안 · 신규 75개 · 확정 전', font=F(36), fill=INK)
foot(c, d, 1); c.save(f'{OUT}/01.png')

# 2 한 줄 요약
c, d = card(2); head(d, '한 줄 요약', '10년 철도 지도,', '새로 75개를 그렸다')
y = 330
for big, small in [('75개', '신규 철도사업(공청회 안)'), ('103.6조 원', '신규 사업비 · 4차 계획의 약 2.4배'),
                   ('약 60%', '신규 사업비 중 비수도권 몫(발표)'), ('연내', '철도산업위원회 심의 → 확정·고시')]:
    d.text((60, y), big, font=F(80, 'X'), fill=BRASS); d.text((60, y + 100), small, font=F(34), fill=SOFT); y += 205
foot(c, d, 2, '자료 국토교통부·한국교통연구원 공청회(2026.12.4, 보도 기준)'); c.save(f'{OUT}/02.png')

# 3 수도권
img, _ = maps.draw('metro', 1080, 820, lab_px=26, lw=7, crop=(126.42, 36.98, 127.45, 37.86), only=[l[0] for l in LINES if l[2] == '수도권'])
c, d = card(3); c.paste(img.convert('RGB'), (0, 300)); d = ImageDraw.Draw(c, 'RGBA')
head(d, '수도권 · 신규 16개', 'GTX-D·E·F에', '지하철 연장까지', y=40)
d.rectangle([0, 1120, W, 1290], fill=BG)
bullets(d, ['GTX-D·E·F · 경기남부광역철도', '6호선 남양주 · 2호선 신정지선 김포 · 위례신사선 하남'], 60, 1130, 34, 58)
foot(c, d, 3); c.save(f'{OUT}/03.png')

def region_card(i, regs, kick, t1, t2, lists, crop):
    img, _ = maps.draw('korea', 1080, 700, labels=False, lw=7, crop=crop, focus=None, only=[l[0] for l in LINES if l[2] in regs])
    c, d = card(i); c.paste(img.convert('RGB'), (0, 300)); d = ImageDraw.Draw(c, 'RGBA')
    head(d, kick, t1, t2, y=40)
    y = 1030
    for t in lists:
        f = F(32)
        while f.getlength('· ' + t) > 960: f = F(f.size - 2)
        d.text((60, y), '· ' + t, font=f, fill=INK); y += 54
    foot(c, d, i); c.save(f'{OUT}/{i:02d}.png')

region_card(4, ('충청', '호남'), f'충청 {len(names("충청"))}개 · 호남 {len(names("호남"))}개', '동서로 잇고', '전주를 사방으로',
            ['중부권 동서횡단철도(서산~울진 방면)', 'CTX 서대전 연장 · 고속철도 세종 연결선', '대전~전주 · 전주~김천 · 광주~화순 광역철도', '논산~익산 고속화 · 고흥 우주선'],
            (125.9, 34.3, 129.6, 37.2))
region_card(5, ('영남',), f'영남 {len(names("영남"))}개', '두 신공항을', '철도로 잇는다',
            ['가덕도신공항~울산(태화강) 광역철도', '동대구~창원~가덕도신공항 고속화', '김천구미~신공항~의성 · 신공항~안동 연장', '대구 1호선 영천 연장 · 녹산~진해 광역철도'],
            (127.4, 34.6, 129.7, 36.9))
region_card(6, ('강원',), f'강원 {len(names("강원"))}개 · 제주 0개', '원주~춘천이', '들어갔다',
            ['원주~춘천 — 강원 남북 연결', '평창정선선 · 태백영동선', '공청회 신규 목록에 제주 노선은 없었다'],
            (127.0, 36.7, 129.6, 38.5))

# 7 빠진 노선
c, d = card(7); head(d, '이번에 빠진 노선은?', '추가검토 35개,', '이월 25개')
y = 360
d.text((60, y), '추가검토사업 35개', font=F(44, 'X'), fill=BRASS); y += 70
y = bullets(d, ['장래 추진 대상 — 이번 10년 신규 사업은 아님', '보도된 예: 신천신림선, 대장홍대선 청라 연장,', '  의성~영덕선, KTX 파주 연장, 3호선 양주 연장'], 60, y, 34, 58)
y += 40; d.text((60, y), '이월 사업 25개', font=F(44, 'X'), fill=BRASS); y += 70
bullets(d, ['4차 계획에서 넘어와 다시 실린 사업', '예: 고양신사선, 제2경인선, 신구로선, 광주~대구 철도', '계획에 들어가도 착공까지는 오래 걸린다'], 60, y, 34, 58)
foot(c, d, 7, '자료 공청회 발표(보도 기준)'); c.save(f'{OUT}/07.png')

# 8 남은 절차
c, d = card(8); head(d, '확정까지 남은 절차', '아직은 공청회 안,', '연내 확정·고시')
steps = [('12.4', '공청회(지금)'), ('심의', '철도산업위원회'), ('연내', '확정·고시'), ('그 뒤', '예타 → 기본계획 → 설계 → 착공')]
y = 380
for j, (a, b) in enumerate(steps):
    col = BRASS if j == 0 else INK
    d.ellipse([60, y + 8, 100, y + 48], outline=col, width=4, fill=BRASS if j == 0 else None)
    if j < len(steps) - 1: d.line([(80, y + 52), (80, y + 132)], fill=FAINT, width=3)
    d.text((130, y + 28), a, font=F(44, 'X'), fill=col, anchor='lm'); d.text((330, y + 28), b, font=F(36), fill=INK, anchor='lm'); y += 140
d.text((60, 990), '역 위치는 아직 없다 — 분양 광고의', font=F(34), fill=SOFT)
d.text((60, 1040), "'역 예정지'는 고시와 꼭 대조하자", font=F(34), fill=SOFT)
d.rounded_rectangle([60, 1110, 1020, 1210], radius=14, outline=BRASS, width=3)
d.text((W // 2, 1160), '권역별 전체 표 → 브동산 홈페이지 글', font=F(38, 'X'), fill=BRASS, anchor='mm')
d.text((W // 2, 1245), '정보 정리이며 투자 권유가 아닙니다', font=F(24, 'R'), fill=FAINT, anchor='mm')
foot(c, d, 8, ''); c.save(f'{OUT}/08.png')
print('ok')
