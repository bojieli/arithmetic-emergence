import sys,itertools,numpy as np
sys.path.insert(0,'../../round718/mixing')
import cell as c
B=c.b[c.indices(c.G)]
nbr=c.indices(c.steps.values())
A=np.load('../../round819/relax/r821.npz')['paths'][:,0]
def K(z):return np.mean(1/z.mean(0))
def first(a):
 for i in range(len(a)):
  x=np.roll(a,-i)
  for w in itertools.product(range(4),repeat=6):
   y=x.copy()
   for j,s in enumerate(w):y[j+1]=nbr[s,y[j]]
   if y[6]!=x[6] or np.array_equal(y,x):continue
   if K(1/B[y])<K(1/B[x])-1e-8:return i,x,y
 raise ValueError()
def strain(z):return z/z.mean(0)
def cost(z,v):return np.mean((1/v-1/z)*strain(z)**2)
for seed,a in enumerate(A):
 i,x,y=first(a);z=1/B[x];v=1/B[y]
 print('seed seam endpointDelta instantaneous',seed,i,K(v)-K(z),cost(z,v))
 assert cost(z,v)>0
 # Compute derivatives at endpoints and chord to check monotonicity.
 for blend in ['stiffness','compliance']:
  interp=lambda t: (1-t)*z+t*v if blend=='compliance' else 1/((1-t)/z+t/v)
  d=lambda t: (-np.mean((v-z).mean(0)/interp(t).mean(0)**2) if blend=='compliance' else np.mean((1/v-1/z)*strain(interp(t))**2))
  vals=np.array([K(interp(t)) for t in np.linspace(0,1,101)])
  print(blend,'slopes peakAboveStart troughBelowEnd',d(0),d(1),vals.max()-vals[0],vals.min()-vals[-1])
  for m in (1,8,64,512):
   p=np.array([cost(interp(j/m),interp((j+1)/m)) for j in range(m)])
   print('steps max work injected net',m,p.max(),p[p>0].sum(),p.sum())
 for n in (2,8,64):
  t=np.arange(n+1)[:,None]/n
  mean=(1-t)*z.mean(0)+t*v.mean(0)
  path=np.r_[np.tile(x,(n//2)),np.tile(y,(n-n//2))]
  assert (nbr[:,path]==np.roll(path,-1)).any(0).all()
  E=(1/mean).mean(1)
  assert abs(E[n//2]-K(1/B[path]))<1e-12
  work=np.mean(((1/v-1/z)*z*z).mean(0)/mean[:-1]**2,axis=1)/n
  print('legal blocks uphillRelax uphillFrozen totalInjection',n,sum(np.diff(E)>0),sum(work>0),sum(work[work>0]))
