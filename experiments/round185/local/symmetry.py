"""Numerical check of charge-one transverse subspaces only, independent of the nonlinear rollout."""
import math,cmath,random
delta=math.tau/5
r=[cmath.exp(1j*delta*j)for j in range(5)]
rng=random.Random(31)
def apply(f):
 return [[4*f[x][y]-f[x-1][y]-f[(x+1)%5][y]-r[x]*f[x][(y+1)%5]-r[x].conjugate()*f[x][y-1] for y in range(5)]for x in range(5)]
errors=[]
for b in range(5):
 h=[rng.uniform(-1,1)for _ in range(5)]
 f=[[r[x*(b-y)%5]*h[y] for y in range(5)]for x in range(5)]
 lf=apply(f)
 for x in range(5):
  for y in range(5):
   g=(4-2*math.cos(delta*(b-y)))*h[y]-h[y-1]-h[(y+1)%5]
   errors.append(abs(lf[x][y]-r[x*(b-y)%5]*g))
 if b:errors.append(abs(sum(lf[x][0]for x in range(5))))
for a in range(5):
 f=[[complex(rng.random(),rng.random())for y in range(5)]for x in range(5)]
 def gauge(u):
  return [[r[a*y%5]*u[(x+a)%5][y] for y in range(5)]for x in range(5)]
 u,v=gauge(apply(f)),apply(gauge(f))
 errors.extend(abs(u[x][y]-v[x][y])for x in range(5)for y in range(5))
print('maximum transverse identity error',max(errors))
assert max(errors)<1e-13
