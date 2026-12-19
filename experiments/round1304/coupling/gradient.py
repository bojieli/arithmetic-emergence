import numpy as np,re
from pathlib import Path
s=Path('graph.h').read_text()
idx=[np.fromstring(re.search(k+r'\[125\]=\{([^}]+)',s)[1],sep=',',dtype=int) for k in ('nx','px','ny','py')]
def M(v):return (4*v-sum(v[j] for j in idx))/8
def energy(x,l):
 a=x.mean();y=x-a;d=a*y+l*y*y/2
 return d@M(d)/2
def grad(x,l):
 a=x.mean();y=x-a;z=M(a*y+l*y*y/2)
 return (a+l*y)*z+(1-l)*(y@z)/125
rng=np.random.default_rng(1304)
for l in np.arange(5)/4:
 x=1+rng.normal(size=125)*.2
 g=grad(x,l)
 test=np.array([energy(x+1j*1e-15*v,l).imag/1e-15 for v in np.eye(125)])
 print(l,abs(g-test).max())
 assert abs(g-test).max()<1e-12
 if l==1:assert abs(g-x*M(x*x)/2).max()<1e-12
