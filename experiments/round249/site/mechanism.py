"""Use the same magnetic reduction with full and fifth-only weights."""
from common import *
import sys,subprocess
import basis,operational
from signals import matrix
_,_,extended=matrix()
orders=(1,3,5,12,15,60)
for weight in ('full','fifth'):
 if weight=='fifth':
  basis.k=0
  basis.J=1+K
  basis.line=lambda x:2*basis.J*(1-cos(5*x))
  basis.block.cache_clear()
 stream=[]
 for r in orders:
  for p in (0,1):
   u=list(basis.gen(60,r,60,0,p))
   stream.append(f'60 {r} 60 0 {p} {len(u)}')
   stream.extend(f'{x} {y}' for x,y in u)
 txt=subprocess.check_output([sys.argv[1],weight],input='\n'.join(stream)+'\n',text=True)
 groups={}
 for row in txt.splitlines():
  a,d,r,w,b,p,*z=map(float,row.split())
  if d==3:groups[int(r),int(p)]=z
 traces={r:[(x+y)/2 for x,y in zip(groups[r,0],groups[r,1])] for r in orders}
 for r,u in traces.items():
  print(weight,r,*operational.measure(u))
  if weight=='full' and r in (1,3,12):
   assert max(abs(x-y) for x,y in zip(u,extended[3,r,120,0]))<1e-13
 for r in (1,3,12):
  err=max(abs(x-y) for x,y in zip(traces[r],traces[r*5]))
  if weight=='fifth':assert err<1e-12
  print('max discrepancy',r,r*5,err)
