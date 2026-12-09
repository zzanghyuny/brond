import json, re
SLUG='ctx-seodaejeon'
TITLE='대전 - CTX 서대전 연장, 우리 동네 지나갈까? | 제5차 국가철도망 공청회안 지도로 본 예상 노선'
NTITLE='CTX 서대전 연장 노선도, 우리 동네 지나갈까요? | 5차 철도망 예상 노선 위성지도로 봤어요'
TAGS=['CTX','서대전역','충청권광역급행철도','대전철도','5차국가철도망','정부대전청사','탄방동','용문동','대전부동산']
PRE='<p>충청권 광역급행철도(CTX)를 정부대전청사에서 서대전역까지 약 5km 연장하는 사업이 제5차 국가철도망 공청회안에 들어갔다. 정거장 1곳 신설, 사업비 약 6,727억원.</p><p>공식 노선도가 없어 두 종점 사이 예상 경로를 위성지도에 얹어 봤다(브동산 추정). 서대전역 환승 효과와 남은 절차를 정리했다.</p>'
s=open('posts-data.js',encoding='utf-8').read()
if SLUG not in s:
    line=f'  {{ id: "{SLUG}", category: "realestate", region: "대전", tag: "교통 리포트 No.005", title: "{TITLE}", date: "2026-12-10", dateLabel: "2026. 12. 10", url: "posts/{SLUG}.html", thumb: "posts/images/{SLUG}/thumb.jpg", preview: `{PRE}` }},\n'
    i=s.index('  { id: "transfer-centers-5th-plan"'); s=s[:i]+line+s[i:]; open('posts-data.js','w',encoding='utf-8').write(s)
s=open('sitemap.xml',encoding='utf-8').read()
if SLUG not in s:
    s=s.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n',f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>https://www.brandongsan.com/posts/{SLUG}.html</loc><lastmod>2026-12-10</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n',1); open('sitemap.xml','w',encoding='utf-8').write(s)
s=open('feed.xml',encoding='utf-8').read()
if SLUG not in s:
    item=f'''    <item>
      <title>{TITLE}</title>
      <link>https://www.brandongsan.com/posts/{SLUG}.html</link>
      <guid isPermaLink="true">https://www.brandongsan.com/posts/{SLUG}.html</guid>
      <pubDate>Thu, 10 Dec 2026 09:00:00 +0900</pubDate>
      <category>부동산이야기</category>
      <category>대전</category>
      <description>CTX를 정부대전청사에서 서대전역까지 약 5km 연장하는 5차 철도망 공청회안 사업의 예상 경로를 위성지도로 추정하고, 서대전역 환승 효과와 남은 절차를 정리했다.</description>
    </item>
'''
    i=s.index('    <item>'); s=s[:i]+item+s[i:]; open('feed.xml','w',encoding='utf-8').write(s)
m=json.load(open('posts-manifest.json',encoding='utf-8'))
if not any(p['slug']==SLUG for p in m['posts']):
    n=max(p.get('number') or 0 for p in m['posts'])+1
    m['posts'].insert(0,{"slug":SLUG,"number":n,"title":TITLE,"category":"부동산","naver_category":"부동산정보","date":"2026-12-10","site_url":f"https://www.brandongsan.com/posts/{SLUG}.html","naver_html":f"naver-html/{SLUG}.html","naver_title":NTITLE,"naver_tags":TAGS,"cover_candidates":[f"https://www.brandongsan.com/posts/images/{SLUG}/map-route.jpg"],"naver_published":False,"naver_post_id":None,"published_at":None})
    json.dump(m,open('posts-manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('registered')
