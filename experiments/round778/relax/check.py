"""Optional late comparison. Run from R778 after R784 histories are available."""
from pathlib import Path
import numpy as np
def score(p,target=None):
 x=np.loadtxt(p,ndmin=2)
 assert x.shape[1]==11 and np.all(np.isfinite(x)) and np.array_equal(x[:,0],np.arange(len(x))*5000)
 t=x[:,0];e=x[:,6]
 if len(x)<25:return
 ref=np.median(e[6:25])
 sm=np.convolve(e/ref,np.ones(20)/20,'valid')
 primary,ten=[next(iter(t[19:][sm<th]),np.inf) for th in [.99,.90]]
 early=next(iter(t[1:][e[1:]/np.median(e[1:5])<.99]),np.inf)
 print(p,'time',t[-1],'baseline',ref*4*np.pi,'first=.99 (R662)',early,'rolling=.99,.90 (R657)',primary,ten)
 if target:
    cpu=np.loadtxt(('common' if target==39.354 else 'fine')+'.csv',delimiter=',')[::50,4:7]
    print('cpu E50,100,150 match (0:20k)',np.max(abs(cpu-x[:5,5:8]*4*np.pi)))
    if np.isfinite(primary) or t[-1]>=65e6:
        print('accuracy within 10%',abs(primary/(target*1e6)-1)<=.10,'error',primary/(target*1e6)-1)
for dt,target in [('.05',39.354),('.025',37.4857)]:
 score('../../round657/leak/weak_0_'+dt+'.txt')
 z=Path('../../round784/loss/zero_'+dt+'.txt')
 if z.exists() and z.stat().st_size:score(z,target)
