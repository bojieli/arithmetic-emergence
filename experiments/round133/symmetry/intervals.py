"""Push the wave and coordinate laws through the actual ten interval variables."""
from ranks import *
import cmath
from math import asin
a=[.2,1,1,1]
def transform(y,k):
 # Input Fourier coefficients of edge and chord intervals anchored at their initial node.
 h=mat(y,4)
 v=[]
 for i,j in pairs(4):
  if i==j:v.append(h[i][i]/a[i]**2)
  else:v.append((h[i][j]-h[i][i]-h[j][j])*cmath.exp(-.5j*(k[i]+k[j]))/(2*a[i]*a[j]))
 return mat(v,4)
def intervals(h,k):
 E=[u*u*h[i][i] for i,u in enumerate(a)]
 return [E[i] if i==j else E[i]+E[j]+2*a[i]*a[j]*h[i][j]*cmath.exp(.5j*(k[i]+k[j])) for i,j in pairs(4)]
def displaced(u,k):
 return [2*a[i]*(cmath.exp(1j*k[i])-1)*u[i] if i==j else
 2*(a[i]*u[i]+a[j]*u[j])*(cmath.exp(1j*(k[i]+k[j]))-1) for i,j in pairs(4)]
def vmax(X):return max(abs(v) for v in vec(X))
def test(j,e,factor):
 p,f=symbols(j,e)
 sigma=dot(p,mv(diag(f),p))
 p=[-factor*sqrt(sigma),*p]
 g=[-1,*f]
 k=[2*asin(x*u/2) for x,u in zip(p,a)]
 err=max(abs(x-y) for v in axes(10) for x,y in zip(v,intervals(transform(v,k),k)))
 trans=rank([vec(transform(v,k)) for v in axes(10)])
 # Compare the raw location and phase of the gauge shifts to the R130 map.
 r=t=0.
 for u in axes(4):
  h=transform(displaced(u,k),k)
  v=[1j*cmath.exp(.5j*x)*z for z,x in zip(u,k)]
  r=max(r,vmax(lin(1,h,-1,lin(1,outer(p,v),1,outer(v,p)))))
  t=max(t,vmax(E(p,g,h)))
 # Build E directly on physical interval inputs. Use paired triangular inverse
 # combinations to normalize variables only when computing the floating rank.
 raw=[vec(E(p,g,transform(v,k))) for v in axes(10)]
 Q=diag([1]+[1/sqrt(x) for x in f])
 modes=[]
 for v in basis(4):
  y=intervals(congruent(Q,v),k)
  result=mat(mv(tr(raw),y),4)
  modes.append(vec(congruent(Q,result)))
 rnk=rank(modes,scale=sigma)
 assert trans==10 and rnk==(4 if factor==1 else 6),(j,e,factor,trans,rnk)
 return dict(j=j,e=e,factor=factor,transform_rank=trans,tensor_rank=rnk,inverse_error=err,
             gauge_error=r,pure_response=t)
if __name__=='__main__':
 rows=[test(j,e,t) for j,e,t in product(modes,[1,.25,.03125],[.7,1])]
 for k in ['inverse_error','gauge_error','pure_response']:print(k,max(r[k] for r in rows))
 Path('intervals.json').write_text(json.dumps(rows,indent=1)+'\n')
