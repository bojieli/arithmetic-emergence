import numpy as np
from pathlib import Path
a=np.load('post.npy').reshape(2,2,3,-1)
out=['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="550" viewBox="0 0 920 550"><rect width="920" height="550" fill="white"/><g font-family="system-ui,sans-serif" fill="#183548">']
def label(x,y,text,size=12,anchor='start'):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{text}</text>')
label(18,30,'What changes when the pulse is delayed?',20)
label(18,54,'Age shift in microtime, measured from the end of the pulse')
for i,s in enumerate(['M','P']):
    v=max(1000,np.ceil(abs(a[i]).max()/1000)*1000)
    y=196+200*i
    label(13,y+4,s,20)
    for j,name in enumerate(['Stripped','Restored']):
        x=88+437*j
        if i==0:label(x+180,92,name,15,'middle')
        for k in [-1,0,1]:
            Y=y-83*k
            out.append(f'<path d="M{x} {Y}h365" stroke="#d4dee5"/>')
            label(x-6,Y+4,int(v*k),11,'end')
        for d,(row,col,ds) in enumerate(zip(a[i,j],['#4d3474','#e37331','#008272'],['none','6 2','2 3'])):
            pts=' '.join(f'{x+r},{y-83*t/v:.2f}'for r,t in enumerate(row))
            out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="1.7" stroke-dasharray="{ds}"/>')
            if i==j==0:
                z=576+109*d
                out.append(f'<path d="M{z} 31h24" stroke="{col}" stroke-width="2" stroke-dasharray="{ds}"/>')
                label(z+29,35,[155,706,1259][d])
        if i==1:
            for t in [0,90,180,270,365]:label(x+t,501,t,11,'middle')
label(491,35,'Pulse onset')
label(474,532,'Time since clearance',14,'middle')
Path('post.svg').write_text(''.join(out+['</g></svg>']))
