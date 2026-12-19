"""Three 12-second inserts. Run with Pillow and NumPy, no network access.

0. Recompute the two uniform lines and R962 labels 3,15 via the project's
   manuscript solver. Interpolate displacements between 97 recorded times.
   The tile rows show the first 32 coefficients and are not a position axis.
1. Replay R1169 phase launch and cubic steering (blind.py, test.py) at
   speed .5 for the first 72 simulation units of the peak interval.
   Plot cos(phase) using the measured field on the shared path. Bar lengths
   are peak pair gaps from the two complete h=.5 endpoint scans in blind.log.
2. R769 positions and accelerations from the two manuscript CSVs. R777
   light analogue vs weak GR lens with the deflection exaggerated. Ray
   progress is diagrammatic, unrelated to the elapsed time of the pair.
"""
from pathlib import Path
from functools import lru_cache
import contextlib,io,runpy,re,sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[2]
VIS=ROOT/'manuscripts/visuals'
BG='#071421'
T='#54E2C3'
G='#FFBA73'
W='#EFF7F8'
M='#A5BDCB'
LINE='#294253'

@lru_cache(None)
def font(size,weight):
    return ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',size,index=weight)

def text(d,x,y,s,n=38,col=W,bold=2,at='lm'):
    d.text((x,y),s,fill=col,font=font(n,bold),anchor=at)

def base(title):
    im=Image.new('RGB',(1920,1080),BG)
    d=ImageDraw.Draw(im)
    text(d,105,89,title,72,W,2)
    d.line((106,164,1814,164),LINE,3)
    return im,d

def dot(d,x,y,r,c,inside=None):
    d.ellipse((x-r,y-r,x+r,y+r),fill=inside or c,outline=c,width=4)

def mix(a,b,t):
    return tuple(round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in [1,3,5])

def clip(t):
    return max(0,min(1,t))

def ease(t):
    t=clip(t)
    return t*t*(3-2*t)

@lru_cache(None)
def pulses():
    old=sys.path[:]
    try:
        gen=runpy.run_path(str(VIS/'speed/simulate.py'))
        with contextlib.redirect_stdout(io.StringIO()):
            u,_,times,bonds=gen['generate']()
    finally:
        sys.path[:]=old
    # Common spatial extent, horizontal coordinate = cell index.
    return u[:,:,1400:16600:12].copy(),np.sqrt(np.array(bonds)[:,:32]),gen['c']

@lru_cache(None)
def speed_bg():
    _,b,c=pulses()
    im,d=base('Can different local speeds give one limit?')
    for y,title,sub,col in [(218,'Uniform lines','0.45 and 1.45',G),(531,'Arithmetic sequences','Local speeds from 0.45 to 1.45',T)]:
        text(d,110,y,title,45,col)
        text(d,1810,y,sub,38,M,5,'rm')
    for j,y in enumerate((343,451,656,764)):
        text(d,110,y-31,'ABAB'[j],36,W)
        d.line((178,y,1810,y),LINE,3)
        for k,v in enumerate(b[j]):
            x=175+k*9
            d.rounded_rectangle((x,y-52,x+6,y-18),2,mix('#2C4556',G if j<2 else T,.22+.78*(v-.45)))
    d.line((107,487,1812,487),LINE,2)
    return im

def speed(t):
    u,_,c=pulses()
    im=speed_bg().copy()
    d=ImageDraw.Draw(im)
    a=clip((t-.035)/.715)*96
    k=min(int(a),95)
    h=u[:,k]*(1-(a-k))+u[:,k+1]*(a-k)
    x=np.linspace(495,1790,h.shape[-1])
    for j,y in enumerate((343,451,656,764)):
        col=G if j<2 else T
        z=y-78*h[j]
        points=list(zip(x,z))
        d.polygon([(495,y)]+points+[(1790,y)],fill=mix(BG,col,.20))
        d.line(points,fill=col,width=5,joint='curve')
        i=h[j].argmax()
        dot(d,int(x[i]),int(z[i]),8,col)
    if t>.57:
        a=ease((t-.57)/.13)
        text(d,1470,610,'Common limit',34,mix(BG,M,a))
        text(d,1470,709,f'{c:.5f}',65,mix(BG,T,a),0)
    return im

@lru_cache(None)
def clocks():
    folder=ROOT/'round1169/observer'
    log=(folder/'blind.log').read_text().split('mode 0')[0]
    rows=re.findall(r'W-L whole \S+ peak (\S+) (\d+) (\d+)',log)
    peaks=[float(r[0]) for r in rows[:2]]
    assert np.allclose(peaks,[481.94603,169.57219])
    start=int(rows[0][1])
    time=np.arange(start+73)
    h=.5
    origin=h*time
    phases=[];e=[];v=[]
    for tag in ('1141-axial','1147-wide'):
        with np.load(ROOT/'round1166/shared'/(tag+'.npz')) as f:
            q=f['q'][:len(time)].copy()
        with np.load(folder/(tag+'.npz')) as f:
            e.append(f['e'][:len(time)].copy())
        k=np.angle(q[1,36]*q[1,34].conjugate())/(2*h)
        omega=np.angle(q[0,36]*q[2,34].conjugate())/2
        v.append(k/omega)
        phases.append(q)
    assert np.allclose(v,[.4996330348052015,.4997223901799211])
    # Common trajectory, delayed mean centroid displacement with cubic interpolation.
    E=np.mean(e,axis=0)
    p=np.zeros(len(time))
    speed=np.mean(v)
    for i in range(2,len(time)-1):
        error=0.
        if i>=480:
            w=i-480
            a=36+(p[w]-origin[w])/h
            j=int(a);f=a-j
            z=E[w]
            error=(-f*(f-1)*(f-2)*z[j-1]+3*(f+1)*(f-1)*(f-2)*z[j]-3*(f+1)*f*(f-2)*z[j+1]+(f+1)*f*(f-1)*z[j+2])/6
        speed=max(-.65,min(.65,speed+.007/120**2*error))
        p[i+1]=p[i]+max(-.65,min(.65,speed+.15/120*error))
    x=36+(p-origin)/h
    j=x.astype(int)
    f=x-j
    def phase(q):
        a=sum(q[time,j+k]*np.prod([(f-l)/(k-l) for l in range(-3,5) if k!=l],axis=0) for k in range(-3,5))
        return np.unwrap(np.angle(a))[-73:]
    return p[-73:],np.array([phase(q) for q in phases]),peaks

@lru_cache(None)
def clock_bg():
    im,d=base('How closely do two clocks agree?')
    text(d,105,233,'One detector path',46,T)
    text(d,110,294,'Two separate wave simulations',35,M,5)
    d.line((1130,214,1130,791),LINE,3)
    for y,s in [(486,'L'),(656,'W')]:
        text(d,110,y,s,40,W)
        d.line((185,y,1045,y),LINE,3)
    d.line((185,371,1045,371),LINE,3)
    text(d,110,778,'Measured oscillations at half wave speed',34,M,5)
    text(d,1207,233,'Peak timing gap',46,W)
    text(d,1209,294,'After calibration at rest',35,M,5)
    return im

def timing(t):
    path,phase,peaks=clocks()
    im=clock_bg().copy()
    d=ImageDraw.Draw(im)
    a=clip((t-.02)/.61)
    # Position scale is independent of the time axis for the plots below.
    x=np.interp(a*72,np.arange(73),path)
    now=185+860*(x-path[0])/(path[-1]-path[0])
    d.line((185,371,now,371),T,5)
    dot(d,now,371,14,T)
    text(d,1040,233,f'x = {x:.1f}',37,W,5,'rm')
    tau=np.linspace(0,a*72,max(2,int(500*a)))
    xx=185+860*tau/72
    for n,(y,col) in enumerate([(486,T),(656,G)]):
        ys=y-64*np.cos(np.interp(tau,np.arange(73),phase[n]))
        d.line(list(zip(xx,ys)),col,6,joint='curve')
        dot(d,xx[-1],ys[-1],9,col)
    for n,(y,r) in enumerate([(402,'50% of wave speed'),(590,'30% of wave speed')]):
        a=ease((t-.43-n*.15)/.135)
        text(d,1208,y,r,35,M)
        d.rounded_rectangle((1210,y+49,1775,y+104),radius=9,fill=LINE)
        if a:
            d.rounded_rectangle((1210,y+49,1210+max(2,565*a*peaks[n]/500),y+104),radius=8,fill=G)
        text(d,1785,y+152,f'{peaks[n]:.0f} ppm',44,mix(BG,W,a),0,'rm')
    text(d,1210,789,'ppm = parts per million',33,M,5)
    return im

@lru_cache(None)
def grdata():
    return tuple(np.loadtxt(VIS/'gravity'/f,delimiter=',',skiprows=1).T for f in ('centers.csv','acceleration.csv'))

@lru_cache(None)
def gravity_bg():
    im,d=base('Can attraction explain gravity?')
    d.line((947,214,947,786),LINE,3)
    text(d,109,231,'Simulated attraction',46,T)
    text(d,110,293,'Motion enlarged 30 times',35,M,5)
    text(d,1010,231,'Light paths in theory',46,W)
    text(d,1010,293,'Bending exaggerated',35,M,5)
    for x in (166,835):
        dot(d,x,403,42,LINE,BG)
    for r in (204,152,100):
        d.ellipse((1400-r,607-r,1400+r,607+r),outline=LINE,width=2)
    dot(d,1400,607,44,M,'#1A3548')
    text(d,1400,607,'M',37,W,0,'mm')
    text(d,1010,371,'Scalar wave',37,T)
    text(d,1010,739,'General relativity',35,G)
    text(d,110,582,'Closing acceleration',36,W)
    text(d,110,638,'Seven distances',35,M,5)
    text(d,110,696,'Fit',35,M,5)
    return im

def gravity(t):
    (times,left,right,sep),(ds,acc)=grdata()
    im=gravity_bg().copy()
    d=ImageDraw.Draw(im)
    a=clip((t-.03)/.72)
    j=a*760
    pos=lambda z:np.interp(j,times,z)
    for x,z in [(166,left),(835,right)]:
        now=x+669/200*30*pos(z)
        d.line((x,403,now,403),T,5)
        dot(d,now,403,37,T)
    text(d,110,497,f'Separation   {pos(sep):.2f}',42,W)
    # Full-sample fit is static. Screen maps are linear in distance and acceleration.
    slope,intercept=np.polyfit(np.log(ds),np.log(acc),1)
    x=np.linspace(200,320)
    xy=lambda x,y:list(zip(538+(x-200)*2.6,757-y*10))
    d.line((530,565,530,757,871,757),LINE,3)
    d.line(xy(x,np.exp(intercept)*x**slope),M,3)
    for q,r in xy(ds,acc):dot(d,q,r,8,T)
    text(d,538,789,'200',30,M,5,'mm')
    text(d,848,789,'320',30,M,5,'mm')
    text(d,695,789,'Distance',30,M,5,'mm')
    text(d,110,756,f'1 / distance',39,W)
    text(d,331,738,f'{-slope:.3f}',28,W)
    # y = 2GM/(bc²) × (r+x). Chosen coefficient .16 and impact parameter 183 pixels.
    x=np.linspace(1016,1016+780*a,380)
    y=424+.16*(np.hypot(x-1400,183)+x-1400)
    d.line((1016,424,1796,424),LINE,2)
    d.line(list(zip(x,y)),G,6)
    d.line((1016,424,x[-1],424),T,6)
    dot(d,x[-1],y[-1],10,G)
    dot(d,x[-1],424,10,T)
    if t>.48:text(d,1795,371,'0° deflection',37,mix(BG,T,ease((t-.48)/.18)),2,'rm')
    return im

def render(scene,t):
    return (speed,timing,gravity)[scene](clip(t))

if __name__=='__main__':
    import time
    out=Image.new('RGB',(1536,1296))
    for i in range(3):
        for j,f in enumerate((.24,.89)):
            im=render(i,f)
            assert im.mode=='RGB' and im.size==(1920,1080)
            assert im.crop((0,840,1920,1080)).getcolors()==[(1920*240,(7,20,33))]
            out.paste(im.resize((768,432),Image.Resampling.LANCZOS),(768*j,432*i))
        start=time.perf_counter()
        for t in np.linspace(0,1,64):
            render(i,t)
        print('scene',i,'mean ms',1000*(time.perf_counter()-start)/64)
    out.save(Path(__file__).with_name('physics-preview.jpg'),quality=95)
