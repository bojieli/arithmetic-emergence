from fit import *
import glob
for f in glob.glob('weak_*.npz'):
 d=np.load(f)
 for key in ('peak','cent','track'):
    x=d[key]-d['e150']
    for t in [220,600,1000]:
        T,a,p,r=fit(x[::2],t,3500)
        print(f,key,t,*[round(q,6) for q in [T,a,p,r]],flush=True)
