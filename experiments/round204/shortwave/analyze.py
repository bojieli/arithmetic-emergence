from math import sqrt,fsum,isfinite,log2
from pathlib import Path
import json,sys
c=1.0995090485081085
peak=40/c;g2=.032**2
freq=(0,.5,1,2,4,8,16)
def read(tag):
 x=list(zip(*(tuple(map(float,l.split())) for l in Path(tag+'.dat').read_text().splitlines())))
 assert all(isfinite(y) for v in x for y in v)
 return x
def scorer(t,u,d):
 dt=t[1]-t[0]
 w=[max(0,min(s+dt/2,peak+5)-max(s-dt/2,peak-5)) for s in t]
 def dot(x,y):return fsum(a*b*h for a,b,h in zip(x,y,w,strict=True))
 mu=dot(u,d)/dot(u,u)
 der=[r-mu*z for r,z in zip(d,u)]
 def score(x):
  lag=-dot(x,der)/dot(der,der)
  gain=(dot(x,u)+lag*dot(u,d))/dot(u,u)
  res=[a-gain*b+lag*h for a,b,h in zip(x,u,d)]
  return dict(delay=lag,gain=gain,norm=sqrt(dot(x,x)),timing_fraction=abs(lag)*sqrt(dot(der,der)/dot(x,x)),residual=sqrt(dot(res,res)/dot(x,x)))
 test=score([.003*a-.02*b for a,b in zip(u,d)])
 assert abs(test['delay']/.02-1)<1.e-12 and abs(test['gain']/.003-1)<1.e-12
 return score
def study(step,feedback=False):
 vals=read('s'+step);t,ray=vals[:2]
 out={}
 for index,k in enumerate(freq):
  u,d,v,j=vals[2+4*index:6+4*index]
  score=scorer(t,u,d)
  base=score([-g2*a*b for a,b in zip(d,ray)])
  a,b=map(score,([g2*x for x in v],[g2*x for x in j]))
  rec=dict(D=a,J=b,ray=base,center=g2*ray[min(range(len(t)),key=lambda x:abs(t[x]-peak))],relative=a['delay']/base['delay']-1)
  if feedback and k<=4:
   T,z,p,q,f,r,mask1,mask2=read(f'f{step}-{k}')
   m=[round(s/T[1]) for s in t]
   assert max(abs(z[i]-u[h]) for h,i in enumerate(m))<1e-10
   rec.update(Z=score([g2*f[i] for i in m]),Zpde=score([g2*p[i] for i in m]),combined=score([g2*(f[i]+j[h]) for h,i in enumerate(m)]))
  out[k]=rec
  print(step,k,*[round(rec[v]['delay']*1e6,9) for v in ('D','ray','J','Z','combined') if v in rec],round(rec['relative'],6))
 return out
if __name__=='__main__':
 if len(sys.argv)>1:
  for k in sys.argv[1:]:study(k)
 else:
  data={k:study(k,k in ('.2','.1')) for k in ('.2','.1','.05','.025','check')}
  tests={}
  for a,b in [('.2','.1'),('.1','.05'),('.05','.025'),('.025','check')]:
   r={}
   for field in ['D','J']+(['Z'] if b=='.1' else []):
    r[field]=max(abs(data[a][k][field]['delay']-data[b][k][field]['delay']) for k in freq if field in data[b][k])/abs(data[b][0][field]['delay'])
   tests[a+' to '+b]=r
  print(tests)
  Path('results.json').write_text(json.dumps(dict(records=data,checks=tests),indent=1))
