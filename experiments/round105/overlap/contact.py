"""Independent high-precision check of the first nonlinear contact."""
from decimal import Decimal as D, getcontext
from functools import cache
from pathlib import Path
from run import profile,cases
import json
getcontext().prec=60
tau=D('6.283185307179586476925286766559005768394338798750211641949889184615632812572417997256')
def cos(t):
 t%=tau
 if t>tau/2:t-=tau
 r=f=D(1)
 for n in range(2,130,2):
  f=-f*t*t/(n*(n-1))
  r+=f
  if abs(f)<D('1e-63'):break
 return r
N=420
h=D('.04')
p=D('1.72')
def F(u):return D('.008')*u*max(abs(u),D('1e-50')).ln() if u else D(0)
@cache
def B0(i):return cos(tau*i/N+D('.731'))/4
@cache
def A0(i):return cos(tau*i/N+D('.342'))/4
@cache
def B(t,r,z,w):
 # r=y−2s. B-only solution at (x,y,z,w) uses z − x r here.
 if t<abs(r):return D(0)
 if t==0:return B0((3*w+168*z)%N)
 u=B(t-1,r,z,w)
 S=sum(B(t-1,rr,zz%5,ww%N) for rr,zz,ww in [(r-1,z,w),(r+1,z,w),(r,z+r,w),(r,z-r,w),(r,z,w-1),(r,z,w+1)])
 return p*u-B(t-2,r,z,w)+h*S+F(u)
def join(a,b,j,t,w):
 # Tick t is the first nonlinear interaction frame for the pair.
 shift=2*next(s for s in range(1,6) if (2*s)%5==b)
 def col(src,n,off,z,x):
  dx=(x-src+25)%50-25
  d=abs(dx);sgn=1 if dx>0 else -1
  def wave(W):return A0((n*W+84*(z+off))%N)
  v=wave(w)
  if d==t-1:return h**d*v
  assert d==t-2
  value=(d+1)*h**d*(p*v+h*(wave(w-1)+wave(w+1)))
  for i in range(d+1):
   background=B(i,-shift,(z+shift*(src+sgn*i))%5,w)
   value+=h**(d-i)*(F(background+h**i*v)-F(background))
  return value
 ans=D(0)
 for xx,n in [(20,34),(35,-26)]:
  for x in range(50):
   if max(abs((x-a+25)%50-25),abs((x-xx+25)%50-25))>=t:continue
   for z in range(5):
    u=B(t-1,-shift,(z+shift*x)%5,w)
    v=col(a,4,j,z,x)
    p1=col(xx,n,0,z,x)
    ans+=(F(u+v+p1)-F(u+v)-F(u+p1)+F(u))/5
 return ans
def main():
 rows=json.loads(Path('results.json').read_text())['rows']
 profiles={c:profile(c)[0] for c in cases()}
 out=[]
 for r in rows:
  a,b,k,y,t=(r[m] for m in ['a','b','k','a2','pred'])
  c=(a,b,k*a%5);d=(y,b,0)
  dif=[v-w for v,w in zip(profiles[c][t],profiles[d][t])]
  i=max(range(84),key=lambda j:abs(dif[j]))
  chosen=join(*c,t,i)-join(*d,t,i)
  assert chosen!=0
  out.append(dict(a=a,b=b,k=k,t=t,i=i,discrepancy=str(chosen),rel=abs(float(chosen)/dif[i]-1)))
 print('contact checks',len(out),max(r['rel'] for r in out))
 print('background',B.cache_info())
 Path('contact.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':main()
