import numpy as np
cell=np.indices((5,)*4).reshape(4,-1)
def idx(a,s):
 c=cell.copy();c[a]+=s
 if a==1:c[3]+=cell[0]*s
 return np.ravel_multi_index(c%5,(5,)*4)
shift={(a,s):idx(a,s) for a in range(3) for s in [-1,1]}
avg=lambda x:x.mean(-1,keepdims=True)
def m0(q):
 return sum(q-q[:,i] for i in shift.values())/8
w=np.array([73920,13860,-9240,-2464,2016,264,-231])
r=np.array([1,4,6,9,11,14,16])
assert all(sum(w*(r*np.where(r%5==1,1,-1))**j)==78125*(j==0) for j in range(7))
def norm(x):return np.sqrt(np.mean(x*x))
for amp in [.05,.4,1.]:
 rng=np.random.default_rng(404)
 B=32;L=6
 k=rng.uniform(-.38,.38,(B,L,3))
 c=rng.normal(size=(B,L,625))*amp/L**.5
 s=rng.normal(size=c.shape)*amp/L**.5
 p=rng.normal(size=(B,625))*amp*.4
 base=rng.uniform(.45,1.7,(B,1))
 X=base+c.sum(1)
 dx=np.einsum('bld,bli->bdi',k,s)
 lap=-np.einsum('bl,bli->bi',(k*k).sum(2),c)
 rho=np.sqrt(avg(X*X));n=X/rho
 def proj(q):
  a=n if q.ndim==2 else n[:,None,:]
  return q-a*avg(a*q)
 K=(avg(proj(dx)**2).sum(1)-avg(proj(p)**2))/rho**2
 V=avg(n*n*m0(n*n))/8
 grad=n*m0(n*n)/2
 T=-K/rho**2-4*V
 def field(a,d):
  t=k[:,:,a,None]*d
  return base+(np.cos(t)*c+np.sin(t)*s).sum(1)
 for near in [False,True]:
  for h in 2.**-np.arange(7):
   G=np.zeros_like(X);M=np.zeros_like(X)
   for a in range(3):
    for sign in [-1,1]:
     G+=(16*(X-field(a,sign*5*h))-(X-field(a,sign*10*h)))/(300*h*h)
     for j,b in ([(1,78125)] if near else zip(r,w)):
      # direct microscopic shift, including counter twist
      z=field(a,sign*j*h)[:,idx(a,sign*j)]
      M+=b*(X*X-z*z)/625000
   acc=-G-X*M/2
   box=lap-acc
   br=avg(n*box)+rho*K
   R=-6*br/rho**3
   y=rho*proj(box)
   pred=rho**4*proj(grad)
   # kinetic term fixes conformal factor in spacetime dimension D
   e=[norm(y-rho**(2*D/(D-2))*proj(grad))/norm(pred) for D in [3,4,5]]
   print(amp,int(near),h,norm(R-6*T)/norm(6*T),*e,norm(box-X*m0(X*X)/2)/norm(lap),flush=True)
