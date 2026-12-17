# -*- coding: utf-8 -*-
"""수도권 신규 환승센터 9곳(판교 복합환승센터 2곳) 쇼츠 1편 (1080×1920, 남자 나레이션 InJoon +25%, 음악·효과음).

  python3 make_shorts.py tts|render|thumb|still <초...>
  재료: posts/images/transfer-centers-5th-plan/*, 위성 비행 프레임 /tmp/hub-fly/%04d.jpg (flyover.mp4에서 1080×1080 추출)
  출력: $HUB_OUT/hub-pangyo.mp4, hub-pangyo-thumbnail.png
"""
import os, sys, wave, asyncio, ssl, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'shorts'))
import audio_orig, sfx

MODE = sys.argv[1]
OUT = os.environ.get('HUB_OUT', '/home/claude/rail/wirye-gwacheon-uiwang/out/'); TTS = '/tmp/wiryegwach-tts/'
FLY = '/tmp/rail-fly-wirye-gwacheon-uiwang/'; IMG = os.path.join(ROOT, 'posts/images/wirye-gwacheon-uiwang/')
os.makedirs(OUT, exist_ok=True); os.makedirs(TTS, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
BG = (8, 8, 9); INK = (244, 241, 234); SOFT = (185, 181, 172); FAINT = (140, 138, 132); BRASS = (200, 164, 92)
FONTS = os.environ.get('QUIZ_FONTS', '/tmp/nanum/')
def F(px, w='B'): return ImageFont.truetype(FONTS + 'NanumGothic-%s.ttf' % {'R': 'Regular', 'B': 'Bold', 'X': 'ExtraBold'}[w], px)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

# (id, 화면 재료, 큰 글씨, 작은 글씨, 출처 표기, 나레이션)
#  재료: ('fly', 시작프레임, 끝프레임) | ('img', 파일, 줌 시작, 줌 끝)
HEAD = '교통 리포트 · 위례과천선 의왕 연장'; T1 = '위례과천선 의왕 연장'; T2 = '우리 동네 지나가나?'
FOOT = '공청회안 반영 · 예상 경로는 브동산 추정 · 과천시 발표·보도 기준'; OUTNAME = 'wirye-gwacheon-uiwang'
THUMB = ('위례과천선, 의왕까지?', '청사 → 지정타 → 의왕 · 추정', 3)
SKYSPEC = {'keys': [(126.98992, 37.42647, 0.8, '정부과천청사역 · 위례과천선 종점', '청사'), (126.9776, 37.4073, 0.8, '과천지식정보타운 일대 · 과천시', '지정타'), (126.964, 37.364, 0.6, '의왕 북부 일대(경유지 미확인)', '의왕북'), (126.94833, 37.32111, 0.8, '의왕역 일대 · 의왕시', '의왕')], 'route': [(126.9899, 37.4265), (126.9776, 37.4073), (126.964, 37.364), (126.956, 37.343), (126.9483, 37.3211)], 'route_note': '빨간 선 = 브동산 추정 경로 · 실제 노선 아님 · 위치 개략', 'landmarks': [{'name': '정부과천청사역', 'at': (126.98992, 37.42647), 'kind': 'station', 'sub': '4호선'}, {'name': '의왕역', 'at': (126.94833, 37.32111), 'kind': 'station', 'sub': '1호선'}, {'name': '과천지식정보타운', 'at': (126.9776, 37.4073), 'kind': 'town', 'r': 300}, {'name': '의왕역 푸르지오 라포레', 'at': (126.96361, 37.31897), 'kind': 'apt', 'sub': '아파트'}]}
SC = [{'id': 's1', 'src': ('fly', 0, 70), 'big': '위례과천선, 의왕까지?', 'small': '과천에서 의왕 방면으로', 'cred': '위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', 'narr': '위례과천선이 의왕까지 온다고요? 우리 동네 지나가는지 볼게요.'}, {'id': 's2', 'src': ('neon', 'route', 0, 999), 'big': '청사 → 지정타 → 의왕', 'small': '경로는 브동산 추정', 'cred': '지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar · 실제 노선 아님', 'narr': '과천시가 밝힌 반영 구간은 정부과천청사에서 과천지식정보타운을 거쳐 의왕 방면이에요.'}, {'id': 's3', 'src': ('fly', 70, 210), 'big': '연장·정거장·사업비 미공개', 'small': '확인되지 않은 값은 미정', 'cred': '위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', 'narr': '연장 길이와 정거장, 사업비는 확인되지 않았어요. 위성지도의 선은 브동산 추정입니다.'}, {'id': 's4', 'src': ('img', 'map-route.jpg', 1.0, 1.1, 0.5, 0.5), 'big': '의왕시 구상 · 반월역까지 20.79km', 'small': '2024년 경기도 철도기본계획 기준', 'cred': '경기일보 보도 기준 · 이번 계획안과 별개 구상', 'narr': '의왕시는 2024년 경기도 철도기본계획에 오른 반월역까지 약 20.8킬로미터 안을 내세워 왔어요.'}, {'id': 's5', 'src': ('fly', 210, 285), 'big': '의왕 구간 선형은 미확인', 'small': '경유지·정거장 공개 전', 'cred': '위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', 'narr': '이번 계획안에서 의왕 구간의 최종 선형은 확인되지 않았어요.'}, {'id': 's6', 'src': ('img', 'map-route.jpg', 1.3, 1.4, 0.5, 0.5), 'big': '예타 통과가 관건', 'small': '반영 = 확정 아님', 'cred': '보도 기준 · 확정 아님', 'narr': '반영이 곧 확정은 아니에요. 연말 고시 뒤 예비타당성조사를 통과해야 합니다.'}, {'id': 'end', 'src': ('img', 'map-route.jpg', 1.15, 1.0, 0.5, 0.45), 'big': '아직 추정 · 확정 전', 'small': '예상 경로 지도는 브동산 홈페이지 글에', 'cred': '지도: 브동산 추정 · © Mapbox © OpenStreetMap © Maxar', 'narr': '예상 경로 지도와 위성 영상은 브동산 홈페이지에 정리해 뒀습니다.', 'end': True}]

if MODE == 'tts':
    import edge_tts, edge_tts.communicate as EC
    ca = '/root/.ccr/ca-bundle.crt'
    if os.path.exists(ca): EC._SSL_CTX = EC.SSL_CTX = ssl.create_default_context(cafile=ca)
    for S in SC:
        asyncio.run(edge_tts.Communicate(S['narr'], 'ko-KR-InJoonNeural', rate='+25%', pitch='-3Hz').save(TTS + S['id'] + '.mp3'))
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

_sky = {}
def sky_frame(S, lt):
    if 'c' not in _sky:
        sys.path.insert(0, os.path.join(HERE, '..')); import skycam
        _sky['c'] = skycam.SkyCam(SKYSPEC, 'wirye-gwacheon-uiwang'); fl = [x for x in SC if x['src'][0] == 'fly']; a = 0.0
        for x in fl: x['_f0'] = a; a += x['_dur']
        _sky['T'] = a
    return _sky['c'].frame(min(1.0, (S['_f0'] + lt) / _sky['T']), S['_t0'] + lt)

def visual(S, lt):
    src = S['src']; p = lt / S['_dur']
    if src[0] == 'fly':
        return sky_frame(S, lt)
    if src[0] == 'neon':  # ('neon', 이름, 시작프레임, 끝프레임) 24fps 실시간 재생
        d_ = '/tmp/rail-neon-wirye-gwacheon-uiwang/' + src[1] + '/'; n_ = len(os.listdir(d_)); i = min(src[3], src[2] + int(lt * 24))
        return Image.open(d_ + '%04d.jpg' % max(1, min(n_, i))).convert('RGB')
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
    tmp = OUT + '_wiryegwach_music.wav'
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
    for x in sys.argv[2:]: frame(float(x)).save(f'/tmp/wiryegwach-still-{x}.png')
    print(round(DUR, 1)); sys.exit(0)
if MODE == 'thumb': thumb(); sys.exit(0)
if MODE == 'render':
    v = OUT + '_wiryegwach_v.mp4'; a = OUT + '_wiryegwach_a.wav'; o = OUT + OUTNAME + '.mp4'
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', v], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    build_audio(a)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', v, '-i', a, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', o], check=True)
    os.remove(v); os.remove(a); thumb(); print(o, round(DUR, 1))
