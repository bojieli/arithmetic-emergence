import csv,numpy as np
from pathlib import Path
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1050 705"><rect width="1050" height="705" fill="white"/>']
def label(x,y,s,size=14,c='#193047',bold=400,anc='start'):
 out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anc}" font-family="Arial,sans-serif">{s}</text>')
def line(x,y,u,v,c='#dbe4ea',w=1,dash=''):
 out.append(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,rad):
 out.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}"/>')
a,b,c='#076f78','#b14d17','#665293'
label(50,51,'Predicting the central clock’s rate at two new separations',28,bold=700)
label(50,85,'Residual timing shifts in ppm for each relative translation of both outer B clocks',17)
dot(69,121,a,6);label(87,127,'Measured',17)
line(245,121,269,121,b,3);label(280,127,'Wave model',17)
line(458,121,492,121,c,3,'5 4');label(505,127,'Neutral prediction',17)
for i,D in enumerate((260,300)):
 root=Path('.' if D==260 else 'far');rows=list(csv.DictReader(open(root/'timing.csv')))
 neutral=float(list(csv.DictReader(open(root/'predictions.csv')))[-1]['R88'])
 for j,kind in enumerate(('mirror','cut')):
    q=[r for r in rows if r['name']==kind and r['R']=='88']
    x0=124+j*486;y0=192+i*232
    lo,hi,step=((-1.2,.6,.3) if i==0 else (-.3,.3,.1))
    x=lambda l:x0+86*l
    y=lambda v:y0+151*(hi-v)/(hi-lo)
    label(x0,y0-17,f'D = {D}   '+('Initial exterior' if not j else 'Tapered exterior'),18,bold=600)
    for u in np.arange(lo,hi+.00001,step):
        line(x0-30,y(u),x(4)+30,y(u),'#a3b6c8' if abs(u)<.01 else '#e3e9ef')
        label(x0-38,y(u)+5,str(round(u,1)) if abs(u)>.01 else '0',15,anc='end')
    line(x0-30,y(neutral),x(4)+30,y(neutral),c,2,'6 4')
    for l,r in enumerate(q):
        ym=y(float(r['calibrated']));yp=y(float(r['forecast']))
        label(x(l),y0+175,str([0,1,2,-2,-1][l]),15,anc='middle')
        line(x(l),ym,x(l),yp,'#8294a2',2)
        dot(x(l),ym,a,5)
        line(x(l)-10,yp,x(l)+10,yp,b,3)
label(510,650,'Internal counter translation j',16,anc='middle')
label(510,682,'Both rows use the same integration interval, with a smaller vertical scale at D = 300.',15,anc='middle')
out.append('</svg>')
Path('transfer.svg').write_text(''.join(out))
