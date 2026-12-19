"""Render the same fixed-volume comparisons directly from recorded fields."""
from analysis import *
from html import escape
navy='#18324a';gray='#526577';teal='#00756a';rust='#ad4829';pale='#f2f6f6';grid='#cddadb'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1320" height="950" viewBox="0 0 1320 950" font-family="Arial, sans-serif">','<rect width="1320" height="950" fill="'+pale+'"/>']
def label(x,y,s,color=navy,size=21,bold=False,anchor='start'):
    svg.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(str(s))}</text>')
def line(points,color=navy,width=2,dash=False):
    points=' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
    svg.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{"8 7" if dash else "none"}"/>')
def axes(origin,title,xt,yt,caption,xlim=None,ylim=None):
    ox,oy=origin;w,h=510,235
    label(ox-55,oy-24,title,navy,25,True)
    a,b=xlim or (min(xt),max(xt));l,r=ylim or (min(yt),max(yt))
    X=lambda x:ox+w*(x-a)/(b-a)
    Y=lambda y:oy+h*(r-y)/(r-l)
    for x in xt:
        line([(X(x),oy),(X(x),oy+h)],grid,1)
        label(X(x),oy+h+28,f'{x:g}',gray,19,False,'middle')
    for y in yt:
        line([(ox,Y(y)),(ox+w,Y(y))],grid,1)
        label(ox-12,Y(y)+6,f'{y:g}',gray,19,False,'end')
    label(ox+w/2,oy+h+58,caption,gray,20,False,'middle')
    def chart(pts,color,dash=False,width=3):
        assert all(a-1e-9<=x<=b+1e-9 and l-1e-9<=y<=r+1e-9 for x,y in pts),(title,min(y for x,y in pts),max(y for x,y in pts))
        line([(X(x),Y(y)) for x,y in pts],color,width,dash)
    return chart
def legend(x,y,title,color,dash=False):
    line([(x,y-7),(x+39,y-7)],color,4,dash);label(x+50,y,title,color,22,True)
label(42,48,'A moving center can survive after the core disperses',navy,36,True)
label(44,85,'Five counters  ·  500 × 500 × 1000 sites  ·  Initial amplitude 0.2  ·  Coupling 0.001',gray,22)
legend(48,128,'Upper',teal);legend(202,128,'Lower',rust);legend(363,128,'W launch',navy);legend(548,128,'X launch',navy,True)
label(789,128,'All radii and times use physical units.',gray,21)
runs={}
for band in ('upper','low'):
 for axis in ('W','X'):
    name='p2'+band+axis+'1'
    c,a,_=moments(name);_,_,p,_=read(name)
    runs[band,axis]=(c,a,p)
xt=(0,360,720,1080,1440)
A=axes((103,198),'A   Signed action inside the moving core',xt,(0,.25,.5,.75,1),'Time',xlim=(0,1446.4),ylim=(0,1.04))
B=axes((745,198),'B   Speed error vs. prediction (%)',xt,(-6,-3,0,3,6),'Time, sampled over 40 ticks',xlim=(0,1446.4),ylim=(-6,6))
D=axes((745,592),'D   Axial intensity density at final time',(-80,-40,0,40,80),(0,.02,.04,.06),'Distance from the moving center',xlim=(-100,100),ylim=(0,.07))
C=axes((103,592),'C   Largest fifth-step drift, ×10⁻⁷',xt,(0,.4,.8,1.2),'Time',xlim=(0,1446.4),ylim=(0,1.32))
for (band,axis),(c,a,p) in runs.items():
    color=teal if band=='upper' else rust
    pts=sorted(j for j in a if not j%8);dash=axis=='X'
    A([(.2*t,a[t]['core']) for t in pts],color,dash,2.7)
    B([(.2*t,100*(speed(a,t-40,t)/c['speed']-1)) for t in pts if t and not t%40],color,dash,2.6)
    C([(.2*t,max(a[t]['leak'])*1.e7) for t in pts],color,dash,2.7)
    if axis=='W':
        for j in ([0,7232] if band=='upper' else [7232]):
            z=fsum(v[0] for v in p[j]);n=c['n'];L=.2*n
            d=sorted((remainder(.2*i-a[j]['wrapped'],L),v[0]/(.2*z)) for i,v in enumerate(p[j]))
            D(d,color if j else gray,not j,2.4)
label(46,931,'Panel D shows W launches. Gray dashes mark the initial profile. Velocity is measured after unwrapping the center.',gray,21)
svg.append('</svg>')
Path('packet.svg').write_text('\n'.join(svg)+'\n')
