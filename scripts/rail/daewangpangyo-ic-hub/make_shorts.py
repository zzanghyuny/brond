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
OUT = os.environ.get('HUB_OUT', '/home/claude/rail/daewangpangyo-ic-hub/out/'); TTS = '/tmp/daewangpan-tts/'
FLY = '/tmp/rail-fly-daewangpangyo-ic-hub/'; IMG = os.path.join(ROOT, 'posts/images/daewangpangyo-ic-hub/')
os.makedirs(OUT, exist_ok=True); os.makedirs(TTS, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
BG = (8, 8, 9); INK = (244, 241, 234); SOFT = (185, 181, 172); FAINT = (140, 138, 132); BRASS = (200, 164, 92)
FONTS = os.environ.get('QUIZ_FONTS', '/tmp/nanum/')
def F(px, w='B'): return ImageFont.truetype(FONTS + 'NanumGothic-%s.ttf' % {'R': 'Regular', 'B': 'Bold', 'X': 'ExtraBold'}[w], px)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

# (id, 화면 재료, 큰 글씨, 작은 글씨, 출처 표기, 나레이션)
#  재료: ('fly', 시작프레임, 끝프레임) | ('img', 파일, 줌 시작, 줌 끝)
HEAD = '교통 리포트 · 대왕판교IC 복합환승센터'; T1 = '대왕판교IC 환승센터'; T2 = '우리 동네에 생기나?'
FOOT = '5차 광역교통시행계획 · 위치는 개략 · 보도·공식 발표 기준'; OUTNAME = 'daewangpangyo-ic-hub'
THUMB = ('대왕판교IC 878억?', '판교IC가 아니에요 · 부지는 미정', 5)
SKYSPEC = {'keys': [(127.0985, 37.403, 1.5, '판교IC 일대', '판교IC'), (127.0892, 37.4109, 1.5, '대왕판교IC 일대 · 환승센터 예정', '대왕판교IC'), (127.0955, 37.413, 1.4, '판교 제2테크노밸리', '제2판교')], 'route': None, 'route_note': '환승센터 부지·경계는 공개되지 않음 · 위치 개략', 'landmarks': [{'name': '판교IC', 'at': (127.0958, 37.4045), 'kind': 'poi', 'sub': '경부고속도로'}, {'name': '대왕판교IC', 'at': (127.0892, 37.4109), 'kind': 'poi', 'sub': '경부고속도로'}, {'name': '기업성장센터', 'at': (127.0951, 37.412), 'kind': 'poi', 'sub': '제2테크노밸리'}, {'name': '기업지원허브', 'at': (127.0999, 37.4138), 'kind': 'poi', 'sub': '제2테크노밸리'}]}
SC = [{'id': 's1', 'src': ('fly', 0, 70), 'big': '고속도로에서 바로 환승?', 'small': '대왕판교IC 복합환승센터', 'cred': '위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', 'narr': '판교 출근길, 고속도로에서 바로 버스를 갈아타는 환승센터가 추진됩니다.'}, {'id': 's2', 'src': ('neon', 'hub', 0, 999), 'big': '판교IC가 아니에요', 'small': '북쪽으로 약 0.9km, 대왕판교IC', 'cred': '지도: 브동산 · © Mapbox © OpenStreetMap © Maxar · 부지 경계 아님', 'narr': '장소는 대왕판교 나들목. 판교 나들목이 아니라 북쪽으로 구백 미터쯤 떨어진, 제2테크노밸리 옆이에요.'}, {'id': 's3', 'src': ('fly', 70, 150), 'big': '총사업비 878억원', 'small': '제4차 환승센터 기본계획', 'cred': '위성 비행 영상(드론 시점 재현) · © Mapbox © Maxar', 'narr': '총사업비는 팔백칠십팔억 원. 지난 12월 29일 고시된 광역교통계획에 신규 사업으로 들어갔습니다.'}, {'id': 's4', 'src': ('fly', 150, 220), 'big': '먼저 오는 건 ex-HUB', 'small': '고속도로 버스 정류장 · 2027년 준공 목표', 'cred': '자료: 국토교통부(2025.5.27)·LH(2026.6) · 위성 © Mapbox © Maxar', 'narr': '그런데 먼저 오는 건 따로 있어요. 고속도로 위 버스 정류장, 판교 이엑스 허브입니다. 준공 목표는 2027년이에요.'}, {'id': 's5', 'src': ('fly', 220, 290), 'big': '62분 → 32분', 'small': '서울~제2테크노밸리 · 국토부 추산', 'cred': '자료: 국토교통부(2025.5.27) · 위성 © Mapbox © Maxar', 'narr': '국토부는 이 정류장이 생기면 서울에서 제2테크노밸리까지 육십이 분이 삼십이 분으로 준다고 봤어요.'}, {'id': 's6', 'src': ('neon', 'hub', 188, 192), 'big': '환승센터 부지는 미정', 'small': '고시 → 부지·사업 방식 → 설계', 'cred': '지도: 브동산 · 개략 위치 · 확정 아님', 'narr': '복합환승센터는 부지도 착공 시기도 아직 안 나왔습니다. 계획에 들어갔다고 바로 짓는 건 아니에요.'}, {'id': 'end', 'src': ('neon', 'hub', 188, 192), 'big': '개략 위치 · 부지 미정', 'small': '자세한 내용은 브동산 블로그에', 'cred': '지도: 브동산 · © Mapbox © OpenStreetMap © Maxar', 'narr': '위치 지도는 블로그에 정리해 뒀습니다.', 'end': True}]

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
        _sky['c'] = skycam.SkyCam(SKYSPEC, 'daewangpangyo-ic-hub'); fl = [x for x in SC if x['src'][0] == 'fly']; a = 0.0
        for x in fl: x['_f0'] = a; a += x['_dur']
        _sky['T'] = a
    return _sky['c'].frame(min(1.0, (S['_f0'] + lt) / _sky['T']), S['_t0'] + lt)

def visual(S, lt):
    src = S['src']; p = lt / S['_dur']
    if src[0] == 'fly':
        return sky_frame(S, lt)
    if src[0] == 'neon':  # ('neon', 이름, 시작프레임, 끝프레임) 24fps 실시간 재생
        d_ = '/tmp/rail-neon-daewangpangyo-ic-hub/' + src[1] + '/'; n_ = len(os.listdir(d_)); i = min(src[3], src[2] + int(lt * 24))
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
    tmp = OUT + '_daewangpan_music.wav'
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
    for x in sys.argv[2:]: frame(float(x)).save(f'/tmp/daewangpan-still-{x}.png')
    print(round(DUR, 1)); sys.exit(0)
if MODE == 'thumb': thumb(); sys.exit(0)
if MODE == 'render':
    v = OUT + '_daewangpan_v.mp4'; a = OUT + '_daewangpan_a.wav'; o = OUT + OUTNAME + '.mp4'
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', v], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    build_audio(a)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', v, '-i', a, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', o], check=True)
    os.remove(v); os.remove(a); thumb(); print(o, round(DUR, 1))
