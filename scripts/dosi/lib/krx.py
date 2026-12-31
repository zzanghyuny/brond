# -*- coding: utf-8 -*-
"""우리 도시 이야기 대본용 짧은 도우미(2편부터)"""
import math
class K:
    def __init__(s, key):
        s.PH = f'/home/claude/media/photos_{key}/'; s.CM = s.PH + 'cm/'; s.MB = f'/home/claude/media/mapbox_{key}/'; s.PXD = f'/home/claude/media/pexels_{key}/'
    def clip(s, i, t=0): return ('clip', str(i), t)          # 장면 샷: Pexels 번호만
    def clipf(s, i, t=0): return ('clip', s.PXD + f'px_{i}.mp4', t)   # fx 바탕: 파일 경로
    def ph(s, n, z=1.12): return [('ge', s.CM + n + '.jpg', 1.0, z, 0.0, 0.0)]
    def mb(s, n, z=1.12): return [('ge', s.MB + n + '.jpg', 1.0, z, 0.0, 0.0)]
    def fx(s, base, items, **k): return [('anim', 'fx', dict(base=base, items=items, **k))]
    def fxp(s, n, items, **k): return s.fx(('img', s.CM + n + '.jpg'), items, **k)
def A(name, **k): return [('anim', name, k)]
def px(lon, lat, c, z, size):   # 위성(기울기 0) 그림 위의 px — size=(가로,세로) @2x
    n = 512 * 2 ** z * 2; X = lambda l: (l + 180) / 360 * n; Y = lambda a: (1 - math.asinh(math.tan(math.radians(a))) / math.pi) / 2 * n
    return (round(size[0] / 2 + X(lon) - X(c[0]), 1), round(size[1] / 2 + Y(lat) - Y(c[1]), 1))
MBA = '위성 © Mapbox © Maxar'; PEX = '영상 Pexels'; WC = ' (Wikimedia Commons)'; SA = ' · 서울역사박물관(공공누리 1유형)'; SELF = '브동산 자체 제작 도식'
PAST = (0, -9)
BASE = dict(voice='ko-KR-SunHiNeural', big_chap=True, pace=.8, tts={'LONG': ('+21%', '+0Hz'), 'S1': ('+27%', '+0Hz'), 'S2': ('+27%', '+0Hz'), 'S3': ('+27%', '+0Hz')},
    series='우리 도시 이야기', minimap_far={}, minimap_outline=[], minimap_layers=[], minimap_rivers=[], ge_attrib=MBA)
