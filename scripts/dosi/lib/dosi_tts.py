# -*- coding: utf-8 -*-
"""도시이야기 나레이션. 사용: python3 dosi_tts.py <에피소드 폴더> LONG S1 S2 [S3]
2026.12.1 Paul: 목소리를 여성으로 — No.007 라스베이거스(다시 만든 판)부터 ko-KR-SunHiNeural(선희) 본편 +10% / 쇼츠 +15%
(인준 +15%와 거의 같은 빠르기). No.006까지는 ko-KR-InJoonNeural(인준) 본편 +15% -2Hz / 쇼츠 +20%.
EP['voice']로 목소리를 정할 수 있다(없으면 No.007부터 선희, 그 전은 인준).
에피소드 script.py의 EP에 tts={'LONG': (rate, pitch), ...}를 넣으면 그 값을 쓴다(호치민·충칭·멕시코시티는 예전 속도 -4%·+0%로 만들었다)."""
import sys, os, json, subprocess, asyncio, ssl, importlib.util
CA = '/root/.ccr/ca-bundle.crt'
if os.path.exists(CA):
    import certifi; certifi.where = lambda: CA
import edge_tts, edge_tts.communicate as c
if os.path.exists(CA): c._SSL_CTX = ssl.create_default_context(cafile=CA)
VOICE = 'ko-KR-SunHiNeural'
PARAMS_BY_VOICE = {
    'ko-KR-SunHiNeural': {'LONG': ('+10%', '+0Hz'), 'S1': ('+15%', '+0Hz'), 'S2': ('+15%', '+0Hz'), 'S3': ('+15%', '+0Hz')},
    'ko-KR-InJoonNeural': {'LONG': ('+15%', '-2Hz'), 'S1': ('+20%', '+0Hz'), 'S2': ('+20%', '+0Hz'), 'S3': ('+20%', '+0Hz')}}
VOICE_NAME = {'ko-KR-SunHiNeural': '선희', 'ko-KR-InJoonNeural': '인준'}

def voice_of(EP):
    return EP.get('voice') or ('ko-KR-SunHiNeural' if EP.get('no', 0) >= 7 else 'ko-KR-InJoonNeural')

def load(ep_dir):
    spec = importlib.util.spec_from_file_location('script', os.path.join(ep_dir, 'script.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

async def one(text, out, rate, pitch, voice=VOICE):
    if os.path.exists(out) and os.path.getsize(out) > 1000: return
    for k in range(5):
        try:
            kw = dict(rate=rate, pitch=pitch)
            if os.environ.get('HTTPS_PROXY'): kw['proxy'] = os.environ['HTTPS_PROXY']
            await edge_tts.Communicate(text, voice, **kw).save(out); return
        except TypeError:
            await edge_tts.Communicate(text, voice, rate=rate, pitch=pitch).save(out); return
        except Exception as e: print('retry', k, e); await asyncio.sleep(3)
    raise SystemExit('TTS 실패: ' + text)

async def main(ep_dir, which):
    S = load(ep_dir); W = S.EP['work']; sc = getattr(S, which); voice = voice_of(S.EP); P = PARAMS_BY_VOICE[voice]
    rate, pitch = S.EP.get('tts', P).get(which, P[which])
    os.makedirs(f'{W}tts_{which}', exist_ok=True); meta = []
    for i, s in enumerate(sc):
        for j, ln in enumerate(s['lines']):
            disp, say = ln[0], ln[1]
            mp3 = f'{W}tts_{which}/s{i:02d}_{j}.mp3'; wav = mp3[:-4] + '.wav'
            await one(say or disp, mp3, rate, pitch, voice)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp3, '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse', '-ar', '44100', '-ac', '1', wav], check=True)
            d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav]))
            meta.append(dict(scene=i, line=j, wav=wav, dur=d))
    json.dump(meta, open(f'{W}tts_{which}.json', 'w'), ensure_ascii=False, indent=1)
    print(which, VOICE_NAME.get(voice, voice), rate, 'speech', round(sum(m['dur'] for m in meta), 1), 's,', len(meta), 'lines')

if __name__ == '__main__':
    for w in sys.argv[2:]: asyncio.run(main(sys.argv[1], w))
