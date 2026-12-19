from age import base,phase
import numpy as np
from scipy.interpolate import PchipInterpolator
from pathlib import Path
import subprocess
w,h=1100,1000
navy='#122f42';teal='#087f76';rust='#ba4c2c';gray='#43606a'
out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="100%" height="100%" fill="#fcfaf5"/>']
def text(x,y,s,size=30,col=navy,bold=0,anchor='start'):
 out.append(f'<text x="{x}" y="{y}" font-family="Arial" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{col}">{s}</text>')
def line(x,y,x1,y1,col='#c1d0d1',sw=2):
 out.append(f'<path d="M{x} {y}L{x1} {y1}" stroke="{col}" stroke-width="{sw}"/>')
def plot(x,y,col):
 pts=' '.join(f'{u:.2f},{v:.2f}' for u,v in zip(x,y))
 out.append(f'<polyline fill="none" stroke="{col}" stroke-width="4" points="{pts}"/>')
text(50,60,'Can a moving bit keep time?',47,navy,1)
text(50,107,'Moving at 30% of the limiting speed in the smooth field model',32,gray)
for x,col,label in [(60,rust,'Original launch'),(540,teal,'Adjusted launch energy')]:
 line(x,155,x+65,155,col,8);text(x+80,165,label,31,col,1)
text(50,231,'Energy inside radius 100',35,navy,1)
text(50,268,'Percentage of initial total energy',27,gray)
X=lambda t:160+(t-2000)*870/6000
Y=lambda v:480-v*1.9
Z=lambda v:705-v*.049
for f,ticks in [(Y,[0,50,100]),(Z,[-3000,-1500,0,1500])]:
 for tick in ticks:
  line(160,f(tick),1030,f(tick));text(136,f(tick)+9,str(tick),26,gray,0,'end')
text(50,557,'Timing error in overlapping intervals',35,navy,1)
text(50,596,'Parts per million over 1,050 laboratory time units',27,gray)
out.append(f'<rect x="160" y="{Z(500)}" width="870" height="49" fill="#d8ece4"/>')
for t in [2000,3500,5000,6500,8000]:
 text(X(t),905,str(t),27,gray,0,'middle')
text(590,948,'Laboratory time at measurement',28,navy,1,'middle')
p,_,_,_=phase('tr')
for name,col in [('tm',rust),('tmatch',teal)]:
 s=np.load(base/(name+'.npz'))
 e=s['energies'][20:,1]/s['total']*100
 plot(X(np.arange(2000,8001,100)),Y(e),col)
 q,v,_,_=phase(name)
 age=PchipInterpolator(p,np.arange(len(p)))(q)
 t=np.arange(3050,8001)
 error=1e6*((age[t]-age[t-1050])/(1050*np.sqrt(1-v**2))-1)
 assert Z(error).max()<880 and Z(error).min()>605
 plot(X(t[::5]),Z(error[::5]),col)
text(550,988,'Shaded band = ±500 ppm  ·  Rest calibration  ·  R1103 / R1106',24,gray,0,'middle')
Path('age.svg').write_text(''.join(out)+'</svg>')
subprocess.run(['rsvg-convert','age.svg','-o','age.png'],check=True)
