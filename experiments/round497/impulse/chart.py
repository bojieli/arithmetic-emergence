import numpy as np
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
cfg='1_0.05'
def curve(style,w,D,index):
    d=np.load(style+'-traces.npz')
    k=f'{style}_{w}_{{}}_{cfg}_760_720'
    z=d[k.format(f'{D}_0.02')];r=d[k.format('0_0')]
    angle=lambda x:np.unwrap(np.angle(x[index+1]+1j*x[index+2]))
    vel=savgol_filter(z[index],41,3,deriv=1,delta=.5)
    t=z[0];u=cumulative_trapezoid(np.sqrt(1-vel**2),t,initial=0)
    age=angle(z);rest=angle(r)
    pred=CubicSpline(t,rest)(u)
    a=slice(2*D,2*D+1201)
    cum=age[a]-pred[a];lag=(rest[a]-pred[a])
    return (cum-cum[0])*100/(lag[-1]-lag[0])
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="530" viewBox="0 0 980 530"><rect width="980" height="530" fill="#faf9f4"/><g font-family="sans-serif" fill="#122840" font-size="14">']
def text(x,y,t,size=14,anchor='start'):parts.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{t}</text>')
def line(x,y,X,Y,color='#CCD2D4',width=1):parts.append(f'<path d="M{x},{y}L{X},{Y}" fill="none" stroke="{color}" stroke-width="{width}"/>')
text(35,38,'Clock error after release at target speed 0.02',24)
text(35,65,'Phase error as a percentage of the full 600-unit relativistic slowdown, using the I centroid')
pal=['#a54921','#126b73']
for col,(D,style,label,ymax) in enumerate([(0,'wide','Abrupt · wide',1000),(120,'cal','Smooth · narrow',20),(120,'wide','Smooth · wide',5)]):
    u=70+col*310
    text(u+118,106,label,18,'middle')
    for tick in [-1,-.5,0,.5,1]:
        y=273-130*tick
        line(u,y,u+240,y,'#62758A' if tick==0 else '#d4d6d6')
        text(u-5,y+5,f'{tick*ymax:g}',13,'end')
    for i in range(4):text(u+80*i,424,str(i*200),13,'middle')
    for i,w in enumerate([.394591845,.407]):
        S=curve(style,w,D,10)
        points=' '.join(f'{u+j/5:.1f},{273-130*val/ymax:.2f}' for j,val in enumerate(S))
        parts.append(f'<polyline points="{points}" stroke="{pal[i]}" stroke-width="1.7" fill="none"/>')
text(500,453,'Time since release',15,'middle')
for i,w in enumerate(['A · ω = 0.394592','B · ω = 0.407']):
    line(60+205*i,490,90+205*i,490,pal[i],3);text(100+205*i,495,w)
text(920,495,'Vertical scales differ between panels',14,'end')
open('phase.svg','w').write(''.join(parts+['</g></svg>']))
