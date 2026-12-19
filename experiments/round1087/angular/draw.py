from pathlib import Path
import numpy as np
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 470" font-family="system-ui, sans-serif" fill="#152c42"><rect width="980" height="470" fill="white"/>']
def label(x,y,s,anchor='start',size=14,weight=400):
 out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,color='#cfdae4',w=1):
 out.append(f'<path d="M{x} {y} L{u} {v}" stroke="{color}" stroke-width="{w}"/>')
def data(f):
 a=np.loadtxt(f)[600:]
 return a[:,0],a[:,4:7]/a[0,4:7]
label(26,36,'Angular response after assembly',size=23,weight=600)
label(26,64,'Phase-space amplitude relative to the perturbation at time 30k. Each point is a 500-unit median.')
c=['#176e7b','#c35018','#344673','#8695b0']
A=data('l2_h2_dt.2_free0.txt')
B=data('l2_h2_dt.2_free1.txt')
C=data('octupole.dat')
D=np.loadtxt('free3.csv',delimiter=',')
for panel,series in enumerate([[(A[0],A[1][:,1]),(C[0][:801],C[1][:801,1]),(B[0],B[1][:,1]),(D[:,0],D[:,2]/D[0,2])],[(C[0],C[1][:,0]),(C[0],C[1][:,1]),(C[0],C[1][:,2])]]):
 x0=76+panel*480
 X=lambda t:x0+380*(t-30000)/[40000,120000][panel]
 Y=lambda v:365-230*([lambda x: (5+np.log10(max(1e-5,x)))/5,lambda x:x][panel](v))
 label(x0,104,['Inside radius 100, log scale','Degree 3 by radius, linear scale'][panel],size=17,weight=600)
 for k in ([1,.1,.01,.001,.0001,.00001] if not panel else [0,.2,.4,.6,.8,1]):
    line(x0,Y(k),x0+380,Y(k))
    label(x0-8,Y(k)+4,f'{k:g}','end',12)
 for t in np.linspace(30000,[70000,150000][panel],5):
    label(X(t),385,str(int(t/1000))+'k','middle',12)
 for i,(t,v) in enumerate(series):
    xx=t[:-1].reshape(-1,10).mean(1)
    yy=np.median(v[:-1].reshape(-1,10),axis=1)
    pts=' '.join(f'{X(a):.2f},{Y(b):.2f}' for a,b in zip(xx,yy))
    out.append(f'<polyline fill="none" stroke="{c[i]}" stroke-width="1.7" points="{pts}"/>')
    x=x0+180*(i%2);y=416+24*(i//2)
    line(x,y,x+22,y,c[i],3)
    label(x+28,y+4,(['Degree 2','Degree 3','Degree 2, free','Degree 3, free'] if not panel else ['Radius 50','Radius 100','Radius 300'])[i])
Path('response.svg').write_text('\n'.join(out+['</svg>']))
