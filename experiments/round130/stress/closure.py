"""Full-tick, forced checker propagation and four-phase elimination."""
import cmath,math,random,json
from pathlib import Path
from tensor import phase,current,cov,outer,div,plus,spatial_weights,eta
from math import pi,hypot,cos
def block(n,r,e,drive):
 K,H=spatial_weights(e,True)
 seed=random.Random(n*100+r)
 kx,ky,kw=.117,-.232,.053
 def lap(a):
  result=[0j]*n
  for i in range(n):
   for s,k in [(1,K),(5,H)]:
    result[i]+=k*((6-2*cos(s*(ky+2*pi*i*r/n))-2*cos(s*kw))*a[i]
                  -sum(cmath.exp(1j*p*kx)*a[(i+p)%n] for p in (s,-s)))
  return result
 def sample():return [complex(seed.random()-.5,seed.random()-.5) for _ in range(n)]
 zero=[0j]*n
 u={-1:sample(),0:sample()}
 J={i:sample() if drive else zero for i in range(13)}
 def update(last,now,j):
  d=1+(eta if j%4 in (0,3) else 1/eta)
  return [d*x-y+.04*(f-z) for x,y,f,z in zip(now,last,J[j],lap(now))]
 for j in range(12):u[j+1]=update(u[j-1],u[j],j)
 def pair(j,step):
  a=b=zero
  for i in range(4):
   a,b=b,update(a,b,j+i*step)
  return b if step==1 else a
 def T(x,entry):
  return [(1+entry)*t-.04*v for t,v in zip(x,lap(x))]
 def X(x):return T(x,eta)
 def Y(x):return T(x,1/eta)
 def trace(x):
  A=X(X(Y(Y(x))))
  B=X(X(x))
  D=Y(Y(x))
  F=X(Y(x))
  return [2*v+w-b-d-2*f for v,w,b,d,f in zip(x,A,B,D,F)]
 tests=[]
 for j in range(4,8):
  top=pair(j,1)
  bottom=pair(j-1,-1)
  # Backward propagation starts with (0,0) at t and t-1.
  # After four backward steps the penultimate value is t-4.
  a=[x+y-z for x,y,z in zip(u[j+4],u[j-4],trace(u[j]))]
  b=plus(top,bottom)
  tests.append(dict(n=n,r=r,e=e,drive=drive,j=j,error=max(map(abs,plus(a,b,-1))),raw=max(map(abs,a))))
 return tests
def lift(tag,i,j,side1,side2):
 p=phase(tag,[.117,-.232,.053],i,1)
 q=phase(tag,[-.061,.196,.169],j,-1)
 u,_=current(tag,p,q)
 t=(p[0]+q[0])/4+(side1+side2)*pi/2
 # The spatial factors are unchanged. Each temporal index acquires sinc(2t)/sinc(t/2).
 # Each 2*pi temporal fold reverses the sign of a block half-link.
 v=[(-1)**(side1+side2)*u[0]*cos(t/2)*cos(t),*u[1:]]
 k=cov([t,*plus(p,q)[1:]],.2)
 T=outer(v)
 return dict(tag=tag,i=i,j=j,side1=side1,side2=side2,
    relative=hypot(*div(k,T))/(hypot(*k)*hypot(*v)**2/4))
if __name__=='__main__':
 data=[];lifting=[]
 for n,r in [(1,0),(5,1),(5,-2),(25,1),(25,-2)]:
  for e in [1,.25]:
   for drive in [0,1]:data+=block(n,r,e,drive)
   for i,j in [(0,n-1),(n-1,0)] if n>1 else [(0,0)]:
    for k in range(4):
     for t in range(4):lifting.append(lift((n,r,e,True),i,j,k,t))
 print(len(data),max(x['error'] for x in data),min(x['raw'] for x in data if x['drive']))
 print(len(lifting),max(t['relative'] for t in lifting))
 Path('closure.json').write_text(json.dumps(dict(closure=data,lifting=lifting),indent=1)+'\n')
