"""Magnetic Bloch-cell validation on all reduced twists through modulus 40."""
import math,cmath,itertools,json,sys
from pathlib import Path
from math import gcd,sin,pi,cos
from functools import lru_cache
from array import array
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round117'/'species'))
from eig import solve,put
k0=.20890894205034952
h0=1+k0
eta=1.003521721648241
def freq(l,e):
 M=2+eta+1/eta
 t=.04*l
 u=.5*t*(M-2-t)*(2*M-(M+2)*t+t*t)
 assert -1e-10<u<=2
 return 2*math.asin(math.sqrt(max(u,0)/2))/(.8*e)
def reduce(m,t):
 t=t%m
 g=gcd(m,t)
 return m//g,t//g
def solve_cell(n,p,bonds,kx=0.,ky=0.,vec=True):
 a=array('d',[0])*(2*n*n)
 for i in range(n):
  for s,c in bonds:
   put(a,n,i,i,c*(4-2*cos(2*pi*((p*i*s)%n)/n+s*ky)))
   for u in (s,-s):
    put(a,n,i,(i+u)%n,-c*cmath.exp(1j*kx*u))
 return solve(a,n,vec)
def inner(v,w):return sum(a.conjugate()*b for a,b in zip(v,w))
def short(n,p,z):
 return [(4-2*cos(2*pi*((p*i)%n)/n))*z[i]-z[(i+1)%n]-z[i-1] for i in range(n)]
@lru_cache(None)
def check(n,p,s):
 z,V=solve_cell(n,p,[(s,1)])
 k=sum(abs(t)<1e-9 for t in z)
 ob=solve_cell(n,p,[(s,1)],.117,-.203,False)[0][0]
 # A length-s X,Y plaquette gives a universal bound on the dominant gap.
 bound=.5*sin(pi*((p*s*s)%n)/n)**2
 assert min(ob,z[0])>=bound-1e-11
 g=gcd(n,s)
 predicted=g*g//n if s*s%n==0 else 0
 assert k==predicted,(n,p,s,k,predicted)
 if k:
  residual=0
  for a in V[:k]:
   v=short(n,p,a)
   b=[inner(w,v) for w in V[:k]]
   if s%n:
    residual=max(residual,max(abs(d-4*inner(w,a)) for d,w in zip(b,V[:k])))
   else:
    residual=max(residual, math.dist([v0.real for v0 in v],[sum(t*w[i] for t,w in zip(b,V[:k])).real for i in range(n)]),
                   math.dist([v0.imag for v0 in v],[sum(t*w[i] for t,w in zip(b,V[:k])).imag for i in range(n)]))
  assert residual<1e-10
  return ('coherent' if s%n==0 else 'projected',residual,None)
 return 'gapped',0,min(z[0],ob)/bound
def sweep():
 counts=Counter();low=1e9;err=0
 for m in range(2,41):
  for r in range(m):
   for q in (0,1,-1,2,3,5):
    for s in range(1,10):
     n,p=reduce(m,r*q)
     status,res,ratio=check(n,p,s)
     counts[status]+=1
     if ratio:low=min(low,ratio)
     err=max(err,res)
 return dict(counts=counts,reduced=check.cache_info().misses,minimum_gap_over_bound=low,largest_projection_error=err)
def point(m,q,r,s,e,t=None,power=None):
 n,p=reduce(m,q*r)
 K=k0*e*e
 noise=.25*e**power if t else 0
 bonds=[(s,h0-K-noise),(1,K)]
 if t:bonds.append((t,noise))
 z=solve_cell(n,p,bonds,vec=False)[0]
 return dict(e=e,l=z[0],scaled=z[0]/e**2,frequency=freq(z[0],e) if s%2 and (not t or t%2) else None)
def test(m,q,r,s,t=None,power=None):
 n,p=reduce(m,r*q)
 a=s if t==None or power>=2 else gcd(s,t)
 samples=[point(m,q,r,s,2**(-j),t,power) for j in range(11)]
 last=samples[-1]
 exponent=math.log(samples[-2]['l']/last['l'],2) if n>1 else None
 return dict(m=m,q=q,r=r,s=s,t=t,power=power,compatible=a*a%n==0,
             coherent=s%n==0,exponent=exponent,scan=samples)
if __name__=='__main__':
 results=sweep()
 print(results)
 anchors=[test(*case) for case in [(5,1,1,5),(9,1,1,5),(9,1,1,3),(12,1,1,6),(12,1,4,3),
  (15,1,1,5),(15,1,3,5),(25,1,1,5),(25,6,1,5),(25,1,5,5),(27,1,1,3),
  (27,1,3,3),(27,1,1,9),(35,1,1,5),(35,1,5,7),(11,-2,1,11),(7,2,1,3)]]
 detune=[test(m,q,r,s,t,a) for m,q,r,s,t in [(25,1,1,5,3),(25,1,5,5,3),(9,1,1,3,5),
  (25,1,1,5,15),(27,1,1,9,3),(15,1,1,5,3)] for a in (0,1,2,4)]
 for row in anchors+detune:
  print(*[row[k] for k in ('m','q','r','s','t','power','compatible','coherent')],round(row['exponent'],6),round(row['scan'][-1]['scaled'],7))
  assert (row['exponent']>1.5)==row['compatible']
 Path('modes.json').write_text(json.dumps(dict(sweep=results,anchors=anchors,detune=detune),indent=1)+'\n')
