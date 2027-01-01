from PIL import Image
T={'71':('rent',.188,(.438,.528)),'86':('jongbu',.188,(.5155,.669)),'85':('multi',.188,(.2395,.5305)),'144':('marry',.188,(.4445,.583)),'173':('baby',.190,(.477,.628)),'177':('pension',.188,(.333,.620)),'179':('leave',.190,(.5485,.653)),'320':('rest',.188,(.526,.697))}
for p,(n,t,(a,b)) in T.items():
    im=Image.open(f'pv/b{p}.png').convert('RGB'); W,H=im.size
    ps=[im.crop((int(W*.105),int(H*.07),int(W*.895),int(H*t))),im.crop((int(W*.105),int(H*a),int(W*.895),int(H*b)))]
    o=Image.new('RGB',(ps[0].width,sum(x.height for x in ps)+50),'white'); o.paste(ps[0],(0,0)); o.paste(ps[1],(0,ps[0].height+30)); o.save(f'img/book-{n}.jpg',quality=92)
im=Image.open('pv/p-001.jpg'); 
