from online import *
import subprocess
q,hold=sys.argv[1:3]
sys.argv=['',q,hold,'.0625']
exec(Path('../../round1002/restore/simulate.py').read_text().split('z=np.load')[0])
root=Path('../../round1008/joint')
z=np.load(root/'drive.npz')
wave=np.pad(np.stack([z['h'],z['b']]),((0,0),(0,L-2429)))
wave[:,1:]/=(2*r[1:])
a=np.load(root/f'{hold}_{q}_0.0625.npz')['0.0']
from run import features,phase
for sign in [0,1,-1]:
    g=f+sign*E*wave[:,None]
    d=subprocess.check_output(['./fine',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+g.tobytes())
    x=np.frombuffer(d,'d').reshape(-1,65)
    if sign==0:
        standard=ref(x[:,cl])
        standard[1][:,0]/=16
        continue
    vals={n:[]for n in [0.,1.e-6,1.e-5,1.e-4]}
    for seed in range(10):
        rng=np.random.default_rng(380+seed)
        u=np.r_[0,np.cumsum(rng.integers(8,89,1000))]
        u=u[u<len(x)]
        t=u/16
        y=x[u][:,cl]

        from extras import remap
        target=sign*E*remap(z['b'][:,None],t).ravel()
        for n in vals:
            v=online(q,y+rng.normal(size=y.shape)*n,standard)
            err=abs(v[:,0]-target)/E*100
            vals[n].append([np.mean(err**2)**.5,np.percentile(err,99),max(err),np.mean(err[(t>10)&(t<2174)]**2)**.5])
    for n,u in vals.items():print(q,hold,sign,n,'mean and worst RMS p99 max interior RMS',np.mean(u,0),np.max(u,0),flush=True)
