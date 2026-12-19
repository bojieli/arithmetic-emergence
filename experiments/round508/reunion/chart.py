import numpy as np
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1070" height="720" viewBox="0 0 1070 720"><rect width="1070" height="720" fill="#faf9f4"/><g font-family="sans-serif" fill="#142f47" font-size="14">']
def text(x,y,t,size=14,anchor='start'):
 parts.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{t}</text>')
def line(x,y,X,Y,color='#CCD2D4',width=1):
 parts.append(f'<path d="M{x},{y}L{X},{Y}" fill="none" stroke="{color}" stroke-width="{width}"/>')
colors=['#b85522','#116b70','#69609d','#141c25']
text(43,40,'Similar journeys, different clock readings',26)
text(43,65,'Orig • pulse duration 120, spacing 300, target speed 0.02. Shading marks the three pulses.')
for col,w in enumerate([.394591845,.407]):
 u=85+510*col
 load=lambda style:np.load(f'{style}_{w}_'+('0_0' if style=='rest' else '120_0.02')+'_1_0.05_900_840.npz')
 r=load('rest');l=load('lab');o=load('open');t=r['t']
 s=np.load(f'scalar_{w}_300_1_0.05.npz')
 text(u+210,107,['Clock A   ·   ω = .394592','Clock B   ·   ω = .407'][col],18,'middle')
 phase=lambda z:np.unwrap(np.angle(z))
 p=phase(r['Worigin'])
 a=p-phase(l['We150']);b=p-phase(o['We150'])
 vel=savgol_filter(o['e150'],41,3,deriv=1,delta=.5)
 proper=cumulative_trapezoid(np.sqrt(1-vel**2),t,initial=0)
 lag=p-CubicSpline(t,p)(proper)
 control=a+phase(s['positive_0.02_90'])-phase(s['0_90'])
 for k,(curves,ticks,label) in enumerate([([l['e150'],o['e150']],[0,2,4,6],'Energy center'),([a*1000,b*1000,lag*1000,control*1000],[-100,-50,0,50],'Phase deficit · mrad')]):
    y=273+285*k;height=132+88*k
    Y=lambda v:y-v*(height/(ticks[-1]-ticks[0]))+ticks[0]*(height/(ticks[-1]-ticks[0]))
    for j in range(3):parts.append(f'<rect x="{u+150*j}" y="{y-height}" width="60" height="{height}" fill="#e9e6db"/>')
    text(u,y-height-9,label)
    for tick in ticks:
        line(u,Y(tick),u+420,Y(tick),'#6f8191' if tick==0 else '#d4d6d6')
        text(u-8,Y(tick)+5,str(tick),13,'end')
    for j,z in enumerate(curves):
        points=' '.join(f'{u+t[i]/2:.1f},{Y(z[i]):.2f}' for i in range(0,len(t),3))
        dash='stroke-dasharray="4 4"' if j==3 or (j==1 and k==0) else ''
        parts.append(f'<polyline points="{points}" stroke="{colors[j]}" stroke-width="{2.7 if k==0 else 2}" fill="none" {dash}/>')
 for j in range(8):text(u+60*j,584,str(120*j),13,'middle')
 text(u+210,608,'Time',14,'middle')
for j,(u,label) in enumerate([(45,'Lab zero'),(215,'Programmed zero'),(450,'Predicted from path'),(720,'Lab + stationary offset correction')]):
 line(u,645,u+30,645,colors[j],3);text(u+38,650,label)
text(45,690,'Phase evaluated on the energy center. Both clocks return to within 0.4% of their initial axial RMS size from the origin.')
open('journey.svg','w').write(''.join(parts+['</g></svg>']))
