#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026.12.18 애드센스 승인 대응 — 사이트를 '청약 언박싱'만 남기고 닫는다(Paul 지시).
 - 청약 언박싱이 아닌 글·페이지는 vercel.json 임시 리디렉션(302)으로 홈으로 보내고 사이트맵·피드·목록에서 뺀다.
 - 남은 청약 언박싱 글에서는 광고(쿠팡)·3D CTA·영상 칸·관련 포스팅을 걷어내고 본문 링크를 글자로 바꾼다.
 되돌리려면 이 커밋을 revert 한다. 여러 번 실행해도 결과가 같다."""
import re, json, glob, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
pd = open('posts-data.js', encoding='utf8').read()
items = re.findall(r'\{\s*id:\s*"([^"]+)".*?tag:\s*"([^"]*)".*?url:\s*"([^"]+)"', pd, re.S)
open_urls = {u for i, t, u in items if '청약 언박싱' in t}
all_files = {f.replace('\\', '/') for f in glob.glob('posts/*.html')}
closed = sorted(all_files - open_urls)
print('open', len(open_urls & all_files), 'closed', len(closed))

# 1) vercel.json
v = json.load(open('vercel.json', encoding='utf8'))
keep = []
for r in v['redirects']:
    if r['destination'] == '/' and not r.get('permanent') and 'has' not in r: continue  # 이전 잠금 규칙(vercel.json 스키마상 추가 속성 불가)
    if r['destination'].startswith('https://www.brandongsan.com/jupjup') or r['destination'] == '/space-story.html':
        r = dict(r, destination='/')
    keep.append(r)
new = []
pages = ['/brand.html', '/space-story.html', '/city-story.html', '/vietnam-story.html', '/calc', '/calc/:path*', '/jupjup', '/jupjup/:path*', '/finder', '/finder/:path*', '/3d', '/3d/:path*']
for p in pages: new.append({'source': p, 'destination': '/', 'permanent': False})
for f in closed: new.append({'source': '/' + f, 'destination': '/', 'permanent': False})
exist = {r['source'] for r in new}
keep = [r for r in keep if r['source'] not in exist]
v['redirects'] = new + keep
json.dump(v, open('vercel.json', 'w', encoding='utf8'), ensure_ascii=False, indent=2)

# 2) posts-data.js: 닫힌 글은 목록에서 숨김(마지막 줄 한 줄, 되돌리려면 삭제)
MARK = '/* lockdown-cheongyak-only */'
if MARK not in pd:
    pd += '\n' + MARK + '\nPOSTS.splice(0, POSTS.length, ...POSTS.filter(p => /청약 언박싱/.test(p.tag || "")));\n'
    open('posts-data.js', 'w', encoding='utf8').write(pd)

# 3) sitemap / feed / manifest
cl = set(closed)
s = open('sitemap.xml', encoding='utf8').read()
lines = [l for l in s.split('\n') if not any(('/' + c) in l for c in cl) and not re.search(r'/(brand|space-story|city-story|vietnam-story)\.html|/(calc|jupjup|finder|3d)/', l)]
open('sitemap.xml', 'w', encoding='utf8').write('\n'.join(lines))
fx = open('feed.xml', encoding='utf8').read()
def keep_item(m):
    return '' if any(('/' + c) in m.group(0) for c in cl) else m.group(0)
open('feed.xml', 'w', encoding='utf8').write(re.sub(r'<item>.*?</item>\s*', keep_item, fx, flags=re.S))
try:
    mf = json.load(open('posts-manifest.json', encoding='utf8'))
    def slug_ok(e):
        u = e.get('url') or e.get('slug') or ''
        return not any(c.split('/')[-1].replace('.html', '') == u.split('/')[-1].replace('.html', '') for c in cl)
    if isinstance(mf, list): mf = [e for e in mf if slug_ok(e)]
    elif isinstance(mf, dict) and isinstance(mf.get('posts'), list): mf['posts'] = [e for e in mf['posts'] if slug_ok(e)]
    json.dump(mf, open('posts-manifest.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
except Exception as e: print('manifest skip', e)

# 4) 남은 글 정리
def clean(h):
    h = re.sub(r'<!--cp-card:start-->.*?<!--cp-card:end-->\s*', '', h, flags=re.S)
    h = re.sub(r'<!--d3-cta:start-->.*?<!--d3-cta:end-->\s*', '', h, flags=re.S)
    h = re.sub(r'<!-- video-embed:start -->.*?<!-- video-embed:end -->\s*', '', h, flags=re.S)
    h = re.sub(r'<section id="related">.*?</section>\s*', '', h, flags=re.S)
    h = re.sub(r'<p class="[^"]*(?:cp-disclosure|cp-note)[^"]*">.*?</p>', '', h, flags=re.S)
    head, sep, tail = h.partition('<div class="top-eyebrow">')
    if sep:
        a, b, c = tail.partition('<section')
        tail = a + b + re.sub(r'<a\s(?![^>]*class="(?:brand-mark|list-btn)")[^>]*>(.*?)</a>', r'\1', c, flags=re.S)
        h = head + sep + tail
    return h
n = 0
for u in sorted(open_urls & all_files):
    h = open(u, encoding='utf8').read(); h2 = clean(h)
    if h2 != h: open(u, 'w', encoding='utf8').write(h2); n += 1
print('cleaned posts', n)
