from prep import *
seoul=json.load(open('/home/claude/brond/scripts/dosi/ep2-chongqing/geo.json'))['seoul']
C={
 'la':dict(ep='ep31b-losangeles',q=None,bb=(-118.75,33.68,-118.10,34.38),z=10,P=dict(la=(-118.2550,34.0500),valley=(-118.4600,34.1950),interchange=(-118.4690,34.1605),cascades=(-118.4977,34.3247),pyeongchang=(126.9740,37.6110))),
 'me':dict(ep='ep32b-medellin',q=None,bb=(-75.66,6.19,-75.52,6.32),z=13,P=dict(medellin=(-75.5700,6.2470),comuna=(-75.6217,6.2487),santodomingo=(-75.5420,6.2930),sanjavier=(-75.6140,6.2570),ihwa=(127.0068,37.5778))),
 'sd':dict(ep='ep33b-songdo',q=None,bb=(126.50,37.30,126.76,37.50),z=12,P=dict(songdo=(126.6400,37.3920),park=(126.6390,37.3925),apts=(126.6560,37.3950),eleven=(126.6750,37.3700),yeongjong=(126.5600,37.4930),roosevelt=(-73.9500,40.7610))),
}
for k in sys.argv[1:]:
    c=C[k]; out=dict(seoul=seoul, places={n:dict(lon=a,lat=b) for n,(a,b) in c['P'].items()}); out['places']['icn']=dict(lon=126.44,lat=37.46)
    w=water(c['bb'],c['z']); land=box(*c['bb']).difference(w).buffer(0); out['land_city']=mapping(land.simplify(0.0002))
    if c['q']: city,r=nomi(*c['q']); db=city.intersection(land).buffer(0)
    else: db=land
    if db.geom_type=='MultiPolygon': db=max(db.geoms,key=lambda p:p.area)
    out['db']=mapping(db.simplify(0.0003))
    d=f"/home/claude/brond/scripts/dosi/{c['ep']}"; os.makedirs(d,exist_ok=True)
    json.dump(out,open(d+'/geo.json','w')); print(k,'ok',os.path.getsize(d+'/geo.json'))
