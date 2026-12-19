"""Original schematic widescreen illustrations. Render one frame with render(index,t)."""
from math import sin,cos,pi,exp,sqrt
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageChops
import numpy as np

W,H=1920,855
B=(8,17,35)
C=(76,233,226)
A=(255,181,79)
M=(157,193,221)
F=(243,250,255)
D=(22,52,81)
tau=2*pi

def ease(x):
    u=min(1,max(0,x))
    return u*u*(3-2*u)

def mix(a,b,q):
    return tuple(int(x+(y-x)*q+.5) for x,y in zip(a,b))

@lru_cache(6)
def font(n):
    return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',n)

def label(d,x,y,s,q=1,col=F,n=46):
    if q>0:
        d.text((x,y),s,font=font(n),fill=mix(B,col,q),anchor="mm")

@lru_cache(1)
def sky():
    y,x=np.mgrid[-1:1:214j,-1:1:480j]
    z=np.exp(-2.3*(x*x+y*y))
    a=np.array(B)+z[:,:,None]*np.array([7,21,36])
    im=Image.fromarray(a.astype('uint8')).resize((W,H))
    d=ImageDraw.Draw(im)
    rng=np.random.default_rng(1)
    for i in range(850):
        x,y=rng.uniform((0,0),(W,H))
        col=mix(D,M,rng.random()**3*.52)
        if i%11:
            d.point((x,y),col)
        else:
            d.ellipse((x-1,y-1,x+1,y+1),fill=col)
    return im

@lru_cache(140)
def star(r,col):
    # Analytic rim, reflected light and radial bloom in one additive sprite.
    m=min(4*r,112)
    a=np.arange(-m,m,dtype=np.float32)*(4/m)
    x,y=a[None,:],a[:,None]
    a=x*x+y*y
    z=np.sqrt(np.maximum(0,1-a))
    highlight=.74*np.exp(-9*((x+.30)**2+(y+.42)**2))
    intensity=.41*np.exp(-a*.36)+(.12+.51*z+.67*(1-z)**4-.23*y-.19*x)*(a<=1)
    pixels=intensity[:,:,None]*np.asarray(col)+highlight[:,:,None]*255
    sprite=Image.fromarray(np.uint8(np.clip(pixels,0,255)))
    return sprite if m==4*r else sprite.resize((8*r,8*r),Image.Resampling.BILINEAR)

def dot(im,x,y,r,col=C):
    r=max(1,int(r+.5))
    if r>26:r=2*round(r/2)
    sprite=star(r,col)
    blit(im,x,y,sprite)

def blit(im,x,y,sprite):
    w,h=sprite.size
    x,y=round(x-w/2),round(y-h/2)
    if x+w<=0 or x>=W or y+h<=0 or y>=H:return
    im.paste(ImageChops.add(im.crop((x,y,x+w,y+h)),sprite),(x,y))

@lru_cache(6)
def haze(col):
    yy,xx=np.mgrid[-1:1:151j,-1:1:151j]
    z=np.maximum(0,1-np.hypot(yy,xx))**3
    return Image.fromarray(np.uint8(z[:,:,None]*np.asarray(col)*.55)).resize((780,780))

def halo(im,x,y,col):
    blit(im,x,y,haze(col))

def lattice(im,t,cx,cy,size,turn,twist=True,amount=1.,collapse=0,mode=False,shimmer=False):
    """H5 display coordinates with actual X,Y connections, or a commuting control."""
    d=ImageDraw.Draw(im)
    pts={}
    co,si=cos(turn),sin(turn)
    for i in range(5):
        val=.5+.5*cos(tau*i/5-12*t)
        for j in range(5):
            for k in range(5):
                a,b,c=i-2,j-2,k-2
                u=co*a+si*b
                dep=co*b-si*a
                v=.929*c+.37*dep
                z=.929*dep-.37*c
                scale=1/(1-.049*z)
                dist=sqrt(a*a+b*b+c*c)
                lum=val if mode else .5+.5*cos(2.5*dist-14*t)
                dx=size*scale*u
                dy=size*scale*v
                if shimmer:
                    dx+=size*.10*lum*sin(tau*t+c)
                    dy+=size*.12*lum*cos(tau*t+a)
                x=cx+dx*(1-collapse)+collapse*size*2.65*a
                y=cy+dy*(1-collapse)+collapse*size*(.70-1.40*val)
                pts[i,j,k]=(x,y,z,lum,scale)
    # The closure edges are dimmer so that the foreground is readable.
    for (i,j,k),(x,y,z,v,s) in pts.items():
        for up,to in enumerate([((i+1)%5,j,k),(i,(j+1)%5,(k+i*twist)%5)]):
            u,w,z1,v1,s1=pts[to]
            q=(.35+.32*(v+v1))*(.68+.055*(z+z1))*amount
            if (i==4 and not up) or (up and j==4):q*=.37
            if up and twist and i and (j+i)%5==0:q*=.58
            col=mix(B,A if up else C,q*.54)
            d.line((x,y,u,w),col,max(1,int(size/42)))
    if mode and size==72:
        # Highlight the Y orbit at x=1, from z=2. Both controls use the
        # same x-only amplitude despite tracing a different five-cycle.
        links=[pts[1,j,(j+2)%5 if twist else 2][:2] for j in range(5)]
        d.line(links+[links[0]],fill=A,width=6)
    for key,(x,y,z,v,s) in sorted(pts.items(),key=lambda a:a[1][2]):
        if collapse>.93 and key[1:]!=(2,2):continue
        if not(-90<x<W+90 and -90<y<H+90):continue
        col=C if v<.72 else A
        if mode and size==72 and key[0]==1 and key[2]==((key[1]+2)%5 if twist else 2):
            col=F
        radius=size*(.063+.095*v)*s*(1+.086*z)*amount
        if collapse:
            if key[1:]==(2,2):
                radius=radius*(1-collapse)+size*(.2+.09*v)*collapse
            else:
                radius*=1-ease((collapse-.33)/.60)
        if radius>.45:
            dot(im,x,y,radius,col)

def wave(im,t,amp=1.,hue=C):
    # Low camera looking across a travelling radial displacement field.
    d=ImageDraw.Draw(im)
    n=155
    x=np.linspace(-15,15,n)
    rad=1+11*t
    for j in range(42):
        z=9-j*.43
        k=1/(1+.047*z)
        xx=x+1.8*sin(.87*t+z*.13)
        r=np.sqrt(xx**2+z*z)
        envelope=np.exp(-.043*(r-rad)**2)
        elev=1.2*envelope*np.cos(2.38*(r-rad))
        u=960+x*k*103
        v=425-35*k*z-96*k*elev
        sh=amp*(.26+.74*(j/42))
        d.line(list(zip(u,v)),mix(B,hue,sh*.50),1 if j<17 else 2)
        for i in range(0,n,4):
            if 0<u[i]<W:
                q=sh*(.37+.63*envelope[i])
                c=A if elev[i]>.60 else hue
                rr=max(1,round(q*4))
                d.ellipse((u[i]-rr,v[i]-rr,u[i]+rr,v[i]+rr),mix(B,c,q))
                if rr>=3 and elev[i]>.4:dot(im,u[i],v[i],rr,c)

def opening(im,t):
    d=ImageDraw.Draw(im)
    # Pull out from a single selected site, then trace a pulse through the field.
    a=ease(t/.51)
    b=ease((t-.43)/.39)
    wave(im,t*.92,.24+.75*b)
    zoom=109+330*(1-a)**2
    lattice(im,t,960,418,zoom,-.78+1.8*t,amount=1-.78*b,shimmer=True)
    if b>.01:
        halo(im,960,426,C)
        for n in range(3):
            v=(t-.43)*3.3-n*.45
            if 0<v<1.5:
                rr=60+530*v
                col=mix(B,C,.8*b*(1-v/1.5))
                d.ellipse((960-rr,426-rr*.28,960+rr,426+rr*.28),outline=col,width=3)
        dot(im,960,426,8+20*b,A)

def chip(d,im,x,y,q,phase):
    # Repeated bank of 32 processors, deliberately schematic.
    col=mix(D,C,q)
    for j in range(8):
        a=-44+12*j
        for h in [-1,1]:
            d.line((x+a,y+h*53,x+a,y+h*64),mix(D,M,q*.62),5)
            d.line((x+h*65,y+a,x+h*79,y+a),mix(D,M,q*.62),5)
    d.rounded_rectangle((x-65,y-53,x+65,y+53),10,fill=mix((9,23,41),(12,62,78),q),outline=col,width=3)
    for j in range(5):
        for k in range(4):
            xx=x+(j-2)*21
            yy=y+(k-1.5)*21
            f=.5+.5*sin(j*.82-k*.58-phase)
            d.rectangle((xx-8,yy-8,xx+8,yy+8),mix(D,C,q*(.17+.77*f)))
    if q>.25:dot(im,x+54,y-42,6,A)

def compute(im,t):
    d=ImageDraw.Draw(im)
    if t<.58:
        for j in range(4):
            for k in range(8):
                x,y=960+(k-3.5)*193,455+(j-1.5)*160
                q=ease((t-.009*(j*8+k))/.072)
                chip(d,im,x,y,q,34*t+j+k)
        label(d,960,81,"32 GPUs",1,F,68)
    if t>.42:
        world=sky().copy()
        wave(world,(t-.42)*1.55)
        halo(world,960,407,A)
        dd=ImageDraw.Draw(world)
        for j in range(3):
            x=960+(j-1)*132
            y=425-56*sin(18*t-.85*j)
            dot(world,x,y,17,A)
            dd.ellipse((x-37,y-37,x+37,y+37),outline=A,width=3)
        label(dd,960,99,"Local detector",ease((t-.62)/.1),F,53)
        if t<.58:world=Image.blend(im,world,ease((t-.42)/.16))
        im.paste(world)

def hidden(im,t):
    d=ImageDraw.Draw(im)
    # First a common value per x slice. Change the internal edges, preserve x.
    a=ease((t-.18)/.25)
    b=ease((t-.49)/.21)
    if t<.7:
        lattice(im,t,960,371,102,-.61+t,collapse=a,mode=True)
    label(d,960,786,"125 internal sites",1-ease((t-.14)/.095),M,51)
    label(d,960,650,"Five groups of 25",ease((t-.30)/.12)*(1-b),F,49)
    if b:
        world=sky().copy()
        dd=ImageDraw.Draw(world)
        for x,twist in [(495,True),(1425,False)]:
            lattice(world,t,x,299,72,-.85+.57*(t-.48),twist=twist,mode=True)
            label(dd,x,595,"Twisted links" if twist else "Untwisted links",1,M,41)
            pts=[(x+(j-2)*123,732-55*cos(tau*j/5-12*t)) for j in range(5)]
            dd.line(pts,fill=D,width=6)
            for j,(u,v) in enumerate(pts):
                val=.5+.5*cos(tau*j/5-12*t)
                dot(world,u,v,16+7*val,C if val<.72 else A)
        label(dd,960,720,"=",1,F,84)
        im.paste(world if b==1 else Image.blend(im,world,b))

@lru_cache(1)
def dust():
    rng=np.random.default_rng(299)
    a=rng.normal(size=(1800,3))
    return a/np.sqrt((a*a).sum(1)[:,None]) * rng.random((len(a),1))**.69

def closing(im,t):
    d=ImageDraw.Draw(im)
    b=ease((t-.39)/.22)
    wave(im,1.3*t,.46-.27*b)
    if b<1:
        lattice(im,t,960,412,112+45*b,-.93+2.1*t,amount=1-b,shimmer=True)
    if b:
        q=(t-.39)*2.6
        other=sky().copy()
        wave(other,t*1.3,.16)
        dd=ImageDraw.Draw(other)
        # Clock trajectory, coincident expanding fronts, localized rotating core.
        cx,cy=322+93*sin(q*2.8-2),385
        halo(other,cx,cy,C)
        for j in range(12):
            a=tau*j/12
            dd.line((cx+140*cos(a),cy+140*sin(a),cx+162*cos(a),cy+162*sin(a)),M,5)
        for v in range(2):
            a=q*8/(1+v*4)-pi/2
            l=125-32*v
            dd.line((cx,cy,cx+l*cos(a),cy+l*sin(a)),C if not v else M,9)
        dd.ellipse((cx-175,cy-175,cx+175,cy+175),outline=C,width=5)
        dot(other,cx,cy,12,A)
        for j in range(4):
            s=(q*.71+j*.25)%1
            for offset,colour in [(-4,C),(4,A)]:
                r=13+236*s+offset
                dd.ellipse((960-r,cy-r,960+r,cy+r),outline=mix(B,colour,sin(s*pi)**.57),width=4)
        dot(other,960,cy,16,F)
        xx=1600
        halo(other,xx,cy,A)
        a=dust()
        x,y,z=a.T
        ro=2*q+2*z
        u=xx+203*(np.cos(ro)*x+np.sin(ro)*y)
        v=cy+170*(-.44*np.sin(ro)*x+.44*np.cos(ro)*y+z*.8)
        for j,(x1,y1) in enumerate(zip(u,v)):
            col=A if j%4 else C
            if j%13==0:dot(other,x1,y1,4,col)
            else:dd.ellipse((x1-2,y1-2,x1+2,y1+2),fill=col)
        for j,title in enumerate(["Moving clocks","One speed limit","Lasting matter"]):
            label(dd,320+j*640,697,title,ease((t-.48-.13*j)/.1),F,50)
        im.paste(other if b==1 else Image.blend(im,other,b))

def render(i,t):
    im=sky().copy()
    {0:opening,1:compute,13:hidden,14:closing}[i](im,t)
    out=Image.new("RGB",(1920,1080),B)
    out.paste(im)
    return out
