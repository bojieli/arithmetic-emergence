"""Three independent twelve-second scenes. render(index, normalized_time) -> 1920x1080 RGB.

Scene 0 illustrates cos(5 theta + phi) sampled at the five sites.
Scene 1 reads R1160 peak fractional rotation-charge deviations for A/16 vs A/32.
Scene 2 reads R1163 for A/512 vs A/1024. Profiles show changing launch
parameters, not time histories. Both studies use nearest neighbors and dt=.05.
Run this module directly to check the numbers and produce small contact sheets.
"""
from pathlib import Path
from functools import lru_cache
from math import pi,cos,sin,log2
from PIL import Image, ImageDraw, ImageFont, ImageColor
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
BG='#071421'; T='#54E2C3'; G='#FFBA73'; W='#EFF7F8'
M='#ACC6D6'; GRID='#294555'; SHADE='#102634'
def peaks(folder):
    a=np.loadtxt(ROOT/folder/'data.log')
    return {(int(n),int(k),int(d)):value for n,w,k,d,dt,value,_ in a if w==0 and dt==.05}
p=peaks('round1160/cycles')
single={n:p[n,0,16]/p[n,0,32] for n in (5,7,9,11)}
p=peaks('round1163/launch')
mixed={k:p[15,k,512]/p[15,k,1024] for k in (5,6)}
assert all(abs(log2(ratio)-(n-2))<.003 for n,ratio in single.items())
assert all(abs(log2(ratio)-(k-4))<.002 for k,ratio in mixed.items())
def ramp(t,a,b):
    x=max(0.,min(1.,(t-a)/(b-a)))
    return x*x*(3-2*x)
@lru_cache(None)
def rgb(c):return ImageColor.getrgb(c)
def mix(a,b,t):
    return tuple(round(x+(y-x)*t) for x,y in zip(rgb(a),rgb(b)))
@lru_cache(None)
def font(size,weight):
    face=Path('/System/Library/Fonts/Avenir Next.ttc')
    if face.exists():return ImageFont.truetype(str(face),size,index=weight)
    return ImageFont.truetype('DejaVuSans-Bold.ttf' if weight in (0,2) else 'DejaVuSans.ttf',size)
@lru_cache(140)
def glyph(msg,size,weight):
    f=font(size,weight)
    x,y,u,v=f.getbbox(msg,anchor='lm')
    mask=Image.new('L',(u-x,v-y))
    ImageDraw.Draw(mask).text((-x,-y),msg,font=f,fill=255,anchor='lm')
    return mask,y
def text(im,x,y,s,sz,ink=W,weight=2,anchor='m'):
    mask,off=glyph(s,sz,weight)
    left=int(x-mask.width*{'m':.5,'l':0,'r':1}[anchor])
    top=round(y+off)
    assert 0<=left and left+mask.width<=1920 and 0<=top and top+mask.height<=840,(s,left,top)
    im.paste(ink,(left,top,left+mask.width,top+mask.height),mask)
def main(im,s):
    text(im,960,79,s,76,W,0)
def disc(d,x,y,r,c):
    d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def trace(d,xx,yy,color,width):
    d.line(list(zip(xx.tolist(),yy.tolist())),fill=color,width=width,joint='curve')
def aa(im,layer,x,y):
    im.paste(layer.resize((layer.width//2,layer.height//2),Image.Resampling.BILINEAR),(x,y))
def phase(im,t):
    main(im,'Five oscillations on five sites')
    phi=pi/3+2*pi*ramp(t,1.,10.8)
    value=cos(phi)
    # The radius and the unfolded vertical coordinate encode the same cosine.
    layer=Image.new('RGB',(1320,1320),BG);d=ImageDraw.Draw(layer)
    a=np.linspace(0,2*pi,901)
    def ring(r,col,w):
        trace(d,660+r*np.sin(a),660-r*np.cos(a),col,w)
    ring(424,GRID,4)
    for j in range(5):
        theta=2*pi*j/5
        d.line((660+196*sin(theta),660-196*cos(theta),660+632*sin(theta),660-632*cos(theta)),fill=GRID,width=4)
    ring(424+157*value,G,6)
    ring(424+157*np.cos(5*a+phi),T,12)
    for j in range(5):
        theta=2*pi*j/5
        v=cos(5*theta+phi)
        assert abs(v-value)<1.e-12
        r=424+157*v
        x=660+r*sin(theta);y=660-r*cos(theta)
        disc(d,x,y,27,BG);disc(d,x,y,20,W)
    aa(im,layer,86,154)
    text(im,416,454,'Phase',35,M)
    text(im,416,511,f'{round(phi*180/pi)%360}°',58,W,0)
    text(im,1325,225,'One full turn between sites',48,T)
    layer=Image.new('RGB',(1960,700),BG);d=ImageDraw.Draw(layer)
    xx=np.linspace(-.5,4.5,1101)
    y=350-270*value
    for j in range(5):
        x=212+384*j
        d.line((x,40,x,660),fill=GRID,width=4)
    d.line((20,350,1940,350),fill=GRID,width=3)
    for x in range(20,1940,52):d.line((x,y,min(1940,x+34),y),fill=G,width=7)
    trace(d,212+384*xx,350-270*np.cos(2*pi*xx+phi),T,12)
    for j in range(5):
        x=212+384*j
        disc(d,x,y,27,BG);disc(d,x,y,20,W)
    aa(im,layer,835,276)
    for j in range(5):text(im,941+j*192,658,f'{j}',37,M)
    text(im,1325,753,'All five read   '+('%+.2f'%(0 if abs(value)<.005 else value)).replace('-','−'),62,G,0)
def cycle(im,x,y,n,active):
    layer=Image.new('RGB',(264,264),BG)
    d=ImageDraw.Draw(layer)
    d.ellipse((28,28,236,236),outline=GRID,width=5)
    for j in range(n):
        a=2*pi*j/n
        disc(d,132+104*sin(a),132-104*cos(a),11,mix('#426579',T,active))
    aa(im,layer,x-66,y-66)
    text(im,x,y,str(n),42,W,0)
def reduction(im,t):
    main(im,'Halve the amplitude of a single wave')
    text(im,960,170,'Reduction in peak fractional charge change',46,M,5)
    text(im,179,262,'Sites',38,W)
    text(im,765,262,'Each step doubles the reduction',38,T)
    text(im,1426,262,'Measured',38,W)
    text(im,1733,262,'Predicted',38,G)
    d=ImageDraw.Draw(im)
    for i in range(10):
        x=348+96*i
        d.line((x,318,x,819),fill=GRID,width=2)
    for i,(n,r) in enumerate(single.items()):
        y=373+129*i
        begin=1.05+2.05*i
        a=ramp(t,begin,begin+1.45)
        cycle(im,179,y,n,ramp(t,begin-.3,begin+.4))
        end=348+96*log2(r)*a
        if a>0:
            d.rounded_rectangle((348,y-14,max(end,349),y+14),radius=min(14,(end-348)*.5),fill=T)
            for j in range(1,n-2):
                x=348+96*j
                if x<end-4:d.line((x,y-14,x,y+14),fill=BG,width=4)
            disc(d,end,y,17,T)
        u=ramp(t,begin+.96,begin+1.48)
        if u:
            text(im,1426,y,f'{r:.3f}×',55,mix(BG,W,u),0)
            text(im,1733,y,f'{2**(n-2)}×',61,mix(BG,G,u),0)
def paired(im,t):
    main(im,'Two waves on a 15-site cycle')
    text(im,960,167,'Halve both amplitudes. How much smaller is the fractional charge change?',42,M,5)
    add=ramp(t,2.25,4.65)
    half=1-.5*ramp(t,6.,8.15)
    result=ramp(t,8,8.85)
    d=ImageDraw.Draw(im)
    d.line((960,238,960,804),fill=GRID,width=2)
    for i,(k,r) in enumerate(mixed.items()):
        x=493+934*i
        col=(T,G)[i]
        text(im,x+119-133*ramp(t,1.3,2.6),269,'1 oscillation',48,W,2,'r')
        text(im,x+6,269,f'+ {k} oscillations',48,mix(BG,col,ramp(t,1.8,2.8)),2,'l')
        layer=Image.new('RGB',(1700,606),BG);p=ImageDraw.Draw(layer)
        q=np.linspace(-.5,14.5,900)
        def F(v):
            a=v*2*pi/15
            return 303-131*half*(np.cos(a)+add*np.cos(k*a))
        for j in range(15):
            u=80+110*j
            p.line((u,28,u,578),fill=GRID,width=2)
        p.line((25,303,1675,303),fill=GRID,width=4)
        if half<1:
            old=303-131*(np.cos(q*2*pi/15)+np.cos(q*k*2*pi/15))
            trace(p,80+110*q,old,mix(BG,'#46606C',2*(1-half)),6)
        trace(p,80+110*q,F(q),mix(W,col,add),10)
        for j in range(15):
            u=80+110*j;y=F(j)
            disc(p,u,y,15,BG)
            disc(p,u,y,11,W)
        aa(im,layer,x-425,314)
        if result:
            text(im,x,684,f'≈ {round(r)}× smaller',72,mix(BG,col,result),0)
            text(im,x,775,f'Measured   {r:.4f}×',41,mix(BG,M,result),5)
        else:
            tag='First wave alone' if t<2.25 else ('Equal starting amplitudes' if t<6 else 'Half amplitude')
            alpha=(1-ramp(t,1.7,2.25)) if t<2.25 else (ramp(t,2.25,4.4)*(1-ramp(t,5.6,6)) if t<6 else ramp(t,6,7.8)*(1-ramp(t,7.8,8.)))
            text(im,x,702,tag,48,mix(BG,M,alpha),5)
def render(scene,t):
    """Normalized local time, including both endpoints. RGB with blank caption area."""
    im=Image.new('RGB',(1920,1080),BG)
    (phase,reduction,paired)[scene](im,12*max(0,min(1,float(t))))
    return im
if __name__=='__main__':
    from time import perf_counter
    from statistics import median
    print(single,mixed)
    for s in range(3):
        sheet=Image.new('RGB',(1440,636),BG)
        for j,sec in enumerate((1,4,7.5,11)):
            frame=render(s,sec/12)
            sheet.paste(frame.crop((0,0,1920,848)).resize((720,318),Image.Resampling.LANCZOS),((j%2)*720,(j//2)*318))
        sheet.save(Path(__file__).with_name(f'scaling_preview{s}.png'))
        times=[]
        for i in range(97):
            tic=perf_counter()
            frame=render(s,i/96)
            times.append((perf_counter()-tic)*1000)
            assert frame.size==(1920,1080) and frame.mode=='RGB'
            assert frame.crop((0,840,1920,1080)).getcolors()==[(1920*240,rgb(BG))]
        print(s,'ms median / p95',median(times),sorted(times)[92])
