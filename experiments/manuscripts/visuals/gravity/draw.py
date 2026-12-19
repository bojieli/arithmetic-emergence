"""Generate posters and animations from the repository. Python 3, NumPy, librsvg, FFmpeg."""
from pathlib import Path
from math import sqrt
from html import escape
from subprocess import run
from tempfile import TemporaryDirectory
import numpy as np
import sys

base=Path(__file__).resolve().parent
source=base.parents[2]/'round769'/'distances'
bg='#fcfaf5'; ink='#122f42'; teal='#087f76'; rust='#ba4c2c'
rule='#c4d1cd'; muted='#405966'; pale='#dfefea'; warm='#f7e5d9'
serif='Georgia, serif';sans='Avenir Next, sans-serif'
W=1040; H=720
svg=[]
add=svg.append
def label(x,y,s,n=25,c=ink,anchor='start',bold=False,font=sans):
    add(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{n}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{c}">{escape(str(s))}</text>')
def line(x,y,u,v,c=ink,w=2,dash='none'):
    add(f'<path d="M{x},{y} L{u},{v}" fill="none" stroke="{c}" stroke-linecap="round" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def rect(x,y,w,h,c):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def dot(x,y,r,c=ink,stroke='none',w=0):
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{stroke}" stroke-width="{w}"/>')
def curve(z,c,w=4,dash='none'):
    pts=' '.join(f'{x:.3f},{y:.3f}' for x,y in z)
    add(f'<polyline points="{pts}" stroke-linejoin="round" stroke-linecap="round" stroke="{c}" fill="none" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def head(title,sub):
    svg.clear()
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>')
    label(40,63,title,45,font=serif)
    label(42,105,sub,26,muted)
    line(42,128,998,128)
def raster(path):
    run(['rsvg-convert','-o',str(path)],input=('\n'.join(svg)+'\n</svg>').encode(),check=True)
def movie(name,draw):
    # 96 uniformly timed frames and a 1.2 second pause on final data.
    with TemporaryDirectory() as td:
        folder=Path(td)
        for i in range(96):
            draw(i/95)
            raster(folder/f'{i:03}.png')
        p=(folder/'095.png').read_bytes()
        (base/(name+'.png')).write_bytes(p)
        for i in range(96,111):(folder/f'{i:03}.png').write_bytes(p)
        target=base/(name+'.gif')
        run(['ffmpeg','-loglevel','error','-y','-framerate','12','-i',str(folder/'%03d.png'),'-filter_complex','split[a][b];[a]palettegen=max_colors=160:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle','-loop','0',str(target)],check=True)
        assert target.stat().st_size<5000000
def load():
    def read(tag):
        a=np.loadtxt(source/f'tour_{tag}_.04_760_2.txt')
        return a[a[:,2]==36].reshape(761,-1,8)
    ref=read('iso')[560:,0]
    w=np.polyfit(ref[:,0],ref[:,6],1)[0]
    d=np.arange(200,321,20)
    accelerations=[]
    for D in d:
        a=read(f'pair{D}')
        if D==200:two=a[:,:,3]
        t=a[560:,0,0];u=t-t.mean()
        Y=a[560:,0,3]-a[560:,1,3]
        X=np.c_[np.ones_like(t),u,u*u/2,np.sin(2*w*t),np.cos(2*w*t)]
        accelerations.append(1e6*np.linalg.lstsq(X,Y,rcond=None)[0][2])
    fit=-np.polyfit(np.log(d),np.log(accelerations),1)[0]
    assert abs(fit-2.01582613)<1e-7
    np.savetxt(base/'acceleration.csv',np.c_[d,accelerations],delimiter=',',header='initial_distance,relative_acceleration_times_1e6',comments='',fmt=['%d','%.9f'])
    np.savetxt(base/'centers.csv',np.c_[np.arange(761),two,200+two[:,1]-two[:,0]],delimiter=',',header='time,left_displacement,right_displacement,separation',comments='',fmt=['%d','%.9f','%.9f','%.9f'])
    return d,accelerations,fit,two
def gravity(f):
    head('Two cores accelerate toward each other','Measured axial centers  ·  Initial separation 200  ·  Motion enlarged 30×')
    t=round(760*f)
    a,b=two[t]
    y=205
    label(520,180,f'Time  {t}',29,ink,'middle',True)
    line(90,y,950,y,rule)
    for x0,dx in [(120,a),(920,b)]:
        x=x0+dx*120
        dot(x0,y,25,bg,teal,2)
        line(x0,y,x,y,teal,5)
        dot(x,y,22,teal)
        dot(x,y,8,bg)
    label(520,258,f'Separation   {200+b-a:.3f}',34,teal,'middle',True)
    line(42,294,998,294,rule)
    label(42,342,'Distance between centers',29,ink,bold=True)
    label(554,342,'Closing acceleration × 10⁶',29,ink,bold=True)
    line(520,320,520,627,rule)
    xx=lambda t:114+361*t/760
    yy=lambda D:395+36*(200-D)
    rect(xx(560),395,xx(760)-xx(560),180,pale)
    for v in [200,198,196,195]:
        line(114,yy(v),475,yy(v),rule)
        label(101,yy(v)+8,v,23,muted,'end')
    for v in [0,280,560,760]:
        label(xx(v),607,v,23,muted,'middle')
    label(295,644,'Simulation time',25,ink,'middle')
    trace=[(xx(j),yy(200+r-l))for j,(l,r) in enumerate(two[:t+1])]
    if t:curve(trace,teal,4)
    dot(*trace[-1],8,teal)
    xg=lambda d:603+(d-200)*365/120
    yg=lambda a:395+180*(18-a)/12
    for v in [6,12,18]:
        line(603,yg(v),968,yg(v),rule)
        label(589,yg(v)+8,v,23,muted,'end')
    for v in [200,240,280,320]:label(xg(v),607,v,23,muted,'middle')
    label(788,644,'Initial separation D',25,ink,'middle')
    A=2*.712768189823743**3*.8879636367810232*1e6
    curve([(xg(d),yg(A/d**2))for d in range(200,321)],rust,3.5)
    for di,ai in zip(D,acc):dot(xg(di),yg(ai),8,ink,bg,2)
    rect(784,374,210,48,bg)
    label(980,410,'Fit to 1 / Dᵖ',24,muted,'end')
    label(980,446,f'p = {power:.3f}',29,ink,'end',True)
    rect(42,675,24,22,pale)
    label(80,694,'Fit window 560–760',23,muted)
    dot(411,686,7,ink)
    label(429,694,'Seven runs',23,ink)
    line(641,685,686,685,rust,4)
    label(700,694,'Inverse-square prediction',23,rust)
def light(f):
    head('The scalar field leaves a light ray straight','Analytic exterior paths  ·  Same incoming direction and impact parameter')
    x0=80;xc=478;yc=401;y0=244;b=yc-y0
    # x,y in pixels, positive physical y points upward. First-order weak-field point lens.
    def bent(x):
        u=(x-xc)/b
        return y0+.14*b*(sqrt(1+u*u)+u)
    for r in [60,106,152,198,244]:
        dot(xc,yc,r,'none',rule,1.8)
    dot(xc,yc,32,ink)
    label(xc,yc+8,'M',24,bg,'middle',True)
    line(388,yc,xc-33,yc,muted,2,'4 5')
    line(395,y0+6,395,yc,muted,2)
    line(387,y0+6,403,y0+6,muted,2)
    line(387,yc,403,yc,muted,2)
    dot(375,326,17,bg)
    label(375,335,'b',29,ink,'middle',font=serif)
    label(54,174,'Scalar model',30,teal,bold=True)
    label(54,207,'No deflection',25,teal)
    label(984,174,'General relativity',30,rust,'end',True)
    label(984,207,'Weak-field bending',25,rust,'end')
    line(x0,y0,966,y0,teal,2,'6 9')
    curve([(x,bent(x)) for x in range(x0,967,2)],rust,2,'6 9')
    x=x0+886*f
    curve([(z,bent(z)) for z in np.linspace(x0,x,120)],rust,5)
    line(x0,y0,x,y0,teal,5)
    dot(x,bent(x),12,rust,bg,2)
    dot(x,y0,10,teal,bg,2)
    label(43,536,'Conformal metric',25,teal,bold=True)
    label(43,578,'g = ρ² η',36,ink,font=serif)
    label(43,616,'Angle = 0',29,ink)
    label(996,536,'Weak point lens',25,rust,'end',True)
    label(996,578,'Angle ≈ 4GM / (bc²)',31,ink,'end',font=serif)
    label(996,616,'Bending exaggerated',24,muted,'end')
    line(42,650,998,650,rule)
    label(520,693,'b is the impact parameter. Markers track horizontal position.',24,muted,'middle')
def dimensions():
    head('Which dimensions fit the interaction?','A shared conformal metric for angular motion and potential energy')
    label(520,179,'p = 2D / (D − 2)',34,ink,'middle',True)
    label(520,219,'D counts space and time. The potential has degree p.',25,muted,'middle')
    line(520,256,520,645,rule)
    for i,(title,col,count) in enumerate([('Quartic  ·  p = 4',teal,3),('Sextic  ·  p = 6',rust,2)]):
        x=264+512*i
        label(x,276,title,31,col,'middle',True)
        def pos(a,b,d):
            if count==3:return x+95*(a-1)-40*(b-1),438+9*(a-1)+29*(b-1)-90*(d-1)
            return x+46*(a-b),438+33*(a+b-3)
        nodes=[(a,b,d)for d in range(3 if count==3 else 1)for a in range(3 if count==3 else 4)for b in range(3 if count==3 else 4)]
        for a,b,d in nodes:
            for axis in range(count):
                p=[a,b,d]
                if p[axis]==(2 if count==3 else 3):continue
                p[axis]+=1
                line(*pos(a,b,d),*pos(*p),col if count==2 or b==2 or (axis==1 and d==2) or (axis==2 and a==2) or (axis==0 and d==2) else '#83b9b1',2.6)
        for p in nodes:dot(*pos(*p),5.5,col,bg,1.2)
        label(x,618,f'{count} spatial dimensions',29,ink,'middle',True)
        label(x,650,f'D = {count+1}',25,muted,'middle')
    label(520,699,'Compatibility alone does not explain why space has three dimensions.',24,ink,'middle')
if __name__=='__main__':
    D,acc,power,two=load()
    dimensions();raster(base/'dimensions.png')
    for name,draw in [('gravity',gravity),('light',light)]:
        if '--quick' in sys.argv:
            draw(1);raster(base/(name+'.png'))
        else: movie(name,draw)
