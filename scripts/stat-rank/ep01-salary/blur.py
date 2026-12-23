import cv2,glob,numpy as np
prev=[]; miss=0
for p in sorted(glob.glob('/tmp/broll/fr_dusk/*.jpg'))[:130]:
    im=cv2.imread(p); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); m=cv2.inRange(h,(14,85,75),(36,255,255)); m[:1180]=0; m[1560:]=0; m[:,560:]=0
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,15),np.uint8)); B=[]
    for c in cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]:
        x,y,w,hh=cv2.boundingRect(c)
        ok=(y>1360 and 12<w<150 and hh>9 and w/hh>.7) or (1195<y<=1360 and 16<w<62 and 1.5<w/hh<6 and h[y:y+hh,x:x+w,1].mean()>105)
        if ok: B.append((x,y,w,hh))
    for x,y,w,hh in B+prev:
        a=10; r=im[max(0,y-a):y+hh+a,max(0,x-a):x+w+a]; r[:]=cv2.GaussianBlur(cv2.GaussianBlur(r,(0,0),14),(0,0),10)
    miss+=not B; prev=B; cv2.imwrite(p,im,[1,94])
print('검출 못 한 프레임',miss)
o=[cv2.imread(f'/tmp/broll/fr_dusk/{i:04d}.jpg')[1150:1550,0:720] for i in (10,30,50,70,90,110)]
cv2.imwrite('/tmp/pl.jpg',cv2.vconcat([cv2.hconcat(o[:3]),cv2.hconcat(o[3:])]))
