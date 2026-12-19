"""Narrated inserts 8 and 12. The host adds subtitles below y=855.

The measured pulse profiles and pair centroids come from physics.py.
Orb sizes, clouds and trails are schematic. The light comparison uses the
first-order weak-lens curve in visuals/gravity/README.md. Its horizontal
drawing progress is not a simulated flight time.
"""
from functools import lru_cache
from math import pi, sin, cos
from PIL import Image, ImageChops, ImageDraw, ImageColor, ImageFont
import numpy as np
import physics
import re

BG='#081123'; C='#4ce9e2'; A='#ffb54f'; W='#f3f8ff'; M='#b4c8e4'
WIDTH,HEIGHT=1920,1080
clip=physics.clip
ease=physics.ease
mix=physics.mix


@lru_cache(None)
def font(size):
    return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',size)


def label(im,x,y,s,size,color=W,at='mm'):
    d=ImageDraw.Draw(im)
    box=d.textbbox((x,y),s,font=font(size),anchor=at)
    assert box[0]>0 and box[2]<WIDTH and box[1]>0 and box[3]<855
    d.text((x,y),s,font=font(size),anchor=at,fill=color)


@lru_cache(80)
def sprite(radius,col,kind):
    # Compact additive light. The bright core has a diffuse outer envelope.
    n=min(radius,250)
    y,x=np.mgrid[-n:n,-n:n].astype('f')/n
    r=np.hypot(x,y)
    if kind=='cloud':
        a=.095*np.exp(-4*r*r)+.38*np.exp(-20*r*r)+.84*np.exp(-75*r*r)
        white=.88*np.exp(-245*r*r)
    elif kind=='spark':
        a=.41*np.exp(-7*r*r)+1.4*np.exp(-80*r*r)+.38*np.exp(-20*x*x-3800*y*y)
        white=1.2*np.exp(-200*r*r)
    else:
        a=.20*np.maximum(1-r,0)**2
        white=np.zeros_like(a)
    a=np.where(r<1,a,0)
    z=a[:,:,None]*np.array(ImageColor.getrgb(col),dtype='f')+255*white[:,:,None]
    img=Image.fromarray(np.clip(z,0,255).astype('uint8'))
    return img if n==radius else img.resize((2*radius,2*radius),Image.Resampling.BILINEAR)


def luminous(im,x,y,r,col,kind='spark'):
    a=sprite(r,col,kind)
    x,y=round(x-r),round(y-r)
    im.paste(ImageChops.add(im.crop((x,y,x+2*r,y+2*r)),a),(x,y))


@lru_cache(None)
def sky(stars):
    im=Image.new('RGB',(WIDTH,HEIGHT),BG)
    luminous(im,950,438,940,'#28568c','halo')
    if stars:
        rng=np.random.default_rng(769)
        d=ImageDraw.Draw(im)
        for i in range(630):
            x,y=rng.integers((0,0),(1920,855))
            rad=1 if i%8 else 2
            d.ellipse((x-rad,y-rad,x+rad,y+rad),fill=mix(BG,M,rng.uniform(.06,.34)))
    # No part of the scene or ornamental background enters the subtitles.
    im.paste(BG,(0,855,1920,1080))
    return im


@lru_cache(None)
def records():
    u,_,c=physics.pulses()
    # Physical site indices of samples from physics.pulses. The endpoints
    # of the full chain carry negligible displacement at these times.
    cell=np.arange(1400,16600,12)
    assert len(cell)==u.shape[-1]
    source=(physics.VIS/'speed/measurements.txt').read_text()
    speed=np.array([float(s) for s in re.findall(r'centroid [\d.]+ speed ([\d.]+)',source)])
    assert np.allclose(speed,[.45,1.45,.71207,.71261],atol=5e-6)
    return u,cell,speed,c


@lru_cache(None)
def track(mixed):
    _,b,_=physics.pulses()
    im=sky(False).copy()
    d=ImageDraw.Draw(im)
    for j,(y,col) in enumerate(((345,C),(714,A))):
        # Tiles are a 32-link sample, not the spatial axis of the pulse.
        y0=y-197
        label(im,130,y0,'Mixed links' if mixed else 'Uniform links',40,M,'lm')
        for l,strength in enumerate(b[j+2*mixed]):
            x=460+28*l
            c=mix('#223452',col,.13+.86*(strength-.45))
            d.rounded_rectangle((x,y0-15,x+22,y0+15),5,c)
        for x in np.linspace(125,1795,33):
            d.line((x,y+18,x,y+29),mix(BG,col,.34),3)
        d.line((125,y,1795,y),mix(BG,col,.37),3)
    return im


def race(t,mixed):
    u,cell,speeds,_=records()
    im=track(mixed).copy()
    d=ImageDraw.Draw(im)
    step=96*clip((t-.055)/.82)
    k=min(95,int(step))
    f=step-k
    amp=(1-f)*u[:,k]+f*u[:,k+1]
    x=125+1670*(cell-1400)/15200
    x0=125+1670*(3200-1400)/15200
    for j,(y,col) in enumerate(((345,C),(714,A))):
        n=j+2*mixed
        label(im,1790,y-197,'Speed  '+format(speeds[n],'.5f' if mixed else '.2f'),50,col,'rm')
        for yy in range(y-142,y+6,21):
            d.line((x0,yy,x0,yy+10),M,2)
        profile=amp[n]
        hot=np.argmax(profile)
        px=x[hot]
        # Nested copies fill the pulse. Only the outer crest represents
        # measured displacement, at identical scale in both races.
        trace=list(zip(x,y-139*profile))
        d.polygon([(x[0],y),*trace,(x[-1],y)],mix(BG,col,.19))
        sel=slice(max(0,hot-165),min(len(x),hot+166))
        for m in range(1,12):
            a=m/12
            d.line(list(zip(x[sel],y-139*a*profile[sel])),mix(BG,col,.20+.28*a),2)
        d.line(trace,mix(BG,col,.33),13)
        d.line(trace,col,6)
        luminous(im,px,y-139*profile[hot],108,col)
        d.ellipse((px-7,y-139*profile[hot]-7,px+7,y-139*profile[hot]+7),fill=W)
    return im


def source(im,x,y,r,col,phase):
    # Concentrations represented by luminous kernels. Particle motion
    # only illustrates local activity and does not encode trajectories.
    # Add the cloud after the particles to avoid dark core occlusions.
    d=ImageDraw.Draw(im)
    for j in range(230):
        theta=j*2.399963+phase*(.55+.14*sin(j))
        rad=r*(.06+.54*(j/230)**1.24)
        xx=x+rad*cos(theta)
        yy=y+rad*sin(theta)
        size=1.1+1.2*(1-j/230)
        color=mix(BG,col,(.25+.52*(1-j/230))*(.8+.2*sin(phase*5+3*j)))
        d.ellipse((xx-size,yy-size,xx+size,yy+size),fill=color)
    luminous(im,x,y,r,col,'cloud')


def attraction(t):
    (time,left,right,sep),_=physics.grdata()
    im=sky(True).copy()
    d=ImageDraw.Draw(im)
    now=760*clip(t/.93)
    # Same eight-unit sample cadence as the accompanying article GIF.
    read=lambda a:float(np.interp(now,time[::8],a[::8]))
    distance=read(sep)
    y=400
    for x0,arr,col,sign in [(330,left,C,1),(1590,right,A,-1)]:
        x=x0+(1590-330)/200*30*read(arr)
        # Show the initial position as an open ring and fill the path
        # swept since release. The displacement scale is common.
        d.ellipse((x0-47,y-47,x0+47,y+47),outline=mix(BG,col,.5),width=3)
        d.line((x0,y,x,y),mix(BG,col,.63),5)
        source(im,x,y,409,col,sign*1.8*t)
    label(im,960,110,f'Separation   {distance:.2f}',56)
    label(im,960,760,'Motion enlarged 30×',44,M)
    return im


@lru_cache(None)
def lens():
    im=sky(True).copy()
    d=ImageDraw.Draw(im)
    for rad in [105,164,223,282]:
        d.ellipse((960-rad,552-rad,960+rad,552+rad),outline='#243a58',width=2)
    for x in range(105,1810,31):
        d.line((x,245,x+15,245),M,2)
    label(im,265,776,'Bending exaggerated',42,M)
    im.paste(BG,(0,855,1920,1080))
    return im


def light(t):
    im=lens().copy()
    source(im,960,552,254,'#b0becf',1.2*t)
    d=ImageDraw.Draw(im)
    # Analytic weak point-lens comparison. Coefficient .16 follows
    # physics.gravity. The two reveals use independent narration times.
    for j,col in [(1,A),(0,C)]:
        a=clip((t-(.015 if j else .414))/.503)
        if a==0:continue
        x=np.linspace(95,95+1730*a,round(670*a)+2)
        y=245+j*.16*(np.hypot(x-960,307)+x-960)
        pts=list(zip(x,y))
        for width,f in [(19,.22),(11,.45),(6,1)]:
            d.line(pts,mix(BG,col,f),width)
        luminous(im,x[-1],y[-1],94,col)
        if j:
            label(im,1800,626,'General relativity',51,mix(BG,col,ease(a*4)),'rm')
        else:
            label(im,1800,136,'Neutral signal',51,mix(BG,col,ease(a*4)),'rm')
    return im


def render(i,t):
    if i not in (8,12):raise ValueError(i)
    t=clip(t)
    first,second=(lambda a:race(a,False),lambda a:race(a,True)) if i==8 else (attraction,light)
    if t<=.48:im=first(2*t)
    elif t>=.52:im=second(2*t-1)
    else:im=Image.blend(first(1),second(0),ease((t-.48)/.04))
    im.paste(BG,(0,855,1920,1080))
    return im
