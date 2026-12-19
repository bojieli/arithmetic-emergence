from pathlib import Path
import numpy as np,csv
from scipy.integrate import cumulative_trapezoid
from functools import lru_cache
r=np.arange(52,115,4)
t=np.arange(900,1101)
d=(t-t.mean())/np.sum((t-t.mean())**2)
w=cumulative_trapezoid(np.eye(len(t)),t,axis=0,initial=0).T@d
def field(a,i,N,step):
    def D(l):
        return ((r+l)*a[f'm{i}_{N}_{l}']-(r-l)*a[f'm{i}_{N}_{-l}'])/(2*l)
    return (4*D(step)-D(2*step))/3
@lru_cache(None)
def rest(p,h,dt):
    a=np.load(f'data/s{p+p}_0_0_rest_{h}_{dt}_1100.npz')
    return a
def compute(f):
    job=f.stem[1:]
    tag,D,j,kind,h,dt,T=job.split('_')
    a=np.load(f)
    for i in range(1 if kind=='rest' else 2):
        F=rest(tag[i],h,dt)
        if kind=='rest':v=t*0;me=0
        else:
            v=a[f'v{i}'];ref=F['rest'][t]
            me=(a[f'phi{i}']-ref)@d/(ref@d)
        den=np.sqrt(1-v*v)
        for N in [16,32,64]:
            for step in [1,2]:
                b=field(a,i,N,step)
                iso=field(F,0,N,step)
                for k,R in enumerate(r):
                    kin=w@((den-1)*(1+b[:,k]))
                    pred=w@b[:,k]
                    baseline=w@iso[:,k]
                    yield [tag,D,j,kind,h,dt,i,N,step,R,float(a['check']),*[v*1.e6 for v in (me,kin,pred,baseline,me-kin-pred,me-kin-pred+baseline)]]
if __name__=='__main__':
    with open('table.csv','w') as f:
        out=csv.writer(f)
        out.writerow('tag D j kind h dt side N step R check me kinetic external isolated residual subtracted'.split())
        for file in sorted(Path('data').glob('s*.npz')):out.writerows(compute(file))
    print('residual by R',r)
    for file in sorted(Path('data').glob('s*_0_*_2_0.1_1100.npz')):
        print(file)
        for i in range(1 if 'rest' in file.stem else 2):
            a=np.array([z[-2] for z in compute(file) if z[6:9]==[i,64,1]])
            print(i,a.round(2))
