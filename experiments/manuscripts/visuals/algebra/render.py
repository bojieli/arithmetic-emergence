from PIL import Image,ImageDraw,ImageFont
import numpy as np
from functools import lru_cache
from pathlib import Path
from data import responses
from math import hypot
from itertools import accumulate
from os import getenv
W,H,S=1024,836,2
BG='#fcfaf5';N='#122f42';T='#087f76';R='#ba4c2c'
GRID='#ced8d7';SUB='#415e69'
paper=Image.new('RGB',(W*S,H*S),BG)
@lru_cache(None)
def font(sz,bold):
    root=Path(getenv('FONTS','/System/Library/Fonts/Supplemental'))
    return ImageFont.truetype(str(root/('Arial Bold.ttf' if bold else 'Arial.ttf')),sz*S)
def txt(x,y,s,sz=32,col=N,align='mm',bold=True):
    f=font(sz,bold)
    p=(x*S,y*S)
    box=d.textbbox(p,s,font=f,anchor=align)
    assert box[0]>0 and box[2]<W*S and box[1]>0 and box[3]<H*S,(box,s)
    d.text(p,s,font=f,fill=col,anchor=align)
def line(a,b,c=N,w=3):
    d.line([(x*S,y*S) for x,y in (a,b)],fill=c,width=round(w*S))
def dot(x,y,r,c):
    d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=c)
def arrow(a,b,c):
    dx,dy=b[0]-a[0],b[1]-a[1];h=hypot(dx,dy)
    if h<.1:return
    dx/=h;dy/=h
    line(a,b,c,10)
    if h>=48:
        x,y=(a[0]+b[0])/2,(a[1]+b[1])/2
        d.polygon([((x+u*dx-v*dy)*S,(y+u*dy+v*dx)*S) for u,v in [(13,0),(-7,12),(-7,-12)]],c)
def base(title,sub):
    global im,d
    im=paper.copy();d=ImageDraw.Draw(im)
    txt(512,49,title,48)
    txt(512,104,sub,31,SUB,bold=False)
    line((39,148),(985,148),GRID,2)
def grid(x,y,h):
    for k in range(5):
        line((x+k*h,y),(x+k*h,y-4*h),GRID,2)
        line((x,y-k*h),(x+4*h,y-k*h),GRID,2)
        txt(x+k*h,y+38,str(k),28,SUB,bold=False)
        txt(x-38,y-k*h,str(k),28,SUB,bold=False)
    for k in range(5):
        for j in range(5):dot(x+k*h,y-j*h,5,N)
    txt(x+4*h+38,y,'x',31)
    txt(x,y-4*h-32,'y',31)
def path(x,y,h,word,at,c):
    a=[(0,0,0)]
    for letter in word:
        i,j,k=a[-1]
        a.append((i+1,j,k) if letter=='X' else (i,j+1,(k+i)%5))
    pos=(x,y)
    for r in range(len(word)):
        if at<=r: break
        f=min(1,at-r)
        u,v,_=a[r];l,m,_=a[r+1]
        p=x+h*(u+f*(l-u)),y-h*(v+f*(m-v))
        arrow(pos,p,c)
        dot(*pos,9,c)
        pos=p
    dot(*pos,18,c);dot(*pos,8,BG)
    return a[int(at)]
def order(at):
    base('Why step order matters','X moves right.  Y moves up and adds the current x to z.')
    line((512,174),(512,701),GRID,2)
    for k,(word,c) in enumerate([('XY',T),('YX',R)]):
        center=256+512*k
        txt(center,189,word[0]+' then '+word[1],40,c)
        x=center-134
        grid(x,551,67)
        i,j,z=path(x,551,67,word,at,c)
        txt(center,638,f'(x, y) = ({i}, {j})',30)
        txt(center,687,'z = '+str(z),43,c)
    line((39,735),(985,735),GRID,2)
    txt(512,782,['Both paths start at (0, 0, 0).','On the right, Y adds 0 because x is 0.','Same (x, y).  The two z values differ by 1.'][int(at)],35)
def product(at):
    base('Three X steps, then two Y steps','Each coordinate wraps back to 0 after 4.')
    grid(106,615,92)
    i,j,z=path(106,615,92,'XXXYY',at,T)
    line((560,191),(560,675),GRID,2)
    txt(793,217,'Completed steps',30,SUB)
    for k,l in enumerate('XXXYY'):
        x=646+72*k
        dot(x,280,30,(T if k<3 else R) if k<int(at) else GRID)
        txt(x,280,l,33,BG if k<int(at) else N)
    txt(794,366,f'x = {i}      y = {j}',39)
    txt(794,446,f'z = {z}',55,R)
    txt(794,542,'First Y',30,R if int(at)>=4 else SUB)
    txt(794,590,'0 + 3 = 3' if int(at)>=4 else 'Add the current x',32)
    txt(794,655,'Second Y',30,R if int(at)>=5 else SUB)
    txt(794,697,'3 + 3 = 6' if int(at)>=5 else 'Add x again',32)
    line((39,735),(985,735),GRID,2)
    txt(512,782,['Start at (0, 0, 0).','X increases x by 1 and keeps z fixed.','One more X step will give x = 3.','Now each Y step adds 3 to z.','The first Y step gives z = 3.','6 leaves remainder 1.  End at (3, 2, 1).'][int(at)],35)
rows=responses()
def infer(at):
    base('One tap, 125 detectors','Each dot is one detector’s normalized first-band response.')
    for k,(name,b,c) in enumerate(zip(['Heisenberg group','Carry group'],rows,[T,R])):
        y=196+281*k
        txt(56,y,name,35,c,'lm')
        vals,idx=np.unique(b.round(9),return_inverse=True)
        label=f'{len(vals)} distinct values' if at>=1 else ('125 readings' if at<=0 else 'Grouping equal values')
        txt(967,y,label,31,N,'rm')
        y+=221
        line((58,y+2),(966,y+2),GRID,2)
        count=np.zeros(len(vals),int)
        for l,j in enumerate(idx):
            x0=106+33.8*(l%25);y0=y-34*(4-l//25)-30
            x1=76+j*872/(len(vals)-1);y1=y-7-count[j]*11
            count[j]+=1
            dot(x0+at*(x1-x0),y0+at*(y1-y0),5 if at>=1 else 7-2*at,c)
        if at>=1:
            txt(78,y-69,'−0.809',24,c)
            txt(948,y-65,'1.000',24,c)
    if at>=1:
        txt(512,742,'Equal readings stack together, lowest value on the left.',29,SUB,bold=False)
        txt(512,791,'Same frequencies, different response counts.',35)
    else:
        txt(512,754,'Sort the readings. Stack equal values together.',34)
def output(name,fn,n):
    frames=[];times=[]
    def push(t,ms):
        fn(t)
        rgb=im.resize((W,H),Image.Resampling.LANCZOS)
        if t==n:rgb.save(name+'.png')
        frames.append(rgb.quantize(128,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE))
        times.append(ms)
    push(0,1200)
    steps=42 if name=='inference' else (12 if n==2 else 8)
    for j in range(n):
        for i in range(1,steps):
            u=i/steps
            push(j+u*u*(3-2*u),70)
        push(j+1,(3000 if j==n-1 else (1450 if n==2 else 650)))
    frames[0].save(name+'.gif',save_all=True,append_images=frames[1:],duration=times,loop=0,optimize=False,disposal=1)
    print(name,sum(times),Path(name+'.gif').stat().st_size)
if __name__=='__main__':
    for spec in [('order',order,2),('product',product,5),('inference',infer,1)]: output(*spec)
