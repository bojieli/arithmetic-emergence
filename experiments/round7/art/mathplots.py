"""Generate article vector figures, Python standard library."""
from pathlib import Path
import json, math
from html import escape
here=Path(__file__).resolve().parent
def read(name):return json.loads((here.parent/name/'results.json').read_text())
N='#18324a'; T='#00756a'; R='#ad4829'; B='#f2f6f6'; G='#bdcfd2'; D='#486175'
def init(title,desc):
    global svg
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="500" viewBox="0 0 1200 500" role="img"><title>{escape(title)}</title><desc>{escape(desc)}</desc>',
         f'<rect width="1200" height="500" fill="{B}"/><g font-family="Arial, Helvetica, sans-serif" fill="{N}">']
    text(38,52,title,35,bold=True)
def save(name):
    (here/(name+'.svg')).write_text('\n'.join(svg+['</g></svg>'])+'\n')
def text(x,y,s,size=24,c=N,a='start',bold=False):
    assert size>=23
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{a}" font-weight="{700 if bold else 400}">{escape(str(s))}</text>')
def line(x1,y1,x2,y2,c=G,w=2,dash=''):
    extra=f' stroke-dasharray="{dash}"' if dash else ''
    svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{extra}/>')
def dot(x,y,c=T,r=6,edge=B,b=2):
    svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{edge}" stroke-width="{b}"/>')
def path(points,c=T,w=4,dash='',fill='none'):
    extra=f' stroke-dasharray="{dash}"' if dash else ''
    coords=' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
    svg.append(f'<polyline points="{coords}" stroke="{c}" stroke-width="{w}" fill="{fill}" stroke-linejoin="round" stroke-linecap="round"{extra}/>')
def arrow(x,y,dx,dy,c=T,s=11):
    z=math.hypot(dx,dy);u,v=dx/z,dy/z
    path([(x+u*s,y+v*s),(x-u*s+v*s*.65,y-v*s-u*s*.65),(x-u*s-v*s*.65,y-v*s+u*s*.65),(x+u*s,y+v*s)],c,1,fill=c)
def route(x,y,a,b,step,c,r=4,sz=9):
    w,h=a*step,b*step
    svg.append(f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#dcece9"/>')
    for j in range(a+1):line(x+j*step,y,x+j*step,y-h)
    for j in range(b+1):line(x,y-j*step,x+w,y-j*step)
    corners=[(x,y),(x+w,y),(x+w,y-h),(x,y-h),(x,y)]
    path(corners,c,4)
    for (u,v),(q,t) in zip(corners,corners[1:]):
        n=round(math.hypot(q-u,t-v)/step)
        for j in range(n):dot(u+(q-u)*j/n,v+(t-v)*j/n,c,r,B,1)
        arrow(u+(q-u)*.5/n,v+(t-v)*.5/n,q-u,t-v,c,sz)
    dot(x,y,N,r+3)
init('A 3 × 2 rectangle records six units of signed area','Three steps along X, two along Y, three back and two down return to the planar origin. The central coordinate is six.')
text(38,93,'The path closes in the plane. Its central coordinate stays shifted.',25,D)
route(125,363,3,2,96,T,6,13)
for x,y,t in [(269,407,'+3 X'),(466,275,'+2 Y'),(269,145,'−3 X'),(72,275,'−2 Y')]:
    text(x,y,t,25,T,'middle',True)
line(545,130,545,425)
text(604,151,'Unwrapped central coordinate z',25,N,'start',True)
z=x=y=0;series=[0]
for cmd in 'XXXYYxxxyy':
    x+=int(cmd=='X')-int(cmd=='x')
    dy=int(cmd=='Y')-int(cmd=='y');y+=dy;z+=x*dy
    series.append(z)
assert (x,y,z)==(0,0,6)
for z in (0,3,6):
    yy=363-z*27
    line(652,yy,1132,yy);text(632,yy+8,z,23,D,'end')
pts=[(652+48*i,363-z*27) for i,z in enumerate(series)]
path(pts,R,5)
for x,y in pts:dot(x,y,R,6)
for j in (0,3,5,8,10):text(652+48*j,400,j,23,D,'middle')
text(900,433,'Step',23,D,'middle')
text(38,472,'Only the upward steps contribute. Each adds 3, so the endpoint is Z⁶.',26,N,'start',True)
save('rectangle')

rows=read('dimension')['periods']
init('The measured dimension depends on radius','Doubling exponents for the same word metric with unbounded, 64-period and trivial central memory.')
text(38,94,'Volume dimension   log₂[V(2r) / V(r)]',25,D)
def xx(t):return 103+(math.log2(t)-1)*125
def yy(y):return 375-(y-2.25)*84
for y in [2.5,3,3.5,4,4.5,5]:
    line(103,yy(y),860,yy(y),G,1.7)
    text(82,yy(y)+8,f'{y:g}',23,D,'end')
for j in range(1,8):text(xx(2**j),413,2**j,23,D,'middle')
for k,c,style in [('0',N,''),('1',R,'4 9'),('64',T,'13 8')]:
    vals=rows[k]['volume'];pts=[(xx(int(r)),yy(v[1])) for r,v in vals.items()]
    path(pts,c,4,style)
    for x,y in pts:
        if k=='64':dot(x,y,B,6.5,T,3)
        else:dot(x,y,c,7)
for y,c,style,name in [(148,N,'','Unlimited'),(211,T,'13 8','p = 64'),(274,R,'4 9','p = 1')]:
    line(914,y,976,y,c,4,style);text(995,y+8,name,25,c,bold=True)
text(485,460,'Word radius r   (doubling scale)',24,D,'middle')
text(912,342,'At p = 64',24,T,bold=True)
text(912,377,'4.88 at r = 8',23,N)
text(912,412,'3.00 at r = 64',23,N)
save('dimension')

data=read('returns')['records']
init('When does the first extra return arrive?','Staircase of the first departure from the unbounded-center return signal for periods one through 144.')
text(38,95,'First tick differing from the unlimited-center signal',25,D)
xx=lambda p:100+(p-1)*7
yy=lambda t:392-5.35*t
for y in [0,8,16,24,32,40,48]:
    line(100,yy(y),1101,yy(y),G,1.5);text(77,yy(y)+8,y,23,D,'end')
for p in (1,16,36,64,100,144):
    row=data[p-1];t=row['tick']
    assert row['period']==p
    line(xx(p),yy(t),xx(p),392,G,2,'6 5')
    text(xx(p),426,p,23,D,'middle')
pts=[]
for r in data:
    x,y=xx(r['period']),yy(r['tick'])
    if pts:pts.append((x,pts[-1][1]))
    pts.append((x,y))
path(pts,T,4)
for p in (16,64,144):
    x=xx(p);y=yy(data[p-1]['tick'])
    dot(x,y,R,7)
    text(x-12,y-17,str(data[p-1]['tick'])+' ticks',23,R,'end',True)
text(600,472,'Central period p',25,N,'middle')
text(1100,94,'Several periods can share a tick.',24,N,'end',True)
save('period')

l=read('locality')['first']
init('Larger periods require longer area loops','Shortest nonzero-area closed loops for periods 1, 16 and 64, drawn at a common scale.')
text(38,94,'The projected area must be a nonzero multiple of p. Each edge costs one step.',25,D)
for x in [400,800]:line(x,126,x,452,G,2)
for i,p in enumerate((1,16,64)):
    x=200+400*i;side=math.isqrt(p);w=26*side
    length=l[str(p)][0]
    assert length==4*side
    text(x,137,'p = '+str(p),26,N,'middle',True)
    route(x-w/2,260+w/2,side,side,26,T,3.6,6.4)
    text(x,409,f'{side} × {side} square',24,D,'middle')
    text(x,452,f'{length} steps',31,R,'middle',True)
save('loops')
