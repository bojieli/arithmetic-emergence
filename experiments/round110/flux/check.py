from pathlib import Path
import math,subprocess,tempfile,json
from itertools import product
from functools import lru_cache
@lru_cache(None)
def terms(n):
 return [(4*(.20890894205034952*math.sin(math.pi*i/n)**2+math.sin(5*math.pi*i/n)**2),(1 if i in [0,n//2] else 2)/n) for i in range(n//2+1)]
def direct(n,d,compact=None):
 w=3/d
 def pieces():
  for i,(e,t) in enumerate(terms(n)):
   if not i or i==n//2:continue
   val=t*math.sin(2*math.pi*i/n)*math.sin(40*math.pi*i/n)
   yield val*math.fsum(math.prod(a[1] for a in p)/(w*(e+sum(a[0] for a in p))+4.209447710329612e-15) for p in product(*([terms(n)]*(d-2)+[terms(compact or n)])))
 return math.fsum(pieces())
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/check'
 subprocess.run(['c++','-std=c++17','-O3','heat.cpp','-o',exe],check=True)
 n=60
 x=[float(a.split()[0]) for a in subprocess.check_output([exe,str(n),'48'],text=True).splitlines()]
 errors=[]
 for i,d,m in [(0,2,None),(1,3,None),(2,4,None),(4,4,20)]:
  y=direct(n,d,m);errors.append(abs(x[i]/y-1));print(i,x[i],y,errors[-1])
 assert max(errors)<1e-8
