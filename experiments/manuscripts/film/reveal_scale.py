"""Scenes 5–7. Curves are schematics. Ratios are peak fractional charge
deviation before / after halving launch amplitudes in R1160 and R1163.
Intermediate frames that add sites or a mode illustrate a change of experiment.
"""
from functools import lru_cache
from math import sin, cos, tau
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops
try:
    from . import scaling
except ImportError:
    import scaling

B=(8,17,35)
C=(76,233,226)
A=(255,181,79)
F=(243,250,255)
M=(171,201,225)
D=(41,79,107)
Q=np.linspace(0,tau,801)
S=np.sin(Q)
K=-np.cos(Q)

def mix(a,b,u):
    return tuple(round(x+(y-x)*u) for x,y in zip(a,b))

def ease(t,a,b):
    u=max(0,min(1,(t-a)/(b-a)))
    return u*u*(3-2*u)

@lru_cache(None)
def face(n):
    return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',n)

def text(im,x,y,s,n,ink=F,a=1):
    if a>0:
        d=ImageDraw.Draw(im)
        d.text((x,y),s,anchor='mm',font=face(n),fill=mix(B,ink,a))

@lru_cache(1)
def sky():
    y,x=np.mgrid[-1:1:214j,-1:1:480j].astype("f")
    g=np.exp(-2.4*(x*x+y*y))
    im=Image.fromarray(np.uint8(np.array(B)+g[:,:,None]*[7,21,36])).resize((1920,855))
    d=ImageDraw.Draw(im)
    rng=np.random.default_rng(7097)
    for j in range(840):
        u,v=rng.integers((0,0),(1920,855))
        r=1 if not j%10 else 0
        d.ellipse((u-r,v-r,u+r,v+r),fill=mix(B,M,rng.uniform(.09,.43)))
    return im

@lru_cache(96)
def sprite(r,ink):
    y,x=np.mgrid[-3*r:3*r,-3*r:3*r].astype('f')/r
    z=x*x+y*y
    halo=.39*np.exp(-.68*z)+.7*np.exp(-3*z)+.32*np.exp(-.42*x*x-42*y*y)
    core=np.clip(1.3-2.5*z,0,1)
    return Image.fromarray(np.uint8(np.clip(halo[:,:,None]*ink+255*core[:,:,None],0,255)))

def dot(im,x,y,r,ink=A):
    if r<1:return
    r=round(r);x=round(x-3*r);y=round(y-3*r)
    im.paste(ImageChops.add(im.crop((x,y,x+6*r,y+6*r)),sprite(r,ink)),(x,y))

def line(d,x,y,ink,w=5):
    d.line(list(zip(x.tolist(),y.tolist())),fill=ink,width=w)

def ribbon(d,x,y,col,opacity=1,w=6):
    if opacity<=0:return
    for add,k in [(21,.08),(10,.23),(4,.49),(0,1)]:
        if add and opacity<.22:continue
        line(d,x,y,mix(B,col,k*opacity),w+add)

def orbit(im,x,y,count,values,phase,ghost=None,level=None,caption=True,ink=C):
    # One angle per site. While inserting new sites the previous ones
    # slide to their new angular positions before the next reading.
    n=int(count+.00001);u=max(0,count-n)
    R=261;d=ImageDraw.Draw(im)
    for r in [R-94,R,R+94]:
        d.ellipse((x-r,y-r,x+r,y+r),outline=D if r==R else (21,50,74),width=2)
    for i in range(60):
        a=i*tau/60
        d.line((x+365*sin(a),y-365*cos(a),x+371*sin(a),y-371*cos(a)),fill=D,width=2)
    sites=[]
    for j in range(n+int(u>0)):
        th=tau*j/count
        z=1 if j<n else u
        d.line((x+150*sin(th),y-150*cos(th),x+360*sin(th),y-360*cos(th)),mix(B,D,z),3)
        sites.append((th,z))
    if ghost is not None:
        r=R+ghost(Q)
        line(d,x+r*S,y+r*K,(77,112,139),3)
    r=R+values(Q)
    ribbon(d,x+r*S,y+r*K,ink)
    if level and level[1]>0:
        radius,opacity=level
        rr=R+radius
        d.ellipse((x-rr,y-rr,x+rr,y+rr),outline=mix(B,A,opacity),width=5)
    for th,z in sites:
        r=R+values(th)
        dot(im,x+r*sin(th),y-r*cos(th),z*(18+2*cos(phase-th)))
    if caption:
        k=round((count-1)/2)*2+1
        text(im,x,y-19,str(k),88,F,1-abs(count-k))
        text(im,x,y+47,'sites',39,M)

def chart(im,x,y,w,func,n,ink=C,opacity=1,ghost=None,constant=None,height=130):
    if opacity<.06:return
    d=ImageDraw.Draw(im)
    L=x-w/2
    pp=Q-tau*.5/n
    X=L+Q*w/tau
    d.line((L,y,L+w,y),mix(B,D,opacity),3)
    for j in range(n):
        p=L+(j+.5)*w/n
        d.line((p,y-height,p,y+height),mix(B,(34,66,94),opacity),2)
    if ghost is not None:
        line(d,X,y-ghost(pp),mix(B,(86,122,148),opacity),4)
    ribbon(d,X,y-func(pp),ink,opacity)
    if constant is not None and constant[1]>0:
        yy,alpha=constant
        d.line((L,y-yy,L+w,y-yy),fill=mix(B,A,alpha),width=6)
    for j in range(n):
        dot(im,L+(j+.5)*w/n,y-func(tau*j/n),opacity*(18 if n<10 else 11))

def samples(im,t):
    # Resolve to a static slice so the constant gives the same five readings.
    p=tau*(.18+1.73*(t-.5*max(0,t-.85)**2/.15))
    move=ease(t,.12,.39)
    x=960-495*move
    amp=ease(t,.18,.36)
    level=ease(t,.67,.81)
    value=cos(p)
    # The constant on each spatial slice follows the common sample value.
    f=lambda a:amp*91*np.cos(5*a+p)
    orbit(im,x,422,5,f,p,level=(91*value,level))
    show=ease(t,.327,.42)
    if show:
        g=lambda a:amp*165*np.cos(5*a+p)
        chart(im,1360,431,940,g,5,opacity=show,constant=(165*value,level),height=181)
        for j in range(5):
            xx=1360+(j-2)*188
            text(im,xx,688,f'{amp*value:+.2f}'.replace('-','−'),46,A,ease(t,.33,.45))
        text(im,1360,154,'5 oscillations',52,C,show*(1-ease(t,.65,.73)))
        text(im,1360,154,'Same at every site',52,A,ease(t,.738,.81))

def shrinking(im,t):
    p=tau*(t*1.4+.11)
    change=ease(t,.09,.285)
    f=1-.5*change
    zoom=ease(t,.365,.49)
    # Hold each sampled odd cycle while its measured factor appears.
    marks=(.465,.59,.696,.805)
    n=5+sum(2*ease(t,start,start+.045) for start in marks[1:])
    orbit(im,465,422,n,lambda a:94*f*np.cos(a-p),p,
          ghost=(lambda a:94*np.cos(a-p)) if change>0 else None)
    X=1360
    y=410-65*zoom
    h=187-60*zoom
    chart(im,X,y,922,lambda a:h*f*np.cos(a-p),5,C,1-zoom,
          ghost=lambda a:h*np.cos(a-p),height=h)
    text(im,X,718,'½ amplitude',66,C,change*(1-zoom))
    text(im,X,157,'Measured reduction',53,M,ease(t,.44,.50))
    for j,(count,ratio) in enumerate(scaling.single.items()):
        pos=1015+230*j
        a=ease(t,marks[j],marks[j]+.077)
        if not a:continue
        color=mix(C,A,j/3)
        d=ImageDraw.Draw(im)
        radius=81
        d.ellipse((pos-radius,377-radius,pos+radius,377+radius),outline=mix(B,D,a),width=3)
        for k in range(count):
            q=tau*k/count
            dot(im,pos+radius*sin(q),377-radius*cos(q),a*10,color)
        text(im,pos,377,str(count),58,F,a)
        text(im,pos,576,f'{round(ratio)}×',65,color,a)


def paired(im,t):
    p=tau*(.51+1.35*t)
    add=ease(t,.26,.438)
    n=11+4*ease(t,.22,.38)
    change=ease(t,.671,.785)
    # Blend complete periodic modes while changing experiments. A noninteger
    # frequency would create a jump at the seam.
    def f(a):
        return 46*(np.cos(a-p)+add*((1-change)*np.cos(5*a-2*p)+change*np.cos(6*a-2*p)))
    orbit(im,465,422,n,f,p,ink=mix(C,A,change))
    show=1-ease(t,.198,.283)
    text(im,1360,348,'Single wave',52,C,show)
    text(im,1360,465,'Exponent = sites − 2',72,F,show)
    for j,(k,ratio) in enumerate(scaling.mixed.items()):
        y=239+365*j+164*(1-j)*(1-ease(t,.565,.686))
        col=(C,A)[j]
        a=ease(t,.283,.415) if not j else change
        text(im,1360,y-138,f'1 + {k} oscillations',48,col,a)
        chart(im,1263,y+22,755,lambda b:55*(np.cos(b-p)+np.cos(k*b-2*p)),15,col,a,height=120)
        text(im,1780,y+22,f'{round(ratio)}×',83,col,ease(t,.50+.21*j,.605+.21*j))
    text(im,1360,804,'Error reduction',38,M,ease(t,.46,.55))

def render(i,t):
    im=sky().copy()
    {5:samples,6:shrinking,7:paired}[i](im,max(0.,min(1.,float(t))))
    out=Image.new('RGB',(1920,1080),B)
    out.paste(im)
    return out
