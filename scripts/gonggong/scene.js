// 3D 지도 쇼츠·카드뉴스 엔진 예시(2차 공공기관 이전, 2026-12-23). 순서: narr.py → br.py/rend.py(프레임) → audio.py → ffmpeg, stills.py·stills2.py → cards.py. 지도 토큰·사진·영상 원본은 저장소에 넣지 않는다.
const G='#C8A45C',INK='#F4F1EA',BG='#05070b';
function mkMap(T){mapboxgl.accessToken=T;
 const dem={type:'raster-dem',url:'mapbox://mapbox.mapbox-terrain-dem-v1',tileSize:512,maxzoom:14};
 const rw=(a,b,c)=>['interpolate',['exponential',1.5],['zoom'],6,a*.12,10,a,14,b,17,c];
 const main=['match',['get','class'],['motorway','trunk'],true,false],mid=['match',['get','class'],['primary','secondary'],true,false],sm=['match',['get','class'],['tertiary','street','street_limited'],true,false];
 const rd=(id,f,col,w,bl,op,mz)=>({id,type:'line',source:'st','source-layer':'road',minzoom:mz||5,filter:f,layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':col,'line-width':w,'line-blur':bl,'line-opacity':op,'line-emissive-strength':1}});
 const map=window.map=new mapboxgl.Map({container:'m',preserveDrawingBuffer:true,fadeDuration:0,interactive:false,antialias:true,center:[127.8,36.2],zoom:5.6,projection:'mercator',maxPitch:80,
 style:{version:8,transition:{duration:0,delay:0},sources:{
  sat:{type:'raster',tiles:['https://api.mapbox.com/styles/v1/mapbox/satellite-v9/tiles/512/{z}/{x}/{y}@2x?access_token='+T],tileSize:512,maxzoom:17},
  st:{type:'vector',url:'mapbox://mapbox.mapbox-streets-v8'},dem,reg:{type:'geojson',data:'/geo/reg.json'},pil:{type:'geojson',data:'/geo/pil.json'}},
  terrain:{source:'dem',exaggeration:1.6},
  fog:{color:'#0b1220','high-color':'#0a1730','horizon-blend':.12,'space-color':'#02040a','star-intensity':.55},
  lights:[{id:'a',type:'ambient',properties:{color:'#9fb4e0',intensity:.42}},{id:'d',type:'directional',properties:{color:'#ffd9a0',intensity:.55,direction:[300,45],'cast-shadows':false}}],
  layers:[{id:'bg',type:'background',paint:{'background-color':BG}},
  {id:'sat',type:'raster',source:'sat',paint:{'raster-saturation':-.62,'raster-brightness-max':['interpolate',['linear'],['zoom'],7,.62,12,.5],'raster-contrast':.22,'raster-hue-rotate':18,'raster-fade-duration':0,'raster-emissive-strength':.55}},
  {id:'water',type:'fill',source:'st','source-layer':'water',paint:{'fill-color':'#071326','fill-opacity':['interpolate',['linear'],['zoom'],7,.35,11,.82],'fill-emissive-strength':.8}},
  rd('g1',main,'#ffae3d',rw(5,16,60),rw(5,14,46),.5),rd('g2',mid,'#ff9a2e',rw(3,11,40),rw(3,10,32),.36,10),
  rd('r3',sm,'#d99a4a',rw(.2,1.1,5),.4,.55,12.5),rd('r2',mid,'#ffc777',rw(.6,2.2,9),.6,.85,9),rd('r1',main,'#ffe2ae',rw(.9,3,13),.6,.95),
  {id:'cap',type:'fill',source:'reg',filter:['==',['get','name'],'수도권'],paint:{'fill-color':'#8fb7ff','fill-opacity':0,'fill-emissive-strength':1}},
  {id:'rf',type:'fill',source:'reg',filter:['>',['get','n'],0],paint:{'fill-color':['interpolate',['linear'],['get','n'],1,'#5b4a2a',12,'#a37c36',27,'#ffc65a'],'fill-opacity':0,'fill-emissive-strength':1}},
  {id:'rl0',type:'line',source:'reg',paint:{'line-color':'#ffbf5e','line-width':7,'line-blur':7,'line-opacity':0,'line-emissive-strength':1}},
  {id:'rl',type:'line',source:'reg',paint:{'line-color':'#ffdf9f','line-width':1.3,'line-opacity':0,'line-emissive-strength':1}},
  {id:'bar',type:'fill-extrusion',source:'pil',paint:{'fill-extrusion-color':['interpolate',['linear'],['get','n'],1,'#9c7c42',12,'#d9ab55',27,'#ffd98c'],'fill-extrusion-height':0,'fill-extrusion-opacity':0,'fill-extrusion-emissive-strength':.62,'fill-extrusion-vertical-gradient':true}},
  {id:'bd',type:'fill-extrusion',source:'st','source-layer':'building',minzoom:12.5,filter:['!=',['get','type'],'building:part'],paint:{'fill-extrusion-color':['interpolate',['linear'],['get','height'],0,'#2a3348',25,'#56607a',60,'#b9955a',120,'#ffd794'],'fill-extrusion-height':['get','height'],'fill-extrusion-base':['get','min_height'],'fill-extrusion-opacity':.96,'fill-extrusion-emissive-strength':.22}}
  ]}});
 map.on('error',e=>console.log('err',e.error&&(e.error.message+' '+(e.error.url||'')).slice(0,140)));
 return new Promise(r=>{map.once('idle',()=>r(1));setTimeout(()=>r(0),90000)})}
function cam(c){map.jumpTo({center:[c[0],c[1]],zoom:c[2],pitch:c[3],bearing:c[4]})}
function idle(ms){return new Promise(r=>{let d=0,n=0;const f=()=>{if(d)return;n++;if(map.areTilesLoaded()&&n>=1){d=1;map.off('render',f);r(1)}else map.triggerRepaint()};map.on('render',f);map.triggerRepaint();setTimeout(()=>{if(!d){d=1;map.off('render',f);r(0)}},ms||25000)})}

const NAT=[127.75,35.95,6.22,30,0], NAT0=[127.75,35.7,6.18,46,-8], SJ=[127.2640,36.5030,15.0,64,24], SE=[126.9809,37.5613,15.25,66,-26];
const REG={"세종": [127.24, 36.62, 27], "대전": [127.42, 36.3, 19], "강원": [128.25, 37.75, 18], "충북": [127.85, 36.85, 16], "전남광주": [126.92, 35.02, 16], "전북": [127.12, 35.73, 15], "부산": [129.04, 35.17, 14], "충남": [126.72, 36.48, 12], "경북": [128.72, 36.45, 12], "울산": [129.24, 35.57, 12], "대구": [128.57, 35.83, 8], "경남": [128.22, 35.3, 6], "제주": [126.55, 33.38, 1]};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),eo=x=>1-Math.pow(1-cl(x),3),eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},ss=x=>{x=cl(x);return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;
function flyc(a,b,e){const dz=b[2]-a[2];let w=e;if(Math.abs(dz)>.5)w=(1-Math.pow(2,-dz*e))/(1-Math.pow(2,-dz));return[mix(a[0],b[0],w),mix(a[1],b[1],w),mix(a[2],b[2],e),mix(a[3],b[3],ss(e)),mix(a[4],b[4],ss(e))]}
const O=()=>document.getElementById('o').getContext('2d',{willReadFrequently:true}),IM={};
async function loadIm(k,u){const i=new Image();i.src=u;await i.decode();IM[k]=i}
function P(c,s,x,y,z,o={}){c.save();c.globalAlpha*=o.a??1;c.font=`${o.w||800} ${z}px P`;c.textAlign=o.al||'center';c.textBaseline='middle';if(o.ls)c.letterSpacing=o.ls+'px';if(o.sh!==0){c.shadowColor='rgba(0,0,0,.75)';c.shadowBlur=o.sh||22;c.shadowOffsetY=3}c.fillStyle=o.c||INK;c.fillText(s,x,y);const w=c.measureText(s).width;c.restore();return w}
function rr(c,x,y,w,h,r,f,st){c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill()}if(st){c.strokeStyle=st;c.lineWidth=2;c.stroke()}}
function cover(c,im,sc,px,py,W=1080,H=1920){const iw=im.width,ih=im.height,s=Math.max(W/iw,H/ih)*sc,w=iw*s,h=ih*s;c.drawImage(im,(W-w)*px,(H-h)*py,w,h)}
function shade(c,top=.75,bot=.85){let g=c.createLinearGradient(0,0,0,760);g.addColorStop(0,`rgba(3,5,9,${top})`);g.addColorStop(1,'rgba(3,5,9,0)');c.fillStyle=g;c.fillRect(0,0,1080,760);g=c.createLinearGradient(0,1000,0,1920);g.addColorStop(0,'rgba(3,5,9,0)');g.addColorStop(.55,`rgba(3,5,9,${bot*.8})`);g.addColorStop(1,`rgba(3,5,9,${bot})`);c.fillStyle=g;c.fillRect(0,1000,1080,920)}
const TC=document.createElement('canvas');TC.width=1080;TC.height=1920;const TX=TC.getContext('2d',{willReadFrequently:true});function mapTo(c){TX.globalCompositeOperation='copy';TX.drawImage(map.getCanvas(),0,0,1080,1920);c.drawImage(TC,0,0);c.save();c.globalCompositeOperation='lighter';c.globalAlpha=.34;c.drawImage(TC,0,0);c.restore()}
const MC='© Mapbox © OpenStreetMap © Maxar';
function credit(c,s){P(c,s,1040,1884,20,{w:500,al:'right',c:'rgba(244,241,234,.62)',sh:8})}
function chrome(c){P(c,'브',52,92,40,{w:900,al:'left',sh:12});P(c,'동산',93,92,40,{w:500,al:'left',sh:12});P(c,'2차 공공기관 이전',1028,92,28,{w:700,al:'right',c:'#E6CB95',sh:12})}
function sub(c,s,a=1){if(!s)return;c.save();c.font='800 50px P';const L=s.split('|');L.forEach((l,i)=>{const w=c.measureText(l).width+56,y=1500+i*76;c.globalAlpha=a*.72;rr(c,540-w/2,y-36,w,72,14,'#05070b');c.globalAlpha=a;P(c,l,540,y+2,50,{sh:0})});c.restore()}
function head(c,rank,name,n,t,extra){const a=eo(t/.45);c.save();c.globalAlpha=a;const dy=(1-a)*40;if(rank){c.font='800 34px P';const w=c.measureText(rank).width+44;rr(c,64,196+dy,w,60,30,G);P(c,rank,64+w/2,227+dy,34,{c:'#14100a',sh:0})}
 P(c,name,60,338+dy,132,{w:900,al:'left'});c.font='900 132px P';const nw=c.measureText(name).width;const k=Math.round(n*eo(t/.8));c.font='900 190px P';P(c,String(k),1020-74,322+dy,196,{w:900,al:'right',c:'#FFD27A'});P(c,'곳',1020,362+dy,64,{w:800,al:'right'});
 c.fillStyle=G;c.fillRect(64,428+dy,952*eo((t-.15)/.6),4);if(extra)P(c,extra,64,474+dy,34,{w:500,al:'left',c:'#d9d5cb'});c.restore()}
function chips(c,L,y,t,st=.16){L.forEach((s,i)=>{const e=eo((t-i*st)/.4);if(e<=0)return;const big=s[1];c.save();c.globalAlpha=e;c.font=`800 ${big?50:42}px P`;const h=big?98:82,yy=y+L.slice(0,i).reduce((a,q)=>a+(q[1]?114:96),0),w=c.measureText(s[0]).width+92,x=64-(1-e)*90;rr(c,x,yy,w,h,16,big?'rgba(200,164,92,.96)':'rgba(8,11,18,.80)',big?null:'rgba(200,164,92,.55)');c.fillStyle=big?'#14100a':G;c.beginPath();c.arc(x+34,yy+h/2,8,0,7);c.fill();P(c,s[0],x+58,yy+h/2+2,big?50:42,{al:'left',c:big?'#14100a':INK,sh:0});c.restore()})}
function regs(o){map.setPaintProperty('cap','fill-opacity',o.cap||0);map.setPaintProperty('rf','fill-opacity',o.hl?['case',['==',['get','name'],o.hl],o.hv??.4,o.rf||0]:(o.rf||0));map.setPaintProperty('rl','line-opacity',o.rl||0);map.setPaintProperty('rl0','line-opacity',(o.rl||0)*.6);
 map.setFilter('bar',o.only?['==',['get','name'],o.only]:null);map.setPaintProperty('bar','fill-extrusion-opacity',o.bar?0.93:0);if(o.bar)map.setPaintProperty('bar','fill-extrusion-height',o.only?['case',['==',['get','name'],o.only],['*',['get','n'],o.H],0]:(o.hs?['match',['get','name'],...Object.entries(o.hs).flat(),0]:['*',['get','n'],o.H]))}
function pj(l,a){const p=map.project([l[0],l[1]],a||0);return[p.x*2,p.y*2]}
function arcs(c,t){const s=pj([126.98,37.55]);const K=Object.keys(REG);K.forEach((k,i)=>{const e=eo((t-i*.07)/.9);if(e<=0)return;const d=pj(REG[k]);const dx=d[0]-s[0],dy=d[1]-s[1],L=Math.hypot(dx,dy),cx=(s[0]+d[0])/2+(dx>0?1:-1)*L*.10,cy=(s[1]+d[1])/2-L*.42;const B=u=>[(1-u)*(1-u)*s[0]+2*u*(1-u)*cx+u*u*d[0],(1-u)*(1-u)*s[1]+2*u*(1-u)*cy+u*u*d[1]];
 for(const[w,col]of[[15,'rgba(255,170,50,.16)'],[7,'rgba(255,190,90,.35)'],[2.6,'#fff0cf']]){c.beginPath();for(let u=0;u<=e+.001;u+=.02){const p=B(Math.min(u,e));u?c.lineTo(...p):c.moveTo(...p)}c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.stroke()}
 const h=B(e);c.save();c.shadowColor='#ffcf7a';c.shadowBlur=30;c.fillStyle='#fff';c.beginPath();c.arc(h[0],h[1],e<1?8:5,0,7);c.fill();c.restore();
 const f=cl((t-i*.07-.75)/.3);if(f>0){const r=(t-i*.07-.75)*60%70;c.strokeStyle=`rgba(255,210,122,${.7*(1-r/70)*f})`;c.lineWidth=3;c.beginPath();c.arc(d[0],d[1],8+r,0,7);c.stroke()}});
 c.save();c.shadowColor='#8fb7ff';c.shadowBlur=40;c.fillStyle='#dbe7ff';c.beginPath();c.arc(s[0],s[1],13,0,7);c.fill();c.restore()}
const OFF={울산:[34,-6],부산:[-26,10],전북:[-6,4],전남광주:[-14,6],세종:[-14,0],대전:[14,0]};
function barLab(c,H,hs,t,show){if(show)c.globalAlpha=1;const E=Object.entries(REG).map(([k,v])=>({k,v,h:hs?hs[k]:v[2]*H})).sort((a,b)=>b.v[1]-a.v[1]);E.forEach(({k,v,h})=>{const p=pj(v,h),n=Math.round(h/H);if(h<H*.4)return;const o=OFF[k]||[0,0],x=p[0]+o[0],y=p[1]+o[1]-44;if(y<372)return;c.save();if(show&&k!==show)c.globalAlpha=.0;c.font='900 46px P';P(c,String(n),x,y-(k===show?50:26),k===show?96:50,{w:900,c:k===show?'#fff':'#FFE3AE',sh:16});P(c,k,x,y+14,k===show?46:28,{w:800,sh:14});c.restore()})}
