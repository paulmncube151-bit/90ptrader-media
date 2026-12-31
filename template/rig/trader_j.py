"""Trader J, the mentor: Trader P's drawing style, with a blue hoodie, close-cut hair and a short beard
(the author's choices, 31 December 2026).
  python3 template/rig/trader_j.py   ->  template/faces/j_calm.png, j_smug.png, j_happy.png"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
F=Path(__file__).resolve().parent.parent/'faces';S=3
def curve(q,k=12):
    o=[];q=[q[0]]+list(q)+[q[-1]]
    for i in range(1,len(q)-2):
        a,b,c,d=map(np.array,q[i-1:i+3])
        for u in np.linspace(0,1,k,endpoint=False): o.append(tuple(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)))
    return o+[q[-2]]
P=lambda q:[(x*S,y*S) for x,y in q]
def line(d,q,c,t): d.line(P(q),fill=c,width=round(t*S),joint='curve');[d.ellipse([x*S-t*S/2,y*S-t*S/2,x*S+t*S/2,y*S+t*S/2],fill=c) for x,y in(q[0],q[-1])]
for n in('calm','smug','happy'):
    im=Image.open(F/f'{n}.png').convert('RGBA');w,h=im.size;a=np.asarray(im).astype(float);r,g,b,al=[a[...,i].copy() for i in range(4)];Y,X=np.mgrid[:h,:w]
    m=np.clip((g-np.maximum(r,b))/14,0,1)*(Y>395);a[...,0]=r*(1-m)+g*.42*m;a[...,1]=g*(1-m)+g*.82*m;a[...,2]=b*(1-m)+np.minimum(255,g*2.1)*m   # hoodie
    rim=(r>70)&(g>90)&(b<80)&(Y>395);a[rim]=np.stack([g*.55,g*.9,np.minimum(255,g*1.35),al],-1)[rim]
    # close-cut hair: trim the curls to the skull
    top=Image.new('L',(w*S,h*S));ImageDraw.Draw(top).polygon(P(curve([(292,330),(268,290),(258,225),(282,156),(346,108),(440,86),(536,92),(604,126),(634,172),(626,222),(616,262)]))+P([(w,262),(w,h),(0,h),(0,330)]),fill=255)
    a[...,3]=np.minimum(al,np.asarray(top.resize((w,h),Image.LANCZOS)));im=Image.fromarray(a.clip(0,255).astype('uint8'))
    A=Image.new('RGBA',(w*S,h*S));d=ImageDraw.Draw(A);HB=(33,19,13,255)
    out=curve([(357,300),(352,372),(357,420),(385,459),(432,491),(500,513),(552,506),(590,460),(609,432),(613,412)])
    inn=curve([(613,412),(600,405),(570,401),(538,404),(508,401),(474,400),(450,403),(436,420),(412,414),(392,384),(382,340),(377,300)])
    d.polygon(P(out+inn),fill=HB);line(d,out[10:-6],(12,8,8,255),4)
    inside=Image.new('L',(w,h));ImageDraw.Draw(inside).polygon(out+inn,fill=255);q=np.random.default_rng(5)
    for _ in range(420):                                               # short hairs
        x,y=q.uniform(350,612),q.uniform(300,512)
        if all(0<=x+i<w and inside.getpixel((int(x+i),int(y+j))) for i,j in((-3,-3),(5,9))): d.line(P([(x,y),(x+q.uniform(-1,3),y+q.uniform(4,7))]),fill=(84,54,40,170),width=round(1.5*S))
    LIP,LL,LK=(150,82,62,255),(192,116,94,255),(24,10,8,255)
    if n=='happy':
        q=curve([(464,419),(520,429),(586,418)])+curve([(586,418),(572,460),(528,479),(484,460),(464,419)]);d.polygon(P(q),fill=(92,24,26,255));d.polygon(P(curve([(470,423),(520,432),(580,422)])+curve([(576,437),(522,448),(476,438)])),fill=(248,238,214,255));d.pieslice([498*S,450*S,554*S,492*S],180,360,fill=(206,84,78,255));line(d,q+[q[0]],LK,6)
    else:
        k=-7 if n=='smug' else -2
        top_=curve([(470,429),(498,420),(521,424),(544,419),(578,426+k)]);mid=curve([(470,429),(502,433),(524,432),(552,432),(578,426+k)]);low=curve([(578,426+k),(555,449),(522,455),(490,448),(470,429)])
        d.polygon(P(top_+mid[::-1]),fill=LIP);d.polygon(P(mid+low),fill=LL);line(d,mid,LK,5);line(d,low,LK,2.5);line(d,[(509,445),(538,445)],(220,150,128,255),4)
    im.alpha_composite(A.resize((w,h),Image.LANCZOS));im.save(F/f'j_{n}.png')
