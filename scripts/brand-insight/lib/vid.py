# -*- coding: utf-8 -*-
"""BRAND INSIGHT 영상 엔진 — 16:9 본편·9:16 쇼츠 공용.
장면 = 배경(영상/사진/검정) + 나레이션 줄(TTS, 자막) + 오버레이(정지 그림·애니메이션).
렌더: PIL로 프레임 합성 → ffmpeg rawvideo 파이프 → H.264. 오디오: 나레이션 + 앰비언트 패드(덕킹) + 효과음.
"""
import os, sys, json, subprocess, asyncio, wave, math, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shorts'))
import gfx, sfx
from gfx import F

INK = (244, 241, 234); SOFT = (185, 181, 172); FAINT = (150, 148, 142); BRASS = (200, 164, 92); BRASS_INK = (217, 188, 126); PAPER = (8, 8, 9)
FPS = 30; SR = 44100

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

# ---------------- TTS
def tts(lines, outdir, voice='ko-KR-InJoonNeural', rate='+10%', pitch='-3Hz'):
    import edge_tts
    os.makedirs(outdir, exist_ok=True); res = []
    async def one(text, path):
        c = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, proxy=os.environ.get('HTTPS_PROXY'))
        await c.save(path)
    for text in lines:
        key = hashlib.md5((text + voice + rate + pitch).encode()).hexdigest()[:12]
        mp3 = f'{outdir}/{key}.mp3'; wav = f'{outdir}/{key}.wav'
        if not os.path.exists(wav):
            for _ in range(3):
                try:
                    asyncio.run(one(text, mp3)); break
                except Exception as e:
                    print('tts retry', e)
            # 앞뒤 무음 정리
            subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', mp3, '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', '-ar', str(SR), '-ac', '1', wav], check=True)
        with wave.open(wav) as w: dur = w.getnframes() / w.getframerate()
        res.append(dict(text=text, wav=wav, dur=dur))
    return res

# ---------------- 배경
class VideoBG:
    def __init__(self, path, W, H, dur, start=0.0, speed=1.0, grade=0.62, cx=0.5):
        self.W, self.H = W, H
        src_d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]))
        avail = max(0.5, src_d - start - 0.1)
        sp = speed
        if avail / sp < dur: sp = max(avail / dur, 0.45)   # 모자라면 느리게(최대 0.45배속)
        loop = avail / sp < dur
        vf = f"setpts=PTS/{sp:.4f},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})*{cx}:(ih-{H})/2,eq=brightness={-(1-grade)*0.35:.3f}:saturation=0.9,fps={FPS}"
        cmd = ['ffmpeg', '-loglevel', 'error'] + (['-stream_loop', '-1'] if loop else []) + ['-ss', str(start), '-i', path, '-vf', vf, '-t', f'{dur + 0.5:.3f}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
        self.p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=W * H * 3 * 4)
        self.last = Image.new('RGB', (W, H), PAPER); self.dim = grade
    def frame(self, t):
        b = self.p.stdout.read(self.W * self.H * 3)
        if len(b) == self.W * self.H * 3: self.last = Image.frombuffer('RGB', (self.W, self.H), b, 'raw', 'RGB', 0, 1)
        return self.last.copy()
    def close(self):
        try: self.p.kill()
        except Exception: pass

class ImageBG:
    """사진 켄번스. mode='full'(꽉 채움) 또는 'band'(세로 화면: 흐린 배경 + 가운데 사진)."""
    def __init__(self, path, W, H, dur, zoom=(1.0, 1.08), cx=0.5, cy=0.5, grade=0.7, mode='full', band_h=None):
        self.W, self.H, self.dur, self.zoom, self.mode = W, H, dur, zoom, mode
        im = Image.open(path).convert('RGB')
        if mode == 'full':
            s = max(W / im.width, H / im.height) * zoom[1] * 1.02
            self.src = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
            self.src = ImageEnhance.Brightness(self.src).enhance(grade)
            self.cx, self.cy = cx, cy
        else:
            bh = band_h or int(W * im.height / im.width)
            bg = im.resize((max(W, int(im.width * H / im.height)), H), Image.BILINEAR)
            x0 = (bg.width - W) // 2; bg = bg.crop((x0, 0, x0 + W, H)).filter(ImageFilter.GaussianBlur(40))
            self.bgimg = ImageEnhance.Brightness(bg).enhance(0.35)
            s = max(W / im.width, bh / im.height) * zoom[1] * 1.02
            self.src = ImageEnhance.Brightness(im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)).enhance(grade)
            self.bh = bh; self.cx, self.cy = cx, cy
    def frame(self, t):
        k = ease(t / max(self.dur, 0.1)); z = self.zoom[0] + (self.zoom[1] - self.zoom[0]) * k
        W, H = (self.W, self.H) if self.mode == 'full' else (self.W, self.bh)
        f = self.zoom[1] * 1.02 / z
        vw, vh = min(W * f, self.src.width), min(H * f, self.src.height)
        x = (self.src.width - vw) * self.cx; y = (self.src.height - vh) * self.cy
        fr = self.src.crop((int(x), int(y), int(x + vw), int(y + vh))).resize((W, H), Image.BILINEAR)
        if self.mode == 'full': return fr
        out = self.bgimg.copy(); out.paste(fr, (0, (self.H - H) // 2 - int(self.H * 0.03))); return out
    def close(self): pass

class ColorBG:
    def __init__(self, W, H, color=PAPER): self.im = Image.new('RGB', (W, H), color)
    def frame(self, t): return self.im.copy()
    def close(self): pass

def vignette(W, H, strength=0.55):
    y, x = np.ogrid[:H, :W]; cx, cy = W / 2, H / 2
    r = np.sqrt(((x - cx) / (W * 0.62)) ** 2 + ((y - cy) / (H * 0.62)) ** 2)
    a = np.clip((r - 0.55) / 0.6, 0, 1) ** 1.6 * strength
    im = np.zeros((H, W, 4), np.uint8); im[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(im, 'RGBA')

# ---------------- 글자 그림 도우미
def wrap(d, s, f, maxw):
    out = []
    for para in s.split('\n'):
        line = ''
        for w in para.split(' '):
            t = (line + ' ' + w).strip()
            if d.textlength(t, font=f) <= maxw or not line: line = t
            else: out.append(line); line = w
        out.append(line)
    return out

def layer(W, H): return Image.new('RGBA', (W, H), (0, 0, 0, 0))

def draw_text(im, xy, s, size, color=INK, kind='xb', anchor='la', maxw=None, lh=1.25, shadow=True):
    d = ImageDraw.Draw(im); f = F(kind, size); x, y = xy
    lines = wrap(d, s, f, maxw) if maxw else s.split('\n'); step = int(size * lh)
    for ln in lines:
        if shadow:
            sh = layer(*im.size); ImageDraw.Draw(sh).text((x + 2, y + 3), ln, font=f, fill=(0, 0, 0, 170), anchor=anchor)
            im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
            d = ImageDraw.Draw(im)
        d.text((x, y), ln, font=f, fill=color, anchor=anchor); y += step
    return y

def subtitle(W, H, text, vertical=False):
    im = layer(W, H); d = ImageDraw.Draw(im)
    size = 50 if vertical else 44; f = F('sb', size)
    maxw = W - (140 if vertical else 360)
    lines = wrap(d, text, f, maxw); step = int(size * 1.38)
    yb = (H - 420) if vertical else (H - 92)
    y0 = yb - step * len(lines)
    tw = max(d.textlength(l, font=f) for l in lines)
    pad = 22
    d.rounded_rectangle((W / 2 - tw / 2 - pad, y0 - 14, W / 2 + tw / 2 + pad, yb + 4), radius=14, fill=(8, 8, 9, 165))
    y = y0
    for l in lines:
        d.text((W / 2, y + step / 2 - 4), l, font=f, fill=INK, anchor='mm'); y += step
    return im

def chrome(W, H, label, vertical=False):
    im = layer(W, H); d = ImageDraw.Draw(im)
    m = 56 if not vertical else 60
    d.text((m, 50 if not vertical else 120), label, font=F('sb', 24 if not vertical else 30), fill=BRASS, anchor='lm')
    fb, fr = F('xb', 30 if not vertical else 36), F('r', 30 if not vertical else 36)
    y = 50 if not vertical else 120; x = W - m - d.textlength('브', font=fb) - d.textlength('동산', font=fr) - 1
    d.text((x, y), '브', font=fb, fill=INK, anchor='lm'); d.text((x + d.textlength('브', font=fb) + 1, y), '동산', font=fr, fill=SOFT, anchor='lm')
    return im

def credit(W, H, text, vertical=False):
    im = layer(W, H); d = ImageDraw.Draw(im)
    if vertical: d.text((W / 2, H - 330), text, font=F('r', 24), fill=(170, 167, 160), anchor='mm')
    else: d.text((56, H - 34), text, font=F('r', 20), fill=(170, 167, 160), anchor='lm')
    return im

# ---------------- 숏폼 속도 (2026.12.02 Paul: 나레이션 1.2배 + 전개 빠르게)
SHORTS_RATE = '+53%'                                  # 2026.12.19 Paul: +39%의 1.1배(1.39×1.1 ≈ 1.53), EP.06부터
MAIN_RATE = '+19%'                                    # 메인 영상, 이전 +8%의 1.1배(1.08×1.1 ≈ 1.19), EP.06부터
SHORTS_TL = dict(lead=0.15, gap=0.12, tail=0.25)      # 이전 lead 0.3 · gap 0.25 · tail 0.4
def fast_shorts(scenes, k=0.55):
    """장면별 lead·tail(머무름)을 k배로 줄이고 최소 길이도 0.8배로. 숏폼 스크립트에서 prepare 전에 한 번 부른다."""
    for s in scenes:
        for key in ('lead', 'tail'):
            if s.get(key): s[key] = round(s[key] * k, 2)
        if s.get('min'): s['min'] = round(s['min'] * 0.8, 2)
    return scenes

# ---------------- 렌더
def build_timeline(scenes, lead=0.5, gap=0.35, tail=0.6):
    t = 0.0
    for s in scenes:
        s['start'] = t; c = lead if not s.get('lead') else s['lead']
        for ln in s['lines_meta']:
            ln['t0'] = c; ln['t1'] = c + ln['dur']; c += ln['dur'] + gap
        s['dur'] = max(s.get('min', 0), c - gap + s.get('tail', tail)) if s['lines_meta'] else s.get('min', 3.0)
        t += s['dur']
    return t

def render(scenes, W, H, out_mp4, label, vertical=False, music_gain=0.18, sfx_events=None, preview=None, tl=None):
    total = build_timeline(scenes, **(tl or {}))
    vig = vignette(W, H, 0.6); chr_ = chrome(W, H, label, vertical)
    enc = None
    if not preview:
        enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', out_mp4 + '.video.mp4'], stdin=subprocess.PIPE)
    prev_last = None
    for si, s in enumerate(scenes):
        D = s['dur']; n = int(round(D * FPS))
        bgk = s['bg']
        if bgk[0] == 'video': bg = VideoBG(bgk[1], W, H, D, start=bgk[2] if len(bgk) > 2 else 0, grade=s.get('grade', 0.62), cx=bgk[3] if len(bgk) > 3 else 0.5)
        elif bgk[0] == 'image': bg = ImageBG(bgk[1], W, H, D, zoom=bgk[2] if len(bgk) > 2 else (1.0, 1.08), cx=bgk[3] if len(bgk) > 3 else 0.5, cy=bgk[4] if len(bgk) > 4 else 0.5, grade=s.get('grade', 0.7), mode='band' if vertical and s.get('band', True) else 'full', band_h=s.get('band_h'))
        else: bg = ColorBG(W, H)
        subs = [(ln['t0'], ln['t1'], subtitle(W, H, ln['sub'], vertical)) for ln in s['lines_meta']]
        ovs = []
        for o in s.get('ov', []):
            at = o.get('at', 0); t0 = s['lines_meta'][at]['t0'] if isinstance(at, int) and s['lines_meta'] else (at if isinstance(at, float) else 0.2)
            t0 += o.get('delay', 0)
            t1 = D + 1 if o.get('until') is None else (s['lines_meta'][o['until']]['t1'] + 0.2 if isinstance(o['until'], int) else o['until'])
            ovs.append((t0, t1, o))
        cred = credit(W, H, s['credit'], vertical) if s.get('credit') else None
        frames = range(n) if not preview else [int(tt * FPS) for tt in preview.get(si, [])]
        for fi in frames:
            t = fi / FPS
            if preview: bg_im = bg.frame(t) if not isinstance(bg, VideoBG) else bg.frame(t)
            else: bg_im = bg.frame(t)
            fr = bg_im.convert('RGBA')
            if s.get('vig', True): fr.alpha_composite(vig)
            for t0, t1, o in ovs:
                if t < t0 or t > t1: continue
                a = ease((t - t0) / 0.45) * (1 - ease((t - (t1 - 0.3)) / 0.3) if t1 < D else 1)
                if o['k'] == 'img':
                    if 'cache' not in o: o['cache'] = o['fn']()
                    lay = o['cache']
                else:
                    lay = o['fn'](t - t0)
                if a < 0.999:
                    lay = lay.copy(); al = lay.split()[3].point(lambda v: int(v * a)); lay.putalpha(al)
                dy = int((1 - ease((t - t0) / 0.5)) * o.get('rise', 18))
                if dy: fr.alpha_composite(lay, (0, dy))
                else: fr.alpha_composite(lay)
            for t0, t1, sub in subs:
                if t0 - 0.05 <= t <= t1 + 0.25:
                    fr.alpha_composite(sub)
            if cred: fr.alpha_composite(cred)
            if s.get('chrome', True): fr.alpha_composite(chr_)
            # 장면 앞 0.35초 페이드 인(검정에서), 첫 장면은 0.6초
            fi_d = 0.6 if si == 0 else 0.3
            if t < fi_d:
                k = ease(t / fi_d); fr = Image.blend(Image.new('RGBA', (W, H), (8, 8, 9, 255)), fr, k)
            if si == len(scenes) - 1 and t > D - 0.8:
                k = ease((D - t) / 0.8); fr = Image.blend(Image.new('RGBA', (W, H), (8, 8, 9, 255)), fr, k)
            rgb = fr.convert('RGB')
            if preview: rgb.save(f"{out_mp4}_s{si}_{t:.1f}.jpg", quality=85)
            else: enc.stdin.write(rgb.tobytes())
        bg.close()
        print(f'scene {si} {D:.1f}s done', flush=True)
    if preview: return total
    enc.stdin.close(); enc.wait()
    build_audio(scenes, total, out_mp4 + '.audio.wav', music_gain, sfx_events)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', out_mp4 + '.video.mp4', '-i', out_mp4 + '.audio.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out_mp4], check=True)
    os.remove(out_mp4 + '.video.mp4')
    return total

def pad_music(total, seed=7):
    """프리미엄 다큐 느낌의 낮은 앰비언트 패드 + 느린 아르페지오(합성)."""
    n = int(total * SR); t = np.arange(n) / SR; out = np.zeros(n)
    chords = [(110.0, 130.81, 164.81), (87.31, 110.0, 130.81), (98.0, 123.47, 146.83), (82.41, 103.83, 123.47)]  # Am F G E
    seg = 6.0
    for i in range(int(total / seg) + 1):
        c = chords[i % 4]; i0 = int(i * seg * SR); i1 = min(n, int((i + 1) * seg * SR + 1.5 * SR))
        if i0 >= n: break
        tt = np.arange(i1 - i0) / SR
        env = np.minimum(1, tt / 1.6) * np.minimum(1, np.maximum(0, (seg + 1.5 - tt) / 1.6))
        s = sum(np.sin(2 * np.pi * f * tt) * 0.5 + np.sin(2 * np.pi * f * 2.003 * tt) * 0.18 + np.sin(2 * np.pi * f * 0.5 * tt) * 0.3 for f in c)
        out[i0:i1] += s * env * 0.22
        # 아르페지오(부드러운 벨)
        for j, f in enumerate([c[0] * 4, c[1] * 4, c[2] * 4, c[1] * 4]):
            k0 = i0 + int(j * 1.5 * SR);
            if k0 >= n: break
            kk = np.arange(min(int(2.5 * SR), n - k0)) / SR
            out[k0:k0 + len(kk)] += np.sin(2 * np.pi * f * kk) * np.exp(-kk * 2.2) * 0.07
    out = out / max(1e-6, np.abs(out).max())
    return out

def build_audio(scenes, total, path, music_gain=0.18, sfx_events=None):
    n = int((total + 0.5) * SR); narr = np.zeros(n)
    for s in scenes:
        for ln in s['lines_meta']:
            with wave.open(ln['wav']) as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
            i = int((s['start'] + ln['t0']) * SR); narr[i:i + len(x)] += x[:max(0, n - i)]
    mus = pad_music(total + 0.5)[:n]
    # 덕킹: 나레이션 구간에서 음악 낮춤
    env = np.abs(narr); k = int(0.25 * SR); env = np.convolve(env, np.ones(k) / k, 'same'); duck = 1 - 0.55 * np.clip(env * 12, 0, 1)
    mix = narr * 0.95 + mus * music_gain * duck
    # 끝 페이드
    fo = int(1.2 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
    lib = {'whoosh': sfx.whoosh(), 'lowhit': sfx.lowhit(), 'ping': sfx.ping(), 'shimmer': sfx.shimmer(), 'tick': sfx.tick()}
    ev = list(sfx_events or [])
    for s in scenes[1:]: ev.append((s['start'] - 0.35, 'whoosh', 0.22))
    for t0, name, g in ev:
        i = int(max(0, t0) * SR); x = lib[name] * g; L = min(len(x), n - i)
        if L > 0: mix[i:i + L] += x[:L]
    mix = np.tanh(mix * 1.05); mix /= max(1e-6, np.abs(mix).max()) / 0.92
    st = np.stack([mix, mix], 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())

def prepare(scenes, ttsdir, rate):
    allines = [ln[1] for s in scenes for ln in s['lines']]
    meta = tts(allines, ttsdir, rate=rate); k = 0
    for s in scenes:
        s['lines_meta'] = []
        for sub, sp in s['lines']:
            m = dict(meta[k]); m['sub'] = sub; s['lines_meta'].append(m); k += 1
    return sum(m['dur'] for m in meta)
