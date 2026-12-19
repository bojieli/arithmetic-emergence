from forecast import *
from fractions import Fraction
@lru_cache(None)
def derivatives(pts,b):
 weights=[]
 for x in pts:
  y=[Fraction(1)];den=1
  for t in pts:
   if t==x:continue
   den*=x-t
   y=[a*(b-t)+z for a,z in zip(y+[0],[0]+y)]
  weights.append(tuple(float(y[p]*factorial(p)/den) for p in (1,3,5)))
 return tuple(zip(*weights))
def solve(traces,dense=False):
 radii=(6,8,10,12,14,16,18) if dense else (8,12,16)
 def stencil(b):return tuple(range(b-5,b+6)) if dense else tuple(sorted(traces))
 n=len(traces[radii[0]])
 def odd(b,i):return .5*(traces[b][i]-traces[-b][i])
 def even(b,i):return .5*(traces[b][i]+traces[-b][i])
 def local(b,i):
  pts=stencil(b)
  vals=[even(t,i) for t in pts]
  return [fsum(p*q for p,q in zip(w,vals)) for w in derivatives(pts,b)]
 def leakage(s,q):return -s*q[0]+s**3*q[1]/3-2*s**5*q[2]/15
 def slope(s,q):return -q[0]+s*s*q[1]-2*s**4*q[2]/3
 obs=[(odd(b,i),local(b,i)) for b in radii for i in range(9)]
 s=0.
 for step in range(8):
  den=fsum(slope(s,q)**2 for _,q in obs)
  if den<1.e-38:break
  s+=fsum((z-leakage(s,q))*slope(s,q) for z,q in obs)/den
 results={}
 for b in radii:
  a=[odd(b,i) for i in range(n)]
  z=[v-leakage(s,local(b,i)) for i,v in enumerate(a)]
  scale=.0002*disk(600,b)
  results[b]=tuple([[v/(scale*e[i%4]) for i,v in enumerate(z)] for z in (a,z)])
 return s,results
@lru_cache(None)
def reference(d):return linear(600,d=d)
def compare(pos,neg,no,d,dense=True):
 s,v=solve(pos,dense)
 _,n=solve(no,dense)
 base=reference(d)
 h=.5*peak(base,d)[1]
 targets=(10,14) if dense else (8,16)
 out={}
 for b in targets:
  u,corr=v[b]
  ref=[(pos[b][i]-pos[-b][i]-neg[b][i]+neg[-b][i])/(.0008*disk(600,b)*e[i%4]) for i in range(len(base))]
  def shift(x):return timing(x,base,d)['fit']
  a,r,q=map(shift,(u,ref,corr))
  out[b]=dict(raw=a,control=r,corrected=q,relative=abs(q/r-1),suppression=abs(a-r)/max(1e-24,abs(q-r)),
    absent_peak=max(n[b][1])/h,trigger=max(n[b][1])>=h)
 return dict(estimate=s,readout=out)
