from math import sin,cos,pi,tau,sqrt,hypot,log
from itertools import product
from random import Random
from functools import lru_cache
import sys
sys.path[:0]=['../../round130/constraint','../../round250/stress']
import core,scan
K=.20890894205034952; B=1+K;cap=12*B
eta=1+(log(84.79318771573914)-4)/125
m=2+eta+1/eta
eps=(1,.5,.125,1/32,1/128)
def f(l):
 u=l/25
 return .02*(m-2-u)*(2*m-(m+2)*u+u*u)
def sym(e,p):
 h=.2*e;H=4*h;k=K*e*e;J=B-k
 d=[2*sin(x/2)/h for x in p]
 l=sum(4*(k*sin(x/2)**2+J*sin(5*x/2)**2)for x in p)
 z=1-l*f(l)
 G=[f(l)/8*(k+J*(1+2*cos(x)+2*cos(2*x))**2)for x in p]
 F=sum(a*a*b for a,b in zip(d,G))
 return l,z,G,d,F
def transfer(l):
 a,b,c,d=1.,0.,0.,1.
 for t in (1,eta,eta,1):
  p=1+(eta if t==1 else 1/eta)-.04*l
  a,b,c,d=p*a-c,p*b-d,a,b
 return (a+d)/2
def ratio(vals):return max(vals)/min(vals)
def rankcheck():
 @lru_cache(None)
 def check(e,X):
  p=[pi*i/10 for i in X]
  l,z,G,d,F=sym(e,p)
  norm=sqrt(F)or 1
  cov=[-sqrt(F)/norm]+[a*sqrt(b)/norm for a,b in zip(d,G)]
  stats,ga,ward=scan.inspect(cov,[-1,1,1,1])
  assert stats[-1]==(2 if F else 10)
  a,b,_=core.features(0,0,e,p)
  err=max(abs(l-a),abs(z-cos(b)),abs(transfer(l)-z),abs((.8*e)**2*F-2*(1-z)))
  return int(F>0),err,ga,ward,ratio(G),ratio([1]+G)
 print('C fmin fmax zmin max_edge_pair_condition sup_asymptotic_coefficient')
 z=1-cap*f(cap)
 print(cap,f(cap),f(0),z,(1-z)/(1+z),8/(K*f(8*B)))
 print('eps count_nonzero err_symbol err_gauge err_ward cond_spatial cond_spacetime_grid eps2_cond alias_TT_numerator')
 for e in eps:
  rows=[check(e,tuple(sorted(min(i,20-i)for i in X)))for X in product(range(20),repeat=3)]
  n=sum(r[0]for r in rows)
  err,ga,ward,c1,c2=map(max,zip(*(r[1:]for r in rows)))
  assert n==7999 and max(err,ga,ward)<1e-11
  assert abs(c1/((25*B-24*K*e*e)/(K*e*e))-1)<1e-12
  g=sym(e,[tau/5,tau/5,0])[2][0]
  print(e,n,*['%.10g'%x for x in [err,ga,ward,c1,c2,c2*e*e,.5/g**2]])
def stress():
 rng=Random(263)
 print('eps count max_covector_err max_divergence max_inverse_defect max_C max_wrong_step_div max_forced_div dc_positive')
 for e in eps:
  h=.2*e;H=4*h;errs=[0.]*6;count=dc=0
  for r in range(5):
   for b in range(5 if r else 1):
    for _ in range(15):
     rand=lambda: tuple(rng.uniform(-pi,pi) for _ in range(3))
     x=core.mode(r,b,e,rand())
     y=core.mode(r,b,e,rand(),rng.choice((-1,1)))
     S,k,_,_,_=core.kernel(r,b,e,x,y)
     l,z,G,d,F=sym(e,[t+u for t,u in zip(x[1:],y[1:])])
     p=[2*sin((x[0]+y[0])/2)/H]+d
     s=F-p[0]**2;g=[-1]+G
     I=range(4)
     assert s!=0
     norm=hypot(*scan.pack(S));den=norm*hypot(*p)
     trace=sum(S[i][i]/g[i]for i in I)
     cov=scan.mat(lambda i,j:(S[i][j]/(g[i]*g[j])-(i==j)*.5*trace/g[i])/s)
     E,C=scan.action(cov,p,g)
     wrong=[4*p[0]]+d
     T,j,*_=core.kernel(r,b,e,x,(y[0]+.123,*y[1:]))
     raw=[max(abs(a-b) for a,b in zip(p,k)),hypot(*scan.div(S,p))/den,
         hypot(*(E[i][j]-S[i][j]for i in I for j in I))/norm,
         hypot(*C)*abs(s)/den,hypot(*scan.div(S,wrong))/(norm*hypot(*wrong)),
         hypot(*scan.div(T,j))/(hypot(*scan.pack(T))*hypot(*j))]
     errs=list(map(max,errs,raw))
     zero=core.kernel(r,b,e,x,tuple(-v for v in x))
     assert max(map(abs,zero[1]))==0
     dc+=int(zero[0][0][0]>0);count+=1
  print(e,count,*['%.8g'%v for v in errs],dc)
  assert max(errs[:4])<1e-10 and min(errs[4:])>.001 and dc==count
if __name__=='__main__':
 rankcheck();stress()
