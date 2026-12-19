import numpy as np,glob
from pathlib import Path
from scipy.signal import savgol_filter
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1050" height="702" viewBox="0 0 1050 702"><rect width="100%" height="100%" fill="#f8faf9"/>']
def label(x,y,s,size=16,c='#1a3542',b=400,anchor='start'):
 svg.append(f'<text x="{x}" y="{y}" font-family="Helvetica,Arial,sans-serif" font-weight="{b}" font-size="{size}" text-anchor="{anchor}" fill="{c}">{s}</text>')
def line(x,y,X,Y,c,w=1):
 svg.append(f'<path d="M{x} {y}L{X} {Y}" fill="none" stroke="{c}" stroke-width="{w}"/>')
def trace(t,y,center,c):
 points=' '.join(f'{100+v*.44:.2f},{center-79*u:.2f}' for v,u in zip(t[::3],y[::3]))
 svg.append(f'<polyline points="{points}" fill="none" stroke="{c}" stroke-width="2.6"/>')
label(54,49,'The slow oscillation of a moving clock',32,b=700)
label(54,82,'Mixed profile at ω = 0.39459   •   Equal and opposite 0.5% disturbances   •   125 fields',18)
for i,(col,title) in enumerate([('#16677d','At rest'),('#c94e2c','Moving at 0.500')]):
 x=630+160*i;line(x,121,x+35,121,col,3);label(x+45,127,title,16)
for i,title in enumerate(['Elapsed simulation time','Elapsed time multiplied by √(1 − v²)']):
 top=162+245*i;mid=top+107
 label(54,top,title,19,b=700)
 for tick in range(0,2001,250):
  x=100+tick*.44;line(x,top+16,x,top+197,'#dae3e5')
  label(x,top+218,str(tick),14,anchor='middle')
 for y in (-1,0,1):
  line(100,mid-79*y,980,mid-79*y,'#b4c4c9' if not y else '#dae3e5')
  label(87,mid-79*y+5,str(y),14,anchor='end')
 for mode,c in [('rest','#16677d'),('boost','#c94e2c')]:
  a,b=[np.load(f'r518_4/mixed_{mode}_{s}0.005_2100_1.5_0.05_70.trace.npz') for s in ('','-')]
  t=np.arange(len(a['amp']));g=(t>=200)&(t<=2050)
  v=np.polyfit(t[g],.5*(a['peak']+b['peak'])[g],1)[0]
  y=savgol_filter(np.log(a['amp']/b['amp']),41,2)
  y-=np.polyval(np.polyfit(t[g],y[g],1),t)
  y/=max(abs(y[g]))
  trace(t[g]*np.sqrt(1-v*v)**i,y[g],mid,c)
label(54,661,'Amplitude difference on a log scale, detrended and normalized separately. No phase or frequency adjustment.',15)
label(54,685,'The lower panel uses speed measured from position. The moving profile was prepared with a Lorentz boost.',15)
Path('breathing.svg').write_text(''.join(svg)+'</svg>')
