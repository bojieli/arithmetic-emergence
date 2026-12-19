from control import *
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="840"><rect width="100%" height="100%" fill="#fbfaf6"/>']
ink='#142e43'
def text(x,y,s,size=22,c=ink,anchor='start',weight=400):
 svg.append(f'<text x="{x}" y="{y}" font-family="Helvetica, sans-serif" fill="{c}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,col='#ced5d5'):
 svg.append(f'<path d="M{x},{y} L{u},{v}" stroke="{col}" stroke-width="1.5"/>')
text(55,55,'How does a passing scalar wave affect a clock?',39,weight=700)
text(55,98,'Each clock is compared with an identical clock that received no pulse.',25)
def X(t):return 112+875*(t-2000)/6000
def Y(v,p):return 394-v*144 if p==0 else 618-v*7700
for p,vals in enumerate([[0,.5,1,1.5],[-.01,0,.01]]):
 text(55,151+340*p,['Extra time indicated by the clock','Difference from the incident wave prediction'][p],26,weight=700)
 for v in vals:
  y=Y(v,p)
  line(112,y,987,y,'#93a9ae' if v==0 else '#d3dedd')
  text(96,y+7,'%g'%v,20,anchor='end')
 for t in range(2000,8001,1000):
  text(X(t),428+302*p,str(t),19,anchor='middle')
def draw(a,p,c,width=3,dash=''):
 pts=' '.join(f'{X(i):.1f},{Y(a[i],p):.2f}' for i in range(2000,8001,10))
 svg.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="{width}" stroke-dasharray="{dash or "none"}"/>')
for i,(w,c) in enumerate(zip([60,70,80],['#00756f','#b25328','#5953a6'])):
 a,b,_=series('.5_.05_'+str(w),600)
 draw(a,0,c,4);draw(a-b,1,c)
 text(535+i*160,528,'Width '+str(w),21,c,weight=700)
 print(w,min(a-b),max(a-b))
draw(b,0,ink,2.5,'8 7')
text(525,306,'Dashed line shows the prediction',21)
text(550,768,'Simulation time',23,anchor='middle')
text(550,814,'Half the difference between opposite pulses  •  Peak field 0.001  •  Pulse width 600',20,anchor='middle')
open('pulse.svg','w').write(''.join(svg)+'</svg>')
