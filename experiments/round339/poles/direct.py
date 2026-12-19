from derive import *
# Evaluate derivatives before stable.py replaces law.pull.
data={}
for n in (8,32,64):
 c,X=geo(n);d=elastic(n,1,X)
 for path in (1,2):data[n,path]=parts(n,X,d,path)
import stable as S,emit
def filtered(n,p,q,old=False):
 return scale(V(n,p,q,old),sqrt(W.weight(n,p,1)*W.weight(n,q,1)))
emit.V=S.V=filtered
def solve(n,path,d,t):
 p,k,q,u=W.vectors(n)
 a=norm(plus(q,u,-1))
 a=norm(plus(a,(.3,-.4,.6)if path==1 else(.6,.2,-.3)))
 wave=lambda p:shell(n,0,p,1)
 p,k=wave(p),wave(k);R=wave(mul(d,t))
 drift=mul(R[1:],-.4 if path==2 else 0)
 def pair(z):
  x=plus(plus(q,drift),a,z)
  y=plus(plus(plus(p[1:],k[1:]),x,-1),R[1:],-1)
  x,y=wave(x),wave(y)
  return p[0]+k[0]-x[0]-y[0]-R[0],x,y
 lo,hi=-.1,.1
 assert pair(lo)[0]<0<pair(hi)[0]
 for i in range(54):
  z=(lo+hi)/2
  if pair(z)[0]<0:lo=z
  else:hi=z
 err,q,u=pair(z)
 assert abs(err)<1e-13
 X,A,_=source(n,p,q);Y,B,_=source(n,k,u)
 a=S.improved(n,p,q,Y,B,R)[0]
 b=S.improved(n,k,u,X,A,R)[0]
 return div(skew(n,R),add(a,b))
print('n path max_predicted_distance max_raw_distance')
for (n,path),x in data.items():
 errs=[];raw=[]
 for v in [norm((.4,-.05,.7)),norm((.03,.4,.2))]:
  for j in (-1,1):
   d=mul(v,j);z=lin(x[0],(-1,*d))
   def est(t):return mul(plus(solve(n,path,d,t),x[-1],-1),1/t)
   a,b,c=map(est,[.001,.0005,.00025])
   y=mul(summ([a,mul(b,-6),mul(c,8)]),1/3)
   errs.append(dist(y,z));raw.append(dist(a,z))
 print(n,path,max(errs),max(raw))
 assert max(errs)<1e-7
