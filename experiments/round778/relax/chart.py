from pathlib import Path
import numpy as np
tags=['zero','common','weak','lin']
colors=dict(zip(tags,['#0a7570','#bd5717','#3b5492','#6b6f76']))
S=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 390" font-family="system-ui,sans-serif" fill="#1e293b"><rect width="1000" height="390" fill="#fff"/>']
def label(x,y,s,anchor='start',size=14,style=''):
 S.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" {style}>{s}</text>')
def line(x,y,u,v,c,w=1):
 S.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
label(30,32,'The core retains energy while the returning neutral wave disturbs its phase',size=20,style='font-weight="600"')
for n,(tag,name) in enumerate(zip(tags,['Z, outgoing mean','Z, common sponge','W, outgoing mean','Z, linearized'])):
 x=30+239*n
 line(x,62,x+24,62,colors[tag],3)
 label(x+31,67,name)
for n,(name,xmax,ymin,ymax,ticks) in enumerate([('E100 / initial',5000,0,1.03,[0,.25,.5,.75,1]),('Neutral profile error',20000,-5,.1,[-5,-4,-3,-2,-1,0]),('Held-out phase error (rad)',20000,-.9,.1,[-.8,-.6,-.4,-.2,0])]):
 x0=60+n*333
 xmin=10000 if n==2 else 0
 X=lambda x:x0+(x-xmin)*250/(xmax-xmin)
 Y=lambda y:320-(y-ymin)*194/(ymax-ymin)
 label(x0,108,name,size=16,style='font-weight="600"')
 for y in ticks:
    label(x0-8,Y(y)+4,str(y) if n!=1 else '1e'+str(y),'end',12)
    line(x0,Y(y),x0+250,Y(y),'#d2d9df')
 for x in np.linspace(xmin,xmax,3):
    label(X(x),341,str(int(x)),'middle',12)
 label(x0+125,368,'Time','middle')
 for tag in reversed(tags):
    if tag=='lin' and n!=0:continue
    a=np.loadtxt(tag+'.csv',delimiter=',')
    t=a[:,0]
    if n==0:y=a[:,5]/a[0,5]
    elif n==1:y=np.log10(np.maximum(a[:,8],1e-5))
    else:
        # Cadence 10 aliases the frequency by a constant. A linear trend removes this.
        b=np.load(tag+'_summary.npz'); t=b['t']
        z=b['obs'][:,0]+1j*b['obs'][:,1]
        phi=np.unwrap(np.angle(z))
        j=(t>=5000)&(t<10000)
        y=phi-np.polyval(np.polyfit(t[j],phi[j],1),t)
    pts=' '.join(f'{X(i):.2f},{Y(v):.2f}' for i,v in zip(t,y) if xmin<=i<=xmax)
    S.append(f'<polyline fill="none" stroke="{colors[tag]}" stroke-width="1.6" points="{pts}"/>')
Path('relax.svg').write_text('\n'.join(S+['</svg>']))
