"""Scenes 9 and 10. Use render(index,t), with normalized time.

9: central slices through the R654 matched launches, 81 measured radial profiles
per law from ../visuals/matter. Interpolate density and energy linearly in time.
A shared asinh brightness scale and fixed stochastic samples reveal faint waves.
Dashes mark radius 50. The flecks are density marks, not tracked particles.
10: energy within 100 relative to the early median. The luminous ring encodes
the fraction. The trace uses every trailing 100,000-unit average in the history.
No late-time spatial profile is inferred from these totals.
"""
from pathlib import Path
from functools import lru_cache
from math import pi,cos,sin
from PIL import Image,ImageDraw,ImageFont,ImageColor,ImageFilter,ImageChops
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
BG='#081123'; C='#4ce9e2'; A='#ffb54f'; W='#f3f8ff'; M='#b4c8e4'; D='#304768'
def ramp(x,l,r):
    a=min(1.,max(0.,(x-l)/(r-l)))
    return a*a*(3.-2.*a)
@lru_cache(None)
def font(n,style):
    return ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',n,index=style)
def text(im,x,y,s,n,col=W,style=2,align='mm'):
    d=ImageDraw.Draw(im)
    f=font(n,style)
    bounds=d.textbbox((x,y),s,font=f,anchor=align)
    assert bounds[0]>=0 and bounds[2]<1920 and bounds[1]>0 and bounds[3]<855,(bounds,s)
    d.text((x,y),s,font=f,anchor=align,fill=col)
@lru_cache(None)
def clouds():
    out=[]
    for name in ('linear','original'):
        p=ROOT/'manuscripts/visuals/matter'
        shells=np.fromfile(p/(name+'.f64'),'<f8').reshape(81,300)
        h=np.loadtxt(p/(name+'.txt'))
        np.testing.assert_allclose(shells.cumsum(1)[:,[49,99,149]],h[:,1:4],atol=6e-11,rtol=0)
        assert np.array_equal(h[:,0],np.arange(81)*50)
        out.append((h[:,1],shells/(4*pi*np.arange(1,301)**2)))
    return out
@lru_cache(None)
def cloud_grid(col):
    # Quarter-unit lookup. Larger neighborhood for the faint diffusion front.
    rng=np.random.default_rng(654)
    xy=np.arange(720,dtype='f')-359.5
    r=np.hypot(xy[:,None],xy[None,:])
    mask=np.clip((355-r)/85,0,1)
    y,x=rng.integers(3,717,(2,11200))
    bright=rng.exponential(.94,len(y)).astype('f')
    texture=np.ones_like(r)
    for dx in range(-3,4):
        for dy in range(-3,4):
            texture[y+dy,x+dx]+=bright*np.exp(-.55*(dx*dx+dy*dy))
    texture*=mask
    shades=([BG,'#09203a','#075481','#06a4bf','#60faed','#d3ffff',W]
             if col==C else [BG,'#26192b','#773428','#d96a24','#ffd37a','#fff4cf','#fffdf6'])
    colors=np.array([ImageColor.getrgb(c) for c in shades])
    palette=np.array([np.interp(np.arange(256)/255,[0,.07,.17,.32,.54,.79,1],row) for row in colors.T],dtype='uint8').T
    return (r*4).astype('int32'),texture,palette
def sphere(v,col):
    index,texture,palette=cloud_grid(col)
    density=np.interp(np.arange(2100)/4/2.72,np.arange(1,301),v)
    b=np.asarray(np.arcsinh(density/1.0e-6)*34,dtype='f')
    ix=np.minimum(255,b[index]*texture).astype('uint8')
    return Image.fromarray(palette[ix])
def shot9(im,t):
    # Both laws remain synchronized. The matched initial condition holds briefly.
    z=80*ramp(t,.06,.96)**1.65
    j=min(79,int(z));beta=z-j
    panels=[(472,A,'Free waves'),(1448,C,'Interacting waves')]
    for (x,col,heading),(history,v) in zip(panels,clouds()):
        im.paste(sphere((1-beta)*v[j]+beta*v[j+1],col),(x-360,50))
        d=ImageDraw.Draw(im)
        radius=136
        box=x-radius,410-radius,x+radius,410+radius
        for angle in range(0,360,12):
            d.arc(box,angle,angle+6,fill=W,width=3)
        text(im,x,88,heading,63,col,0)
        val=(1-beta)*history[j]+beta*history[j+1]
        text(im,x,716,f'{val:.2f}',88,col,0)
        text(im,x,799,'Energy inside the circle',39,M,5)
    text(im,960,385,'Time',36,M,5)
    text(im,960,443,f'{z*50:,.0f}',52,W,2)
    d=ImageDraw.Draw(im)
    d.line((960,99,960,323),fill=D,width=2)
    d.line((960,506,960,787),fill=D,width=2)
    return im

@lru_cache(None)
def retention():
    a,b=(np.loadtxt(ROOT/p/'gaussian_1e-05_.05.txt') for p in ('round654/formation','round661/gaussian'))
    assert np.array_equal(a[::10],b[:2001])
    ref=np.median(a[60:81,6])
    def rolling(q,n):
        return q[n-1:,0]/1e6,np.convolve(q[:,6]/ref,np.ones(n)/n,'valid')
    x,y=rolling(a,200);u,v=rolling(b,20)
    assert abs(y[-1]-.99324760)<1e-7 and abs(v[-1]-.78334024)<1e-7
    return np.r_[x,u[u>10]],np.r_[y,v[u>10]]
@lru_cache(None)
def energy_base():
    # A fixed circle of 100 light marks. One mark stands for one percentage point.
    im=Image.new('RGB',(1920,1080),BG)
    d=ImageDraw.Draw(im)
    for j in range(100):
        a=2*pi*j/100
        d.line((458+277*sin(a),432-277*cos(a),458+315*sin(a),432-315*cos(a)),D,9)
    text(im,458,505,'of early core energy',43,M,5)
    text(im,915,146,'Energy within radius 100',57,W,2,'lm')
    for amount in (100,90,80):
        y=333+(100-amount)*15
        d.line((1024,y,1804,y),D,2)
        text(im,994,y,f'{amount}%',35,M,5,'rm')
    for tick in (0,25,50,75,100):
        text(im,1024+7.8*tick,712,str(tick),36,M,5)
    text(im,1414,785,'Millions of simulated time units',38,M,5)
    return im
def shot10(im,t):
    im.paste(energy_base())
    # First sentence reaches ten million, second sentence accelerates to 100 M.
    time=.1+9.9*ramp(t,0,.29)+90*ramp(t,.51,.87)
    x,y=retention()
    amount=float(np.interp(time,x,y))
    pct=amount*100
    d=ImageDraw.Draw(im)
    blend=ramp(t,.51,.87)
    col=tuple(round(a*(1-blend)+b*blend) for a,b in zip(ImageColor.getrgb(C),ImageColor.getrgb(A)))
    marks=Image.new('RGB',(730,730))
    m=ImageDraw.Draw(marks)
    for j in range(100):
        a=2*pi*j/100
        frac=min(1,max(0,pct-j))
        if frac<=0:break
        m.line((365+277*sin(a),365-277*cos(a),365+(277+38*frac)*sin(a),365-(277+38*frac)*cos(a)),col,9)
    aura=marks.resize((183,183)).filter(ImageFilter.GaussianBlur(4)).resize(marks.size)
    rect=(93,67,823,797)
    im.paste(ImageChops.add(ImageChops.add(im.crop(rect),aura),marks),rect)
    text(im,458,384,f'{pct:.1f}%',128,col,0)
    label=f'{time:.1f}'.removesuffix('.0')
    text(im,915,239,label+' million',61,col,0,'lm')
    # Sample the measured trace every half pixel; stop exactly at the current time.
    xx=np.linspace(.1,time,max(2,int(time*15.6)))
    yy=np.interp(xx,x,y)
    pts=list(zip((1024+7.8*xx).tolist(),(333+(1-yy)*1500).tolist()))
    d.line(pts,fill=col,width=7,joint='curve')
    a,b=pts[-1]
    d.ellipse((a-13,b-13,a+13,b+13),fill=W,outline=col,width=4)
    return im
def render(i,t):
    """Absolute scene number 9 or 10. Return a fresh RGB PIL image."""
    im=Image.new('RGB',(1920,1080),BG)
    return {9:shot9,10:shot10}[i](im,min(1.,max(0.,float(t))))
