from math import sqrt,fsum,isfinite
from pathlib import Path
import json,sys
c=1.0995090485081085
front=31/c
def study(key):
 a=list(zip(*(tuple(map(float,line.split())) for line in Path('d'+key+'.dat').read_text().splitlines())))
 assert len(a)==16 and all(isfinite(x) for v in a for x in v)
 t,y=a[:2];dt=t[1]
 assert len(t)==round(48/dt)+1
 peak=40/c
 ids=[k for k,s in enumerate(t) if abs(s-peak)<5+dt]
 weights=[max(0,min(t[k]+dt/2,peak+5)-max(t[k]-dt/2,peak-5)) for k in ids]
 def dot(v,w):return fsum(v[k]*w[k]*r for k,r in zip(ids,weights))
 grad=[0.]+[(y[j+1]-y[j-1])/(2*dt) for j in range(1,len(y)-1)]+[0.]
 bias=dot(y,grad)/dot(y,y)
 der=[u-bias*v for u,v in zip(grad,y)]
 def norm(h):return sqrt(dot(h,h))
 def delay(h):return -dot(h,der)/dot(der,der)
 def scores(h):
  height=max(map(abs,h))
  def hit(tol):return next(s for s,x in zip(t,h) if abs(x)>tol*height)
  return dict(norm=norm(h),delay=delay(h),peak=height,
    before=max(abs(x) for s,x in zip(t,h) if s<front)/height,
    early=hit(1.e-8),resolved=hit(.001))
 curves={};obs={}
 for label,j in [('pde',2),('64',4),('64c',6),('128',8),('128c',10),('256',12),('256c',14)]:
  z=[.032**2*u for u in a[j]]
  m=[.032**2*u for u in a[j+1]]
  curves[label]=dict(Z=z,J=m,base=[p+q for p,q in zip(z,m)],tanh=[p+2*q/3 for p,q in zip(z,m)])
  obs[label]={k:scores(v) for k,v in curves[label].items()}
 def compare(i,j):
  dscale=max(abs(obs['pde'][name]['delay']) for name in ('Z','J'))
  nscale=max(obs['pde'][name]['norm'] for name in ('Z','J'))
  def pair(k):
   diff=[x-y for x,y in zip(curves[i][k],curves[j][k])]
   return dict(timing=abs(delay(diff))/dscale,trace=norm(diff)/nscale)
  return {k:pair(k) for k in curves[i]}
 checks={name:compare(i,j) for name,i,j in [('independent','pde','256'),('quadrature','128','256'),('mask','256c','256')]}
 print(key,front,*(round(obs[k]['base']['delay']*1e6,8) for k in ('pde','64','128','256','256c')))
 for k in ('pde','256','256c'):print(k,obs[k]['base'])
 print({n:max(max(r.values()) for r in rows.values()) for n,rows in checks.items()})
 return dict(obs=obs,checks=checks)
if __name__=='__main__':
 data={q:study(q) for q in sys.argv[1:] or ['.4','.2','.1']}
 if not sys.argv[1:]:Path('results.json').write_text(json.dumps(data,indent=1))
