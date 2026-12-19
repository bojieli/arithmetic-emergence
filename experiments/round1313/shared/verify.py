from estimator import transform
from jobs import schedule
import numpy as np,sys
sys.path.insert(0,'../../round1304/coupling')
from gradient import grad,idx
g=np.zeros((125,125))
for j in idx:g[np.arange(125),j]=1
rng=np.random.default_rng(1313)
for lam in np.arange(5)/4:
 c=rng.uniform(.7,1.3,(50,125))
 U,apply,inv=transform(c,lam)
 f=-np.array([grad(x,lam) for x in c])
 a=abs(apply(U@g-4*U)/16-f).max()
 b=abs(16*inv(f)+4*U-U@g).max()
 print(lam,'gradient, inversion',a,b)
 assert max(a,b)<1e-12
assert len({j for _,j in schedule()})==147
