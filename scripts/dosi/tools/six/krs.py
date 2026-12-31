"""2~5편 공통: 대본 모듈을 읽고 도식 정지 화면을 고른다"""
import importlib.util as _u, sys as _s
_s.path.insert(0, '/home/claude/brond/scripts/dosi/lib'); import photo_fx
SA = ' · 서울역사박물관(공공누리 1유형)'; WC = ' · Wikimedia Commons'; MBA = '위성 © Mapbox © Maxar'; SELF = '브동산 자체 제작 도식(실제와 다름)'
def load(ep):
    sp = _u.spec_from_file_location('s_' + ep[:4], f'/home/claude/brond/scripts/dosi/{ep}/script.py'); m = _u.module_from_spec(sp); sp.loader.exec_module(m); return m
C = lambda n: ('cm', n)
def card(label, key, slug, ph, mbx, kicker, title, sub, cover, ccx, ccred, num_title, num_photo, rows, nsrc, ncred, reasons, features, end, caption, tags, credits):
    P = f'/home/claude/brond/posts/images/{slug}/'; I = lambda p: ('img', p if p.startswith('/') else (P + p[2:] if p.startswith('p:') else (mbx + p[2:] if p.startswith('m:') else ph + p)))
    return dict(label=label, px=f'/home/claude/media/pexels_{key}6/', ge=mbx, site=P, skip=['three', 'scenes'],
        cover=dict(photo=I(cover), cx=ccx, kicker=kicker, title=title, sub='걸으며 찾은 세 겹의 답, 8장으로 봐요', credit=ccred),
        numbers=dict(title=num_title, photo=I(num_photo), rows=rows, src=nsrc, credit=ncred),
        reasons=[dict(no=i + 1, title=t, hh=330, pair=[(I(a), b, c, d) for a, b, c, d in pr], body=bd, credit=cr) for i, (t, pr, bd, cr) in enumerate(reasons)],
        features=[dict(kicker=a, title=b, photo=I(c), cy=cy, h=560, tag=tg, body=bd, src=sr, credit=cr) for a, b, c, cy, tg, bd, sr, cr in features],
        end=dict(photo=I(end[0]), ph=330, head=end[1], q=end[2], yt=end[3], where='유튜브·네이버 클립 브동산 채널, 약 3분 반 본편', cta='본편 영상으로 보기', src=end[4], credit=end[5]),
        caption=caption, tags=tags, photo_credits=credits)
