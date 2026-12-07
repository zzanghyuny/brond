# -*- coding: utf-8 -*-
"""김포 2호선(신정지선) 연장 쇼츠 1편 (1080×1920, 남자 나레이션 InJoon +39%, 음악·효과음).

  python3 make_shorts.py tts|render|thumb|still <초...>
  재료: posts/images/kimpo-2-line-extension/*, 위성 비행 프레임 /tmp/kimpo-fly/%04d.jpg (flyover.mp4에서 1080×1080 추출)
  출력: $KIMPO_OUT/kimpo-2line.mp4, kimpo-2line-thumbnail.png
"""
import os, sys, wave, asyncio, ssl, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'shorts'))
import audio_orig, sfx

MODE = sys.argv[1]
OUT = os.environ.get('KIMPO_OUT', '/tmp/kimpo-out/'); TTS = '/tmp/kimpo-tts/'
FLY = '/tmp/kimpo-fly/'; IMG = os.path.join(ROOT, 'posts/images/kimpo-2-line-extension/')
os.makedirs(OUT, exist_ok=True); os.makedirs(TTS, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
BG = (8, 8, 9); INK = (244, 241, 234); SOFT = (185, 181, 172); FAINT = (140, 138, 132); BRASS = (200, 164, 92)
FONTS = os.environ.get('QUIZ_FONTS', '/tmp/nanum/')
def F(px, w='B'): return ImageFont.truetype(FONTS + 'NanumGothic-%s.ttf' % {'R': 'Regular', 'B': 'Bold', 'X': 'ExtraBold'}[w], px)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

# (id, 화면 재료, 큰 글씨, 작은 글씨, 출처 표기, 나레이션)
#  재료: ('fly', 시작프레임, 끝프레임) | ('img', 파일, 줌 시작, 줌 끝)
SC = [
    dict(id='s1', src=('fly', 20, 150), big='2호선이 김포까지?', small='서울 2호선 신정지선 김포 연장',
         cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar',
         narr='서울 지하철 2호선이 김포까지 간다고요? 정확히는 아직 계획안입니다.'),
    dict(id='s2', src=('img', 'molit-p42-gimpo-crop.jpg', 1.0, 1.12), big='5차 국가철도망 공청회안', small='12월 4일 · 신규 사업으로 반영',
         cred='자료: 국토교통부·한국교통연구원 공청회 발표자료 42쪽',
         narr='12월 4일 공개된 5차 국가철도망 공청회안에 신규 사업으로 들어갔습니다.'),
    dict(id='s3', src=('img', 'map-labeled.jpg', 1.5, 1.7, 0.63, 0.66), big='까치산 → 신월 → 김포', small='총사업비 약 2조 6천억 원(보도 기준)',
         cred='지도: 브동산 · © Mapbox © OpenStreetMap © Maxar · 선은 개략',
         narr='까치산역에서 신월사거리를 거쳐 김포까지. 총사업비는 약 2조 6천억 원입니다.'),
    dict(id='s4', src=('fly', 300, 440), big='김포 역 위치는 미정', small='보름초 사거리역은 주민 요구안',
         cred='위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar',
         narr='다만 김포 안 노선과 역은 아직 정해지지 않았습니다. 보름초 사거리역은 주민 요구안이에요.'),
    dict(id='s5', src=('fly', 0, 70), big='남은 절차 세 가지', small='확정 고시 · 예비타당성조사 · 차량기지 이전',
         cred='신정차량기지 일대 · © Mapbox © Maxar',
         narr='확정 고시, 예비타당성조사, 신정차량기지 이전 협의까지 넘어야 합니다.'),
    dict(id='s6', src=('img', 'photo-goldline-train.jpg', 1.0, 1.1), big='골드라인 혼잡 나눌 노선', small='김포의 두 번째 서울 직결 중전철',
         cred='사진: Wikiwater2020 · Wikimedia Commons · CC BY-SA 3.0',
         narr='성사되면 혼잡한 김포골드라인 수요를 나눌 두 번째 서울 직결 노선이 됩니다.'),
    dict(id='end', src=('img', 'map-labeled.jpg', 1.35, 1.25, 0.5, 0.42), big='아직 확정 전 계획안', small='지도와 경과는 브동산 홈페이지 글에',
         cred='지도: 브동산 · © Mapbox © OpenStreetMap © Maxar',
         narr='노선도와 경과는 브동산 홈페이지에 정리해 뒀습니다.', end=True),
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
    d.text((W // 2, 160), '철도 리포트 · 5차 국가철도망 공청회안', font=F(34), fill=BRASS, anchor='mm')
    txt(d, (W // 2, 245), '서울 2호선 신정지선', 66, INK, 'X'); txt(d, (W // 2, 330), '김포 연장 총정리', 66, INK, 'X')
    d.rectangle([0, VY + 1080 - 46, W, VY + 1080], fill=(8, 8, 9, 170))
    d.text((W // 2, VY + 1080 - 23), S['cred'], font=F(24, 'R'), fill=SOFT, anchor='mm')
    a = ease(lt / 0.3)
    txt(d, (W // 2, 1600), S['big'], 80, BRASS + (int(255 * a),), 'X'); txt(d, (W // 2, 1710), S['small'], 40, INK + (int(255 * a),), 'B')
    d.text((W // 2, 1838), '확정 전 계획 · 노선·역 위치 미정 · 보도·공청회 자료 기준', font=F(24, 'R'), fill=FAINT, anchor='mm')
    d.text((W // 2, 1876), '브동산', font=F(30, 'X'), fill=SOFT, anchor='mm')
    return img

def build_audio(path):
    n = int(DUR * SR) + SR; starts = [S['_t0'] for S in SC]
    tmp = OUT + '_kimpo_music.wav'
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
    img = frame(SC[2]['_t0'] + 1.5); d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([0, 1480, W, 1810], fill=(8, 8, 9, 250))
    txt(d, (W // 2, 1590), '2호선이 김포까지?', 96, BRASS, 'X'); txt(d, (W // 2, 1710), '5차 국가철도망 공청회안 · 확정 전', 40, INK)
    img.save(OUT + 'kimpo-2line-thumbnail.png'); print('thumb')

if MODE == 'still':
    for x in sys.argv[2:]: frame(float(x)).save(f'/tmp/kimpo-still-{x}.png')
    print(round(DUR, 1)); sys.exit(0)
if MODE == 'thumb': thumb(); sys.exit(0)
if MODE == 'render':
    v = OUT + '_kimpo_v.mp4'; a = OUT + '_kimpo_a.wav'; o = OUT + 'kimpo-2line.mp4'
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', v], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    build_audio(a)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', v, '-i', a, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', o], check=True)
    os.remove(v); os.remove(a); thumb(); print(o, round(DUR, 1))
