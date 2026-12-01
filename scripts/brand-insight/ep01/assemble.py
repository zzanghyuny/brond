import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from paths import WORK as WK, SCRIPTS

SL='brand-insight-01-why-expensive-sells'
src=open(os.path.join(SCRIPTS, '..', 'posts', 'switzen-civilization-clash.html'),encoding='utf-8').read()
head=src[:src.find('<div class="top-eyebrow">')]
head=head.replace('https://www.brandongsan.com/posts/switzen-civilization-clash.html',f'https://www.brandongsan.com/posts/{SL}.html')
head=head.replace('<title>아이를 키워본 사람이라면, 이 광고를 그냥 지나치기 어렵다</title>','<title>왜 비싸야 더 잘 팔릴까? 명품 브랜드의 프리미엄 가격 전략 분석 | 브동산 BRAND INSIGHT</title>')
head=head.replace('posts/images/switzen-civilization-clash/thumb.jpg',f'posts/images/{SL}/thumb.jpg')
assert 'switzen' not in head
extra='''  .series-kicker{ font-size:12.5px; letter-spacing:.08em; color:var(--ink-faint); font-weight:800; margin:0 0 8px; }
  .photo-block{ margin:22px 0; }
</style></head>'''
desc='<meta name="description" content="샤넬 2,033만원, 에르메스 영업이익률 41%. 값이 오르면 덜 팔린다는 법칙을 거스르는 명품 브랜드의 프리미엄 가격 전략을 실적·연구·실패 사례(버버리)로 분석했다.">'
i=head.rfind('</style></head>'); head=head[:i]+extra+head[i+len('</style></head>'):]
head=head.replace('<meta charset=utf8>','<meta charset=utf8>'+desc,1)
html=head+open(WK + '/site/body.html').read()
open(WK + f'/site/{SL}.html','w',encoding='utf-8').write(html)
for tag in ['div','section','table','ul','ol','p']:
    a=html.count('<'+tag+' ')+html.count('<'+tag+'>'); b=html.count('</'+tag+'>')
    assert a==b,(tag,a,b)
print('ok')
