from pathlib import Path
from scan import *
import json
for r in [1,2]:
    u=calc(r,0)[2][:,0]
    v=calc(2*r,0)[2]
    w,z,m,c=par(r)
    for i in range(5):
        print('r band detuning output parity overlap forcing conversion',r,i+1,z[i]-2*w,v[:,i]@v[(-np.arange(5))%5,i],abs(m[i]),abs(c[i]),strength(r,0)[i])
for amp in [10,12]:
 for speed in [0,22,31]:
    obs=[]
    for r in [1,2]:
        p=next(Path(f'data{r}').glob(f't{r}_{amp}_250_{speed}_*.dat'))
        k=json.loads(p.with_suffix('.json').read_text())['k']
        z=np.loadtxt(p)
        a=2*z[:,32]/z[0,31]
        obs.append(np.array([a[80:161].mean(),a[210:].mean(),max(a)]))
        print('amp speed r k 80-160 210-420 peak',amp,speed,r,k,*obs[-1])
    print('ratio',obs[1]/obs[0])
