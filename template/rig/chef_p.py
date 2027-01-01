"""Chef P, the mentor, from Cook and Go Home: Trader P's drawing style, with chef whites,
short curly hair, a goatee on the chin and no moustache. Takes over from Trader J.
  python3 template/rig/chef_p.py   ->  template/faces/c_calm.png, c_smug.png, c_happy.png"""
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
F=Path(__file__).resolve().parent.parent/'faces';S=3
def curve(q,k=12):
    o=[];q=[q[0]]+list(q)+[q[-1]]
    for i in range(1,len(q)-2):
        a,b,c,d=map(np.array,q[i-1:i+3])
        for u in np.linspace(0,1,k,endpoint=False): o.append(tuple(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)))
    return o+[q[-2]]
P=lambda q:[(x*S,y*S) for x,y in q]
def line(d,q,c,t): d.line(P(q),fill=c,width=round(t*S),joint='curve');[d.ellipse([x*S-t*S/2,y*S-t*S/2,x*S+t*S/2,y*S+t*S/2],fill=c) for x,y in(q[0],q[-1])]
K=(13,5,3,255);W=(240,235,225,255);SH=(201,196,192,255);HB=(30,17,12,255)
def mask(w,h,q): m=Image.new('L',(w*S,h*S));ImageDraw.Draw(m).polygon(P(q),fill=255);return m
for n in('calm','smug','happy'):
    im=Image.open(F/f'{n}.png').convert('RGBA');w,h=im.size
    # keep the head and neck only
    head=[(w,0),(w,395),(622,395),(616,425),(592,468),(556,508),(534,514),(534,640),(360,640),(360,440),(334,416),(312,414),(292,402),(276,372),(200,360),(200,0)]
    a=np.asarray(im).copy();a[...,3]=np.minimum(a[...,3],np.asarray(mask(w,h,head).resize((w,h),Image.LANCZOS)))
    g=a.astype(int);a[...,3]=np.where((g[...,1]>g[...,0])&(np.mgrid[:h,:w][0]>380),0,a[...,3])            # no green left from the hoodie
    top=curve([(292,330),(272,286),(262,226),(284,160),(340,114),(420,92),(500,92),(556,108),(592,136),(606,164),(602,190)],6)
    c0=np.array([450,300]);rough=[]                                    # small curls along the edge
    for a_,b_ in zip(top[::3],top[3::3]):
        a_,b_=np.array(a_),np.array(b_);v=(a_+b_)/2-c0;rough+=[tuple(a_),tuple((a_+b_)/2+v/np.linalg.norm(v)*7)]
    rough=curve(rough+[top[-1]],6)
    keep=Image.new('L',(w*S,h*S));ImageDraw.Draw(keep).polygon(P(rough+curve([(602,190),(609,224),(613,262),(617,300),(617,340),(612,384),(607,414),(598,440),(582,468),(566,494)])+[(566,h),(0,h),(0,330)]),fill=255)
    a[...,3]=np.minimum(a[...,3],np.asarray(keep.resize((w,h),Image.LANCZOS)));im=Image.fromarray(a)
    A=Image.new('RGBA',(w*S,h*S));d=ImageDraw.Draw(A)
    # neck behind the collar
    d.polygon(P([(350,420),(352,520),(372,640),(530,640),(534,505),(500,512),(432,490),(385,458)]),fill=(74,34,14,255))
    # jacket
    body=curve([(338,512),(290,548),(206,586),(138,640),(100,740),(70,880),(52,1040),(50,1236)])+curve([(838,1236),(836,1040),(812,870),(776,720),(728,628),(660,580),(590,548),(556,520)])+curve([(556,520),(520,600),(470,634),(410,600),(338,512)])
    lay=Image.new('RGBA',A.size);e=ImageDraw.Draw(lay);e.polygon(P(body),fill=W)
    for q in([(50,1236),(52,1040),(70,880),(100,740),(128,700),(112,880),(128,1060),(150,1236)],[(838,1236),(836,1040),(812,870),(780,730),(752,760),(770,900),(748,1060),(736,1236)],
             [(196,820),(222,960),(232,1236),(262,1236),(246,980)],[(690,800),(668,960),(662,1236),(634,1236),(646,980)],[(300,545),(360,620),(420,668),(350,660)],[(600,552),(560,630),(500,672),(590,650)]): e.polygon(P(curve(q)),fill=SH)
    lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay)[...,3],np.asarray(mask(w,h,body)))));A.alpha_composite(lay);d=ImageDraw.Draw(A)
    line(d,body+[body[0]],K,8)
    for q,t in(([(196,820),(222,960),(232,1236)],6),([(690,800),(668,960),(662,1236)],6),([(472,640),(398,700),(352,780),(338,900),(338,1236)],6),([(486,646),(414,708),(368,788),(354,904),(354,1236)],2.5),
               ([(120,900),(150,930),(188,940)],4),([(104,980),(140,1000),(180,996)],4),([(790,890),(756,926),(716,934)],4),([(800,980),(760,1004),(720,1000)],4),([(250,640),(290,668),(324,676)],3.5),([(680,640),(648,664),(612,672)],3.5)): line(d,curve(q),K,t)
    for y in(760,900,1040,1180):
        for x in(398,578): d.ellipse([(x-15)*S,(y-15)*S,(x+15)*S,(y+15)*S],fill=(52,54,62,255),outline=K,width=4*S);d.ellipse([(x-8)*S,(y-10)*S,(x+1)*S,(y-2)*S],fill=(150,154,166,255))
    # stand-up collar, open at the front
    for q in(curve([(326,440),(340,516),(392,590),(468,640)])+curve([(468,640),(482,600),(478,582)])+curve([(478,582),(420,548),(380,500),(360,436)])+[(326,440)],
             curve([(566,490),(556,548),(524,600),(468,640)])+curve([(468,640),(464,604),(478,582)])+curve([(478,582),(516,552),(536,512)])+[(566,490)]): d.polygon(P(q),fill=W);line(d,q,K,7)
    q_=np.random.default_rng(7);hair=np.asarray(im)                    # curl texture on the hair
    for _ in range(700):
        x,y=q_.uniform(270,630),q_.uniform(92,300)
        if not(x>385 and y>205) and all(hair[int(y+k),int(x+l),:3].max()<34 and hair[int(y+k),int(x+l),3]>250 for k,l in((-7,-7),(7,7),(-7,7),(7,-7))):
            t0=q_.uniform(0,360);rr=q_.uniform(4,7);d.arc([(x-rr)*S,(y-rr)*S,(x+rr)*S,(y+rr)*S],t0,t0+200,fill=(58,42,36,255),width=5)
    # goatee on the chin only
    chin=curve([(478,474),(500,470),(526,476),(552,470),(574,466)])+curve([(574,466),(582,484),(570,508),(536,530),(498,526),(474,506),(468,488),(478,474)])
    LIP,LL,LK=(146,80,62,255),(190,114,94,255),(24,10,8,255)
    m=Image.new('L',(w,h));md=ImageDraw.Draw(m);md.polygon(chin,fill=255)
    line(d,curve([(612,384),(607,414),(598,440),(582,468),(566,494)]),K,7)          # clean jaw line
    d.polygon(P(chin),fill=HB);q_=np.random.default_rng(4)
    for _ in range(260):
        x,y=q_.uniform(440,606),q_.uniform(396,528)
        if all(0<=x+i<w and m.getpixel((int(x+i),int(y+j))) for i,j in((-2,-2),(3,7))): line(d,[(x,y),(x+q_.uniform(-1,2),y+q_.uniform(3,6))],(78,50,38,200),1.4)
    if n!='happy':                                                       # paint out the old mouth, then draw fuller lips
        b=np.asarray(im).copy();hole=np.zeros((h,w),np.uint8);cv2.fillPoly(hole,[np.array([(440,402),(470,398),(500,404),(560,404),(582,404),(588,424),(578,452),(556,464),(500,464),(446,440)])],255)
        fx=cv2.inpaint(b[...,:3].copy(),hole,7,cv2.INPAINT_TELEA);sm=cv2.GaussianBlur(fx,(0,0),7);kk=cv2.GaussianBlur(hole,(0,0),4)[...,None]/255.
        b[...,:3]=(fx*(1-kk)+sm*kk).astype('uint8');im=Image.fromarray(b)
        k=-7 if n=='smug' else -1
        t_=curve([(472,431),(498,423),(521,426),(544,421),(580,427+k)]);mi=curve([(472,431),(502,435),(524,434),(552,434),(580,427+k)]);lo=curve([(580,427+k),(556,449),(522,455),(492,449),(472,431)])
        d.polygon(P(t_+mi[::-1]),fill=LIP);d.polygon(P(mi+lo),fill=LL);line(d,mi,LK,4.5);line(d,lo,LK,2.5)
    im.alpha_composite(A.resize((w,h),Image.LANCZOS));im.save(F/f'c_{n}.png')
