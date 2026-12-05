# -*- coding: utf-8 -*-
"""5차 철도망 쇼츠 3편 (1080×1920, 남자 나레이션 InJoon +39%, 음악·효과음).

  python3 make_shorts.py <편> tts|render|thumb      편 = metro | region | time
  출력: $RAIL_OUT/rail5-<편>.mp4, rail5-<편>-thumbnail.png
"""
import os, sys, json, math, wave, asyncio, ssl, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'shorts'))
from lines import LINES
import maps, audio_orig, sfx

EP = sys.argv[1]; MODE = sys.argv[2]
OUT = os.environ.get('RAIL_OUT', '/tmp/rail5-out/'); TTS = f'/tmp/rail5-tts/{EP}/'
os.makedirs(OUT, exist_ok=True); os.makedirs(TTS, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
BG = (8, 8, 9); INK = (244, 241, 234); SOFT = (185, 181, 172); FAINT = (140, 138, 132); BRASS = (200, 164, 92); GREY = (95, 93, 88)
def F(px, w='B'): return maps.F(px, w)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
BYN = {l[0]: l for l in LINES}

# ---------- 편 설정 ----------
METRO = [  # (사업 이름, 화면 큰 글씨, 작은 글씨, 나레이션)
    ('GTX-D·E·F', 'GTX-D·E·F', 'D는 인천공항·김포 → 부천 → 강남 → 팔당 방면(개략)', 'GTX는 D, E, F 세 개가 새로 들어갔습니다. D는 김포와 부천을 지나 강남으로 가는 동서축입니다.'),
    ('서울 6호선 남양주 연장', '6호선 → 남양주', '신규 주택공급 대응', '6호선은 남양주까지.'),
    ('서울 2호선 신정지선 김포 연장', '2호선 신정지선 → 김포', '신규 주택공급 대응', '2호선 신정지선은 김포까지.'),
    ('위례신사선 하남 연장', '위례신사선 → 하남', '신규 주택공급 대응', '위례신사선은 하남까지 늘어납니다.'),
    ('서울 8호선 의정부 연장', '8호선 → 의정부', 'GTX 확대 분류', '8호선은 의정부로,'),
    ('고양은평선 일산 연장', '고양은평선 → 일산', 'GTX 확대 분류', '고양은평선은 일산으로.'),
    ('위례과천선 의왕 연장', '위례과천선 → 의왕', '광명시흥선도 신규', '위례과천선 의왕 연장과 광명시흥선도 들어갔습니다.'),
    ('수서고속선 수서~평택 2복선화', '수서~평택 2복선', '의왕~천안 3복선도 신규', '수서에서 평택, 의왕에서 천안은 선로를 늘려 병목을 풉니다.'),
]
METRO_EXTRA = {'위례과천선 의왕 연장': ['광명시흥선'], '수서고속선 수서~평택 2복선화': ['경부일반선 의왕~천안 3복선화']}
REGIONS = [  # (권역, 큰 글씨, 목록, 나레이션)
    ('충청', '충청 9개', ['중부권 동서횡단철도', 'CTX 서대전 연장', '고속철도 세종 연결선', '대전~전주'], '충청은 아홉 개. 서산에서 울진까지 잇는 중부권 동서횡단철도가 들어갔습니다.'),
    ('호남', '호남 8개', ['전주~김천', '광주~화순 광역철도', '논산~익산 고속화', '고흥 우주선'], '호남은 여덟 개. 전주가 김천, 대전과 이어집니다.'),
    ('영남', '영남 11개', ['가덕도신공항~울산 광역철도', '동대구~창원~가덕도 고속화', '김천구미~신공항~의성', '대구 1호선 영천 연장'], '영남은 열한 개. 가덕도신공항과 대구경북신공항을 잇는 철도가 핵심입니다.'),
    ('강원', '강원 3개', ['원주~춘천', '평창정선선', '태백영동선'], '강원은 원주와 춘천을 잇는 철도가 들어갔습니다.'),
    ('수도권', '수도권 16개', ['GTX-D·E·F', '6호선 남양주 · 2호선 김포', '위례신사선 하남 · 8호선 의정부', '수서~평택 2복선'], '수도권은 열여섯 개. GTX D, E, F가 새로 들어갔습니다.'),
]
TIMES = [  # (제목, 지금, 개통 후, 단위, 나레이션)
    ('부천 → 강남', 55, 18, '분', '부천에서 강남까지 지금 55분. 개통하면 18분입니다.'),
    ('인천 → 남양주', 106, 49, '분', '인천에서 남양주는 106분에서 49분으로.'),
    ('의왕~수원 혼잡도', 120, 60, '%', '출근길 의왕 수원 구간 혼잡도는 120%에서 60%로 낮아진다는 분석입니다.'),
]

def scenes():
    if EP == 'metro':
        S = [dict(id='s1', kind='hook', narr='수도권에 새로 들어갈 철도, 어디일까요? 5차 국가철도망 공청회 안을 지도로 봅니다.')]
        for i, (nm, big, small, nar) in enumerate(METRO):
            S.append(dict(id=f'l{i}', kind='line', name=nm, big=big, small=small, narr=nar))
        S.append(dict(id='end', kind='end', narr='아직 확정 전입니다. 연내 고시 때 우리 동네 노선이 남는지 꼭 확인하세요.'))
    elif EP == 'region':
        S = [dict(id='s1', kind='hook', narr='5차 국가철도망 신규 75개 사업. 우리 동네도 들어갔을까요? 권역별로 봅니다.')]
        for i, (reg, big, lst, nar) in enumerate(REGIONS):
            S.append(dict(id=f'r{i}', kind='region', reg=reg, big=big, lst=lst, narr=nar))
        S.append(dict(id='end', kind='end', narr='우리 동네 노선은 있었나요? 아직 공청회 안이라 연내 확정 고시를 꼭 확인하세요.'))
    else:
        S = [dict(id='s1', kind='hook', narr='부천에서 강남까지 18분? 5차 국가철도망이 계획대로 놓이면 출퇴근이 얼마나 줄어들까요?')]
        for i, (t, a, b, u, nar) in enumerate(TIMES):
            S.append(dict(id=f't{i}', kind='bar', title=t, a=a, b=b, u=u, narr=nar))
        S.append(dict(id='end', kind='end', narr='공청회 발표 수치이고, 계획 반영 뒤에도 개통까지는 시간이 걸립니다. 우리 동네 노선은 확정 고시에서 확인하세요.'))
    return S
SC = scenes()

if MODE == 'tts':
    import edge_tts, edge_tts.communicate as EC
    ca = '/root/.ccr/ca-bundle.crt'
    if os.path.exists(ca): EC._SSL_CTX = EC.SSL_CTX = ssl.create_default_context(cafile=ca)
    for S in SC:
        asyncio.run(edge_tts.Communicate(S['narr'], 'ko-KR-InJoonNeural', rate='+39%', pitch='-3Hz').save(TTS + S['id'] + '.mp3'))
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', TTS + S['id'] + '.mp3', '-af',
                        'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse',
                        '-ar', str(SR), '-ac', '1', TTS + S['id'] + '.wav'], check=True)
    print('tts ok'); sys.exit(0)

def wav_len(p):
    with wave.open(p) as w: return w.getnframes() / w.getframerate()
t = 0.0
for S in SC:
    S['_nar'] = wav_len(TTS + S['id'] + '.wav'); S['_lead'] = 0.25
    S['_dur'] = S['_lead'] + S['_nar'] + (0.35 if S['kind'] not in ('hook', 'end') else 0.6)
    if S['kind'] == 'end': S['_dur'] += 1.0
    S['_t0'] = t; t += S['_dur']
DUR = t

# ---------- 지도 바탕(한 번만) ----------
MAP_Y = 430; MAP_W, MAP_H = 1080, 1080
if EP == 'metro':
    MB, MP = maps.base('metro', MAP_W, MAP_H, crop=(126.42, 36.98, 127.45, 37.86))
elif EP == 'region':
    MB, MP = maps.base('korea', MAP_W, MAP_H, crop=(125.9, 34.2, 129.7, 38.4))
else:
    MB, MP = maps.base('metro', MAP_W, MAP_H, crop=(126.38, 36.88, 127.62, 38.3))
MB = MB.convert('RGBA')
LAB = None
dark = Image.new('RGBA', MB.size, (0, 0, 0, 70)); MB = Image.alpha_composite(MB, dark)

def _labels():
    if EP != 'metro': return {}
    nms = [x[0] for x in METRO] + [e for v in METRO_EXTRA.values() for e in v]
    pts = [maps.poly_mid([MP.xy(*p) for p in BYN[n][4]]) for n in nms]
    ws = [F(30).getlength(maps.SHORT[n]) + 24 for n in nms]
    pos = maps.place_rects([(x, y - 34) for x, y in pts], ws, 52, MAP_W, MAP_H)
    return dict(zip(nms, pos))

def line_xy(nm): return [MP.xy(*p) for p in BYN[nm][4]] if BYN[nm][4] else None

def draw_lines(img, items):
    """items: [(이름, 진행 0~1, 밝기 0~1, 굵기)]"""
    d = ImageDraw.Draw(img, 'RGBA')
    for nm, pr, al, lw in items:
        xy = line_xy(nm)
        if not xy or pr <= 0: continue
        xy = maps.cut(xy, min(1, pr)); col = BRASS + (int(255 * al),)
        d.line(xy, fill=col, width=lw, joint='curve')
        for p in ([xy[0]] + ([xy[-1]] if pr >= 1 else [])):
            r = lw * 0.9; d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=(10, 10, 11, 255), outline=col, width=max(2, lw // 3))
        if pr < 1:
            p = xy[-1]; r = lw * 1.6; d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=BRASS + (255,))

def txt(d, xy, s, px, col=INK, w='B', anchor='mm', maxw=980):
    f = F(px, w)
    while f.getlength(s) > maxw and px > 20: px -= 2; f = F(px, w)
    d.text(xy, s, font=f, fill=col, anchor=anchor)

def chrome(img, head1, head2):
    d = ImageDraw.Draw(img, 'RGBA')
    d.text((W // 2, 178), '5차 국가철도망 · 12월 4일 공청회 안', font=F(34), fill=BRASS, anchor='mm')
    txt(d, (W // 2, 262), head1, 66, INK, 'X'); txt(d, (W // 2, 350), head2, 66, INK, 'X')
    d.text((W // 2, 1838), '확정 전 계획 · 선은 개략(실제 노선 아님) · © Mapbox © OpenStreetMap', font=F(24, 'R'), fill=FAINT, anchor='mm')
    d.text((W // 2, 1876), '브동산', font=F(30, 'X'), fill=SOFT, anchor='mm')

HEAD = {'metro': ('수도권에 새로 들어갈', '철도는 어디?'), 'region': ('우리 동네에도', '철도가 들어갈까?'), 'time': ('개통하면 출퇴근', '얼마나 줄어들까?')}

def frame(T):
    global LAB
    if LAB is None: LAB = _labels()
    S = next((s for s in SC if s['_t0'] <= T < s['_t0'] + s['_dur']), SC[-1]); lt = T - S['_t0']; k = S['kind']
    img = Image.new('RGBA', (W, H), BG + (255,))
    if EP in ('metro', 'region') or k in ('hook', 'end'):
        img.paste(MB, (0, MAP_Y))
    m = Image.new('RGBA', (MAP_W, MAP_H), (0, 0, 0, 0)); items = []
    d = ImageDraw.Draw(img, 'RGBA')
    if EP == 'metro':
        idx = [i for i, s in enumerate(SC) if s['kind'] == 'line']
        cur = SC.index(S)
        for i, (nm, *_r) in enumerate(METRO):
            si = idx[i]; s = SC[si]
            if si < cur or k == 'end': pr, al = 1, 0.55
            elif si == cur: pr, al = ease((lt - 0.15) / 1.3), 1
            else: continue
            items.append((nm, pr, al if k != 'end' else 1, 9 if si == cur else 7))
            for ex in METRO_EXTRA.get(nm, []): items.append((ex, pr, al if k != 'end' else 1, 9 if si == cur else 7))
        draw_lines(m, items); img.alpha_composite(m, (0, MAP_Y))
        for nm, pr, al, lw in items:
            if pr >= 1 and nm in LAB:
                x, y = LAB[nm]; tw = F(30).getlength(maps.SHORT[nm])
                d.rounded_rectangle([x - tw / 2 - 10, MAP_Y + y - 24, x + tw / 2 + 10, MAP_Y + y + 24], radius=8, fill=(8, 8, 9, 220))
                d.text((x, MAP_Y + y), maps.SHORT[nm], font=F(30), fill=INK, anchor='mm')
        if k == 'line':
            a = ease(lt / 0.3)
            d.rectangle([0, 1520, W, 1790], fill=(8, 8, 9, int(235 * a)))
            txt(d, (W // 2, 1600), S['big'], 74, BRASS, 'X'); txt(d, (W // 2, 1705), S['small'], 36, SOFT, 'B')
    elif EP == 'region':
        regs = [s for s in SC if s['kind'] == 'region']
        cur = S['reg'] if k == 'region' else None
        for l in LINES:
            if l[3] != 'new' or not l[4]: continue
            if k == 'end' or k == 'hook': items.append((l[0], 1 if k == 'end' else 0, 0.9, 6))
            else:
                done = [s['reg'] for s in regs if s['_t0'] < S['_t0']]
                if l[2] == cur: items.append((l[0], ease((lt - 0.1) / 1.2), 1, 8))
                elif l[2] in done: items.append((l[0], 1, 0.35, 5))
        draw_lines(m, items); img.alpha_composite(m, (0, MAP_Y))
        if k == 'region':
            a = ease(lt / 0.3)
            d.rectangle([0, 1515, W, 1800], fill=(8, 8, 9, int(240 * a)))
            txt(d, (W // 2, 1580), S['big'], 84, BRASS, 'X')
            half = (len(S['lst']) + 1) // 2
            for j, row in enumerate([S['lst'][:half], S['lst'][half:]]):
                aj = ease((lt - 0.4 - j * 0.5) / 0.3)
                if aj > 0 and row: txt(d, (W // 2, 1672 + j * 58), ' · '.join(row), 36, INK if j == 0 else SOFT)
    else:
        if k == 'bar':
            mx = max(S['a'], S['b']) * 1.15
            d.text((80, 600), S['title'], font=F(78, 'X'), fill=INK)
            for j, (lab, v, col) in enumerate([('지금', S['a'], GREY), ('개통 후', S['b'], BRASS)]):
                aj = ease((lt - j * 0.9) / 0.8)
                if aj <= 0: continue
                y = 800 + j * 300; L = (900) * v / mx * aj
                d.text((80, y), lab, font=F(44), fill=SOFT)
                d.rounded_rectangle([80, y + 70, 80 + max(10, L), y + 200], radius=12, fill=col)
                val = int(round(v * aj)) if j == 1 else v
                d.text((100 + L, y + 135) if L < 700 else (60 + L, y + 135), f'{val}{S["u"]}', font=F(80, 'X'),
                       fill=(BRASS if j == 1 else INK) if L < 700 else BG, anchor='lm' if L < 700 else 'rm')
            if lt > 1.9:
                cut = round((1 - S['b'] / S['a']) * 100)
                d.text((W // 2, 1560), f'{cut}% 줄어든다', font=F(84, 'X'), fill=BRASS + (int(255 * ease((lt - 1.9) / 0.4)),), anchor='mm')
            d.text((W // 2, 1700), '공청회 발표 수치(보도 기준)', font=F(32, 'R'), fill=FAINT, anchor='mm')
        elif k in ('hook', 'end'):
            items = [(l[0], 1, 0.9, 7) for l in LINES if l[3] == 'new' and l[2] == '수도권' and l[4]]
            draw_lines(m, items); img.alpha_composite(m, (0, MAP_Y))
    if k == 'hook':
        a = ease(lt / 0.4)
        d.rectangle([0, 1520, W, 1790], fill=(8, 8, 9, int(235 * a)))
        txt(d, (W // 2, 1610), '신규 사업 75개 · 103.6조 원', 62, BRASS, 'X'); txt(d, (W // 2, 1710), '국토교통부·한국교통연구원 발표', 34, SOFT)
    if k == 'end':
        d.rectangle([0, 1500, W, 1800], fill=(8, 8, 9, 235))
        txt(d, (W // 2, 1580), '아직 공청회 안 · 확정 전', 62, INK, 'X')
        txt(d, (W // 2, 1670), '철도산업위원회 심의 → 연내 확정·고시', 40, BRASS)
        txt(d, (W // 2, 1745), '전체 목록은 브동산 홈페이지 글에', 34, SOFT)
    chrome(img, *HEAD[EP])
    return img.convert('RGB')

def build_audio(path):
    n = int(DUR * SR) + SR; starts = [S['_t0'] for S in SC]
    tmp = OUT + f'_rail_{EP}_music.wav'
    audio_orig.make_audio(tmp, DUR + 1, RISE=tuple(starts[1:]), BOOM=((SC[-1]['_t0'] + 0.2, 0.6),))
    with wave.open(tmp) as w: mm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768
    mus = np.zeros((n, 2)); L = min(n, len(mm)); mus[:L] = mm[:L]
    nar = np.zeros(n)
    for S in SC:
        with wave.open(TTS + S['id'] + '.wav') as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        i = int((S['_t0'] + S['_lead']) * SR); nar[i:i + len(x)] += x[:max(0, n - i)]
    nar /= max(1e-6, np.abs(nar).max()); nar *= 0.85
    env = np.convolve(np.abs(nar), np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
    out = mus * 0.16 * (1 - 0.55 * np.clip(env / 0.08, 0, 1))[:, None] + nar[:, None]
    wh = sfx.whoosh()
    for s in starts[1:]:
        i = int(max(0, s - 0.25) * SR); x = wh * 0.13; Lx = min(len(x), n - i); out[i:i + Lx] += x[:Lx, None]
    out = out[:int(DUR * SR)]; fd = int(0.4 * SR); out[-fd:] *= np.linspace(1, 0, fd)[:, None]
    out = np.tanh(out * 1.05); out /= max(1e-6, np.abs(out).max()) / 0.89
    with wave.open(path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

def thumb():
    T = {'metro': 2.0, 'region': 1.0, 'time': 1.0}[EP]
    if EP == 'metro': T = SC[-1]['_t0'] + 0.1
    if EP == 'region': T = SC[-1]['_t0'] + 0.1
    if EP == 'time': T = SC[1]['_t0'] + SC[1]['_dur'] - 0.1
    img = frame(T).convert('RGBA'); d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([0, 1480, W, 1810], fill=(8, 8, 9, 245))
    big = {'metro': '수도권 신규 노선 16개', 'region': '우리 동네도 있을까?', 'time': '부천→강남 18분?'}[EP]
    txt(d, (W // 2, 1590), big, 92, BRASS, 'X'); txt(d, (W // 2, 1710), '5차 국가철도망 공청회 안 · 확정 전', 40, INK)
    img.convert('RGB').save(OUT + f'rail5-{EP}-thumbnail.png'); print('thumb')

if MODE == 'still':
    for x in sys.argv[3:]: frame(float(x)).save(f'/tmp/rail5-{EP}-{x}.png')
    sys.exit(0)
if MODE == 'thumb': thumb(); sys.exit(0)
if MODE == 'render':
    v = OUT + f'_rail_{EP}_v.mp4'; a = OUT + f'_rail_{EP}_a.wav'; o = OUT + f'rail5-{EP}.mp4'
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', v], stdin=subprocess.PIPE)
    N = int(DUR * FPS)
    for i in range(N): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    build_audio(a)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', v, '-i', a, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', o], check=True)
    os.remove(v); os.remove(a); thumb(); print(o, round(DUR, 1))
