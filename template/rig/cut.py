import cv2,numpy as np
m=cv2.imread('/home/claude/90ptrader-media/template/art/p9.jpg')
X0,Y0,X1,Y1=200,40,784,864;c=m[Y0:Y1,X0:X1];h,w=c.shape[:2]
# rough outline traced by eye, crop coords
P=np.array([(155,125),(165,85),(200,52),(250,36),(310,33),(360,42),(408,60),(438,95),(440,140),(420,172),(414,215),(408,265),(405,290),(432,300),(445,345),(445,370),(488,390),(510,430),(530,500),(556,590),(566,640),(540,685),(480,715),(445,740),(448,790),(446,824),(136,824),(138,790),(132,738),(90,715),(45,670),(28,625),(35,570),(60,490),(80,420),(105,385),(142,372),(140,345),(155,300),(190,280),(183,235),(190,205),(162,170)])
M=np.full((h,w),cv2.GC_BGD,np.uint8);cv2.fillPoly(M,[P],cv2.GC_PR_FGD)
f=np.zeros((h,w),np.uint8);cv2.fillPoly(f,[P],255)
inn=cv2.erode(f,np.ones((3,3),np.uint8),iterations=9);out=cv2.dilate(f,np.ones((3,3),np.uint8),iterations=7)
M[(out>0)&(f==0)]=cv2.GC_PR_BGD;M[inn>0]=cv2.GC_FGD
up=np.clip((c/255.)**.55*255,0,255).astype(np.uint8)
cv2.grabCut(up,M,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
a=np.where((M==1)|(M==3),255,0).astype(np.uint8)
n,l,s,_=cv2.connectedComponentsWithStats(a);a=np.where(l==1+s[1:,4].argmax(),255,0).astype(np.uint8)
cs,_=cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);a[:]=0;cv2.drawContours(a,cs,-1,255,-1)
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13));a=cv2.morphologyEx(cv2.morphologyEx(a,cv2.MORPH_OPEN,k),cv2.MORPH_CLOSE,k)
S=3;C=cv2.resize(c,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);A=cv2.resize(a,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);A=cv2.GaussianBlur(A,(0,0),5);A=np.clip((A.astype(float)-118)*12,0,255).astype(np.uint8)
C=cv2.bilateralFilter(C,7,18,5)
cv2.imwrite('man.png',np.dstack([C,A]));bg=np.zeros_like(C);bg[:]=(200,90,200);al=A[...,None]/255.
cv2.imwrite('chk.png',cv2.resize((C*al+bg*(1-al)).astype(np.uint8),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
# erase features. face coords F -> man.png coords: ((F/4)+(350-200, 60-40))*3
T=lambda p:[(int((x/4+150)*S),int((y/4+20)*S)) for x,y in p]
K=np.zeros(C.shape[:2],np.uint8)
for poly in ([(480,690),(500,620),(570,540),(700,525),(800,535),(800,600),(790,680),(775,860),(690,885),(590,870),(520,820),(505,740)],
             [(875,535),(985,535),(1012,590),(1003,660),(1003,790),(985,850),(930,858),(888,835),(850,770),(850,660),(880,625)],
             [(575,1000),(640,985),(700,1025),(780,1040),(900,1035),(945,1015),(975,1030),(955,1080),(900,1115),(905,1160),(760,1165),(740,1110),(660,1085),(590,1050)],
             [(825,1005),(875,1005),(875,1045),(825,1045)]): cv2.fillPoly(K,[np.array(T(poly))],255)
B=cv2.inpaint(C,K,9,cv2.INPAINT_TELEA);bl=cv2.GaussianBlur(B,(0,0),16);kk=cv2.GaussianBlur(K,(0,0),5)[...,None]/255.
B=(B*(1-kk)+bl*kk).astype(np.uint8);cv2.imwrite('blank.png',np.dstack([B,A]))
x,y=T([(0,0)])[0];cv2.imwrite('chk2.png',B[y:y+900,x:x+900]);print(C.shape)
