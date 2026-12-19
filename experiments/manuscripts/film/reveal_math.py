"""Arithmetic for scenes 2–4. Seconds are local to a twelve-second scene.
The first two displays show right-action paths. The third uses arithmetic.data
for the 125-state spectrum and the two measured lowest-band response rows.
"""
from math import sin, cos, pi, exp, hypot
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageColor
import numpy as np

BG='#081123'; C='#4ce9e2'; A='#ffb54f'; W='#f6fcff'; M='#bdd1e7'; D='#324968'
S=2
@lru_cache(None)
def font(size):
    return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',size*S)
@lru_cache(None)
def rgb(c):
    return ImageColor.getrgb(c)
def mix(a,b,u):
    return tuple(round(x+(y-x)*u) for x,y in zip(rgb(a),rgb(b)))
def ease(t,a,b):
    x=min(1,max(0,(t-a)/(b-a)))
    return x*x*(3-2*x)
def xy(x,y):
    return (round(x*S),round(y*S))
def text(d,x,y,s,n,c=W):
    d.text(xy(x,y),str(s),anchor='mm',font=font(n),fill=c)
def dot(d,x,y,r,c):
    d.ellipse((*xy(x-r,y-r),*xy(x+r,y+r)),fill=c)
def stroke(d,pts,c,w):
    d.line([xy(*p) for p in pts],fill=c,width=round(w*S),joint='curve')
def polar(x,y,r,u):
    return x+r*sin(2*pi*u),y-r*cos(2*pi*u)
def arc(d,x,y,r,u,v,c,w):
    m=max(3,round(abs(u-v)*r*1.1))
    stroke(d,[polar(x,y,r,u+(v-u)*j/m) for j in range(m+1)],c,w)
@lru_cache(48)
def sphere(c,r):
    l=round(2.4*r*S)
    y,x=np.mgrid[-l:l+1,-l:l+1].astype('f')/(r*S)
    dist=x*x+y*y
    z=np.sqrt(np.maximum(0,1-dist))
    light=(.27+.69*np.maximum(0,.8*z-.55*x-.66*y)+.25*(1-z)**4)[:,:,None]
    shine=np.exp(-24*((x+.37)**2+(y+.41)**2))[:,:,None]
    a=np.asarray(rgb(c))
    tile=np.where((dist<=1)[:,:,None],light*a+220*shine,a)
    alpha=np.where(dist<=1,255,100*np.exp(-.93*(dist-1)))
    return Image.fromarray(np.uint8(np.clip(tile,0,255))),Image.fromarray(np.uint8(alpha)),l
def orb(im,x,y,c,r):
    ball,mask,l=sphere(c,r)
    im.paste(ball,(round(x*S)-l,round(y*S)-l),mask)
def trail(d,x,y,dx,dy,c,f):
    if f<=0:return
    stroke(d,[(x,y),(x+dx*f,y+dy*f)],c,17)
    dot(d,x,y,13,c)
    if f>.57:
        u=dx/hypot(dx,dy);v=dy/hypot(dx,dy)
        mx=x+dx*.5;my=y+dy*.5
        d.polygon([xy(mx+u*a-v*b,my+v*a+u*b) for a,b in [(28,0),(-15,23),(-15,-23)]],fill=c)

def order(im,d,t):
    # First path stays visible as the reversed path slides into view.
    shift=ease(t,8.75,9.55)
    for rev in (False,True):
        if rev and not shift:continue
        center=(2460-1020*shift) if rev else (960-480*shift)
        x=center-360;y=621;h=420
        c=A if rev else C
        right=ease(t,10.45,11.42) if rev else ease(t,1.05,3.65)
        up=ease(t,9.45,10.35) if rev else ease(t,5.95,7.8)
        for k in range(2):
            stroke(d,[(x+k*h,y),(x+k*h,y-h)],D,6)
            stroke(d,[(x,y-k*h),(x+h,y-k*h)],D,6)
            for j in range(2):dot(d,x+k*h,y-j*h,13,M)
            text(d,x+k*h,y+91,'x = '+str(k),63,c if right==k else M)
        if rev:
            trail(d,x,y,0,-h,c,up);trail(d,x,y-h,h,0,c,right)
        else:
            trail(d,x,y,h,0,c,right);trail(d,x+h,y,0,-h,c,up)
        orb(im,x+h*right,y-h*up,c,42)
        text(d,center+272,309,'Counter',64,M)
        text(d,center+272,462,int(up==1 and not rev),176,c)
        if up:
            text(d,center+272,623,'+0' if rev else '+1',76,mix(BG,c,ease(up,0,.3)))
        if shift:
            text(d,center-150,84,'Up then right' if rev else 'Right then up',63,mix(BG,c,shift))

def product(im,d,t):
    x,y,h=185,628,216
    for j in range(3):
        for i in range(4):
            dot(d,x+h*i,y-h*j,13,D)
    prog=[ease(t,s,s+.75) for s in (.42,1.34,2.26,3.65,4.92)]
    right=sum(prog[:3]);up=sum(prog[3:])
    for k in range(4):
        text(d,x+h*k,y+92,k,68,C if right==k else M)
        if k<3:trail(d,x+k*h,y,h,0,C,prog[k])
    for k in range(2):
        trail(d,x+3*h,y-k*h,0,-h,C,prog[3+k])
        if t>5.75+k*1.75:
            text(d,x+3*h-101,y-(k+.5)*h,'+3',73,mix(BG,A,ease(t,5.75+k*1.75,6.23+k*1.75)))
    orb(im,x+h*right,y-h*up,C,40)
    if right==3:
        text(d,509,88,'3 × 2 = 6' if up==2 else '3 right',81,W)
    # Replay the two +3 increments separately as the second sentence begins.
    count=sum(ease(t,s,s+.42) for s in (6,6.47,6.94,7.75,8.22,8.88))
    cx,cy,r=1413,421,251
    arc(d,cx,cy,r,0,1,D,8)
    if count:
        arc(d,cx,cy,r,0,min(count/5,1),A,15)
    if count>5:
        arc(d,cx,cy,r,0,(count-5)/5,W,16)
    for k in range(5):
        dot(d,*polar(cx,cy,r,k/5),14,A if k<=count else M)
        text(d,*polar(cx,cy,r+85,k/5),k,77,A if round(count)%5==k else M)
    orb(im,*polar(cx,cy,r,count/5),A,35)
    text(d,cx,cy-74,'Start' if t<5.85 else 'Counter',62,M)
    text(d,cx,cy+47,round(count)%5,166,A)
    if count==6:text(d,cx,793,'6 mod 5 = 1',73,W)

@lru_cache(1)
def readings():
    # Load the existing measured rows and spectrum without relying on cwd.
    from importlib.util import spec_from_file_location,module_from_spec
    spec=spec_from_file_location('article_math',Path(__file__).with_name('arithmetic.py'))
    m=module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.data()
def inference(im,d,t):
    freq,n,maps=readings()
    if t<5.45:
        fade=1-ease(t,4.7,5.45)
        sweep=ease(t,.32,3.75)
        for i,(c,name) in enumerate([(C,'Heisenberg'),(A,'Carry')]):
            y=255+340*i
            text(d,960,y-125,name,72,mix(BG,c,fade))
            stroke(d,[(177,y),(1743,y)],mix(BG,D,fade),4)
            for f in freq:
                u=f/freq[-1]
                x=177+1566*u
                power=exp(-((u-sweep)/.052)**2)
                col=mix(BG,c,fade*(.25+.75*ease(sweep-u,-.07,0)))
                height=45+44*power
                stroke(d,[(x,y-height),(x,y+height)],col,12)
                dot(d,x,y,10+4*power,col)
        text(d,960,788,'14 matching frequency levels',70,mix(BG,W,fade*ease(t,2.05,3.4)))
        return
    grow=ease(t,5.43,5.94)
    for k,(cx,c,name) in enumerate([(488,C,'Heisenberg'),(1432,A,'Carry')]):
        cy=427
        distinct,pts=maps[k]
        text(d,cx,73,name,69,mix(BG,c,grow))
        if t<7.55:
            wave=ease(t,5.94,7.55)
            arc(d,cx,cy,24+wave*259,0,1,mix(BG,c,grow*(1-wave*.65)),9)
            if grow>.5:orb(im,cx,cy,c,round(8+26*(1-wave)))
        for j,(_,_,p,level) in enumerate(pts):
            f=ease(t,7.38+(j%5)*.095,9.55+(j%5)*.095)
            u=p*(distinct-1)/distinct
            r=196+10*level
            if f>.997:
                arc(d,cx,cy,r,u-.34/distinct,u+.34/distinct,c,8)
            else:
                x,y=polar(cx,cy,283,j/125)
                a,b=polar(cx,cy,r,u)
                dot(d,x+f*(a-x),y+f*(b-y),6,mix(BG,c,grow*(.42+.58*ease(t,6.96,7.5))))
        if t>9.44:
            on=ease(t,9.44,9.93)
            text(d,cx,cy-35,distinct,180,mix(BG,c,on))
            text(d,cx,cy+86,'values',62,mix(BG,W,on))
    text(d,960,810,'125 readings each' if t<7.45 else ('Equal readings stack together' if t<9.93 else 'Lowest positive frequency'),57,mix(BG,M,grow))

def render(i,t):
    """Absolute scene index 2, 3 or 4 and normalized local time 0 through 1."""
    frame=Image.new('RGB',(1920,1080),BG)
    top=Image.new('RGB',(1920*S,855*S),BG)
    {2:order,3:product,4:inference}[i](top,ImageDraw.Draw(top),12*max(0,min(float(t),1)))
    frame.paste(top.resize((1920,855),Image.Resampling.BOX))
    return frame
