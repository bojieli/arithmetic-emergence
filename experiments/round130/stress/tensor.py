from pairs import *
import math,itertools
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round123'/'selection'))
from modes import solve_cell
from eig import harper
eta=1.003521721648241
Kcrit=.20890894205034987
def spatial_weights(e,block):
 k=Kcrit if block else K0
 return k*e*e,1+k-k*e*e
def mass(x,block):
 if not block:return x
 y=.04*x
 m=2+eta+1/eta
 return y*(m-2-y)*(2*m-(m+2)*y+y*y)/.64
def dt(block):return .8 if block else .2
@lru_cache(None)
def bands(n,r,e,b,k):
 x,y,z=k
 K,H=spatial_weights(e,b)
 if n==1:L=[4*(K*(sin(x/2)**2+sin(y/2)**2)+H*(sin(5*x/2)**2+sin(5*y/2)**2))]
 else:L,_=solve_cell(n,r,[(1,K),(5,H)],x,y,False)
 axial=4*(K*sin(z/2)**2+H*sin(5*z/2)**2)
 return [mass(l+axial,b) for l in L]
def phase(tag,k,level,sign):
 n,r,e,b=tag
 val=bands(n,r,e,b,tuple(k))[level]
 return [-2*sign*asin(dt(b)*sqrt(val)/2),*k]
def determinant(tag,v):
 n,r,e,b=tag
 x0=(2*sin(v[0]/2)/dt(b))**2
 return math.prod(x-x0 for x in bands(n,r,e,b,tuple(v[1:])))
def current(tag,p,q):
 # Use two reversed orders in the four even cosine variables.
 D=dt(tag[-1])
 A=sq(p,D);B=sq(q,D)
 diff=cov(plus(p,q,-1),D)
 assert min(abs(x-y) for x,y in zip(A,B))>1e-9
 coeff=[0.]*4
 steps=[]
 for seq in [range(4),range(3,-1,-1)]:
  v=list(q)
  old=determinant(tag,v)
  for i in seq:
   v[i]=p[i]
   nxt=determinant(tag,v)
   coeff[i]+=.5*(nxt-old)/(A[i]-B[i])
   steps.extend([old,nxt])
   old=nxt
 return [s*t for s,t in zip(coeff,diff)],max(map(abs,steps))
def check(tag,ia,ib,sgn,off):
 n,r,e,b=tag
 p=phase(tag,[.117,-.232,.053],ia,1)
 q=phase(tag,[-.061,.196,.169],ib,sgn)
 if off:q[0]+=.037
 j,scale=current(tag,p,q)
 j2,_=current(tag,q,p)
 T=outer(j)
 k=cov(plus(p,q),dt(b))
 divT=div(k,T)
 norm=max(hypot(*j)**2*hypot(*k)/4,1e-200)
 shell=determinant(tag,p)-determinant(tag,q)
 return dict(n=n,r=r,e=e,block=b,ia=ia,ib=ib,sgn=sgn,off=off,
    div=hypot(*divT)/norm,source_error=hypot(*(z-shell*x/4 for z,x in zip(divT,j)))/norm,
    swap=hypot(*plus(j,j2))/hypot(*j),shell_scaled=abs(shell)/scale,
    max_component=max(abs(t) for row in T for t in row))
def deriv(r,t):return 5*t**4-30*t*t+15-10*cos(2*pi*r/5)
@lru_cache(None)
def roots(r):return harper(r,0.,0.)[0]
def filt(r,t):
 z=roots(r)
 return sum(math.prod((t-y)/(x-y) for y in z if y!=x)/deriv(r,x) for x in z)
def normalized(r,e,k):
 z=harper(r,.2*e*k[0],.2*e*k[1])[0]
 return [dict(r=r,e=e,k=k,t=t,band=i,raw=deriv(r,t)**2,corrected=(filt(r,t)*deriv(r,t))**2) for i,t in enumerate(z)]
def derivative_j(r,e,p,q):
 # Continuous divided differences, including equal arguments.
 K,H=weights(e)
 A=sq(p);B=sq(q)
 def root(x):
  return (4*K+K*x[3]+H*sum(f5(y) for y in x[1:])-x[0])/K
 c=divpoly([-4,15-10*cos(2*pi*r/5),0,-10,0,1],root(A),root(B))
 val=[-c,K*d5(A[1],B[1])+c*H*d5(A[1],B[1]),
           K*d5(A[2],B[2])+c*H*d5(A[2],B[2]),c*(K+H*d5(A[3],B[3]))]
 return [x*y for x,y in zip(val,cov(plus(p,q,-1)))]
def main():
 rows=[]
 for n,r in [(1,0),(5,1),(5,-2),(25,1),(25,-2)]:
  for e,b in itertools.product([1,.25],[False,True]):
   for i,j in [(0,0),(0,n-1),(n-1,n-1),(n//2,0)] if n>1 else [(0,0)]:
    for sign,off in itertools.product([-1,1],[False,True]):
     rows.append(check((n,r,e,b),i,j,sign,off))
 for n in (1,5,25):
  for b in [False,True]:
   cases=[u for u in rows if u['n']==n and u['block']==b]
   print('determinant',n,b,len(cases),max(c['div'] for c in cases if not c['off']),min(c['div'] for c in cases if c['off']),max(c['source_error'] for c in cases),max(c['swap'] for c in cases))
 norm=[]
 for j in range(9):
  e=2**(-j)
  test=[]
  for r in [-2,-1,1,2]:
   for k in [(0,0),(.45,0),(0,.85),(.73,-.59),(1.15,1.07)]:test+=normalized(r,e,k)
  norm+=test
  print('normalized',e,min(z['raw'] for z in test),max(z['raw'] for z in test),max(abs(z['corrected']-1) for z in test),max(abs(z['corrected']-1) for z in test if z['k']==(0,0)))
 Path('tensor.json').write_text(json.dumps(dict(transfers=rows,weights=norm),indent=1)+'\n')
if __name__=='__main__':main()
