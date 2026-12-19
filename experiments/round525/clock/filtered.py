from assess import *
from pathlib import Path
h=np.hanning(101)*np.cos(.405*(np.arange(101)*2-100))/25
for f in sorted(Path('data').glob('*.npz')):
    y=np.load(f)['y']
    t=y[:,0]
    for k in ([1,9] if y.shape[1]==10 else [1]):
        q=y[:,k]
        x=np.convolve(q,h)[:len(t)]
        s=scores(t,x,t,y[:,5])
        z=scores(t,q,t,y[:,5])
        v=t>=10000
        print(f.stem,k,int(z[3:,-2].sum()),int(s[3:,-2].sum()),int(s[:2,-2].sum()),'%.6g'%(np.linalg.norm(x[v])/np.linalg.norm(q[v])),*['%.5g'%w for w in s[:3,2]])
