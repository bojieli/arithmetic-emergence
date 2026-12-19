from math import sin,cos,sinh,cosh,pi,sqrt,asinh
import json
from pathlib import Path
rows=[]
for speed in (.2,.5,.8,.95):
 gamma=1/sqrt(1-speed**2)
 for theta in (0,pi/4,pi/2,3*pi/4,pi):
  ux=speed*cos(theta);uz=speed*sin(theta)
  target=gamma*(1-ux)
  for L,n in [(100,4096),(1e5,8192),(1e5,2048)]:
   T=asinh(L);h=2*T/n;area=0
   for i in range(n+1):
    t=sinh(-T+i*h);x=t-ux*t;z=-uz*t
    D=1+x*x+z*z+gamma**2*(x*ux+z*uz)**2
    area+=cosh(-T+i*h)/D**1.5*(1 if i==0 or i==n else 2 if i%2==0 else 4)
   area*=h/3
   static=2*L/sqrt(1+L**2)
   original=gamma**2*area/static
   cov=original*(1-ux)**2
   finite=target*(target*sqrt(1+L**2)/sqrt(1+(L*target)**2))
   assert abs(cov-finite)<2e-12
   rows.append(dict(speed=speed,theta=theta,L=L,n=n,original=original,cov=cov,limit=target,finite=finite))
   if speed==.8 and n==2048:print(theta,original,cov,target)
print('max fractional error',max(abs(r['cov']/r['limit']-1) for r in rows if r['n']==2048))
Path('lens.json').write_text(json.dumps(rows,indent=2))
