import json, math, sys, time, urllib.request, urllib.parse, os
import mapbox_vector_tile
from shapely.geometry import shape, mapping, box, Polygon, MultiPolygon
from shapely.ops import unary_union
TOKEN=open('/home/claude/hub/token').read().strip(); UA='brandongsan-map/1.0 (brandongsan.com)'
def nomi(q, cc=None):
    p=dict(q=q,format='jsonv2',limit=1,polygon_geojson=1)
    if cc: p['countrycodes']=cc
    r=json.load(urllib.request.urlopen(urllib.request.Request('https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode(p),headers={'User-Agent':UA}),timeout=60)); time.sleep(1.5)
    return shape(r[0]['geojson']).buffer(0), r[0]
def t2ll(x,y,z): n=2**z; lon=x/n*360-180; lat=math.degrees(math.atan(math.sinh(math.pi*(1-2*y/n)))); return lon,lat
def ll2t(lon,lat,z): n=2**z; x=int((lon+180)/360*n); y=int((1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n); return x,y
def water(b, z):
    x0,y1=ll2t(b[0],b[1],z); x1,y0=ll2t(b[2],b[3],z); polys=[]
    print('tiles',(x1-x0+1)*(y1-y0+1))
    for x in range(x0,x1+1):
        for y in range(y0,y1+1):
            url=f'https://api.mapbox.com/v4/mapbox.mapbox-streets-v8/{z}/{x}/{y}.vector.pbf?access_token={TOKEN}'
            d=urllib.request.urlopen(url,timeout=60).read()
            import gzip
            if d[:2]==b"\x1f\x8b": d=gzip.decompress(d)
            t=mapbox_vector_tile.decode(d)
            if 'water' not in t: continue
            ext=t['water'].get('extent',4096); lo0,la1=t2ll(x,y,z); lo1,la0=t2ll(x+1,y+1,z)
            for f in t['water']['features']:
                g=f['geometry']
                def cv(c): return [(lo0+(px/ext)*(lo1-lo0), la0+(py/ext)*(la1-la0)) for px,py in c]
                if g['type']=='Polygon': polys.append(Polygon(cv(g['coordinates'][0]),[cv(h) for h in g['coordinates'][1:]]).buffer(0))
                elif g['type']=='MultiPolygon':
                    for pg in g['coordinates']: polys.append(Polygon(cv(pg[0]),[cv(h) for h in pg[1:]]).buffer(0))
    return unary_union(polys) if polys else Polygon()
