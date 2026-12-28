"""새 형식 도시이야기 네이버 원고 생성기 (구룡성채 원고와 같은 양식)."""
BASE = 'https://www.brandongsan.com/posts/images/'
CAP = 'color:#8A8A8A;font-size:13px;'
TD1 = 'border:1px solid #E3E3E3;padding:9px 10px;width:34%;background:#FAFAFA;font-weight:800;'
TD2 = 'border:1px solid #E3E3E3;padding:9px 10px;'


def build(m, body, out):
    h = [f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<!--
slug: {m['slug']}
title: {m['title']}
category: 도시이야기
naver_category: 부동산정보
tags: {m['tags']}
cover_candidates: {m['cover']} (대표사진 = {m['cover_desc']})
series: {m.get('series_label') or '세계 도시 이야기 No.%03d' % m['no']} ({m['sid']}) · 2026.12.18 새 형식(질문 하나·세 겹의 답)
-->
<title>{m['title']} — 네이버 블로그 복사용</title>
<style>
body{{font-family:'Nanum Myeongjo','NanumMyeongjo','AppleMyungjo',serif;line-height:1.8;font-size:16px;color:#111;max-width:720px;margin:0 auto;padding:24px;}}
h1{{font-size:26px;}} h2{{font-size:20px;font-weight:800;margin-top:42px;border-top:1px solid #E3E3E3;padding-top:30px;}}
img{{max-width:100%;display:block;}}
</style>
</head>
<body>

<p><strong>{m['lead']}</strong></p><p style="{CAP}">브동산 · {m.get('series_label') or '세계 도시 이야기 No.%03d' % m['no']} · {m['date']}</p>
<h1>{m['title']}</h1>
''']
    for b in body:
        k = b[0]
        if k == 'h2':
            h.append(f'<p> </p><p> </p><h2><b><span style="font-size:20px;">{b[1]}</span></b></h2>\n<p> </p>')
        elif k == 'p':
            h.append(f'<p>{b[1]}</p>')
        elif k == 'img':
            h.append(f'\n<img src="{BASE}{m["slug"]}/{b[1]}" alt="{b[2]}" style="width:100%;display:block;"><p style="{CAP}">{b[3]}</p>\n')
        elif k == 'table':
            rows = ''.join(f'<tr><td style="{TD1}">{a}</td><td style="{TD2}">{v}</td></tr>' for a, v in b[1])
            h.append(f'\n<table style="width:100%;border-collapse:collapse;margin:14px 0;font-size:15px;"><tbody>{rows}</tbody></table>\n')
    tg = ' '.join('#' + t for t in m['tags'].split(','))
    h.append(f"""<p> </p><p> </p><h2><b><span style="font-size:20px;">영상으로 보기</span></b></h2>
<p> </p>
<p>{m['video']}</p>
<p style="{CAP}">[영상 넣는 자리] 유튜브 '{m['yt']}' 본편 주소를 글쓰기 창 '링크' 버튼으로 붙여 영상 카드로 넣고, 이 회색 줄은 지워 주세요.</p>

<p> </p><p style="{CAP}">출처: {m['src']}</p>
<p style="{CAP}">태그: {tg}</p>

</body></html>
""")
    open(out, 'w').write('\n'.join(h))
