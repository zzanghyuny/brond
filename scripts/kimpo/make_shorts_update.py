# -*- coding: utf-8 -*-
"""2호선 신정지선 김포 연장 — 대광위 지도로 본 예상 노선(업데이트) 쇼츠 1편 (1080×1920, 남자 나레이션 InJoon +39%, 음악·효과음).

  python3 make_shorts.py tts|render|thumb|still <초...>
  재료: posts/images/kimpo-2-line-extension/*, 위성 비행 프레임 /tmp/kimpo-fly/%04d.jpg (flyover.mp4에서 1080×1080 추출)
  출력: $HUB_OUT/kimpo-route-update.mp4, -thumbnail.png
"""
import os, sys, wave, asyncio, ssl, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'shorts'))
import audio_orig, sfx

MODE = sys.argv[1]
OUT = os.environ.get('HUB_OUT', '/tmp/kup-out/'); TTS = '/tmp/kup-tts/'
FLY = '/tmp/kimpo-fly/'; IMG = os.path.join(ROOT, 'posts/images/kimpo-2-line-extension/')
os.makedirs(OUT, exist_ok=True); os.makedirs(TTS, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
BG = (8, 8, 9); INK = (244, 241, 234); SOFT = (185, 181, 172); FAINT = (140, 138, 132); BRASS = (200, 164, 92)
FONTS = os.environ.get('QUIZ_FONTS', '/tmp/nanum/')
def F(px, w='B'): return ImageFont.truetype(FONTS + 'NanumGothic-%s.ttf' % {'R': 'Regular', 'B': 'Bold', 'X': 'ExtraBold'}[w], px)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

# (id, 화면 재료, 큰 글씨, 작은 글씨, 출처 표기, 나레이션)
#  재료: ('fly', 시작프레임, 끝프레임) | ('img', 파일, 줌 시작, 줌 끝)
HEAD = '교통 리포트 · 2호선 신정지선 김포 연장'; T1 = '2호선 김포 노선'; T2 = '정부 지도로 본 예상 위치'
FOOT = '브동산 추정 · 실제 노선·역 위치와 다를 수 있음 · 확정 전'; OUTNAME = 'kimpo-route-update'
THUMB = ('2호선, 김포 어디로?', '대광위 지도로 본 예상 노선 · 추정', 2)
SC = [
    dict(id='s1', src=('fly', 20, 150), big='2호선, 김포 어디로?', small='신정지선 김포 연장 예상 노선',
         cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar',
         narr='서울 2호선 신정지선, 김포 어디로 갈까요? 정부 지도에 힌트가 있습니다.'),
    dict(id='s2', src=('img', 'mtc-plan-map-annotated.jpg', 1.0, 1.15, 0.56, 0.48), big='대광위 지도의 6번 선', small='제5차 광역교통시행계획안 · 브동산 판독',
         cred='자료: 대광위 제5차 광역교통시행계획안 지도 · 주석: 브동산(추정)',
         narr='대광위 광역교통시행계획안 지도에 그려진 여섯 번 선, 신정지선으로 보입니다.'),
    dict(id='s3', src=('img', 'route-estimate.jpg', 1.0, 1.08, 0.5, 0.45), big='까치산 → 신월 → 고촌 → 풍무', small='브동산 추정 선형 · 오차 약 ±1km',
         cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar',
         narr='이 선을 위성사진에 옮기면 까치산에서 신월, 김포공항 동쪽, 고촌을 지나 풍무 사우 남쪽입니다.'),
    dict(id='s4', src=('img', 'route-estimate.jpg', 1.45, 1.6, 0.66, 0.68), big='신월동 일대', small='정거장 후보 · 양천구 신월사거리역 요구',
         cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar',
         narr='신월동 일대는 양천구가 신월사거리역을 요구하는 곳이에요.'),
    dict(id='s5', src=('img', 'route-estimate.jpg', 1.45, 1.6, 0.48, 0.3), big='고촌역 일대', small='김포골드라인 환승 가능성(추정)',
         cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar',
         narr='고촌역 근처를 지나 김포골드라인과 갈아탈 가능성도 보입니다.'),
    dict(id='s6', src=('fly', 300, 440), big='김포 쪽 끝 = 풍무·사우 남측?', small='보름초 사거리역은 주민 요구안',
         cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar',
         narr='김포 쪽 끝은 풍무 사우 남쪽으로 추정돼요. 보름초 사거리역은 아직 주민 요구안입니다.'),
    dict(id='end', src=('img', 'route-estimate.jpg', 1.15, 1.0, 0.5, 0.42), big='아직 추정 · 확정 전', small='예상 노선 지도는 브동산 홈페이지 글에',
         cred='지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar',
         narr='개략 지도로 한 추정이라 실제 노선과 다를 수 있어요. 지도는 브동산 홈페이지에 정리했습니다.', end=True),
]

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
    S['_lead'] = 0.2; S['_dur'] = S['_lead'] + wav_len(TTS + S['id'] + '.wav') + (1.4 if S.get('end') else 0.35)
    S['_t0'] = t; t += S['_dur']
DUR = t

_cache = {}
N_FLY = len(os.listdir(FLY)) if os.path.isdir(FLY) else 1
def load(name):
    if name not in _cache:
        im = Image.open(IMG + name).convert('RGB'); s = max(1080 / im.width, 1080 / im.height)
        _cache[name] = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    return _cache[name]

def visual(S, lt):
    src = S['src']; p = lt / S['_dur']
    if src[0] == 'fly':
        i = int(src[1] + (src[2] - src[1]) * p); return Image.open(FLY + '%04d.jpg' % max(1, min(N_FLY, i))).convert('RGB')
    if src[0] == 'fit':
        im = Image.open(IMG + src[1]).convert('RGB'); s_ = 1080 / im.width; im = im.resize((1080, int(im.height * s_)), Image.LANCZOS)
        c = Image.new('RGB', (1080, 1080), 'white'); c.paste(im, (0, (1080 - im.height) // 2)); return c
    im = load(src[1]); z = src[2] + (src[3] - src[2]) * ease(p)
    cw, ch = 1080 / z, 1080 / z
    fx, fy = (src[4], src[5]) if len(src) > 4 else (0.5, 0.5)
    cx = min(max(im.width * fx, cw / 2), im.width - cw / 2); cy = min(max(im.height * fy, ch / 2), im.height - ch / 2)
    return im.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((1080, 1080), Image.LANCZOS)

def txt(d, xy, s, px, col=INK, w='B', anchor='mm', maxw=980):
    f = F(px, w)
    while f.getlength(s) > maxw and px > 20: px -= 2; f = F(px, w)
    d.text(xy, s, font=f, fill=col, anchor=anchor)

VY = 400
def frame(T):
    S = next((s for s in SC if s['_t0'] <= T < s['_t0'] + s['_dur']), SC[-1]); lt = T - S['_t0']
    img = Image.new('RGB', (W, H), BG)
    v = visual(S, lt)
    if lt < 0.25 and S is not SC[0]:  # 짧은 디졸브
        P = SC[SC.index(S) - 1]; v = Image.blend(visual(P, P['_dur'] - 0.01), v, ease(lt / 0.25))
    img.paste(v, (0, VY))
    d = ImageDraw.Draw(img, 'RGBA')
    d.text((W // 2, 160), HEAD, font=F(34), fill=BRASS, anchor='mm')
    txt(d, (W // 2, 245), T1, 66, INK, 'X'); txt(d, (W // 2, 330), T2, 66, INK, 'X')
    d.rectangle([0, VY + 1080 - 46, W, VY + 1080], fill=(8, 8, 9, 170))
    d.text((W // 2, VY + 1080 - 23), S['cred'], font=F(24, 'R'), fill=SOFT, anchor='mm')
    a = ease(lt / 0.3)
    txt(d, (W // 2, 1600), S['big'], 80, BRASS + (int(255 * a),), 'X'); txt(d, (W // 2, 1710), S['small'], 40, INK + (int(255 * a),), 'B')
    d.text((W // 2, 1838), FOOT, font=F(24, 'R'), fill=FAINT, anchor='mm')
    d.text((W // 2, 1876), '브동산', font=F(30, 'X'), fill=SOFT, anchor='mm')
    return img

def build_audio(path):
    n = int(DUR * SR) + SR; starts = [S['_t0'] for S in SC]
    tmp = OUT + '_kup_music.wav'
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
    img = frame(SC[THUMB[2]]['_t0'] + 1.5); d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([0, 1480, W, 1810], fill=(8, 8, 9, 250))
    txt(d, (W // 2, 1590), THUMB[0], 96, BRASS, 'X'); txt(d, (W // 2, 1710), THUMB[1], 40, INK)
    img.save(OUT + OUTNAME + '-thumbnail.png'); print('thumb')

if MODE == 'still':
    for x in sys.argv[2:]: frame(float(x)).save(f'/tmp/kup-still-{x}.png')
    print(round(DUR, 1)); sys.exit(0)
if MODE == 'thumb': thumb(); sys.exit(0)
if MODE == 'render':
    v = OUT + '_kup_v.mp4'; a = OUT + '_kup_a.wav'; o = OUT + OUTNAME + '.mp4'
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', v], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    build_audio(a)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', v, '-i', a, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', o], check=True)
    os.remove(v); os.remove(a); thumb(); print(o, round(DUR, 1))
