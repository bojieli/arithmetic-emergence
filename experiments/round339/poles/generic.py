from derive import *
from statistics import median
print('i n variant exchange_time exchange_norm hard_div hard_effective_error pole_skew')
for i,ds in enumerate(list(W.randoms())[:12]):
 for n in (8,16,32,64):
  c=geo(n)[0]
  ps=W.balanced(n,ds)
  X=[(p[0],*mul(p[1:],c))for p in ps]
  K=plus(X[0],X[2],-1)
  A0=contract(vertex(X[0],X[2],0),field(vertex(X[1],X[3],0),lor(K,K)))
  for variant in ('boost','notboost','notscale','matchF','full'):
   d=elastic(n,1,X,variant=variant)
   T=parts(n,X,d)[0]
   def check(i):
    p,q=X[i],X[i+2];a,b=ps[i],ps[i+2];u,v=d[3][i],d[3][i+2]
    V0=scale(V(n,a,b),sqrt(u*v)) if variant=='full' else scale(vertex(p,q,0),1/sqrt(u*v)) if variant=='matchF' else boost(n,p,q,u,v,variant)
    return length(div(skew(n,plus(a,b,-1)),V0))
   print(i,n,variant,*['%.10g'%x for x in [abs(K[0]),lor(K,K),max(check(0),check(1)),abs(d[0]*sqrt(prod(d[3]))-A0),skewsize(T)]])
