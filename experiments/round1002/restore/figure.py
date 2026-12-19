import numpy as np
from pathlib import Path
a=np.load('slides.npy')
out=['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="674" viewBox="0 0 980 674"><rect width="980" height="674" fill="white"/><g font-family="system-ui,sans-serif" fill="#163442">']
def label(x,y,text,size=12,anchor='start'):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{text}</text>')
label(26,32,'One zero-area pulse, shifted in time',21)
label(26,55,'First-order mean age shift at 2096–2176 in millionths of a simulation time unit')
for j,(name,col) in enumerate([('Stripped','#c36725'),('Restored','#087680')]):
    x=710+j*116
    out.append(f'<path d="M{x} 32h25" stroke="{col}" stroke-width="3"/>')
    label(x+31,36,name)
for j,name in enumerate(['Raw phase','R941','Ridge']):
    label(190+j*312,92,name,15,'middle')
    for i,s in enumerate(['W','M','P']):
        y0=183+i*177;x0=68+312*j
        p=a[i,:,j]
        v=max(50,np.ceil(abs(p).max()/100)*100)
        if j==0:label(11,y0+6,s,18)
        for k in [-1,0,1]:
            y=y0-68*k
            out.append(f'<path d="M{x0} {y}h264" stroke="#d9e0e3"/>')
            label(x0-5,y+4,int(v*k),10,'end')
        for row,col in zip(p,['#c36725','#087680']):
            pts=' '.join(f'{x0+264*k/(len(row)-1):.2f},{y0-68*h/v:.2f}' for k,h in enumerate(row))
            out.append(f'<polyline points="{pts}" stroke="{col}" fill="none" stroke-width="1.65"/>')
        if i==2:
            for t in [155,707,1259]:label(x0+264*(t-155)/1104,628,t,11,'middle')
label(490,657,'Start time of the 552-unit pulse',14,'middle')
Path('arrival.svg').write_text(''.join(out+['</g></svg>']))
