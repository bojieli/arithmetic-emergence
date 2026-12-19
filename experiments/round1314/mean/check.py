from fit import *
from estimator import transform
rng=np.random.default_rng(1314)
c=rng.uniform(.75,1.25,(200,125))
for lam in np.arange(5)/4:
 U,apply,_=transform(c,lam)
 v=rng.normal(size=c.shape)
 v-=v.mean(axis=1,keepdims=True)
 residual=abs(relation(c,apply(v),lam)).max()
 print(lam,residual)
 assert residual<1e-12
