import subprocess,os
T=open('/home/claude/hub/token').read().strip()
J={'la':[('m1_valley',-118.4490,34.1900,12.2,0,50),('m2_vannuys',-118.4600,34.1950,16.4,0,45),('m3_top',-118.4600,34.1950,17.0,0,0),('m4_interchange',-118.4690,34.1605,15.4,0,50),('m5_cascades',-118.4977,34.3247,15.6,0,45),('m6_wide',-118.40,34.10,9.6,0,0),('m7_pyeongchang',126.9740,37.6110,16.0,0,50),('m8_downtown',-118.2550,34.0500,15.2,30,55),('m9_yard',-118.4720,34.2000,18.2,0,0)],
'me':[('m1_comuna',-75.6217,6.2487,16.4,250,55),('m2_center',-75.5700,6.2470,13.4,270,55),('m3_santodomingo',-75.5420,6.2930,16.2,60,55),('m4_wide',-75.58,6.25,11.4,0,0),('m5_escal',-75.6217,6.2487,17.4,0,0),('m6_ihwa',127.0068,37.5778,17.0,0,50),('m7_sanjavier',-75.6140,6.2570,15.4,0,45)],
'sd':[('m1_center',126.6400,37.3920,14.6,0,50),('m2_wide',126.64,37.39,11.8,0,0),('m3_apts',126.6450,37.3800,16.2,30,50),('m4_11',126.6750,37.3700,13.8,0,45),('m5_24',126.6560,37.3950,15.4,0,50),('m6_yeongjong',126.5600,37.4930,14.2,0,45),('m7_roosevelt',-73.9500,40.7610,14.4,30,50),('m8_park',126.6390,37.3925,16.0,20,55)]}
for k,L in J.items():
    d=f'/home/claude/media/mapbox_{k}6'; os.makedirs(d,exist_ok=True)
    for n,lo,la,z,b,p in L:
        o=f'{d}/{n}.jpg'
        if os.path.exists(o): continue
        u=f'https://api.mapbox.com/styles/v1/mapbox/satellite-v9/static/{lo},{la},{z},{b},{p}/1280x720@2x?access_token={T}&attribution=false&logo=false'
        subprocess.run(['curl','-s','-f','-o',o,u])
print('ok')
