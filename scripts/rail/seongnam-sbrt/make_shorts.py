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
OUT = os.environ.get('HUB_OUT', '/home/claude/rail/seongnam-sbrt/out/'); TTS = '/tmp/seongnamsb-tts/'
FLY = '/tmp/rail-fly-seongnam-sbrt/'; IMG = os.path.join(ROOT, 'posts/images/seongnam-sbrt/')
os.makedirs(OUT, exist_ok=True); os.makedirs(TTS, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
BG = (8, 8, 9); INK = (244, 241, 234); SOFT = (185, 181, 172); FAINT = (140, 138, 132); BRASS = (200, 164, 92)
FONTS = os.environ.get('QUIZ_FONTS', '/tmp/nanum/')
def F(px, w='B'): return ImageFont.truetype(FONTS + 'NanumGothic-%s.ttf' % {'R': 'Regular', 'B': 'Bold', 'X': 'ExtraBold'}[w], px)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

# (id, 화면 재료, 큰 글씨, 작은 글씨, 출처 표기, 나레이션)
#  재료: ('fly', 시작프레임, 끝프레임) | ('img', 파일, 줌 시작, 줌 끝)
HEAD = '교통 리포트 · 성남 S-BRT'; T1 = '성남 S-BRT'; T2 = '우리 동네 지나가나?'
FOOT = '성남~복정 광역BRT · 노선은 도로 중심 개략 · 공식 발표·보도 기준'; OUTNAME = 'seongnam-sbrt'
THUMB = ('25분이 15분으로?', '성남 S-BRT · 모란~남한산성입구', 1)
SKYSPEC = {'keys': [(127.131, 37.434, 1.3, '모란역 일대', '모란역'), (127.148, 37.4412, 1.1, '신흥역 · 산성대로', '신흥역'), (127.1585, 37.448, 1.2, '단대오거리 · 남한산성입구역', '단대오거리'), (127.1685, 37.4618, 1.2, '남한산성입구 · 1단계 종점', '남한산성입구')], 'route': [(127.1292, 37.4325), (127.1304, 37.4337), (127.134, 37.4345), (127.1363, 37.4351), (127.1385, 37.4361), (127.142, 37.4381), (127.1446, 37.4396), (127.1481, 37.4411), (127.1515, 37.4422), (127.1549, 37.4439), (127.1563, 37.4446), (127.1575, 37.4462), (127.1585, 37.4481), (127.1599, 37.4512), (127.1605, 37.4528), (127.1612, 37.4544), (127.1635, 37.4571), (127.166, 37.4601), (127.1686, 37.4621), (127.1698, 37.4633)], 'route_note': '빨간 선 = 산성대로 1단계 구간(도로 중심 개략)', 'landmarks': [{'name': '모란역', 'at': (127.1292, 37.4325), 'kind': 'station', 'sub': '8호선·수인분당선'}, {'name': '수진역', 'at': (127.1408, 37.4375), 'kind': 'station', 'sub': '8호선'}, {'name': '신흥역', 'at': (127.1475, 37.4408), 'kind': 'station', 'sub': '8호선'}, {'name': '단대오거리역', 'at': (127.1567, 37.445), 'kind': 'station', 'sub': '8호선'}, {'name': '남한산성입구역', 'at': (127.1598, 37.4521), 'kind': 'station', 'sub': '8호선'}, {'name': '을지대학교', 'at': (127.1661, 37.4604), 'kind': 'poi', 'sub': ''}]}
SC = [{'id': 's1', 'src': ('fly', 0, 80), 'big': '25분 → 15분', 'small': '모란역 → 남한산성입구 · 국토부 예상', 'cred': '자료: 국토교통부(2025.3.19) · 위성 © Mapbox © Maxar', 'narr': '모란역에서 남한산성입구까지 버스로 이십오 분. 이걸 십오 분으로 줄이는 공사가 진행 중입니다.'}, {'id': 's2', 'src': ('neon', 'route', 0, 192), 'big': '모두 10.2km', 'small': '1단계 산성대로 · 2단계 성남대로', 'cred': '지도: 브동산 · 도로 중심 개략 · © Mapbox © OpenStreetMap © Maxar', 'narr': '성남 에스비알티, 도로 가운데로 버스만 다니는 길이에요. 산성대로가 먼저, 모란에서 복정까지 성남대로가 다음입니다.'}, {'id': 's3', 'src': ('fly', 80, 170), 'big': '2027년 6월 완공 예정', 'small': '1단계 산성대로 5.2km', 'cred': '자료: 성남시 비전성남(2026.10) · 위성 © Mapbox © Maxar', 'narr': '산성대로 오점이 킬로미터는 올해 유월 완공 예정이에요. 원래는 작년 상반기였는데 미뤄졌습니다.'}, {'id': 's4', 'src': ('neon', 'route', 188, 192), 'big': '복정역까지는 2028년 말', 'small': '2단계 성남대로 5.0km', 'cred': '자료: 성남시 비전성남(2026.10) · 지도: 브동산 개략', 'narr': '복정역까지 가는 이단계는 이천이십팔년 십이월까지로 잡혀 있어요. 전체 사업비는 사백육십억 원입니다.'}, {'id': 's5', 'src': ('fly', 170, 260), 'big': '주차 1시간 감면', 'small': '공영주차장 14곳 · 상가 영수증', 'cred': '자료: 비전21뉴스(2026.12.1) · 위성 © Mapbox © Maxar', 'narr': '공사 기간에 근처 상가를 이용하면, 영수증으로 공영주차장 열네 곳에서 한 시간 요금을 감면받을 수 있어요.'}, {'id': 's6', 'src': ('neon', 'route', 188, 192), 'big': '노선도는 블로그에', 'small': '성남 S-BRT 10.2km', 'cred': '지도: 브동산 · © Mapbox © OpenStreetMap © Maxar', 'narr': '우리 동네를 지나는지는 블로그 지도에서 확인해 보세요.', 'end': True}]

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
        _sky['c'] = skycam.SkyCam(SKYSPEC, 'seongnam-sbrt'); fl = [x for x in SC if x['src'][0] == 'fly']; a = 0.0
        for x in fl: x['_f0'] = a; a += x['_dur']
        _sky['T'] = a
    return _sky['c'].frame(min(1.0, (S['_f0'] + lt) / _sky['T']), S['_t0'] + lt)

def visual(S, lt):
    src = S['src']; p = lt / S['_dur']
    if src[0] == 'fly':
        return sky_frame(S, lt)
    if src[0] == 'neon':  # ('neon', 이름, 시작프레임, 끝프레임) 24fps 실시간 재생
        d_ = '/tmp/rail-neon-seongnam-sbrt/' + src[1] + '/'; n_ = len(os.listdir(d_)); i = min(src[3], src[2] + int(lt * 24))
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
    tmp = OUT + '_seongnamsb_music.wav'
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
    for x in sys.argv[2:]: frame(float(x)).save(f'/tmp/seongnamsb-still-{x}.png')
    print(round(DUR, 1)); sys.exit(0)
if MODE == 'thumb': thumb(); sys.exit(0)
if MODE == 'render':
    v = OUT + '_seongnamsb_v.mp4'; a = OUT + '_seongnamsb_a.wav'; o = OUT + OUTNAME + '.mp4'
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', v], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    build_audio(a)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', v, '-i', a, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', o], check=True)
    os.remove(v); os.remove(a); thumb(); print(o, round(DUR, 1))
