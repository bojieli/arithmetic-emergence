import math,json
from pathlib import Path
def gains(ppm,ns):
 h=.19671567867310397
 u=v=84.7944954564049*(1+ppm*1e-6)
 steps=[]
 for i in range(24576):
  z=.2*math.log(abs(u))
  steps.append(z-.8)
  u,v=2*u-v+h*h*u*(z-16),u
 for n in ns:
  l=0 if n==0 else math.sin(math.pi/n)**2+4*math.sin(5*math.pi/n)**2
  x=y=m=1.
  scores=[]
  for i,z in enumerate(steps):
   x,y=2*x-y+h*h*x*(z-l),x
   m=max(m,abs(x))
   if (i+1)%4096==0:scores.append(m)
  yield dict(ppm=ppm,N=n,lam=l,peak=scores)
if __name__=='__main__':
 ns=[0,400,600,800,1000,1500,2000,3000,4000,5000,6000,7000,8000,10000,12000,16000,20000,30000,50000,100000]
 out=[r for ppm in [-1000,1000,0,-100,100] for r in gains(ppm,ns)]
 for n in ns:print(n,*['%.4g'%r['peak'][-1] for r in out if r['N']==n])
 Path('spectrum.json').write_text(json.dumps(out,indent=1))
