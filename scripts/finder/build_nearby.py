#!/usr/bin/env python3
"""finder/nearby.json — 구·시별 '근처 청약·분양 글'(posts-data.js) + 선착순 미분양(jupjup/data.json) 목록.
리포트 ⑪에서 쓴다. 구 판정은 글 본문에 그 구 이름이 4번 이상 나올 때만(단순 언급 제외). 숫자는 글 제목 그대로."""
import json, re, subprocess, collections, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
GU = ['강남구','강동구','강북구','강서구','관악구','광진구','구로구','금천구','노원구','도봉구','동대문구','동작구','마포구','서대문구','서초구','성동구','성북구','송파구','양천구','영등포구','용산구','은평구','종로구','중구','중랑구','성동구']

def load_posts():
    js = (ROOT / 'posts-data.js').read_text('utf-8') + "\nconsole.log(JSON.stringify(POSTS))"
    tmp = ROOT / '.nearby_tmp.js'; tmp.write_text(js, 'utf-8')
    try: return json.loads(subprocess.run(['node', str(tmp)], capture_output=True, text=True, check=True).stdout)
    finally: tmp.unlink()

def main():
    out = collections.defaultdict(lambda: {'posts': [], 'first': []})
    for p in load_posts():
        t = p.get('title', '')
        if p.get('category') != 'realestate' or p.get('hidden') or re.search(r'미분양|TOP\d', t): continue
        if p.get('region') not in ('서울', '경기'): continue
        f = ROOT / p['url']
        if not f.exists(): continue
        txt = re.sub(r'<[^>]+>', ' ', f.read_text('utf-8'))
        if p['region'] == '서울':
            c = collections.Counter({g: len(re.findall(g, txt)) for g in set(GU)})
            g, n = c.most_common(1)[0]
            if n < 4: continue
            key = '서울특별시 ' + g
        else:
            if len(re.findall('하남', txt)) < 4: continue
            key = '경기도 하남시'
        m = re.search(r'(\d{2,3})㎡[^,|]*?분양가\s*([\d.]+)억', t)
        pr = re.search(r'예상 프리미엄\s*([+\-−±][\d.,]+(?:억|만)?)', t)
        name = (t.split('|')[0].split(' - ')[-1]).strip()
        out[key]['posts'].append({'id': p['id'], 'name': name, 'date': p['date'], 'url': '/' + p['url'],
            'area': int(m.group(1)) if m else None, 'price': float(m.group(2)) if m else None,
            'prem': pr.group(1).replace('−', '-') if pr else None, 'cash': bool(m)})
    jp = json.loads((ROOT / 'jupjup/data.json').read_text('utf-8'))
    for s in jp.get('sites', []):
        a = (s.get('area') or '') + ' ' + (s.get('sido') or '')
        if s.get('status') == 'closed': continue
        key = None
        if '하남' in a: key = '경기도 하남시'
        else:
            for g in set(GU):
                if g in a and '서울' in a: key = '서울특별시 ' + g; break
        if key: out[key]['first'].append({'name': s['name'], 'url': '/jupjup/%s.html' % s['key'], 'price': s.get('price'), 'size': s.get('size'), 'badge': s.get('badge')})
    for v in out.values(): v['posts'].sort(key=lambda x: x['date'], reverse=True)
    (ROOT / 'finder/nearby.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), 'utf-8')
    print({k: (len(v['posts']), len(v['first'])) for k, v in out.items()})

if __name__ == '__main__': main()
