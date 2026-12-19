"""Direct reduction of random full 25-state inputs at fixed physical scales."""
from math import sqrt,fsum
from random import Random
from pathlib import Path
from functools import lru_cache
import json
m=25;s=5;g=.001;k0=.20890894205034952;C=12*(1+k0)
rng=Random(12345)
def idx(a,b,w,z):return (((a%s)*s+b%s)*s+w%s)*m+z%m
def pos(x,y,w,z):return (((x%m)*m+y%m)*s+w%s)*m+z%m
small=range(s*s*s*m)
big=range(m*m*s*m)
tile=[(i//(s*s*m),i//(s*m)%s,i//m%s,i%m) for i in small]
full=[(i//(m*s*m),i//(s*m)%m,i//m%s,i%m) for i in big]
# Since the chosen twists are all 1 modulo five the same coordinate map applies.
mapping=[idx(x,y,w,z-x*(y-y%s)) for x,y,w,z in full]
def lift(h):return [h[j] for j in mapping]
def project(h):
 a=[0.]*len(small)
 for i,t in zip(mapping,h):a[i]+=t/m
 return a
def mean(h):
 return [t for i in range(0,len(h),m) for t in [fsum(h[i:i+m])/m]*m]
def mod5(h):
 a=[0.]*len(h)
 for k in range(0,len(h),25):
  for i in range(k,k+5):
   t=sum(h[i:k+25:5])/5
   for j in range(i,k+25,5):a[j]=t
 return a
@lru_cache(None)
def reduced_edges():
 return [(idx(x+1,y,w,z),idx(x-1,y,w,z),idx(x,y+1,w,z+x),idx(x,y-1,w,z-x),idx(x,y,w+1,z),idx(x,y,w-1,z)) for x,y,w,z in tile]
def reduced(h):
 a=mod5(h)
 return [6*t-a[i]-a[j]-a[k]-a[l]-h[u]-h[v] for t,(i,j,k,l,u,v) in zip(h,reduced_edges())]
def bonds(q):
 return [(pos(x+1,y,w,z),pos(x-1,y,w,z),pos(x,y+1,w,z+q*x),pos(x,y-1,w,z-q*x),pos(x,y,w+1,z),pos(x,y,w-1,z)) for x,y,w,z in full]
# All q have the same stride connections. W is s-periodic and its stride is a self-loop.
stride=[(pos(x+s,y,w,z),pos(x-s,y,w,z),pos(x,y+s,w,z+s*x),pos(x,y-s,w,z-s*x)) for x,y,w,z in full]
def run(f,e,adj=None):
 K=k0*e*e
 def lap(h):
  if adj is None:return [K*t for t in reduced(h)]
  return [K*(6*t-sum(h[j] for j in bond))+(1+k0-K)*(4*t-sum(h[j] for j in long)) for t,bond,long in zip(h,adj,stride)]
 def tp(h):
  p=mean(h)
  return [x-u/C for x,u in zip(p,lap(p))]
 u=[e*t for t in f]
 S=tp(u)
 v=[x-y+z for x,y,z in zip(u,mean(u),S)]
 b=[x/sqrt(e*e+x*x) for x in S]
 bp=[e*e/(e*e+x*x)**1.5 for x in S]
 if adj is None:
  lv=lap(v);lb=lap(b)
  M=[x*y-.5*z for x,y,z in zip(v,lv,lap([x*x for x in v]))]
  J=[p*x+z-y*q for p,x,z,y,q in zip(b,lv,lap([h*t for h,t in zip(b,v)]),v,lb)]
 else:
  assert max(abs(v[i]-v[j]) for i in big for j in stride[i])<1e-14
  M=[.5*K*sum((v[i]-v[j])**2 for j in adj[i]) for i in big]
  J=[K*sum((b[i]+b[j])*(v[i]-v[j]) for j in adj[i]) for i in big]
 h=tp([x*y+z for x,y,z in zip(bp,M,J)])
 extra=[g*(r+u-v) for r,u,v in zip(h,J,mean(J))]
 return dict(lap=lap(u),extra=extra,density=M)
def err(x,y):return max(abs(a-b) for a,b in zip(x,y))
def test():
 files=[]
 states=[]
 for i in range(2):
  f=[rng.uniform(-.1,.1) for _ in small]
  states.append(f)
 states.append(mod5(f))
 for trial,f in enumerate(states):
  for e in [1,.25]:
   expected=run(f,e)
   for q in [1,6,11,16,21]:
    raw=run(lift(f),e,bonds(q))
    if q==1:ref=raw
    row=dict(trial=trial,q=q,e=e)
    for key in raw:
     row[key]=dict(error=err(project(raw[key]),expected[key]),leakage=err(raw[key],lift(expected[key])),
                   change=err(raw[key],ref[key]),size=max(map(abs,raw[key])))
     assert row[key]['error']<1e-13
     if trial==2:assert row[key]['leakage']<1e-13
     if trial<2 and q!=1:assert row[key]['change']>1e-13
    files.append(row)
 for key in ['lap','extra','density']:
  print(key,max(r[key]['error'] for r in files),max(r[key]['change'] for r in files),
        max(r[key]['leakage'] for r in files if r['trial']==2))
 Path('quotient.json').write_text(json.dumps(files,indent=1)+'\n')
if __name__=='__main__':test()
