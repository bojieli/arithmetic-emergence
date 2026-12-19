from score import *
q=np.load('../../round843/response/pilot2.0_0.25.npz')
out=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="400" style="font-family:system-ui;background:white" fill="#19314a"><rect width="900" height="400" fill="white"/>']
def label(x,y,s,size=13,color='#19314a'):
 out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{s}</text>')
label(20,31,'How much more time does M accumulate than W after the wave arrives?',21)
label(20,60,'Full simulation',15,'#006782')
label(160,60,'Scalar wave prediction',15,'#cf5625')
label(405,60,'Age difference in millionths of a simulation time unit',14)
for k,i in enumerate(np.argsort(q['D'])):
 d=q['D'][i]
 x=63+282*k
 label(x,94,f'D = {d}',16)
 for y in [-1000,0,1000,2000]:
  b=237-y*.064
  out.append(f'<path d="M{x} {b}h252" stroke="{("#93a7ae" if y==0 else "#d9e2e5")}"/>')
  if not k:label(9,b+4,y)
 for j in [0,100,200,280]:label(x+j*.9-6,354,j)
 u=np.arange(281);tt=u+d/c
 m=CubicSpline(np.arange(721),np.diff(q['R'][:,i,0],axis=0)[0]*1e6)(tt)
 def draw(z,c,dash):
  z=z-z[0]
  pts=' '.join(f'{x+j*.9:.1f},{237-a*.064:.1f}' for j,a in enumerate(z))
  out.append(f'<polyline points="{pts}" stroke="{c}" stroke-width="2.6" stroke-dasharray="{dash}" fill="none"/>')
 try:
  y=gap(d)(tt)
  draw(y,'#006782','none')
  print(d,'centered rms',np.mean(((y-y[0])-(m-m[0]))**2)**.5,'end',y[-1]-y[0],m[-1]-m[0])
 except FileNotFoundError:label(x+70,94,'forecast only')
 draw(m,'#cf5625','6 4')
label(288,388,'Time since nominal arrival, t − D/c',15)
open('arrival.svg','w').write(''.join(out)+'</svg>')
