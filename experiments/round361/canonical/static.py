import numpy as np,math,json
from itertools import product
from math import exp,tanh
xx,ww=np.polynomial.legendre.leggauss(16)
nodes=list(zip((xx+1)*.5,ww*.5))
def F(q,a):return q*sum(w*np.exp(-a*np.tanh(s*q))for s,w in nodes)
def scalarF(q,a):return q*sum(w*exp(-a*tanh(s*q))for s,w in nodes)
def inverse(Q,a):
 q=Q
 for j in range(5):q=q+(Q-F(q,a))*np.exp(a*np.tanh(q))
 return q
dim=(5,5,4,5)
idx=np.arange(math.prod(dim)).reshape(dim)
x,y,w,z=np.indices(dim)
edges=np.concatenate([idx[(x+1)%5,y,w,z].ravel(),idx[x,(y+1)%5,w,(z+x)%5].ravel(),idx[x,y,(w+1)%4,z].ravel()])
base=np.tile(idx.ravel(),3)
S=np.random.default_rng(361830).uniform(-1,1,idx.size)
U=S[base];V=S[edges];d=U-V
D2=np.sum(d*d);D3=np.sum((U+V)*d*d);D4=np.sum(d**4)
def quantities(h,a,b):
 Q=h*S;q=inverse(Q,a)
 err=np.max(abs(F(q,a)-Q))
 t=np.tanh(q);jac=np.exp(a*t)
 p=jac**(-1)
 assert max(abs(p*jac-1))<5e-15
 i=base;j=edges;d=q[i]-q[j]
 weight=np.exp(b*(t[i]+t[j]))
 grad=(1-t*t)*jac
 force=-np.sum(weight*d*(jac[i]-jac[j]+.5*b*d*(grad[i]+grad[j])))
 energy=.5*np.sum(weight*d*d)
 # Exact free bond on the same raw coordinates
 z=F(q,a);ff=np.exp(-a*t)*jac
 null=-np.sum((z[i]-z[j])*(ff[i]-ff[j]))
 return energy,force,err,null
data=[]
print('a b h cubic_energy uniform_force quartic_energy fourth_order_force inverse_error free_force')
for a,b in product([-1,0,1],repeat=2):
 for h in [.04,.02,.01,.005]:
  ep,fp,x,y=quantities(h,a,b);em,fm,u,v=quantities(-h,a,b)
  c=(ep-em)/(h**3*D3)
  g=(fp+fm)/(2*h*h*D2)
  p=(ep+em-h*h*D2)/(2*h**4*D4)
  f=(fp+fm)/(2*h**4*D4)
  row=[a,b,h,c,g,p if a+b==0 else None,f if a+b==0 else None,max(x,u),max(abs(v),abs(y))]
  print(*row);data.append(row)
  assert max(x,u,abs(v),abs(y))<1e-12
  if h==.005:
   assert abs(c-a-b)<.005 and abs(g+a+b)<.005
   if a+b==0:assert abs(p+a*a/24)<.005 and abs(f+(2*a-a**3)/12)<.005
# Period-two reduction of the exact raw Hamilton equations, free and tuned
def period(a,free,A,dt):
 def rhs(s):
  x,y,p,q=s
  tx,ty=tanh(x),tanh(y)
  fx,fy=exp(a*tx),exp(a*ty)
  vx,vy=fx**2*p,fy**2*q
  px=-a*(1-tx**2)*vx*p
  py=-a*(1-ty**2)*vy*q
  if free:
   d=scalarF(x,a)-scalarF(y,a)
   px-=2*d/fx;py+=2*d/fy
  else:
   w=1/(fx*fy);d=x-y
   px+=w*(-2*d+a*(1-tx**2)*d*d)
   py+=w*(2*d+a*(1-ty**2)*d*d)
  return vx,vy,px,py
 def step(s,h):
  def add(x,v):return [u+x*z for u,z in zip(s,v)]
  k=rhs(s);l=rhs(add(.5*h,k));m=rhs(add(.5*h,l));n=rhs(add(h,m))
  return [u+h*(i+2*j+2*k+l)/6 for u,i,j,k,l in zip(s,k,l,m,n)]
 s=[float(inverse(float(h),a))for h in (A,-A)]+[0.,0.]
 for i in range(round(2/dt)):
  n=step(s,dt)
  if n[0]<=n[1]:
   l=0;r=dt
   for j in range(48):
    c=.5*(l+r);z=step(s,c)
    if z[0]>z[1]:l=c
    else:r=c
   return math.pi/(2*(i*dt+c))
  s=n
 raise RuntimeError
turn=[]
for a,free in product([-1,1],[0,1]):
 for A in [.08,.04,.02,.01]:
  vals=[(period(a,free,A,h)-2)/A**2 for h in [.004,.002]]
  print('detuning',a,free,A,*vals);turn.append([a,free,A,*vals])
  if A==.01:assert abs(vals[-1]+.5*a*a*(1-free))<.005
json.dump(dict(coefficients=data,turns=turn),open('static.json','w'),indent=1)
