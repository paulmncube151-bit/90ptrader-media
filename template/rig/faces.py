import base64,sys,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
K='#0d0503';W='#dcbb93';SK='#57290f'
def eye(cx,cy,rx,ry,px=0,py=0,pr=44,lid=0,tilt=0,low=0,i=[0]):
    i[0]+=1;n=i[0]
    s=f'<clipPath id=e{n}><ellipse cx={cx} cy={cy} rx={rx} ry={ry} /></clipPath><g clip-path=url(#e{n})><rect x={cx-rx} y={cy-ry} width={2*rx} height={2*ry} fill={W} /><ellipse cx={cx+px} cy={cy+py} rx={pr*.92} ry={pr} fill={K} /><circle cx={cx+px+pr*.1} cy={cy+py-pr*.42} r={max(7,pr*.24)} fill=#fff />'
    if lid: # upper lid drops, with tilt
        y=cy-ry+2*ry*lid;s+=f'<path d="M{cx-rx-20} {cy-ry-60}H{cx+rx+20}V{y+tilt}L{cx-rx-20} {y-tilt}Z" fill="{SK}" stroke="{K}" stroke-width=13 />'
    if low: y=cy+ry-2*ry*low;s+=f'<path d="M{cx-rx-20} {cy+ry+40}H{cx+rx+20}V{y}Q{cx} {y-16} {cx-rx-20} {y}Z" fill="{SK}" stroke="{K}" stroke-width=8 />'
    return s+f'</g><ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill=none stroke="{K}" stroke-width=10 />'
p=lambda d,w=11,f='none',c=K:f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap=round stroke-linejoin=round />'
def brow(a,b):  # thick tapered brows: a,b = (x1,y1,x2,y2,bulge)
    o=''
    for (x1,y1,x2,y2,q),t in((a,60),(b,54)):
        mx=(x1+x2)/2;my=(y1+y2)/2-q;o+=p(f'M{x1} {y1}Q{mx} {my-t/2} {x2} {y2-t/2+6}L{x2} {y2+t/2-6}Q{mx} {my+t/2+4} {x1} {y1}Z',12,K)
    return o
def bR(xi,yi,xo,yo,q): return f'M{xi} {yi}'
def sweat(x,y,s=1): return f'<path transform="translate({x} {y}) scale({s})" d="M0 -46Q34 4 26 26A28 28 0 0 1 -26 26Q-34 4 0 -46Z" fill=#8fd3ff stroke="{K}" stroke-width=7 /><path transform="translate({x} {y}) scale({s})" d="M-10 14Q-8 28 4 32" stroke=#fff stroke-width=6 fill=none stroke-linecap=round />'
F={
'panic':brow((500,590,770,520,34),(1012,560,905,515,20))+eye(638,775,112,100,14,6,22)+eye(938,780,74,92,6,6,20)+p('M585 905Q640 925 700 903',6)+
  p('M640 1050Q700 985 780 1010Q870 985 925 1040Q950 1130 880 1168Q780 1195 680 1165Q620 1125 640 1050Z',12,'#3a0a08')+p('M662 1048Q710 1008 780 1030Q865 1008 908 1045L898 1072Q780 1062 668 1078Z',6,W)+p('M715 1152Q780 1120 860 1150Q780 1180 715 1152Z',4,'#a83a30')+sweat(455,560,1.15)+sweat(560,470,.8)+sweat(985,985,.7),
'angry':brow((500,585,790,690,-4),(1015,600,888,692,-4))+eye(645,790,98,66,26,6,36,.30,26,.12)+eye(940,792,66,60,-6,6,32,.30,-22,.12)+p('M808 640Q820 670 812 700',7)+p('M868 640Q858 670 864 700',7)+
  p('M625 1090Q640 1030 780 1022Q900 1022 940 1066Q945 1120 900 1130Q780 1120 660 1142Q625 1130 625 1090Z',12,W)+p('M632 1090Q780 1064 942 1088',7)+''.join(p(f'M{x} {1034 if x>680 else 1046}L{x} 1126',6) for x in(690,750,810,870)),
'smug':brow((500,690,775,660,30),(1012,560,900,560,34))+eye(640,785,102,72,40,8,42,.42,-4)+eye(940,785,68,66,20,8,38,.40,2)+
  p('M620 1075Q760 1125 885 1070Q925 1050 948 1018',13)+p('M930 1000Q955 1008 964 1032',9)+p('M765 1135Q820 1145 870 1128',7),
'happy':brow((505,615,775,560,40),(1012,585,900,550,24))+p('M535 815Q635 690 742 812',18)+p('M880 812Q940 700 1000 808',17)+
  p('M605 1000Q770 1060 948 985Q955 1110 850 1160Q700 1190 630 1080Q610 1040 605 1000Z',12,'#3a0a08')+p('M618 1012Q770 1064 940 998L934 1040Q780 1098 632 1062Z',6,W)+p('M700 1150Q770 1100 860 1140Q780 1172 700 1150Z',4,'#a83a30')+p('M585 985Q600 1000 622 1000',9),
'gutted':brow((500,650,775,570,10),(1015,620,900,568,6))+eye(640,790,100,70,10,20,40,.36,-16)+eye(940,792,68,64,4,20,36,.36,14)+p('M560 880Q640 905 710 878',6)+p('M905 880Q940 892 975 876',6)+
  p('M660 1115Q780 1025 915 1095',13)+p('M770 1150Q815 1138 855 1150',7),
'greedy':brow((505,610,775,545,44),(1012,580,900,540,26))+''.join(f'<ellipse cx={x} cy=780 rx={r} ry=88 fill=#2BD576 stroke="{K}" stroke-width=11 /><text x={x} y=832 font-family=AN font-size=146 text-anchor=middle fill="{K}" textLength={r*1.05} lengthAdjust=spacingAndGlyphs>£</text>' for x,r in((638,100),(938,68)))+
  p('M605 1010Q770 1060 948 995Q940 1100 850 1132Q700 1150 632 1075Q610 1040 605 1010Z',12,W)+p('M622 1052Q780 1092 938 1040',6)+''.join(p(f'M{x} {1030+abs(x-770)*-.02}L{x} {1130}',5) for x in(700,770,840)),
'asleep':brow((505,655,775,625,34),(1012,625,900,612,20))+p('M540 790Q640 855 742 795',15)+p('M880 795Q940 845 1000 790',14)+f'<ellipse cx=800 cy=1075 rx=48 ry=42 fill=#3a0a08 stroke="{K}" stroke-width=11 />'+
  ''.join(f'<text x={x} y={y} font-family=AN font-size={s} fill=#F6EFDD stroke="{K}" stroke-width=14 paint-order=stroke>Z</text>' for x,y,s in((1035,520,110),(1110,380,150))),
}
b=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
fix=f'<g filter=url(#s)><path d="M880 540L1000 545L1010 600L1003 700L1000 850L930 868L870 780L862 620Z" fill=#592a10 /></g>'+p('M988 480Q1012 540 1020 590Q1016 650 1009 700Q1003 770 1012 815',11,'none','#a65b2b')+p('M1004 482Q1034 560 1034 610Q1030 680 1022 740Q1020 790 1026 822',15)
out=Path('faces');out.mkdir(exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path=shutil.which('google-chrome') or None);pg=br.new_page(viewport=dict(width=1168,height=1648))
    for n in ['calm']+list(F):
        g='' if n=='calm' else fix+F[n]
        # 2x of the source art; face coords are 4x of (350,60), crop starts at (200,40)
        pg.set_content(f'''<style>@font-face{{font-family:AN;src:url(data:font/ttf;base64,{base64.b64encode(open('/home/claude/90ptrader-media/template/anton.ttf','rb').read()).decode()})}}body{{margin:0}}</style><svg width=1168 height=1648 viewBox="0 0 584 824" style="display:block;filter:brightness(1.22) saturate(1.05)"><defs><filter id=s><feGaussianBlur stdDeviation=9 /></filter></defs><image href="{b('man.png' if n=='calm' else 'blank.png')}" width=584 height=824 /><g transform="translate(150 20) scale(.25)">{g}</g></svg>''')
        pg.evaluate('document.fonts.load("20px AN")');pg.wait_for_timeout(200);pg.screenshot(path=f'faces/{n}.png',omit_background=True)
    br.close()
from PIL import Image
S=Image.new('RGB',(4*480,2*560),'#1a2540')
for i,n in enumerate(['calm']+list(F)):
    m=Image.open(f'faces/{n}.png').crop((200,20,1168,1080));m=m.resize((480,int(480*1060/968)));S.paste(m,(i%4*480,i//4*560+20),m)
S.save('faces.jpg',quality=92)
