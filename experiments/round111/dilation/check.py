import math,itertools,json
from pathlib import Path
res=json.loads(Path('results.json').read_text())
for d in (2,3):
 for mu in (0,.001):
  for R in (40,80):
   z=next(x for x in res if x['d']==d and x['N']==1200 and x['R']==R and x['m']==24 and x['mu']==mu)
   k=.20890894205034952;C=12*(1+k)
   def v(r):
    modes=[]
    for j in range(61):
     q=math.tau*j/1200
     modes.append((12/d*(k*math.sin(q/2)**2+math.sin(5*q/2)**2),math.exp(-.5*r*r*q*q)*(2 if j else 1)/1200))
    return math.fsum(math.prod(a[1] for a in p)*(1-L/C)**2/(L+mu) for p in itertools.product(modes,repeat=d) if (L:=sum(a[0] for a in p))>0)
   h=.0005
   f=v(R);a=v(R*math.exp(-h));b=v(R*math.exp(h))
   err=[abs(f/z['V']-1),abs(((b-a)/2/h-z['V1'])/f),abs(((a+b-2*f)/h**2-z['V2'])/f)]
   print(d,R,mu,*err)
   assert err[0]<1e-10 and max(err)<2e-6
