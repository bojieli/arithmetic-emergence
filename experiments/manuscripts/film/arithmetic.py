"""Three 12-second scientific panels. t is a local fraction in [0,1].
uv run --offline --with pillow --with numpy python manuscripts/film/arithmetic.py
Uses the article's R628 simulated displacement fits in ../visuals/algebra.
"""
from pathlib import Path
from functools import lru_cache
from math import pi, cos, sin, hypot
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageColor
HERE=Path(__file__).resolve().parent
BG='#071421';TEAL='#54E2C3';GOLD='#FFBA73';WHITE='#EFF7F8'
LINE='#244357'; SOFT='#ACC6D6'; LOW='#497185'
ROOT=Path(os.getenv('FONTS','/System/Library/Fonts/Supplemental'))
@lru_cache(None)
def font(size,bold):
    return ImageFont.truetype(str(ROOT/('Arial Bold.ttf' if bold else 'Arial.ttf')),size)
def blend(a,b,u):
    return tuple(round(x+u*(y-x))for x,y in zip(ImageColor.getrgb(a),ImageColor.getrgb(b)))
def ramp(x,a,b):
    v=min(1.,max(0.,(x-a)/(b-a)))
    return v*v*(3-2*v)
SS=2
def label(d,x,y,text,size,c=WHITE,bold=True,anchor='mm'):
    d.text((round(x*SS),round(y*SS)),str(text),fill=c,font=font(size*SS,bold),anchor=anchor)
def line(d,p,q,c=LINE,w=3):
    d.line([(x*SS,y*SS)for x,y in (p,q)],fill=c,width=w*SS)
def circ(d,x,y,r,c):
    x,y,r=x*SS,y*SS,r*SS
    d.ellipse((round(x-r),round(y-r),round(x+r),round(y+r)),fill=c)
def bead(d,x,y,c,r=20):
    circ(d,x,y,r+9,BG);circ(d,x,y,r,c);circ(d,x,y,r*.46,BG)
def title(d,s):
    label(d,960,77,s,81)
def arrow(d,a,b,c,w=13):
    dx=b[0]-a[0];dy=b[1]-a[1]
    le=hypot(dx,dy)
    if le<1:return
    line(d,a,b,c,w)
    if le>74:
        x=a[0]+dx*.62;y=a[1]+dy*.62
        u=dx/le;v=dy/le
        d.polygon([((x+u*k-v*l)*SS,(y+v*k+u*l)*SS)for k,l in [(17,0),(-13,19),(-13,-19)]],fill=c)
def position(x,y,h,word,progress,d,colors):
    a=(x,y);i=j=z=0
    circ(d,*a,11,colors[0])
    for k,op in enumerate(word):
        f=progress[k]
        if f<=0:break
        b=(x+h*(i+f*(op=='X')),y-h*(j+f*(op=='Y')))
        arrow(d,a,b,colors[k])
        circ(d,*a,12,colors[k])
        if f==1.:
            if op=='X':i+=1
            else:j+=1;z=(z+i)%5
        a=b
    bead(d,*a,colors[max(0,sum(f>0 for f in progress)-1)],23)
    return i,j,z
def order(d,t):
    title(d,'The order changes z')
    label(d,960,169,'X moves right.   Y moves up and adds the current x to z.',49,SOFT,False)
    line(d,(960,241),(960,779))
    f=[ramp(t,2,4),ramp(t,6,8)]
    for k,(word,c) in enumerate([('XY',TEAL),('YX',GOLD)]):
        mid=495+k*930
        label(d,mid,278,word[0]+' then '+word[1],61,c)
        x=mid-272;y=642;h=240
        for i in range(2):
            line(d,(x+i*h,y+14),(x+i*h,y-h-18),LINE,5)
            line(d,(x-15,y-i*h),(x+h+18,y-i*h),LINE,5)
            label(d,x+i*h,y+57,i,35,SOFT)
            label(d,x-52,y-i*h,i,35,SOFT)
            for j in range(2):circ(d,x+i*h,y-j*h,8,LOW)
        label(d,x-51,y-h-58,'y',36)
        label(d,x+h+59,y+56,'x',36)
        xx,yy,z=position(x,y,h,word,f,d,[c,c])
        gx=mid+213
        label(d,gx,402,'z',57,SOFT)
        label(d,gx,528,z,152,c)
        act=ramp(t,5.65,6.4) if k==0 else ramp(t,1.65,2.4)
        label(d,gx,661,'0 + '+str(1-k),54,blend(BG,c,act))
        label(d,mid,772,f'({xx}, {yy}, {z})',62,c if t>=8 else WHITE)
def product(d,t):
    title(d,'Multiplication modulo five')
    label(d,960,163,'Three X steps, then two Y steps',49,SOFT,False)
    x=248;y=708;h=108
    progress=[ramp(t,s,e) for s,e in [(1.1,1.95),(2.21,3.06),(3.3,4.2),(5.1,6.5),(7.55,9.5)]]
    for i in range(5):
        line(d,(x+h*i,y),(x+h*i,y-4*h),LINE,4)
        line(d,(x,y-h*i),(x+4*h,y-h*i),LINE,4)
        label(d,x+h*i,y+57,i,38,SOFT)
        label(d,x-55,y-h*i,i,38,SOFT)
        for j in range(5):circ(d,x+h*i,y-h*j,7,LOW)
    label(d,x-55,y-4*h-54,'y',42)
    label(d,x+4*h+60,y+55,'x',42)
    line(d,(882,245),(882,784))
    xx,yy,z=position(x,y,h,'XXXYY',progress,d,[TEAL]*3+[GOLD]*2)
    label(d,1370,273,f'x = {xx}      y = {yy}',61,WHITE)
    cx,cy,R=1190,533,172
    for i in range(5):
        a=i*2*pi/5-pi/2
        b=a+2*pi/5
        pts=[(cx+(R-43)*cos(t),cy+(R-43)*sin(t))for t in np.linspace(a,b,36)]
        d.line([(x*SS,y*SS) for x,y in pts],fill=LINE,width=5*SS)
        label(d,cx+R*cos(a),cy+R*sin(a),i,44,GOLD if z==i else SOFT)
    count=3*(progress[-2]+progress[-1])
    a=count*2*pi/5-pi/2
    if count>0:
        b=-pi/2 if count<5 else 1.5*pi
        d.line([((cx+(R-43)*cos(y))*SS,(cy+(R-43)*sin(y))*SS)for y in np.linspace(b,a,100)],fill=GOLD,width=9*SS)
    bead(d,cx+(R-43)*cos(a),cy+(R-43)*sin(a),GOLD,18)
    label(d,cx,cy,'z = '+str(z),61,GOLD)
    if t<4.2:
        label(d,1607,521,'z stays at 0',46,SOFT)
    else:
        label(d,1607,443,'0 + 3 = 3',58,GOLD if t>=6.5 else SOFT)
        if t>=7.15:label(d,1607,539,'3 + 3 = 6',58,GOLD if t>=9.5 else SOFT)
        if t>=9.5:label(d,1607,627,'6 mod 5 = 1',51,WHITE)
    if t>=9.5:label(d,1370,766,'3 × 2 = 1   (mod 5)',62,GOLD)
    else:label(d,1370,766,'Each Y adds x to z',48,SOFT,False)
@lru_cache(None)
def data():
    # H5 normalized generator Laplacian. The second spectrum is identical by
    # orthogonal conjugation, as checked by ../visuals/algebra/data.py.
    x,y,z=np.indices((5,5,5)).reshape(3,-1)
    L=np.eye(125)*4
    for a,b in [(0,1),(1,0),(-1,0),(0,-1)]:
        L[np.arange(125),25*((x+a)%5)+5*((y+b)%5)+(z+b*x)%5]-=1
    ev,n=np.unique(np.linalg.eigvalsh(L/8).round(11),return_counts=True)
    freq=np.sqrt(np.maximum(0.,ev))
    assert len(ev)==14 and n[1]==10 and sum(n)==125
    vals=np.loadtxt(HERE.parent/'visuals/algebra/detectors.csv',delimiter=',',skiprows=1)
    maps=[]
    for k,row in enumerate(vals.T):
        levels,inv=np.unique(row.round(9),return_inverse=True)
        assert len(levels)==(18,39)[k]
        cnt=np.zeros(len(levels),int)
        pts=[]
        for i,j in enumerate(inv):
            pts.append((i%25,i//25,j/(len(levels)-1),cnt[j]))
            cnt[j]+=1
        maps.append((len(levels),pts))
    return freq,n,maps
def infer(d,t):
    title(d,'Same frequencies, different readings')
    freq,n,maps=data()
    if t<3.6:
        label(d,960,168,'All 14 frequency levels match.  Height counts modes.',49,SOFT,False)
    elif t<8.9:
        label(d,960,168,'One impulse.  125 readings in the lowest positive frequency band.',45,SOFT,False)
    else:
        label(d,960,168,'Equal readings stack together, lowest value on the left.',46,SOFT,False)
    for k,(name,c) in enumerate([('Heisenberg',TEAL),('Carry',GOLD)]):
        mid=500+k*920
        label(d,mid,273,name,59,c)
        x=mid-374
        if t<3.6:
            f=ramp(t,.15,2.4)
            fade=1-ramp(t,3,3.6)
            cc=blend(BG,c,fade)
            line(d,(x,646),(x+748,646),blend(BG,LOW,fade),4)
            for l,m in zip(freq,n):
                p=x+748*l/freq[-1]
                bottom=646;top=bottom-m*12*f
                line(d,(p,bottom),(p,top),cc,10)
                circ(d,p,top,7,cc)
            label(d,mid,755,'Frequency',44,blend(BG,SOFT,fade))
        else:
            nval,pts=maps[k]
            appear=ramp(t,3.6,4.25)
            f=ramp(t,5.65,9.5)
            cc=blend(BG,c,appear)
            line(d,(x-12,673),(x+760,673),blend(BG,LOW,appear),3)
            for i,j,col,level in pts:
                u=ramp(t,5.65+.6*j/4,8.9+.6*j/4)
                xx=x+748*((1-u)*i/24+u*col)
                yy=475+(j-2)*40
                yy=yy*(1-u)+u*(659-19*level)
                circ(d,xx,yy,11-3*f,cc)
            if t<9.5:
                label(d,mid,758,'125 detectors' if t<5.65 else 'Grouping equal readings',44,SOFT)
            else:
                label(d,mid,758,str(nval)+' distinct values',60,c)
    line(d,(960,238),(960,798))
def render(scene,t):
    """Return a fresh 1920x1080 RGB image. Rows 840:1080 remain blank."""
    im=Image.new('RGB',(1920,1080),BG)
    top=Image.new("RGB",(1920*SS,840*SS),BG)
    (order,product,infer)[scene](ImageDraw.Draw(top),min(1,max(0,float(t)))*12)
    im.paste(top.resize((1920,840),Image.Resampling.BOX))
    return im
if __name__=='__main__':
    import time
    frames=[[.5,3,6.95,10],[2,5.8,8.65,11],[2.9,4.9,7.8,11]]
    out=Image.new('RGB',(4*575,3*253),BG)
    for scene,times in enumerate(frames):
        for j,t in enumerate(times):
            im=render(scene,t/12)
            out.paste(im.crop((0,0,1920,840)).resize((575,250),Image.Resampling.LANCZOS),(j*575,scene*253))
        start=time.perf_counter()
        for t in np.linspace(0,1,121):
            im=render(scene,t)
            assert im.crop((0,840,1920,1080)).getcolors()==[(1920*240,(7,20,33))]
        print(scene,1000*(time.perf_counter()-start)/121,'ms/frame with margin check')
    out.save(HERE/'arithmetic-preview.png')
